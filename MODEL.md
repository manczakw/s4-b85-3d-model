# Audi S4 B8.5 model notes

The [GLB](s4_b85.glb) represents a left-hand-drive 2014 European Audi S4 quattro sedan. The [Blender 4.5.4 LTS file](s4_b85.blend) keeps separate body, glazing, trim, lamps, cabin, drivetrain, exhaust and wheel assemblies with packed images. The built-in glTF exporter combines stationary surfaces for the mobile file. The four named wheels retain their hub origins.

## Measured export

| Property | Result |
| --- | --- |
| Length × body width × height | 4,716 × 1,826 × 1,406 mm, rounded to the nearest millimetre |
| Width including mirrors | 2,040 mm |
| Wheelbase and tracks | 2,811 mm wheelbase, 1,552 mm front track, 1,539 mm rear track |
| Overhangs | 868 mm front, 1,037 mm rear |
| Geometry | 99,900 triangles, 90,548 exported vertices, 47 draw calls |
| GLB | 4,128,588 bytes, glTF 2.0, no extensions or external files |
| Materials | 22 metallic-roughness finishes including paint, smoked glass, lacquer, mirror glass, satin aluminium, polished trim, prismatic reflectors, clear lenses, light guides, separate Alcantara and leather finishes, rims, tyres, rotors and calipers |
| Embedded images | Two 1,024 × 512 PNGs for lamp and metal colours and normals, two 1,024 × 256 PNGs for tyre colour and tread normals, one 1,024 × 128 PNG for machined steel, drill marks and caliper lettering |

The GLB uses metres, right-handed axes, +Y up and +Z forward. Rotate the root around Y. Its origin lies on the ground midway between the bumpers. Each tyre reaches Y = 0. Wheel coordinates below are in metres, with left and right as seen from the driver's seat.

| Hubs | X for left / right | Y | Z |
| --- | --- | --- | --- |
| `Wheel_FL`, `Wheel_FR` | +0.776 / −0.776 | 0.332 | +1.490 |
| `Wheel_RL`, `Wheel_RR` | +0.7695 / −0.7695 | 0.332 | −1.321 |

## Cabin and running gear

