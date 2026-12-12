# Tiến độ – Echoes of Eden (làm lại từ đầu)

## Tóm tắt nhiệm vụ (viết trước khi bắt đầu, 2026-12-10)
1. Phải làm lại vì các lần trước agent tiếp tục làm trên scene, menu, HUD và giao diện của bản thử nghiệm cũ, trong khi GDD (CLAUDE.md Phần 3, mục 0.1) đã hủy toàn bộ bản thử nghiệm đó.
2. Cấm mở, sửa, copy hay lấy làm mẫu bất kỳ scene, prefab, UI, menu, HUD, font, script gameplay hay hình ảnh nào của dự án cũ; chỉ giữ package còn dùng và tài nguyên thô hợp với GDD mục 13.
3. Cấm xóa bất cứ thứ gì trước khi sao lưu xong (tag `legacy-prototype-final`, nhánh `archive/old-prototype`); mọi thứ mới nằm trong `Assets/_EchoesOfEden/`.
4. Giao diện mới là cuốn nhật ký hành trình: nền giấy cũ, nét mực vẽ tay, biểu tượng phác thảo, góc giấy sờn; màu nhấn duy nhất là xanh nhạt phát sáng của Mầm; chữ Be Vietnam Pro và Lora hiển thị đủ dấu tiếng Việt.
5. HUD tối giản, chỉ hiện khi chỉ số thay đổi hoặc khi chiến đấu và tự mờ đi; menu chính là cảnh 3D đồng cỏ cắm trại lúc hoàng hôn, không dùng UI mặc định của Unity, nút kiểu mobile, gradient bóng bẩy hay neon.

---

## Giai đoạn 0 – HOÀN THÀNH – 2026-12-10

### Skill được chọn
Đã có khoảng 60 skill cá nhân (`~/.claude/skills`) và 78 skill CCGS trong `.claude/skills`. Chọn:
- **Unity:** `scenario-unity-expert` (batch mode, `-executeMethod`), `scenario-unity-architecture` (ScriptableObject cho dữ liệu), `scenario-unity-ui` (menu, HUD, TextMeshPro), `scenario-unity-shaders` (shader URP viết tay cho nét màu nước), `scenario-unity-rendering-lighting` (URP, ánh sáng hoàng hôn), `scenario-unity-animation` (Mixamo/Humanoid), `scenario-unity-pipeline-automation` (AssetPostprocessor cho import mặc định), `scenario-unity-world-building` (đồng cỏ cắm trại).
- **3D:** `blender-core`, `blender-stylized-npr`, `blender-export-pipelines` (khi cần tạo đạo cụ mới).
- **Hiệu năng:** `scenario-unity-performance`, `perf-profile`.
- **Không dùng:** skill Godot/Unreal, skill web/three.js, skill live-ops.

Ghi chú: phiên này không có công cụ Unity MCP, nên mọi thao tác với Unity chạy bằng batch mode (`Unity.exe -batchmode -executeMethod ...`); kiểm tra Play Mode bằng bản build Windows chạy kịch bản tự kiểm tra.

### Kế hoạch
| Giai đoạn | Việc |
|---|---|
| 1 – Sao lưu | Commit toàn bộ trạng thái, tag `legacy-prototype-final`, đưa nhánh `archive/old-prototype` lên commit đó, chuyển sang nhánh `rebuild/echoes-of-eden`. Các gói trả phí bị gitignore không nằm trong git, nên di chuyển chúng ra thư mục sao lưu ngoài dự án thay vì xóa hẳn. |
| 2 – Kiểm kê | Script Python quét `Assets/`, GUID, package, Build Settings → `Docs/audit_legacy.md`. |
| 3 – Dọn dẹp | Xóa mục XÓA (kèm `.meta`), chuyển mục GIỮ VÀ CHUYỂN vào `_EchoesOfEden/`, gỡ package thừa, xóa `Library/ Temp/ obj/`, làm sạch Build Settings. |
| 4 – Nền móng | Thư mục theo Luật 3; scene Boot, MainMenu, Prologue, Map01_Wano; hệ UI nhật ký (giấy, mực, font Việt); menu chính 3D hoàng hôn; tạo nhân vật; HUD tối giản; điều khiển nhân vật, chỉ số sinh tồn, kho đồ, thu thập, chế tạo (lộ trình bước 2). |
| 5 – Hiệu năng | AssetPostprocessor đặt import mặc định; áp dụng lại cho asset đã giữ; đo FPS bằng ProfilerRecorder/FrameTimingManager. |
| 6 – Tự kiểm tra | Build, chạy Boot → MainMenu → tạo nhân vật → Prologue tự động, chụp màn hình vào `Docs/screenshots/`, so với GDD mục 13, sửa chỗ chưa đạt. |

