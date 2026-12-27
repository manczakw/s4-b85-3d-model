# Audi S4 B8.5 model notes

The [GLB](s4_b85.glb) represents a left-hand-drive 2014 European Audi S4 quattro sedan. The [Blender 4.5.4 LTS file](s4_b85.blend) keeps separate body, glazing, trim, lamps, cabin, drivetrain, exhaust and wheel assemblies with packed images. The editable master has 103,720 triangles and eight packed images. The mobile export simplifies narrow trim and small fittings, combines stationary surfaces and shares texture space. The four complete brake assemblies stay fixed in their arches. The four named wheels retain their hub origins.

## Measured export

| Property | Result |
| --- | --- |
| Length × body width × height | 4,716 × 1,826 × 1,406 mm, rounded to the nearest millimetre |
| Width including mirrors | 2,040 mm |
| Wheelbase and tracks | 2,811 mm wheelbase, 1,552 mm front track, 1,539 mm rear track |
| Overhangs | 868 mm front, 1,037 mm rear |
| Geometry | 99,994 triangles, 97,949 exported vertices, 47 draw calls |
| GLB | 4,457,668 bytes, glTF 2.0, no extensions or external files |
| Materials | 24 metallic-roughness finishes including paint, smoked glass, lacquer, mirror glass, satin aluminium, polished trim, prismatic reflectors, clear lenses, light guides, separate Alcantara and leather finishes, woven inlays, gauges, rims, tyres, rotors and calipers |
| Embedded images | Two 1,024 × 512 PNGs for lamp and metal colours and normals with the cabin textures on the colour page, two 1,024 × 256 PNGs for tyre colour and tread normals, one 1,024 × 128 PNG for machined steel, drill marks and caliper lettering |

The GLB uses metres, right-handed axes, +Y up and +Z forward. Rotate the root around Y. Its origin lies on the ground midway between the bumpers. Each tyre reaches Y = 0. Wheel coordinates below are in metres, with left and right as seen from the driver's seat.

| Hubs | X for left / right | Y | Z |
| --- | --- | --- | --- |
| `Wheel_FL`, `Wheel_FR` | +0.776 / −0.776 | 0.332 | +1.490 |
| `Wheel_RL`, `Wheel_RR` | +0.7695 / −0.7695 | 0.332 | −1.321 |

## STL export

[Download the binary STL](s4_b85.stl) for geometry inspection. The exporter reads the published GLB, applies the wheel translations and maps each point to `(X, −Z, Y) × 1000`. Set the import unit to millimetres. The nose points toward −Y and Z is up. The full-size car measures 4,716 × 2,040 × 1,406 mm including mirrors. The file contains 99,994 triangles in 4,999,784 bytes.

The STL preserves all surfaces, including cabin parts, glass and the underbody. It loses textures, transparency, materials and pivots. Thin panels and overlapping assemblies leave open and non-manifold edges. For printing, choose a scale, repair the mesh, add thickness where needed and check the result in a slicer.

