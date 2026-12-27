# Audi S4 B8.5

A near-black European 2014 Audi S4 quattro sedan with left-hand drive, built for a 360° exterior view on a phone. The car has satin aluminium mirrors, black window surrounds, a smoked sunroof and 19-inch split-spoke wheels. The front brakes use 380 × 36 mm discs, and the cabin has Lunar Silver Alcantara inserts with black bolsters.

[**Download GLB**](https://raw.githubusercontent.com/manczakw/s4-b85-3d-model/main/s4_b85.glb) · [Blender source](https://raw.githubusercontent.com/manczakw/s4-b85-3d-model/main/s4_b85.blend) · [Download STL](https://raw.githubusercontent.com/manczakw/s4-b85-3d-model/main/s4_b85.stl) · [Dimensions and credits](MODEL.md) · [Apache 2.0](LICENSE)

The [STL](MODEL.md#stl-export) is full size in millimetres. It contains separate parts and open surfaces. Repair and scale the mesh before 3D printing.

![Front three-quarter view of the Audi S4 on a charcoal studio floor](renders/front-three-quarter.png)

![True side profile of the S4](renders/side.png)

![Rear three-quarter view showing the rear lights, boot lip and four exhaust tips](renders/rear-three-quarter.png)

| Front | Rear |
| --- | --- |
| ![Straight front](renders/front.png) | ![Straight rear](renders/rear.png) |

| Hood and grille | Rear bumper and trunk |
| --- | --- |
| ![Hood leading edge above the grille and headlamps](renders/hood.png) | ![Tail lamps and bumper corners above the four exhaust outlets](renders/rear-bumper.png) |

[Hood and fender joint in profile](renders/hood-seam.png) · [Hood edge over the front lamp](renders/hood-profile.png) · [Panel gap measurements](MODEL.md#lamps-and-bodywork) · [Rear quarter, wheel arch and fuel flap](renders/rear-quarter.png) · [Compare the grille and rear lamp dimensions with 2014 S4 studio photographs](MODEL.md#front-and-rear-proportions)

| European xenon headlamp | Split rear lamp |
| --- | --- |
| ![Headlamp with a recessed projector, bent light guide and clear prismatic corner](renders/headlamp.png) | ![Tail lamp showing two reflector rows, clear strip and boot seam](renders/tail-lamp.png) |

## Cabin and running gear

| Left-hand drive | Lunar Silver Alcantara and black leather |
| --- | --- |
| ![Dashboard and wheel from behind the front seats](renders/left-hand-drive.png) | ![Two-tone sport seats viewed through the cabin](renders/sport-seats.png) |

| Sport seat profile | Dashboard and selector |
| --- | --- |
| ![Alcantara shoulder and thigh panels with contrast stitching](renders/sport-seat-detail.png) | ![Instrument cluster, flat-bottom wheel and selector console](renders/cockpit.png) |

[S4 embossing](renders/seat-embossing.png) · [Rear bench](renders/rear-seats.png) · [Mirror cap and indicator](renders/mirror-cap.png) · [Mirror glass](renders/mirror-glass.png)

| 19-inch split-spoke wheel | 380 × 36 mm front disc and Akebono caliper |
| --- | --- |
| ![Gloss-black front wheel with ten split spokes and ring centre cap](renders/wheel.png) | ![Silver caliper and drilled disc seen through the spokes](renders/brakes.png) |

[Opposite front wheel](renders/opposite-wheel.png) · [Wheel measurements](MODEL.md#wheels-and-brakes) · [Rear silencer visibility](MODEL.md#exhaust-and-underbody)

![View from below showing the front of the car on the left, gearbox, transmission tunnel, rear differential and twin exhaust pipes](renders/underbody.png)

[Engine and gearbox](renders/engine-gearbox.png) · [Rear differential and silencers](renders/rear-drive.png) · [Exhaust tips at the diffuser](renders/exhaust.png) · [Modelling notes and references](MODEL.md#cabin-and-running-gear)

## Export checks

[Phone view at 360 × 235](renders/mobile.png) · [Full turn in 15° steps](renders/turn.png) · [Khronos validation report](validation.json)

All 29 previews use the [exported GLB](s4_b85.glb). The [panel notes](MODEL.md#lamps-and-bodywork) describe the painted gap beside each lamp and the curves of the wings, front bumper and boot lip. The gallery keeps the original camera angles, framing and studio lighting. Enable environment lighting in your viewer to see the reflections on the paint and glass.

## For AI agents

Read [AGENTS.md](AGENTS.md) for the modelling brief, reference dimensions, privacy rules and publication checks.

- Load [`s4_b85.glb`](s4_b85.glb) in apps. The model uses metres, with +Y up, +Z forward and +X to the driver’s left.
- Edit [`s4_b85.blend`](s4_b85.blend) and export a self-contained GLB. Preserve the [dimensions and wheel pivots](MODEL.md#measured-export).
- After each export, run the [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator), update [`validation.json`](validation.json) and render the [previews](renders/) from the GLB.
- Run `python3 tools/export_stl.py` before each push. Commit the matching STL. [GitHub Actions](.github/workflows/stl.yml) also rebuilds it on every push and checks the committed copy.

## License

Copyright 2026 [manczakw](https://github.com/manczakw).

The [Apache License, Version 2.0](LICENSE) covers the original Blender source, GLB and STL exports, textures, renders and documentation. You may use, modify and redistribute this work, including commercially, under its terms.

This is an independent project. The license grants no rights to Audi, Michelin, Zimmermann or Akebono trademarks or [third-party reference material](MODEL.md#author-references-and-rights).
