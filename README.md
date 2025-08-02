# 🎮 Fantasy Adventure Game

Yeh ek text-based fantasy adventure game hai jisme tum apne choices ke zariye kahani aage badhate ho.  
Game me alag-alag agents hain jo story, combat, aur inventory handle karte hain.

---

## 🎯 Project Ka Objective

- Ek interactive text adventure game banana  
- Player ke inputs ke basis pe story progress karna  
- Combat results aur item rewards dice rolls se decide karna  
- Dynamic events generate karna kahani me excitement lane ke liye

---

## 🧠 Agents Ka Overview

### NarratorAgent
- Kahani narrate karta hai  
- Player ke actions ke hisaab se events add karta hai  
- `generate_event` tool ka use karta hai dynamic events ke liye

### MonsterAgent
- Combat scenes manage karta hai  
- `roll_dice` tool use karke fight outcomes decide karta hai

### ItemAgent
- Inventory aur rewards handle karta hai  
- `roll_dice` se item rarity decide karta hai

### GameMasterAgent (Main Agent)
- Player ke inputs leke agents ko step-by-step handoff karta hai  
- Story, combat, aur inventory sabko coordinate karta hai

---

## 🛠️ Tools (Functions)

- `roll_dice(sides=6)`  
  Ek dice roll simulate karta hai jo 1 se `sides` tak number return karta hai  
- `generate_event()`  
  Random adventure events return karta hai jaise "You found a cave" ya "Wild monster appears"