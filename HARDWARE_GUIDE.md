# 🛒 Hardware Shopping List

## For MVP (Minimum Viable Product)

### Required Components

#### 1. **Raspberry Pi 4 Model B** - Already have ✅
- 2GB RAM minimum (4GB recommended)
- Power supply (USB-C, 5V 3A)
- microSD card (16GB+ recommended)

#### 2. **Microphone** - Need to buy

**Option A: USB Microphone (Recommended)**
The one you found is perfect for MVP:
- **Product**: Mavis Laven USB Microphone
- **Link**: https://www.amazon.fr/Mavis-Laven-Omnidirectionnel-Suppression-Enregistrement/dp/B087PSTQP6
- **Price**: ~€15
- **Pros**: 
  - Omnidirectional (picks up voice from any direction)
  - Noise suppression
  - Plug-and-play USB
  - Good for bedside table placement
- **Cons**: Requires USB port

**Option B: Alternative USB Mics**
- **FIFINE K669B**: €25-30, better quality, popular
- **Blue Snowflake**: €40-50, excellent quality
- **Any USB conference mic**: Look for omnidirectional

**Option C: Your Headphones (Temporary MVP)**
- Can work for immediate testing
- Not ideal for bedside use
- Quality may be lower

**Recommendation**: Order the Mavis Laven mic. Use headphones to test software while waiting for delivery.

### Optional but Recommended

#### 3. **Nightlight LED** - €5-10
- USB-powered LED strip or night light
- Adds to the "veilleuse" functionality
- Can be controlled by GPIO pins later

#### 4. **Case for Pi** - €10-15
- Protects the Pi
- Some cases have mounting holes
- Look for cases with good ventilation

#### 5. **Power Strip with USB** - €15-20
- Keep everything powered by your bed
- Convenient single switch

---

## For Production Version

### Core Electronics (~€15-20 per unit at scale)

#### **ESP32-S3 Development Board** - €5-8
- Built-in WiFi + Bluetooth
- Low power consumption
- Enough processing for edge ML
- Examples:
  - ESP32-S3-DevKitC-1
  - Seeed XIAO ESP32-S3

#### **I2S MEMS Microphone** - €2-4
- **INMP441** - Most popular, good quality
- **SPH0645** - Adafruit, easier to use
- **MSM261S4030H0** - Professional grade
- Tiny, PCB-mountable
- Better noise rejection than analog mics

#### **Power Supply** - €2-3
- USB-C PD (5V 1A sufficient)
- Or USB-A cable + adapter

#### **LED Components** - €1-2
- WS2812B RGB LED strip (1-5 LEDs)
- Or simple warm white LED
- 3.3V compatible

### Enclosure & Packaging

#### **Custom 3D Printed Case** - €3-5 each
- Design files can be open-sourced
- Soft-touch PLA or PETG
- Diffuser for LED nightlight
- Acoustic design for microphone

#### **Alternative: CNC Milled Case** - €8-12 each
- Bamboo or wood
- Premium feel
- Better for Kickstarter/retail

### Additional Components for Production

- **Buttons**: Reset, volume (optional)
- **Status LED**: Single LED for feedback
- **Speaker**: Small 3W speaker for beeps/confirmation sounds
- **Battery**: LiPo for power loss backup (optional)
- **Mounting**: Rubber feet, wall mount option

---

## Development Tools (One-time Purchase)

### For Testing & Development

1. **Soldering Kit** - €25-40
   - Soldering iron
   - Solder wire
   - Helping hands

2. **Multimeter** - €15-30
   - Voltage/current testing
   - Debugging circuits

3. **Breadboard Kit** - €15-20
   - Prototyping without soldering
   - Jumper wires included

4. **Micro USB Cables** - €10
   - Various lengths
   - For power and debugging

5. **SD Card Reader** - €8-12
   - For flashing Pi images

---

## Cost Comparison

### MVP (What You Need Now)
| Item | Cost |
|------|------|
| Raspberry Pi 4 (2GB) | Already have |
| microSD Card 16GB | Already have? €8 |
| USB Microphone | €15 |
| Power Supply | Already have? €10 |
| **Total** | **€15-33** |

### Per-Unit Production Cost (at 1000 units)
| Item | Cost |
|------|------|
| ESP32-S3 board | €6 |
| I2S MEMS mic | €2 |
| LED components | €1 |
| USB-C power cable | €2 |
| 3D printed case | €4 |
| PCB (custom) | €3 |
| Assembly | €5 |
| **Total per unit** | **€23** |
| **Retail price** | **€79-99** |

### Small Batch (10-50 units)
Per unit cost: €35-45
Retail: €99-129

---

## Where to Buy (France)

### For MVP
- **Amazon.fr** - Fast shipping, returns
- **Kubii** - Raspberry Pi specialist in France
- **GoTronic** - Electronics components
- **Conrad** - Professional electronics

### For Production
- **AliExpress** - Bulk ESP32, mics (3-4 week shipping)
- **Mouser/Digikey** - Professional components
- **JLCPCB** - PCB manufacturing + assembly
- **3DHubs/Sculpteo** - Professional 3D printing

---

## Recommended MVP Purchase Order

**Priority 1 (Buy now):**
1. ✅ USB Microphone - Mavis Laven €15

**Priority 2 (After successful test):**
1. Better USB mic (FIFINE K669B) - €25
2. Pi case - €10
3. LED night light - €8

**Priority 3 (For production R&D):**
1. ESP32-S3 development board - €8
2. INMP441 I2S microphone - €3
3. Breadboard kit - €15
4. 3D printer access or service

---

## Notes for Production

### Minimum Order Quantities (MOQ)
- **PCBs**: 5-10 pieces minimum (€50-100 setup)
- **3D Printing**: No minimum (but cheaper in bulk)
- **Custom enclosure tooling**: 1000+ units (€3000-8000 mold)
- **ESP32 chips**: Can buy 1-10 to start

### Certifications Needed for EU Sales
- CE marking (€1000-3000)
- RoHS compliance
- WEEE registration
- FCC (if selling to US)

### Manufacturing Options
1. **DIY Assembly (1-50 units)**: Hand solder, 3D print
2. **Small Batch (50-500)**: JLCPCB assembly, local 3D print
3. **Mass Production (500+)**: Overseas manufacturing (China)

---

## Next Steps

1. **Order the USB mic** - Start testing immediately with headphones
2. **Validate the software** - Make sure it solves your problem
3. **Get 5 beta testers** - Friends who'd use it
4. **Design enclosure** - Sketch ideas, 3D model
5. **Order ESP32 dev kit** - Start learning embedded development
6. **Build prototype v2** - Better than Raspberry Pi
7. **Crowdfunding?** - Kickstarter if you get good feedback

---

**MVP Investment: €15-33**
**Time to First Test: 2-7 days (shipping)**
**Production Ready: 3-6 months** (if validated)
