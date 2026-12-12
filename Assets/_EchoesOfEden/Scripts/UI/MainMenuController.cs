using System;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace EchoesOfEden.UI
{
    /// <summary>
    /// Minimalist cinematic MainMenu UI controller supporting pointer and New Input System keyboard navigation.
    /// </summary>
    public class MainMenuController : MonoBehaviour
    {
        [Serializable]
        public class MenuEntry
        {
            public string id;
            public Button button;
            public RectTransform contentTransform;
            public TextMeshProUGUI label;
            public Image dashLine;
        }

        [Header("Menu Entries")]
        [SerializeField] private MenuEntry[] entries = Array.Empty<MenuEntry>();

        [Header("Styling")]
        [SerializeField] private Color normalTextColor = new Color(0.929f, 0.902f, 0.855f, 0.72f);   // #EDE6DA @ 72%
        [SerializeField] private Color selectedTextColor = new Color(0.839f, 0.706f, 0.478f, 1.0f); // #D6B47A
        [SerializeField] private float selectedSlideX = 12f;
        [SerializeField] private float lerpSpeed = 12f;

        [Header("Notice Modal")]
        [SerializeField] private GameObject noticePanel;
        [SerializeField] private TextMeshProUGUI noticeTitle;
        [SerializeField] private TextMeshProUGUI noticeBody;
        [SerializeField] private Button noticeCloseButton;

        [Header("Settings Modal")]
        [SerializeField] private GameObject settingsPanel;
        [SerializeField] private Slider masterVolumeSlider;
        [SerializeField] private TextMeshProUGUI volumeValueText;
        [SerializeField] private Button qualityToggleButton;
        [SerializeField] private TextMeshProUGUI qualityValueText;
        [SerializeField] private Button settingsCloseButton;

        private int _selectedIndex;
        private float[] _currentSlide;
        private bool _highQuality = true;

        private void Awake()
        {
            _currentSlide = new float[entries.Length];
            for (int i = 0; i < entries.Length; i++)
            {
                int idx = i;
                var entry = entries[i];
                if (entry.button != null)
                {
                    entry.button.onClick.AddListener(() => ActivateEntry(idx));
                    var trigger = entry.button.gameObject.GetComponent<EventTrigger>();
                    if (trigger == null) trigger = entry.button.gameObject.AddComponent<EventTrigger>();
                    var hover = new EventTrigger.Entry { eventID = EventTriggerType.PointerEnter };
                    hover.callback.AddListener(_ => SelectIndex(idx));
                    trigger.triggers.Add(hover);
                }
            }

            if (noticeCloseButton != null)
                noticeCloseButton.onClick.AddListener(CloseAllModals);

            if (settingsCloseButton != null)
                settingsCloseButton.onClick.AddListener(CloseAllModals);

            if (masterVolumeSlider != null)
            {
                masterVolumeSlider.value = AudioListener.volume;
                UpdateVolumeLabel(masterVolumeSlider.value);
                masterVolumeSlider.onValueChanged.AddListener(OnVolumeChanged);
            }

            if (qualityToggleButton != null)
            {
                _highQuality = QualitySettings.GetQualityLevel() >= QualitySettings.names.Length - 1;
                UpdateQualityLabel();
                qualityToggleButton.onClick.AddListener(ToggleQuality);
            }

            CloseAllModals();
            SelectIndex(0);
        }

        private void Update()
        {
            HandleKeyboardNavigation();
            AnimateEntries();
        }

        private void HandleKeyboardNavigation()
        {
            var kb = Keyboard.current;
            if (kb == null) return;

            bool modalOpen = (noticePanel != null && noticePanel.activeSelf) ||
                             (settingsPanel != null && settingsPanel.activeSelf);

            if (modalOpen)
            {
                if (kb.escapeKey.wasPressedThisFrame || kb.enterKey.wasPressedThisFrame || kb.numpadEnterKey.wasPressedThisFrame)
                    CloseAllModals();
                return;
            }

            if (entries.Length == 0) return;

            if (kb.downArrowKey.wasPressedThisFrame || kb.sKey.wasPressedThisFrame)
                SelectIndex((_selectedIndex + 1) % entries.Length);
            else if (kb.upArrowKey.wasPressedThisFrame || kb.wKey.wasPressedThisFrame)
                SelectIndex((_selectedIndex - 1 + entries.Length) % entries.Length);
            else if (kb.enterKey.wasPressedThisFrame || kb.numpadEnterKey.wasPressedThisFrame || kb.spaceKey.wasPressedThisFrame)
                ActivateEntry(_selectedIndex);
        }

        private void AnimateEntries()
        {
            float dt = Time.unscaledDeltaTime * lerpSpeed;
            for (int i = 0; i < entries.Length; i++)
            {
                var e = entries[i];
                bool isSel = i == _selectedIndex;
                float targetX = isSel ? selectedSlideX : 0f;
                _currentSlide[i] = Mathf.Lerp(_currentSlide[i], targetX, dt);

                if (e.contentTransform != null)
                {
                    var p = e.contentTransform.anchoredPosition;
                    p.x = _currentSlide[i];
                    e.contentTransform.anchoredPosition = p;
                }

                if (e.label != null)
                    e.label.color = Color.Lerp(e.label.color, isSel ? selectedTextColor : normalTextColor, dt);

                if (e.dashLine != null)
                {
                    var c = e.dashLine.color;
                    c.a = Mathf.Lerp(c.a, isSel ? 1f : 0f, dt);
                    e.dashLine.color = c;
                }
            }
        }

        public void SelectIndex(int index)
        {
            if (entries.Length == 0) return;
            _selectedIndex = Mathf.Clamp(index, 0, entries.Length - 1);
        }

        public void ActivateEntry(int index)
        {
            SelectIndex(index);
            if (index < 0 || index >= entries.Length) return;
            string id = entries[index].id;

            switch (id)
            {
                case "continue":
                    ShowNotice("TIẾP TỤC HÀNH TRÌNH", "Chưa có dữ liệu lưu cũ.\nHãy chọn \"Hành trình mới\" ở Bước 4 sau khi phần Tạo nhân vật và Mở đầu được dựng xong.");
                    break;
                case "new_game":
                    ShowNotice("HÀNH TRÌNH MỚI", "Màn hình Tạo nhân vật (chọn ngoại hình, đặt tên, đặt tên chú chó Mực và chọn 1 trong 4 trường phái) sẽ được dựng ở Bước 4 sau khi bạn duyệt MainMenu.");
                    break;
                case "memories":
                    ShowNotice("KÝ ỨC", "Bộ sưu tập ký ức và nhật ký hành trình sẽ tự động mở khóa khi bạn bắt đầu phiêu lưu qua các vùng đất.");
                    break;
                case "settings":
                    CloseAllModals();
                    if (settingsPanel != null) settingsPanel.SetActive(true);
                    break;
                case "quit":
#if UNITY_EDITOR
                    UnityEditor.EditorApplication.isPlaying = false;
#else
                    Application.Quit();
#endif
                    break;
            }
        }

        private void ShowNotice(string title, string body)
        {
            CloseAllModals();
            if (noticeTitle != null) noticeTitle.text = title;
            if (noticeBody != null) noticeBody.text = body;
            if (noticePanel != null) noticePanel.SetActive(true);
        }

        public void CloseAllModals()
        {
            if (noticePanel != null) noticePanel.SetActive(false);
            if (settingsPanel != null) settingsPanel.SetActive(false);
        }

        private void OnVolumeChanged(float value)
        {
            AudioListener.volume = value;
            UpdateVolumeLabel(value);
        }

        private void UpdateVolumeLabel(float value)
        {
            if (volumeValueText != null)
                volumeValueText.text = Mathf.RoundToInt(value * 100f) + "%";
        }

        private void ToggleQuality()
        {
            _highQuality = !_highQuality;
            int idx = _highQuality ? Mathf.Max(0, QualitySettings.names.Length - 1) : 0;
            QualitySettings.SetQualityLevel(idx, true);
            UpdateQualityLabel();
        }

        private void UpdateQualityLabel()
        {
            if (qualityValueText != null)
                qualityValueText.text = _highQuality ? "CAO (URP)" : "VỪA";
        }
    }
}
