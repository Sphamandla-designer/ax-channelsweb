# Laminar Channels

*The algorithmic philosophy behind the silver line artwork on the AX-Channels site
(`assets/js/channels.js`).*

Laminar Channels treats a design studio's work as a cable of signals. Many
separate carriers share one path without ever crossing: a website, an app, a
dashboard, a brand, each on its own frequency, all bound into a single flow.
The artwork is that cable seen in raking light. Order is the subject; motion is
how the order proves itself.

Every line is a carrier wave. It owns a frequency and a phase drawn from a
seeded generator, so the same seed always produces the same composition, and a
new seed produces a sibling rather than a stranger. The carriers ride on a
shared low-frequency envelope, a few long sine harmonics that make the whole
bundle drift and swell like a cable settling. A second, slower field controls
the bundle's width: the channels pinch together where the signal is dense and
fan apart where it rests. Lines keep their order at every moment, because each
offset is scaled, never shuffled. That is the quiet reference: frequency-division
multiplexing, many voices in one wire, felt rather than announced.

Light behaves like light on brushed metal. Lines near the core of the bundle are
brighter, edges recede into the frame, and a single glint travels the length of
the cable so the eye has somewhere to go. The palette is the site's own: silver
on black, ink on grey paper, nothing else. Colour stays the photographs' job.

Time is slow and deliberate. The field evolves at a fraction of a cycle per
second, so motion reads as breathing, not as an effect competing for attention.
When a visitor asks for reduced motion, or the device or connection is modest,
the system renders one frame and stops: the same composition as a still print.
Off screen or in a background tab it sleeps.

The implementation should feel like a meticulously crafted instrument: every
frequency ratio tuned by ear, every alpha weighed against the type that sits
on top of it, the whole thing small enough to cost nothing on a 3G connection.
It is a few kilobytes of carefully balanced arithmetic, refined until nothing
can be removed, the product of painstaking calibration rather than accumulated
decoration.

## Parameters

| Parameter | Meaning |
|---|---|
| `seed` | Reproducible composition |
| `lines` | Number of carriers in the bundle |
| `spread` | Width of the bundle relative to its frame |
| `pinch` | How strongly the bundle narrows and widens along its length |
| `swell` | Amplitude of the shared envelope |
| `speed` | Field evolution rate (motion only) |
| `tone` | `dark` (silver on black) or `light` (ink on paper) |
