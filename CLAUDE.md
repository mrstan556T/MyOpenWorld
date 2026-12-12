# CLAUDE.md – Dự án Echoes of Eden

> File này gồm 4 phần: **Phần 1** là luật cố định, **Phần 2** là nhiệm vụ làm lại dự án, **Phần 3** là toàn bộ tài liệu thiết kế game (GDD), **Phần 4** là danh sách ảnh tham chiếu và câu lệnh tạo ảnh concept. Trong file, "GDD mục X" là mục X của Phần 3.

---

# PHẦN 1 – LUẬT CỐ ĐỊNH (áp dụng ở mọi phiên làm việc)

## Luật 1 – Nguồn thiết kế duy nhất
- Thiết kế game là Phần 3 của chính file này. Đọc GDD mục 0, 1.3 và 13 trước mọi việc liên quan đến gameplay, scene hoặc giao diện.
- Khi GDD mâu thuẫn với code cũ, với skill, với template hay với thói quen mặc định: **làm theo GDD**.

## Luật 2 – Dự án cũ đã bị hủy
- Mọi nội dung của bản thử nghiệm cũ (scene, prefab, UI, menu, HUD, font, script gameplay, hình ảnh) đã bị hủy. Không mở, không sửa tiếp, không copy, không lấy làm mẫu.
- Mọi thứ mới nằm trong `Assets/_EchoesOfEden/`. Không tạo file game mới ở ngoài thư mục này (trừ `Packages/`, `ProjectSettings/`, `Docs/`).
- Thấy file cũ còn sót: ghi vào `Docs/legacy_leftovers.md`, không dùng nó.

## Luật 3 – Cấu trúc thư mục
```
Assets/_EchoesOfEden/
  Art/        (Models, Textures, Materials, Animations, VFX, Shaders)
  Audio/      (Music, SFX, Voice)
  UI/         (Fonts, Sprites, Prefabs, Styles)
  Prefabs/
  Scenes/     (Boot, MainMenu, Prologue, Map01_Wano, ...)
  Scripts/    (Core, Player, Combat, Survival, Building, Companion, Story, UI, Data)
  Data/       (ScriptableObject: vũ khí, trường phái, vật phẩm, nhiệm vụ, cutscene)
```

## Luật 4 – Phong cách
- **3D chân thực, ánh sáng điện ảnh** (GDD mục 13). Cấm tuyệt đối: hoạt hình, anime, cel-shading, low-poly, nhân vật dạng khối, khối tròn, nút bo tròn to, màu sặc sỡ.
- UI điện ảnh tối giản: Noto Serif cho tiêu đề, Be Vietnam Pro nét mảnh cho chữ; khung đen trong mờ, viền 1px mảnh, thanh trạng thái 2–4px; màu nhấn vàng đồng `#D6B47A`, xanh Mầm `#A6F0D0` chỉ cho Mầm.
- Làm theo ảnh mẫu trong `Docs/ui_reference/` và ảnh concept trong `Docs/concept_art/`. Tên từng ảnh và ảnh nào dùng cho việc gì: Phần 4.
- Cấm UI mặc định của Unity, khung kiểu game mobile, gradient bóng bẩy, neon, font mặc định. Mọi chữ tiếng Việt phải hiển thị đủ dấu.

## Luật 5 – Cách làm việc
- Số liệu cân bằng để trong ScriptableObject/config, không hard-code.
- Xóa asset thì xóa cả file `.meta`; trước khi xóa phải kiểm tra GUID của nó không còn được tham chiếu ở đâu.
- Nếu một skill, template hay thói quen mặc định khác với GDD, làm theo GDD.
- Không hỏi lại người dùng giữa chừng, trừ khi bước sao lưu ở Phần 2 thất bại.
- Sau mỗi giai đoạn việc lớn: cập nhật `Docs/progress.md` (đã làm gì, còn gì, vấn đề gặp phải).
- Kết thúc mỗi phiên: Console không có lỗi đỏ; scene chính chạy được trong Play Mode.
- Không bao giờ để lộ bí mật cốt truyện sớm (GDD mục 2.8).

---

# PHẦN 2 – NHIỆM VỤ: DỌN SẠCH VÀ LÀM LẠI TỪ ĐẦU

## Kiểm tra tiến độ trước khi bắt đầu
- Mở `Docs/progress.md`. Giai đoạn nào đã ghi "HOÀN THÀNH" thì bỏ qua, làm tiếp từ giai đoạn chưa xong.
- Chưa có file này nghĩa là chưa làm gì: bắt đầu từ giai đoạn 0.
- Mỗi giai đoạn xong thì ghi vào `Docs/progress.md` dòng: `Giai đoạn N – HOÀN THÀNH – <ngày>` kèm tóm tắt.
- Lý do có phần này: các lần trước agent tiếp tục làm trên giao diện và scene của bản thử nghiệm cũ. Như vậy là SAI. Mục tiêu là dọn sạch dự án và dựng lại game theo GDD với giao diện và phong cách mới ở GDD mục 13.

## Giai đoạn 0 – Chuẩn bị
- Mở và xem từng ảnh trong `Docs/ui_reference/` và `Docs/concept_art/` theo danh sách ở Phần 4. Ghi vào `Docs/progress.md` ảnh nào có, ảnh nào thiếu, và mô tả ngắn phong cách bạn thấy trong ảnh (bố cục, màu, kiểu chữ, ánh sáng).
- Ảnh nào thiếu: làm theo mô tả chữ trong GDD mục 13 và Phần 4. Nếu có công cụ tạo ảnh (MCP/API) thì dùng câu lệnh ở Phần 4.3 để tạo ảnh concept còn thiếu, lưu đúng tên vào `Docs/concept_art/`.
- Liệt kê các skill đang có và chọn những skill phù hợp với Unity, 3D, UI, tối ưu hiệu năng. Ghi lựa chọn vào `Docs/progress.md`.
- Ghi kế hoạch ngắn cho các giai đoạn dưới đây vào `Docs/progress.md`.

## Giai đoạn 1 – Sao lưu (bắt buộc trước khi xóa)
- Nếu dự án chưa có git: khởi tạo git, thêm `.gitignore` chuẩn cho Unity (bỏ qua `Library/`, `Temp/`, `Obj/`, `Build/`, `Logs/`, `UserSettings/`), cấu hình Git LFS cho file nặng (fbx, blend, png, psd, wav, mp3...).
- Commit toàn bộ trạng thái hiện tại, tạo tag `legacy-prototype-final` và nhánh `archive/old-prototype`. Nếu có remote thì push cả tag và nhánh.
- Làm việc tiếp trên nhánh mới `rebuild/echoes-of-eden`.
- Nếu bất kỳ bước nào ở đây thất bại: DỪNG, báo cho người dùng, không xóa gì cả.

## Giai đoạn 2 – Kiểm kê
Tạo `Docs/audit_legacy.md` gồm:
- Danh sách scene, thư mục trong `Assets/`, dung lượng từng thư mục.
- 50 asset nặng nhất (đường dẫn, dung lượng, loại).
- Các package trong `Packages/manifest.json`, package nào thực sự được code hoặc asset sử dụng.
- Các scene trong Build Settings.
- Asset không được tham chiếu: quét GUID trong file `.meta` và đối chiếu với toàn bộ file `.unity`, `.prefab`, `.asset`, `.mat`, `.controller`, `.anim`, `.overrideController`, `.playable`, `.cs`. Lưu ý thư mục `Resources/`, Addressables và đường dẫn được nạp bằng chuỗi trong code.
- Phân loại từng mục: **XÓA** (thuộc thiết kế cũ hoặc không dùng), **GIỮ VÀ CHUYỂN** (tài nguyên thô hợp với GDD và mục 13, như model Blender hay animation Mixamo dùng được cho nhân vật mới), **GIỮ NGUYÊN** (package/plugin bên thứ ba còn cần).

## Giai đoạn 3 – Dọn dẹp
- Xóa toàn bộ mục **XÓA**: scene cũ, UI cũ, prefab cũ, script gameplay cũ, model, texture, animation, âm thanh, font, material không dùng. Luôn xóa kèm file `.meta`.
- Chuyển các mục **GIỮ VÀ CHUYỂN** vào `Assets/_EchoesOfEden/` (di chuyển kèm `.meta` để không mất tham chiếu), ghi lại trong `Docs/audit_legacy.md`.
- Gỡ các package không dùng khỏi `Packages/manifest.json`.
- Xóa thư mục cache `Library/`, `Temp/`, `Obj/` để Unity tạo lại sạch (giảm lag editor).
- Xóa scene cũ khỏi Build Settings.
- Ghi vào `Docs/audit_legacy.md`: tổng dung lượng trước và sau khi dọn.

## Giai đoạn 4 – Dựng lại nền móng theo GDD
- Tạo cấu trúc thư mục theo Luật 3 (Phần 1).
- Tạo scene mới: `Boot`, `MainMenu`, `Prologue`, `Map01_Wano`.
- Chuyển dự án sang render pipeline theo GDD mục 13.1 (HDRP, hoặc URP chất lượng cao nếu cần), bật hậu kỳ và chỉnh màu theo bản đồ.
- Dựng hệ thống giao diện mới hoàn toàn theo GDD mục 13.3 và ảnh mẫu trong `Docs/ui_reference/`: khung đen trong mờ, viền 1px mảnh, Noto Serif cho tiêu đề, Be Vietnam Pro nét mảnh cho chữ, màu nhấn vàng đồng. Kiểm tra font bằng chuỗi test trong GDD mục 13.4.
- Menu chính: cảnh 3D thật đồng cỏ cắm trại lúc hoàng hôn chiếm toàn màn hình, menu chữ bên trái, nhạc nền Bài Ru Địa Đàng (dùng placeholder nếu chưa có nhạc).
- Màn hình tạo nhân vật: ngoại hình, giới tính, tên người chơi, tên chú chó (mặc định "Mực"), chọn 1 trong 4 trường phái.
- Sau đó làm tiếp theo lộ trình ở GDD mục 12, bắt đầu từ bước 2.

## Giai đoạn 5 – Tối ưu hiệu năng
- Thiết lập import mặc định: texture có giới hạn kích thước, bật nén, bật mipmap cho vật thể 3D; model tắt Read/Write nếu không cần; animation bật nén; nhạc dài dùng streaming.
- Áp dụng cho mọi asset đã giữ lại.
- Mục tiêu: 60 FPS ở 1080p trên PC tầm trung. Ghi kết quả đo bằng Profiler vào `Docs/progress.md`.

## Giai đoạn 6 – Tự kiểm tra
- Mở dự án: Console không có lỗi đỏ.
- Chạy `Boot` → `MainMenu` → tạo nhân vật → `Prologue` trong Play Mode.
- Chụp ảnh màn hình menu chính và HUD, lưu vào `Docs/screenshots/`. Tự so với ảnh mẫu trong `Docs/ui_reference/` và GDD mục 13: nếu còn bất kỳ phần nào trông hoạt hình, dạng khối tròn, giống giao diện cũ hoặc giao diện mặc định của Unity, làm lại phần đó.
- Cập nhật `Docs/progress.md`: đã làm gì, còn gì, vấn đề tồn đọng.

---

# PHẦN 3 – TÀI LIỆU THIẾT KẾ GAME (GDD)

## ECHOES OF EDEN – DƯ ÂM ĐỊA ĐÀNG: THE LAST PROMISE

> Tài liệu thiết kế game (GDD) dành cho agent lập trình. Đây là nguồn thiết kế chính thức duy nhất của dự án.

### 0. Cách dùng tài liệu này

#### 0.1 Dự án đang có: đập đi làm lại hoàn toàn
- Dự án hiện tại là một bản thử nghiệm cùng thể loại. **Toàn bộ dự án cũ bị hủy bỏ:** nhân vật, cốt truyện, bản đồ, hệ thống, scene, prefab, giao diện (UI), menu, HUD, font, màu sắc, hình ảnh, âm thanh, script gameplay, tên gọi.
- **Không được** mở scene cũ để sửa tiếp, không copy UI/prefab/script cũ sang chỗ mới, không "cải tiến" giao diện cũ. Mọi thứ của game mới được tạo mới trong thư mục `Assets/_EchoesOfEden/`.
- Chỉ được giữ: (1) package/plugin bên thứ ba còn thực sự dùng; (2) tài nguyên thô (model Blender, animation Mixamo, âm thanh gốc) **khi nó phù hợp trực tiếp với nội dung trong file này và với phong cách ở mục 13**. Tài nguyên được giữ phải chuyển vào `Assets/_EchoesOfEden/` và ghi vào báo cáo. Mọi thứ còn lại xóa đi (kèm file `.meta`).
- Trước khi xóa phải sao lưu (tag và nhánh git lưu trữ). Không sao lưu được thì dừng lại, không xóa.
- Nếu tài liệu, skill hay code nào khác trong repo mâu thuẫn với file này, làm theo file này.

#### 0.2 Quy ước
- Làm đúng theo tên, `id` và quy tắc trong file. Dùng `id` (snake_case) cho code, dữ liệu và tên asset.
- Chỉ số theo thang 1–10 là so sánh tương đối. Giá trị thật đặt trong file config/dữ liệu để dễ cân bằng, không hard-code.
- `{player_name}` và `{pet_name}` là tên do người chơi đặt; mọi hội thoại, phim và credits phải chèn đúng tên này.
- Mục 11 liệt kê những điểm còn chưa chốt. Gặp điểm chưa chốt: dùng giá trị tạm hợp lý, đặt trong config, ghi `TODO`, không dừng việc để chờ.
- Phim ngắn đánh số `CS01`–`CS16` (mục 8). Khi chưa có phim thật, dùng placeholder (ảnh tĩnh + chữ) với đúng điều kiện kích hoạt.
- **Không được để lộ bí mật cốt truyện sớm** (mục 2.8, gồm cả lịch hé lộ) qua UI, mô tả vật phẩm, tên file hiển thị, thành tựu hay hội thoại.

### 1. Tổng quan
- **Thể loại:** sinh tồn, phiêu lưu, hành động, khám phá, xây dựng; thế giới giả tưởng; **chơi đơn**.
- **Vòng lặp chính:** khám phá → thu thập → chế tạo → xây dựng → chiến đấu → phát triển cộng đồng.
- **Trọng tâm:** ngoài sinh tồn và đánh boss còn có xây dựng mối quan hệ, khám phá bí mật bị lãng quên, giúp đỡ cộng đồng, chứng kiến bạn bè trưởng thành, câu chuyện nhiều cú twist.
- **Thông điệp:** tình yêu không có nghĩa là giữ một người mãi bên cạnh, mà là mong họ được tự do sống, trưởng thành và hạnh phúc, kể cả khi phải chia xa.
- **Mục tiêu cảm xúc:** người chơi phải xúc động thật sự, nhớ game rất lâu. Mọi quyết định thiết kế ưu tiên cảm xúc hơn sự hoành tráng.

#### 1.1 Những điểm phá mô típ của game (bắt buộc giữ)
1. **Không có người được chọn.** Người Lữ Hành là người thường, một người khuân vác trong đoàn xe chở hạt giống.
2. **Boss là nạn nhân.** Các boss bị thanh tẩy (Fenrir, Leviathan, Balor) dùng **thanh "Tha Hóa"** thay cho thanh máu: người chơi làm giảm sự tha hóa chứ không giết.
3. **Chính người chơi cũng bị dụ.** Suốt hành trình, người chơi lần theo dấu vết của chú chó mất tích. Cuối game mới biết đó là mồi nhử của hạt giống đen, giống hệt cách chúng dụ Orochi.
4. **Trận cuối không kết thúc bằng một nhát chém.** Giai đoạn cuối người chơi phải đặt vũ khí xuống; tấn công không có tác dụng.
5. **Buông tay là một thao tác thật.** Khoảnh khắc chia tay được thực hiện bằng cách giữ nút để ôm và tự thả nút ra khi sẵn sàng. Không có giới hạn thời gian.
6. **Có một kết thúc giả chơi được** (Khu Vườn Vĩnh Cửu) dành cho người chọn ở lại.
7. **Credits mang tên riêng của từng người chơi:** liệt kê tên những người và sinh vật mà chính họ đã cứu, mở đầu bằng `{pet_name}`.
8. **Thao tác cuối cùng của game** là đập tay với một mầm cây nhỏ (mục 7.3).

#### 1.2 Năm bản đồ

| # | id | Bản đồ | Trọng tâm lối chơi | Boss | Mở bản đồ kế tiếp bằng |
|---|---|---|---|---|---|
| 1 | `map_01_wano` | Rừng Wano | Lẻn và điều tra người: né tuần tra, nghe lén, cải trang, giải cứu Cửu Hồng Vệ | Bát Kỳ Xà Orochi | Cuộn giấy bùa chống lạnh |
| 2 | `map_02_snow` | Núi Tuyết | Đọc thiên nhiên: truy dấu trước khi tuyết lấp, tránh bão theo chu kỳ, hỏi đường từng loài vật, giải oan Yeti | Sói Băng Fenrir | Viên đá giao tiếp muôn thú |
| 3 | `map_03_sea` | Biển Bão | Căn cứ di động: lái bè theo hải lưu, neo khi bão, lặn sâu 3 chiều, quản lý oxy | Hải Thần Leviathan | Thủy Tâm |
| 4 | `map_04_lava` | Địa Ngục Dung Nham | Kỹ thuật và phòng thủ: khai khoáng theo chu kỳ phun trào, bảo vệ trạm khai khoáng, dẫn dòng dung nham | Hỏa Ngục Vương Balor | Tâm Hỏa + cánh cổng do Balor mở |
| 5 | `map_05_eden` | Vườn Địa Đàng | Giải đố, ít chiến đấu: phá vòng lặp của sinh vật, khôi phục hệ sinh thái theo chuỗi, dùng cổ vật; trận cuối phối hợp cùng đồng minh | Bóng Rỗng / Mẫu Thụ tha hóa | — |

- Mỗi bản đồ có địa hình, hệ sinh thái, tài nguyên, quái, cơ chế sinh tồn, nhiệm vụ cốt truyện, boss, nguyên liệu đặc trưng và công trình riêng.
- Hoàn thành mục tiêu chính của bản đồ → nhận vật phẩm/manh mối để mở bản đồ tiếp theo.
- Bản đồ đã mở có thể quay lại bất cứ lúc nào để khai thác, làm nhiệm vụ phụ, khám phá khu bí mật.

#### 1.3 Lối chơi đặc trưng của từng bản đồ (bắt buộc giữ)
- **Quy tắc:** mỗi bản đồ có **một hành động chính** mà bản đồ khác không dùng làm trọng tâm, và **một cơ chế boss** không lặp lại. Vòng lặp sinh tồn chung (thu thập, chế tạo, xây dựng) vẫn có ở mọi bản đồ, nhưng không được là điểm nhấn.
- Không lặp lại kiểu nhiệm vụ "đi khắp bản đồ nhặt đồ để mở phim" ở hơn một bản đồ (chỉ Wano dùng việc thu thập bằng chứng, và ở đó việc thu thập gắn với lẻn và điều tra).

