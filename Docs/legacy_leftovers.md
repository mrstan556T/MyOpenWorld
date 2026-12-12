# File cũ còn sót (không dùng)

Những thứ dưới đây không thuộc game mới, không được dùng làm mẫu, chỉ ghi lại để biết.

| Đường dẫn | Là gì | Xử lý |
|---|---|---|
| `Tools/ai3d/` | Pipeline Python sinh model 3D bằng AI của bản cũ (gen3d.py, game_ready.py) | Để nguyên, không dùng. Không phải file game. |
| `.claude/` (agents, skills, docs CCGS) | Bộ công cụ agent Claude Code Game Studios | Công cụ, không phải file game. `project.yaml` đã trỏ `code_root` sang `Assets/_EchoesOfEden`. |
| `UserSettings/`, `Logs/` | Thiết lập editor cá nhân, log | Bị gitignore, Unity tự tạo lại. |
| `C:\GameDev\MyOpenWorld_LegacyBackup\` (ngoài dự án) | Các gói trả phí bị gitignore đã chuyển ra ở Giai đoạn 3 | Sao lưu; xóa được khi chắc chắn không cần. |
| `Assets/TextMesh Pro/Fonts/LiberationSans*`, `Assets/TextMesh Pro/Sprites/EmojiOne*` | Font và sprite mặc định đi kèm TextMeshPro | Gỡ khỏi TMP Settings và xóa ở Giai đoạn 4. |
