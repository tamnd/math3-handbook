---
title: Tóm tắt
source: content/S22-statistics/05-z-scores/summary.md
source_hash: "d76a7bcb"
translator: agent
reviewed_by: ""
---

1. Điểm z của một giá trị $x$ trong một dãy có trung bình $\bar{x}$ và độ lệch chuẩn $\sigma > 0$ là $z = \frac{x - \bar{x}}{\sigma}$, số độ lệch chuẩn mà giá trị nằm trên trung bình. Đi ngược từ $z$: $x = \bar{x} + z\sigma$.
2. Các điểm z của một dãy có trung bình 0 và độ lệch chuẩn 1. Điểm z không có đơn vị.
3. Sau một phép đổi đơn vị $y = ax + b$, trung bình là $a\bar{x} + b$ và độ lệch chuẩn là $|a|\sigma$. Các điểm z giữ nguyên khi $a > 0$ và đổi dấu khi $a < 0$.
4. Điểm z so sánh các giá trị từ các dãy khác nhau. Phép so sánh công bằng khi các dãy có hình dạng tương tự nhau, và dấu phải có cùng ý nghĩa trong cả hai dãy.
5. Dưới đường cong chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$, diện tích bên trái $x$ là $\Phi(z)$ với $z = \frac{x - \mu}{\sigma}$. Với một dãy gần chuẩn, diện tích này xấp xỉ tỉ lệ của dãy nằm dưới $x$.
6. Hạng bách phân vị của một giá trị là phần trăm của dãy nằm dưới nó. Một bách phân vị thứ $p$ của một dãy có ít nhất $p\%$ các giá trị nằm tại hoặc dưới nó và ít nhất $(100 - p)\%$ nằm tại hoặc trên nó.
7. Bách phân vị thứ $p$ của một đường cong chuẩn là $\mu + z_p\sigma$, trong đó $\Phi(z_p) = \frac{p}{100}$. Tìm $z_p$ bằng cách đọc ngược bảng của $\Phi$. Ngoài ra $z_{100 - p} = -z_p$.
8. Các tứ phân vị của một đường cong chuẩn là $\mu \pm 0.674\sigma$, khoảng tứ phân vị là $1.349\sigma$, và các ngưỡng ngoại lai của quy tắc $1.5 \times \text{IQR}$ nằm tại $\mu \pm 2.698\sigma$, với 0.7% nằm bên ngoài.
9. Một dãy gần chuẩn khi trung vị và các tứ phân vị của nó gần với $\bar{x}$ và $\bar{x} \pm 0.674\sigma$, và khi biểu đồ bách phân vị chuẩn của nó nằm gần một đường thẳng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $z$ | điểm z của một giá trị | @sec:zsc-scores |
| $z_p$ | bách phân vị thứ $p$ của đường cong chuẩn tắc | @sec:zsc-percentiles |
| $x_{(i)}$ | giá trị ở vị trí thứ $i$ của một dãy đã sắp thứ tự | @sec:zsc-checking |
