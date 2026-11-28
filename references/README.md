# Retail infantry equipment study

Each plate shows the posed retail unit, an enlarged overhead view and a side view.
The header identifies the W3D skin, animation and frame.
The overhead and side views isolate equipment by mesh or pivot wherever the retail art provides one.
For hands-free poses, both views show the whole unit.
Use the [live game captures](../captures/) to check team color, lighting, muzzle flashes and how much equipment the body conceals.

## Silhouette guide

| Infantry | What to look for | Retail plates | Editable GLBs |
| --- | --- | --- | --- |
| Ranger, China Agent | Narrow blue-gray carbine, squared rear, tapered nose, elevated flashbang pose | [Carbine](usa/ranger.png), [launcher pose](usa/ranger-flashbang.png) | [Ranger](../models/FPRanger.glb), [Flashbang](../models/FPFlashbang.glb) |
| Burton | Deep receiver over a short box, small projecting barrel, olive top, separate knife and green charge pack | [Rifle](usa/burton.png), [knife](usa/burton-knife.png), [pack](usa/burton-pack.png) | [Burton](../models/FPBurton.glb), [BurtonKnife](../models/FPBurtonKnife.glb), [Charge](../models/FPCharge.glb) |
| Missile Defender, Tank Hunter | Thick end collars and tall offset sight on the US tube, narrow shaft and projecting conical tip on the Chinese tube | [Missile Defender](usa/missile-defender.png), [Tank Hunter](china/tank-hunter.png) | [Missile](../models/FPMissile.glb), [TankHunter](../models/FPTankHunter.glb) |
| Pathfinder, Jarmen Kell | Slim gun at the edge of Pathfinder's camouflage, brown rear block and alternating dark and light patches on Kell's rifle | [Pathfinder](usa/pathfinder.png), [Kell](gla/jarmen-kell.png) | [Pathfinder](../models/FPPathfinder.glb), [Kell](../models/FPKell.glb) |
| Red Guard, Minigunner | Thin silver blade projecting beyond the Red Guard muzzle, wide cluster of bright parallel barrels on the Minigunner | [Red Guard](china/red-guard.png), [Minigunner](china/minigunner.png) | [RedGuard](../models/FPRedGuard.glb), [Minigunner](../models/FPMinigunner.glb) |
| Rebel, Toxin Rebel | Short hanging magazine, tapered gray upper surface, paired cylinders above the toxin carrier's shoulders | [Rebel](gla/rebel.png), [Toxin Rebel](gla/toxin-rebel.png) | [Rebel](../models/FPRebel.glb), [Toxin](../models/FPToxin.glb) |
| RPG Trooper, Stinger Soldier | Narrow olive RPG tube with flared rear and pointed warhead, thick open-ended Stinger sleeve, extra tank on the campaign toxin carrier | [RPG](gla/rpg-trooper.png), [campaign toxin RPG](gla/campaign-toxin-rpg.png), [Stinger](gla/stinger-soldier.png) | [RPG](../models/FPRPG.glb), [ToxinRPG](../models/FPToxinRPG.glb), [Stinger](../models/FPStinger.glb) |
| Angry Mob | Short dark pistol, long upgraded rifle with curved magazine, irregular gray stone, amber bottle | [Pistol 01](gla/mob-pistol.png), [03](gla/mob-pistol-03.png), [05](gla/mob-pistol-05.png), [rock 02](gla/mob-rock.png), [04](gla/mob-rock-04.png), [bottle](gla/mob-molotov.png), [upgraded rifle](gla/mob-rifle.png) | [MobPistol](../models/FPMobPistol.glb), [MobRock](../models/FPMobRock.glb), [MobBottle](../models/FPMobBottle.glb), [MobRifle](../models/FPMobRifle.glb) |
| Hacker, Black Lotus, Secret Police | Green Hacker case with light interior and separate aerial, blue Lotus case with upright lid, older green Secret Police case | [Hacker](china/hacker.png), [Lotus](china/black-lotus.png), [Secret Police](china/secret-police.png) | [Hacker](../models/FPHacker.glb), [Lotus](../models/FPLotus.glb), [PoliceCase](../models/FPPoliceCase.glb) |
| Worker | Slender detector with pale search head, square-headed hammer, supply crate with contrasting top and stenciled sides | [Detector](gla/worker.png), [hammer](gla/worker-build.png), [crate](gla/worker-box.png) | [Worker](../models/FPWorker.glb), [WorkerMine](../models/FPWorkerMine.glb), [WorkerBuild](../models/FPWorkerBuild.glb), [Supply](../models/FPSupply.glb) |
| Pilot, Secret Service, Biohazard Technician | Small radio, closed case at thigh height, broad silver sprayer with narrower blue nozzle | [Radio](usa/pilot.png), [case](usa/secret-service.png), [sprayer](usa/biohazard-tech.png) | [Pilot](../models/FPPilot.glb), [Briefcase](../models/FPBriefcase.glb), [Tech](../models/FPTech.glb) |
| Officers, UN Soldier | Distinct US and CIA skins on the same firing rig, separate Chinese gun mesh, narrow light strip along the UN rifle | [US](usa/american-officer.png), [CIA](usa/cia-officer.png), [China](china/chinese-officer.png), [UN](usa/un-soldier.png) | [USAOfficer](../models/FPUSAOfficer.glb), [CIAOfficer](../models/FPCIAOfficer.glb), [ChinaOfficer](../models/FPChinaOfficer.glb), [UN](../models/FPUN.glb) |
| Terrorist, Hijacker, Saboteur, Ambassador | Torso pack, aerial and sleeve colors in standing poses, empty hands on the Ambassador | [Terrorist](gla/terrorist.png), [Hijacker](gla/hijacker.png), [Saboteur](gla/saboteur.png), [Ambassador](china/ambassador.png) | [Terrorist](../models/FPTerrorist.glb), [Hijacker](../models/FPHijacker.glb), [Saboteur](../models/FPSaboteur.glb), [Hands](../models/FPHands.glb) |
| Partisans | Two handheld pieces for 01 and one each for 02 and 03, with bright muzzle tips visible in the live game | [01](campaign/partisan-01.png), [02](campaign/partisan-02.png), [03](campaign/partisan-03.png) | [Partisan](../models/FPPartisan.glb), [Partisan2](../models/FPPartisan2.glb), [Partisan3](../models/FPPartisan3.glb) |

