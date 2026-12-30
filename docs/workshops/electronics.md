# Electronics and Arduino

<!-- syllabus-box: made by tools/build_coverage.py -->
??? note "Syllabus mapping"
    | Syllabus heading | Content on this page | Outcome |
    | --- | --- | --- |
    | Production and realisation | Building and testing prototypes | DIT5-DEP-01 |
    | Applying technology | Using tools and technologies safely | DIT5-SAF-01 |
    | Applying technology | Digital control technologies | DIT5-DEP-01 |

    These are short summaries, not the official wording. Check the [NESA syllabus](https://curriculum.nsw.edu.au/learning-areas/tas/design-innovation-technology-7-10-2025/overview) when you write a program.
<!-- /syllabus-box -->

**An Arduino is a small computer that can sense something, decide, and then do something. By the end, you'll have built a light that turns on by itself in the dark.**

**Practice piece:** a light controlled by a button, then by a light sensor. **Time:** three lessons. **You need:** your laptop with the [Arduino IDE](../start/your-laptop.md) installed (and a USB adapter if it needs one), an Arduino Uno and its USB cable, a breadboard, an LED, a 220 Ω resistor, a 10 kΩ resistor, a push button, a light sensor (LDR) and jumper wires.

!!! warning "Electronics rules"
    - **Batteries or USB only.** Never connect a project to a wall socket.
    - **Unplug it before you change the wiring.**
    - Never join **5V** straight to **GND**. That's a short circuit, and it can get hot fast.
    - If something smells, smokes or gets hot, **unplug it** and tell your teacher.
    - Keep water and drinks away.

## The parts

| Part | What it does | Which way round? |
| --- | --- | --- |
| **LED** | Lights up | The **long leg** goes towards the pin (+). The short leg goes to GND |
| **Resistor** | Limits the current, so that the LED doesn't burn out | Either way |
| **Button** | Joins two wires while you press it | Put it across the gap in the middle of the breadboard |
| **Light sensor** (LDR) | Its resistance drops when there's more light | Either way |

**A breadboard** joins parts without solder. The five holes in each short row are connected. The long rails down the sides carry 5V and GND.

![A breadboard. Each short row of five holes is joined together, and the long rails on each side are joined from top to bottom. A gap runs down the middle.](../images/workshops/breadboard.svg)

!!! misconception "Common mix-up"
    **Wrong idea:** I plugged both legs of the LED into the same row, so it's connected.

    **Actually:** Holes in the same row are already joined, so the electricity goes around the LED. Put the legs in **different** rows.

## Step 1: make it blink

![Circuit: pin 9 goes to a 220 ohm resistor, then to the long leg of the LED. The short leg goes to ground.](../images/workshops/circuit-led.svg)

1. Build the circuit with the USB unplugged.
2. Ask a partner to check it against the picture.
3. Plug it in, and upload this program.

```cpp
const int LED = 9;

void setup() {
  pinMode(LED, OUTPUT);
}

void loop() {
  digitalWrite(LED, HIGH);  // on
  delay(500);               // wait half a second
  digitalWrite(LED, LOW);   // off
  delay(500);
}
```

`setup` runs once. `loop` runs again and again.

**Try it:** change both numbers to 100. What happens? What about 10?

## Step 2: add a button

![Circuit: a push button connects pin 2 to ground. The LED circuit on pin 9 stays the same.](../images/workshops/circuit-button.svg)

```cpp
const int LED = 9;
const int BUTTON = 2;

void setup() {
  pinMode(LED, OUTPUT);
  pinMode(BUTTON, INPUT_PULLUP);
}

void loop() {
  if (digitalRead(BUTTON) == LOW) {  // LOW means pressed
    digitalWrite(LED, HIGH);
  } else {
    digitalWrite(LED, LOW);
  }
}
```

`INPUT_PULLUP` holds the pin at HIGH until you press the button, which connects it to GND. So **pressed is LOW**. It feels backwards, but it saves you a resistor.

## Step 3: let it decide

Take the button out, and add the light sensor.

![Circuit: 5 volts goes to the light sensor, then to pin A0. A 10 kilo-ohm resistor joins A0 to ground. The LED circuit on pin 9 stays the same.](../images/workshops/circuit-ldr.svg)

```cpp
const int LED = 9;
const int SENSOR = A0;
const int DARK = 300;  // change this to suit your room

void setup() {
  pinMode(LED, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int light = analogRead(SENSOR);  // 0 (dark) to 1023 (bright)
  Serial.println(light);

  if (light < DARK) {
    digitalWrite(LED, HIGH);
  } else {
    digitalWrite(LED, LOW);
  }
  delay(100);
}
```

1. Open the **Serial Monitor** and set it to 9600, to see the numbers.
2. Write down the reading in normal light, then with your hand over the sensor.
3. Set `DARK` to a number halfway between them.

**You've built a control system:** the sensor is the input, the program is the process and the LED is the output.

**Harder:** when the light is close to your limit, the LED may flicker. Use two numbers: turn on below 280, and turn off above 320.

## It doesn't work!

Check in this order. Most problems are number 1 or 2.

1. Is every wire in the **right row**?
2. Is the **LED** the right way round?
3. Did you choose the right **board** and **port** in the software?
4. Does the **pin number** in the program match the wire?
5. Is there a **semicolon** missing? Read the first red error, not the last.
6. Swap one part at a time for one that works.

## Before you add more

- One Arduino Uno pin can safely supply about **20 mA** ([Arduino](https://store.arduino.cc/products/arduino-uno-rev3)). That's enough for an LED, but not for a motor or a pump. Those need a **driver** or a **transistor**, and their own power.
- An **ESP32** has wi-fi and Bluetooth, but its pins use **3.3 V**, not 5 V. Don't connect a 5 V signal to it.
- More to try: [Arduino's built-in examples](https://docs.arduino.cc/built-in-examples/).

## Sign-off

- [ ] I unplugged it each time before I changed the wiring.
- [ ] My button light and my sensor light both worked.
- [ ] I can point to the input, the process and the output.
- [ ] I found and fixed at least one fault, and I can say how.
- [ ] I can say why a motor can't connect straight to a pin.
