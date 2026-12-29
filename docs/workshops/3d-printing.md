# 3D printing

**A 3D printer builds a part from thin layers of melted plastic, from the bottom up. Good prints come from good choices before you press start.**

**Practice piece:** a clip that fits a real part, improved once. **Time:** three lessons, plus printing time. **You need:** a 3D model (see [3D modelling](3d-modelling.md)), a slicer program, and a 3D printer.

!!! warning "Printer rules"
    - The nozzle is hot enough to burn you badly, often over 200 °C. The bed is hot too.
    - Don't reach in while it's moving.
    - Let the bed cool, then remove the part. Keep your other hand out of the way of the scraper.
    - Stay for the first layer. If that sticks, the rest usually works.

## From model to part

1. **Export** your model as an STL or 3MF file.
2. Open it in the **slicer**, which cuts it into layers and plans the path.
3. Choose which way up it goes.
4. Set the layer height, infill and supports.
5. Check the **preview**, the time and the plastic used.
6. Print it, and watch the first layer.

## Four choices that matter

### Which way up?

Prints are strong along the layers and weak between them, like a stack of paper that's been glued together. Turn the part so that the force doesn't pull the layers apart.

![Two hooks printed in different directions. The one that lies flat has layers running along its shape and is strong. The upright one has layers across its arm and snaps between them.](../images/workshops/layers.svg)

### Overhangs

Each layer needs something under it. Most printers can manage a slope of about **45°** or steeper. Flatter than that, and the plastic droops. You can add **supports**, but they waste plastic and leave a rough surface. It's better to turn the part over, or change the shape.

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