## Giai đoạn 1 – HOÀN THÀNH – 2026-12-10
- Git đã có sẵn, kèm `.gitignore` chuẩn Unity (bỏ qua Library, Temp, Obj, Build, Logs, UserSettings) và Git LFS cho fbx, png, psd, wav, mp3… (`.gitattributes`, 49 file đang nằm trong LFS).
- Commit toàn bộ trạng thái hiện tại: `b2b8714`. Tag `legacy-prototype-final` trỏ vào commit đó. Nhánh `archive/old-prototype` đã có từ trước và là tổ tiên của commit này, nên được đưa lên `b2b8714` (không mất lịch sử nào).
- Làm việc tiếp trên nhánh `rebuild/echoes-of-eden`.
- **Không push lên remote.** `origin` (github.com/mrstan556T/MyOpenWorld) là repo công khai và hiện chỉ có commit đầu tiên; lịch sử cục bộ có commit `14366d4` chứa gói trả phí BIPER Combat Girls. Push tag hoặc nhánh sẽ phát tán gói trả phí, trái giấy phép Asset Store. Bản sao lưu cục bộ đã đủ; khi nào muốn đưa lên mạng thì cần repo riêng tư hoặc viết lại lịch sử.
- Các gói trả phí và file sinh ra bị gitignore (ToonScapes, Suriyun, Leartes, Forst, BIPER, Colony Simulator, RPG Tiny Hero, Monsters Ultimate Pack, icon render, Tripo bridge) không có trong git. Ở Giai đoạn 3 chúng được **di chuyển** (không xóa) sang `C:\GameDev\MyOpenWorld_LegacyBackup\` với cùng đường dẫn; bản gốc của các gói này cũng còn trong `G:\My Drive\TainguyenUnity\`.

## Giai đoạn 2 – HOÀN THÀNH – 2026-12-10
- `Docs/audit_legacy.md`: scene, thư mục và dung lượng, 50 asset nặng nhất, package và mức sử dụng, Build Settings, thư mục Resources và đường dẫn nạp bằng chuỗi, asset không được tham chiếu (416 asset, danh sách đầy đủ ở `Docs/audit_unreferenced_assets.txt`), bảng phân loại XÓA / GIỮ VÀ CHUYỂN / GIỮ NGUYÊN.
- `Assets/` trước khi dọn: 4,43 GB (2.695 file). ToonScapes chiếm 3,36 GB.
- Giữ và chuyển: 18 animation Mixamo, model Tsuyu (thô) và 10 animation cơ bản của rig Suriyun, cấu hình URP. Mọi thứ khác của bản cũ bị xóa.

## Giai đoạn 3 – HOÀN THÀNH – 2026-12-10
- Đã xóa toàn bộ mục XÓA (kèm `.meta`): `Assets/_Game/`, scene mẫu, TutorialInfo, Readme, Input Actions mẫu. Các gói trả phí bị gitignore được chuyển sang `C:\GameDev\MyOpenWorld_LegacyBackup\` (4,2 GB) thay vì xóa hẳn.
- Đã chuyển các mục GIỮ VÀ CHUYỂN vào `Assets/_EchoesOfEden/` (Mixamo, Tsuyu thô, animation Suriyun cơ bản, cấu hình URP), chi tiết ở `Docs/audit_legacy.md` mục 8.
- Đã gỡ 8 package không dùng, làm trống Build Settings, xóa `Library/` (4,6 GB), `Temp/`, `obj/`.
- `Assets/`: 4,43 GB → 139 MB. Tổng giảm khoảng 8,9 GB (tính cả Library).
- Vấn đề: Unity Hub tự mở lại editor giữa chừng và khóa `Library/`; đã đóng editor và tiến trình MCP for Unity cũ để xóa xong. `.gitignore` đã đổi sang đường dẫn mới cho Tsuyu, Suriyun và Mixamo, vì repo công khai.

## Giai đoạn 4 (bản đầu, phong cách nhật ký màu nước – đã bị thay, xem "MỞ LẠI" bên dưới) – 2026-12-11
- Cấu trúc thư mục theo Luật 3. Scene mới `Boot`, `MainMenu`, `Prologue`, `Map01_Wano` đều được sinh bằng code (`Scripts/Editor/EdenBuilder.cs`, menu "Echoes of Eden/Build All"), nên dựng lại được bất cứ lúc nào mà không đổi GUID.
- Giao diện nhật ký hành trình: giấy cũ, mực vẽ tay, màu nhấn xanh Mầm `#8FE3B5`. Font Be Vietnam Pro (giao diện) và Lora (tiêu đề) dạng TMP SDF tĩnh, chứa đủ ký tự tiếng Việt; chuỗi test GDD 13.4 đạt ở cả 5 font. Đã gỡ LiberationSans và EmojiOne mặc định của TMP.
- Menu chính: cảnh 3D đồng cỏ cắm trại lúc hoàng hôn (cỏ gió, lửa trại, lều, xe hàng có khăn đỏ), nhạc placeholder Bài Ru Địa Đàng (giai điệu hộp nhạc tự soạn, `Audio/Music/Source~/make_placeholder_audio.py`). Màn tạo nhân vật 2 trang: ngoại hình, giới tính, `{player_name}`, `{pet_name}` (mặc định "Mực"), chọn 1 trong 4 trường phái với nội tại, vũ khí sở trường và chỉ số theo GDD 4.4.
- HUD tối giản tự ẩn: 4 biểu tượng sinh tồn góc dưới, mảnh giấy "Việc cần làm", lời nhắc phím, ghi chú giữa màn hình, thông báo nhỏ. Trang nhật ký (túi đồ) và trang tạm dừng.
- Phần mở đầu chơi được: bốc 4 bao hạt giống lên xe (hướng dẫn thu thập và kho đồ), nhặt que, đá, sợi, quả mọng, lấy nước, chế tạo rìu đá. Wano: bản phác bìa rừng với cổng torii, đèn đá, đền đổ nát phủ rễ đen.
- Hậu kỳ màu nước (Render Graph `WatercolorFeature`), shader Eden/Watercolor, Eden/Grass, Eden/Glow, Eden/Fire.
- Tự kiểm tra trong editor (`Docs/screenshots/wip/report.md`): Boot → MainMenu → tạo nhân vật → Prologue → nhặt bao → nhật ký → tạm dừng → Map01_Wano, 0 lỗi Console. FPS ở 1080p trên RTX 2050 laptop: MainMenu 120 (1% thấp 69), Prologue 119,7 (69), Wano 119 (73,6) (giới hạn 120).
- Đã sửa sau lần chụp đầu: cỏ thấp và mảnh hơn, hoa nhỏ có màu thay cho ô vuông trắng, cỏ Wano xanh hơn, chữ thẻ trường phái không chồng nhau, ghi chú HUD không đè "Việc cần làm", mục tiêu không còn mang từ Prologue sang Wano.
- TODO: nhân vật người chơi đang dùng model Tsuyu (thô, gitignore). Trang phục chưa hợp với "người khuân vác bình thường", chưa có model nam; cần thay bằng model nhân vật tự làm hoặc model miễn phí hợp phong cách. Chưa có model chó `{pet_name}`, NPC đoàn xe, Mầm.

## Giai đoạn 0 (bổ sung) – HOÀN THÀNH – 2026-12-11 – ảnh tham chiếu sau khi CLAUDE.md đổi phong cách
CLAUDE.md đã đổi phong cách sang **3D chân thực, ánh sáng điện ảnh** và **UI điện ảnh tối giản**. Toàn bộ giao diện nhật ký giấy/mực, hậu kỳ màu nước, nhân vật dạng khối và cây cối low-poly làm ở Giai đoạn 4 trước đây là **sai** và phải làm lại.

**`Docs/ui_reference/` – có đủ 10/10 ảnh:** Menu chính, Tạo nhân vật, HUD trong game – Wano, Nhật ký – Túi đồ và chế tạo, Trận boss – Thanh Tha Hóa, Bản đồ 1–5.
**`Docs/concept_art/` – đã có đủ 25/25 ảnh** (6 ảnh môi trường + 19 ảnh nhân vật/boss/quái theo Phần 4 `CLAUDE.md`). Môi trường dựng theo chữ ở GDD 13 và bảng màu trong các ảnh "Bản đồ 1–5".

