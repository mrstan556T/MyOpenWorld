using UnityEngine;

namespace EchoesOfEden.Core
{
    /// <summary>
    /// Applies a calm, soulful posture override to Mực in LateUpdate after IdleBreathing evaluates.
    /// </summary>
    public class MucMenuPose : MonoBehaviour
    {
        [SerializeField] private float jawClosePitchDeg = 12f;
        [SerializeField] private float neckTurnYawDeg = 9f;
        [SerializeField] private float headTurnYawDeg = 7f;
        [SerializeField] private float headBreathSwayDeg = 1.6f;

        private Transform _neck;
        private Transform _head;
        private Transform _jaw;
        private Transform _tongue;
        private Transform _leftEar;

        private void Awake()
        {
            foreach (var t in GetComponentsInChildren<Transform>(true))
            {
                switch (t.name)
                {
                    case "DEF-spine.010": _neck = t; break;
                    case "DEF-spine.011": _head = t; break;
                    case "DEF-jaw": _jaw = t; break;
                    case "DEF-tongue": _tongue = t; break;
                    case "DEF-Border-collie_ear01.L": _leftEar = t; break;
                }
            }
        }

        private void LateUpdate()
        {
            float sway = Mathf.Sin(Time.time * 0.75f) * headBreathSwayDeg;

            if (_neck != null)
                _neck.localRotation *= Quaternion.Euler(2f, neckTurnYawDeg, 0f);

            if (_head != null)
                _head.localRotation *= Quaternion.Euler(1.5f + sway * 0.5f, headTurnYawDeg + sway, -2f);

            if (_jaw != null)
                _jaw.localRotation *= Quaternion.Euler(-jawClosePitchDeg, 0f, 0f);

            if (_tongue != null)
                _tongue.localScale = new Vector3(0.65f, 0.65f, 0.55f);

            if (_leftEar != null)
                _leftEar.localRotation *= Quaternion.Euler(10f, 0f, 6f);
        }
    }
}