[The steering wheel and instruments](renders/left-hand-drive.png) sit on the vehicle’s left, towards +X when looking along +Z with +Y up. The wheel centre and driver’s seat centre are both about 0.39 m left of the centreline. The [front sport seats](renders/sport-seats.png) and [rear bench](renders/rear-seats.png) use pale Lunar Silver inserts, black leather bolsters, pale edging and separate head restraints. [Audi’s A4/S4 catalogue, pages 46–49](https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf#page=46) guided the two-tone Alcantara and leather combination and mirror details. The [tapered silver caps](renders/mirror-cap.png) sit on black stalks. An indicator strip follows the lower edge and a black gasket surrounds the [recessed glass](renders/mirror-glass.png).

Each [19-inch wheel](renders/wheel.png) has ten curved split-spoke pairs, a shallow concave face, recessed bolts, a valve stem and a ring centre cap. The [front brakes](renders/brakes.png) take their scale from the 375 mm option in [Audi’s Q7 chassis guide, page 23](https://content.datarunners.net/content/SSP/994633AG.pdf#page=23) and their shape from [Akebono six-piston calipers](https://www.killerbrakes.com/product/audi-rs4-b9-rs5-b9-q7-sq7-4m-caliper-adapter-bracket-akebono-6pots-d3507/). The rear brakes are smaller. This custom appearance makes no claim about parts compatibility.

The [underside](renders/underbody.png) leaves the lower [V6 block, oil pan, transmission and front final drive](renders/engine-gearbox.png) visible. A propeller shaft runs through the tunnel to the [rear differential](renders/rear-drive.png). The model includes subframes, half shafts, suspension arms, floor rails, shields, two exhaust runs with resonators and a pair of rear silencers. [Audi’s 0B5 transmission overview](https://content.datarunners.net/content/SSP/950143.pdf#page=6) guided the drivetrain layout. An [aftermarket B8 S4 exhaust diagram, page 3](https://bd8ba3c866c8cbc330ab-7b26c6f3e01bf511d4da3315c66902d6.r6.cf1.rackcdn.com/PDF_8553_Audi_B8_S4_ECS_Valved_Exhaust_System_Installation_r4.pdf#page=3) informed the routing. The [four rolled tips](renders/exhaust.png) now follow the curve of the diffuser. At 361 mm above the ground the inner pair projects about 4 mm beyond the adjacent valance and the outer pair about 14 mm.

## Lamps and bodywork

The [European headlamps](renders/headlamp.png) pair a recessed xenon projector with a white LED running light. The unlit indicator window sits behind the guide. A separate clear, fluted corner and a narrow silver edge replace the amber side marker. The [rear lamps](renders/tail-lamp.png) split at the boot opening and retain their red guides, two reflector rows and clear sections. Original colour and normal maps give the prisms depth under changing light. The signal lamps are static.

The [bonnet edge](renders/hood.png) meets the top of the grille surround, dips at each upper corner and follows the headlamp gasket. The edge has a short return behind the trim. The inner tips of the clear covers extend toward the grille while the white light guides sit farther out. The [low three-quarter view](renders/hood-profile.png) shows how the light meets the front wing.

The [bonnet and wing joint](renders/hood-seam.png) drops from the windscreen, flattens over the axle, then turns down to the headlamp. A recessed channel with rolled edges replaces the old line on the surface. The two higher creases in the bonnet remain separate. The centre peaks about 130 mm before the windscreen and drops 6 mm into the black seal.

| Measurement on the mesh | Previous `6f0a995` | Current |
| --- | ---: | ---: |
| Height of the panel joint 190 mm behind the front axle | 884 mm | 841 mm |
| Height of the panel joint above the front axle | 861 mm | 825 mm |
| Height of the panel joint 460 mm ahead of the front axle | 763 mm | 748 mm |
| Centre rise in the first 100 mm behind the bonnet edge | 86 mm | 88 mm |
| Centre height above the ground at the front axle | 944 mm | 944 mm |

[Audi’s saloon plan and elevation](https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf#page=63) guided the crown. The [side photograph](https://images.hgmsites.net/hug/2013-audi-s4_100368188_h.jpg) guided the joint. The side check uses a perspective camera aligned to the wheelbase and front hub. Heights above are measured from the ground to the average position of the joint vertices in each section, with interpolation between sections. At 24 points from the centre of the bonnet to the outer lamp on one side, the upper edge of the joint sits within 1.4 mm of the nearest grille or headlamp surface in the model. These dimensions describe a visual fit. They are unsuitable for manufacturing.

The [rear quarter](renders/rear-quarter.png) follows a continuous curve from the rear door into the wheel flare. The handle, door gap, fuel flap and outer bumper seam follow this surface. Smooth shading normals carry the reflections around the front wings, over the outer rear lamps and across the [rear bumper](renders/rear-bumper.png). The rear bumper keeps its original panel shape and crease.

The European references also guided the mirror repeaters, wing and boot emblems and wide rear plate recess. Both plate positions are blank. The black 19-inch wheels, drilled brake finish, black surrounds and four round exhaust tips are custom styling choices.

## Front and rear proportions

The [2014 front photograph](https://crdms.images.consumerreports.org/c_lfill%2Cw_768%2Cq_auto%2Cf_auto/prod/cars/chrome/white/2014AUD009b_640_05) and [matching rear photograph](https://crdms.images.consumerreports.org/c_lfill%2Cw_768%2Cq_auto%2Cf_auto/prod/cars/chrome/white/2014AUD009b_640_06) hosted by Consumer Reports guided the proportions. These US studio frames provide scale references only. The cameras approximate each photograph using the roof, tyre contact and body width. Both model revisions use the same camera for each comparison. The light housings include both halves on one side of the car.

| Projected size at 640 × 480 | Photo estimate | Earlier model `ee50436` | Current model |
| --- | ---: | ---: | ---: |
| Grille including surround | 262 × 137 px | 282 × 155 px | 262 × 138 px |
| One rear lens assembly | 134 × 48 px | 147 × 59 px | 136 × 47 px |
| Span across both rear lamps | 476 px | 504 px | 478 px |

These are projected bounds rounded to whole pixels. The camera settings and the edges of dark trim in the photographs are estimates. The new grille measures 834 × 436 mm across its outer bounds. Each rear lens spans 460 × 156 mm in the transverse and vertical directions. Those are model measurements only.

## Checks and limitations

[Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) 2.0.0-dev.3.10 returned [zero errors, warnings, infos and hints](validation.json). A separate geometry check found no zero-area triangles or reversed vertex normals relative to face winding. Textured faces retain their UVs and both normal maps have tangents. The thin reflector and diffuser surfaces render on both sides to keep their edges visible at grazing angles. The GLB contains no lights, camera, floor or animation.

Blender reopened the GLB in a clean scene and measured its bounds. The [orbit check](renders/turn.png) covered 24 views. The [opening view](renders/mobile.png) uses about 38° from head-on and 11° above horizontal. The [front](renders/front.png) and [rear](renders/rear.png) use centred perspective views. The front camera sits 14.4 m from the model origin at a height of 0.956 m. The rear camera sits 11.4 m away at 1.083 m. Both aim at a height of 0.72 m. The side view is orthographic. No handset performance measurement is available.

The panel contours, paint shade, lamps, brake sizes, 664 mm tyre diameter and sport-seat interior are visual approximations. Narrow highlights can still change direction near the lamp corners, wheel lips, boot recess and diffuser. The bright reflection near the base of the windscreen comes from the opposite mirror in the studio view. The windows and lamp covers use alpha blending, so reflections and visibility through overlapping panes vary by viewer. Door seams, instruments and the floor structure are simplified. The engine and transmission show exterior casings only, with the splash cover omitted for visibility. Supports and pipe joints overlap where assemblies meet. Brake drilling and lettering are textured. The calipers share the wheel assemblies for static viewing. This model is for exterior viewing and has no mechanical fit specification.

## Author, references and rights

Model direction by [manczakw](https://github.com/manczakw). Original mesh, texture maps and renders made with OpenAI Codex and Blender. The project owner can edit the source and bundle the GLB in the intended private application. This repository grants no general redistribution licence for the new model. Audi names and emblems belong to their respective owners. This is an independent visualisation.

- [Audi of America dimension drawing, page 4](https://www.audiworld.com/wp-content/uploads/2014/03/13S4_specs.pdf#page=4) and [Audi A4/S4 sedan outline](https://www.audi.com/de/publikationen/weitere/audi-a4-sedan-2012-4d-gd-en-1959/download) guided scale, wheel centres, roof and glass.
- [Audi of America facelift description, page 2](https://www.audiworld.com/wp-content/uploads/2014/03/13S4_pr.pdf#page=2) guided the bonnet, clipped grille corners, angular intakes and rectangular fog lamps. [TrueCar exterior views](https://www.truecar.com/overview/audi/s4/2014/) and [rear view](https://static.tcimg.net/vehicles/exterior_spin/193dbcfbea2870a9/2014-Audi-S4.jpg) guided the contours.
- [European front elevation](https://hips.hearstapps.com/mtg-prod/65c91b3da7ec3c0008a56e20/2013-audi-s4-front-end.jpg) and [low three-quarter photograph](https://www.ausmotive.com/images2011/Audi-S4-facelift-06.jpg) guided the leading edge and the way the bonnet meets the headlamps.
- [Audi’s German A4/S4 catalogue](https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf#page=50) and the [front](https://www.audi4ever.com/galerie/bild/26782-audi-s4-standaufnahme/) and [rear](https://www.audi4ever.com/galerie/bild/26784-audi-s4-standaufnahme/) views of the European facelift sedan guided the trim, bonnet, shoulder and lamp finishes.
- The [facelift bi-xenon assembly](https://www.autewo.de/8k0941044c-8k0941006c-neu-audi-a4/s4/rs4-8k-bixenon-scheinwerfer-led-rechts), [D3S light](https://dm-autoteile.de/?a=17944&lang=eng), [Hella rear pair](https://www.ebay.com/itm/364918424840) and [inner rear lamp](https://www.ebay.com/itm/286120297290) informed the housing shapes and reflector layout. Product photos were visual references only.
- Michael Chen, [Audi S4 B8](https://3dprintedcarpart.com/parts/audi-s4-b8), [original listing](https://www.thingiverse.com/thing:6133897). The supplied archive credits Chen and specifies Creative Commons Attribution (CC BY) without a version. The B8 STL served as a dimensional cross-check for the bonnet and rear taper. The bumpers and lighting follow the facelift. No source triangles or images are included.
- The [Cults B8 gallery](https://cults3d.com/en/3d-model/game/audi-s4-b8) provided a visual detail reference. No paid model or third-party texture was used.