**Phong cách thấy trong ảnh mẫu (5 dòng):**
1. **Bố cục:** cảnh 3D chiếm toàn màn hình, chữ nằm sát lề (lề ~110 px ở 2560 px); menu chính là cột chữ bên trái trên dải tối, tạo nhân vật chia hai cột (Người Lữ Hành trái, Trường phái phải) để trống giữa cho nhân vật; HUD: la bàn mảnh trên giữa, nhiệm vụ trên phải, chỉ số dưới trái, vũ khí và 3 chiêu dưới phải, lời nhắc phím ở giữa.
2. **Màu:** nền đen/nâu than trong mờ, chữ trắng ngà `#EDE6DA`, màu nhấn vàng đồng `#D6B47A` cho mục đang chọn, nhãn nhỏ và nút chính; xanh Mầm `#A6F0D0` chỉ ở chấm sáng "Mầm cảm nhận…"; máu đỏ trầm, khát/thể lực trắng ngà; thanh Tha Hóa đỏ tía → trắng sáng có vạch sáng ở ranh giới.
3. **Kiểu chữ:** tiêu đề Noto Serif có chân, nét mảnh (logo "ECHOES OF EDEN" in hoa giãn chữ rất rộng, phụ đề nghiêng); chữ giao diện Be Vietnam Pro nét mảnh; nhãn nhỏ IN HOA giãn chữ rộng (BƯỚC 1 / 2, TÊN CỦA BẠN, BẰNG CHỨNG · 3 / 6).
4. **Viền và thanh:** khung là hình chữ nhật góc vuông, viền 1 px trắng ngà mờ (~20%), mục đang chọn viền vàng đồng và nền ấm hơn một chút; thanh trạng thái mảnh 2–4 px không viền, không bo; biểu tượng nét mảnh đơn sắc (ô túi đồ, phím Q/E/R trong ô vuông nhỏ).
5. **Ánh sáng (bảng màu bản đồ):** Wano hoàng hôn hồng tím xen sương xanh tím, đèn lồng cam; Núi Tuyết xám chì tán xạ lạnh, một đốm lửa cam; Biển Bão xanh lam đậm, sét trắng; Dung Nham gần như tối, chỉ có ánh đỏ cam của dung nham; Vườn Địa Đàng xanh ngọc phát quang, sương trắng sữa, tím nhạt.

**Quyết định kỹ thuật:** giữ **URP chất lượng cao** (GDD 13.1 cho phép khi máy mục tiêu – laptop RTX 2050 – không giữ nổi 60 FPS với HDRP): vật liệu PBR, sương, ACES, bloom nhẹ, vignette nhẹ, film grain rất nhẹ, chỉnh màu theo bản đồ bằng Volume. Bỏ hậu kỳ màu nước, shader Watercolor/InkReveal và toàn bộ sprite giấy/mực.

## Giai đoạn 4 – MỞ LẠI – 2026-12-11
Phần logic (scene, điều khiển, sinh tồn, kho đồ, chế tạo, xây dựng, cốt truyện mở đầu và Wano) vẫn dùng được. Phải làm lại: hệ giao diện theo `Docs/ui_reference/`, font Noto Serif + Be Vietnam Pro nét mảnh, render pipeline và hậu kỳ, vật liệu PBR, cây cối/địa hình/nhà cửa chân thực, NPC tỉ lệ người thật, chó và Mầm trông như thật.

## Lộ trình GDD 12 – bước 2 và 4 (đang làm) – cập nhật 2026-12-11
- **Phần mở đầu (GDD 5.0):** chơi được trọn vẹn: bốc bao hạt giống, gặp 4 người đoàn xe, ném que với `{pet_name}`, đánh hơi tìm đồ cho Bé Còi, buộc khăn đỏ, nấu ăn bên lửa, lời hứa "Ở lại canh xe nhé. Mình quay lại ngay.", rồi CS01 (placeholder).
- **Nhân vật người chơi:** đã thay Tsuyu bằng 2 thân Mixamo "Peasant Girl" và "Peasant Man", hợp với người khuân vác bình thường; áo nữ được vẽ lại thành áo vải lanh kín cổ. Shader Eden/Watercolor có mặt nạ tô màu (R da, G tóc, B áo), nên màu ở màn tạo nhân vật áp lên model thật. Đổi giới tính thì đổi thân. Cả thư mục `Art/Models/Characters/Traveler` bị gitignore vì là tài nguyên Mixamo. Script tạo mặt nạ: `Tools/make_traveler_masks.py`. Đã xóa Tsuyu (24 MB) và 9 material cũ; GUID đã kiểm tra là không còn tham chiếu.
- **Wano (GDD 5.1, bước 1–3):**
  - Tỉnh dậy, quay về xe hàng bị phá: bao hạt giống vương vãi, chỗ `{pet_name}` hay nằm trống trơn.
  - Thu thập tre, sợi, que; chế tạo bộ "Lều tre"; dựng bằng hệ thống xây dựng mới (`Building/BuildPlacer`, phím B, R xoay, chuột trái dựng). Ô xem trước báo chỗ dựng được hay không (độ dốc, va chạm). Công trình được lưu vào save.
  - Nghỉ trong lều đến sáng: hồi thể lực, tự lưu. Ban đêm nghe tiếng sủa xa; sáng ra có hàng dấu chân dẫn tới đền cổ.
  - Gỡ 3 nút rễ đen, giải cứu Mầm. Mầm giơ lá, người chơi tự bấm F để "Đập tay" (IK tay chạm lá, chớp sáng, âm thanh), sau đó dùng được bất cứ lúc nào.
  - Mầm theo người chơi, run và nhấp nháy khi gần rễ đen và gần dấu chân chó. Không có lời giải thích nào (giữ đúng GDD 2.8).
- **Âm thanh mới** (làm bằng earshot): tiếng Mầm ríu rít, tiếng đập tay, tiếng rên khẽ, tiếng giật rễ.
- **Số liệu** nằm trong `Data/Config/WanoConfig` (bán kính, số tiếng sủa, thời lượng đêm, lời thoại) và công thức `recipe_bamboo_shelter`.
- **Tự kiểm tra:** 0 lỗi, 0 cảnh báo; mọi bước Wano đều OK.
- **Hiệu năng** (1080p, RTX 2050 laptop, giới hạn 120 FPS):

  | Cảnh | FPS trung bình | FPS 1% thấp | GPU (ms) |
  |---|---|---|---|
  | MainMenu | 119,9 | 83,4 | 5,5 |
  | Prologue | 119,8 | 72,1 | — |
  | Prologue lúc chạng vạng | 119,8 | 71,2 | — |
  | Wano | 119,9 | 78,3 | 6,1 |
  | Wano khi Mầm đi theo | 120 | 84,7 | — |

- **Sửa nhỏ:** thông báo HUD tự giãn chiều cao theo nội dung, không còn bị cắt chữ.
- **Còn lại:**
  - Wano bước 4 trở đi: làng, Cô Lụa, tuần tra và thanh nghi ngờ, cuộn giấy bằng chứng, giải cứu Cửu Hồng Vệ, CS02, boss Orochi, CS03.
  - Thư mục `Scripts/Combat` còn trống, phải làm lại bước 3 (4 trường phái, 10 vũ khí, nguyên tố).
  - Easter egg E10; animation ngồi cho người chơi; giai đoạn 5 và 6.
