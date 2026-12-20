from svgdiagram import Flow, Stack, Timeline

PAGE = "work/games/living-earth.html"

arch = (
    Flow("livingearth-arch", "From open map data to a playable world in the browser",
         "The browser fetches terrain and map tiles from free open services, background workers turn them into "
         "3D streets and buildings, and a small relay on my server adds live planes, transit and bike share.", cols=4)
    .node("terrain", "Terrain tiles", "heights for the whole planet", at=(0, 0), color="green")
    .node("osm", "Map tiles", "OpenStreetMap streets, buildings", at=(0, 1), color="green")
    .node("weather", "Weather and search", "Open-Meteo, Photon", at=(0, 2), color="grey")
    .node("feeds", "Live feeds", "flights, GTFS-realtime, bikes", at=(0, 3), color="yellow")
    .node("workers", "Tile workers", "ground, buildings, roads, trees", at=(1, 0), span=2, color="blue")
    .node("relay", "Live relay", "Node.js, cache, rate limit", at=(1, 3), color="orange")
    .node("game", "Game engine", "Three.js, player, vehicles, people", at=(2, 1), span=2, color="purple")
    .node("browser", "Any browser", "computer or phone", at=(3, 1), span=2, color="green")
    .edge("terrain", "workers").edge("osm", "workers", exit="r", enter="b")
    .edge("weather", "game").edge("feeds", "relay")
    .edge("workers", "game", exit="r", enter="t").edge("relay", "game", exit="r", enter="b")
    .edge("game", "browser")
)

stack = (
    Stack("livingearth-stack", "The layers of the game",
          "Five layers, from the open data underneath to what the player does.")
    .layer("Play", ["Walk, swim,\nfly", "Vehicles and\nreal transit", "Survive\nand build", "Jobs and\npeople"], "green")
    .layer("World", ["Buildings\nand roofs", "Roads and\nbridges", "Trees, water,\nterrain", "Sun, weather,\nseasons"], "blue")
    .layer("Live", ["Aircraft", "Buses, trams,\ntrains", "Bike share", "Satellites,\nearthquakes"], "yellow")
    .layer("Engine", ["Three.js", "Web workers", "Floating\norigin", "Quality levels"], "purple")
    .layer("Data", ["OpenStreetMap", "Terrain tiles", "Open-Meteo", "Open live feeds"], "orange")
)

timeline = (
    Timeline("livingearth-timeline", "Build status",
             "From a real-Earth map to a live, playable world on any device.")
    .phase("Real world", "terrain, streets", "done")
    .phase("People", "characters, roofs", "done")
    .phase("Live data", "planes, transit", "done")
    .phase("Phones", "touch, building", "done")
    .phase("Ships", "more cities", "next")
)

DIAGRAMS = [arch, stack, timeline]
