# Working on the Audi S4 B8.5

Maintain an original 2014 European Audi S4 quattro saloon for a touch-controlled, full 360° view on a phone. It has left-hand drive, a supercharged 3.0 TFSI V6 and seven-speed S tronic. This is a visual model with customised wheels and brakes. [MODEL.md](MODEL.md) records measured results, reference links, limitations and attribution.

## Preserve the shape

Work on one area at a time. Compare the silhouette, wheel centres and overhangs before adding detail. Match front, rear, side and three-quarter photographs of the facelift saloon. Use the same camera and lighting for before and after comparisons. Check the actual geometry when a reflection or seam looks wrong.

- Start with the [Audi dimensions](MODEL.md#measured-export). Length, body width and height are 4,716 × 1,826 × 1,406 mm. Width across mirrors is 2,040 mm. Wheelbase is 2,811 mm. Front and rear overhangs are 868 and 1,037 mm.
- Preserve the low four-door silhouette, gently arched roof, slim pillars, separate short boot and discreet lip. Keep the shoulder line through the handles, recessed lower doors, rounded wings and natural arch gaps. Avoid boxy bumper corners, exaggerated lowering or camber. Exclude estate, coupé, B9 and RS bodywork.
- Use pre-facelift B8 references only for shared dimensions and fine detail. The [facelift references](MODEL.md#author-references-and-rights) govern the bonnet, clipped grille corners, bumper intakes, fog lamps, light housings, mirror repeaters and rear trim. Use US photos only for common proportions.
- Keep the middle of the **bonnet joint** straight in both the plan and the side view for about 523 mm above the front wheel. Put the bends at the windscreen and headlamp. Check both wings from the front three-quarter angle against the S4 saloon drawing on page 63 of the German catalogue. The joint is separate from the two creases and the upper silhouette. Roll the leading edge down to follow the grille and lens gaskets. Leave only a short painted bridge at the grille corners. Avoid a continuous bumper shelf. Check [joint heights and clearances](MODEL.md#lamps-and-bodywork).
- Keep the dark single-frame grille with horizontal bars, silver rings, red and silver S4 badge on the viewer’s left, S4 lower intakes, rectangular fog lights and V6T wing badges. Avoid RS honeycomb. Check the [matched front and rear projections](MODEL.md#front-and-rear-proportions) before resizing the grille or tail lamps. Current overall grille size is 834 × 436 mm. Each complete rear lamp spans 460 × 156 mm.
- Model EU bi-xenon projectors, bent white running lights, silver edges and clear corner optics. No illuminated or painted amber position markers. Wrap the split red rear lamps around the quarters, with visible inner and outer optics, red guides, reflector rows and clear strips. Keep the boot rings, badge and wide blank plate recess.
- Sweep a broad reflection over the wings, rear door, wheel arch, fuel flap, rear quarter, lamp edges, bumper and diffuser. Correct ripples in the surface and normals. Preserve deliberate folds, panel gaps and lens boundaries.
- Use glossy, near-black metallic paint with subtle cool reflections and no visible glitter. The initial colour guide was sRGB `#17191D`. The current finish is near `#191B1F`. The exact paint code is unknown. Use satin aluminium mirror caps, dark supports, separate mirror glass, gloss-black window trim, tinted glazing and a closed smoked sunroof.

## Wheels, cabin and underside

- Use [four straight 19-inch wheels](MODEL.md#wheels-and-brakes) with ten slim curved split-spoke pairs, a shallow concave gloss-black face, five recessed bolts on a 112 mm circle, a valve stem and an upright four-ring centre cap. Keep the 255/35 R19 tyre markings readable on both sides. Measure 482.6 mm at the bead seats and 520 mm across the visible lip. The 255 × 664 mm casing preserves hub height and ground contact. Front and rear arch gaps are 32 and 38 mm in side elevation.
- Use **Zimmermann 100.3363.70** front dimensions, 380 mm diameter, 36 mm thickness, 52 mm overall height and 68 mm centre bore. These supersede earlier visual estimates. Preserve the stepped aluminium bell, brushed drilled track and silver six-piston Akebono-style caliper with angled lettering. The smaller 322.5 × 34 mm rear discs are estimates. Check both front assemblies for rim, spoke and disc interference. Avoid claims of mechanical compatibility.
- Retain the [two-tone sport interior](MODEL.md#cabin-and-running-gear). Sculpt pale Lunar Silver Alcantara shoulder wings, centre inserts, thigh supports, dark leather bolsters, contrast seams, integrated black restraints and S4 neck embossing. Carry the palette through the rear bench and door cards. Rear seams are inferred. Keep the flat-bottom steering wheel and instruments on the left, multi-function controls, two dials, vents, woven trim, selector, console and cup holders.
- Preserve the visible lower V6, oil pan, transmission, front final drive, propeller shaft, rear differential, half shafts, suspension, subframes, floor rails, shields, twin exhaust runs, resonators and rear silencers. Check [pipe routing and tip projection](MODEL.md#exhaust-and-underbody). From a level side view the silencer bodies tuck behind the bumper. They should remain visible underneath. Keep two short round rolled metal outlets per side following the black diffuser.

## Edit, export and review

1. Edit [s4_b85.blend](s4_b85.blend) in Blender 4.5 LTS. Pack resources. Keep body, glass, trim, lamps, seats, drivetrain, wheels, tyres and brakes editable. Use clean topology, smooth shading and standard Principled materials.
2. Export [s4_b85.glb](s4_b85.glb) as a complete self-contained glTF 2.0 binary. Use metres, right-handed axes, +Y up, +Z forward and +X to the driver’s left. Centre the root on the ground midway between the bumpers. Tyres meet Y = 0. Keep named front and rear wheel nodes at the [hub coordinates](MODEL.md#measured-export). Bake rotation and scale. Leave stationary assemblies separate from the wheel pivots.
3. Preserve indexed triangles, 16-bit indices, packed positions, normals, texture coordinates and normal-map tangents. Use standard metallic-roughness materials with embedded images. No external files, required extensions, custom shaders, Draco, Meshopt, scripts, cameras, scene lights, ground or animation. Aim for 60–100k triangles, under 10 MB, 12–20 materials and 1K maps, up to 2K for an atlas. The current 24 finishes preserve fabric, stitching, instruments and trim. Document trade-offs.
4. Run the [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) locally and refresh [validation.json](validation.json). Reimport into a clean scene. Check dimensions, pivots, tyres, symmetry, winding, normals, UVs, clearances, transparency and clipping. Inspect every 15° around the car. Report tests, failures, unverified details and any performance limits honestly.
5. Refresh the [README](README.md) previews from the **exported GLB**. Use neutral studio lights, a charcoal background, soft reflections and contact shadows. Show the nose pointing left at about 38° from head-on and 11° above horizontal. Include an orthographic side, centred front and rear, rear three-quarter, 360 × 235 mobile view, 24-frame contact sheet and detail views of all changed areas. Preserve published filenames and verify every link.

## Before every push

Run these commands from the repository root with Python 3. The exporter uses the standard library.

```sh
python3 tools/export_stl.py
python3 tools/export_stl.py --check
git diff --check
```

- Commit [s4_b85.stl](s4_b85.stl) with the matching GLB. The STL is a full-size, Z-up reference in millimetres. Materials and textures are lost. It needs preparation before printing. Identical inputs produce identical bytes, so a fresh export may have no Git diff.
- For local checks, enable the reviewed [pre-push hook](.githooks/pre-push) with `git config --local core.hooksPath .githooks` in a dedicated clone without existing hooks. It re-exports each outgoing branch tip in memory and rejects a missing or stale STL. [The push workflow](.github/workflows/stl.yml) independently exports, uploads a fresh STL artifact and compares it with the tracked file.
- Update the Markdown, measurements, public sources, licences and known limitations with each revision. Review the staged files, use small commits such as `fix(model): refine the bonnet joint` and push authorised changes to the dedicated model repository. Preserve other contributors’ work. Verify the published files against local hashes.
- Keep this public repository isolated. Use public account attribution and a GitHub no-reply address. Never include private photos, screenshots, identification numbers, plates, dealer details, names from private correspondence, location data, file paths, secrets, private repositories or chat transcripts. Check packed resources and strip render metadata. Keep photo comparisons local.
- Use original geometry and textures. Preserve [Apache 2.0](LICENSE), trademark notices and third-party credits. Treat linked galleries, third-party B8 meshes and private images as references only. No game rips, unlicensed geometry, redistributed reference archives or paid resources without prior approval.