- **TODO:** model nam Mixamo có khuôn mặt hơi dữ. Có thể thay sau bằng model tự làm trong Blender.

## Đợt 1 đại tu hình ảnh chân thực (cập nhật 2026-12-11)
- **Dọn sạch tàn dư cũ:** đã gỡ bỏ toàn bộ 8 material cũ dưới `Art/Materials/`, 4 shader màu nước/bầu trời cũ (`EdenWatercolor`, `EdenWatercolorPost`, `EdenInkReveal`, `EdenSky`), `WatercolorFeature.cs` (cùng hàm gỡ trong `EdenContent.cs`), và 5 mesh chó procedural cũ (`dog_*.asset`) + code fallback trong `EdenMeshes*` và `DogCompanion.cs`.
- **Ánh sáng, lửa trại & không khí:**
  - Lửa trại (`FlameParticles`): gom ngọn tự nhiên (`startSpeed = 0`, bán kính nhỏ, nhiễu dịu).
  - `MainMenu`: xoay HDRI bầu trời + chỉnh góc nắng hoàng hôn (`11°, 152°`), thu hẹp dải tối bên trái (`0.54`), đặt Mực (đeo khăn đỏ) ngồi hướng mặt về phía camera cạnh lửa trại & xe hàng.
  - `Map01_Wano`: chuyển ánh sáng sang chiều tối xanh tím theo `map01_wano.png`, gắn `PointLight` + lõi phát sáng cam ấm cho đèn đá và lồng đèn giấy (`M_PaperLanternGlow`) trong làng Wano.
- **Người Lữ Hành nam chân thực (`Model_M`):**
  - Thay model Mixamo stylized bằng model PBR người thật `human_5e025a` (*"Medieval Peasant Warrior"* của **Azura_SQ**, Sketchfab `5e025a48c7e448ab9feeefe0d60ced73`, CC Attribution — đã ghi công ở `Docs/asset_credits.md`).
  - Xử lý trong Blender (`EdenHumans`): decimate còn ~22.8k polys, tách sạch phần tay dính thân/túi/bao kiếm, đưa sang T-pose, dựng bộ xương Humanoid 21 xương chuẩn Unity (`Traveler_M.fbx`), tạo 4 texture PBR ≤2048px (`Traveler_M_diffuse/normal/specular/mask`) và tích hợp hàm `MapStandardHumanoid` trong `EdenCharacter.cs`. Kiểm chứng qua `28_traveler_male.png` đạt animation Humanoid mượt, tint áo dân làng đúng vùng vải.
- **Tự kiểm tra (`Docs/screenshots/wip/report.md`, 2026-12-11 23:44):** 0 lỗi Console, 0 cảnh báo. Hiệu năng 1080p trên RTX 2050 laptop:

  | Cảnh | FPS trung bình | FPS 1% thấp | GPU (ms) |
  |---|---|---|---|
  | MainMenu (camp at sunset) | 116,4 | 62,0 | 7,26 |
  | Prologue (gameplay, HUD) | 119,7 | 68,5 | 5,99 |
  | Prologue at dusk (dog, convoy, fire) | 120,0 | 69,6 | 5,59 |
  | Map01_Wano (opening) | 119,8 | 77,0 | 5,85 |
  | Map01_Wano with Mầm following | 119,4 | 78,2 | 5,50 |
  | Map01_Wano village square | 120,0 | 76,4 | 5,56 |

- **Ưu tiên còn lại (Đợt 2):**
  1. Người Lữ Hành nữ chân thực (`Model_F`) — ĐÃ HOÀN THÀNH ở Đợt 2A dưới đây.
  2. Thay NPC đoàn xe (`Cô Lụa`, `Anh Đá`, `Bé Còi`, `Ông Tám`) và dân làng/lính tuần tra Wano từ khối `EdenScenes.Person` sang người thật có rig — ĐÃ HOÀN THÀNH ở Đợt 2A dưới đây.
  3. Dựng Mầm 3D chân thực theo `Docs/concept_art/mam.png` (subsurface, lõi xanh, 2 lá, 4 chân rễ).
  4. Thay lều, xe hàng, bao gạo, đền, torii, nhà làng Wano, rễ đen bằng model PBR/scan; tiếp tục GDD 5.1 và hệ chiến đấu (`Scripts/Combat`); hoàn tất Giai đoạn 5 & 6.

## Đợt 2A – Mở rộng bản đồ, nhân vật nữ, NPC Humanoid & diễn xuất điện ảnh (cập nhật 2026-12-12)
- **Mở rộng bản đồ & thiên nhiên PBR (`EdenScenes.cs`, `EdenRealAssets.cs`):**
  - Mở rộng `terrain_camp` lên `600m × 600m` và `terrain_wano` lên `680m × 680m`, đặt vòng núi chân trời (`SM_Mountain.prefab`), tích hợp cây thông BOTD URP (`Forst`), bụi/cây/dương xỉ/đá (`LeartesStudios`), `CTI_WindZone`, và bộ chuyển đổi `NormalizeExternalMaterials` đưa toàn bộ material lá/cây bên ngoài về `Eden/Foliage` (khớp Depth Priming `m_DepthPrimingMode 2` của URP 17, triệt tiêu hoàn toàn hiện tượng cây xanh trơn).
- **Người Lữ Hành nữ (`Model_F`) & 10 NPC Humanoid thực tế (`EdenCharacter.cs`):**
  - Ghép đầu/tóc/bàn tay/giày thực tế từ `Valery` (`xander.dice`, CC-BY) với váy nông dân trung cổ (`Red_Ilya`, CC-BY) trong Blender, bake đủ 4 map PBR `2048px` + `Traveler_F_mask.png`, rig Humanoid 21 xương (`Traveler_F.fbx`, cao `1.64m`) và sửa cổ áo ôm gọn.
  - Rig và xuất 10 prefab NPC Humanoid (`P_Npc_npc_co_lua`, `npc_anh_da`, `npc_be_coi`, `npc_ong_tam`, `wano_villager_a/b`, `wano_kid`, `wano_elder`, `wano_sayo`, `wano_retainer` áo đỏ), tận dụng `Medieval Peasant` (`Quatrilion`, CC-BY) và biến thể `Traveler_M/F`; đã cập nhật `Docs/asset_credits.md`.
