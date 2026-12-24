---
title: "Tóm tắt"
source: content/C6-signal-processing/03-discrete-fourier-transform/summary.md
source_hash: "5d66068b"
translator: agent
reviewed_by: ""
---

- Phần tử $X[k]$ ứng với tần số $\frac{kF}{N}$ và là một mẫu của biến đổi của tín hiệu cắt. Phép đệm số không cho thêm nhiều mẫu của cùng một đường cong (@prop:fftp-bins).
- Phép cắt làm mỗi âm trải ra theo biến đổi của cửa sổ (@prop:fftp-leakage). Cửa sổ Hann có các búp phụ dưới $-31$ dB so với đỉnh của nó, với cái giá là một búp chính rộng gấp đôi. Các cửa sổ côsin trộn các ngăn kề nhau (@prop:fftp-cosine-windows).
- Với $N = N_1 N_2$, phép biến đổi tách thành các biến đổi ngắn hơn với các hệ số xoay ở giữa (@thm:fftp-cooley-tukey). Chi phí có cỡ $N(p_1 + \dots + p_r)$ với các thừa số nguyên tố của $N$ (@alg:fftp-mixed). Một tín hiệu thực chỉ tốn một nửa (@prop:fftp-real).
- Mọi độ dài đều có một cách biến đổi với số phép toán cỡ $N \log N$, bằng một tích chập với một chirp (@thm:fftp-bluestein, @alg:fftp-bluestein).
- Một tín hiệu dài được lọc theo từng khối, và các đầu ra chồng lên nhau được cộng lại (@prop:fftp-overlap-add, @alg:fftp-overlap-add).
- Các ma trận tuần hoàn có dạng chéo trong cơ sở Fourier, và một ma trận Toeplitz là một khối của một ma trận tuần hoàn (@prop:fftp-toeplitz-product). Với tiền điều kiện của Strang, số bước của phương pháp gradient liên hợp không tăng theo $N$, nếu hàm sinh dương và thuộc đại số Wiener (@thm:fftp-circulant-preconditioner).
- Sai số tương đối của biến đổi cơ số 2 không quá khoảng $4.83\, u \log_2 N$ theo chuẩn 2, khi các hệ số xoay được làm tròn đúng (@thm:fftp-rounding).
- Các tung độ của nhiễu trắng Gauss độc lập, và giữa hai ngăn ở hai đầu, chúng có phân phối mũ với trung bình $\sigma^2$ với mọi $N$ (@thm:fftp-periodogram). Trung bình của $K$ đoạn rời nhau có phương sai $\frac{\sigma^4}{K}$ (@prop:fftp-averaging, @alg:fftp-welch).
- Tung độ lớn nhất trong 511 tung độ của nhiễu vượt quá $9.207\, \sigma^2$ với xác suất $0.05$, nếu biết $\sigma^2$ (@prop:fftp-largest-ordinate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X[k]$ | phần tử $k$ của biến đổi Fourier rời rạc của một bản ghi $x$, không có thừa số | @sec:fftp-opening |
| $\hat r$ | biến đổi của cửa sổ chữ nhật độ dài $N$ | @sec:fftp-windows |
| $\hat w$ | biến đổi của một hàm cửa sổ $w$ | @sec:fftp-windows |
| $T_N$ | ma trận Toeplitz $N \times N$ có các phần tử $t[j - k]$ | @sec:fftp-toeplitz |
| $C_N$ | ma trận tuần hoàn của Strang ứng với $T_N$ | @sec:fftp-toeplitz |
| $I[k]$ | tung độ $k$ của chu kỳ đồ | @sec:fftp-periodogram |
