// Run in Chrome via the page context (same-origin fetches), in three steps.
// Step 1 - on https://data.ny.gov/d/y2qv-fytt : pull top OD pairs (Oct 2025, Tue-Thu) and stash in window.name.
const q = (s) => fetch('/resource/y2qv-fytt.json?' + encodeURI(s)).then(r => r.json());
const base = "origin_station_complex_id,destination_station_complex_id,origin_station_complex_name,destination_station_complex_name,origin_latitude,origin_longitude,destination_latitude,destination_longitude";
const od = await q("$select=" + base + ",sum(estimated_average_ridership) as r&$where=month='10' AND day_of_week in('Tuesday','Wednesday','Thursday') AND origin_station_complex_id != destination_station_complex_id&$group=" + base + "&$order=r DESC&$limit=20000");
// r is summed over 3 weekdays x 24 hours, so r/3 = average weekday trips for that directional pair
window.name = JSON.stringify(od.map(x => [x.origin_station_complex_id, x.destination_station_complex_id, x.origin_station_complex_name, x.destination_station_complex_name, +x.origin_latitude, +x.origin_longitude, +x.destination_latitude, +x.destination_longitude, +x.r / 3]));

// Step 2 - navigate to https://rrgtfsfeeds.s3.amazonaws.com/ (same-origin as the zip; a cross-origin fetch is blocked by CORS).
// Fetch gtfs_subway.zip, read the zip central directory, inflate with DecompressionStream('deflate-raw'),
// keep weekday trips (calendar.txt service with Mon-Fri=1) departing 10:00-15:00, exclude route SI,
// map each GTFS parent station to the nearest OD complex centroid within 0.4 mi,
// and average in-vehicle minutes per (route, complexA -> complexB) edge.

// Step 3 - route-layer graph: node = (complex, route); ride edges use the averaged minutes;
// a per-complex hub node connects a complex's routes with a 4-minute transfer cost;
// every trip starts with a 3-minute boarding wait. Dijkstra from each origin complex.
// Straight-line distance by haversine. Baseline expected time = 3 + 4 min/mile (about 15 mph door to door).
// excess = max(0, subway_minutes - baseline). Pairs kept: 0.8-4 mi apart, >=150 weekday trips both directions.
// The full working code was executed interactively; see REPORT.md "Method" for the exact parameters.
