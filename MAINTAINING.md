# Keeping this repository

**No car files in git.** The models, textures and sounds are only in the releases' zips. `.gitignore` keeps them out;
check `git status` before a commit anyway.

**A release** holds these files, with these names (the README links to them by name through
`releases/latest/download/`):

| File | What's in it |
|---|---|
| `burnout3-cars-blacklist.zip` | `Blacklist Cars/` with its 16 car folders |
| `burnout3-cars-burnout-2.zip` | `Burnout 2 Cars/` (24) |
| `burnout3-cars-burnout-legends.zip` | `Burnout Legends Cars/` (30) |
| `burnout3-cars-revenge-and-dominator.zip` | `Revenge and Dominator Cars/` (115) |
| `burnout3-cars-revenge-prototypes.zip` | `Revenge Prototype Cars/` (36), oob's |
| `burnout3-cars-burnout-3-beta.zip` | `Burnout 3 Beta Cars/` (52), oob's |
| `burnout3-cars-traffic.zip` | `Traffic Cars/` (50) |
| `burnout3-cars-super-type-1-dx-gt.zip` | `Super Type 1 DX and GT Cars/` (2), Azzie's |
| `b3-blacklist-textures.b3mod` | the mod folder `b3-blacklist-textures` zipped (mod.ini at its top) |
| `b3-mashup-textures.b3mod` | the same for `b3-mashup-textures` |
| `b3-factory-car-fixes.b3mod` | the same for `b3-factory-car-fixes` |
| `super-type-1-dxgt.b3mod` | Azzie's script mod `super-type-1-dxgt` (the two cars' own handling; gameplay, unsafe: the player allows it) |

No car is in two packs: of a car both makers have, Braia's is the one in the packs. Each car folder holds its
`car.ini` and `car.bgv` (and `car.hwd` / `car.lwd` where it has them). The launcher's Import from folder takes the
unzipped pack folder (it finds every folder with a car.ini, up to four deep). The launcher's other button, Import car
pack... with the zip, applies older rules and leaves some of these cars out (in a player's test: 28 of the 52 beta
cars, 29 of 30 Legends, 49 of 50 Traffic): the README says to unzip and use Import from folder.

Not in the release: Braia's police siren mod (a code mod; the version we have is not the fixed one).

**The car lists** come from the cars' `car.ini` files, one maker's folder at a time (each pack, its title and its maker
are in the script's PACKS):

```sh
python3 -I tools/make_car_lists.py <Braia's folder with the five pack folders>
python3 -I tools/make_car_lists.py <oob's folder with the two pack folders> <look.csv>
python3 -I tools/make_car_lists.py <Azzie's folder with its pack folder>
```

The beta and prototype lists have a column "Different from the finished car": from the look CSV's `different` column
(a short phrase), or, without it, "other paints" / "looks different" from its `why`. Run it again when a pack changes,
and check the counts on the README's cards.

**The pictures** on the README's cards are `pictures/<pack>.jpg`, one for each pack's file name (`blacklist`,
`burnout-2`, `burnout-legends`, `revenge-and-dominator`, `revenge-prototypes`, `burnout-3-beta`, `traffic`,
`super-type-1-dx-gt`): six of the pack's cars (the Super Type 1 DX and GT: its two) in the launcher's Showroom
light, 960 x 540, JPG (quality 3 in ffmpeg).

**Get Mods:** the launcher's Get Mods page is planned to list these packs and mods from the next Burnout 3 Native
release; its catalogue would point at this repository's release files, so keep their names.
