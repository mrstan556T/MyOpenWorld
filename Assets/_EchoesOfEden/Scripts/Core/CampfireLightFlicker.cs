using UnityEngine;

namespace EchoesOfEden.Core
{
    /// <summary>
    /// Subtle organic firelight intensity, ember bed & burning log emission pulse, and micro-position flicker.
    /// </summary>
    [RequireComponent(typeof(Light))]
    public class CampfireLightFlicker : MonoBehaviour
    {
        [SerializeField] private float baseIntensity = 3.85f;
        [SerializeField] private float intensityAmplitude = 0.78f;
        [SerializeField] private float flickerSpeed = 6.5f;
        [SerializeField] private float positionJitter = 0.03f;

        [Header("Sympathetic Fire Targets")]
        [SerializeField] private Light secondaryFillLight;
        [SerializeField] private float fillBaseIntensity = 1.0f;
        [SerializeField] private Renderer emberRenderer;
        [SerializeField] private Color baseEmberEmission = new Color(2.8f, 0.95f, 0.25f, 1f);
        [SerializeField] private Renderer[] burningLogRenderers;
        [SerializeField] private Color baseLogEmission = new Color(3.4f, 1.15f, 0.25f, 1f);
        [SerializeField] private Renderer[] coalChunkRenderers;
        [SerializeField] private Color baseCoalEmission = new Color(3.2f, 1.0f, 0.22f, 1f);

        private Light _light;
        private Vector3 _baseLocalPos;
        private float _seed;
        private Material _emberMat;
        private Material _sharedLogMat;
        private Material _sharedCoalMat;
        private static readonly int EmissionColorId = Shader.PropertyToID("_EmissionColor");

        private void Awake()
        {
            _light = GetComponent<Light>();
            _baseLocalPos = transform.localPosition;
            _seed = Random.Range(0f, 100f);
            if (emberRenderer != null) _emberMat = emberRenderer.material;
            _sharedLogMat = CreateSharedGroupMaterial(burningLogRenderers);
            _sharedCoalMat = CreateSharedGroupMaterial(coalChunkRenderers);
        }

        private static Material CreateSharedGroupMaterial(Renderer[] renderers)
        {
            if (renderers == null || renderers.Length == 0 || renderers[0] == null)
                return null;

            Material shared = renderers[0].material;
            for (int i = 1; i < renderers.Length; i++)
            {
                if (renderers[i] != null)
                    renderers[i].sharedMaterial = shared;
            }
            return shared;
        }

        private void Update()
        {
            float t = Time.time * flickerSpeed + _seed;
            float n1 = Mathf.PerlinNoise(t, 0.37f);
            float n2 = Mathf.PerlinNoise(t * 2.1f, 4.19f);
            float combined = (n1 * 0.65f + n2 * 0.35f) * 2f - 1f;

            _light.intensity = Mathf.Max(0.4f, baseIntensity + combined * intensityAmplitude);

            if (secondaryFillLight != null)
                secondaryFillLight.intensity = Mathf.Max(0.2f, fillBaseIntensity + combined * 0.14f);

            float pulse = 0.84f + 0.32f * (n1 * 0.7f + n2 * 0.3f);
            if (_emberMat != null)
                _emberMat.SetColor(EmissionColorId, baseEmberEmission * pulse);

            if (_sharedLogMat != null)
                _sharedLogMat.SetColor(EmissionColorId, baseLogEmission * (0.86f + 0.30f * n2));

            if (_sharedCoalMat != null)
                _sharedCoalMat.SetColor(EmissionColorId, baseCoalEmission * (0.82f + 0.34f * (n1 * 0.45f + n2 * 0.55f)));

            float dx = (Mathf.PerlinNoise(t * 1.4f, 11.2f) - 0.5f) * 2f * positionJitter;
            float dy = (Mathf.PerlinNoise(t * 1.7f, 23.8f) - 0.5f) * 2f * positionJitter;
            float dz = (Mathf.PerlinNoise(t * 1.3f, 37.5f) - 0.5f) * 2f * positionJitter;
            transform.localPosition = _baseLocalPos + new Vector3(dx, dy, dz);
        }
    }
}
