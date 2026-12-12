# Kiểm kê dự án cũ (Giai đoạn 2)

Ngày quét: 2026-12-10, trên commit `b2b8714` (tag `legacy-prototype-final`). Script: quét mọi file `.meta` lấy GUID rồi đối chiếu với mọi file `.unity .prefab .asset .mat .controller .anim .overrideController .playable .shadergraph .inputactions .mask .asmdef …`, các `.meta` khác (remap vật liệu của model) và `ProjectSettings/`. Code `.cs` và shader không được tính là không tham chiếu (chúng được dùng theo kiểu hoặc theo tên).

**Tổng dung lượng `Assets/` trước khi dọn: 4.43 GB (2,695 file, không tính `.meta`).**

## 1. Scene
- `Assets/CombatGirlsCharacterPack/CombatGirl_Shield/Sword_Shiled_Girl_Scene.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Mage Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Wizard Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Blizzard Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Ice Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Water Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Demon Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Devil Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Mischief Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Forest Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Minion Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Tree Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Creep Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Rot Cute Series/Scenes/Demo.unity`
- `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Stink Cute Series/Scenes/Demo.unity`
- `Assets/Scenes/SampleScene.unity`
- `Assets/ToonScapes/Spring Isles/Demo/Demo_Scene_Day.unity`
- `Assets/ToonScapes/Spring Isles/Demo/Demo_Scene_Night.unity`
- `Assets/ToonScapes/Spring Isles/Demo/Grid_Scene.unity`
- `Assets/_Game/Scenes/scn_dev_sandbox.unity`
- `Assets/_Game/Scenes/scn_main_menu.unity`

**Build Settings:** `Assets/_Game/Scenes/scn_main_menu.unity`, `Assets/_Game/Scenes/scn_dev_sandbox.unity`. Ngoài ra `EditorBuildSettings` còn trỏ tới `Assets/InputSystem_Actions.inputactions` làm Input Actions dùng chung cho cả dự án.

## 2. Thư mục trong `Assets/` và dung lượng
| Thư mục | Dung lượng |
|---|---|
| `Assets/ToonScapes` | 3.36 GB |
| `Assets/Suriyun` | 243.8 MB |
| `Assets/LeartesStudios` | 216.5 MB |
| `Assets/CombatGirlsCharacterPack` | 171.3 MB |
| `Assets/_Game` | 169.9 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series` | 143.8 MB |
| `Assets/Forst` | 124.8 MB |
| `Assets/ColonySimulator` | 22.0 MB |
| `Assets/TextMesh Pro` | 3.8 MB |
| `Assets/RPGTinyHeroWavePBR` | 2.3 MB |
| `Assets/Settings` | 0.1 MB |
| `Assets/TutorialInfo` | 0.0 MB |
| `Assets/InputSystem_Actions.inputactions` | 0.0 MB |
| `Assets/Scenes` | 0.0 MB |
| `Assets/Readme.asset` | 0.0 MB |

Cấp thứ hai (các thư mục trên 1 MB):

| Thư mục | Số file | Dung lượng |
|---|---|---|
| `Assets/ToonScapes/Spring Isles` | 1153 | 3.35 GB |
| `Assets/LeartesStudios/MedievalLakesideTown` | 204 | 216.5 MB |
| `Assets/Suriyun/Animations` | 28 | 207.4 MB |
| `Assets/_Game/Art` | 212 | 160.6 MB |
| `Assets/CombatGirlsCharacterPack/CombatGirl_Shield` | 100 | 138.6 MB |
| `Assets/Forst/Conifers [BOTD]` | 55 | 124.1 MB |
| `Assets/Suriyun/Tsuyu` | 32 | 29.9 MB |
| `Assets/ColonySimulator/Sprites` | 141 | 21.5 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Devil Cute Series` | 33 | 21.5 MB |
| `Assets/CombatGirlsCharacterPack/Humanoid_Bot` | 8 | 19.3 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Mischief Cute Series` | 28 | 16.5 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Demon Cute Series` | 23 | 15.5 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Forest Cute Series` | 33 | 13.1 MB |
| `Assets/CombatGirlsCharacterPack/UI_&_environmental` | 25 | 13.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Minion Cute Series` | 32 | 13.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Mage Cute Series` | 25 | 11.9 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Tree Cute Series` | 28 | 10.9 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Blizzard Cute Series` | 22 | 7.8 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Ice Cute Series` | 22 | 7.4 MB |
| `Assets/ToonScapes/Shared Assets` | 29 | 7.3 MB |
| `Assets/_Game/Scenes` | 3 | 6.9 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Water Cute Series` | 22 | 6.8 MB |
| `Assets/Suriyun/Emotions` | 10 | 6.3 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Wizard Cute Series` | 23 | 5.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Creep Cute Series` | 23 | 4.9 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Rot Cute Series` | 23 | 4.3 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Stink Cute Series` | 22 | 2.6 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Cute Series` | 21 | 2.6 MB |
| `Assets/TextMesh Pro/Resources` | 9 | 2.2 MB |
| `Assets/_Game/Prefabs` | 60 | 1.8 MB |
| `Assets/RPGTinyHeroWavePBR/Mesh` | 23 | 1.5 MB |
| `Assets/TextMesh Pro/Shaders` | 23 | 1.2 MB |

