# 3D printing

<!-- syllabus-box: made by tools/build_coverage.py -->
??? note "Syllabus mapping"
    | Syllabus heading | Content on this page | Outcome |
    | --- | --- | --- |
    | Idea generation and development | Refining through iteration | DIT5-EVL-01 |
    | Production and realisation | Building and testing prototypes | DIT5-DEP-01 |
    | Production and realisation | Choosing and using tools | DIT5-USE-01 |
    | Applying technology | Computer-aided manufacturing | DIT5-DEP-01 |

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/tas/design-innovation-technology-7-10-2025/overview) when you write a program.
<!-- /syllabus-box -->

**A 3D printer builds a part from thin layers of melted plastic, from the bottom up. Good prints come from good choices before you press start.**

**Practice piece:** a clip that fits a real part, improved once. **Time:** three lessons, plus printing time. **You need:** a 3D model (see [3D modelling](3d-modelling.md)), a slicer program (we use [OrcaSlicer](../start/your-laptop.md)), and a 3D printer.

!!! warning "Printer rules"
    - The nozzle is hot enough to burn you badly, often over 200 °C. The bed is hot too.
    - Don't reach in while it's moving.
    - Let the bed cool, then remove the part. Keep your other hand out of the way of the scraper.
    - Stay for the first layer. If that sticks, the rest usually works.

## From model to part

A **slicer** is a program that cuts your model into layers and plans the path for the nozzle. We use **OrcaSlicer**, because it already has settings for our printers.

![Five steps in a row: import the STL or 3MF file, turn it the best way up, add supports if it needs them, slice and fix warnings, then export the G-code.](../images/workshops/slicer-steps.svg)

1. **Export** your model from your 3D modelling program as an **STL** or **3MF** file.
2. Open OrcaSlicer. Choose your **printer** and the **plastic** (filament) that's loaded in it.
3. **Import** your file, or drag it onto the plate.
4. Turn the part the right way up (see [Which way up?](#which-way-up)).
5. If it has overhangs, tick **Enable support**, then choose a **type**. See [Supports](#supports).
6. Click **Slice plate**. Read any warnings, fix the problem, then slice again.
7. Check the **preview**, the time and the plastic used. Drag the slider to see each layer.
8. If there are no errors, **export the G-code**. This is the file of instructions that the printer follows.
9. Print it, and watch the first layer.

The ready-made settings suit most parts, so you don't need to change much.

!!! tip "Using a different slicer?"
    [PrusaSlicer](https://www.prusa3d.com/page/prusaslicer_424/) is a free alternative. The steps are the same, but some buttons have other names. Some printers need their own slicer, so check with your teacher before you use a new machine.

??? question "What if there's a warning?"
    | Problem | Try this |
    | --- | --- |
    | Part of the model is floating or has nothing under it | Turn the part over, or turn on supports |
    | The model is off the plate, or too big for it | Move it, turn it or make it smaller |
    | The model has errors, such as holes in its surface | Fix it in your 3D modelling program, then export it again |
    | The first layer barely touches the plate | Turn a flat side down, or add a **brim** (a thin border that helps it stick) |

## Choices that matter

### Which way up?

Prints are strong along the layers and weak between them, like a stack of paper that's been glued together. Turn the part so that the force doesn't pull the layers apart.

![Two hooks printed in different directions. The one that lies flat has layers running along its shape and is strong. The upright one has layers across its arm and snaps between them.](../images/workshops/layers.svg)

### Overhangs

Each layer needs something under it. Most printers can manage a slope of about **45°** or steeper. Flatter than that, and the plastic droops. It's best to turn the part over, or change the shape. If you can't, add supports.

### Supports

Supports are thin towers that hold up an overhang while it prints. You snap them off afterwards. They use extra plastic and leave a rough surface, so only use them when you need them.

![Three prints of the same shape, with an arm that sticks out. With no supports, the arm droops. Normal supports fill the space straight up under the arm. Tree supports branch out from one trunk.](../images/workshops/supports.svg)

| Type in OrcaSlicer | What it does | Good for |
| --- | --- | --- |
| **Normal (auto)** | Builds straight up under the overhang | Wide, flat overhangs |
| **Tree (auto)** | Grows branches from a trunk, and often uses less plastic | Curved or detailed shapes |

**Auto** means that the slicer decides where supports go. Slice it both ways, and compare the time and the plastic.

### Infill

The inside is usually a pattern, not solid plastic. **15 to 20%** suits most parts. For more strength, add extra walls before you add more infill.

### Clearance

Two parts with the same size won't fit together. Leave a gap, called **clearance**. For parts that move, a good place to start is about **0.3 mm** ([Prusa's design guide](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)). Every printer is different, so test it.

!!! misconception "Common mix-up"
    **Wrong idea:** 100% infill makes the part as strong as possible, so I should always use it.

    **Actually:** It uses far more time and plastic, and it doesn't stop a part from splitting between layers. Turning it the right way up often helps more.

## Should I even print it?

| Use a 3D printer for | Use something else for |
| --- | --- |
| Odd shapes that fit one object | Flat shapes: laser cutting takes minutes, not hours |
| One or two copies | Large boxes: use sheet material |
| Clips, cases, grips, gears | Anything that gets hot, such as in a parked car in summer: PLA plastic goes soft at about 60 °C |

## Practice piece

1. Choose a real object with a simple edge or bar, such as a desk edge, a cable or a ruler.
2. Measure it, then design a small clip for it. Keep it under **40 × 40 × 20 mm** and under 30 minutes to print.
3. Print it, try it, and write down what's wrong. There's nearly always something.
4. Change **one number**, and print it again.
5. Put both versions in your folio, with a note about the change.

You can also find classroom projects on [Prusa's education page](https://education.prusa3d.com/projects).

## Sign-off

- [ ] I can explain why I chose that way up.
- [ ] I checked the preview, the time and the plastic before I printed.
- [ ] My second version fits better than my first.
- [ ] I removed the part and left the printer ready for the next person.