| Bản đồ | Hành động chính | Cơ chế riêng | Cơ chế boss | Bạn đồng hành |
|---|---|---|---|---|
| Rừng Wano | Lẻn và điều tra người | Tay sai đi tuần, giờ giới nghiêm ban đêm, nghe lén, cải trang, bị phát hiện thì cả làng báo động | Tám đầu rắn gắn với tám đền thờ; đồng minh phá đền, người chơi giữ chân Orochi | Mầm; Cửu Hồng Vệ (sau khi giải cứu) |
| Núi Tuyết | Đọc thiên nhiên | Dấu vết bị tuyết lấp theo thời gian, bão tuyết theo chu kỳ, mỗi loài vật chỉ đường theo một kiểu | Dụ Fenrir vào sườn núi rồi gây lở tuyết; giữ ấm là một phần của trận | Mầm, An Nhiên, Yeti |
| Biển Bão | Căn cứ di động | Bè vừa là nhà vừa là phương tiện, lái theo hải lưu, neo khi bão; lặn 3 chiều giới hạn bằng oxy | Trận hai tầng xen kẽ: giữ bè trên mặt nước, lặn phá neo rễ dưới đáy | Mầm, Lam |
| Dung Nham | Kỹ thuật và phòng thủ | Dung nham dâng hạ theo chu kỳ phun trào; khai khoáng trong khoảng an toàn; quỷ tấn công trạm khai khoáng; thắp lại lò lửa cổ để mở ký ức | Mở cửa cống dẫn dung nham và nước ngầm làm nguội lò rèn chứa hạt ký sinh, vừa né đòn Balor | **Chỉ có Mầm** (chủ đích: chặng đi một mình trước Vườn Địa Đàng) |
| Vườn Địa Đàng | Giải đố, ít chiến đấu | Phá vòng lặp của từng sinh vật; khôi phục hệ sinh thái theo chuỗi; dùng cổ vật của 4 bản đồ trước | Trận cuối 3 giai đoạn (mục 6) | Mầm; mọi đồng minh ở trận cuối |

### 2. Nhân vật

#### 2.1 Người Lữ Hành – nhân vật điều khiển duy nhất (`player`)
- Người chơi tùy chỉnh ngoại hình, giới tính và đặt tên (`{player_name}`).
- Là một người khuân vác bình thường trong đoàn xe Xuân Lai, đoàn chở hạt giống lúa đến một vùng đất đang đói kém. Không phải thần linh, không phải người được tiên tri chọn, không có sức mạnh đặc biệt từ đầu.
- Mạnh lên nhờ chiến đấu, chế tạo trang bị, thu thập nguyên liệu và học hỏi từ những vùng đất đã qua.
- Đầu game chọn 1 trong 4 **trường phái chiến đấu** (chi tiết mục 4). Cả 4 trường phái đều là của cùng nhân vật này.
- Dùng được mọi vũ khí; vũ khí sở trường của trường phái có thêm hiệu quả.
- Có thể đổi hướng phát triển qua nâng cấp kỹ năng và trang bị, nhưng trường phái ban đầu tạo phong cách chơi đặc trưng và là lý do chơi lại.
- **Động lực cá nhân suốt game:** tìm lại chú chó `{pet_name}` mất tích trong cuộc tấn công đầu game.

#### 2.2 `{pet_name}` – chú chó của Người Lữ Hành (`pet_companion`)
- Chó đen lông xù, già, một tai cụp. **Tên mặc định: Mực.** Người chơi đặt tên lúc tạo nhân vật.
- Đeo chiếc khăn quàng đỏ do Người Lữ Hành buộc.
- **Chỉ xuất hiện bằng xương bằng thịt ở phần mở đầu** (mục 5.0): chạy theo người chơi, đánh hơi tìm đồ, tha que về, vẫy đuôi khi được xoa đầu. Phần mở đầu phải đủ dài và dễ thương để người chơi gắn bó.
- Mất tích trong cuộc tấn công ở `CS01`. Từ đó người chơi liên tục thấy "dấu vết" của nó ở mọi bản đồ (mục 2.8).
- **Sự thật (chỉ lộ ở bản đồ 5):** `{pet_name}` đã chết ngay trong cuộc tấn công đầu tiên. Nó không chạy trốn mà đứng canh xe hàng đúng như Người Lữ Hành đã dặn, và bị rễ đen nuốt. Mọi dấu vết về sau đều là mồi nhử do hạt giống đen tạo ra từ ký ức của chính người chơi, để kéo người chơi về Vườn Địa Đàng.

#### 2.3 Mầm – bạn đồng hành (`companion_mam`)
- **Ngoại hình:** linh thể hạt giống nhỏ bé, lai giữa thực vật và động vật; hai chiếc lá trên đầu; lõi phát sáng xanh nhạt; thay đổi hình dạng khi phát triển (mỗi bản đồ một giai đoạn).
- **Không điều khiển được, không chiến đấu thay người chơi.** Vai trò: hỗ trợ khám phá, sinh tồn, giải đố.
- **Gặp ở:** ngôi đền cổ bị rễ cây đen bao phủ tại Wano; người chơi giải cứu Mầm khỏi lớp rễ.
- **Cử chỉ "Đập Tay Lá":** ngay lần gặp đầu, Mầm giơ một chiếc lá chạm vào tay người chơi. Từ đó người chơi có nút tương tác "Đập tay" dùng được bất cứ lúc nào; Mầm đáp lại bằng cử chỉ này. Đây là cử chỉ quan trọng nhất game (dùng lại ở mục 7.3).
- **Giao tiếp:** chưa nói được; thể hiện cảm xúc bằng ánh sáng, cử động, âm thanh, phản ứng nhỏ. Nói được lần đầu ở `CS14`.
- **Phản ứng với hạt giống đen:** run rẩy hoặc phát sáng bất thường khi đến gần hạt giống đen, vùng tha hóa, boss **và cả các dấu vết của `{pet_name}`** (gợi ý ngầm rằng các dấu vết là giả; không được giải thích trước bản đồ 5).
- **Năng lực chung:** cảm nhận khu vực có nguyên liệu quý, cảnh báo một số nguy hiểm, phát hiện lối đi bí mật, hỗ trợ giải đố.
- **Chăm sóc:** người chơi tương tác, chăm sóc và cho Mầm tài nguyên đặc biệt để Mầm trưởng thành.
- **Năng lực mở thêm theo bản đồ:**

| Bản đồ | Năng lực mới của Mầm |
|---|---|
| Rừng Wano | Phát sáng để tìm dấu vết và vật thể bị che giấu. |
| Núi Tuyết | Tạo ánh sáng dẫn đường; cảnh báo khu vực sắp sạt tuyết. |
| Biển Bão | Cảm nhận dòng hải lưu; phát sáng gần tàu đắm và tàn tích chìm; cảnh báo xoáy nước nguy hiểm. |
| Dung Nham | Cảnh báo vùng nhiệt độ nguy hiểm; tìm mạch khoáng sản đặc biệt. |
| Vườn Địa Đàng | Giao tiếp với rễ cây cổ; mở khu vực lưu giữ ký ức; ở giai đoạn cuối mở được những cánh cửa mà không cổ vật nào mở được. |

#### 2.4 Đồng minh

| id | Đồng minh | Gặp ở | Tóm tắt | Trưởng thành thành | Vai trò ở trận cuối |
|---|---|---|---|---|---|
| `ally_cuu_hong_ve` | Cửu Hồng Vệ (đội trưởng: Kurenai) | Wano | Chín chiến binh áo đỏ tinh nhuệ bị tay sai Orochi bắt giữ. **Bắt buộc giải cứu** trong cốt truyện chính. | Thủ lĩnh thực thụ, xây lực lượng riêng, giáp mới, vũ khí nâng cấp. | Cùng dân làng Wano phá rễ lớn, bảo vệ công trình của người chơi. Ở trận Orochi: đòn phối hợp, phá phong ấn. |
| `ally_an_nhien` | An Nhiên | Núi Tuyết | Cô bé mất cha mẹ, nhút nhát; có viên đá giao tiếp muôn thú. Giao tiếp với động vật, lấy thông tin từ chúng, phát hiện nơi con người không tới được. | Tự tin, dẫn dắt được nhiều loài sinh vật cổ đại. | Dẫn đàn động vật hỗ trợ. |
| `ally_yeti` | Yeti (An Nhiên gọi là "Bông") | Núi Tuyết | Linh thú khổng lồ, từng thân thiết với bộ lạc Tuyết Ưng; bị hiểu lầm nên sợ hãi, ẩn náu. | Thủ lĩnh bảo vệ bộ lạc, mặc giáp băng tinh do dân làng chế tạo. | Phá rễ khổng lồ, tạo đường băng cho người chơi. |
| `ally_lam` | Lam | Biển Bão | Cá voi con mất mẹ trong cuộc tấn công của quái biển. | Cá voi khổng lồ, dẫn dắt một đàn cá voi mới. | Cùng đàn cá voi tạo dòng nước cuốn trôi rễ cây, mở đường vào trung tâm. |
| `ally_balor` | Balor (sau khi giải thoát) | Dung Nham | Xem bảng boss. | — | Hình bóng từ Tâm Hỏa (chỉ là ký ức, không hồi sinh) thiêu phong ấn đen, mở đường tới trái tim Mẫu Thụ rồi tan biến. |
| `ally_convoy` | Những người sống sót của đoàn xe Xuân Lai | Mỗi bản đồ 1–4 một người | Xem mục 2.5. | Về sống ở các căn cứ, hỗ trợ sản xuất. | Có mặt trong cuộc hội ngộ cuối (`CS16`) nếu được tìm thấy. |

#### 2.5 Những người sống sót của đoàn xe Xuân Lai (nhiệm vụ phụ, không bắt buộc)

| id | Tên | Tìm thấy ở | Vai trò sau khi tìm thấy | Thông tin họ tiết lộ về `{pet_name}` |
|---|---|---|---|---|
| `npc_co_lua` | Cô Lụa – đầu bếp đoàn xe | Làng Wano | Mở công thức nấu ăn mới ở căn cứ | Nói đã thấy con chó chạy vào rừng sau cuộc tấn công (cô nhìn nhầm, nhưng cho người chơi hy vọng). |
| `npc_anh_da` | Anh Đá – thợ rèn đoàn xe | Bộ lạc Tuyết Ưng | Nâng cấp xưởng rèn | Kể con chó luôn ngủ cạnh xe hàng mỗi đêm. |
| `npc_be_coi` | Bé Còi – cậu bé học việc | Một xác tàu đắm ở Biển Bão | Quản lý kho ở căn cứ nổi | Vẫn giữ một khúc xương định để dành cho con chó. |
| `npc_ong_tam` | Ông Tám La Bàn – người dẫn đường | Trong pháo đài của Balor (Balor đã che chở ông khỏi rễ đen) | Mở bản đồ di chuyển nhanh giữa các căn cứ | Kể sự thật: lúc rễ trồi lên, con chó không hề chạy. Nó đứng canh xe như `{player_name}` đã dặn. (Báo trước, nhưng chưa khẳng định nó đã chết.) |

#### 2.6 Nhân vật cốt truyện khác
- **Mộc Miên (`npc_moc_mien`):** cô bé bí ẩn trong Vườn Địa Đàng, gắn với nguồn gốc Mẫu Thụ và toàn bộ thảm họa. Không phải phản diện độc ác: điều ước xuất phát từ tình yêu thương đã thành lời nguyền sau hàng nghìn năm. Có khả năng lắng nghe tiếng nói muôn thú. Hay ngân nga một bài hát ru (Bài Ru Địa Đàng, mục 3.12).
- **Mẫu Thụ (`mother_tree`):** cây sự sống, nguồn gốc của mọi sự sống và của các hạt giống đen.
- **Bóng Rỗng (`boss_hollow_shade`):** phần ý thức bị tha hóa của Mẫu Thụ, hình thành từ nỗi sợ cô đơn, tuyệt vọng và mong muốn giữ mọi thứ mãi mãi.
- **Hana (`npc_hana`):** con gái nhỏ của Orochi, mất trong thảm họa. Ký ức của cô bé được giữ trong một chiếc đèn ở Vườn Địa Đàng.
- **Mẹ An Nhiên:** từng là người chăm sóc Vườn Địa Đàng; cố đưa con gái rời vùng bị rễ cây xâm chiếm; để lại viên đá giao tiếp kèm một ký ức cuối cùng bên trong.
- **Mẹ Lam:** cố tình thu hút toàn bộ quái biển về phía mình để Lam chạy thoát; xác trôi trên mặt biển. Để lại bài hát ru, chính là Bài Ru Địa Đàng mà cá voi học được từ thời xa xưa.
- **Nhóm khác:** dân làng Wano và nhóm chống đối bí mật; bộ lạc du mục Tuyết Ưng; đồng đội cũ của Balor.

#### 2.7 Boss

| id | Boss | Bản đồ | Quá khứ / động cơ | Điều kiện thắng | Thanh hiển thị | Kết cục |
|---|---|---|---|---|---|---|
| `boss_orochi` | Bát Kỳ Xà Orochi (lãnh chúa Orochi) | Wano | Người thường có vợ và con gái Hana; mất gia đình sau một thảm họa; bị hạt giống đen dụ bằng lời hứa gặp lại con gái, dần bị điều khiển, tàn bạo, sẵn sàng hy sinh dân làng. | Phá các nguồn sức mạnh nuôi dưỡng, né đòn của nhiều đầu rắn, đánh vào điểm yếu. Nhiều giai đoạn. | Thanh máu (boss duy nhất bị đánh bại thật) | Hạt giống đen vỡ, thoáng hiện một khu vườn khổng lồ. Orochi nói chỉ muốn gặp lại con gái rồi biến mất. Hiểu động cơ nhưng không xóa tội. |
| `boss_fenrir` | Sói Băng Fenrir | Núi Tuyết | Sói khổng lồ từng bảo hộ vùng núi; bị hạt giống đen ký sinh, bắt dân đưa vào kén rễ cây dưới lòng núi. | Phá ổ ký sinh, đẩy thanh Tha Hóa về 0, sau đó phá kén rễ cứu dân. | Thanh Tha Hóa | Được giải phóng trong khoảnh khắc cuối, để lại một mảnh tinh thể. |
| `boss_leviathan` | Hải Thần Leviathan | Biển Bão | Sinh vật bảo hộ đại dương cổ đại; bị ký sinh khi chống lại sự xâm nhập; đau đớn, mất kiểm soát, liên tục tạo bão. | Phá các điểm neo của rễ cây, tiếp cận cơ thể, thanh tẩy hạt giống đen. | Thanh Tha Hóa | Sống, được giải thoát; trao Thủy Tâm; bão tan. |
| `boss_balor` | Hỏa Ngục Vương Balor | Dung Nham | Từng là người bảo hộ Vườn Địa Đàng; chứng kiến đồng đội bị rễ nuốt; dùng lửa nguyên thủy phong ấn con đường đến khu vườn; sau hàng nghìn năm hạt giống đen xâm nhập lò rèn, biến hắn thành quỷ. | Phá các nguồn ký sinh đang kiểm soát cơ thể. Không giết. | Thanh Tha Hóa | Tỉnh táo, tiết lộ Mẫu Thụ là nguồn hạt giống đen, trao Tâm Hỏa, mở cánh cổng rồi ở lại giữ rễ đen và hy sinh. |
| `boss_hollow_shade` | Bóng Rỗng / Mẫu Thụ tha hóa | Vườn Địa Đàng | Mục 2.6 và 2.8. | 3 giai đoạn (mục 6). Thanh tẩy bằng 4 cổ vật. | Giai đoạn 1–2: thanh Tha Hóa; giai đoạn 3: không có thanh nào | Mẫu Thụ không bị tiêu diệt mà được thanh tẩy, trở lại hình dạng nguyên thủy. |

#### 2.8 Lore nền và lịch hé lộ bí mật

**Sự thật đằng sau câu chuyện:**
- Xưa kia Mẫu Thụ là cây sự sống xanh tươi. Mộc Miên là cô bé sống dưới tán cây, lắng nghe được muôn thú, chăm sóc sinh vật bị thương, hay hát Bài Ru Địa Đàng cho cây nghe.
- Người bạn đầu tiên của Mộc Miên là một mầm cây nhỏ do chính cô trồng, tên là Mầm. Hai người hứa sẽ cùng lớn lên, cùng thay lá, cùng đi khám phá những vùng đất mới, và có một cử chỉ riêng: đập tay vào lá.
- Một thảm họa lớn khiến bạn bè của Mộc Miên lần lượt biến mất. Không chấp nhận chia ly, cô ôm thân cây và ước không ai phải rời xa mình nữa.
- Mẫu Thụ nghe điều ước, bắt đầu giữ lại ký ức, linh hồn và sinh mệnh của những sinh vật nó hấp thụ được, cất mỗi linh hồn trong một chiếc đèn. Ban đầu vì yêu thương, nhưng qua hàng nghìn năm nó không còn phân biệt được bảo vệ với tước đoạt tự do.
- **Hạt giống đen** là những mảnh ý thức bị bóp méo của Mẫu Thụ. Chúng tìm đến sinh vật đang đau khổ, có mất mát chưa nguôi, rồi dụ dỗ bằng chính người thân đã mất của họ: Orochi bị dụ bằng con gái Hana, **Người Lữ Hành bị dụ bằng `{pet_name}`**. Fenrir bị biến thành công cụ đưa dân vào hệ thống rễ, Leviathan bị ký sinh khi chống lại sự xâm nhập, Balor thành kẻ canh giữ điên loạn.
- Khi Mẫu Thụ bắt đầu tha hóa, Mầm cố ngăn nhưng thất bại. Khoảnh khắc cuối, Mầm tự tách phần thuần khiết cuối cùng của Mẫu Thụ (chính là lõi của mình) và đi theo hệ thống rễ đến một vùng đất xa, mong một ngày có người đưa nó trở về. Mầm đến ngôi đền ở Wano và ngủ hàng nghìn năm; ký ức bị phong ấn, chỉ còn bản năng cảm nhận hạt giống đen và tìm đường về với Mộc Miên.
- Lõi của Mầm là phần sống thuần khiết duy nhất còn lại của Mẫu Thụ. Muốn Mẫu Thụ lành lại hoàn toàn, Mầm phải trả lõi ấy về cho cây.
- Điều ước thật của Mộc Miên không phải "mọi người mãi ở bên nhau" mà là "mọi người luôn được hạnh phúc".

**Lịch hé lộ (agent chỉ được đưa thông tin vào game từ đúng thời điểm này trở đi):**

| Thời điểm | Bí mật được hé lộ |
|---|---|
| Bản đồ 1 – `CS02` | Orochi làm mọi thứ vì muốn gặp lại con gái Hana. Tranh vẽ của Hana (cô bé, cây lớn, một mầm cây phát sáng) được tìm thấy, nhưng chưa ai giải thích. |
| Bản đồ 1–4 | Dấu vết của `{pet_name}` xuất hiện ở mọi bản đồ. Mầm run rẩy khi đến gần chúng. Không giải thích. |
| Bản đồ 2 | Yeti vô tội; Fenrir là kẻ bị điều khiển. Dấu chân của `{pet_name}` dẫn người chơi đi lạc vào bẫy ở hang Fenrir. |
| Bản đồ 3 – `CS06` | Bài hát ru của mẹ Lam chính là giai điệu ở menu chính của game. |
| Bản đồ 4 | Balor nhận ra Mầm. Ông Tám kể `{pet_name}` đã đứng canh xe chứ không chạy. Balor tiết lộ Mẫu Thụ là nguồn gốc hạt giống đen. |
| Bản đồ 5 – `CS10`, `CS11` | Quá khứ Mộc Miên và Mẫu Thụ. `CS10` chỉ cho thấy một mầm cây nhỏ, **không gọi tên, không làm rõ liên hệ với Mầm**. |
| Bản đồ 5 – gặp "`{pet_name}`" | Con chó "sống" trong khu vườn nhưng lặp lại một hành động như mọi sinh vật ở đây. Người chơi nhận ra mình cũng bị dụ như Orochi. |
| Mê cung ký ức – `CS13` | `{pet_name}` đã chết từ cuộc tấn công đầu tiên, khi đứng canh xe. |
| `CS14` | Mầm chính là người bạn đầu tiên của Mộc Miên. |
| `CS15` | Mầm phải trả lõi của mình về cho Mẫu Thụ. |

### 3. Hệ thống gameplay