- **Thư viện animation Humanoid & diễn xuất tương tác (`CharacterActing.cs`, `AC_Traveler`, `AC_Npc`, `ThirdPersonCamera.cs`, `DialogueBox.cs`, `EdenStory.cs`):**
  - Nhập 15 clip Mixamo Acting (`Breathing Idle`, `Walking`, `Standard Run`, `Box Idle`, `Jogging With Box`, `Crouching Idle`, `Crouched Walking`, `Sitting Idle`, `Kneeling Idle`, `Talking`, `Looking Around`, `Pull Plant`, `Throw`, `Waving`, `Head Nod Yes`) + `Picking Up`/`Gathering Objects`/`Jump`; dựng lại `AC_Traveler` và `AC_Npc` có IK pass.
  - Bổ sung `CharacterActing` (IK nhìn mắt/đầu, chuyển `Talk`/`Listen`/`WorkStyle`/cử chỉ), camera hội thoại Over-The-Shoulder kèm DOF (`ThirdPersonCamera`), viền đen điện ảnh + nút lựa chọn câu thoại (`DialogueBox` + `EdenStory` giữ đúng GDD 2.8 không spoil sớm).
  - Bổ sung cúi ẩn nấp (`C`, giảm tầm nhìn và nghi ngờ của tay sai Wano), vác bao hạt giống 3D trên vai, quỳ buộc khăn/chia cơm cho Mực, ngồi thật bên lửa trại (`Rest`), ném que/đá (`Throw`), nhổ rễ đen (`Pull`) và banner tên khu vực (`HudController.ShowAreaBanner`).
- **Tự kiểm tra (`Docs/screenshots/wip/report.md`, 2026-12-12 00:51):** `101/101` bước **OK**, **0 lỗi Console, 0 cảnh báo**. Đã kiểm tra ảnh chụp `01_main_menu`, `04_prologue_arrival`, `11_dialogue`, `14_rest_by_fire`, `10_wano`, `28_traveler_male`, `29_traveler_female`, `30_village`, `31_villager_talk`: cây lá sắc nét, OTS hội thoại đúng góc, nhân vật nam/nữ và tay sai áo đỏ đúng tỉ lệ thực.

  | Cảnh (1920×1080, RTX 2050) | FPS trung bình | FPS 1% thấp | GPU (ms) | Tris |
  |---|---|---|---|---|
  | MainMenu (camp at sunset) | 114,6 | 60,1 | 7,21 | 6,07M |
  | Prologue (gameplay, HUD) | 116,0 | 61,0 | 6,89 | 4,68M |
  | Prologue at dusk (dog, convoy, fire) | 118,8 | 72,6 | 5,38 | 1,88M |
  | Map01_Wano (opening) | 114,7 | 85,4 | 8,31 | 10,18M |
  | Map01_Wano with Mầm following | 114,6 | 86,2 | 8,32 | 9,26M |
  | Map01_Wano village square | 116,1 | 70,3 | 6,78 | 6,22M |

- **Đợt 2B – HOÀN THÀNH – 2026-12-12 (Nâng cấp kiến trúc thực tế, Mầm 3D & mở rộng Làng Wano ~3×):**
  - **Sửa lỗi trọng số tay áo (`npc_ong_tam`, `wano_retainer`)**: Tách chính xác trọng số áo khỏi xương cánh tay trong Blender (commit `6720ded`), kiểm chứng ảnh chụp `12_dog.png` và `28_traveler_male.png` không còn lỗi kéo dãn/gai nhọn.
  - **Trích xuất & chuẩn hóa tài sản thực tế (`Medieval Lakeside Town`)**: Nạp chọn lọc 71 prefab từ Drive (`SM_Old_Well_01`, `SM_Stall_01..03`, `SM_Bridge_03`, `SM_Cart`, `SM_Cart02`, `SM_WoodCart01`, `SM_Fence*`, `SM_Barrel*`, `SM_Bench_01`, `SM_ClothesRope`, `SM_DM_StreetLamp_01`, `SM_StoneEntranceArch_01`, `SM_StoneWall`, `SM_HayStack*`, `SM_Ivy*`, v.v.) vào thư mục gitignored `Assets/LeartesStudios/MedievalLakesideTown/Art/`; nâng cấp `ConvertExternalMaterial` đọc trực tiếp `m_SavedProperties.m_TexEnvs` từ ShaderGraph/HDRP sang `URP/Lit` và `Eden/Foliage` (không còn prop trắng bệch hay tán hoa anh đào phát sáng quá gắt).
  - **Model Blender PBR thay thế khối thô (`EdenRealAssets.BuildHeroPrefabs`)**: Tạo mới `mam.fbx` (`mam_real` theo `Docs/concept_art/mam.png`), `convoy_cart_real.fbx`, `seed_sack_real.fbx`, `camp_tent_real.fbx`, `black_roots_real.fbx`, `wano_house_real_a/b.fbx`, `wano_gate_real.fbx`, `wano_shrine_real.fbx` phủ vật liệu scan Poly Haven 2K (`japanese_cedar_planks`, `hinoki_planks`, `roof_planks`, `rough_linen`, `hessian_230`, `sakura_bark`, `weathered_planks`, `aerial_grass_rock`); sửa phép nhân quaternion bảo toàn trục dựng thẳng và đặt `flowersPerSquareMeter = 0f` (loại bỏ hoa cọc giả).
  - **Mở rộng Làng Wano ~3× (`EdenScenes.Village.cs`, `EdenScenes.cs`)**: Nâng cấp Quảng trường trung tâm + Sân kho thuế, bổ sung **Khu chợ Đông & Xưởng thủ công (`EastMarket`)** kèm cầu gỗ và đội tuần tra `Retainer_Market`, và **Khu bậc thang phía Bắc (`NorthTerrace`)** với cổng đá cổ và dãy nhà Á Đông + 6 cư dân sinh hoạt nền (không ảnh hưởng điều kiện quest `WanoVillage.AutoPlay`); tăng vòng núi chân trời lên 12 đỉnh khép kín.
  - **Tự kiểm tra cuối (`Docs/screenshots/wip/report.md`, 2026-12-12 03:31):** Toàn bộ 35 ảnh chụp & quy trình Boot → MainMenu → Tạo nhân vật → Prologue → Wano → Làng Wano đạt **OK**, **0 lỗi Console, 0 cảnh báo**. Kiểm tra trực tiếp `01_main_menu`, `04_prologue_arrival`, `17_cs01_roots`, `24_wano_mam_trapped`, `25_wano_mam_offers_leaf`, `28_traveler_male`, `30_village`, `31_villager_talk`, `32_guard_suspicious`.

  | Cảnh (1920×1080, RTX 2050) | FPS trung bình | FPS 1% thấp | GPU (ms) | Tris |
  |---|---|---|---|---|
  | MainMenu (camp at sunset) | 117,6 | 61,5 | 6,64 | 6,47M |
  | Prologue (gameplay, HUD) | 118,9 | 63,4 | 6,50 | 4,97M |
  | Prologue at dusk (dog, convoy, fire) | 116,7 | 68,5 | 6,68 | 8,86M |
  | Map01_Wano (opening) | 108,3 | 98,0 | 8,76 | 11,52M |
  | Map01_Wano with Mầm following | 109,2 | 101,4 | 8,69 | 10,67M |
  | Map01_Wano village square (retainers, villagers) | 115,7 | 95,1 | 7,01 | 7,56M |

