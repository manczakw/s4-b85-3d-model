# Audi S4 B8.5 model notes

The [GLB](s4_b85.glb) represents a 2014 US sedan. The [Blender 4.5.4 LTS file](s4_b85.blend) keeps separate body, glazing, trim, lamps, cabin and wheel assemblies with packed images. The built-in glTF exporter combines stationary surfaces for the mobile file. The four named wheels retain their hub origins.

## Measured export

| Property | Result |
| --- | --- |
| Length × body width × height | 4,716 × 1,826 × 1,406 mm, rounded to the nearest millimetre |
| Width including mirrors | 2,040 mm |
| Wheelbase and tracks | 2,811 mm wheelbase, 1,552 mm front track, 1,539 mm rear track |
| Overhangs | 868 mm front, 1,037 mm rear |
| Geometry | 98,806 triangles, 74,360 exported vertices, 44 draw calls |
| GLB | 3,383,520 bytes, glTF 2.0, no extensions or external files |
| Materials | 20 metallic-roughness finishes including paint, smoked glass, lacquer, mirror glass, satin aluminium, polished trim, prismatic reflectors, clear lenses, light guides, leather, rims, tyres, rotors and calipers |
| Embedded images | Two 1,024 × 512 PNGs for lamp colours and prism normals, two 1,024 × 256 PNGs for tyre colour and tread normals, one 1,024 × 128 PNG for machined steel and drill marks |

The GLB uses metres, right-handed axes, +Y up and +Z forward. Rotate the root around Y. Its origin lies on the ground midway between the bumpers. Each tyre reaches Y = 0. Wheel coordinates below are in metres, with left and right as seen from the driver's seat.

| Hubs | X for left / right | Y | Z |
| --- | --- | --- | --- |
| `Wheel_FL`, `Wheel_FR` | −0.776 / +0.776 | 0.332 | +1.490 |
| `Wheel_RL`, `Wheel_RR` | −0.7695 / +0.7695 | 0.332 | −1.321 |

## Lamps and bodywork

The US headlamps have a recessed projector, a sloping inner reflector, a bent daytime running light and an amber side marker. The rear lights split along the boot opening. Each half has a red guide, two reflector rows and a clear reverse section. The curved covers sit over the optics. Separate colour and normal maps describe the fine fluting so the surface responds to the viewer’s lighting. These textures were generated for this model.

The bonnet creases widen toward the windscreen. The grille carries narrow horizontal highlights and smaller rings. Broader rear bumper corners frame the diffuser, with the exhaust pairs set farther apart. The plate recess is deliberately empty.

## Checks and limitations

[Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) 2.0.0-dev.3.10 returned [zero errors, warnings, infos and hints](validation.json). A separate geometry check found no zero-area triangles or reversed vertex normals relative to face winding. Textured faces retain their UVs and both normal maps have tangents. The thin reflector and diffuser surfaces render on both sides to keep their edges visible at grazing angles. The GLB contains no lights, camera, floor or animation.

Blender reopened the GLB in a clean scene and measured its bounds. The [orbit check](renders/turn.png) covered 24 views. The [opening view](renders/mobile.png) uses about 38° from head-on and 11° above horizontal. The front and rear views use a centred long lens at 1.17° elevation to keep the opposite end of the car out of sight. The side view is orthographic. No handset performance measurement is available.

The panel contours, paint shade, lamps, brake sizes, 664 mm tyre diameter and sport-seat interior are visual approximations. Fine reflections can ripple around the bumper corners. The windows and lamp covers use alpha blending, so reflections and visibility through overlapping panes vary by viewer. Door seams and the underside are simplified. Brake drilling is textured. This model is for exterior viewing and has no mechanical fit specification.

## Author, references and rights

Model direction by [manczakw](https://github.com/manczakw). Original mesh, texture maps and renders made with OpenAI Codex and Blender. The project owner can edit the source and bundle the GLB in the intended private application. This repository grants no general redistribution licence for the new model. Audi names and emblems belong to their respective owners. This is an independent visualisation.

- [Audi of America dimension drawing, page 4](https://www.audiworld.com/wp-content/uploads/2014/03/13S4_specs.pdf#page=4) and [Audi A4/S4 sedan outline](https://www.audi.com/de/publikationen/weitere/audi-a4-sedan-2012-4d-gd-en-1959/download) guided scale, wheel centres, roof and glass.
- [Audi of America facelift description, page 2](https://www.audiworld.com/wp-content/uploads/2014/03/13S4_pr.pdf#page=2) guided the bonnet, clipped grille corners, angular intakes and rectangular fog lamps. [TrueCar exterior views](https://www.truecar.com/overview/audi/s4/2014/), [front view](https://crdms.images.consumerreports.org/c_lfill%2Cw_768%2Cq_auto%2Cf_auto/prod/cars/chrome/white/2014AUD009b_640_05) and [rear view](https://static.tcimg.net/vehicles/exterior_spin/193dbcfbea2870a9/2014-Audi-S4.jpg) guided the contours.
- [US xenon headlamp assembly](https://citymotorsparts.com/shop/headlight-assemblies/2013-2016-audi-s4-b8-front-left-side-light-headlight-xenon-8k0941005e-oem-note/), [Hella rear pair](https://www.ebay.com/itm/364918424840) and [inner rear lamp](https://www.ebay.com/itm/286120297290) informed the housing shapes, light guides and reflector layout. The product photos were visual references only.
- Michael Chen, [Audi S4 B8](https://3dprintedcarpart.com/parts/audi-s4-b8), [original listing](https://www.thingiverse.com/thing:6133897). The supplied archive credits Chen and specifies Creative Commons Attribution (CC BY) without a version. The B8 STL served as a dimensional cross-check for the bonnet and rear taper. The bumpers and lighting follow the facelift. No source triangles or images are included.
- The [Cults B8 gallery](https://cults3d.com/en/3d-model/game/audi-s4-b8) provided a visual detail reference. No paid model or third-party texture was used.