#### 3.1 Chỉ số sinh tồn
- Máu, thể lực, đói (thức ăn), khát (nước uống), thân nhiệt (lạnh ở Núi Tuyết, nóng ở Dung Nham), oxy (khi lặn).
- Mỗi bản đồ nhấn mạnh chỉ số khác nhau (bảng 3.4).

#### 3.2 Tài nguyên
- **Chung:** gỗ, đá, kim loại, khoáng sản, thực phẩm, thảo dược.
- **Đặc trưng theo bản đồ:** xem bảng 3.4.

#### 3.3 Chế tạo
- Chế tạo được: vũ khí, áo giáp, công cụ khai thác, thuốc hồi phục, bẫy, đạn dược (mũi tên), công trình, thiết bị theo môi trường (đồ chống lạnh, đồ chịu nhiệt, thiết bị lặn, thiết bị thanh tẩy).
- Vũ khí có độ bền, phải sửa hoặc thay bằng tài nguyên (quy tắc chi tiết mục 4.2).

#### 3.4 Bảng theo bản đồ

| Bản đồ | Môi trường / mối nguy | Chỉ số nhấn mạnh | Nguyên liệu đặc trưng | Công trình đặc trưng |
|---|---|---|---|---|
| Rừng Wano | Rừng tre, rừng trúc, núi đá, làng gỗ, đền thờ, hoa anh đào; tay sai Orochi đi tuần, giờ giới nghiêm ban đêm, sinh vật rễ đen | Cơ bản (đói, máu) + mức nghi ngờ của tay sai | Gỗ, tre, đá, sắt, thức ăn, thảo dược | Nhà gỗ, hàng rào tre, tháp canh, xưởng rèn |
| Núi Tuyết | Tuyết phủ quanh năm, bão tuyết theo chu kỳ, sạt tuyết, dấu vết bị tuyết lấp dần | Thân nhiệt, đói | Da thú, băng tinh, gỗ cứng, khoáng sản lạnh, thảo dược đặc biệt | Lều giữ nhiệt, tường chắn gió, kho thực phẩm, trạm sưởi |
| Biển Bão | Không có đất liền; bão giông, sấm sét, sóng lớn, xoáy nước; đáy biển có tàn tích, hang ngập nước, sinh vật nguy hiểm | Oxy, khát, đói, độ bền bè | Gỗ trôi dạt, kim loại xác tàu, dây thừng, san hô, tài nguyên biển, khoáng sản quý dưới đáy | Bè mở rộng, cầu nối, bếp, giường, kho chống nước, trạm chế tạo, neo giữ, thiết bị lặn, công trình chống sóng |
| Dung Nham | Núi lửa hoạt động, chu kỳ phun trào làm dung nham dâng hạ, sông dung nham, tro bụi, mưa đá núi lửa, quỷ tấn công trạm khai khoáng | Thân nhiệt (nóng), độ bền trạm khai khoáng | Obsidian, lưu huỳnh, quặng đỏ, tinh thể lửa, kim loại cổ | Tường chịu nhiệt, cầu vượt dung nham, trạm khai khoáng, lò rèn, căn cứ đặc biệt |
| Vườn Địa Đàng | Rừng phát sáng, thác nước lơ lửng, đảo nổi; hoa thôi miên, dây leo ăn thịt, cây biết di chuyển, sinh vật biến dị | Tùy khu vực | Tài nguyên của khu vườn (chưa chốt) | Công trình sống, hàng rào rễ cây đã thanh tẩy, thiết bị ổn định hệ sinh thái, thiết bị thanh tẩy |

#### 3.5 Xây dựng
- Loại công trình chung: nhà ở, tường phòng thủ, tháp canh, bẫy, kho chứa, trạm chế tạo, bếp nấu, xưởng rèn, công trình đặc biệt theo bản đồ.
- **Mọi công trình phải có công dụng thực tế** (sinh tồn, chống quái, chuẩn bị cho sự kiện tấn công căn cứ), không chỉ để trang trí.
- Có sự kiện quái tấn công căn cứ mà người chơi phải chuẩn bị.

#### 3.6 Căn cứ, cộng đồng và mạng lưới
- Rời bản đồ thì căn cứ và cộng đồng ở đó vẫn tồn tại.
- NPC tự phát triển: sản xuất vật phẩm, nghiên cứu công thức, nâng cấp phòng thủ, dựa trên những gì người chơi đã hỗ trợ.
- Các căn cứ kết nối qua **trạm tiếp tế** và **đài tín hiệu**, tạo mạng lưới xuyên 5 bản đồ. Đài tín hiệu được dùng trong đoạn kết (bạn cũ nhận tín hiệu).
- Vận chuyển được một số vật liệu đặc biệt giữa các căn cứ, nhưng tốn thời gian hoặc tài nguyên để không phá cơ chế sinh tồn.

#### 3.7 Thuần hóa và kết bạn với sinh vật
- Một số sinh vật thuần hóa hoặc kết bạn được, tùy khu vực.
- Dùng để tìm nguyên liệu hoặc phát hiện lối đi bí mật. Viên đá giao tiếp muôn thú hỗ trợ việc này.

#### 3.8 Ký ức và manh mối
- Mỗi bản đồ có khu vực bí mật không bắt buộc, chứa nhật ký, tranh cổ, vật phẩm đặc biệt, ký ức bị lãng quên.
- Các thông tin này thay đổi cách người chơi hiểu về boss, nhân vật phụ và nguồn gốc thảm họa.
- Lưu vào bộ sưu tập ký ức / nhật ký hành trình.

#### 3.9 Nguyên tắc thiết kế boss
- Không phải boss nào cũng chỉ cần đánh hết máu. Điều kiện thắng có thể là: phá nguồn ký sinh, giải cứu sinh vật, kích hoạt thiết bị, dùng địa hình.
- Có boss bị điều khiển, boss có quá khứ bi kịch, sinh vật chỉ đang tự vệ. Chiến thắng có thể là giải phóng hoặc thanh tẩy thay vì tiêu diệt.
- Boss được thanh tẩy dùng thanh Tha Hóa thay thanh máu (mục 1.1).
- Mỗi boss dùng một cơ chế chính khác nhau (bảng 1.3); không boss nào chỉ là "phá nguồn ký sinh rồi đánh điểm yếu".
- Boss có nhiều giai đoạn.

#### 3.10 Nhiệm vụ phụ và lựa chọn
- Lựa chọn trong nhiệm vụ phụ ảnh hưởng: độ thân thiết, phát triển cộng đồng, lực lượng tiếp viện cuối game, đối thoại, một số cảnh phim, công trình mở khóa cuối game, danh sách tên trong credits.
- **Bỏ lỡ nhiệm vụ phụ không bao giờ được chặn cốt truyện chính.**
- Người được cứu và hỗ trợ từ trước đóng góp nhiều hơn ở hồi kết.

#### 3.11 Cổ vật chính

| id | Cổ vật | Nhận ở | Công dụng trong hành trình | Công dụng ở giai đoạn 3 trận cuối |
|---|---|---|---|---|
| `relic_cold_talisman` | Cuộn giấy bùa chống lạnh | Wano, Cửu Hồng Vệ trao sau khi đánh bại Orochi | Chống lạnh, vào được Núi Tuyết | Ổn định phong ấn, bảo vệ ký ức khỏi hình ảnh giả |
| `relic_beast_stone` | Viên đá giao tiếp muôn thú | Núi Tuyết, An Nhiên trao cuối bản đồ | Giao tiếp với sinh vật (hiểu lời cầu cứu của Lam, hỏi thăm động vật) | Người chơi trả lại viên đá cho An Nhiên để cô nghe lời nhắn của mẹ; sau đó cô dùng nó giúp người chơi lắng nghe tiếng nói của sinh vật và linh hồn |
| `relic_water_heart` | Thủy Tâm | Biển Bão, Leviathan trao | Tạo lớp bảo vệ khi lặn; vượt đường hầm ngập nước vào Dung Nham | Thanh tẩy dòng ký ức bị nhiễm hắc ám |
| `relic_fire_heart` | Tâm Hỏa | Dung Nham, Balor trao | Tinh thể chứa lửa nguyên thủy, thanh tẩy sự tha hóa | Đốt phần tha hóa mà không phá ký ức thật; tạo hình bóng Balor |

- Ở Vườn Địa Đàng nhiều khu vực chỉ mở khi dùng Viên đá, Thủy Tâm hoặc Tâm Hỏa.
- Vật phẩm cốt truyện phụ: các cuộn giấy bằng chứng (Wano), tranh vẽ của Hana, mảnh hạt giống đen của Orochi, mảnh tinh thể của Fenrir, khăn quàng đỏ của `{pet_name}` (mục 5.4).

#### 3.12 Âm nhạc chủ đạo: Bài Ru Địa Đàng
- Một giai điệu ru duy nhất xuyên suốt game, là nhạc nền menu chính ngay từ lần mở game đầu tiên.
- Xuất hiện lại: tiếng hát của mẹ Lam (`CS06`), tiếng ngân của Mộc Miên (`CS10`), tiếng hát đàn cá voi (`CS07`, trận cuối), bản phối cuối ở `CS15` và credits.
- Sau khi phá đảo, nhạc menu chính có thêm một giọng hát bè rất nhỏ (giọng của Mầm).

### 4. Hệ thống chiến đấu
- Người chơi chọn 1 trong 4 trường phái lúc bắt đầu game. Mỗi trường phái có: chỉ số cơ bản, 1 nội tại, 3 chiêu cố định, 2 nhánh tăng cường, vũ khí sở trường.
- Mỗi trường phái phải tự đi hết game được và có thế mạnh riêng (bảng 4.4).
- Không khóa vũ khí: bảng chế tạo dùng chung; vũ khí sở trường được tăng hiệu quả.
- Phép thuật có 7 nguyên tố, kết hợp tạo phản ứng nguyên tố (mục 4.2.3).

#### 4.1 Hệ thống tăng cường (dùng chung)
- Mỗi trường phái có 2 nhánh, mỗi nhánh 5 mốc (tổng 10 mốc).
- Mỗi lần lên cấp chọn mở 1 mốc ở một trong 2 nhánh, mốc trong nhánh mở theo thứ tự 1 → 5.
- Tối đa 5 mốc cho cả 2 nhánh.

#### 4.2 Vũ khí

##### 4.2.1 Quy tắc chung
- Mọi vũ khí có độ bền. Hết độ bền thì hư, sửa bằng nguyên liệu.
- **Ngoại lệ lưỡi hái:** khi nội tại bất tử kích hoạt, vũ khí biến mất vĩnh viễn. Khi chưa kích hoạt thì hư và sửa như bình thường.
- Combo = số đòn đánh thường liên tiếp; mỗi đòn trong combo có animation riêng.

##### 4.2.2 Bảng vũ khí

| Vũ khí | Loại | Sát thương | Tốc đánh | Tầm | Combo | Nội tại |
|---|---|---|---|---|---|---|
| Kiếm | Cận chiến | 7 | 4 | 5 | 3 đòn | Có tỷ lệ gây sát thương chuẩn (bỏ qua giáp, trừ thẳng vào máu). |
| Song đao | Cận chiến | 6 | 7 | 3 | 5 đòn | Mỗi 3 đòn trúng liên tiếp gây chảy máu trong 3 giây. |
| Thương dài | Cận chiến | 6 | 3 | 7 | 3 đòn | Trúng 5 lần thì phá giáp mục tiêu 3 giây; trong 3 giây đó sát thương vật lý lên mục tiêu tăng mạnh. |
| Lưỡi hái | Cận chiến | 6 | 3 | 6 | 3 đòn | Mỗi 3 đòn trúng thì hút máu về cho người cầm. Khi người cầm về 0 máu: bất tử 1 lần, hồi 20% máu tối đa, sau đó vũ khí biến mất. |
| Búa | Cận chiến (công cụ) | 4 | 4 | 3 | 3 đòn | Không có nội tại chiến đấu, dùng để khai thác nguyên liệu. |
| Cuốc khoáng sản | Cận chiến (công cụ) | 4 | 4 | 3 | 3 đòn | Không có nội tại chiến đấu, dùng để khai thác khoáng sản. |
| Cung tên | Tầm xa | 8 | 7 | 9 | 1 phát rồi nạp tên | Trúng 2 mũi liên tiếp thì mũi thứ 3 được cường hóa, có hiệu ứng riêng và gây chí mạng rất cao. |
| Nỏ | Tầm xa | 6 | 10 | 9 | Bắn liên tục đến hết tên | Trúng liên tiếp từ 6 mũi trở lên thì tốc độ bắn tăng rất mạnh. Mất hiệu ứng khi ngừng bắn hoặc 2 giây không trúng mũi nào. |
| Đũa phép | Tầm xa (phép) | 8 | 3 | 8 | 1 phát, nghỉ, lặp lại | Bắn đạn mang nguyên tố (mục 4.2.3). |
| Quyền trượng | Tầm xa (phép) | 10 | 2 | 10 | 1 phát, nghỉ, lặp lại | Bắn đòn phép lớn, cùng các nguyên tố như đũa nhưng vùng ảnh hưởng và hiệu ứng mạnh hơn. |

- **Mũi tên:** đạn tiêu hao cho cung và nỏ, chế tạo được, không có chỉ số hay nội tại riêng.

##### 4.2.3 Nguyên tố (đũa phép và quyền trượng)

| Nguyên tố | Hiệu ứng lên mục tiêu |
|---|---|
| Hỏa (Pyro) | Đốt cháy, gây sát thương theo thời gian. |
| Thủy (Hydro) | Làm ẩm ướt, tăng thời gian hồi chiêu của mục tiêu. |
| Băng (Cryo) | Làm lạnh, giảm tốc độ di chuyển và tốc độ đánh. |
| Lôi (Electro) | Phóng điện, gây sát thương lan sang mục tiêu gần. |
| Phong (Anemo) | Gom kẻ địch lại và khuếch tán nguyên tố đang có sang mục tiêu xung quanh. |
| Nham (Geo) | Tạo khiên chống chịu cho người dùng. |
| Thảo (Dendro) | Kích hoạt chuỗi phản ứng với các nguyên tố khác. |

- Các nguyên tố khác nhau gặp nhau trên một mục tiêu sẽ tạo phản ứng nguyên tố (ví dụ Hỏa + Thủy, Băng + Lôi).
- Trường phái khác: nguyên tố của đũa/quyền trượng cố định, chọn lúc chế tạo bằng nguyên liệu tương ứng.
- Trường phái Nguyên Ấn: đổi được nguyên tố ngay trên tay (xem mục 4.3.4).

#### 4.3 Bốn trường phái chiến đấu

##### 4.3.1 Ảnh Đao – cận chiến cơ động (hình tượng Nakroth, tên cũ Kael)
- **id:** `shadow_blade`
- **Thế mạnh chơi đơn:** hạ quái tinh anh và mục tiêu nguy hiểm nhanh nhất, cơ động nhất, né đòn bằng kỹ năng.
- **Điểm yếu:** máu và giáp thấp, đánh đám đông lớn dễ chết nếu dùng chiêu sai thời điểm.
- **Chỉ số cơ bản:** máu 5, giáp 4, sát thương 9, tốc chạy 8.
- **Vũ khí sở trường:** kiếm, song đao, lưỡi hái.

**Nội tại – Sát Ý:** tăng sát thương vật lý khi dùng vũ khí cận chiến. Đòn đánh lên mục tiêu dưới 30% máu gây thêm sát thương. Hạ gục một kẻ địch thì hồi ngay 1 lần cộng dồn của chiêu 1 (giết liên hoàn).

| Chiêu | Mô tả |
|---|---|
| Chiêu 1 – Ảnh Bộ | Nhảy về phía trước một đoạn. Cộng dồn 2 lần, mỗi lần một animation khác nhau. Hồi chiêu gợi ý: 8 giây mỗi lần cộng dồn. |
| Chiêu 2 – Huyết Ảnh Lướt | Lướt thẳng về phía trước. Trong lúc lướt không thể bị chọn làm mục tiêu và không nhận sát thương. Sau khi lướt, đòn đánh cận chiến kế tiếp được cường hóa; bàn tay phát sáng đỏ để báo hiệu. Hồi chiêu gợi ý: 10 giây. |
| Chiêu 3 – Loạn Trảm Vô Ảnh | Chém liên tục về phía trước. Tầm chiêu bằng tầm vũ khí cận chiến đang cầm (cầm vũ khí tầm xa thì dùng tầm 5). Hồi chiêu gợi ý: 25 giây. |

**Tăng cường:**
- **Nhánh sát thương vật lý:** M1 +6% sát thương vật lý · M2 đòn cường hóa của Huyết Ảnh Lướt mạnh hơn · M3 +8% sát thương vật lý · M4 Loạn Trảm Vô Ảnh chém thêm 1 nhát · M5 ngưỡng kết liễu của Sát Ý tăng từ 30% lên 40% máu.
- **Nhánh tốc chạy:** M1 +5% tốc chạy · M2 Ảnh Bộ nhảy xa hơn · M3 +7% tốc chạy · M4 giảm hồi chiêu Huyết Ảnh Lướt · M5 sau khi dùng chiêu bất kỳ, tăng mạnh tốc chạy trong 1,5 giây.

##### 4.3.2 Thánh Giáp – phòng thủ, khai thác, chống chịu (hình tượng Xeniel, tên cũ Valtor)
- **id:** `holy_guard`
- **Thế mạnh chơi đơn:** khó chết nhất, dễ chơi nhất, gom và dọn đám quái đông, khai thác nguyên liệu hiệu quả nhất, tiết kiệm đồ chế tạo. Càng bị đánh càng mạnh.
- **Điểm yếu:** chạy chậm, không có tầm xa, đánh boss một mục tiêu lâu hơn Sát thủ và Xạ thủ.
- **Chỉ số cơ bản:** máu 10, giáp 9, sát thương 4 (cộng thêm theo máu tối đa), tốc chạy 4.
- **Vũ khí sở trường:** thương dài, búa, cuốc khoáng sản.

**Nội tại – Thánh Nộ:**
- Đòn đánh thường cộng thêm sát thương bằng một % máu tối đa, nên càng nhiều máu càng đánh đau.
- Mỗi khi nhận sát thương thì tích thanh Thánh Nộ (0–100). Đầy thanh: đòn đánh thường kế tiếp nện xuống đất, gây sát thương diện rộng lớn và hồi máu theo lượng sát thương gây ra. Thanh phát sáng vàng khi đầy.
- Vũ khí cận chiến mất độ bền chậm hơn 30%. Cầm búa hoặc cuốc thì khai thác được thêm 50% nguyên liệu, và đòn thứ 3 trong combo gây choáng ngắn.

| Chiêu | Mô tả |
|---|---|
| Chiêu 1 – Khiên Thánh Quang | Tạo khiên quanh người, hấp thụ sát thương trong 3 giây, đồng thời xóa mọi hiệu ứng xấu đang dính (làm chậm, chảy máu, đốt cháy, đóng băng). Khi khiên vỡ hoặc hết giờ thì nổ ra, gây sát thương cho kẻ địch xung quanh bằng sát thương cơ bản cộng 100% lượng sát thương khiên đã hấp thụ, kèm làm chậm. Khiên nứt dần để báo sắp nổ. Hồi chiêu gợi ý: 10 giây. |
| Chiêu 2 – Xung Phong Thánh Giáp | Lao thẳng về phía trước, húc kẻ địch đầu tiên trúng phải: đẩy lùi và choáng 1 giây. Trong lúc lao giảm 50% sát thương nhận vào. Húc mục tiêu vào tường, đá hoặc cây thì choáng gấp đôi, rung màn hình nhẹ. Húc trúng thì giảm 3 giây hồi chiêu này. Hồi chiêu gợi ý: 8 giây. |
| Chiêu 3 – Phán Quyết Thiên Đường | Mọc cánh ánh sáng, bay lên rồi đáp xuống vị trí chọn trong tầm. Khi đáp: gây sát thương diện rộng, kéo mọi kẻ địch trong vùng vào tâm, hất tung 0,5 giây, rồi đánh dấu Phán Quyết lên chúng trong 4 giây. Kẻ địch bị đánh dấu buộc phải tấn công người chơi, gây ít hơn 30% sát thương lên người chơi và nhận thêm 20% sát thương. Mỗi đòn người chơi đánh trúng kẻ bị đánh dấu thì hồi máu. Dùng chiêu này lập tức làm đầy thanh Thánh Nộ. Hồi chiêu gợi ý: 40 giây. |

