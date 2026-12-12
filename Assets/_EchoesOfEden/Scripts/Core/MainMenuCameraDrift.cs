using UnityEngine;

namespace EchoesOfEden.Core
{
    /// <summary>
    /// Gentle breathing parallax camera sway for the MainMenu 3D sunset scene.
    /// </summary>
    public class MainMenuCameraDrift : MonoBehaviour
    {
        [SerializeField] private Vector3 positionAmplitude = new Vector3(0.055f, 0.035f, 0.025f);
        [SerializeField] private Vector2 rotationAmplitudeDeg = new Vector2(0.35f, 0.55f);
        [SerializeField] private float cycleSpeed = 0.22f;

        private Vector3 _basePos;
        private Quaternion _baseRot;

        private void Start()
        {
            _basePos = transform.localPosition;
            _baseRot = transform.localRotation;
        }

        private void LateUpdate()
        {
            float t = Time.time * cycleSpeed;
            Vector3 offset = new Vector3(
                Mathf.Sin(t * 0.85f) * positionAmplitude.x,
                Mathf.Sin(t * 1.15f + 1.1f) * positionAmplitude.y,
                Mathf.Cos(t * 0.65f) * positionAmplitude.z
            );
            transform.localPosition = _basePos + offset;

            float pitch = Mathf.Sin(t * 0.9f + 0.5f) * rotationAmplitudeDeg.x;
            float yaw = Mathf.Cos(t * 0.7f) * rotationAmplitudeDeg.y;
            transform.localRotation = _baseRot * Quaternion.Euler(pitch, yaw, 0f);
        }
    }
}
