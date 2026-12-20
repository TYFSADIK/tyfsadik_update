# Living Earth

Written by [Taki Sadik](../../about) · Last updated 2026-12-20 · 8 min read

An open-world game in the browser, set on the real Earth: real streets, buildings, terrain, sun and weather, live planes, buses and trains you can ride, and a hero who can walk, drive, swim, build and fly anywhere on the planet

## Overview

Living Earth, at [earth.tyfsadik.org](https://earth.tyfsadik.org/), is an open-world game where the map is the whole planet. You search for any city, street or landmark, and the world builds itself around you from real data: the terrain, the streets, every building at its real height, the parks, rivers and coastlines, the sun for the local time and the weather that is happening there right now. Then you can go anywhere, on foot, by car, by bus, by plane, or by flying like a superhero.

It runs in an ordinary web browser with nothing to install and no account. There is no game map made by hand: the same code that draws Times Square draws a village in the Swiss Alps or a street in Dhaka, because both come from the same open map of the world.

| What | Details |
| --- | --- |
| World size | The whole Earth, loaded a few hundred metres at a time around the player |
| Start places | Twelve quick picks (CN Tower, Times Square, Eiffel Tower, Shibuya Crossing, Big Ben, Burj Khalifa, Golden Gate Bridge, Grand Canyon, Zermatt, Sydney Opera House, Copacabana, Hatirjheel) or search anywhere |
| Ways to move | Walk, run, jump, swim, parachute, fly like a superhero, and five vehicles: car, motorbike, bicycle, boat and plane |
| Live data | Real aircraft, buses, trams, trains and ferries in about 70 transit systems, bike share docks, satellites, the ISS and earthquakes |
| Devices | Desktop with keyboard and mouse, and phones and tablets with touch controls |
| Cost to play | Free. Every data source is open and free |

## The Real World

- Terrain for the whole planet, including mountains, valleys, coasts and the sea floor, from open elevation tiles.

- Streets, buildings, parks, forests, rivers and lakes from OpenStreetMap. Buildings stand at their real heights. Houses get pitched gable or hip roofs worked out from their footprint, since the map has heights but rarely roof shapes, and towers get glass, office or apartment facades, parapets and rooftop machinery.

- Roads are laid over the terrain with sidewalks, lane markings, bridges and street lamps.

- The real sun for the local time wherever you are, with stars at night and city windows that light up after dark.

- Live weather (rain, snow, cloud, temperature and wind) from the current conditions at that spot.

- Seasons: in a northern December the trees are bare and Toronto has snow on the ground, while Sydney and Rio are green.

- People walk the streets and talk to you, and traffic drives on the real road network.

## What You Can Do

The idea was the freedom of a big open-world crime game without the crime: go anywhere and do anything, but in real places.

- Explore on foot: walk, run, jump and swim. Jump off a tower and a parachute opens.

- Fly like a superhero: press X (or Fly on a phone) and the hero takes off with one fist forward and a red cape rippling behind. Look to steer, hold Shift for super speed, and land softly anywhere.

- Drive anything: call a car, motorbike, bicycle, boat or plane, take any car from the traffic, or rent a real bike share bike from a real dock and return it to another.

- Ride real public transport: walk up to a live bus, tram, train or ferry and ride it along its real route at its real position.

- Survive: food and water run low. Pick berries, drink from lakes, or buy meals and drinks at real cafes, shops and restaurants nearby.

- Build: chop trees for wood and break rocks for stone, then build floors, walls, stone walls, roofs, a campfire and a tent. Builds stay at their real place on Earth.

- Work: jobs come from real nearby places, such as deliveries, landmark visits, taxi rides and supply runs.

## Live Data

The world is not only real, it is live. A small relay I run on my own server collects public live feeds and passes them to the game, so what you see moving is moving right now in the real world.

| Layer | Source | In the game |
| --- | --- | --- |
| Aircraft | adsb.lol | Real planes overhead with their call sign, type and altitude |
| Buses, trams, metro and ferries | Open GTFS-realtime and SIRI feeds | Real vehicles at their real positions that you can board and ride |
| Trains | National rail feeds | Real trains on the map and in the world |
| Bike share | CityBikes | Real docks with the number of free bikes; rent one and return it |
| Satellites and the ISS | CelesTrak orbit data | Satellites crossing the night sky at their real positions |
| Earthquakes | USGS | An alert when a real earthquake happens |

The transit list started from the feed catalogue of the open-source God's Eye View project, which I run inside [Daru](../infrastructure/daru). I checked all 79 transit and rail feeds one by one: about 70 work without any key, from the TTC in Toronto to Helsinki, Amsterdam and Sydney ferries. The rest were quiet at night, frozen upstream or rate limited. The relay caches each feed for a few seconds and limits each visitor, so the game never floods the public services it depends on.

## Phones and Weak Computers

A whole city in 3D is heavy, so the game adapts to the device it runs on.

- Touch controls: a joystick, drag to look, pinch to zoom, and game-style buttons whose labels change with what you are doing (Jump, Use, Get in, Fly, Down, Place, Remove, Turn). Prompts can be tapped, the map can be pinched and dragged, and building works by touch.

- Four quality levels from Very low to High, picked automatically. If the frame rate drops, the game lowers the graphics by itself and says so.

- Detail where it matters: full detail only in the squares around the player, with simpler trees, rocks and lamps further away.

- A cheaper look for phones and computers without a real graphics card, with simpler lighting that keeps them playable.

## How It Works

Living Earth is a static website plus one small relay. The browser does almost all of the work.

- Background workers build the world. For each map square, web workers fetch the terrain heights and the vector map, then build the ground, buildings, roads, water, trees and named places, so the game never freezes while a new street loads.

- A floating origin keeps it precise. The world is drawn around the player and re-centred every 60 km, so a hero can fly from Toronto to New York without the jitter that huge coordinates cause in 3D graphics.

- Characters are free CC0 human models with a shared animation library, packed small for the web, and each person is dressed differently by a shader.

- Three.js draws everything, with a physically based sky, sun and reflections on capable devices.

- The live relay is a small Node.js service behind nginx and a Cloudflare tunnel on my own server. It only reads public feeds, caches them and rate limits visitors.

## What I Learned

- Real data needs guessing to look real. The map knows a building's height but almost never its roof, so houses only started to look like houses once the game inferred gable and hip roofs from their shape.

- Detail has to follow the player. The first version put full trees everywhere and hit 14 million triangles; switching to simple versions outside the nearby squares made cities playable.

- Test on the weakest device first. A machine without a graphics card froze on the start screen until the game learned to detect it and switch to a lighter look.

- Check every feed yourself. Testing 79 feeds at once made healthy ones look broken; testing a few at a time showed which really worked.

## What Is Next

- Live ships on the sea, once an AIS data key is added to the relay.

- Buses in more cities whose feeds need a free key, such as New York, Sydney, Chicago, Washington, San Francisco and Sweden.

- More missions, and playing together with friends in the same place.

## Cite This Page

**Q: Citation formats**

A: Plain text