**Tăng cường:**
- **Nhánh máu:** M1 +8% máu tối đa · M2 tự hồi máu sau 5 giây không giao tranh · M3 +10% máu tối đa · M4 sát thương cộng thêm từ máu tối đa của Thánh Nộ tăng · M5 khi máu dưới 30% tự tạo khiên lớn (hồi 60 giây).
- **Nhánh giáp và kháng phép:** M1 +10% giáp · M2 +10% kháng phép · M3 giảm thời gian bị choáng và làm chậm · M4 phản lại một phần sát thương cận chiến nhận vào · M5 giáp và kháng phép tăng gấp đôi trong 3 giây sau khi dùng Phán Quyết Thiên Đường.

##### 4.3.3 Phong Tiễn – tấn công tầm xa (hình tượng Yorn, tên cũ Aren)
- **id:** `wind_arrow`
- **Thế mạnh chơi đơn:** đánh boss an toàn từ xa, sát thương duy trì lên một mục tiêu cao nhất, thả diều quái, tiết kiệm mũi tên.
- **Điểm yếu:** máu thấp, rất yếu khi bị áp sát, phụ thuộc vào việc chế tạo mũi tên.
- **Chỉ số cơ bản:** máu 4, giáp 3, sát thương 8, tốc chạy 6.
- **Vũ khí sở trường:** cung tên, nỏ.

**Nội tại – Mắt Ưng:** tăng sát thương và tốc đánh cho vũ khí tầm xa. Có 20% tỷ lệ bắn không tốn mũi tên. Mỗi đòn thứ 4 liên tiếp trúng địch bắn thêm 2 mũi tên phụ tự tìm mục tiêu gần nhất. Gây thêm sát thương lên boss và quái tinh anh.

| Chiêu | Mô tả |
|---|---|
| Chiêu 1 – Tán Tiễn | Trong 4 giây, mỗi phát bắn thường tách thành 3 mũi tỏa hình quạt; 2 mũi phụ gây 50% sát thương; chỉ tốn 1 mũi tên. Vũ khí phát sáng xanh trong thời gian hiệu lực. Nội tại của cung/nỏ chỉ tính theo mũi chính. Hồi chiêu gợi ý: 9 giây. |
| Chiêu 2 – Cự Tiễn Phá Không | Nhảy lùi về sau một đoạn ngắn, đồng thời bắn 1 mũi tên năng lượng lớn bay thẳng, xuyên mọi kẻ địch: gây sát thương, đẩy lùi, làm chậm 1,5 giây. Cộng dồn 2 lần, lần 2 có animation riêng. Hồi chiêu gợi ý: 12 giây mỗi lần cộng dồn. |
| Chiêu 3 – Thiên Tiễn Liên Hoàn | Đứng yên, xả liên tục mũi tên ánh sáng trong 3 giây theo hướng chỉ (xoay hướng được), không tốn mũi tên thật, không di chuyển được khi đang xả. Cầm cung: bắn chậm hơn, mỗi mũi mạnh và xa hơn. Cầm nỏ: bắn rất nhanh, mỗi mũi yếu hơn. Hồi chiêu gợi ý: 45 giây. |

- Cầm vũ khí cận chiến: Tán Tiễn và Thiên Tiễn Liên Hoàn vẫn dùng được nhưng bắn mũi tên năng lượng, giảm 50% sát thương.

**Tăng cường:**
- **Nhánh tốc đánh:** M1 +8% tốc đánh · M2 nạp tên nhanh hơn · M3 +10% tốc đánh · M4 mỗi phát trúng tăng nhẹ tốc chạy trong 1 giây · M5 nội tại nỏ chỉ cần 4 mũi trúng liên tiếp (thay vì 6).
- **Nhánh chí mạng:** M1 +5% tỷ lệ chí mạng · M2 tăng sát thương chí mạng · M3 bắn trúng đầu quái gây thêm sát thương · M4 đòn chí mạng làm chậm mục tiêu · M5 mũi thứ 3 của cung chắc chắn chí mạng và xuyên thêm 1 mục tiêu.

##### 4.3.4 Nguyên Ấn – phép thuật và phản ứng nguyên tố (hình tượng Aleister, tên cũ Morvaen)
- **id:** `rune_mage`
- **Thế mạnh chơi đơn:** dọn đám đông nhanh nhất, khống chế mạnh nhất, tự tạo phản ứng nguyên tố, tự bảo vệ bằng khiên hệ Nham.
- **Điểm yếu:** máu và giáp thấp nhất, đánh chậm, phải đứng yên khi niệm chiêu cuối.
- **Chỉ số cơ bản:** máu 4, giáp 2, sát thương phép 10, tốc chạy 5.
- **Vũ khí sở trường:** đũa phép, quyền trượng.

**Nội tại – Ngũ Hành Biến:** tăng sát thương phép và thời gian hiệu ứng nguyên tố khi dùng đũa/quyền trượng. Bấm nút để đổi nguyên tố ngay trên tay (hồi 2 giây giữa 2 lần đổi). Mọi chiêu đều mang nguyên tố đang chọn.

| Chiêu | Mô tả |
|---|---|
| Chiêu 1 – Ấn Chú Phong Ấn | Đặt ấn chú tròn màu tím tại vị trí chọn. Vòng sáng dần lên, sau 0,75 giây phát nổ: gây sát thương phép và choáng 1,5 giây mọi kẻ địch trong vùng. Hồi chiêu gợi ý: 10 giây. |
| Chiêu 2 – Cầu Hư Không | Bắn quả cầu năng lượng tím đen bay thẳng, xuyên kẻ địch: gây sát thương phép, làm chậm 30% trong 2 giây. Trúng kẻ địch đang đứng trong Ấn Chú Phong Ấn thì quả cầu nổ lan, gây thêm sát thương. Hồi chiêu gợi ý: 7 giây. |
| Chiêu 3 – Xiềng Xích Ngục Tối | Phóng xiềng xích trói 1 mục tiêu trong 2 giây: mục tiêu không di chuyển và không tấn công được, nhận sát thương phép liên tục và bị kéo dần về phía người chơi. Người chơi phải đứng yên khi niệm; bị choáng hoặc hất tung thì chiêu bị ngắt. Với boss: không trói, chỉ làm chậm mạnh và gây sát thương. Hồi chiêu gợi ý: 45 giây. |

**Tăng cường:**
- **Nhánh sức mạnh phép:** M1 +8% sát thương phép · M2 tăng thời gian hiệu ứng nguyên tố · M3 +10% sát thương phép · M4 tăng vùng nổ của Ấn Chú Phong Ấn và Cầu Hư Không · M5 phản ứng nguyên tố do người chơi gây ra mạnh hơn 30%.
- **Nhánh giảm hồi chiêu:** M1 giảm 5% hồi chiêu · M2 tăng tốc đánh của đũa và quyền trượng · M3 giảm thêm 8% hồi chiêu · M4 mỗi lần gây phản ứng nguyên tố giảm 1 giây hồi chiêu của chiêu 1 và chiêu 2 · M5 hạ gục mục tiêu đang bị Xiềng Xích Ngục Tối thì hoàn 50% hồi chiêu của chiêu này.

#### 4.4 Bảng tổng hợp trường phái

| Trường phái | Máu | Giáp | Sát thương | Tốc chạy | Vũ khí sở trường | Nhánh tăng cường |
|---|---|---|---|---|---|---|
| Ảnh Đao | 5 | 4 | 9 | 8 | Kiếm, song đao, lưỡi hái | Sát thương vật lý / Tốc chạy |
| Thánh Giáp | 10 | 9 | 4 + theo máu | 4 | Thương dài, búa, cuốc | Máu / Giáp và kháng phép |
| Phong Tiễn | 4 | 3 | 8 | 6 | Cung tên, nỏ | Tốc đánh / Chí mạng |
| Nguyên Ấn | 4 | 2 | 10 (phép) | 5 | Đũa phép, quyền trượng | Sức mạnh phép / Giảm hồi chiêu |

**Thế mạnh khi chơi đơn (thang 1–10):**

| Trường phái | Sống sót | Dọn đám đông | Đánh boss | Cơ động | Khai thác và tiết kiệm | Độ dễ chơi |
|---|---|---|---|---|---|---|
| Ảnh Đao | 4 | 5 | 8 | 10 | 4 | 4 |
| Thánh Giáp | 10 | 8 | 5 | 3 | 10 | 10 |
| Phong Tiễn | 5 | 5 | 10 | 6 | 7 | 7 |
| Nguyên Ấn | 4 | 10 | 6 | 5 | 4 | 5 |

### 5. Cốt truyện và nhiệm vụ theo bản đồ
Mỗi bản đồ ghi luồng nhiệm vụ chính theo thứ tự. `[CSxx]` là điểm phát phim ngắn (nội dung phim ở mục 8).

#### 5.0 Phần mở đầu – Đoàn xe Xuân Lai (`prologue`)
- **Tạo nhân vật:** ngoại hình, giới tính, `{player_name}`, tên chú chó `{pet_name}` (mặc định "Mực"), chọn trường phái chiến đấu.
- **Bối cảnh:** đoàn xe Xuân Lai chở những bao hạt giống lúa đến một vùng đất đang đói kém, đi qua bìa rừng Wano. Không khí bình yên, ấm áp, nhạc nhẹ.
- **Mục tiêu thiết kế:** người chơi phải thương `{pet_name}` trước khi mất nó. Thời lượng gợi ý 10–15 phút, không có chiến đấu thật.

**Luồng:**
1. Bốc các bao hạt giống lên xe (hướng dẫn thu thập và kho đồ).
2. Gặp các thành viên đoàn xe: Cô Lụa, Anh Đá, Bé Còi, Ông Tám La Bàn.
3. Chơi ném que với `{pet_name}`; nó đánh hơi tìm giúp một món đồ Bé Còi làm rơi (hướng dẫn tương tác).
4. Buộc khăn quàng đỏ cho `{pet_name}`.
5. Tối: nấu ăn bên đống lửa, chia phần cho `{pet_name}` (hướng dẫn nấu ăn). Nó gác đầu lên chân người chơi.
6. Người chơi đi lên phía trước lấy nước. Trước khi đi, nói với `{pet_name}`: **"Ở lại canh xe nhé. Mình quay lại ngay."** Đây là lời hứa trong tên game; lưu lại để dùng ở mục 7.1. Con chó ngồi xuống cạnh xe, vẫy đuôi, sủa một tiếng khi người chơi đi khuất.
7. Rễ đen trồi lên tấn công đoàn xe. `[CS01]`

#### 5.1 Bản đồ 1 – Rừng Wano: Bát Kỳ Xà Orochi (`map_01_wano`)
- **Bối cảnh:** phong cách Nhật Bản cổ đại: làng gỗ, đền thờ, rừng tre, rừng trúc, núi đá, đường phủ hoa anh đào. Dân làng bị lãnh chúa Orochi cai trị: ép lao động, nộp tài sản; có nhiều vụ mất tích.
- **Năng lực Mầm:** phát sáng gần dấu vết bí mật và vật thể bị che giấu; sợ hãi khi gần hạt giống đen.
- **Dấu vết `{pet_name}`:** dấu chân dẫn vào rừng gần đền cổ; tiếng sủa xa xa vào ban đêm. Mầm run rẩy khi lại gần.
- **Cơ chế riêng – Lẻn và điều tra:**
  - Tay sai Orochi đi tuần theo lộ trình cố định; ban đêm có giờ giới nghiêm, đèn lồng tuần tra quét đường.
  - Thanh nghi ngờ: tăng khi bị nhìn thấy ở nơi cấm hoặc mang vũ khí trong làng; đầy thì báo động, tay sai lùng sục, dân làng sợ không dám nói chuyện trong một thời gian.
  - Hành động: nấp trong bụi tre, núp dưới sàn nhà gỗ, nghe lén hội thoại của tay sai, cải trang thành dân làng (mượn áo từ nhóm chống đối), đánh lạc hướng bằng cách ném đá.
  - Manh mối về cuộn giấy đến từ việc nghe lén và hỏi chuyện đúng người, không chỉ đến từ bản đồ đánh dấu.

**Luồng nhiệm vụ chính:**
1. Tỉnh lại một mình trong rừng. Quay về chỗ xe hàng bị phá: bao hạt giống vương vãi, chỗ `{pet_name}` hay nằm trống trơn. Không có xác, không có con chó.
2. Sinh tồn cơ bản: thu thập gỗ, tre, đá, sắt, thức ăn, thảo dược; dựng nơi trú ẩn.
3. Lần theo dấu chân "của `{pet_name}`" đến ngôi đền cổ bị rễ đen bao phủ. Không thấy con chó, chỉ thấy một sinh vật nhỏ mắc kẹt trong rễ. Giải cứu → **Mầm** giơ lá đập vào tay người chơi (mở tương tác "Đập tay"), bắt đầu đồng hành.
4. Gặp dân làng, biết về ách cai trị của Orochi. *(Phụ: tìm thấy Cô Lụa trong làng.)*
5. Nhóm dân làng chống đối bí mật tiết lộ Orochi che giấu nhiều tội ác, liên quan các vụ mất tích.
6. Lấy các **cuộn giấy bằng chứng**: mỗi cuộn nằm ở một nơi có canh gác (kho thuế, phòng quan coi ngục, nhà kho đền…). Người chơi nghe lén để biết chỗ giấu, rồi lẻn vào hoặc cải trang để lấy. Mỗi cuộn chứa một phần bằng chứng về quyền lực và quá khứ Orochi.
7. **Giải cứu Cửu Hồng Vệ (bắt buộc):** cuộn giấy cuối cùng nằm trong ngục giam chín chiến binh. Lẻn vào ngục ban đêm, lấy chìa khóa, mở từng phòng giam mà không để báo động (bị phát hiện thì phải chiến đấu thoát ra). Đội trưởng Kurenai gia nhập.
8. Đủ cuộn giấy → mang về đền cổ, đặt lên bàn thờ → quá khứ Orochi hiện ra. `[CS02]` Trong các cuộn giấy có kẹp **tranh vẽ của Hana**: một cô bé, một cái cây khổng lồ và một mầm cây phát sáng.
9. Bí mật bị lộ, Orochi biến thành Bát Kỳ Xà → **boss**, có Cửu Hồng Vệ hỗ trợ.
10. Orochi bị đánh bại: hạt giống đen trong cơ thể vỡ ra, thoáng hiện một khu vườn khổng lồ. Lời cuối: hắn chỉ muốn gặp lại Hana. Hắn biến mất.
11. Dân làng bắt đầu xây lại làng. Cửu Hồng Vệ trao **Cuộn giấy bùa chống lạnh** và chỉ đường lên vùng núi tuyết phía bắc. Mầm phản ứng bất thường với mảnh hạt giống đen còn sót.
12. Chuẩn bị rời Wano. `[CS03]` → mở khóa Núi Tuyết.

**Boss Bát Kỳ Xà Orochi:**
- Thanh máu thường (boss duy nhất bị đánh bại thật). Nhiều giai đoạn.
- **Cơ chế chính:** tám đầu rắn, mỗi đầu được nuôi bởi một đền thờ trong làng. Chừng nào đền còn, đầu tương ứng còn mọc lại.
- Cửu Hồng Vệ và dân làng chia nhóm đi phá các đền; người chơi ở lại giữ chân Orochi, hướng sự chú ý của các đầu rắn về phía mình. Có lúc phải chạy đến cứu một nhóm đồng minh bị đầu rắn tấn công.
- Đền bị phá thì đầu tương ứng không mọc lại, để lộ điểm yếu. Phá hết tám đền → giai đoạn cuối đối đầu trực diện.

#### 5.2 Bản đồ 2 – Núi Tuyết: Bí Mật Của Yeti Và Fenrir (`map_02_snow`)
- **Bối cảnh:** vùng núi tuyết rộng lớn, tuyết phủ quanh năm, bão tuyết bất ngờ, sạt tuyết có thể cuốn trôi mọi thứ. Bộ lạc du mục Tuyết Ưng từng thân thiết với Yeti; nhiều người mất tích gần đây khiến bộ lạc nghi Yeti, một số người săn đuổi nó.
- **Vào bản đồ:** cần Cuộn giấy bùa chống lạnh.
- **Lối chơi:** sinh tồn nhiệt độ thấp, tìm thức ăn, lần theo dấu vết, tránh bão tuyết và sạt lở.
- **Năng lực Mầm:** ánh sáng dẫn đường, cảnh báo khu vực sạt tuyết; phát sáng theo dấu vết mắt thường không thấy.
- **Dấu vết `{pet_name}`:** một hàng dấu chân chó nhỏ trên tuyết. Đi theo sẽ lạc vào bẫy gần hang Fenrir (xem bước 3).
- **Cơ chế riêng – Đọc thiên nhiên:**
  - Dấu vết (dấu chân, vết cào, cành gãy, máu) bị tuyết lấp dần theo thời gian thực; phải lần theo trước khi chúng biến mất. Dấu vết mới rõ hơn dấu vết cũ.
  - Bão tuyết đến theo chu kỳ, có dấu hiệu báo trước (gió đổi hướng, chim bay thấp, Mầm cảnh báo). Phải về trạm sưởi hoặc dựng lều kịp thời.
  - Mỗi loài vật chỉ đường theo một kiểu: chim bay về hướng cần tìm, thỏ dẫn tới hang, cáo dẫn tới nguồn thức ăn, tuần lộc biết đường tránh vùng sạt tuyết. Người chơi phải hỏi đúng loài cho đúng việc.

**Luồng nhiệm vụ chính:**
1. Vào núi tuyết, tiếp xúc bộ lạc, biết về các vụ mất tích và mâu thuẫn quanh Yeti. *(Phụ: tìm thấy Anh Đá trong bộ lạc.)*
2. Phát hiện **An Nhiên** mắc kẹt trên vách núi → giải cứu → người chơi phải tự đưa cô bé đến nơi an toàn. An Nhiên bắt đầu đồng hành, mang theo viên đá giao tiếp muôn thú.
3. Thấy dấu chân chó trên tuyết, người chơi có thể đi theo; dấu chân dẫn vào vùng sạt tuyết và bầy sói nhỏ phục kích. An Nhiên hỏi con chim gần đó và được biết "ở đây chưa từng có con chó nào". Không giải thích thêm.
4. Nhờ viên đá: hỏi thăm động vật nhỏ, lần theo dấu chân khổng lồ, trái cây bị cắn dở và các dấu hiệu bất thường để tìm nơi Yeti ẩn náu.
5. Gặp Yeti: Yeti hoảng sợ vì tưởng bị săn. An Nhiên dùng viên đá giúp Yeti bình tĩnh và đặt cho nó tên "Bông"; Yeti kể lại quá khứ. `[CS04]`
6. Sự thật: thủ phạm là **Sói Băng Fenrir**, bị hạt giống đen ký sinh, bắt dân đưa về hang ổ nơi các kén rễ cây nuôi một sinh vật kỳ lạ dưới lòng núi. Yeti từng cố cứu dân nhưng bị hiểu lầm, bị tấn công và đuổi đi.
7. Cùng An Nhiên và Yeti vào hang Fenrir, phá các ổ ký sinh → **boss Fenrir**.
8. Sau boss: phá các kén rễ để giải cứu dân còn sống. Fenrir được giải phóng trong khoảnh khắc cuối và để lại một mảnh tinh thể.
9. Bộ lạc hiểu sự thật, đón Yeti trở lại. An Nhiên quyết định ở lại bên Yeti và trao **viên đá giao tiếp muôn thú** cho Người Lữ Hành. `[CS05]`
10. Khi rời bản đồ: Mầm phản ứng lạ với viên đá, như đang cố nhận ra một ký ức quen thuộc. → mở khóa Biển Bão.

