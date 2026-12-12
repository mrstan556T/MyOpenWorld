using UnityEngine;

namespace EchoesOfEden.Core
{
    /// <summary>
    /// Subtle organic wind sway for distant conifer trees in Play Mode.
    /// </summary>
    public class GentleWindSway : MonoBehaviour
    {
        [SerializeField] private float swayAngleDeg = 0.55f;
        [SerializeField] private float windSpeed = 0.75f;

        private Transform[] _trees;
        private Quaternion[] _baseRots;
        private float[] _phases;

        private void Start()
        {
            int count = transform.childCount;
            _trees = new Transform[count];
            _baseRots = new Quaternion[count];
            _phases = new float[count];
            for (int i = 0; i < count; i++)
            {
                var t = transform.GetChild(i);
                _trees[i] = t;
                _baseRots[i] = t.localRotation;
                _phases[i] = t.position.x * 0.27f + t.position.z * 0.19f;
            }
        }

        private void Update()
        {
            float time = Time.time * windSpeed;
            for (int i = 0; i < _trees.Length; i++)
            {
                if (_trees[i] == null) continue;
                float p = _phases[i];
                float gust = Mathf.Sin(time + p) * 0.65f + Mathf.Sin(time * 2.1f + p * 1.7f) * 0.35f;
                float pitch = gust * swayAngleDeg;
                float roll = Mathf.Cos(time * 0.85f + p) * swayAngleDeg * 0.6f;
                _trees[i].localRotation = _baseRots[i] * Quaternion.Euler(pitch, 0f, roll);
            }
        }
    }
}
