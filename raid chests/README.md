# Raid boss chest sprites

Every species in Pikabot's raid tree has five code-drawn 48 × 48 RGBA PNG sprites:
`common.png`, `uncommon.png`, `rare.png`, `epic.png`, and `legendary.png`.

Folders use a lower-case boss name with non-alphanumeric separators converted to underscores,
e.g. `ho_oh`, `tapu_koko` and `type_null`. This matches the boss-name portion of Pikabot's
existing `raid_chest_<boss>` inventory ID. Sprite grades are design assets only; the current
bot does not yet store the grade in its inventory ID or load these sprites.

Drawing scripts are in `tools/`, and require Python and Pillow. They share the
`articuno_chests.py` geometry; `final_regions_chests.py` also imports `sinnoh_unova_chests.py`.
The sprites do not contain Pokémon image overlays.