**Boss Sói Băng Fenrir:**
- Thanh Tha Hóa thay thanh máu.
- Fenrir lao nhanh, tạo bão tuyết cục bộ, đóng băng địa hình, triệu hồi sói nhỏ.
- **Cơ chế chính – không đối đầu trực diện:** đánh trực tiếp chỉ giảm rất ít Tha Hóa. Người chơi dụ Fenrir chạy theo mình qua các sườn núi, đến những điểm tuyết đọng (Mầm và Yeti chỉ ra), rồi gây lở tuyết đè lên nó. Mỗi lần trúng lở tuyết giảm mạnh Tha Hóa.
- **Giữ ấm là một phần của trận:** bão tuyết cục bộ của Fenrir hạ thân nhiệt liên tục; người chơi phải đốt các đống lửa dọc đường để vừa sưởi vừa làm mồi dụ.
- Điều kiện hoàn thành: đưa thanh Tha Hóa về 0 và phá kén rễ cứu dân.

#### 5.3 Bản đồ 3 – Biển Bão: Bài Hát Cuối Cùng Của Mẹ (`map_03_sea`)
- **Bối cảnh:** đại dương không có đất liền; bão giông, sấm sét, sóng lớn liên tục. Đại dương từng yên bình, gần đây bão liên tục, sinh vật biển hung dữ, nhiều đàn cá biến mất.
- **Lối chơi:** xây bè và căn cứ nổi thay cho nhà trên đất liền; quản lý độ bền bè, nước uống, thức ăn, oxy, thời điểm di chuyển để tránh bão. Lặn xuống đáy biển: tàn tích cổ, khoáng sản quý, hang ngập nước, sinh vật nguy hiểm.
- **Năng lực Mầm:** cảm nhận hải lưu, phát sáng gần tàu đắm, cảnh báo xoáy nước nguy hiểm.
- **Dấu vết `{pet_name}`:** tiếng chó sủa vọng lại trong một hang ngập nước. Vào hang thì chỉ thấy nước tối và rễ đen. Mầm run mạnh.
- **Cơ chế riêng – Căn cứ di động:**
  - Bè là căn cứ duy nhất, vừa là nhà vừa là phương tiện. Lắp buồm, bánh lái; bè trôi theo hải lưu, muốn đi ngược phải tốn sức hoặc chờ đổi dòng. Mầm chỉ ra dòng hải lưu.
  - Bè càng lớn càng chở nhiều nhưng càng chậm và càng dễ hư khi bão.
  - Khi bão đến: thả neo, buộc chặt đồ, sửa chỗ hư trong lúc sóng đánh.
  - Lặn: không gian 3 chiều, giới hạn bằng oxy; đặt trạm bọt khí dưới đáy để lặn sâu hơn.

**Luồng nhiệm vụ chính:**
1. Vừa đến nơi, người chơi chỉ đứng được trên xác một con cá voi trưởng thành trôi giữa biển. Bên dưới, cá voi con **Lam** bị quái biển tấn công. Nhờ viên đá giao tiếp, người chơi hiểu lời cầu cứu và giải cứu Lam.
2. Lam kể chuyện: con cá voi chết chính là mẹ nó, đã cố tình thu hút quái vật để con chạy trốn. **Mất mát này không thể đảo ngược bằng bất kỳ cách nào trong game.**
3. Xây bè, căn cứ nổi, khám phá. Lam đồng hành, giúp tìm tài nguyên, nhưng thường gọi mẹ khi gặp nguy hiểm. *(Phụ: tìm thấy Bé Còi sống sót trong một xác tàu đắm.)*
4. Tìm thấy hang san hô lưu giữ âm thanh của các đàn cá voi; phát hiện một bài hát ru. Phát lại âm thanh. `[CS06]` Giai điệu chính là nhạc menu chính của game. Người chơi giúp Lam giữ bài hát làm kỷ niệm.
5. Phát hiện vực sâu khổng lồ dưới đáy biển, rễ đen mọc xuyên đá. Leviathan ở đây, bị hạt giống đen ký sinh.
6. Lặn vào vùng nguy hiểm, phá các điểm neo rễ cây, tiếp cận cơ thể Leviathan, thanh tẩy hạt giống đen → **boss Leviathan**.
7. Leviathan được giải thoát, trao **Thủy Tâm**, mở ra con đường đến vùng dung nham. `[CS07]`
8. Lam quyết định đi cùng những đàn cá voi khác. Người chơi xuống đường hầm ngập nước dẫn đến vùng dung nham. Mầm phản ứng rất mạnh khi gần cánh cổng, phát sáng và tạo hình ảnh nhỏ về cây cổ đại. → mở khóa Dung Nham.

**Boss Hải Thần Leviathan:**
- Thanh Tha Hóa thay thanh máu.
- Leviathan tạo sóng thần, triệu hồi quái biển, hút người chơi vào vực sâu, thay đổi dòng hải lưu.
- **Cơ chế chính – trận hai tầng xen kẽ:**
  - Trên mặt nước: giữ bè không bị sóng đánh tan, đánh lui quái biển leo lên bè, sửa bè.
  - Dưới đáy: lặn xuống phá các điểm neo rễ trên cơ thể Leviathan trong giới hạn oxy; Lam chở người chơi đến gần.
  - Hai tầng luân phiên theo nhịp của Leviathan: khi nó trồi lên tạo sóng thì phải giữ bè, khi nó lặn xuống thì phải theo xuống.
- Điều kiện thắng: phá hết điểm neo rễ và thanh tẩy, không giết.

#### 5.4 Bản đồ 4 – Địa Ngục Dung Nham: Lời Thề Của Hỏa Ngục Vương (`map_04_lava`)
- **Bối cảnh:** núi lửa hoạt động liên tục, sông dung nham, tro bụi che trời, sinh vật quỷ dữ. Pháo đài khổng lồ giữa biển dung nham, nơi Balor canh giữ một cánh cổng cổ.
- **Vào bản đồ:** dùng Thủy Tâm để vượt đường hầm ngập nước.
- **Lối chơi:** quản lý nhiệt độ, tránh dòng dung nham, né mưa đá núi lửa, khai khoáng, chế tạo trang bị chịu nhiệt.
- **Năng lực Mầm:** cảnh báo vùng nhiệt độ nguy hiểm, tìm mạch khoáng sản đặc biệt.
- **Không có bạn đồng hành mới** (chủ đích): chỉ có người chơi và Mầm, một chặng đi một mình trước Vườn Địa Đàng. Người đầu tiên người chơi gặp để trò chuyện là Ông Tám.
- **Cơ chế riêng – Kỹ thuật và phòng thủ:**
  - Núi lửa phun trào theo chu kỳ có báo trước (mặt đất rung, khói đổi màu). Khi phun, dung nham dâng lên nhấn chìm vùng thấp; giữa hai lần phun có một khoảng an toàn để khai khoáng ở vùng thấp, nơi có quặng quý nhất.
  - Xây cầu, tường chịu nhiệt và cửa chắn để dẫn dòng dung nham tránh khỏi căn cứ và trạm khai khoáng.
  - Đây là bản đồ phòng thủ căn cứ: quỷ tấn công các trạm khai khoáng theo đợt; người chơi xây tháp canh, bẫy, tường để giữ trạm.
- **Dấu vết `{pet_name}`:** chiếc **khăn quàng đỏ** của nó mắc trên khe rễ ở chân cánh cổng. Đây là vật thật duy nhất (rễ đã kéo con chó qua đây). Người chơi nhặt được (`item_red_scarf`), tin rằng nó đã đi qua cổng.

**Luồng nhiệm vụ chính:**
1. Khám phá, dựng căn cứ chịu nhiệt, khai khoáng.
2. Tìm thấy pháo đài; Balor xuất hiện như phản diện ngăn người chơi tiếp cận cánh cổng.
3. **Thắp lại các lò lửa cổ** quanh pháo đài: mỗi lò nằm ở một vùng nguy hiểm, phải xây đường tới nó và giữ nó trước một đợt quỷ tấn công cho đến khi lửa cháy ổn định. Mỗi lò thắp lại chiếu lên vách đá một đoạn ký ức: Balor từng là người bảo hộ Vườn Địa Đàng, đã phong ấn con đường đến khu vườn bằng ngọn lửa nguyên thủy, rồi bị hạt giống đen xâm nhập qua lò rèn. Thắp đủ lò → `[CS08]`
4. *(Phụ, nên đặt trên đường chính để ít ai bỏ lỡ)* Tìm thấy Ông Tám La Bàn trong một căn phòng mà Balor đã khóa lại để che chở ông khỏi rễ đen. Ông kể: lúc rễ trồi lên, `{pet_name}` không chạy, nó đứng canh xe đúng như `{player_name}` đã dặn.
5. Đến gần lò rèn: Mầm phản ứng đặc biệt. Balor nhận ra Mầm, nói hắn tưởng nó đã bị chôn vùi cùng khu vườn từ lâu, nhưng không giải thích thêm.
6. Vào lò rèn → **boss Balor**.
7. Balor tỉnh táo trong khoảnh khắc cuối, tiết lộ **Mẫu Thụ là nguồn gốc các hạt giống đen**, trao **Tâm Hỏa**.
8. Nhặt khăn quàng đỏ ở chân cánh cổng.
9. Balor dùng toàn bộ sức lực còn lại mở cánh cổng. Rễ đen khổng lồ tràn ra; Balor ở lại giữ chúng để người chơi có thời gian đi qua. `[CS09]`
10. Mầm cúi đầu trước cánh cổng như đang nhớ lại điều gì. Người chơi bước qua cổng → mở khóa Vườn Địa Đàng.

**Boss Hỏa Ngục Vương Balor:**
- Thanh Tha Hóa thay thanh máu. Thắng không có nghĩa là giết.
- **Cơ chế chính – làm nguội lò rèn:** hạt giống ký sinh nằm trong lõi lò rèn, nơi nóng đến mức không thể chạm tới. Quanh lò có các cửa cống điều khiển dòng dung nham và mạch nước ngầm.
- Người chơi vừa né đòn của Balor vừa chạy giữa các cửa cống: đóng cống dung nham, mở cống nước ngầm theo đúng thứ tự để làm nguội lò từng phần. Mở sai thứ tự thì hơi nước bỏng phun ra.
- Mỗi phần lò được làm nguội để lộ một nguồn ký sinh; phá nó giảm Tha Hóa. Balor càng mất kiểm soát càng phá hỏng các cửa cống, người chơi phải sửa trong lúc đánh.
- Chi tiết đòn đánh của Balor: chưa chốt (mục 11).

#### 5.5 Bản đồ 5 – Vườn Địa Đàng: Nguồn Gốc Của Mọi Tai Họa (`map_05_eden`)
- **Bối cảnh:** nơi khởi nguồn mọi sự sống, trái ngược 4 bản đồ trước. Bề ngoài như thiên đường: rừng phát sáng, thác nước lơ lửng, hồ trong suốt, đảo nổi, vô số sinh vật kỳ lạ sống hòa thuận.
- **Điều bất thường (lộ dần khi khám phá):** sinh vật không già, không rời khu vực sống, không phát triển, lặp đi lặp lại một hành động như mắc kẹt trong giấc mơ. Có hoa thôi miên, dây leo ăn thịt, cây biết di chuyển, sinh vật biến dị luôn theo dõi người chơi.
- **Lối chơi:** khám phá mê cung sinh thái, giải đố môi trường, khôi phục hệ sinh thái, chống sinh vật biến dị, dùng cổ vật từ các bản đồ trước. Vẫn cần khai thác, chế tạo vũ khí, áo giáp, công trình phòng thủ, thiết bị thanh tẩy. Nhiều khu chỉ mở bằng Viên đá giao tiếp, Thủy Tâm hoặc Tâm Hỏa.
- **Mầm:** càng vào sâu càng kỳ lạ: tự phát sáng, đi về phía rễ cây cổ, phát âm thanh như đang gọi ai đó. Giao tiếp được với rễ cây cổ, mở khu lưu giữ ký ức.
- **Cơ chế riêng – Giải đố, ít chiến đấu:**
  - **Phá vòng lặp:** mỗi sinh vật mắc kẹt lặp lại một chuỗi hành động. Người chơi quan sát, tìm thứ khiến nó mắc kẹt (một ký ức, một vật nó đang chờ) và thay đổi một chi tiết để phá vòng lặp. Sinh vật được giải thoát thì mở đường hoặc giúp đỡ người chơi.
  - **Khôi phục hệ sinh thái theo chuỗi:** thanh tẩy nguồn nước (Thủy Tâm) → cây mọc lại → côn trùng quay về → chim quay về → mở khu vực mới. Mỗi khu là một chuỗi nhân quả người chơi phải tìm ra.
  - **Dùng cổ vật:** Viên đá để hiểu sinh vật, Thủy Tâm để thanh tẩy nước, Tâm Hỏa để đốt rễ tha hóa, Cuộn bùa để ổn định vùng ảo ảnh.
  - Chiến đấu chỉ xảy ra với sinh vật biến dị và cây ăn thịt, ít hơn hẳn các bản đồ trước.

**Luồng nhiệm vụ chính:**
1. Khám phá khu vườn, nhận ra các điều bất thường.
2. **Gặp lại "`{pet_name}`":** con chó chạy ra từ bụi hoa, vẫy đuôi, nhảy lên mừng. Người chơi xoa đầu được, ném que được. Vài phút sau người chơi nhận ra: nó lặp lại đúng một chuỗi hành động (chạy tới gốc cây, quay lại, vẫy đuôi, ngồi xuống) như mọi sinh vật ở đây, không phản ứng gì mới, và không có khăn quàng đỏ. Mầm run bần bật, nép sau lưng người chơi. Không có lời giải thích; người chơi tự hiểu mình cũng đang bị dụ như Orochi. Con chó vẫn đi theo người chơi một cách vô hồn cho đến bước 7.
3. Tìm các bức tranh cổ ghi lại lịch sử cô bé Mộc Miên. `[CS10]`
4. Tiến sâu, gặp **Mộc Miên** ngồi dưới gốc cây khổng lồ, quanh cô là hàng nghìn chiếc đèn phát sáng, mỗi chiếc chứa ký ức của một sinh vật đã mất.
5. Mộc Miên vui khi thấy Người Lữ Hành và Mầm. Cô chỉ vào con chó: "Bạn thấy không, ở đây không ai phải xa ai cả." Cô không hiểu vì sao người chơi muốn ngăn Mẫu Thụ.
6. Người chơi từ chối để Mẫu Thụ tiếp tục hấp thụ thế giới. Mộc Miên khóc, hỏi vì sao mọi người cứ muốn rời xa mình.
7. **Bóng Rỗng** xuất hiện từ thân cây; "con chó" tan thành rễ đen. `[CS11]` → trận chiến cuối (mục 6).

### 6. Trận chiến cuối
- Không phải boss một thanh máu khổng lồ, mà là chiến dịch phối hợp giữa Người Lữ Hành, bạn cũ và các cộng đồng đã được giải cứu. Gồm 3 giai đoạn.

#### 6.1 Giai đoạn 1 – Bóng Rỗng và ảo ảnh
- Bóng Rỗng tấn công bằng rễ cây, dây leo, gai nhọn, sinh vật biến dị.
- Tạo vùng ảo ảnh mô phỏng 4 bản đồ trước (và cả khu cắm trại của đoàn xe ở phần mở đầu); người chơi phải phân biệt ký ức thật và ký ức giả để tìm đường.
- Khu vực thay đổi liên tục; người chơi phải tận dụng kỹ năng trường phái và trang bị đã chuẩn bị.

#### 6.2 Giai đoạn 2 – Mẫu Thụ tha hóa và sự trở lại của bạn cũ
- Mẫu Thụ biến thành thực thể khổng lồ nửa cây nửa quỷ, liên tục đổi địa hình và mở rộng rễ.
- Nhiệm vụ người chơi: xây công trình phòng thủ, bảo vệ **3 khu vực trọng yếu**, thu thập vật liệu, kích hoạt các thiết bị thanh tẩy.
- Bạn cũ trở lại theo từng mặt trận:

| Mặt trận | Lực lượng | Hành động trong trận | Khoảnh khắc / thoại |
|---|---|---|---|
| Wano | Kurenai và Cửu Hồng Vệ + dân làng Wano (giáp mới, vũ khí nâng cấp, chiến thuật phối hợp) | Phá rễ cây lớn, bảo vệ công trình của người chơi | Kurenai: ngày trước `{player_name}` đã phá ngục cứu họ, hôm nay để họ chiến đấu bảo vệ `{player_name}`. |
| Núi Tuyết | An Nhiên (đã trưởng thành, tự tin) + Yeti "Bông" (giáp băng tinh) | An Nhiên dẫn đàn động vật hỗ trợ; Yeti phá rễ khổng lồ, tạo đường băng qua vùng nguy hiểm | Khi người chơi bị dây leo bao vây, Yeti lao đến cứu; An Nhiên hét rằng lần này đến lượt cô bảo vệ người đã giúp mình. |
| Đại dương | Lam (trưởng thành) + đàn cá voi mới | Dòng nước khổng lồ tràn qua khu vườn, cuốn trôi rễ cây, mở đường vào trung tâm | Đàn cá voi hát Bài Ru Địa Đàng; Lam đã có gia đình mới. |
| Dung Nham | Hình bóng Balor tạo từ Tâm Hỏa (chỉ là ký ức, không phải hồi sinh) | Thiêu lớp phong ấn đen, mở đường tới trái tim Mẫu Thụ | Balor nói cuối cùng đã có người hoàn thành lời thề của mình, rồi tan biến cùng ngọn lửa cuối. |

- Quy mô và đóng góp của mỗi lực lượng tăng theo mức người chơi đã giúp cộng đồng đó (mục 3.10). Người sống sót của đoàn xe đã được tìm thấy cũng có mặt hỗ trợ ở căn cứ.

#### 6.3 Giai đoạn 3 – Mê cung ký ức bên trong thân cây
- Cửa vào thân cây là một khe rễ. Muốn vào, người chơi phải dùng tương tác **"Đặt vũ khí xuống"**: vũ khí đang cầm được đặt ở cửa và không thể lấy lại cho đến hết giai đoạn.
- **Không có chiến đấu.** Nút tấn công đổi thành cử chỉ vươn tay chạm nhẹ. Không có thanh máu hay thanh Tha Hóa.
- Đây là mê cung ký ức chứa những sinh mệnh đang mắc kẹt. Người chơi dùng 4 cổ vật để vượt mê cung (công dụng ở bảng 3.11).
- Mầm dần khôi phục ký ức, mở được những cánh cửa không cổ vật nào mở được.
- Diễn biến: mục 7.1.

### 7. Cao trào cảm xúc và đoạn kết

