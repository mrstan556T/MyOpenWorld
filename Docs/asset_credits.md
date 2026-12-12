# Ghi công tài nguyên (Asset Credits)

Tài nguyên của bên thứ ba được sử dụng trong *Echoes of Eden – Dư Âm Địa Đàng* (dùng cho ghi công nội bộ và màn hình Credits trong game):

## 1. Nhân vật & sinh vật
- **Người Lữ Hành (Nam) & biến thể NPC nam/trẻ:** Chuyển thể từ model *"Medieval Peasant Warrior"* của **Azura_SQ** (Sketchfab `5e025a48c7e448ab9feeefe0d60ced73`, giấy phép **CC Attribution**), tối ưu lưới, tách tay A-pose, rig Humanoid và tạo tint mask tại `Assets/_EchoesOfEden/Art/Models/Characters/Traveler/Traveler_M.fbx` (gitignored).
- **Người Lữ Hành (Nữ) & biến thể NPC nữ:** Chuyển thể từ *"Valery tpose blender rigged woman"* của **xander.dice** (Sketchfab `1cce3c0410634a9497fec3afc1fb8eda`, **CC Attribution**) kết hợp trang phục *"Medieval Peasant Female Outfit Free"* của **Red_Ilya** (Sketchfab `b4fd5481d71e498aa3fc234e8a2a091f`, **CC Attribution**), rig 21-bone Humanoid và bake bộ texture/mask PBR tại `Assets/_EchoesOfEden/Art/Models/Characters/Traveler/Traveler_F.fbx` (gitignored).
- **Ông Tám & Tay sai Wano:** Chuyển thể từ model *"Medieval Peasant"* của **Quatrilion** (Sketchfab `ec3179e1cd2e4db591fe83e61748d8a3`, **CC Attribution**), tối ưu lưới, rig 21-bone Humanoid và bake tint mask PBR tại `Assets/_EchoesOfEden/Art/External/Npcs/` (gitignored).
- **"{pet_name}" (Mực):** Chuyển thể từ model *"PitBull"* của **Joseph AYYAD** (Sketchfab, giấy phép **CC BY 4.0**), chỉnh màu lông đen xù bạc mõm và thêm khăn quàng đỏ tại `Assets/_EchoesOfEden/Art/Models/Characters/Dog/muc.fbx`.
- **Nữ lữ hành & Sayo (Giai đoạn B):** Chuyển thể từ *"Aria Blake - Game Ready"* của **giyas3dartist** (Fab.com, **Standard License**), thay trang phục vải lanh tự nhiên và giữ nguyên rig + facial blendshapes.
- **Nhân vật đoàn xe & dân làng Wano (Cô Lụa, Dân làng, Trưởng làng – Giai đoạn B):** Chuyển thể từ bộ scan người thật **Renderpeople Free Rigged People** (`rp_claudia_rigged_002`, `rp_carla_rigged_001`, `rp_eric_rigged_001` – **Renderpeople Free Models License**), tối ưu texture 2K + mask PBR cho shader `Eden/Character`.
- **Trẻ em đoàn xe / làng Wano (Bé Còi, Trẻ làng – Giai đoạn B):** Chuyển thể từ *"teen-boy"* của **theskipper** (Sketchfab `fff65cd5b0934eff8e3a281766a52bf5`, **CC BY 4.0**), thay trang phục vải lanh mộc + giày da và giữ 117 facial blendshapes.
- **Samurai tay sai Wano (Đợt 4):** Chuyển thể từ *"Samurai"* của **MR.Sirapop** (Sketchfab `0ac619b7b276445cb69c1887dd21ede9`, **CC Attribution**).

## 2. Môi trường, thiên nhiên, đạo cụ & bầu trời
- **Sketchfab (giấy phép CC Attribution – Đợt 4, tái tối ưu trong Blender):**
  - Kiến trúc Nhật cổ Wano: *"Japanese Village House"* của **tris.blend** (`2f1124bd921540d7816391f79eb436ea`), *"Shirakawago Village Set House 1"* của **Lokomotto** (`f94da738aefc4674ab2062df5c01cd43`), *"Japanese shrine"* của **GreenG** (`56baeb7b13ba4238a2f54c363e7a3e0b`), *"Japanese Torii gate Game Asset"* của **Bazylonator** (`e12d2fa1b2b94928b8b87cb7787e2462`), *"Japanese Stone Lantern"* của **Sahir Virmani** (`e0417d1e05984727a50f9ab1451d162d`).
  - Lều trại trung cổ: *"Medieval tent"* của **rakutin** (`62f298ff9a46473085bd9342f8276e51`).
  - HDRI bầu trời: `qwantani_sunset_puresky_2k.hdr`, `qwantani_dusk_2_puresky_2k.hdr` (`Assets/_EchoesOfEden/Art/Textures/Sky/`).
  - Cây cối, đá, bụi cây, dương xỉ, đạo cụ trại/làng và các bộ texture bề mặt PBR (`diff` / `nor_gl` / `ms`) dưới `Assets/_EchoesOfEden/Art/Models/Nature/`, `Assets/_EchoesOfEden/Art/Models/Props/`, `Assets/_EchoesOfEden/Art/Textures/`.
  - **Quixel Megascans** (Fab.com, Standard Free License — đã tối ưu LOD/2K dưới `Assets/_EchoesOfEden/Art/External/Megascans/`):
    - *Nordic Forest Cliff Large* (`xibsff1`) → `ms_cliff_large`
    - *Tundra Mossy Boulder* (`vizvactdw`) → `ms_mossy_boulder`
    - *Japanese Mossy Stone Wall* (`ulldfby`) → `ms_jp_stone_wall`
    - *Historic Medieval Stone Stairs* (`xjvqdhlga`) → `ms_stone_stairs`
    - *Mossy Cobblestone Path* (`tdnlccjs`) → `ms_cobblestone_path`
  - Thành trì Orochi (*Pagoda Keep* 3 tầng, `Assets/_EchoesOfEden/Art/Models/Props/orochi_keep_hero/`) dựng thủ công trong Blender 5.2 sử dụng vật liệu gỗ/đá/ngói PBR CC0.

## 3. Phông chữ giao diện
- **Noto Serif** (`OFL-NotoSerif.txt`, Google Fonts, SIL Open Font License 1.1).
- **Be Vietnam Pro** (Google Fonts, SIL Open Font License 1.1).
