#!/usr/bin/env python3
"""Storyboard reference and original-production planner. No API calls."""
import argparse
import io
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
DEFAULT_STYLE_PROFILE = ROOT / "style/profile.json"

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def run(args):
    try:
        return subprocess.run([str(a) for a in args], check=True, capture_output=True)
    except FileNotFoundError as e:
        raise ValueError(f"Missing program: {args[0]}. Install FFmpeg and ffprobe.") from e
    except subprocess.CalledProcessError as e:
        raise ValueError(e.stderr.decode(errors="replace")[-1500:]) from e

def probe(video):
    obj = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", video]).stdout)
    v = next((s for s in obj["streams"] if s["codec_type"] == "video"), None)
    if v is None:
        raise ValueError("No video stream")
    fps = v.get("avg_frame_rate", "0/1")
    n, d = (float(x) for x in fps.split("/"))
    duration = float(v.get("duration") or obj["format"]["duration"])
    return {"duration": duration, "width": int(v["width"]), "height": int(v["height"]),
            "fps": n/d if d else 0, "has_audio": any(s["codec_type"] == "audio" for s in obj["streams"])}

def frame(video, t, crop=None):
    args = ["ffmpeg", "-hide_banner", "-v", "error", "-ss", f"{t:.6f}", "-i", video,
            "-map", "0:v:0", "-frames:v", "1"]
    if crop:
        x, y, w, h = crop
        args.extend(["-vf", f"crop={w}:{h}:{x}:{y}"])
    args += ["-f", "image2pipe", "-vcodec", "png", "-"]
    raw = run(args).stdout
    if not raw:
        raise ValueError(f"No video frame at {t:.3f}s")
    return Image.open(io.BytesIO(raw)).convert("RGB")

def detect_bars(video, meta):
    # Conservative: only crop stable, nearly symmetrical pairs of dark bars.
    # Confirm against review images; dark scenes can still fool automatic detection.
    W, H = meta["width"], meta["height"]
    probes = []
    for proportion in [.08, .22, .38, .54, .72, .88]:
        im = frame(video, max(0, min(meta["duration"]-.05, meta["duration"]*proportion))).convert("L")
        def edges(rows):
            low = [sum(p <= 16 for p in row) >= .98*len(row) for row in rows]
            a = 0
            while a < len(low) and low[a]:
                a += 1
            b = len(low)
            while b > a and low[b-1]:
                b -= 1
            return a, len(low)-b
        pix = list(im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata())
        top, bottom = edges([pix[y*W:(y+1)*W] for y in range(H)])
        left, right = edges([pix[x::W] for x in range(W)])
        probes.append((left, top, right, bottom))
    vals = list(zip(*probes))
    stable = [max(x)-min(x)<=4 for x in vals]
    med = [sorted(x)[len(x)//2] for x in vals]
    l,t,r,b = med
    use_x = stable[0] and stable[2] and min(l,r)>=4 and abs(l-r)<=max(5,.03*W) and l+r < .7*W
    use_y = stable[1] and stable[3] and min(t,b)>=4 and abs(t-b)<=max(5,.03*H) and t+b < .8*H
    if not use_x: l=r=0
    if not use_y: t=b=0
    # Align all edges to even values for the usual yuv420 source.
    l,t,r,b = [x-x%2 for x in (l,t,r,b)]
    return [l,t,W-l-r,H-t-b], probes

def scene_candidates(video, crop, threshold):
    x,y,w,h = crop
    filt = f"crop={w}:{h}:{x}:{y},select='gt(scene,{threshold})',showinfo"
    p = run(["ffmpeg", "-hide_banner", "-i", video, "-vf", filt, "-an", "-f", "null", "-"])
    return [float(x) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr.decode(errors="replace"))]

def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "/usr/share/fonts/truetype/dejavu/" + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"),
             "arialbd.ttf" if bold else "arial.ttf"]
    for name in names:
        try: return ImageFont.truetype(name, size)
        except OSError: pass
    try: return ImageFont.load_default(size=size)
    except TypeError: return ImageFont.load_default()

def fit_line(draw, text, max_w, size, bold=False, minimum=12):
    for s in range(size, minimum-1, -1):
        f = font(s,bold)
        if draw.textlength(text, font=f) <= max_w: return text, f
    f = font(minimum,bold)
    while text and draw.textlength(text+"…", font=f)>max_w: text=text[:-1]
    return text+"…",f

