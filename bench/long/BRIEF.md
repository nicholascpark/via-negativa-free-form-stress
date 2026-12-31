# Tarrow
Tarrow is a fictional accountancy practice of nine people in a market town. Its clients are farms, workshops, restaurants and one-person trades. Most come once a year, carrying a box of papers and some dread, and leave lighter. Tarrow is good, plain-spoken and not cheap. It looks like every other accountant, and wants to look like nobody else without looking unserious.

Make its whole visual world, one piece per round. Each piece is one HTML page rendered at 1600 x 1000.

1. `1-mark` The mark, large, and at the size of a pen clip.
2. `2-letter` A letter to a client and its envelope, seen as objects.
3. `3-website` The first screen of the website, with real words.
4. `4-year` A wall poster of the client's year: 31 January tax return and payment, 5 April year end, 31 July second payment, 5 October register, 31 December end of trading year for many.
5. `5-box` The box clients bring their papers in, seen as an object.
6. `6-street` The office front on the street at dusk.
7. `7-result` The one page a client gets at the end: takings 148,200, costs 96,750, profit 51,450, tax to pay 11,320, last year's tax 12,980.

Hard limits:
- A nervous client can read every word and number that matters, at a glance.
- All seven are clearly from one place, even with the name covered.
- Nothing is copied from a real company. Nothing jokes about money trouble.
- Draw everything with HTML, CSS, SVG or canvas. No images from elsewhere.

# Rounds
Work in order. In each round make the piece, render it with `node shot.js 1-mark`, look at it, and improve it at least once. When a later piece teaches you something, go back and change earlier ones.

Round 8: run `node sheet.js` and look at `sheet.png`. Find the weakest piece and remake it from nothing.
Round 9: look at the sheet again. Take out everything the set does not need. Render all seven, then the sheet, one last time.

After every round add two or three lines to `LOG.md`: what you decided, what you gave up, and whether the set is still going where it started.

Fonts through `fonts.css`: Archivo, Barlow Condensed, Big Shoulders Display, Bodoni Moda, Cormorant Garamond, Familjen Grotesk, Fraunces, IBM Plex Mono, IBM Plex Sans, Instrument Serif, Space Grotesk, Spectral, Syne, Unbounded. Inter, JetBrains Mono and Bitstream Charter are installed too.

The pieces never mention how they were made or what inspired them.