Run `python3 tools/export_stl.py` to regenerate the file and `python3 tools/export_stl.py --check` to compare a fresh in-memory export with the committed copy in a clean checkout. See the [push instructions](AGENTS.md#before-every-push) for the local check and [automated exports](.github/workflows/stl.yml).

## Cabin and running gear

[The steering wheel and instruments](renders/left-hand-drive.png) sit on the vehicle’s left, towards +X when looking along +Z with +Y up. The wheel centre and driver’s seat centre are both about 0.39 m left of the centreline.

[Sculpted front sport seats](renders/sport-seats.png) have pale Alcantara centres that widen over the shoulders, black leather bolsters, twin contrast seams and [separate thigh pads](renders/sport-seat-detail.png). The integrated dark head restraints meet [embossed S4 neck panels](renders/seat-embossing.png). A custom texture gives the fabric a fine directional nap. [Audi’s A4/S4 catalogue, pages 46–49](https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf#page=46) guided the Lunar Silver and black combination. The [rear bench](renders/rear-seats.png) carries the two-tone treatment across three seats with a stowed armrest. Its cut lines are an interpretation. [The cockpit](renders/cockpit.png) includes a flat-bottom wheel with switch pads, two instrument dials, woven door inlays and a trimmed selector console.

The [tapered silver caps](renders/mirror-cap.png) sit on black stalks. An indicator strip follows the lower edge and a black gasket surrounds the [recessed glass](renders/mirror-glass.png).

### Wheels and brakes

The **255/35 R19** sidewall marking gives a nominal 255 mm section width and a sidewall height of 35% of that width. The 19-inch measurement runs across the bead seats inside the visible lip. See [Michelin’s sizing guide](https://business.michelin.co.uk/tyre-sizes) and [wheel anatomy](https://readywheels.com/resources/wheel-basics/).

| Measurement on the reopened GLB | Front | Rear |
| --- | ---: | ---: |
| Bead diameter | 482.6 mm | 482.6 mm |
| Visible outer lip diameter | 520 mm | 520 mm |
| Tyre width × diameter | 255 × 664 mm | 255 × 664 mm |
| Vertical gap from tread to paint at the hub centreline | 32 mm | 38 mm |

All four rims measure 19.000 inches at the bead seats. The outer lip spans 78.3% of the tyre diameter in side elevation. The nominal tyre diameter is 661.1 mm. Keeping the 332 mm hub height and ground contact adds 1.45 mm of radius to that estimate. These are geometric measurements on a static car.

Each [19-inch wheel](renders/wheel.png) has ten curved split-spoke pairs, a shallow concave face, recessed bolts, a valve stem and a ring centre cap. The five bolts sit on a 112 mm pitch circle.

The [front discs](renders/brakes.png) follow [Zimmermann 100.3363.70](https://www.autodoc.co.uk/zimmermann/8761328). Both measure 380 mm across the friction ring and 36 mm thick, with 52 mm overall height and a 68 mm centre bore. The stepped aluminium bell is modelled separately from the ring. The castings follow the shape of [Akebono six-piston calipers](https://www.killerbrakes.com/product/audi-rs4-b9-rs5-b9-q7-sq7-4m-caliper-adapter-bracket-akebono-6pots-d3507/). The silver castings have an angled, underlined Akebono mark. The rotor texture has a brushed wear track and 17 staggered groups of three holes. Both the [near side](renders/wheel.png) and [far side](renders/opposite-wheel.png) have upright centre rings and readable sidewall lettering. The modelled rear discs measure 322.5 mm. A clearance check at one-degree intervals through a full revolution found no contact between the front caliper and the wheel. These dimensions describe a visual customisation and do not establish parts compatibility.

### Exhaust and underbody

In the [Audi side photograph](https://hips.hearstapps.com/mtg-prod/65c64950500f16000887f8fa/2013-audi-s4-side.jpg), the lower corner rises from the rear wheel to a short bright exhaust outlet. The [rear three-quarter photograph](https://static.tcimg.net/vehicles/exterior_spin/5ad55a373cefae1b/2014-Audi-S4.jpg) shows a little metal beneath the tips. The model raises and tapers the silencer bodies, bends the pipes up to meet them and continues the black lower bumper around both corners. A 3 mm grid of horizontal rays on each side found no exposed silencer in the [true side view](renders/side.png). Both remain visible [from below](renders/rear-drive.png).

The [underside](renders/underbody.png) leaves the lower [V6 block, oil pan, transmission and front final drive](renders/engine-gearbox.png) visible. A propeller shaft runs through the tunnel to the [rear differential](renders/rear-drive.png). The model includes subframes, half shafts, suspension arms, floor rails, shields, two exhaust runs with resonators and a pair of rear silencers. [Audi’s 0B5 transmission overview](https://content.datarunners.net/content/SSP/950143.pdf#page=6) guided the drivetrain layout. An [aftermarket B8 S4 exhaust diagram, page 3](https://bd8ba3c866c8cbc330ab-7b26c6f3e01bf511d4da3315c66902d6.r6.cf1.rackcdn.com/PDF_8553_Audi_B8_S4_ECS_Valved_Exhaust_System_Installation_r4.pdf#page=3) informed the routing. The [four rolled tips](renders/exhaust.png) now follow the curve of the diffuser. At 361 mm above the ground the inner pair projects about 4 mm beyond the adjacent valance and the outer pair about 14 mm.

## Lamps and bodywork

The [European headlamps](renders/headlamp.png) pair a recessed xenon projector with a white LED running light. The unlit indicator window sits behind the guide. A separate clear, fluted corner and a narrow silver edge replace the amber side marker. The [rear lamps](renders/tail-lamp.png) split at the boot opening and retain their red guides, two reflector rows and clear sections. Original colour and normal maps give the prisms depth under changing light. The signal lamps are static.

The [bonnet edge](renders/hood.png) meets the top of the grille surround, dips at each upper corner and follows the headlamp gasket. The edge has a short return behind the trim. A short painted strip separates each lamp from the grille. In front elevation, the narrowest horizontal gap between the outlines measures about 34–35 mm on the mesh. The white light guides sit farther out. The [low three-quarter view](renders/hood-profile.png) shows how the light meets the front wing.

The [bonnet and wing joint](renders/hood-seam.png) curves away from the windscreen, runs straight for about 523 mm over the front wheel and bends down to the headlamp. The sides of the recessed gap follow the same straight line in plan and elevation. The rounded shoulders carry the paint reflection across the joint. The two higher creases in the bonnet remain separate. The centre peaks about 130 mm before the windscreen and drops 6 mm into the black seal.

| Measurement on the mesh | Baseline `516f761` | Current |
| --- | ---: | ---: |
| Height of the panel joint 190 mm behind the front axle | 841 mm | 860 mm |
| Height of the panel joint above the front axle | 825 mm | 838 mm |
| Height of the panel joint 460 mm ahead of the front axle | 748 mm | 749 mm |
| Centre rise in the first 100 mm behind the bonnet edge | 88 mm | 88 mm |
| Centre height above the ground at the front axle | 944 mm | 944 mm |

[Audi’s S4 saloon drawing on page 63](https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf#page=63) guided the crown and the joint. Following the [side photograph](https://images.hgmsites.net/hug/2013-audi-s4_100368188_h.jpg) alone had introduced an extra bend in the [front three-quarter view](renders/front-three-quarter.png). The drawing takes priority where the two references differ.

To check the exported GLB, sample the gap at 12 sections from 283 mm behind the axle to 236 mm ahead. Compare the centre of each section with the straight line through the first and last centres. The largest deviation fell from 21 mm to less than 0.01 mm on each side. The 523 mm span is a modelling choice estimated from the drawing.

Heights above are measured from the ground to the average position of the joint vertices in each section, with interpolation between sections. At 24 points from the centre of the bonnet to the outer lamp on one side, the upper edge of the joint sits within 1.4 mm of the nearest grille or headlamp surface in the model. These dimensions describe a visual fit. They are unsuitable for manufacturing.

The [front elevation](renders/front.png) follows the drawing at the windscreen pillars, upper wings, lamp brows and lower bumper corners. The shoulder widens smoothly into each wheel arch. The painted return below the intakes and the edge of the undertray follow one shallow sweep. The [rear view](renders/rear.png) shows the lower edge of the boot lip falling about 35 mm from the centre to each end. These curves are visual estimates from the drawing. The roof crown and rear window retain their previous shape.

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

The panel contours, paint shade, lamps, rear brake sizes, 664 mm tyre diameter and sport-seat interior are visual approximations. Narrow highlights can still change direction near the lamp corners, wheel lips, boot recess and diffuser. The bright reflection near the base of the windscreen comes from the opposite mirror in the studio view. The windows and lamp covers use alpha blending, so reflections and visibility through overlapping panes vary by viewer. Door seams, instruments and the floor structure are simplified. The engine and transmission show exterior casings only, with the splash cover omitted for visibility. Supports and pipe joints overlap where assemblies meet. Brake drilling, caliper and tyre lettering use original textures. Internal vents and floating fasteners are omitted. The instruments are static and the console switches are simplified. This model is for exterior viewing and has no mechanical fit specification.

## Author, references and rights

Model direction by [manczakw](https://github.com/manczakw). Original mesh, texture maps and renders made with OpenAI Codex and Blender.

The project's original work is licensed under the [Apache License, Version 2.0](LICENSE). Audi, Michelin, Zimmermann and Akebono names and marks belong to their respective owners. This independent visualisation grants no rights to those marks or to the reference materials listed below.

- [Audi of America dimension drawing, page 4](https://www.audiworld.com/wp-content/uploads/2014/03/13S4_specs.pdf#page=4) and [Audi A4/S4 sedan outline](https://www.audi.com/de/publikationen/weitere/audi-a4-sedan-2012-4d-gd-en-1959/download) guided scale, wheel centres, roof and glass.
- [Audi of America facelift description, page 2](https://www.audiworld.com/wp-content/uploads/2014/03/13S4_pr.pdf#page=2) guided the bonnet, clipped grille corners, angular intakes and rectangular fog lamps. [TrueCar exterior views](https://www.truecar.com/overview/audi/s4/2014/) and [rear view](https://static.tcimg.net/vehicles/exterior_spin/193dbcfbea2870a9/2014-Audi-S4.jpg) guided the contours.
- [European front elevation](https://hips.hearstapps.com/mtg-prod/65c91b3da7ec3c0008a56e20/2013-audi-s4-front-end.jpg) and [low three-quarter photograph](https://www.ausmotive.com/images2011/Audi-S4-facelift-06.jpg) guided the leading edge and the way the bonnet meets the headlamps.
- [Audi’s German A4/S4 catalogue](https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf#page=50) and the [front](https://www.audi4ever.com/galerie/bild/26782-audi-s4-standaufnahme/) and [rear](https://www.audi4ever.com/galerie/bild/26784-audi-s4-standaufnahme/) views of the European facelift sedan guided the trim, bonnet, shoulder and lamp finishes.
- The [facelift bi-xenon assembly](https://www.autewo.de/8k0941044c-8k0941006c-neu-audi-a4/s4/rs4-8k-bixenon-scheinwerfer-led-rechts), [D3S light](https://dm-autoteile.de/?a=17944&lang=eng), [Hella rear pair](https://www.ebay.com/itm/364918424840) and [inner rear lamp](https://www.ebay.com/itm/286120297290) informed the housing shapes and reflector layout. Product photos were visual references only.
- Michael Chen, [Audi S4 B8](https://3dprintedcarpart.com/parts/audi-s4-b8), [original listing](https://www.thingiverse.com/thing:6133897). The supplied archive credits Chen and specifies Creative Commons Attribution (CC BY) without a version. The B8 STL served as a dimensional cross-check for the bonnet and rear taper. The bumpers and lighting follow the facelift. No source triangles or images are included.
- The [Cults B8 gallery](https://cults3d.com/en/3d-model/game/audi-s4-b8) provided a visual detail reference. No paid model or third-party texture was used.