- **Đợt 3 – HOÀN THÀNH – 2026-12-12 (Nâng cấp đồ họa 1080p gốc, SSAO, Humanoid BIPER MoCap, Cỏ gió lùa & Kiến trúc Làng Wano phong cách Ghost of Tsushima):**
  - **Render Pipeline & Ánh sáng điện ảnh (`EdenContent.cs`, `EdenScenes.cs`):**
    - Mở khóa độ phân giải gốc 1080p (`m_RenderScale = 1.0`, trước đó là `0.7` ~756p gây mờ), bật **SMAA High**, **Screen Space Ambient Occlusion (`SSAO`)** (`Intensity 1.25`, `Radius 0.45`, `Downsample`), nâng bóng đổ `4096×4096` với `4` cascade (`120m`) và High Soft Shadows, tinh chỉnh ACES filmic (`Contrast 16`, `PostExposure 0.55`, `FilmGrain 0.07`).
    - Cân chỉnh ánh sáng trăng xanh bạc cho `Map01_Wano` (`#b8cef7` 1.85) tương phản vùng đèn lồng cam ấm (`11.5m`, `4.0`) + bổ sung cánh hoa anh đào bay (`SakuraPetals`), cùng nắng hoàng hôn vàng ấm cho `MainMenu` / `Prologue`.
  - **Sửa rig nhân vật, texture & kho animation MoCap (`Traveler_F`, `Traveler_M`, `EdenCharacter.cs`, `CharacterActing.cs`):**
    - Sửa hoàn toàn lỗi cánh dơi / gập vai ở `Traveler_F.fbx` và đồng bộ cho 4 NPC nữ trong Blender; làm sạch và nâng độ sáng vùng vải váy/tóc trên `Traveler_F_diffuse.png`, tẩy sạch vết loang tối trên cẳng tay `Traveler_M_diffuse.png` + dịu `Traveler_M_specular.png`.
    - Trích xuất 15 clip Humanoid MoCap từ gói `BIPER CombatGirlsSwordShieldCharacterPack` trên Drive vào `Assets/_EchoesOfEden/Art/External/BiperAnims/` (gitignored), ưu tiên dùng trong `AC_Traveler`/`AC_Npc` (`SS_Idle`, `SS_Walk`, `SS_Run`, `SS_Crouch_Idle/Walk`, `CBG_Greeting`, `CBG_Smile`...); dùng `CreateFromThisModel` chuẩn hóa cơ Humanoid, loại bỏ tư thế ngồi/quỳ chìm đất ở `DefaultWorkStyle` và ngẫu nhiên hóa pha thở (`CharacterActing.OnEnable`).
  - **Cỏ rậm gió lùa (`GrassField.cs`, `EdenGrass.shader`):** Chuyển sang cụm 3–5 ngọn cỏ cong tự nhiên (mật độ `30–32`/m²), sóng gió lùa lan truyền trên đồng cỏ, gốc đổ bóng AO sâu và ánh ngược rìa lá.
  - **Model Blender PBR mới (`wano_house_real_a/b.fbx`, `black_roots_real.fbx`, `camp_tent_real.fbx`, `EdenRealAssets.cs`, `EdenScenes.Village.cs`):**
    - Nhà làng Wano 1 & 2 tầng kiểu Machiya với khung gỗ **kumiko shoji** 3D phát sáng hổ phách HDR, mái ngói cong kawara + xà rui taruki, hiên engawa & cầu thang gỗ + đèn hắt hiên nhà và đá bước dạo làng.
    - Rễ đen dạng thân rễ xoắn gồ ghề (Voronoi displace, 5.280 tris) thay cho ống gấp khúc; lều vải bạt chùng tự nhiên có dây néo cọc gỗ, vạt cửa vén mở hướng về lửa trại và đệm cuộn bên trong.
  - **Tự kiểm tra (`Docs/screenshots/wip/report.md`, 2026-12-12 07:15):** **0 lỗi Console, 0 cảnh báo**, toàn bộ 35 ảnh chụp & quy trình đều **OK** trên RTX 2050 ở **1920×1080 gốc**:

    | Cảnh (1920×1080 gốc, RTX 2050) | FPS trung bình | FPS 1% thấp | GPU (ms) | Tris |
    |---|---|---|---|---|
    | MainMenu (camp at sunset) | 104,0 | 85,5 | 9,56 | 5,97M |
    | Prologue (gameplay, HUD) | 100,1 | 96,6 | 9,93 | 2,44M |
    | Prologue at dusk (dog, convoy, fire) | 102,4 | 76,0 | 9,55 | 6,08M |
    | Map01_Wano (opening) | 80,3 | 75,8 | 11,95 | 6,29M |
    | Map01_Wano with Mầm following | 80,7 | 72,6 | 11,92 | 6,22M |
    | Map01_Wano village square (retainers, villagers) | 83,1 | 80,8 | 11,59 | 4,44M |

