# A vsrg with switching lanes

### Composer:
- Store notes with timings (ping judge)
- Output each time error on note starts (ping judge)
- Handle lane switching at certain points in song

### Music Player
- Read file
- Sync clock with time
- Handle hit sounds + other audio

### Judge
- Store next beat on each lane (from composer)
  - 2D array for packed notes
- Get inputs (from controller)
- Calculate judgement (ping ref)

### Controller
- Get user input (ping judge)

### Ref
- Hold all components
- Start/end level (ping all, from music player)
- Calculate stats from judgements (from judge)
  - acc, combo, etc.

### Display
- This is the main scene, so it will hold ref and display things