## 3. 50 asset nặng nhất
| # | Đường dẫn | Dung lượng | Loại |
|---|---|---|---|
| 1 | `Assets/ToonScapes/Spring Isles/Skybox/Textures/TSI_Skybox_Background_01A.tga` | 128.0 MB | .tga |
| 2 | `Assets/ToonScapes/Spring Isles/Skybox/Textures/TSI_Skybox_Midground_01A.tga` | 128.0 MB | .tga |
| 3 | `Assets/ToonScapes/Spring Isles/Demo/Demo_Scene_Day.unity` | 90.8 MB | .unity |
| 4 | `Assets/ToonScapes/Spring Isles/Demo/Demo_Scene_Night.unity` | 90.8 MB | .unity |
| 5 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Earth_01D.tga` | 64.0 MB | .tga |
| 6 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Earth_01N.tga` | 64.0 MB | .tga |
| 7 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Earth_01NH.tga` | 64.0 MB | .tga |
| 8 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Grass_01D.tga` | 64.0 MB | .tga |
| 9 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Grass_01N.tga` | 64.0 MB | .tga |
| 10 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Grass_01NH.tga` | 64.0 MB | .tga |
| 11 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_River_Rocks_01D.tga` | 64.0 MB | .tga |
| 12 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_River_Rocks_01NH.tga` | 64.0 MB | .tga |
| 13 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Sand_01D.tga` | 64.0 MB | .tga |
| 14 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Sand_01N.tga` | 64.0 MB | .tga |
| 15 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Sand_01NH.tga` | 64.0 MB | .tga |
| 16 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Stone_01D.tga` | 64.0 MB | .tga |
| 17 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Stone_01N.tga` | 64.0 MB | .tga |
| 18 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Stone_01NH.tga` | 64.0 MB | .tga |
| 19 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Stone_Pavement_01D.tga` | 64.0 MB | .tga |
| 20 | `Assets/ToonScapes/Spring Isles/Terrain/Terrain Textures/TSI_Terrain_Stone_Pavement_01N.tga` | 64.0 MB | .tga |
| 21 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Atlas_1A.tga` | 64.0 MB | .tga |
| 22 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Atlas_1E.tga` | 64.0 MB | .tga |
| 23 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Atlas_1N.tga` | 64.0 MB | .tga |
| 24 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Atlas_Vegetation_1A.tga` | 64.0 MB | .tga |
| 25 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Atlas_Vegetation_1E.tga` | 64.0 MB | .tga |
| 26 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Atlas_Vegetation_1N.tga` | 64.0 MB | .tga |
| 27 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Background_Cliffs_1N.tga` | 64.0 MB | .tga |
| 28 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Cliffs_Mask_1A.tga` | 64.0 MB | .tga |
| 29 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_1N.tga` | 64.0 MB | .tga |
| 30 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_2N.tga` | 64.0 MB | .tga |
| 31 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_3N.tga` | 64.0 MB | .tga |
| 32 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_4N.tga` | 64.0 MB | .tga |
| 33 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_5N.tga` | 64.0 MB | .tga |
| 34 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_6N.tga` | 64.0 MB | .tga |
| 35 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_7N.tga` | 64.0 MB | .tga |
| 36 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_8N.tga` | 64.0 MB | .tga |
| 37 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_1A.tga` | 64.0 MB | .tga |
| 38 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_2A.tga` | 64.0 MB | .tga |
| 39 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_3A.tga` | 64.0 MB | .tga |
| 40 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_4A.tga` | 64.0 MB | .tga |
| 41 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_5A.tga` | 64.0 MB | .tga |
| 42 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_6A.tga` | 64.0 MB | .tga |
| 43 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_7A.tga` | 64.0 MB | .tga |
| 44 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Rocks_Mask_8A.tga` | 64.0 MB | .tga |
| 45 | `Assets/ToonScapes/Spring Isles/Textures/TSI_Stone_Ruins_Mask_1A.tga` | 64.0 MB | .tga |
| 46 | `Assets/ToonScapes/Spring Isles/Skybox/Textures/TSI_Skybox_Noise_01A.tga` | 32.0 MB | .tga |
| 47 | `Assets/LeartesStudios/MedievalLakesideTown/Art/Meshes/SM_Bush01_A_LOD0.fbx` | 26.0 MB | .fbx |
| 48 | `Assets/Forst/Conifers [BOTD]/Sources/Textures/BODT Conifer Bark Array [Normal] [AO] [Specular].asset` | 21.3 MB | .asset |
| 49 | `Assets/ToonScapes/Spring Isles/Demo/Demo_Scene_Night/OcclusionCullingData.asset` | 20.0 MB | .asset |
| 50 | `Assets/ToonScapes/Spring Isles/Demo/Demo_Scene_Day/OcclusionCullingData.asset` | 20.0 MB | .asset |

## 4. Package trong `Packages/manifest.json`
Cột *code* là namespace tìm thấy trong `.cs` của `Assets/`; cột *asset* là số GUID của package được asset trong dự án tham chiếu.

| Package | Code | Asset | Nhận xét | Phân loại |
|---|---|---|---|---|
| `com.bxkangki.advanced-procedural-skybox` | — | 3 | Chỉ dùng cho bầu trời của sandbox cũ. | **XÓA** |
| `com.coplaydev.unity-mcp` | MCPForUnity | 0 | Công cụ cho agent điều khiển editor, không vào bản build. | **GIỮ NGUYÊN** |
| `com.unity.ai.navigation` | — | 1 | 1 tham chiếu từ scene cũ. Sẽ cần lại cho tuần tra ở Wano: thêm lại khi làm bước đó. | **XÓA** |
| `com.unity.collab-proxy` | — | 0 | Không dùng (dự án dùng git). | **XÓA** |
| `com.unity.ide.rider` | — | 0 | Công cụ IDE. | **GIỮ NGUYÊN** |
| `com.unity.ide.visualstudio` | — | 0 | Công cụ IDE. | **GIỮ NGUYÊN** |
| `com.unity.inputsystem` | UnityEngine.InputSystem | 1 | Dùng cho điều khiển. | **GIỮ NGUYÊN** |
| `com.unity.multiplayer.center` | — | 0 | Game chơi đơn, không dùng. | **XÓA** |
| `com.unity.render-pipelines.universal` | UnityEngine.Rendering.Universal | 145 | Pipeline render của dự án. | **GIỮ NGUYÊN** |
| `com.unity.toonshader` | Toon | 1 | 1 vật liệu cũ dùng. Game mới có shader màu nước riêng. | **XÓA** |
| `com.unity.test-framework` | — | 0 | Không có test nào. | **XÓA** |
| `com.unity.timeline` | — | 0 | Không dùng. Phim ngắn hiện là placeholder ảnh tĩnh + chữ. | **XÓA** |
| `com.unity.ugui` | UnityEngine.UI, TMPro | 17 | UGUI + TextMeshPro, dùng cho giao diện mới. | **GIỮ NGUYÊN** |
| `com.unity.visualscripting` | — | 0 | Không dùng. | **XÓA** |
| `Packages/com.tripo3d.unitybridge` (nhúng, gitignore) | — | 0 | Cầu nối Tripo3D, không dùng. | **XÓA** (chuyển sang thư mục sao lưu) |
| `com.unity.modules.*` | | | Module dựng sẵn của engine. | **GIỮ NGUYÊN** |

## 5. Thư mục `Resources/`, Addressables và đường dẫn nạp bằng chuỗi
- `Assets/Forst/CTI Runtime Components/CTI Runtime Components URP 14plus/Resources`
- `Assets/TextMesh Pro/Resources`
- `Assets/_Game/Resources`
- Addressables: không có.
- Nạp bằng chuỗi trong code:
  - `Assets/Forst/CTI Runtime Components/CTI Runtime Components URP 14plus/Scripts/Editor/CTI_URP_ShaderGUI.cs`: `Resources.Load("CTI_Default_NST"`
  - `Assets/Forst/CTI Runtime Components/CTI Runtime Components URP 14plus/Scripts/Editor/CTI_URP_ShaderGUI.cs`: `Resources.Load("CTI_Default_NST"`
  - `Assets/_Game/Scripts/Core/GameData.cs`: `Resources.Load<TextAsset>("Config/"`
  - `Assets/_Game/Scripts/Editor/Combat/CombatSetup.cs`: `Shader.Find("Universal Render Pipeline/Particles/Unlit"`
  - `Assets/_Game/Scripts/Editor/Combat/CombatSetup.cs`: `Shader.Find("Universal Render Pipeline/Unlit"`
  - `Assets/_Game/Scripts/Editor/Combat/CombatSetup.cs`: `Shader.Find("Universal Render Pipeline/Lit"`
  - `Assets/_Game/Scripts/Editor/Combat/CombatSetup.cs`: `Shader.Find("Universal Render Pipeline/Lit"`
  - `Assets/_Game/Scripts/Editor/Rendering/RenderingSetup.cs`: `Shader.Find("MyOpenWorld/HeightFog"`
  - `Assets/_Game/Scripts/Editor/World/RegionVegetation.cs`: `Shader.Find("MyOpenWorld/Foliage"`
  - `Assets/_Game/Scripts/Editor/World/SandboxSetup.cs`: `AssetDatabase.LoadAssetAtPath<Material>("Assets/_Game/Art/Sky/AdvancedSky.mat"`
  - `Assets/_Game/Scripts/Editor/World/SandboxSetup.cs`: `Shader.Find("Universal Render Pipeline/Particles/Unlit"`
  - `Assets/_Game/Scripts/Editor/World/SandboxSetup.cs`: `AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/_Game/Art/Items/Sparkle.png"`
  - `Assets/_Game/Scripts/Gathering/Pickup.cs`: `Shader.Find("Universal Render Pipeline/Unlit"`
  - `Assets/_Game/Scripts/Items/ItemDatabase.cs`: `Resources.Load<ItemDatabase>("ItemDatabase"`

Mọi đường dẫn này thuộc code cũ (bị xóa) hoặc gói CTI (bị xóa), trừ `TextMesh Pro/Resources` (TMP Settings) được giữ.

## 6. Asset không được tham chiếu
Có **416 asset** không được file nào tham chiếu bằng GUID (danh sách đầy đủ: `Docs/audit_unreferenced_assets.txt`). Theo thư mục:

| Thư mục | Số asset | Dung lượng |
|---|---|---|
| `Assets/ToonScapes/Spring Isles` | 59 | 207.2 MB |
| `Assets/Forst/Conifers [BOTD]` | 19 | 37.7 MB |
| `Assets/ColonySimulator/Sprites` | 119 | 18.6 MB |
| `Assets/_Game/Art` | 29 | 14.1 MB |
| `Assets/RPGTinyHeroWavePBR/Mesh` | 20 | 1.3 MB |
| `Assets/Suriyun/Tsuyu` | 5 | 1.1 MB |
| `Assets/TextMesh Pro/Shaders` | 4 | 1.1 MB |
| `Assets/ToonScapes/Shared Assets` | 7 | 1.0 MB |
| `Assets/LeartesStudios/MedievalLakesideTown` | 56 | 0.4 MB |
| `Assets/Suriyun/UI` | 5 | 0.2 MB |
| `Assets/Forst/CTI Runtime Components` | 2 | 0.1 MB |
| `Assets/ColonySimulator/Materials` | 31 | 0.1 MB |
| `Assets/CombatGirlsCharacterPack/CombatGirl_Shield` | 6 | 0.1 MB |
| `Assets/_Game/Prefabs` | 28 | 0.1 MB |
| `Assets/ColonySimulator/Models` | 4 | 0.1 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Forest Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Tree Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Treant Minion Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Blizzard Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Demon Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Wizard Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Mage Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Devil Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Cyclops Bat Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Imp Mischief Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Stink Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Ice Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Creep Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Worm Rot Cute Series` | 1 | 0.0 MB |
| `Assets/Monsters Ultimate Pack 09 Cute Series/Dragon Water Cute Series` | 1 | 0.0 MB |
| `Assets/TutorialInfo/Layout.wlt` | 1 | 0.0 MB |
| `Assets/Scenes/SampleScene.unity` | 1 | 0.0 MB |
| `Assets/CombatGirlsCharacterPack/Biperworks_Tools` | 1 | 0.0 MB |
| `Assets/_Game/Settings` | 1 | 0.0 MB |
| `Assets/TextMesh Pro/Sprites` | 1 | 0.0 MB |
| `Assets/RPGTinyHeroWavePBR/Material` | 1 | 0.0 MB |
| `Assets/Readme.asset` | 1 | 0.0 MB |

Lưu ý: phần lớn asset *được* tham chiếu cũng chỉ được tham chiếu bởi scene, prefab hay vật liệu cũ, nên khi xóa thiết kế cũ chúng cũng thành vô dụng.

## 7. Phân loại
| Mục | Phân loại | Lý do |
|---|---|---|
| `Assets/_Game/` (toàn bộ: scene, prefab, UI, menu, HUD, font, script, vật liệu, shader, terrain, config) | **XÓA** | Bản thử nghiệm cũ, gồm cả code và giao diện đã làm tiếp trên nền cũ. |
| `Assets/_Game/Art/Characters/Player/Mixamo/*.fbx` (18 animation Mixamo) | **GIỮ VÀ CHUYỂN** → `_EchoesOfEden/Art/Animations/Mixamo/` | Animation Humanoid thô (nhảy, rơi, nhặt đồ, bơi, lăn, đòn cận chiến), GDD 13.1 yêu cầu Mixamo retarget. |
| `Assets/Suriyun/Tsuyu/FBX/Tsuyu.fbx` + texture gốc `Tsuyu_skin/cloth/hair.png`, `Base_character/*` | **GIỮ VÀ CHUYỂN** → `_EchoesOfEden/Art/Models/Characters/Tsuyu/` | Model nhân vật cách điệu dùng tạm cho Người Lữ Hành (nữ). Vật liệu và prefab cũ không giữ; vật liệu mới tạo lại. |
| `Assets/Suriyun/Animations/` (AvatarA_v1.0.fbx, mask, Idle_A, IdleB, IdleC, Walk, Run, Jump, Bye, Damage, DieA) | **GIỮ VÀ CHUYỂN** → `_EchoesOfEden/Art/Animations/Suriyun/` | Animation cơ bản của chính rig Tsuyu. Các clip còn lại (cast spell, cry, pose…) xóa. |
| `Assets/Suriyun/` phần còn lại (Water_Spirit, Bikini, Hat, Emotions, UI, prefab, vật liệu, controller mẫu) | **XÓA** | Không hợp nội dung GDD. |
| `Assets/ToonScapes/` (3,4 GB) | **XÓA** | Bộ cảnh Spring Isles; nặng, gây tụt FPS trên RTX 2050, không phải phong cách màu nước. Cảnh mới dựng bằng shader và mesh riêng. |
| `Assets/LeartesStudios/` | **XÓA** | Cây cỏ tả thực cho rừng cũ, trái GDD 13.1. |
| `Assets/CombatGirlsCharacterPack/` | **XÓA** | Nhân vật thử nghiệm cũ. |
| `Assets/Monsters Ultimate Pack 09 Cute Series/` | **XÓA** | Quái của thiết kế cũ, không có trong GDD. |
| `Assets/Forst/` | **XÓA** | Cây lá kim cho rừng cũ; nếu Núi Tuyết cần sẽ nhập lại từ Asset Store. |
| `Assets/ColonySimulator/` | **XÓA** | Icon và đồ vật kiểu low-poly của kho đồ cũ; UI mới dùng biểu tượng phác thảo mực. |
| `Assets/RPGTinyHeroWavePBR/` | **XÓA** | Vũ khí của bản cũ. |
| `Assets/Scenes/SampleScene.unity`, `Assets/TutorialInfo/`, `Assets/Readme.asset` | **XÓA** | File mẫu của template Unity. |
| `Assets/InputSystem_Actions.inputactions` | **XÓA** | Input mẫu của template; điều khiển mới khai báo trong `_EchoesOfEden/Scripts/Core`. |
| `Assets/Settings/` (URP: PC/Mobile RP asset, renderer, global settings, default volume) | **GIỮ VÀ CHUYỂN** → `_EchoesOfEden/Settings/Rendering/` | Cấu hình pipeline (không phải thiết kế); giữ các tinh chỉnh hiệu năng cho RTX 2050. `SampleSceneProfile.asset` xóa. |
| `Assets/TextMesh Pro/` (shader, TMP Settings) | **GIỮ NGUYÊN** | Tài nguyên bắt buộc của TextMeshPro. Font mặc định LiberationSans và EmojiOne bị gỡ khỏi TMP Settings rồi xóa ở Giai đoạn 4. |
| Package: URP, Input System, UGUI, IDE, MCP for Unity | **GIỮ NGUYÊN** | Xem mục 4. |
| Package: skybox, AI Navigation, collab-proxy, multiplayer center, toon shader, test framework, timeline, visual scripting, Tripo bridge | **XÓA** | Xem mục 4. |


## 8. Kết quả dọn dẹp (Giai đoạn 3, 2026-12-10)

### Đã chuyển vào `Assets/_EchoesOfEden/` (kèm `.meta`, giữ nguyên GUID)
| Từ | Đến |
|---|---|
| `Assets/_Game/Art/Characters/Player/Mixamo/` (18 FBX) | `Assets/_EchoesOfEden/Art/Animations/Mixamo/` |
| `Assets/Suriyun/Tsuyu/FBX/Tsuyu.fbx` | `Assets/_EchoesOfEden/Art/Models/Characters/Tsuyu/Tsuyu.fbx` |
| `Assets/Suriyun/Tsuyu/Texture/Tsuyu/{Tsuyu_skin,Tsuyu_cloth,Tsuyu_hair}.png`, `Base_character/` | `Assets/_EchoesOfEden/Art/Models/Characters/Tsuyu/Textures/` |
| `Assets/Suriyun/Animations/` (AvatarA_v1.0.fbx, AvatarA_Mask_v1.0.mask, Idle_A, IdleB, IdleC, Walk, Run, Jump, Bye, Damage, DieA) | `Assets/_EchoesOfEden/Art/Animations/Suriyun/` |
| `Assets/Settings/` (PC/Mobile RP asset, renderer, global settings, default volume) | `Assets/_EchoesOfEden/Settings/Rendering/` |

Model Tsuyu và animation Suriyun là gói trả phí: thư mục chứa chúng được thêm vào `.gitignore`.

### Đã xóa
- Có trong git (khôi phục được từ tag `legacy-prototype-final`): `Assets/_Game/` (toàn bộ), `Assets/Scenes/`, `Assets/TutorialInfo/`, `Assets/Readme.asset`, `Assets/InputSystem_Actions.inputactions`, `Assets/Settings/SampleSceneProfile.asset`, cùng mọi file `.meta` đi kèm.
- Bị gitignore, **di chuyển** sang `C:\GameDev\MyOpenWorld_LegacyBackup\` (4,2 GB) thay vì xóa: `ToonScapes`, `Suriyun` (phần không giữ), `LeartesStudios`, `CombatGirlsCharacterPack`, `Monsters Ultimate Pack 09 Cute Series`, `Forst`, `ColonySimulator`, `RPGTinyHeroWavePBR`, các icon render và collider bị gitignore của `_Game`, gói nhúng `Packages/com.tripo3d.unitybridge`. Khi chắc chắn không cần nữa có thể xóa thư mục này; bản gốc các gói vẫn còn ở `G:\My Drive\TainguyenUnity\`.
- Package gỡ khỏi `manifest.json`: `com.bxkangki.advanced-procedural-skybox`, `com.unity.ai.navigation`, `com.unity.collab-proxy`, `com.unity.multiplayer.center`, `com.unity.toonshader`, `com.unity.test-framework`, `com.unity.timeline`, `com.unity.visualscripting`. `packages-lock.json` được tạo lại.
- Build Settings: đã xóa 2 scene cũ và tham chiếu tới Input Actions mẫu.
- Cache: đã xóa `Library/` (4,6 GB), `Temp/`, `obj/`, các file `.csproj`/`.slnx` sinh tự động.

### Dung lượng
| | Trước | Sau |
|---|---|---|
| `Assets/` | 4,43 GB (2.695 file) | 139 MB (gồm cả font và hình UI mới tạo) |
| `Library/` | 4,6 GB | 0 (Unity tạo lại khi mở) |
| **Tổng giảm** | | **khoảng 8,9 GB** |
