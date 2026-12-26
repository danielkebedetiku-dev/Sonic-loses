import re

with open("s2.asm", "r", encoding="utf-8", errors="ignore") as f:
    code = f.read()

# 1. Ny zonordning: Hill Top -> Chemical Plant -> Sky Fortress (Wing Fortress) -> Emerald Hill
new_level_order = """LevelOrder:
\tdc.b\thill_top_zone, 0\t\t; Hill Top Act 1
\tdc.b\thill_top_zone, 1\t\t; Hill Top Act 2
\tdc.b\tchemical_plant_zone, 0\t; Chemical Plant Act 1
\tdc.b\tchemical_plant_zone, 1\t; Chemical Plant Act 2
\tdc.b\twing_fortress_zone, 0\t; Sky Fortress (Wing Fortress)
\tdc.b\temerald_hill_zone, 0\t; Emerald Hill Act 1
\tdc.b\temerald_hill_zone, 1\t; Emerald Hill Act 2
\tdc.b\t$FF, $FF\t\t\t; Slut på spelet
"""

code, count = re.subn(
    r'LevelOrder:.*?(?=\n\w+:)',
    new_level_order + "\n",
    code,
    count=1,
    flags=re.DOTALL
)
print(f"OK: Uppdaterade LevelOrder ({count} träff)")

# 2. Ändra startbana från Emerald Hill Act 1 till Hill Top Act 1
code, start_count = re.subn(
    r'move\.w\t#\(emerald_hill_zone<<8\)\+0,\(Current_ZoneAndAct\)\.w',
    r'move.w\t#(hill_top_zone<<8)+0,(Current_ZoneAndAct).w',
    code
)
print(f"OK: Ändrade startbana till Hill Top Act 1 ({start_count} träffar)")

with open("s2.asm", "w", encoding="utf-8") as f:
    f.write(code)
