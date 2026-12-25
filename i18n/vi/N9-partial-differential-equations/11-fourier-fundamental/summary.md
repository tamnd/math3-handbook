---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/11-fourier-fundamental/summary.md
source_hash: "401bb9f2"
translator: agent
reviewed_by: ""
---

- Phép biến đổi đưa $P(\partial)u = f$ thành phép chia cho ký hiệu $P(2\pi i\xi)$. Các không điểm thực của ký hiệu và các nghiệm tăng nhanh là những trở ngại (@sec:pfs-opening).
- Hàm bằng nhân nhiệt khi $t > 0$ và bằng $0$ khi $t \le 0$ là một nghiệm cơ bản tiến của $\partial_t - \Delta$ (@prop:pfs-heat). Đó là nghiệm cơ bản tiến ôn hòa duy nhất, nhưng không phải là nghiệm cơ bản tiến duy nhất.
- Khi $n = 1, 2, 3$, các nhân sóng lần lượt là một mật độ hằng, một mật độ vô hạn ở mép, và một mặt cầu. Chúng có cùng một biến đổi (@thm:pfs-wave). Phân bố $W$ là nghiệm cơ bản tiến duy nhất của $\Box$ (@prop:pfs-forward).
- Khi $n \ge 3$, tích phân của nhân nhiệt trên mọi thời gian là $\Phi$, với $-\Delta\Phi = \delta$ (@prop:pfs-laplace).
- Hàm $\frac{e^{ik|x|}}{4\pi|x|}$ là một nghiệm cơ bản của $-\Delta - k^2$ trên $\mathbb{R}^3$. Điều kiện Sommerfeld chọn ra đúng nghiệm đi ra (@prop:pfs-helmholtz).
- Mỗi $P(\partial)$ với $P \ne 0$ có một nghiệm cơ bản, cho bởi một công thức tường minh (@thm:pfs-malgrange).
- Toán tử $P(\partial)$ là hypoelliptic khi và chỉ khi nó có một nghiệm cơ bản trơn ngoài $0$ (@thm:pfs-hypoelliptic). Toán tử Laplace và toán tử nhiệt là hypoelliptic, còn toán tử sóng thì không.
- Các đỉnh sóng đi với tốc độ $\frac{\omega}{|k|}$ và các bó sóng đi với vận tốc $\nabla\omega$ (@def:pfs-dispersion). Với Klein-Gordon, số thứ nhất lớn hơn $1$ và số thứ hai nhỏ hơn $1$ (@prop:pfs-klein-gordon).
- Chương trình giải tuần hoàn chính xác theo thời gian, và với dữ kiện trên toàn đường thẳng, chu kỳ gây ra sai số (@alg:pfs-spectral).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(\partial)$ | toán tử vi phân có các hệ số hằng của đa thức $P$ | @sec:pfs-opening |
| $\Box$ | toán tử sóng với tốc độ 1, đạo hàm cấp hai theo $t$ trừ toán tử Laplace theo $x$ | @sec:pfs-wave |
| $S_t(\xi)$ | $\sin(2\pi t \lvert \xi \rvert)/(2\pi \lvert \xi \rvert)$, biến đổi của nhân sóng | @sec:pfs-wave |
| $W_t$ | nhân sóng tại thời điểm $t$, một độ đo dương trên $\mathbb{R}^n$ | @sec:pfs-wave |
| $W$ | nghiệm cơ bản tiến của toán tử sóng | @sec:pfs-wave |
| $E_k$ | nghiệm đi ra $e^{ik \lvert x \rvert}/(4\pi \lvert x \rvert)$ của phương trình Helmholtz với một nguồn điểm | @sec:pfs-helmholtz |
| $P_m$ | phần bậc $m$ của một đa thức $P$ bậc $m$ | @sec:pfs-malgrange |
| $\omega(k)$ | tần số của một sóng phẳng có vectơ sóng $k$ | @sec:pfs-dispersion |
