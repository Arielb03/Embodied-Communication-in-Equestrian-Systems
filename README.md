# Embodied-Communication-in-Equestrian-Systems
This project explores the interaction between horse and rider as a coordinated system shaped by movement, rhythm, and real-time response. It investigates how nonverbal communication develops and adapts in riding.

**Question:** How does carrying a rider change the rhythm and symmetry of a horse's movement?

**Paper:** [Read the full paper (PDF)](Horse%20analyze%20essay.pdf)

## Preliminary analysis

This stage uses two public datasets.

### 1. Rider timing at the trot

![Rider lag by riding position](horse_rider_lag.png)

In this dataset, the rider's pelvis followed the horse most closely in the sitting
phase of rising trot (0.4% of stride time), compared with the rising phase (4.8%)
and the two-point seat (4.1%).

### 2. Hindquarter asymmetry at the trot

![Hindquarter asymmetry with and without a rider](horse_asymmetry.png)

On tarmac, mean hindquarter asymmetry was 5.4 mm without a rider and 12.1 to 17.5 mm
with a rider. The response differed between horses: Horses 5 and 6 were less asymmetric
in one rising trot condition (Rising LD) than without a rider.

### 3. Stride regularity at the walk

![Stride regularity with and without a rider](walk_rhythm.png)

Walking was more regular with a rider in all eight horses. The mean score was 0.65 with
a rider and 0.47 without (Wilcoxon signed-rank test, p = 0.008).

**Method:** I split the walking data into 5-second windows (7,518 with a rider, 623 without).
The score is the highest autocorrelation of neck acceleration at a delay of 0.8 to 1.5 seconds,
which is about one stride. Each point is one horse's median score.

## Limitations

- Figures 1 and 2: six horses, one jockey, trot only.
- Figure 3: horses without a rider may have been moving freely, while ridden horses may have
  followed a steadier path. The difference may come from the setting as well as the rider.
- Figure 3: the sensor was on the neck, so head and neck movement also affects the score.
- Figure 3: some horses had very little walking data without a rider (Pan: 9 windows, Viva: 16).

## Data

- Figures 1 and 2: supporting file S2, https://doi.org/10.1371/journal.pone.0324753
- Figure 3: Horsing Around dataset, https://doi.org/10.4121/uuid:2e08745c-4178-4183-8551-f248c992cb14

The data were collected by the authors of these datasets, not by me.

## Next step

Collect horse and rider data with my own ESP32 sensor system, comparing the same horse
on the same route when led and when ridden.
