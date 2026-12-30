# Vector drawing and laser cutting

<!-- syllabus-box: made by tools/build_coverage.py -->
??? note "Syllabus mapping"
    | Syllabus heading | Content on this page | Outcome |
    | --- | --- | --- |
    | Production and realisation | Choosing and using tools | DIT5-USE-01 |
    | Applying technology | Using tools and technologies safely | DIT5-SAF-01 |
    | Applying technology | Computer-aided design | DIT5-DEP-01 |
    | Applying technology | Computer-aided manufacturing | DIT5-DEP-01 |

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/tas/design-innovation-technology-7-10-2025/overview) when you write a program.
<!-- /syllabus-box -->

**A laser cutter follows the lines in your drawing with a very hot beam of light. If the drawing is accurate, the part is accurate.**

**Practice piece:** two pieces that press together at a right angle, without glue. **Time:** three lessons. **You need:** your laptop with [Adobe Illustrator or Inkscape](../start/your-laptop.md), a caliper, and 3 mm laser-safe plywood or MDF.

!!! warning "Laser cutter rules"
    - **Never leave it while it's cutting.** Stay and watch. Small flames can grow in seconds.
    - Extraction on before you start, and the lid closed for a few minutes after you finish.
    - Only cut materials that your teacher has approved.
    - **Never cut PVC (vinyl), Teflon or carbon fibre.** They give off dangerous fumes. If you don't know what a plastic is, don't cut it.
    - Don't stare at the cutting point.

    These follow [Stanford University's laser safety guidance](https://ehs.stanford.edu/wp-content/uploads/Laser-Cutters-Safety-Guidance.pdf). Your school's rules come first.

## Pixels and vectors

- A **raster** image is made of tiny squares (pixels), like a photo. Zoom in and it goes blocky.
- A **vector** drawing is made of lines and curves that the computer stores as maths. Zoom in as far as you like and it stays sharp.

The laser needs **vectors** to cut, because it needs a path to follow. It can engrave either kind.

## Cut, score, engrave

![A sheet seen from the side. A cut goes all the way through. A score is a thin line on the top. An engraving is a wide, shallow area.](../images/workshops/laser-modes.svg)

| Setting | What it does | Use it for |
| --- | --- | --- |
| **Cut** | Goes all the way through | The outline and holes |
| **Score** | Marks a thin line | Fold lines, fine drawings |
| **Engrave** | Burns away an area, back and forth like a printer | Text, logos, shading |

The machine tells them apart by **line colour**. Your teacher will show you which colours your cutter uses.

## Kerf: the missing sliver

The beam burns away a thin strip of material. Its width is called the **kerf**, and it's often between 0.1 and 0.3 mm. So holes come out slightly **bigger** than you drew them, and parts come out slightly **smaller**.

![A slot drawn three millimetres wide. The laser removes half of the kerf on each side of the line, so the finished slot is wider than the drawing.](../images/workshops/kerf.svg)

If you draw a 3.0 mm slot for 3.0 mm plywood, it will be loose. For a tight fit, draw the slot narrower.

**Slot to draw = material thickness − kerf**

???+ example "Worked example: finding the slot size"
    1. Measure your sheet with a caliper. "3 mm" plywood is often thinner or thicker. This one is **2.9 mm**.
    2. The class test cut shows that the kerf is **0.2 mm**.
    3. Slot to draw = 2.9 − 0.2 = **2.7 mm**.
    4. Cut a test piece with slots of 2.6, 2.7 and 2.8 mm. Try them all, and use the one that fits best.

!!! misconception "Common mix-up"
    **Wrong idea:** The computer says 3.00 mm, so the slot will be 3.00 mm.

    **Actually:** The drawing is where the middle of the beam goes. The real size depends on the kerf, the material and even the day. Always do a test cut.

## Drawing your file

These steps work in both Illustrator and Inkscape.

1. Set the page to **millimetres**, and to the size of your sheet.
2. Draw the shapes. Type exact sizes. Don't drag them by eye.
3. Use **snapping** so that lines join. A gap means the part won't come free.
4. Delete doubled lines, or the laser will cut the same path twice and burn it.
5. Turn text into **paths** (Illustrator calls this **Create Outlines**), so that the letters don't change on another computer.
6. Pack your parts close together to save material, but leave a few millimetres between them.
7. Save it with a version number.

New to Inkscape? This [guide to preparing laser files](https://www.sculpteo.com/en/prepare-your-file-laser-cutting/prepare-your-model-laser-cutting-inkscape/) goes through each setting. Its sheet sizes are for a different machine, so use your school's sizes.

## Practice piece

1. Measure your sheet in three places.
2. Draw two rectangles, 60 × 40 mm. Give each one a slot from the edge to the middle, 20 mm long.
3. Work out the slot width from the kerf.
4. Engrave your initials on one piece.
5. Show your teacher the file, then cut it with them.
6. Press the pieces together. They should hold when you pick up one side, and come apart by hand.

**Harder:** make a small open box with finger joints on every edge.

## Sign-off

- [ ] I can name three materials that must never go in the laser, and say why.
- [ ] My file is in millimetres, with no gaps or doubled lines.
- [ ] I can explain kerf using my own two pieces.
- [ ] My pieces hold together without glue.
- [ ] I stayed with the machine for the whole cut.
