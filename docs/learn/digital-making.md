# Digital making

<!-- syllabus-box: made by tools/build_coverage.py -->
??? note "Syllabus mapping"
    | Syllabus heading | Content on this page | Outcome |
    | --- | --- | --- |
    | Applying technology | Digital control technologies | DIT5-DEP-01 |
    | Applying technology | Computer-aided design | DIT5-DEP-01 |
    | Applying technology | Computer-aided manufacturing | DIT5-DEP-01 |

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/tas/design-innovation-technology-7-10-2025/overview) when you write a program.
<!-- /syllabus-box -->

**You can design on a screen, have a machine make the part, and give the finished product a small computer to control it. Those are three different skills: CAD, CAM and control.**

## CAD: design it on a computer

**Computer-aided design** (CAD) means making drawings or 3D models with software.

It's good for:

- **exact sizes** that you can change later
- **checking a fit** before you make anything
- **sharing** the same file with a team
- **trying ideas** quickly, such as five versions of a handle.

It isn't always the best start. A pencil is faster for the first ten ideas. CAD can also make a weak idea look finished.

Learn it in [Vector drawing and laser cutting](../workshops/laser-cutting.md) and [3D modelling](../workshops/3d-modelling.md).

## CAM: let a machine make it

**Computer-aided manufacturing** (CAM) turns your design into instructions that a machine follows.

![Four steps in a row: CAD file, then CAM software that plans the path, then machine code, then the machine makes the part.](../images/learn/cad-cam.svg)

| Machine | How it works | Best for | Not good for |
| --- | --- | --- | --- |
| **Laser cutter** | Burns through flat sheet | Fast, accurate flat parts | Thick or unsafe materials |
| **3D printer** | Adds layers of plastic | Odd shapes, one or two copies | Large parts, lots of copies |
| **CNC router** | Cuts with a spinning bit | Large or thick timber parts | Sharp inside corners, tiny details |

**CNC** means computer numerical control: numbers tell the machine where to go.

A round cutting bit can't make a sharp inside corner. If a square part has to fit in there, designers add a small extra circle at each corner.

!!! misconception "Common mix-up"
    **Wrong idea:** The machine does the work, so there's no skill.

    **Actually:** The machine does exactly what you tell it, including your mistakes. The skill is in choosing the machine, setting it up and testing.

## Control: make it react

A **control system** has three parts.

![Three boxes with arrows: input, process and output. A dashed arrow returns from the output to the input and is labelled feedback.](../images/learn/control.svg)

| Part | What it does | Examples |
| --- | --- | --- |
| **Input** | Senses something | Button, light sensor, temperature sensor |
| **Process** | Decides, using a program | Arduino, ESP32 |
| **Output** | Does something | Light, buzzer, motor, screen |

*Think of it like this:* you touch a hot pan (input), your nervous system decides (process) and your hand pulls away (output).

### With or without feedback

- An **open-loop** system doesn't check the result. A toaster runs for two minutes, even if the toast is burning.
- A **closed-loop** system checks and adjusts. An air conditioner measures the room, and turns off when it's cool enough. The check is called **feedback**.

???+ example "Worked example: planning a plant waterer"
    | | Plan |
    | --- | --- |
    | **Input** | Moisture sensor in the soil |
    | **Process** | IF the soil is dry, THEN turn the pump on for 3 seconds, and wait 10 minutes |
    | **Output** | Small pump |
    | **Feedback** | It reads the soil again after the wait |

    **What if it fails?** If the sensor falls out, it reads "dry" forever and floods the desk. So the program also stops after five waterings in a day.

Build one in the [Electronics and Arduino](../workshops/electronics.md) workshop. You can test a circuit on a screen first with a simulator, such as [Wokwi](https://wokwi.com/). It runs in a web browser.

## Should it be electronic?

Adding a computer isn't always an improvement. Ask:

1. **Does it need to react?** If not, leave it out.
2. **Is there a simpler way?** A spring closes a door without a battery.
3. **Is it reliable?** What happens when the battery is flat?
4. **Can the user work it and fix it?**
5. **What is it worth?** Compare the cost and the electronic waste with the benefit.

## Test yourself

1. **Emerging.** What do the letters CAD stand for?

    ??? success "Answer 1"
        Computer-aided design.

2. **Developing.** Name the input, the process and the output in an automatic door.

    ??? success "Answer 2"
        Input: a sensor detects a person. Process: a controller decides to open it. Output: a motor moves the door.

3. **Competent.** Choose a machine to make 30 flat plywood name tags. Explain why you chose it.

    ??? success "Answer 3"
        A laser cutter. It cuts flat sheet quickly and accurately, can engrave the names, and can cut many tags from one sheet. A 3D printer would take hours, and doesn't print plywood.

4. **Proficient.** A garden light turns on at 6 pm each day. Analyse why this is a problem, and improve the system.

    ??? success "Answer 4"
        It's an open-loop system that only uses the time. In winter it's dark before 6 pm, and in summer it's still light, so it wastes energy. A light sensor would make it react to real darkness. It also needs a small delay, so that a passing cloud or a car's headlights don't make it flicker on and off.

5. **Mastery.** A council wants to replace simple playground taps with taps that turn on with a sensor. Evaluate this use of digital control.

    ??? success "Answer 5"
        Benefits: people with weak hands can use them, they're cleaner to touch, and they can't be left running. Problems: they need power, cost more, can be triggered by leaves or animals, and nobody gets water if the electronics fail. A push tap that turns itself off with a spring also saves water, without power, although it needs some force. A good answer weighs up the users and the place. For example: use sensor taps near the accessible toilets, where power and repairs are easy, and spring taps elsewhere. Then compare the water use and the faults after a year.


## Key words

| Term | Meaning |
| --- | --- |
| CAD | Computer-aided design: drawing or modelling with software. |
| CAM | Computer-aided manufacturing: machines that follow a digital design. |
| CNC | Computer numerical control: using numbers to move a machine. |
| Input | A signal that goes into a system, such as a button press. |
| Output | What a system does, such as light, sound or movement. |
| Feedback | Checking the result, and using it to adjust. |