#### 7.1 Chuỗi ký ức trong mê cung (theo thứ tự)
1. **Mẹ An Nhiên:** người chơi trả lại viên đá giao tiếp cho An Nhiên. Ký ức người mẹ từng chăm sóc Vườn Địa Đàng, cố đưa con rời vùng bị rễ xâm chiếm, để lại viên đá và một ký ức cuối bên trong. Qua viên đá, An Nhiên nghe giọng mẹ: con không cần giữ mẹ mãi trong quá khứ mới chứng minh được tình yêu. An Nhiên khóc; Yeti ôm cô. `[CS12]` Sau đó An Nhiên dùng viên đá giúp người chơi lắng nghe các linh hồn trong phần còn lại của mê cung.
2. **Mẹ Lam:** Bài Ru Địa Đàng vang lên trong mê cung, hòa cùng tiếng hát đàn cá voi ngoài khu vườn. Lam hiểu mẹ không thể quay lại, nhưng tình yêu của mẹ vẫn còn trong ký ức.
3. **Đồng đội Balor:** được giải phóng khỏi rễ cây, nhìn Balor lần cuối trong hình dạng ánh sáng.
4. **Orochi và Hana:** chiếc đèn của Hana nằm cạnh một chiếc đèn mờ đục, là phần còn lại của Orochi mà mảnh hạt giống đen đã mang về đây. Người chơi đặt tranh vẽ của Hana giữa hai chiếc đèn; hai đốm sáng chạm nhau rồi cùng bay lên. Không có nghĩa tha thứ tội ác; chỉ cho thấy không ai sinh ra đã là quái vật, và cũng cho thấy lời hứa của hạt giống đen là lời nói dối: Hana ở ngay đây mà hắn không bao giờ được gặp.
5. **`{pet_name}`** (căn phòng sâu nhất): một chiếc đèn nhỏ cạnh mô hình chiếc xe hàng bằng rễ cây; bên trong là một con chó đen đang nằm canh. `[CS13]` Phim cho thấy sự thật: nó đã chết ngay trong cuộc tấn công đầu tiên vì không chịu rời xe hàng.
   - Giọng của Bóng Rỗng (giống giọng Mộc Miên) vang lên: "Ở lại đi. Ở đây nó sẽ không bao giờ phải chờ bạn nữa."
   - Lựa chọn: **[Ở lại]** → kết thúc giả (mục 7.2). **[Buông tay]** → tiếp tục bên dưới.
   - **Buông tay:** linh hồn `{pet_name}` chạy đến, vẫy đuôi, liếm tay người chơi. Nếu có khăn quàng đỏ, người chơi buộc lại khăn cho nó. Màn hình hiện chỉ dẫn: **"Giữ nút để ôm. Thả ra khi bạn đã sẵn sàng."** Không giới hạn thời gian; tay cầm rung nhẹ như nhịp tim. Khi người chơi thả nút, nhân vật nói: **"Mình về rồi đây. Cảm ơn đã canh xe."** Lời hứa ở phần mở đầu đã được giữ. Con chó chạy về phía ánh sáng, dừng lại, ngoái nhìn một lần như để chắc người chơi ổn, rồi đi.
6. Các phong ấn được kích hoạt. Mầm tiến đến Mộc Miên. `[CS14]`
7. Người Lữ Hành đặt 4 cổ vật trước Mộc Miên. Cô chạm tay vào thân cây và nhớ lại điều ước thực sự: muốn mọi người luôn được hạnh phúc. Mầm cho biết nó phải trả lõi của mình về cho cây. `[CS15]`

#### 7.2 Kết thúc giả – Khu Vườn Vĩnh Cửu (chọn [Ở lại])
- Màn hình sáng dần: người chơi tỉnh dậy ở khu cắm trại của đoàn xe như trong phần mở đầu, giữa một đồng cỏ hoàn hảo, hoàng hôn không bao giờ tắt. `{pet_name}` còn sống, các thành viên đoàn xe ngồi quanh đống lửa nhưng mặt mờ nhòe.
- Người chơi đi lại, ném que, xoa đầu chó như phần mở đầu. Mỗi "ngày" lặp lại đúng y một chuỗi sự kiện, cùng một con bướm bay cùng một đường.
- Mọi thứ đứng yên: không đói, không khát, tài nguyên không cạn cũng không mọc thêm. Menu chế tạo hiện "Không có gì cần làm ở đây." Menu lưu game hiện "Không có gì thay đổi để lưu."
- Mầm ngồi một mình ở rìa đồng cỏ; ánh sáng của nó yếu dần sau mỗi vòng lặp.
- Sau số vòng lặp đặt trong config (gợi ý 5), khi Mầm gần tắt hẳn: `{pet_name}` tự đi đến chỗ Mầm, dụi mũi vào nó, ngậm nó thật nhẹ mang đến đặt dưới chân người chơi. Rồi con chó đi về phía rìa đồng cỏ nơi có ánh sáng, ngồi xuống, ngoái lại chờ.
- Đi theo con chó → quay về thời điểm lựa chọn ở mục 7.1 bước 5. Nút [Ở lại] bị mờ, kèm dòng chữ "`{pet_name}` đã chọn thay bạn." Chỉ còn [Buông tay].
- Nếu người chơi thoát game trong vòng lặp rồi vào lại, game đưa họ trở lại vòng lặp; giọng Mộc Miên vang lên: "Bạn cũng muốn quay lại à? Mình hiểu mà."
- Thành tựu ẩn: "Một Ngày Dài Mãi Mãi".

#### 7.3 Kết thật
- **Mầm trả lõi (`CS15`):** Mầm thực hiện cú Đập Tay Lá với người chơi lần cuối. Game chờ người chơi tự bấm nút "Đập tay", không tự chạy tiếp. Sau đó Mầm đi vào thân cây. Hạt giống đen tan biến; hàng nghìn đèn ký ức bay lên; linh hồn được giải phóng; Mẫu Thụ trở lại hình dạng nguyên thủy, không còn hấp thụ sự sống trái ý muốn các sinh vật. Mộc Miên còn lại một hạt giống nhỏ trong lòng bàn tay và trồng nó dưới gốc cây.
- **Mẫu Thụ không bị tiêu diệt** mà được thanh tẩy bằng 4 cổ vật và lõi của Mầm.
- **Sự hồi sinh của 5 bản đồ** (game không kết thúc ngay; người chơi được chứng kiến):

| Bản đồ | Cảnh kết |
|---|---|
| Wano | Lễ hội dưới những cây anh đào; Cửu Hồng Vệ trở thành người bảo vệ và xây dựng quê hương. |
| Núi Tuyết | An Nhiên và Yeti trở về bộ lạc; cô đặt một bông hoa trước nơi lưu giữ ký ức về mẹ rồi quay sang ôm người bạn khổng lồ; dân du mục đón cả hai như người nhà. |
| Đại dương | Bão biến mất, đàn cá voi bơi tự do, Lam đã có gia đình mới. Xương cá voi mẹ dưới đáy biển đã thành rạn san hô đầy sự sống. |
| Dung Nham | Pháo đài cũ của Balor thành lò rèn phục vụ tái thiết; ngọn lửa hủy diệt giờ là nguồn năng lượng cho sự sống. |
| Vườn Địa Đàng | Mẫu Thụ mọc lá xanh, nước trong lành chảy qua khu vườn, sinh vật tự do di chuyển, già đi và lớn lên. |
| Các căn cứ | Những người sống sót của đoàn xe gieo các bao hạt giống lúa mà Người Lữ Hành đã khuân suốt từ đầu game. Chuyến hàng cuối cùng cũng được giao. |

- **Cuộc hội ngộ (`CS16`):** bạn cũ nhận tín hiệu từ hệ thống đài liên lạc người chơi đã xây, cùng đến Vườn Địa Đàng một mùa xuân sau.
- **Thao tác cuối cùng của game:** cuối `CS16`, một mầm cây nhỏ có hai chiếc lá lẫm chẫm đi đến chân người chơi, ngước lên và giơ một chiếc lá. Game trả quyền điều khiển, chỉ hiện biểu tượng "Đập tay", không có chữ. Mầm cây giữ nguyên chiếc lá chờ, không giới hạn thời gian. Khi người chơi bấm, mầm cây đập lá vào tay họ và phát sáng. Không xác nhận nó có nhớ hay không.
- Câu nói cuối của Mộc Miên (dùng nguyên văn): *"Lần này, mình sẽ không giữ mọi người lại nữa. Mình sẽ ở đây, chờ những câu chuyện mới được bắt đầu."*
- Dòng chữ cuối màn hình (dùng nguyên văn): *"Không phải mọi cuộc chia ly đều là kết thúc. Có những người rời đi, nhưng những gì họ để lại sẽ mãi mãi ở lại trong chúng ta."*

#### 7.4 Credits và sau credits
- Nhạc: bản phối đầy đủ của Bài Ru Địa Đàng.
- **Phần đầu credits mang tên riêng của từng người chơi:** trước danh sách đội làm game là danh sách những ai người chơi đã cứu hoặc giúp, theo dữ liệu save. Hai dòng đầu luôn là:
  - "`{pet_name}` – người đã canh xe"
  - "Mầm – người bạn đầu tiên"
  - Tiếp theo: Cửu Hồng Vệ, An Nhiên, Bông, Lam, Leviathan, Fenrir, Balor, những người sống sót của đoàn xe đã tìm thấy, các NPC và sinh vật được cứu trong nhiệm vụ phụ.
- Sau credits, menu chính thay đổi vĩnh viễn: thêm giọng hát bè của Mầm vào nhạc nền; thỉnh thoảng một chiếc đèn ký ức trôi qua nền menu, có bóng một con chó vẫy đuôi.

### 8. Hệ thống phim ngắn

#### 8.1 Quy tắc
- Tổng cộng 16 phim chính và 1 phim bí mật, phân bổ theo tiến trình.
- **Thời lượng:** cảnh thường 15–40 giây; cảnh hé lộ bí mật lớn 45–90 giây; trận cuối và đoạn kết có thể dài hơn.
- Không dùng phim để kể thay gameplay. Sự kiện quan trọng vẫn truyền tải qua hành động, hội thoại, nhật ký, môi trường, lựa chọn của người chơi.
- Phim chỉ kích hoạt **sau khi người chơi tự làm hành động liên quan** (ví dụ: tự đưa An Nhiên đến nơi an toàn; tự tìm thấy vật phẩm/ký ức sau boss).
- Những khoảnh khắc cảm xúc mạnh nhất (ôm và buông `{pet_name}`, đập tay với Mầm) **phải là gameplay, không được làm thành phim**.
- Đầu tư biểu cảm nhân vật, âm nhạc, góc máy, chuyển cảnh, hiệu ứng âm thanh.
- **Cho phép bỏ qua sau lần xem đầu tiên.** Thông tin thiết yếu của nhiệm vụ phải được lặp lại qua nhật ký hoặc hội thoại.
- Mọi phim có `{player_name}` hoặc `{pet_name}` phải hiển thị đúng tên người chơi đặt.

#### 8.2 Danh sách phim

| ID | Tên | Bản đồ | Kích hoạt | Loại |
|---|---|---|---|---|
| CS01 | Khởi đầu hành trình | Mở đầu → Wano | Người chơi rời xe đi lấy nước | Thường |
| CS02 | Quá khứ của Lãnh chúa Orochi | Wano | Đặt đủ cuộn giấy lên bàn thờ đền cổ | Hé lộ |
| CS03 | Ánh sáng trong ngôi đền | Wano | Chuẩn bị rời Wano | Thường |
| CS04 | Ký ức của Yeti | Núi Tuyết | An Nhiên dùng viên đá giúp Yeti bình tĩnh | Hé lộ |
| CS05 | Một gia đình mới | Núi Tuyết | Bộ lạc đón Yeti, An Nhiên trao viên đá | Thường |
| CS06 | Bài hát cuối cùng của mẹ | Biển Bão | Phát lại âm thanh trong hang san hô | Thường |
| CS07 | Sự hồi sinh của đại dương | Biển Bão | Leviathan được thanh tẩy | Thường |
| CS08 | Người canh giữ cánh cổng | Dung Nham | Thắp lại đủ các lò lửa cổ quanh pháo đài | Hé lộ |
| CS09 | Lời thề cuối cùng của Balor | Dung Nham | Balor mở cánh cổng sau boss | Thường |
| CS10 | Ký ức của Địa Đàng | Vườn Địa Đàng | Tìm các tranh cổ về Mộc Miên | Hé lộ |
| CS11 | Điều ước bị hiểu sai | Vườn Địa Đàng | Bóng Rỗng xuất hiện | Hé lộ |
| CS12 | Lời nhắn cuối của mẹ | Vườn Địa Đàng | Trả viên đá cho An Nhiên trong mê cung | Thường |
| CS13 | Người đã canh xe | Vườn Địa Đàng | Vào căn phòng sâu nhất của mê cung | Hé lộ |
| CS14 | Cuộc hội ngộ của hai người bạn đầu tiên | Vườn Địa Đàng | Kích hoạt các phong ấn, Mầm tiến đến Mộc Miên | Hé lộ (twist lớn) |
| CS15 | Lõi của Mầm | Vườn Địa Đàng | Đặt 4 cổ vật trước Mộc Miên | Kết (dài hơn) |
| CS16 | Cuộc hội ngộ cuối cùng | Vườn Địa Đàng | Sau phần hồi sinh 5 bản đồ | Kết (dài hơn) |
| CS_EX01 | Lời hứa dưới gốc cây (bí mật) | — | Easter egg E4 (mục 9) | Thường |

#### 8.3 Nội dung từng phim
- **CS01 – Khởi đầu hành trình:** từ xa, người chơi nghe một tiếng sủa dồn dập. Rễ đen trồi lên từ lòng đất, lật đổ xe hàng; sinh vật có rễ đen lao ra; đoàn xe tan tác. Người Lữ Hành chạy về, bị một nhánh rễ quật ngã, ngất đi. Khung hình cuối trước khi tối đen: một vệt khăn đỏ thấp thoáng cạnh xe hàng (không cho thấy con chó rõ ràng). Nhân vật tỉnh lại; camera hướng về phía ngôi đền cổ, nơi một ánh sáng xanh nhỏ phát ra từ đống đổ nát.
- **CS02 – Quá khứ của Lãnh chúa Orochi:** Orochi từng là người bình thường, có vợ và con gái Hana. Sau một thảm họa, gia đình biến mất. Hắn tuyệt vọng tìm cách gặp lại người thân, bị hạt giống đen dụ bằng lời hứa sẽ gặp lại Hana, dần bị điều khiển, tàn bạo, sẵn sàng hy sinh dân làng.
- **CS03 – Ánh sáng trong ngôi đền:** Mầm phát sáng lần đầu, tạo hình ảnh mờ của một cô bé vui đùa dưới gốc cây cổ đại. Hình ảnh biến mất nhanh trước khi Người Lữ Hành kịp hiểu.
- **CS04 – Ký ức của Yeti:** hồi tưởng thời Yeti được dân yêu quý: chơi với trẻ nhỏ, vận chuyển thực phẩm, bảo vệ bộ lạc trong bão tuyết. Cảnh cuối: Yeti đứng một mình giữa tuyết trắng nhìn ánh lửa ngôi làng xa dần khi bị đuổi đi.
- **CS05 – Một gia đình mới:** An Nhiên nói trước đây cô nghĩ mình không còn gia đình, nhưng Bông giúp cô hiểu gia đình không chỉ là huyết thống mà là những người sẵn sàng ở bên mình lúc khó khăn. Yeti cúi xuống cho cô ôm; Mầm lại gần, phát ánh sáng ấm áp.
- **CS06 – Bài hát cuối cùng của mẹ:** Lam nhận ra bài hát mẹ hay hát khi nó sợ; bơi quanh hang tuyệt vọng tìm mẹ, rồi hiểu đó chỉ là ký ức còn lưu lại. Giai điệu là Bài Ru Địa Đàng, đúng bản nhạc menu chính.
- **CS07 – Sự hồi sinh của đại dương:** Leviathan ngẩng nhìn mặt nước, bão tan, ánh mặt trời lần đầu chiếu xuống đại dương. Lam cất tiếng hát; bài hát của mẹ hòa cùng tiếng đàn cá voi. Lam đã trưởng thành về tinh thần, sẵn sàng tìm gia đình mới.
- **CS08 – Người canh giữ cánh cổng:** Balor trong hình dạng ban đầu, đứng cùng đồng đội giữa khu vườn xanh tươi. Thảm họa xảy ra, đồng đội bị rễ hấp thụ, Balor buộc phải tự tay đóng cổng để ngăn lan rộng, rồi ở lại một mình trong pháo đài chờ người có thể thay mình.
- **CS09 – Lời thề cuối cùng của Balor:** Balor đứng giữa biển lửa nhìn cánh cổng đang mở, nói cuối cùng đã có người tiếp tục công việc hắn canh giữ hàng nghìn năm. Hình bóng tan biến, chỉ còn Tâm Hỏa sáng trong tay nhân vật.
- **CS10 – Ký ức của Địa Đàng:** Mẫu Thụ còn xanh tươi; Mộc Miên sống dưới tán cây, lắng nghe muôn thú, chăm sinh vật bị thương, ngân nga Bài Ru Địa Đàng. Bên cạnh cô có một mầm cây nhỏ (không gọi tên, không quay cận). Thảm họa khiến bạn bè cô biến mất; cô ôm thân cây ước không ai phải rời xa mình nữa; Mẫu Thụ bắt đầu giữ lại ký ức, linh hồn, sinh mệnh trong những chiếc đèn.
- **CS11 – Điều ước bị hiểu sai:** Mộc Miên đã chờ những người bạn đã mất hàng nghìn năm mà không biết thời gian trôi bao lâu, chỉ muốn tất cả mãi bên nhau. Trong ký ức, một giọng nói nhỏ từng nói với cô rằng mọi sinh vật cần được tự do lớn lên và có con đường riêng, nhưng khi ấy cô không hiểu. Phim kết thúc → trận cuối bắt đầu.
- **CS12 – Lời nhắn cuối của mẹ:** An Nhiên thấy hình bóng mẹ trong ánh sáng; mẹ mỉm cười bảo con hãy sống cuộc đời con mong muốn. Hình bóng mẹ tan dần, viên đá vẫn còn sáng.
- **CS13 – Người đã canh xe:** tua lại đêm tấn công từ góc nhìn của `{pet_name}`. Nó ngồi cạnh xe, nhìn theo hướng người chơi vừa đi. Rễ đen trồi lên; người trong đoàn bỏ chạy; Ông Tám gọi nó chạy theo. Nó nhìn về con đường, rồi nhìn xe hàng, và không đi. Nó sủa đến khi rễ phủ kín. Không cho thấy cảnh chết; khung hình cuối là chiếc khăn đỏ mắc lại trên càng xe. Âm thanh tắt hẳn ba giây trước khi trở lại mê cung.
- **CS14 – Cuộc hội ngộ của hai người bạn đầu tiên:** Mộc Miên nhận ra Mầm, sinh vật cô tưởng đã mất mãi mãi; ôm Mầm và khóc. Mầm lần đầu nói được: gọi tên Mộc Miên, nhắc lời hứa xưa rằng cả hai sẽ cùng lớn lên, thay lá, thay đổi và khám phá những vùng đất mới, rồi làm cú Đập Tay Lá với cô. Người chơi lúc này hiểu cử chỉ Mầm làm với mình suốt hành trình đến từ đâu. Mầm nói yêu thương một người không có nghĩa là phải giữ người đó mãi bên mình. Mộc Miên hiểu cô giữ mọi người lại vì quá sợ chia ly, và chính điều đó tước đi quyền được sống của họ.
- **CS15 – Lõi của Mầm** (phim cảm xúc quan trọng nhất game): Mầm giải thích nó là phần thuần khiết cuối cùng của Mẫu Thụ; muốn cây lành lại, nó phải trả lõi về, và sẽ trở lại thành một hạt giống. Mộc Miên lần này không níu giữ: cô gật đầu dù nước mắt rơi. Mầm quay sang người chơi, giơ lá chờ cú đập tay cuối (gameplay, xem 7.3). Mầm đi vào thân cây; nước mắt Mộc Miên rơi xuống rễ; hàng nghìn đèn ký ức bay lên; Mộc Miên nói lần này cô sẽ không giữ họ lại nữa. Hạt giống đen tan biến, Mẫu Thụ trở lại nguyên thủy. Cuối phim: một hạt giống nhỏ trong lòng bàn tay Mộc Miên.
- **CS16 – Cuộc hội ngộ cuối cùng:** một mùa xuân sau. Người Lữ Hành đứng một mình dưới gốc Mẫu Thụ đã hồi sinh. Từng người bạn xuất hiện: Kurenai và Cửu Hồng Vệ mang cờ Wano; An Nhiên dẫn Bông và các loài động vật từng được giúp; Lam hiện giữa hồ trong hình dáng cá voi khổng lồ; một đốm lửa từ Tâm Hỏa tạo hình Balor trong khoảnh khắc; những người sống sót của đoàn xe (nếu đã tìm thấy). Mộc Miên đứng bên gốc cây. Không cần nhiều lời: ánh mắt, nụ cười, cúi đầu, những cái ôm. Camera lùi xa cho thấy 5 vùng đất nối với nhau bằng những con đường ánh sáng, các căn cứ người chơi xây vẫn tồn tại và phát triển. Tiếp theo là thao tác đập tay cuối cùng (mục 7.3), câu nói của Mộc Miên và dòng chữ cuối.
- **CS_EX01 – Lời hứa dưới gốc cây (bí mật):** Mộc Miên thuở nhỏ đào đất, trồng một hạt giống, tưới nước bằng hai bàn tay. Mầm vừa nhú lên, cô chìa tay ra và chiếc lá đầu tiên của Mầm chạm vào tay cô: cú Đập Tay Lá đầu tiên trong lịch sử. Cô thì thầm: "Mình sẽ cùng lớn lên nhé."

