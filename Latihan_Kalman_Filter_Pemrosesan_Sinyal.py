"""
Kalman Filter untuk Mengurangi Noise pada Sinyal

Pertemuan 6 - Pemrosesan Sinyal
Dosen: Nanang Susanto, S.Kom., M.Kom

Implementasi Kalman Filter untuk membersihkan noise dari sinyal sinus.
"""

import numpy as np
import matplotlib.pyplot as plt


def generate_noisy_signal(duration=10, samples=200, noise_std=0.3, seed=0):
    """
    Membuat sinyal sinus dengan noise.

    Parameters:
    -----------
    duration : float
        Durasi sinyal dalam detik
    samples : int
        Jumlah sampel
    noise_std : float
        Standar deviasi dari Gaussian noise
    seed : int
        Seed untuk reproduksibilitas

    Returns:
    --------
    time : ndarray
        Array waktu
    true_signal : ndarray
        Sinyal asli (sinus murni)
    noisy_signal : ndarray
        Sinyal dengan noise
    """
    np.random.seed(seed)
    time = np.linspace(0, duration, samples)
    true_signal = np.sin(time)
    noise = np.random.normal(0, noise_std, size=time.shape)
    noisy_signal = true_signal + noise

    return time, true_signal, noisy_signal


def kalman_filter(measurements, Q=1e-5, R=0.01, x_init=0.0, P_init=1.0):
    """
    Implementasi Kalman Filter 1D sederhana.

    Parameters:
    -----------
    measurements : ndarray
        Array dari pengukuran (sinyal ber-noise)
    Q : float
        Process variance (variasi sistem)
    R : float
        Measurement variance (variasi pengukuran)
    x_init : float
        Estimasi state awal
    P_init : float
        Error covariance awal

    Returns:
    --------
    estimates : ndarray
        Array dari estimasi state
    """
    x_est = x_init
    P = P_init
    estimates = []

    for z in measurements:
        # Langkah Prediksi
        x_pred = x_est
        P_pred = P + Q

        # Langkah Update
        K = P_pred / (P_pred + R)  # Kalman Gain
        x_est = x_pred + K * (z - x_pred)
        P = (1 - K) * P_pred

        estimates.append(x_est)

    return np.array(estimates)


def plot_results(time, true_signal, noisy_signal, filtered_signal):
    """
    Visualisasi hasil filtering.

    Parameters:
    -----------
    time : ndarray
        Array waktu
    true_signal : ndarray
        Sinyal asli
    noisy_signal : ndarray
        Sinyal dengan noise
    filtered_signal : ndarray
        Sinyal hasil Kalman Filter
    """
    plt.figure(figsize=(12, 6))
    plt.plot(time, true_signal, label='Sinyal Asli', linewidth=2, color='green')
    plt.plot(time, noisy_signal, label='Sinyal dengan Noise', alpha=0.5, color='red')
    plt.plot(time, filtered_signal, label='Hasil Kalman Filter', linewidth=2, color='blue')
    plt.title('Filter Noise Menggunakan Kalman Filter', fontsize=14, fontweight='bold')
    plt.xlabel('Waktu (detik)')
    plt.ylabel('Amplitudo')
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def main():
    """
    Fungsi utama untuk menjalankan demonstrasi Kalman Filter.
    """
    # Parameter
    DURATION = 10
    SAMPLES = 200
    NOISE_STD = 0.3
    Q = 1e-5    # Process variance
    R = 0.1**2  # Measurement variance

    # Generate sinyal dengan noise
    time, true_signal, noisy_signal = generate_noisy_signal(
        duration=DURATION,
        samples=SAMPLES,
        noise_std=NOISE_STD
    )

    # Terapkan Kalman Filter
    filtered_signal = kalman_filter(noisy_signal, Q=Q, R=R)

    # Visualisasi hasil
    plot_results(time, true_signal, noisy_signal, filtered_signal)

    # Hitung Mean Squared Error
    mse_noisy = np.mean((true_signal - noisy_signal) ** 2)
    mse_filtered = np.mean((true_signal - filtered_signal) ** 2)

    print("=" * 50)
    print("HASIL ANALISIS KALMAN FILTER")
    print("=" * 50)
    print(f"MSE Sinyal Ber-noise  : {mse_noisy:.6f}")
    print(f"MSE Hasil Filter      : {mse_filtered:.6f}")
    print(f"Peningkatan (%)       : {((mse_noisy - mse_filtered) / mse_noisy * 100):.2f}%")
    print("=" * 50)


if __name__ == "__main__":
    main()
