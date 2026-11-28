# Zero Hour infantry equipment

This collection contains 41 editable infantry equipment models, their posed hands and a native Zero Hour archive.
Browse by faction, army or campaign unit in the [interactive catalog](https://woshibide.github.io/generals-FPV-weapons/).
In the [GeneralsX first-person build](https://github.com/woshibide/generals), select an infantry unit in single-player or skirmish and press **V** to see its equipment.

![Retail overhead views paired with the same units in first person](captures/overview.webp)

## Art study

- [Retail model plates](references/README.md) identify the W3D skin, animation and frame and isolate the equipment from above and in profile.
- Live skirmish sheets preserve each overhead and oblique camera frame at native resolution. Browse [USA](captures/usa), [China](captures/china), [GLA](captures/gla) and [campaign infantry](captures/campaign).
- [First-person captures](captures/first-person) show the replacements at 4:3, with [widescreen views](captures/first-person/widescreen) and [skirmish actions](captures/first-person/skirmish).
- The Angry Mob is selected as a group in retail. [Individual member previews](captures/first-person/mob) use the game camera to show each member's equipment.
- [Model gallery](models/gallery.png) and [editable GLBs](models) show the complete set with posed hands.

The Red Guard’s slender teal rifle carries a bright bayonet, while Infantry General’s Minigunner has three silver barrels with dark gaps between them. [Minigunner close-up](models/minigunner-detail.png)
The Missile Defender’s squared collar, Tank Hunter’s pointed nose and Stinger Soldier’s broad grey tube distinguish three launcher silhouettes.
General and campaign variants share a model when they use the same retail artwork.
The study plates and game captures show Electronic Arts’ retail unit artwork.
The retail view leaves some surfaces hidden behind the hands or facing the ground.
Those surfaces, grips and sleeves were interpreted for the closer camera using faceted geometry and an original pixel palette.

## Edit and rebuild

Open a GLB from `models/` in Blender to edit its named mesh parts and embedded color atlas.
In Blender, +Y points forward and +Z points up.
Rifles place the origin on the sight line at the stock, and terminals use the hinge.
The build writes the models and their textures to [GeneralsXFirstPerson.big](GeneralsXFirstPerson.big), which Zero Hour installs beside its executable.

With Blender 5.3 and ImageMagick available, run from the repository root.

```sh
git clone https://github.com/OpenSAGE/OpenSAGE.BlenderPlugin.git build/first-person-exporter
git -C build/first-person-exporter checkout 53d77d38bb39b6aa2414ebfe092fc2a1c3cee1db
git -C build/first-person-exporter submodule update --init --recursive
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python tools/build_first_person_art.py -- build/first-person-exporter
```

## Preview the catalog

From the asset repository root, build the Jinja2 pages and serve the output locally.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r site/requirements.txt
.venv/bin/python site/build.py
.venv/bin/python -m http.server --directory _site 8000
```

Open `http://localhost:8000/`.
Edit `site/catalog.json` for unit descriptions, roster membership and study links.
GitHub Pages builds from `main`.