### 9. Easter egg và bí mật ẩn
Không có Easter egg nào được chặn cốt truyện chính. Không gợi ý trực tiếp trong UI.

| id | Easter egg | Cách kích hoạt | Kết quả |
|---|---|---|---|
| E1 | Tranh vẽ của Hana | Nhận trong cốt truyện Wano | Tranh vẽ cô bé, cây khổng lồ và một mầm cây phát sáng. Chỉ hiểu được ý nghĩa sau khi phá đảo. |
| E2 | Đầu rắn dịu lại | Đánh Orochi khi có tranh của Hana trong túi đồ | Một trong tám đầu rắn ngừng tấn công vài giây, nhìn về phía người chơi. |
| E3 | Bài Ru Địa Đàng | Có sẵn | Nhạc menu chính là bài hát của mẹ Lam và của Mộc Miên. Sau khi phá đảo có thêm giọng hát bè của Mầm. |
| E4 | Năm chỗ ngồi ngắm cảnh | Mỗi bản đồ có một chỗ ngồi ngắm cảnh ẩn; ngồi đó cùng Mầm 30 giây | Nhận một mảnh ký ức. Đủ 5 mảnh → mở phim bí mật `CS_EX01`. |
| E5 | Sói con của Fenrir | Hậu game, quay lại hang Fenrir ở Núi Tuyết | Một con sói con lông trắng; kết bạn được, đi theo người chơi trên Núi Tuyết. |
| E6 | Thanh kiếm "Lời Thề" | Hậu game, rèn ở lò của Balor bằng Tâm Hỏa | Vũ khí huyền thoại; lưỡi kiếm khắc tên các đồng đội của Balor. |
| E7 | Rạn san hô cá voi | Hậu game, lặn đến chỗ xác cá voi mẹ ở Biển Bão | Bộ xương đã thành rạn san hô đầy cá nhỏ; Lam đôi khi bơi đến đây. |
| E8 | Đài tưởng niệm đoàn xe | Hậu game, ở chỗ xe hàng bị phá tại Wano | Mở công trình "Đài tưởng niệm". Nếu đã tìm thấy Bé Còi, cậu đặt khúc xương để dành lên đó. |
| E9 | Không thoát được bằng cách tải lại | Thoát game trong Khu Vườn Vĩnh Cửu rồi vào lại | Mộc Miên: "Bạn cũng muốn quay lại à? Mình hiểu mà." |
| E10 | Tên trùng | Đặt tên chó là "Mầm" | Lần đầu gặp Mầm, nó nghiêng đầu bối rối mỗi khi người chơi gọi con chó. |
| E11 | Menu chính sau khi phá đảo | Phá đảo | Đèn ký ức thỉnh thoảng trôi qua nền menu, có bóng một con chó vẫy đuôi. |

### 10. Hậu game
- Sau cốt truyện chính, người chơi quay lại được cả 5 bản đồ: làm nhiệm vụ phụ, tìm khu bí mật, thu thập tài nguyên hiếm, phát triển căn cứ, chế tạo trang bị mạnh hơn, khám phá những câu chuyện chưa có lời giải.
- Căn cứ và cộng đồng vẫn tồn tại; đồng minh tiếp tục phát triển; bạn cũ giao nhiệm vụ mới.
- Ở Vườn Địa Đàng, mầm cây mới dưới gốc Mẫu Thụ lớn dần qua mỗi lần người chơi ghé thăm và chăm sóc. Nó luôn đáp lại cú "Đập tay".
- Lựa chọn phụ trong quá trình chơi quyết định quy mô lực lượng hỗ trợ, đối thoại, một số cảnh phim, công trình mở khóa cuối game và danh sách tên trong credits.
- Không cần hoàn thành mọi nhiệm vụ phụ để xem đoạn kết chính; người giúp cộng đồng nhiều sẽ thấy cuộc hội ngộ đông đủ và đặc biệt hơn.
- Có thể bổ sung: thành tựu, bộ sưu tập ký ức, nhật ký hành trình, trang bị huyền thoại, khu vực ẩn chỉ mở sau khi hoàn thành game.

### 11. Điểm chưa chốt
Cốt truyện đã chốt. Agent dùng giá trị tạm hợp lý cho các mục dưới đây, đặt trong config và ghi `TODO`.

**Gameplay:**
- Đồng minh trong trận cuối: làm theo kịch bản (sự kiện cố định), không cần AI chiến đấu đầy đủ.
- Chi tiết đòn đánh và thông số từng boss (cơ chế chính đã chốt ở bảng 1.3).
- Thời lượng chu kỳ bão tuyết, chu kỳ phun trào, tốc độ tuyết lấp dấu vết.
- Số đền thờ cần phá ở trận Orochi theo độ khó; số lò lửa cổ ở Dung Nham.
- Danh sách sinh vật thuần hóa được và công dụng.
- Tài nguyên đặc trưng của Vườn Địa Đàng.
- Hệ thống chăm sóc Mầm: tài nguyên nào, tác dụng gì, có bắt buộc để mở năng lực mới không.
- Cơ chế và tần suất sự kiện quái tấn công căn cứ.
- Cách NPC tự sản xuất/nghiên cứu ở căn cứ và chi phí vận chuyển giữa các căn cứ.
- Có mở khóa chiêu theo tiến trình hay đủ 3 chiêu từ đầu; có cho đổi trường phái giữa game không.
- Số vòng lặp trong Khu Vườn Vĩnh Cửu (gợi ý 5) và độ dài mỗi vòng.
- Có lồng tiếng hay chỉ phụ đề.
- Chiêu "Phán Quyết Thiên Đường" (cánh ánh sáng) cần một lý do hợp với hình tượng người bình thường, ví dụ kỹ thuật học từ di tích hiệp sĩ cổ.

**Chỉ số chiến đấu:**
- Tỷ lệ sát thương chuẩn của kiếm; sát thương chảy máu của song đao; mức tăng sát thương khi phá giáp của thương; % hút máu của lưỡi hái; hệ số chí mạng mũi thứ 3 của cung; mức tăng tốc bắn của nỏ.
- Mức buff khi dùng vũ khí sở trường.
- % máu tối đa cộng vào đòn đánh của Thánh Giáp; tốc độ tích thanh Thánh Nộ.
- Tầm, sát thương và thời lượng cụ thể của từng chiêu; mọi thời gian hồi chiêu ở trên chỉ là gợi ý.
- Mở khóa chiêu theo tiến trình (ví dụ chiêu 1 từ đầu, chiêu 2 và chiêu 3 mở dần) hay có đủ 3 chiêu ngay khi chọn trường phái.
- Có cho đổi trường phái giữa game hay không.

### 12. Lộ trình triển khai gợi ý
1. Lưu trữ và dọn bỏ thiết kế cũ của bản thử nghiệm (mục 0.1).
2. Nền tảng: điều khiển Người Lữ Hành, tạo nhân vật (gồm đặt tên chó), chỉ số sinh tồn, thu thập, kho đồ, chế tạo, độ bền.
3. Chiến đấu: 1 trường phái + toàn bộ vũ khí; sau đó thêm 3 trường phái còn lại và nhánh tăng cường.
4. Phần mở đầu với `{pet_name}` + bản đồ 1 hoàn chỉnh (Wano): xây dựng, Mầm giai đoạn 1 và cử chỉ Đập Tay, nhiệm vụ, boss Orochi, CS01–CS03 dạng placeholder.
5. Hệ thống căn cứ bền vững, đài tín hiệu, ký ức và manh mối, thanh Tha Hóa cho boss.
6. Bản đồ 2 → 5 theo thứ tự, mỗi bản đồ thêm cơ chế sinh tồn riêng.
7. Trận chiến cuối, mê cung ký ức, kết thúc giả, kết thật, credits riêng theo người chơi, phim ngắn thật, Easter egg, hậu game.

### 13. Định hướng hình ảnh và giao diện
Mọi scene, UI và asset mới phải theo mục này. Không dùng phong cách mặc định của Unity, của template hay của dự án cũ.

#### 13.1 Phong cách tổng thể: 3D chân thực, ánh sáng điện ảnh
- **3D chân thực (realistic).** Dùng Unity HDRP; nếu máy mục tiêu không giữ được 60 FPS thì dùng URP với thiết lập chất lượng cao. Vật liệu PBR, ánh sáng toàn cục (GI), sương thể tích (volumetric fog), hậu kỳ: chỉnh màu theo từng bản đồ, bloom nhẹ, vignette nhẹ, film grain rất nhẹ, độ sâu trường ảnh (DOF) trong cutscene.
- **Cấm tuyệt đối:** hoạt hình, anime, cel-shading, low-poly, viền đen quanh vật thể, nhân vật dạng khối, đầu to mắt to, màu sặc sỡ kiểu đồ chơi.
- **Nhân vật người:** tỉ lệ người thật, mô hình chi tiết (da, tóc, vải có nếp); animation Mixamo đã retarget và chỉnh lại cho tự nhiên.
- **Mầm:** sinh vật nhỏ phát quang sinh học trông như thật: lá mọng nước, lõi sáng xuyên qua lớp vỏ (subsurface scattering), chuyển động như động vật nhỏ. Không phải linh vật hoạt hình.
- **`{pet_name}`:** chó thật, lông đen xù, già, một tai cụp, khăn quàng đỏ.
- **Môi trường:** địa hình, cây cối, nước, tuyết, dung nham đều theo hướng chân thực; ưu tiên asset quét 3D (photogrammetry) hoặc asset PBR chất lượng cao.
- Góc nhìn: camera góc thứ ba sau lưng nhân vật.

#### 13.2 Chỉnh màu theo bản đồ

| Bản đồ | Màu chủ đạo | Ánh sáng |
|---|---|---|
| Phần mở đầu | Vàng hoàng hôn, nâu gỗ, đỏ khăn quàng | Hoàng hôn ấm, nắng xiên thấp |
| Rừng Wano | Hồng anh đào, đỏ son, nâu gỗ, xanh tre | Chiều tối ấm xen sương xanh tím, đèn lồng giấy cam |
| Núi Tuyết | Trắng xanh lạnh; điểm nhấn cam của lửa | Ánh sáng tán xạ lạnh, trời xám chì |
| Biển Bão | Xanh lam đậm, xám bão; vàng nắng sau bão | Sét trắng lạnh; dưới nước có tia nắng xuyên xuống |
| Dung Nham | Đen obsidian, đỏ cam, ánh vàng | Gần như tối, ánh sáng chỉ từ dung nham |
| Vườn Địa Đàng | Xanh ngọc phát quang, trắng sữa, tím nhạt | Ánh sáng sinh học, sương trắng sữa |
| Rễ đen / tha hóa (mọi nơi) | Đen tím với gân đỏ thẫm | Hút sáng, gân đỏ phát sáng yếu |

#### 13.3 Giao diện (UI): điện ảnh tối giản
- **Kiểu chữ:** Noto Serif (chữ có chân, nét mảnh) cho tiêu đề và tên; Be Vietnam Pro nét mảnh cho chữ giao diện. Nhãn nhỏ viết IN HOA, giãn chữ rộng.
- **Khung:** nền đen trong mờ 55–70%, viền 1px màu trắng ngà độ mờ 15–30%, góc vuông hoặc bo rất nhẹ (tối đa 2px). Không đổ bóng to, không bo tròn lớn.
- **Màu nhấn:** vàng đồng `#D6B47A` cho mục đang chọn và nút chính; xanh Mầm `#A6F0D0` chỉ dùng cho những gì liên quan đến Mầm. Chữ chính màu trắng ngà `#EDE6DA`.
- **Thanh trạng thái** mảnh 2–4px, không viền, không bo tròn. Biểu tượng nét mảnh đơn sắc.
- **HUD tối giản:** la bàn mảnh ở trên giữa; nhiệm vụ ở góc trên phải; máu, thể lực, đói, khát ở góc dưới trái; vũ khí, độ bền và 3 chiêu ở góc dưới phải; tự mờ đi khi không cần. Chữ trên cảnh 3D có bóng đổ nhẹ để dễ đọc.
- **Thanh Tha Hóa** của boss: phần tha hóa màu đen tím có gân đỏ, phần đã thanh tẩy màu trắng sáng phát quang, ranh giới là một vạch sáng.
- **Menu chính:** cảnh 3D thật (đồng cỏ cắm trại của đoàn xe lúc hoàng hôn) chiếm toàn màn hình; menu chữ nằm bên trái trên dải tối mờ dần; nhạc Bài Ru Địa Đàng. Menu thay đổi theo tiến trình (Easter egg E11).
- **Màn hình phụ** (túi đồ, chế tạo, bản đồ, ký ức, nhật ký): lớp phủ tối lên cảnh game đang làm mờ, các tab chữ in hoa ở trên.
- **Cấm:** khối tròn, nút bo tròn to, màu sặc sỡ, icon hoạt hình, khung kiểu game mobile, gradient bóng bẩy, neon, UI mặc định của Unity, font mặc định.

#### 13.4 Phông chữ tiếng Việt
- Mọi font phải hiển thị đúng tiếng Việt có dấu. Font asset của TextMeshPro phải chứa đủ ký tự tiếng Việt.
- Kiểm tra bằng chuỗi: "Người Lữ Hành – Đập tay – Mẫu Thụ – Bóng Rỗng – Vườn Địa Đàng – Ở lại – Buông tay". Không được có ô vuông hay dấu bị lệch.

#### 13.5 Ảnh mẫu tham chiếu
- Ảnh mẫu giao diện và bảng màu từng bản đồ nằm trong `Docs/ui_reference/` (menu chính, tạo nhân vật, HUD, túi đồ, trận boss, 5 bản đồ).
- Làm đúng bố cục, kiểu chữ, cỡ chữ, màu, độ dày viền, khoảng cách như ảnh mẫu. Phần nền trong ảnh mẫu là khung chờ ảnh 3D; trong game thay bằng cảnh 3D thật.
- Ảnh concept bản đồ (nếu có) nằm trong `Docs/concept_art/`; dựng môi trường theo đúng không khí, ánh sáng và màu của ảnh concept.

#### 13.6 Hiệu năng
- Mục tiêu mặc định: 60 FPS ở 1080p trên PC tầm trung (chốt lại khi có nền tảng chính thức). Có các mức chất lượng Thấp / Vừa / Cao / Rất cao.
- Texture: giới hạn kích thước theo vai trò, bật nén, bật mipmap cho vật thể 3D. Model: tắt Read/Write nếu không cần, có LOD cho vật thể lớn. Animation: bật nén. Âm thanh: nhạc dài dùng streaming.
- Không để asset không dùng trong dự án.


#### 13.7 Ngoại hình nhân vật, boss và quái
Mọi mô hình 3D phải theo mô tả dưới đây (phong cách chân thực, mục 13.1). Nếu có ảnh concept cùng tên trong `Docs/concept_art/` (Phần 4) thì ảnh là chuẩn.

**Nhân vật chính và bạn đồng hành**

| id | Nhân vật | Ngoại hình | Ảnh concept |
|---|---|---|---|
| `player` | Người Lữ Hành | 20–30 tuổi, người khuân vác. Áo vải thô màu nâu đất nhiều lớp, khăn quấn cổ, găng tay da sờn, gùi đeo lưng, ủng da cũ. Thân hình rắn chắc tự nhiên, không cơ bắp phóng đại. Trang phục đổi theo đồ chế tạo: áo lông (Núi Tuyết), đồ lặn thô (Biển Bão), giáp chịu nhiệt (Dung Nham). Mặt, tóc, màu da, giới tính do người chơi chọn. | `char_nguoi_lu_hanh.png` |
| `companion_mam` | Mầm | Cỡ lòng bàn tay. Thân như hạt giống mọng nước màu xanh ngọc nhạt, trong mờ; hai lá trên đầu cử động như tai; bốn chân nhỏ như rễ; mắt đen nhỏ tò mò; lõi sáng xanh nhạt đập như nhịp tim. Thay đổi theo bản đồ: Wano lá non nhỏ; Núi Tuyết có lớp lông tơ trắng; Biển Bão có vây lá mỏng; Dung Nham vỏ cứng ánh đồng; Vườn Địa Đàng lá lớn, sáng mạnh, nở một bông hoa nhỏ trên đầu. | `mam.png` |
| `pet_companion` | `{pet_name}` (Mực) | Chó lai cỡ vừa, lông đen xù, mõm đã bạc vì già, một tai cụp, mắt nâu hiền, khăn quàng đỏ bằng vải thô. Bản "mồi nhử" ở Vườn Địa Đàng: giống hệt nhưng không có khăn, ánh mắt trống rỗng, cử động lặp lại. Linh hồn ở mê cung: thân trong suốt ánh vàng ấm. | `char_muc.png` |

**Đồng minh và nhân vật cốt truyện**

