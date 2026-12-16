import os

ENTRY = """Locks verbatim;edit [slots] only.
FACE:'Mira Chen,32,oval face,wide-set brown almond eyes,straight low brows,small nose,full lower lip,left dimple,no mole face/forehead,skin+pores,no filter,centre-part black hair,collarbone length,hairline fixed.'
STYLE+LIGHT:'photo editorial,teal-amber,35mm grain,soft key camera-left 45°,warm 3800K rim behind-right,low contrast,no neon/HDR.'
TEMPLATE:FACE+STYLE+'[SCENE][POSE=¾ view][WARDROBE=plain,no logo][CAMERA=85mm,eye-level,waist-up] neg:new person,mole,plastic skin,extra fingers,text.'
ANCHOR:neutral 1st frame,approve face by eye,save ref+seed,reuse always;change ONE slot/render,never face+light.
MIRA×3,same locks:1 rain bookshop,umbrella,rust coat 2 dawn kitchen,pouring tea,cream sweater 3 night tram stop,glance back,navy scarf.
QC pass/fail:eyes/brows/nose/lip/dimple=anchor?no new mole?part/hairline same?key left,rim warm?teal-amber only,no creep?pores real,5 fingers?Fail→regen slot;2 fails→anchor.
Reuse:swap name+FACE once;rest unchanged."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
