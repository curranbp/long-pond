# Long Pond water level

A single-page app showing water levels for Long Pond and Assawompset Pond (Freetown and Lakeville, Massachusetts). It opens with saved history and pulls new readings from USGS and the rain forecast from the National Weather Service.

## Put it on your phone

1. Turn on GitHub Pages: Settings > Pages > Deploy from a branch > `main` / root.
2. Open the Pages address in Safari on the iPhone.
3. Share > Add to Home Screen.

On Android, open the address in Chrome, then menu > Add to Home screen > Install.

## Data

- USGS gauges 414945070560301 (Long Pond) and 415026070563603 (Assawompset), from June 28, 2024. Long Pond readings are provisional.
- National Weather Service (Boston office) gridded rain forecast, used for the optional forecast line in the five-day prediction.
- Town of Lakeville monthly files: Assawompset from August 2010, Long Pond from January 2014. Shown as published, except that Assawompset readings before 2014 are lowered 1.18 ft to NAVD88 and a few clear typing errors are corrected or left out. Scanned files were read by software, so small misreadings may remain.

New readings are kept on the phone that pulled them. Nothing is sent anywhere.

## Files

`index.html` is the whole app, data included. `sw.js` makes it open offline. When you change other files, raise the cache name in `sw.js`.