| id | Nhân vật | Ngoại hình | Ảnh concept |
|---|---|---|---|
| `ally_cuu_hong_ve` | Kurenai | Nữ khoảng 30 tuổi, đội trưởng. Giáp lá kiểu Nhật cổ màu đỏ thẫm đã sờn, tóc đen buộc cao, sẹo dài trên má trái, kiếm dài, ánh mắt cứng rắn. Khi bị giam: áo rách, tay bị xích. Trận cuối: giáp mới đỏ sáng hơn, huy hiệu hoa anh đào. | `char_kurenai.png` |
| `ally_cuu_hong_ve` | Cửu Hồng Vệ | Chín chiến binh áo giáp đỏ thẫm, mặt nạ che nửa mặt màu đen, mỗi người một vũ khí (thương, cung, song đao, kiếm, nỏ...). | `char_cuu_hong_ve.png` |
| `ally_an_nhien` | An Nhiên | Bé gái khoảng 10 tuổi. Áo lông thú du mục nhiều lớp, mũ lông che tai, má đỏ vì lạnh, tóc đen tết hai bên. Đeo viên đá giao tiếp (đá xanh lam trong, phát sáng nhẹ, xâu dây da) trên cổ. Trận cuối: khoảng 16 tuổi, tự tin, cầm gậy gỗ khắc hoa văn bộ lạc. | `char_an_nhien.png` |
| `ally_yeti` | Yeti "Bông" | Cao khoảng 4 m, lông trắng ngà dày dính băng, mặt như vượn già hiền lành, mắt xanh nhạt buồn, bàn tay rất lớn. Lúc gặp: gầy, lông bết bẩn. Sau trận Fenrir: lông sạch. Trận cuối: mặc giáp băng tinh trong suốt xanh nhạt buộc dây da. | `char_yeti_bong.png` |
| `ally_lam` | Lam | Cá voi lưng gù con dài khoảng 5 m, da xám xanh, có vết sẹo cào trên lưng. Trưởng thành: dài khoảng 15 m, vết sẹo vẫn còn để nhận ra. Cá voi mẹ: lớn hơn nhiều, có hà bám. | `char_lam.png` |
| `npc_moc_mien` | Mộc Miên | Bé gái trông khoảng 8–9 tuổi, tóc đen dài tới lưng cài một bông hoa mộc miên đỏ, váy trắng ngà dệt từ sợi cây, chân trần, làn da hơi trong như sương, mắt to đen buồn. Quanh cô luôn có vài chiếc đèn ký ức. | `char_moc_mien.png` |
| `ally_balor` | Balor (dạng nguyên bản) | Chiến binh cao lớn, giáp đồng, áo choàng đỏ, râu dày, nét mặt nghiêm nghị. Dùng trong `CS08` và hình bóng từ Tâm Hỏa (khi đó cơ thể làm bằng lửa vàng mờ). | `char_balor_nguyen_ban.png` |
| `npc_hana` | Hana | Bé gái khoảng 6 tuổi, kimono vải hoa đơn giản, tóc ngắn ngang vai. Chỉ xuất hiện trong ký ức và đèn. | — |
| — | Mẹ An Nhiên | Phụ nữ khoảng 35 tuổi, áo choàng người chăm vườn màu xanh rêu, gương mặt hiền, giống An Nhiên. | — |
| `ally_convoy` | Đoàn xe Xuân Lai | Cô Lụa: phụ nữ trung niên đẫy đà, tạp dề, khăn trùm đầu. Anh Đá: đàn ông vạm vỡ, tạp dề da thợ rèn, râu quai nón. Bé Còi: cậu bé khoảng 12 tuổi gầy, áo rộng thùng thình. Ông Tám La Bàn: ông già gầy, râu bạc, nón rộng vành, la bàn đồng đeo cổ. | `char_doan_xe.png` |

**Boss**

| id | Boss | Ngoại hình | Ảnh concept |
|---|---|---|---|
| `boss_orochi` | Orochi (dạng người) | Lãnh chúa khoảng 45 tuổi, giáp đen sơn mài, mắt thâm quầng mệt mỏi, rễ đen nhỏ lộ ra ở cổ tay. Đeo ở thắt lưng một con búp bê vải nhỏ của con gái. | `boss_orochi_nguoi.png` |
| `boss_orochi` | Bát Kỳ Xà Orochi | Rắn khổng lồ tám đầu, vảy đen ánh đỏ. Mỗi cổ nối với một rễ đen chạy xuống đất về phía một đền thờ (cơ chế mục 5.1). Giữa ngực là hạt giống đen phát sáng đỏ. Một đầu có ánh mắt khác hẳn (đầu dịu lại ở Easter egg E2). | `boss_orochi.png` |
| `boss_fenrir` | Sói Băng Fenrir | Sói khổng lồ cao khoảng 8 m, lông trắng phủ sương giá, rễ đen tím gân đỏ mọc ra từ lưng và vai như ký sinh, mắt xanh băng đầy đau đớn chứ không giận dữ. Khi Tha Hóa giảm, rễ héo dần, lông sạch dần. | `boss_fenrir.png` |
| `boss_leviathan` | Hải Thần Leviathan | Sinh vật biển cổ đại dài khổng lồ, nửa rắn biển nửa cá voi, vảy xanh đen như đá, vây rộng như cánh. Rễ đen bám dọc thân, các điểm neo phát sáng đỏ (mục tiêu cần phá). Khi được giải thoát: vảy ánh xanh ngọc. | `boss_leviathan.png` |
| `boss_balor` | Hỏa Ngục Vương Balor (dạng tha hóa) | Cao khoảng 6 m, thân như đá obsidian nứt, dung nham chảy trong các khe nứt, sừng cong, cầm búa rèn khổng lồ. Rễ đen gân đỏ quấn quanh ngực và lưng, cắm sâu vào lò rèn phía sau. | `boss_balor.png` |
| `boss_hollow_shade` | Bóng Rỗng | Thực thể hình người cao gầy làm từ bóng tối và rễ đen đan vào nhau, giữa ngực là một lỗ rỗng xuyên qua, mặt không có nét, chỉ có hai đốm sáng. Giọng nói giống Mộc Miên. | `boss_bong_rong.png` |
| `mother_tree` | Mẫu Thụ tha hóa (trận cuối, giai đoạn 2) | Cây khổng lồ nửa cây nửa quỷ, thân nứt lộ gân đỏ, rễ cử động như xúc tu, tán lá đen tím rơi tro, một khuôn mặt mờ hiện trên thân. | `boss_mau_thu.png` |
| `mother_tree` | Mẫu Thụ thuần khiết (kết thúc) | Cây cổ thụ khổng lồ, lá xanh ngọc phát quang, rễ trắng bạc, hoa nhỏ li ti. | — |

**Quái thường**
- **Sinh vật rễ đen (mọi bản đồ):** dạng thú bốn chân hoặc dạng người, cơ thể là rễ cây đen đan lại, có gân đỏ, không có mắt.
- **Tay sai Orochi (Wano):** lính thường, giáp tre sơn đen, mũ nón, cầm đèn lồng khi tuần tra.
- **Sói con của Fenrir (Núi Tuyết):** sói xám lông băng, có rễ đen nhỏ trên lưng.
- **Quái biển (Biển Bão):** cá lớn răng nhọn và cua giáp, có rễ đen bám.
- **Quỷ dung nham (Dung Nham):** sinh vật cỡ người bằng đá đen, khe nứt có dung nham.
- **Sinh vật biến dị (Vườn Địa Đàng):** thú đẹp nhưng bị méo mó, hoa thôi miên, dây leo ăn thịt, cây biết di chuyển.
- Ảnh concept chung: `quai_thuong.png`.

---

# PHẦN 4 – ẢNH THAM CHIẾU

## 4.1 Vị trí và tên ảnh
Ảnh tham chiếu nằm trong thư mục `Docs/` ở gốc dự án, **không** để trong `Assets/` (để Unity không import, không gây nặng dự án).

```
<thư mục gốc dự án>/
  CLAUDE.md
  Assets/
  Packages/
  ProjectSettings/
  Docs/
    ui_reference/      (ảnh mẫu giao diện xuất từ bản thiết kế)
    concept_art/       (ảnh concept 3D chân thực)
```

**`Docs/ui_reference/`** – mẫu bố cục giao diện. Làm đúng bố cục, kiểu chữ, cỡ chữ, màu, độ dày viền, khoảng cách. Phần nền trong ảnh là khung chờ ảnh 3D (hoặc đã được thay bằng ảnh concept); trong game thay bằng cảnh 3D thật.

| Tên file | Màn hình |
|---|---|
| `Menu chính.png` | Menu chính |
| `Tạo nhân vật.png` | Tạo nhân vật và chọn trường phái |
| `HUD trong game – Wano.png` | HUD khi chơi (Rừng Wano) |
| `Nhật ký – Túi đồ và chế tạo.png` | Túi đồ, sửa chữa, các tab nhật ký |
| `Trận boss – Thanh Tha Hóa.png` | HUD trận boss với thanh Tha Hóa |
| `Bản đồ 1 – Rừng Wano.png` | Bảng màu và ánh sáng Rừng Wano |
| `Bản đồ 2 – Núi Tuyết.png` | Bảng màu và ánh sáng Núi Tuyết |
| `Bản đồ 3 – Biển Bão.png` | Bảng màu và ánh sáng Biển Bão |
| `Bản đồ 4 – Địa Ngục Dung Nham.png` | Bảng màu và ánh sáng Dung Nham |
| `Bản đồ 5 – Vườn Địa Đàng.png` | Bảng màu và ánh sáng Vườn Địa Đàng |

- Trong các ảnh này, phần nền phía sau giao diện chỉ là màu tạm (khung chờ ảnh 3D), không phải hình ảnh cần làm theo. Chỉ làm theo phần giao diện, chữ, bảng màu và mô tả ánh sáng.

**`Docs/concept_art/`** (không bắt buộc, có thể trống) – ảnh 3D chân thực tạo bằng công cụ tạo ảnh, cho không khí, ánh sáng, chất liệu của môi trường và nhân vật. Có ảnh nào thì dựng cảnh theo đúng ảnh đó; thiếu thì làm theo GDD mục 13.

| Tên file | Dùng cho |
|---|---|
| `menu_chinh.png` | Cảnh 3D của menu chính và phần mở đầu |
| `map01_wano.png` | Môi trường Rừng Wano |
| `map02_nui_tuyet.png` | Môi trường Núi Tuyết |
| `map03_bien_bao.png` | Môi trường Biển Bão |
| `map04_dung_nham.png` | Môi trường Dung Nham |
| `map05_vuon_dia_dang.png` | Môi trường Vườn Địa Đàng |
| `char_nguoi_lu_hanh.png` | Người Lữ Hành |
| `mam.png` | Mầm |
| `char_muc.png` | Chú chó Mực |
| `char_kurenai.png` | Kurenai |
| `char_cuu_hong_ve.png` | Cửu Hồng Vệ |
| `char_an_nhien.png` | An Nhiên |
| `char_yeti_bong.png` | Yeti "Bông" |
| `char_lam.png` | Lam |
| `char_moc_mien.png` | Mộc Miên |
| `char_balor_nguyen_ban.png` | Balor dạng nguyên bản |
| `char_doan_xe.png` | Bốn người của đoàn xe Xuân Lai |
| `boss_orochi_nguoi.png` | Orochi dạng người |
| `boss_orochi.png` | Bát Kỳ Xà Orochi |
| `boss_fenrir.png` | Sói Băng Fenrir |
| `boss_leviathan.png` | Hải Thần Leviathan |
| `boss_balor.png` | Balor dạng tha hóa |
| `boss_bong_rong.png` | Bóng Rỗng |
| `boss_mau_thu.png` | Mẫu Thụ tha hóa |
| `quai_thuong.png` | Các loại quái thường |

- Mô tả chữ đầy đủ của từng nhân vật, boss và quái: GDD mục 13.7.

## 4.2 Quy tắc dùng ảnh
- Ảnh tham chiếu là chuẩn phải đạt. Khi tự chụp màn hình game ở Giai đoạn 6, đặt cạnh ảnh tham chiếu cùng tên để so.
- Nếu ảnh và chữ trong GDD mâu thuẫn về nội dung gameplay, theo GDD; về hình ảnh và bố cục, theo ảnh.
- Không copy ảnh tham chiếu vào `Assets/` để dùng làm texture trong game.

## 4.3 Câu lệnh tạo ảnh concept (cho công cụ tạo ảnh)
Tỉ lệ 16:9. Thêm vào ô negative prompt (hoặc cuối câu lệnh với `--no` nếu là Midjourney):
`cartoon, anime, cel shading, low poly, toy-like, chibi, flat colors, thick outlines, oversaturated, text, watermark, logo, UI`

**menu_chinh.png**
```
Photorealistic cinematic 3D game environment, a small wooden caravan cart loaded with burlap sacks of rice seeds resting on a golden meadow at sunset, a small campfire with warm glowing embers, an old black shaggy dog with one folded ear and a red scarf sitting beside the cart looking toward a dirt path, distant forested hills fading into warm haze, low sun with volumetric god rays, peaceful and nostalgic mood, Unreal Engine 5 quality, physically based materials, shallow depth of field, film grain, 16:9
```

**map01_wano.png**
```
Photorealistic cinematic 3D game environment, ancient Japanese-style wooden village at dusk surrounded by tall bamboo forest and blooming cherry blossom trees, petals drifting in the air, paper lanterns glowing warm orange along a stone path, a wooden shrine half-covered by twisted black roots in the background, light blue-violet mist between the bamboo, long shadows, mysterious and tense mood, Unreal Engine 5 quality, physically based materials, volumetric fog, 16:9
```

**map02_nui_tuyet.png**
```
Photorealistic cinematic 3D game environment, vast snowy mountain range under a heavy lead-gray sky, a blizzard rolling in over the ridge, a small nomadic camp of leather tents with smoke rising from a single warm orange campfire, deep footprints in fresh snow leading toward a cliff, cold diffused light, wind-blown snow particles, harsh and lonely mood, Unreal Engine 5 quality, physically based materials, volumetric fog, 16:9
```

**map03_bien_bao.png**
```
Photorealistic cinematic 3D game environment, a handmade wooden raft with a small sail and patched planks in the middle of a stormy open ocean, no land in sight, massive dark waves, lightning splitting a lead-gray sky, the silhouette of a young whale swimming beside the raft just under the water surface, rain and sea spray, dramatic and desperate mood, Unreal Engine 5 quality, realistic water simulation, volumetric lighting, 16:9
```

**map04_dung_nham.png**
```
Photorealistic cinematic 3D game environment, a colossal ancient stone fortress standing in the middle of a sea of molten lava, an erupting volcano behind it, ash clouds blocking the sky, the scene almost completely dark and lit only by the red-orange glow of lava reflecting on black obsidian rock, rivers of lava flowing around the fortress, heat haze distortion, oppressive and solemn mood, Unreal Engine 5 quality, physically based materials, volumetric smoke, 16:9
```

**map05_vuon_dia_dang.png**
```
Photorealistic cinematic 3D game environment, a colossal ancient tree of life at the center of a paradise garden, floating islands with waterfalls pouring into the sky, bioluminescent turquoise plants, milky white mist, thousands of small glowing lanterns drifting upward around the tree, beneath the beauty some dark purple roots with faint red veins creeping in the shadows, dreamlike yet eerie mood, Unreal Engine 5 quality, physically based materials, volumetric light, 16:9
```

**mam.png**
```
Photorealistic close-up of a tiny bioluminescent creature that is half plant and half small animal, about the size of a palm, two succulent leaves on its head, a soft pale green glowing core visible through translucent skin with subsurface scattering, small curious dark eyes, standing on a mossy stone in an ancient temple covered by black roots, realistic textures, macro photography look, shallow depth of field, 16:9
```

**boss_fenrir.png**
```
Photorealistic cinematic 3D game creature, a colossal ancient ice wolf with frost-covered fur standing in a blizzard on a snowy mountain slope, dark purple roots with faint red veins growing out of its back and shoulders like a parasite, eyes glowing with pain rather than rage, snow avalanche building up on the slope above, epic scale, tragic mood, Unreal Engine 5 quality, physically based fur, volumetric snow, 16:9
```

**char_nguoi_lu_hanh.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, an ordinary young traveler and caravan porter in their twenties, layered rough earth-brown linen clothes, scarf around the neck, worn leather gloves, a woven backpack frame on the back, old leather boots, natural athletic build, tired but determined expression
```

**char_muc.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, an old medium-sized mixed-breed dog with shaggy black fur, graying muzzle, one folded ear, gentle brown eyes, wearing a rough red cloth scarf, sitting loyally
```

**char_kurenai.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a Japanese female warrior captain around thirty, worn deep crimson lamellar armor in ancient Japanese style, long black hair tied high, a long scar on her left cheek, a long sword at her side, stern determined eyes
```

**char_cuu_hong_ve.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a group of nine elite warriors in deep crimson ancient Japanese armor, black half-face masks, each holding a different weapon: spear, bow, twin blades, sword, crossbow, standing in formation
```

**char_an_nhien.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a ten-year-old nomad girl from a snowy mountain tribe, layered fur clothing, fur hat covering her ears, cheeks red from the cold, black hair in two braids, a translucent glowing blue stone on a leather cord around her neck, shy but brave expression
```

**char_yeti_bong.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a gentle four-meter-tall yeti with thick ivory-white fur matted with ice, a kind old ape-like face, sad pale blue eyes, enormous hands, a second version wearing translucent pale blue ice-crystal armor tied with leather straps
```

**char_lam.png**
```
Photorealistic underwater concept art, a young humpback whale calf about five meters long with blue-gray skin and a claw scar on its back, swimming beside the huge body of its mother in dark stormy water, rays of light from the surface, emotional mood, 16:9
```

**char_moc_mien.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a mysterious eight-year-old girl with long black hair reaching her back, a red kapok flower in her hair, a simple ivory dress woven from plant fibers, barefoot, slightly translucent misty skin, large sad dark eyes, a few small glowing paper lanterns floating around her
```

**char_balor_nguyen_ban.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a tall noble guardian warrior in bronze armor and a red cloak, thick beard, solemn face, standing in a lush green ancient garden
```

**char_doan_xe.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, four caravan members standing together: a plump middle-aged woman cook with an apron and head scarf, a burly bearded blacksmith with a leather apron, a skinny twelve-year-old apprentice boy in oversized clothes, a thin old guide with a white beard, wide-brimmed hat and a brass compass on his neck
```

**boss_orochi_nguoi.png**
```
Photorealistic 3D game character concept art, full body, front three-quarter view, neutral dark gray studio background, soft cinematic rim light, highly detailed PBR materials, realistic proportions, 16:9, a weary feudal lord around forty-five in black lacquered Japanese armor, dark circles under his eyes, thin black roots visible on his wrists, a small worn cloth doll hanging from his belt
```

**boss_orochi.png**
```
Photorealistic cinematic 3D game boss concept art, epic scale, highly detailed PBR materials, volumetric lighting, 16:9, a colossal eight-headed serpent with black scales glinting red, each neck connected to a black root running into the ground toward a distant shrine, a glowing red black seed embedded in its chest, cherry blossom village at night burning lanterns, one head with noticeably gentler eyes
```

**boss_leviathan.png**
```
Photorealistic cinematic 3D game boss concept art, epic scale, highly detailed PBR materials, volumetric lighting, 16:9, a gigantic ancient sea creature half sea serpent half whale, stone-like dark blue-green scales, wide wing-like fins, black roots clinging along its body with glowing red anchor points, rising from a stormy ocean with lightning, pain in its eyes
```

**boss_balor.png**
```
Photorealistic cinematic 3D game boss concept art, epic scale, highly detailed PBR materials, volumetric lighting, 16:9, a six-meter-tall demon king made of cracked black obsidian with molten lava flowing through the cracks, curved horns, a giant forging hammer, black roots with red veins wrapped around his chest and back plunging into a massive forge behind him, inside a fortress surrounded by lava
```

**boss_bong_rong.png**
```
Photorealistic cinematic 3D game boss concept art, epic scale, highly detailed PBR materials, volumetric lighting, 16:9, a tall thin humanoid entity made of shadows and intertwined black roots, a hollow hole straight through its chest, a featureless face with only two faint points of light, standing in front of a colossal tree surrounded by thousands of floating glowing lanterns
```

**boss_mau_thu.png**
```
Photorealistic cinematic 3D game boss concept art, epic scale, highly detailed PBR materials, volumetric lighting, 16:9, a colossal corrupted tree of life, half tree half demon, cracked trunk revealing glowing red veins, roots moving like tentacles, dark purple foliage shedding ash, a faint sorrowful face emerging from the trunk, paradise garden turning dark around it
```

**quai_thuong.png**
```
Photorealistic 3D game creature concept sheet, several enemies side by side on a dark gray background: a four-legged beast made of woven black roots with red veins and no eyes, a humanoid root creature, a foot soldier in black lacquered bamboo armor holding a lantern, a gray ice wolf with small black roots on its back, a black stone lava demon with glowing cracks, a beautiful but twisted mutated deer with a hypnotic flower, highly detailed PBR, 16:9
```