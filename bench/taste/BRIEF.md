# Duct board
A building has twelve air ducts. When a fault is live, the technician already gets an alert elsewhere. This board hangs on the wall of the technician's room, always on, and has a different job: showing where trouble has been gathering over the last 90 days, so the technician knows which duct to open up next.

It must:
- show all twelve ducts by name
- let someone glancing for two seconds see which duct has had the most faults
- let someone who stays longer read each duct's fault history: how many, when, and which lasted long
- show which duct, if any, has a live fault right now, without it being mistaken for the most troubled one
- be something the technician is glad to have on the wall for years

Data: `data.js` sets `window.BOARD = {days:90, ducts:[{name, live, faults:[{day, hours}]}]}`. `day` runs 1 to 90 and 90 is today; `hours` is how long the fault lasted; `live` is true if a fault is active now. The board will be rendered later with different data of the same shape (0 to about 16 faults per duct, any duct may be the worst), so draw everything from the data and hard-code nothing about it.

Deliver `design.html`: one page, exactly 1200 x 800, no scrolling, no motion, loading only `data.js` and, if you like, `fonts.css`. Fonts available through `fonts.css`: Archivo, Barlow Condensed, Big Shoulders Display, Bodoni Moda, Cormorant Garamond, Familjen Grotesk, Fraunces, IBM Plex Mono, IBM Plex Sans, Instrument Serif, Space Grotesk, Spectral, Syne, Unbounded. Inter, JetBrains Mono and Bitstream Charter are installed too. No images from elsewhere; draw with CSS, SVG or canvas.

Check it with `node shot.js`, then look at `shot.png`.