## Source and variants

Unit definitions come from the installed Zero Hour `INIZH.big` under `Data/INI/Object`.
Faction infantry files establish the normal equipment, general-specific files override skins or weapon sets, and `*MiscUnit.ini`, `CivilianUnit.ini` and `GC_*_GLAUnits.ini` supply campaign units.
The plates project the retail W3D triangles, skeleton transforms and atlas texels from `W3D.big`, `W3DZH.big`, `Textures.big` and `TexturesZH.big`.
They use orthographic cameras, nearest-neighbor sampling and a red house color.
The two equipment panels fit each item independently for inspection.

`Infa_ChinaInfantryMiniGunner` uses `NICNSCI_SKN.MINI01`.
The standard, Nuke and Tank Red Guards use `NICNSC_SKN`.
Infantry General Hacker and Lotus share their base-faction skins.
China Agent uses the Ranger skin.
`Chem_GLAInfantryTunnelDefender` keeps `UITUNF_SKN`.
`GC_Chem_GLAInfantryTunnelDefender` substitutes `UITUNFTOX_SKN`.
`GC_Slth_GLAInfantrySniper` shares the Pathfinder skin.
The timed charge, remote charge, sticky TNT and booby-trap objects have invisible deployed drawables in retail.
Burton's carried pack provides the visible reference for charge handling.