- **Đợt 4 – HOÀN THÀNH – 2026-12-12 (Nâng cấp kiến trúc & nhân vật Sketchfab CC-BY chân thực, rig Humanoid 21 xương trong Blender, khôi phục cỏ DepthNormals & tối ưu 60+ FPS):**
  - **Kiến trúc & Đạo cụ Sketchfab CC-BY (`EdenRealAssets.BuildSketchfabPrefabs`, `EdenScenes.cs`, `EdenScenes.Village.cs`, `Docs/asset_credits.md`):**
    - Nhập, chuẩn hóa tỷ lệ và tạo prefab PBR cho 6 asset kiến trúc/đạo cụ thực tế từ Sketchfab CC-BY: `sf_jp_house_a` (`jp_village_house`, 23.434 tris), `sf_jp_house_b` (`jp_shirakawa_house`, 23.998 tris), `sf_jp_shrine` (`jp_shrine`, 25.437 tris, sửa tên texture `slot_004_*`/`slot_005_*` khớp material `_004`/`_005`), `sf_jp_torii` (`jp_torii`, 15.564 tris), `sf_jp_lantern` (`jp_stone_lantern`, 3.140 tris phát sáng HDR), và `sf_medieval_tent` (`medieval_tent`, 19.999 tris 2 mặt vải); gán toàn bộ vào trại Prologue, đền Wano, đường đèn lồng đá và làng Wano.
  - **Nhân vật người & NPC Sketchfab CC-BY rig trong Blender (`EdenSFRig`, `EdenCharacter.cs`, `EdenRealAssets.cs`):**
    - Đo tọa độ khớp theo mesh chuẩn `Traveler_M.fbx`, dựng bộ xương Humanoid 21 xương đối xứng (`Hips..Head`, `Left/RightShoulder..Hand`, `Left/RightUpperLeg..Toes`) trong Blender cho `woman_elizabeth` (`1.65m`), `samurai_guard` (`1.78m`, khóa cứng kiếm `blinn5` vào `Hips` và tách island giáp trụ), và `boy_kid` (`1.32m`, làm dịu màu áo hoodie), giới hạn tối đa 4 xương/vertex và xuất FBX chuẩn rest pose.
    - Tích hợp vào `EdenCharacter.cs` (`Model_F`, `wano_retainer`, `npc_be_coi`, `wano_kid`, `npc_co_lua`, `wano_villager_a`, `wano_elder`, `wano_sayo`) với chế độ import giữ tên slot vật liệu (`ImportStandard`) và gán đa vật liệu PBR `URP/Lit` theo từng vai (`ApplyManifestMaterials` + `StripDotNum`), phối bảng màu trang phục/tóc riêng và bỏ thế `SS_Idle` cứng sang `Breathing Idle` / `Looking Around`.
  - **Shader cỏ `DepthNormals`, địa hình & VFX (`EdenGrass.shader`, `GrassField.cs`, `EdenScenes.cs`, `MamCompanion.cs`, `EdenRealAssets.cs`):**
    - Bổ sung pass `DepthNormals` vào `EdenGrass.shader` khớp dịch chuyển gió của `ForwardLit`, khôi phục toàn bộ thảm cỏ vàng/trăng dưới `m_DepthPrimingMode = 2` + SSAO; giữ mật độ cỏ `24`/m² (Prologue/Menu) và `18`/m² (Wano) cùng khóm cỏ/dương xỉ quét Poly Haven, khép kín địa hình kẽ núi `WanoHeight` (`z ∈ (-75, 12)`), thêm sương mù mặt đất (`GroundMist*`) và giảm bloom cho lõi Mầm.
  - **Tự kiểm tra (`Docs/screenshots/wip/report.md`, 2026-12-12 08:44):** Toàn bộ quy trình & 35 ảnh chụp đạt **OK**, **0 lỗi Console, 0 cảnh báo**. Đã kiểm tra trực tiếp `01_main_menu`, `04_prologue_arrival`, `11_dialogue`, `10_wano`, `24_wano_mam_trapped`, `28_traveler_male`, `29_traveler_female`, `30_village`, `31_villager_talk`: đồng cỏ rậm, nhân vật/NPC/lính samurai & cậu bé có đủ texture PBR, đền gỗ phong hóa rõ nét và mọi cảnh đều ≥60 FPS ở **1920×1080 gốc** trên RTX 2050:

    | Cảnh (1920×1080 gốc, RTX 2050) | FPS trung bình | FPS 1% thấp | GPU (ms) | Tris |
    |---|---|---|---|---|
    | MainMenu (camp at sunset) | 91,9 | 85,7 | 10,84 | 4,69M |
    | Prologue (gameplay, HUD) | 77,7 | 69,7 | 12,74 | 3,94M |
    | Prologue at dusk (dog, convoy, fire) | 92,1 | 88,3 | 10,68 | 9,25M |
    | Map01_Wano (opening) | 64,6 | 48,1 | 14,56 | 10,51M |
    | Map01_Wano with Mầm following | 66,2 | 64,4 | 14,31 | 9,83M |
    | Map01_Wano village square (retainers, villagers) | 74,1 | 69,2 | 12,70 | 14,64M |

- **Đợt 5 – HOÀN THÀNH – 2026-12-12 (Nâng cấp trang phục lịch sử bằng vải lanh thật, cỏ mảnh ngược nắng, lửa trại đá rêu, đại lộ tre & trăng tròn Ghost of Tsushima cho Map01_Wano):**
  - **Trang phục nữ lữ hành & NPC (`woman_elizabeth_rigged.fbx`, `PlayerAppearance.cs`, `EdenCharacter.cs`, `EdenRealAssets.cs`):**
    - Kéo dài vạt áo `blinn1` (`-0.105m` phủ qua eo) và chân váy `blinn2` dài ngang gối (`-0.145m`) trong Blender, đồng thời thu sâu lớp da bên trong áo/lưng/vai (`1499` đỉnh) để triệt tiêu hoàn toàn hiện tượng lòi da khi nói chuyện hay cử động.
    - Tạo bộ texture vải lanh dệt tay & len thô PBR (`blinn1_diff/nor`, `blinn2_diff/nor`, `blinn3_diff`) từ scan Poly Haven `rough_linen` & `hessian_230` (bỏ sọc kẻ hiện đại và lỗ rách), hỗ trợ đổi màu sống trên màn Tạo nhân vật và áo dân làng Wano via `MaterialPropertyBlock` từng slot trên `URP/Lit`.
    - Khôi phục khớp tên vật liệu `StripDotNum` + fallback đơn vật liệu giúp `npc_be_coi` và `wano_kid` (`M_material_0.007`) nhận đủ `_BaseMap`/`_BumpMap`, chỉnh tóc mờ tự nhiên (`_Smoothness 0.06f`) không bị bóng nhựa hay ánh xanh.
  - **Thảm cỏ mảnh & Ánh sáng hoàng hôn / đêm trăng (`GrassField.cs`, `EdenGrass.shader`, `EdenContent.cs`, `EdenScenes.cs`):**
    - Thu hẹp bề rộng ngọn cỏ xuống `1.5–2.5 cm`, tạo khóm 4–6 ngọn rủ tự nhiên, thêm tán xạ ngược nắng mặt trời vào `EdenGrass.shader` và hạ độ sâu AO gốc cỏ; tinh chỉnh màu cỏ vàng hoàng hôn & cỏ đêm xanh thẫm Wano.
    - Nâng cấp `Camp`: làm mượt đồi `CampHeight`, tách xô gỗ ra khỏi chân Cô Lụa, thay đĩa cam lửa trại bằng vòng 7 hòn đá rêu + 4 thanh củi cháy + 5 cục than hồng tự nhiên, thêm đĩa mặt trời lặn (`SunsetSunDisc`) và sương vàng ấm `CampGoldenMist`.
  - **Đại lộ trăng Wano & Làng Wano (`EdenRealAssets.cs`, `EdenScenes.cs`, `EdenScenes.Village.cs`):**
    - Phủ vật liệu scan Poly Haven 2K (`japanese_cedar_planks`, `rough_linen` shoji phát sáng hổ phách, `rocky_trail`) lên nhà `sf_jp_house_a`; bổ sung trăng tròn `FullMoonDisc`, 16 phiến đá lát rêu `ishidatami`, vòm tre nghiêng hai bên đường, cây hoa anh đào rủ + hạt `SakuraPetalsRoad` & bào tử tím `CorruptedSpores` quanh rễ đen; dịch `TaxYard` chống cắt góc camera `32_guard_suspicious`.
  - **Tự kiểm tra cuối (`Docs/screenshots/wip/report.md`, 2026-12-12 10:03):** Toàn bộ quy trình & 35 ảnh chụp đạt **OK**, **0 lỗi Console, 0 cảnh báo**. Kiểm tra trực tiếp `01_main_menu`, `02_character_page_1`, `04_prologue_arrival`, `11_dialogue`, `14_rest_by_fire`, `10_wano`, `24_wano_mam_trapped`, `29_traveler_female`, `30_village`, `31_villager_talk`: trang phục vải lanh sạch, lửa trại chân thực, `boy_kid` đủ texture và **100% các cảnh đạt ≥62 FPS ở 1920×1080 gốc** trên RTX 2050:

    | Cảnh (1920×1080 gốc, RTX 2050) | FPS trung bình | FPS 1% thấp | GPU (ms) | Tris |
    |---|---|---|---|---|
    | MainMenu (camp at sunset) | 89,2 | 87,3 | 11,15 | 4,90M |
    | Prologue (gameplay, HUD) | 82,3 | 80,4 | 12,06 | 4,05M |
    | Prologue at dusk (dog, convoy, fire) | 89,4 | 86,3 | 11,01 | 4,77M |
    | Map01_Wano (opening) | 62,2 | 61,0 | 15,27 | 9,38M |
    | Map01_Wano with Mầm following | 68,3 | 67,1 | 13,84 | 8,94M |
    | Map01_Wano village square (retainers, villagers) | 70,2 | 62,4 | 13,50 | 7,12M |

