using UnityEngine;

namespace EchoesOfEden.Core
{
    /// <summary>
    /// Smoothly fades in the MainMenu lullaby track on entry and loops seamlessly.
    /// Master volume in Settings scales AudioListener.volume cleanly.
    /// </summary>
    [RequireComponent(typeof(AudioSource))]
    public class MenuMusicFader : MonoBehaviour
    {
        [SerializeField] private float targetVolume = 0.62f;
        [SerializeField] private float fadeInSeconds = 2.5f;

        private AudioSource _source;
        private float _elapsed;

        private void Awake()
        {
            _source = GetComponent<AudioSource>();
            _source.volume = 0f;
            _source.loop = true;
            _source.spatialBlend = 0f;
            if (_source.clip != null && !_source.isPlaying)
                _source.Play();
        }

        private void Update()
        {
            if (_source == null || _source.clip == null) return;
            if (_elapsed < fadeInSeconds)
            {
                _elapsed += Time.unscaledDeltaTime;
                float t = Mathf.Clamp01(_elapsed / Mathf.Max(0.01f, fadeInSeconds));
                _source.volume = Mathf.SmoothStep(0f, targetVolume, t);
            }
        }
    }
}