def make_sheet(items, out, title, subtitle, footer, cols=4, aspect=16/9, cell=489):
    if not items: raise ValueError("Nothing to render")
    if not 1<=cols<=8: raise ValueError("Columns must be 1–8")
    if aspect<=0: raise ValueError("Aspect must be positive")
    m,g,hdr,bar,ft = 24,12,95,53,37
    ih=round(cell/aspect)
    rows=math.ceil(len(items)/cols)
    W=2*m+cols*cell+(cols-1)*g
    H=hdr+rows*(ih+bar)+(rows-1)*g+ft
    if W*H>100_000_000: raise ValueError("Sheet too large; split into pages")
    canvas=Image.new("RGB",(W,H),(23,24,25)); d=ImageDraw.Draw(canvas)
    for s, y, size, bold, color in [(title,17,34,True,(245,246,247)),(subtitle,60,22,False,(188,196,199))]:
        s,f=fit_line(d,s,W-2*m,size,bold); d.text((m,y),s,font=f,fill=color)
    for i, item in enumerate(items):
        im=item["image"].convert("RGB")
        # Do not cut picture content; permit at most small aspect rounding. Mismatches are letterboxed.
        im=ImageOps.contain(im,(cell,ih),Image.Resampling.LANCZOS)
        x=m+(i%cols)*(cell+g); y=hdr+(i//cols)*(ih+bar+g)
        d.rectangle((x,y,x+cell-1,y+ih-1),fill=(12,13,14))
        canvas.paste(im,(x+(cell-im.width)//2,y+(ih-im.height)//2))
        d.rectangle((x,y+ih,x+cell-1,y+ih+bar-1),fill=(36,39,41))
        ts=item["stamp"]; tf=font(17)
        title_max=cell-28-d.textlength(ts,font=tf)
        label,lf=fit_line(d,item["label"],title_max,19,True)
        cap,cf=fit_line(d,item["caption"],cell-18,16)
        d.text((x+9,y+ih+5),label,font=lf,fill=(239,241,242))
        d.text((x+cell-9,y+ih+7),ts,font=tf,fill=(173,192,194),anchor="ra")
        d.text((x+9,y+ih+29),cap,font=cf,fill=(193,202,203))
    line,f=fit_line(d,footer,W-2*m,17)
    d.text((m,H-25),line,font=f,fill=(164,173,177))
    out.parent.mkdir(parents=True,exist_ok=True)
    canvas.save(out,optimize=True)
    with Image.open(out) as im: im.verify()
    print(f"Wrote {out} ({W}x{H})")

def validate(plan):
    if plan.get("mode") not in {"reference","original"}: raise ValueError("mode must be reference or original")
    if not plan.get("title") or not plan.get("style"): raise ValueError("title and style required")
    duration=float(plan["duration"]); shots=plan["shots"]
    if not shots or duration<=0: raise ValueError("No shots or invalid duration")
    if plan["mode"]=="reference" and not plan.get("source"): raise ValueError("Missing source")
    last_end=0.0; last_out=None; last_panel=-1.; ids=set(); pids=set(); images=set()
    for shot in shots:
        sid=shot["id"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+",sid) or sid in ids: raise ValueError(f"Unsafe or duplicate shot {sid}")
        ids.add(sid)
        a,b=float(shot["start"]),float(shot["end"])
        if abs(a-last_end)>.051 or b<=a or b>duration+.051:
            raise ValueError(f"{sid}: invalid or noncontiguous range {a}–{b}")
        for k in ["camera","action","motion","state_in","state_out","cut"]:
            if not isinstance(shot.get(k),str) or not shot[k].strip(): raise ValueError(f"{sid}: missing {k}")
        if last_out is not None and shot["state_in"]!=last_out:
            raise ValueError(f"{sid}: state_in must equal previous state_out")
        panels=shot["panels"]
        if not panels: raise ValueError(f"{sid}: no panels")
        if plan["mode"]=="original" and (panels[0]["role"]!="start" or abs(float(panels[0]["time"])-a)>.001 or sum(p["role"]=="start" for p in panels)!=1):
            raise ValueError(f"{sid}: original shot needs exactly one START frame at shot start")
        for panel in panels:
            pid=panel["id"]; t=float(panel["time"])
            if not re.fullmatch(r"[A-Za-z0-9_-]+",pid) or pid in pids or t<last_panel-1e-6 or t<a-.001 or t>=b:
                raise ValueError(f"{sid}/{pid}: duplicate panel or timestamp outside shot/order")
            pids.add(pid); last_panel=t
            if not all(panel.get(k) for k in ["label","caption","composition","role"]):
                raise ValueError(f"{pid}: incomplete panel description")
            if plan["mode"]=="reference" and panel["role"]!="sample": raise ValueError(f"{pid}: reference role must be sample")
            if plan["mode"]=="original":
                if panel["role"] not in {"start","action","result"}: raise ValueError(f"{pid}: unknown original role")
                fp=Path(panel.get("image",""))
                if not panel.get("image") or fp.is_absolute() or ".." in fp.parts or str(fp) in images:
                    raise ValueError(f"{pid}: image path must be unique, relative and local")
                images.add(str(fp))
        last_end=b; last_out=shot["state_out"]
    if abs(last_end-duration)>.051: raise ValueError("Final shot does not end at duration")
    print(f"Valid: {len(shots)} shots; {len(pids)} panels; {duration:.3f}s ({plan['mode']})")
    return plan

def inspect(args):
    video=Path(args.video).resolve(); out=Path(args.out)
    meta=probe(video)
    if args.crop:
        crop=[int(x) for x in args.crop.split(",")]; probes=[]
    else: crop,probes=detect_bars(video,meta)
    x,y,w,h=crop
    if len(crop)!=4 or w<=0 or h<=0 or x<0 or y<0 or x+w>meta["width"] or y+h>meta["height"]:
        raise ValueError("Crop must be x,y,width,height inside source")
    cuts=scene_candidates(video,crop,args.threshold)
    write_json(out/"metadata.json", {**meta,"source":str(video),"crop":crop,"crop_probe_edges":probes,
               "threshold":args.threshold,"cut_candidates":cuts,
               "warning":"Candidate cuts and auto-crop are hypotheses. Inspect moving video, verify cuts and approve crop."})
    # Uniform sampling + candidate cuts, inspect pages; do not treat them as semantic shots.
    times=set(round(t,3) for t in cuts if t<meta["duration"]-.04)
    n=math.ceil(meta["duration"]*args.fps)
    if n>600: raise ValueError("Too many review frames. Lower --fps or trim the video.")
    times.update(round(i/args.fps,3) for i in range(n) if i/args.fps<meta["duration"]-.04)
    times=sorted(times)
    if not times: times=[0.]
    if len(times)>900: raise ValueError("Too many candidates; raise threshold or trim source.")
    for page_no in range(0,len(times),24):
        entries=[]
        for i,t in enumerate(times[page_no:page_no+24],page_no+1):
            entries.append({"image":frame(video,t,crop),"label":f"{i:02d} REVIEW","caption":"Inspect cut/action; not a selected shot","stamp":f"{t:05.2f}s"})
        make_sheet(entries,out/f"review_{page_no//24+1:02d}.png","VIDEO INSPECTION — REVIEW FRAMES",
                   "Uniform samples plus cut candidates • check against motion",
                   "Candidate review only; choose semantic action anchors manually.",cols=4,aspect=w/h,cell=320)
    print(f"{len(cuts)} cut candidates. Crop x,y,w,h: {crop}")

def build(args):
    manifest=Path(args.manifest).resolve(); plan=validate(load(manifest)); base=manifest.parent
    out=Path(args.out); out.mkdir(parents=True,exist_ok=True); entries=[]
    mode=plan["mode"]; aspect=float(plan.get("aspect",16/9))
    if mode=="reference":
        video=(base/plan["source"]).resolve(); meta=probe(video); crop=plan.get("crop",[0,0,meta["width"],meta["height"]])
        x,y,w,h=crop
        if min(x,y)<0 or min(w,h)<=0 or x+w>meta["width"] or y+h>meta["height"]: raise ValueError("Crop outside video")
        if plan["duration"]>meta["duration"]+.051: raise ValueError("Manifest exceeds source duration")
        aspect=w/h
    else:
        missing=[p["image"] for sh in plan["shots"] for p in sh["panels"] if not (base/p["image"]).is_file()]
        if missing: raise ValueError("Missing generated original frames (run prompts first, then generate assets): "+", ".join(missing))
    frame_dir=out/"frames"; frame_dir.mkdir(exist_ok=True)
    for s in plan["shots"]:
        for p in s["panels"]:
            if not re.fullmatch(r"[A-Za-z0-9_-]+",p["id"]): raise ValueError("Unsafe panel id")
            im=frame(video,p["time"],crop) if mode=="reference" else Image.open(base/p["image"]).convert("RGB")
            if mode=="original" and abs(im.width/im.height-aspect)>.06:
                raise ValueError(f"{p['id']}: generated image is not target aspect; repair or regenerate")
            im.save(frame_dir/f"{p['id']}.png")
            entries.append({"image":im,"label":f"{len(entries)+1:02d}  {p['label']}","caption":p["caption"],
                            "stamp":f"{p['time']:05.2f}s"})
    foot=("Actual source frames; cropped only to selected active picture. Sequential references, not a multi-panel output."
          if mode=="reference" else "Original storyboard frames. Timestamps are planned; render as individual full-screen shots.")
    make_sheet(entries,out/"shot_reference.png",plan["title"],
               f"{len(entries)} {'extracted keyframes' if mode=='reference' else 'planned keyframes'} • read left to right, top to bottom • {plan['duration']:.2f}s",
               foot,cols=args.cols,aspect=aspect)
    write_json(out/"manifest.json",plan)
    print(f"Saved {len(entries)} full individual frames")

def prompts(args):
    manifest=Path(args.manifest).resolve(); plan=validate(load(manifest)); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    style=plan["style"]; common=plan.get("continuity","Maintain object identity and consistent environment and hands.")
    mode=plan["mode"]
    # Reference analysis follows the observed source; new stories default to the approved visual anchor.
    profile = None
    if mode == "original" and plan.get("style_profile", "traditional-cel-v5") != "custom":
        profile = load(DEFAULT_STYLE_PROFILE)
        if plan.get("style_profile", profile["id"]) != profile["id"]:
            raise ValueError(f"Unknown original style profile: {plan['style_profile']}")
        anchor = ROOT / profile["anchor"]
        if not anchor.is_file():
            raise ValueError(f"Missing approved style anchor: {anchor}")
        shutil.copyfile(anchor, out / "approved_style_anchor.webp")
        style = (
            f"APPROVED DEFAULT STYLE: {profile['id']}\n"
            + profile["visual_direction"] + "\n"
            + profile["reference_usage"] + "\n"
            + "STYLE NEGATIVES: " + profile["negative_direction"] + "\n"
            + "STORY-SPECIFIC COLORS AND LIGHT (secondary to the approved drawing technique): " + style
        )
        write_json(out / "style_inputs.json", {
            "profile": profile["id"],
            "style_reference": "approved_style_anchor.webp",
            "use": profile["reference_usage"],
            "image_inputs": [
                {"panel": p["id"], "prompt": f"image_prompts/{p['id']}.txt",
                 "style_reference": "approved_style_anchor.webp", "planned_frame": p["image"]}
                for sh in plan["shots"] for p in sh["panels"]
            ],
        })
    lines=[f"Create a {plan['duration']:.2f}-second cohesive hand-drawn animated short film.",
           "Use the supplied image sheet as a chronological storyboard and visual-style/composition guide. Read left to right, top to bottom. Adjacent panels may belong to one continuous shot. Render every shot full-screen; no collage, labels, text, borders, watermark, or slideshow.",
           ("Reference panels are sampled real moments, not necessarily starts; use the action description to reconstruct the beginning, progression and result." if mode=="reference" else "Original panels have explicit START, ACTION or RESULT roles; use them as temporal targets, not simultaneous scenes."),
           "VISUAL STYLE\n"+style,"CONTINUITY\n"+common,"SHOT-BY-SHOT TIMELINE"]
    for sh in plan["shots"]:
        lines += ["",f"{sh['start']:.2f}–{sh['end']:.2f}s | {sh['id']} — {sh['camera']}",
                  f"Transition: {sh['cut']}. Action: {sh['action']}",f"Motion/materials: {sh['motion']}",
                  f"Entry state: {sh['state_in']}\nExit state: {sh['state_out']}"]
        for p in sh["panels"]:
            lines.append(f"  {p['id']} @ {p['time']:.2f}s ({p['role']}): {p['composition']}")
    lines += ["","EDITING AND MOTION\nKeep camera decisions tied to story purpose. Do not cut between panels inside the same shot unless directed. Maintain physical contact, causal changes, gravity, momentum, state, and object identity. No decorative camera shake, jumpy zoom, morphing, frozen illustrations, duplicated props, anatomy errors or disconnected actions.",
              "AUDIO (optional, proposed)\n"+plan.get("audio","Create subtle synchronized environmental and action sound effects; no narration unless requested."),
              "NEGATIVE\nNo generated typography, collage, copied watermark, random extra props, object teleportation, style drift, or visual discontinuity.",
              f"OUTPUT\nOne continuous {plan['duration']:.2f}s film. Aspect ratio: {plan.get('aspect',16/9):.4f}:1. Match full-screen active-picture composition; render scene groups separately if duration is limited."]
    (out/"video_prompt.txt").write_text("\n\n".join(lines)+"\n",encoding="utf-8")
    shot_dir=out/"shot_prompts"; shot_dir.mkdir(exist_ok=True)
    for sh in plan["shots"]:
        anchors="\n".join(f"{p['id']} ({p['role']}, {p['time']:.2f}s global): {p['composition']}" for p in sh["panels"])
        input_rule=("Use the approved START PNG as initial image, with additional same-shot ACTION/RESULT anchors only if supported." if mode=="original" else
                    "These are sampled source frames, not necessarily clip starts. If the provider needs a START, obtain or plan a true start frame matching entry state.")
        shot_text=f"""Generate ONE continuous full-screen animated shot, {sh['end']-sh['start']:.2f}s planned, aspect {plan.get('aspect',16/9):.4f}:1.
{input_rule}
STYLE: {style}
CONTINUITY: {common}
CAMERA: {sh['camera']}
ENTRY: {sh['state_in']}
ACTION: {sh['action']}
PHYSICAL MOTION: {sh['motion']}
EXIT: {sh['state_out']}
TEMPORAL ANCHORS (do not cut between these):
{anchors}
Keep rigid objects stable, physical contact believable, shadows and geometry consistent. Make a clear beginning, movement and outcome; secondary natural movement only as appropriate. No collage, text, watermark, unplanned cuts, teleportation, extra hands or style drift. Trim by action completion, not arbitrary freeze.
"""
        (shot_dir/f"{sh['id']}.txt").write_text(shot_text,encoding="utf-8")
    if mode=="original":
        imgs=out/"image_prompts"; imgs.mkdir(exist_ok=True)
        for sh in plan["shots"]:
            for p in sh["panels"]:
                # Style reference and approved same-location or previous-state frames are inputs, not text substitutes.
                txt=f"""Create ONE original full-screen storyboard keyframe for {p['id']} ({p['role'].upper()}, {p['time']:.2f}s planned), aspect {plan.get('aspect',16/9):.4f}:1.
Use the approved visual-style anchor image(s) only for medium, linework, cel shading, palette and texture. Do not reproduce source composition, props, story, signature, characters, labels or watermark. Use approved adjacent generated frames or location/prop anchors for consistency where provided.

LOCKED VISUAL DIRECTION
{style}
LOCKED CONTINUITY
{common}

CAMERA
{sh['camera']}
EXACT MOMENT AND COMPOSITION
{p['composition']}
Only draw the stated moment, not the whole action or all states at once. The composition above overrides the broad continuity list: include only the relevant props and the weather/ingredient state specified for this frame. Keep future actions and outcomes out of START frames. Preserve screen direction, body/hand placement, fixed prop identities, ingredient state and environmental layout.
Do not draw a storyboard grid or typography. No watermark, caption, border, comic layout, extra hands, redundant props, photorealistic rendering, random style changes, or impossible object contact.
"""
                (imgs/f"{p['id']}.txt").write_text(txt,encoding="utf-8")
        print(f"Image prompt files: {imgs}; generate each separately and save to paths in manifest.")
    print(f"Wrote {out/'video_prompt.txt'}")

def main():
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest="command",required=True)
    p=sub.add_parser("inspect",help="Probe source, propose bars/cuts, render paginated review frames");p.add_argument("video");p.add_argument("--out",required=True);p.add_argument("--fps",type=float,default=1.5);p.add_argument("--threshold",type=float,default=.24);p.add_argument("--crop",help="manual x,y,w,h")
    p=sub.add_parser("validate",help="Validate shot/timing/state chain");p.add_argument("manifest")
    p=sub.add_parser("build",help="Extract or assemble approved panels");p.add_argument("manifest");p.add_argument("--out",required=True);p.add_argument("--cols",type=int,default=4)
    p=sub.add_parser("prompts",help="Build video prompt and (original only) one prompt per image");p.add_argument("manifest");p.add_argument("--out",required=True)
    args=parser.parse_args()
    try:
        if args.command=="inspect":
            if args.fps<=0 or not 0<=args.threshold<=1: raise ValueError("fps must be positive; threshold in 0..1")
            inspect(args)
        elif args.command=="validate": validate(load(args.manifest))
        elif args.command=="build": build(args)
        elif args.command=="prompts": prompts(args)
    except (ValueError,KeyError,OSError,TypeError) as e:
        parser.exit(2,f"Error: {e}\n")

if __name__=="__main__": main()