- **Đợt 6 (Pha A–C) – HOÀN THÀNH – 2026-12-12 (Nâng cấp tương tác IK/Acting, Thay thế toàn bộ người chơi & NPC bằng scan chân thực, Mở rộng Map01_Wano 1024×1024 m với sông nước phản chiếu, Quixel Megascans & Thành trì Orochi):**
  - **Pha A (commit `fc7cfb6`) – Rigging IK & Tương tác chân thực (`HandReachIK.cs`, `CharacterActing.cs`, `PlayerController.cs`, `DogCompanion.cs`):** Bổ sung các gói `animation.rigging`, `cinemachine`, `splines`, `terrain-tools`; dựng Foot IK, Carry IK hai tay, xoa đầu Mực, nhặt/đặt đồ, lớp cử chỉ `Mask_UpperBody`, nháy mắt/nhịp môi hội thoại và FOV chạy nhanh.
  - **Pha B (commit `4990598`) – Thay thế toàn bộ nhân vật/NPC chân thực (`SF_Chars/`, `EdenCharacter.shader`, `PlayerAppearance.cs`):** Loại bỏ toàn bộ model hoạt hình cũ; đưa vào 5 model Humanoid chân thực (`real_woman`, `real_boy` với 117 BlendShapes, Renderpeople `rp_claudia`, `rp_carla`, `rp_eric` kèm bản đồ PBR 2K + mask) với 0 lỗi Avatar.
  - **Pha C – Mở rộng thế giới `Map01_Wano` 1024×1024 m & Nước phản chiếu (`EdenWater.shader`, `EdenRealAssets.cs`, `EdenContent.cs`, `EdenScenes.cs`, `EdenScenes.Village.cs`, `GrassField.cs`, `Docs/asset_credits.md`):**
    - Tích hợp 5 gói **Quixel Megascans** miễn phí từ Fab.com tối ưu LOD0/LOD1/LOD2 + 2K PBR (`ms_cliff_large`, `ms_mossy_boulder`, `ms_jp_stone_wall`, `ms_stone_stairs`, `ms_cobblestone_path` làm lớp đường lát đá chính của Wano).
    - Tạo shader nước `Eden/Water` (`EdenWater.shader`, URP 17 Forward+, hai lớp normal sóng cuộn, Schlick Fresnel, lấp lánh ánh trăng/nắng, hòa tan mép bờ theo vertex alpha); dựng suối trại `CampSpringWater` ở Prologue và hẻm sông phía Đông `WanoRiverWater` cùng cầu gỗ `SM_Bridge_03` hai đèn đá & đá rêu, kèm lọc `minHeight` trong `GrassField.cs` ngăn cỏ mọc dưới nước.
    - Dựng dãy cầu thang núi phía Bắc (`OrochiCitadel`: 8 nhịp `ms_stone_stairs`, 3 cổng Torii, tường đá Megascans) dẫn lên nền cao `+18,5 m` đặt tháp **Thành trì Orochi** 3 tầng (`orochi_keep_hero`, `22×23,5×31,5 m`, khung kumiko shoji hổ phách) hiện rõ trên nền trời đêm trăng tròn lớn `FullMoonDisc`.
    - Tối ưu hiệu năng cho laptop RTX 2050: bỏ đổ bóng cho cây xa, đá rêu bờ sông và vách đá tầm trung–xa, đặt mật độ cỏ Wano `6,0`/m² → **100% các cảnh đạt ≥61,7 FPS ở 1920×1080 gốc**.
  - **Tự kiểm tra cuối Pha C (`Docs/screenshots/wip/report.md`, 2026-12-12 14:40):** Toàn bộ quy trình & 35 ảnh chụp đạt **OK**, **0 lỗi Console, 0 cảnh báo** trên RTX 2050 (`1920×1080` gốc):

    | Cảnh (1920×1080 gốc, RTX 2050) | FPS trung bình | FPS 1% thấp | GPU (ms) | Tris |
    |---|---|---|---|---|
    | MainMenu (camp at sunset) | 89,8 | 87,2 | 11,08 | 4,89M |
    | Prologue (gameplay, HUD) | 78,4 | 76,6 | 11,95 | 3,93M |
    | Prologue at dusk (dog, convoy, fire) | 85,8 | 83,3 | 10,79 | 4,58M |
    | Map01_Wano (opening) | 61,7 | 60,2 | 14,04 | 7,97M |
    | Map01_Wano with Mầm following | 65,3 | 63,6 | 13,14 | 7,70M |
    | Map01_Wano village square (retainers, villagers) | 66,1 | 62,4 | 13,04 | 6,10M |

- **Bước tiếp theo (GDD 5.1 & 12):** Tiếp tục cốt truyện sau sự kiện cuộn giấy thuế Wano (leo bậc thang núi tiến vào Thành trì Orochi), triển khai hệ chiến đấu (`Scripts/Combat`) và hoàn thiện đánh bóng UI/chuyển cảnh Giai đoạn 5–6.
