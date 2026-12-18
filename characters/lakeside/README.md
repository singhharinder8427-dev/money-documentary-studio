# Approved character style for every new video

![Approved detective](approved.png)

This is the owner's approved character reference. It takes precedence over File 07, earlier experiments and conflicting character guidance. The lake is an example environment. Backgrounds, the final detail pass and the motion prototype remain open.

## Drawing the cast

- Start with the flat crown, rounded lower cheeks, clear dark contours and a soft directional cheek highlight. Keep the visible warm shadow along the jaw. Match the catchlights and the white of the eyes. Use the actor's own complexion.
- Use a compact, structured torso, thin curved arms, small circular hands, straight narrow legs and rounded shoes. Keep silhouettes readable when reduced.
- Differentiate people with hair, face details, outfits, expressions and posture. Use the same drawing style for extras, including in 3D scenes. Reserve the brown gold-banded fedora, square glasses, charcoal trench coat, navy tie, magnifier and notebook combination for the detective. He remains the sole narrator.
- Compare each new character with this plate at full and thumbnail size. Check hands against props, feet against the ground and cheek lighting against the key light. Keep this reference unchanged unless the owner explicitly approves a replacement.

## Implementation

Use `from characters.lakeside.detective import draw_detective` from the repo root. Call `draw_detective(canvas, x, y, height)` on a Skia canvas. The anchor is between the shoes. Pass height in canvas units. This is the approved still pose. Future animation rigs and the existing cast renderer must be checked against it before sign-off. Legacy shots retain their original code.

Run `python characters/lakeside/verify.py` from the root to redraw and compare every pixel without writing to the reference. Tested with skia-python 144.1, Pillow 13.0.0 and numpy 2.5.5. Rasterizer changes can affect exact comparisons.
