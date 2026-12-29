# Adding your cars

Cars made for Burnout 3 Native are welcome here, from anyone. Three things:

1. **They're yours.** You made them, or their maker has said yes to them being here, in writing (a message is fine).
   Say so when you send them. Cars from other games come from those games' makers: say where a model comes from.
2. **Your name.** You're named as the cars' maker in the README and in your pack's list, with the name you choose.
3. **One folder a car.** Each car is a folder of its own with:

   ```
   My GT/
     car.ini
     car.bgv
   ```

   and a `car.ini` like this one:

   ```
   name = MY GT
   donor = SPRT/CAR3
   model = car.bgv
   ```

   `donor` is the game's car yours drives as (its class folder and car on the disc: COMP, MSCL, CUPE, SPRT, SUPR, HSPC
   or HEVY). A car with an engine sound of its own adds `hwd = car.hwd` and `lwd = car.lwd`, with those files beside
   it.

**Try them first:** import the folder in the launcher (Game Data > Custom cars > Import from folder..., the one under
Custom cars), drive a race
with each car and look at them in the Showroom.

**Then open an [issue](https://github.com/u0rhs/burnout3-cars/issues)** with a link to a zip of your cars (any file host), your name as you want it
shown, and a line on where the models come from. Please don't send car files in a pull request: this repository's
history holds no car files, only the lists and pictures; the cars go into the releases' zips.
