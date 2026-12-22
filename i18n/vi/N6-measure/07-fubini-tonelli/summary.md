---
title: Tóm tắt
source: content/N6-measure/07-fubini-tonelli/summary.md
source_hash: "7894f6b6"
translator: agent
reviewed_by: ""
---

- Các hình chữ nhật đo được $A \times B$ sinh ra σ-đại số tích $\mathcal{A} \otimes \mathcal{B}$ (@def:fub-product-sigma). Các tập Borel của mặt phẳng là $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$ (@prop:fub-borel-plane). Mỗi lát cắt $E_x$ hoặc $E^y$ của một tập đo được, và mỗi lát cắt của một hàm đo được, đều đo được (@def:fub-section, @prop:fub-sections).
- Với $\mu$ và $\nu$ σ-hữu hạn, các lát $\nu(E_x)$ và $\mu(E^y)$ đo được, và hai cách cộng chúng cho cùng một số (@thm:fub-product-measure). Số này là độ đo tích $(\mu \otimes \nu)(E)$, độ đo duy nhất với $(\mu \otimes \nu)(A \times B) = \mu(A) \nu(B)$ (@def:fub-product-measure). Trên các tập Borel, $m \otimes m = m_2$.
- Định lý Tonelli: với một hàm đo được $f \ge 0$, tích phân kép và cả hai tích phân lặp bằng nhau, trong $[0, \infty]$ (@thm:fub-tonelli). Định lý Fubini: điều tương tự đúng cho một hàm $f$ khả tích, trong đó các tích phân bên trong tồn tại tại hầu hết mọi điểm (@thm:fub-fubini). Cách thường dùng là Tonelli cho $|f|$, rồi Fubini cho $f$. Với các độ đo đầy đủ và bổ sung của tích, điều tương tự đúng cho hầu hết mọi lát cắt (@thm:fub-complete).
- Mỗi điều kiện đều cần thiết. Một chuỗi kép và một hàm trên hình vuông đơn vị có các tổng lặp và tích phân lặp bằng $1$ và $0$, và bằng $\frac{\pi}{4}$ và $-\frac{\pi}{4}$ (@prop:fub-double-series, @prop:fub-bad-function, @alg:fub-double-series). Độ đo đếm trên $[0, 1]$ không σ-hữu hạn, và khi đó đường chéo có hai diện tích.
- Công thức bánh nhiều tầng $\int f \, d\mu = \int_0^\infty \mu\{f > t\} \, dt$ tính một tích phân từ độ đo của các tập $\{f > t\}$ (@prop:fub-layer-cake). Tích chập $f * g$ của các hàm khả tích là khả tích, với $\int f * g = \int f \int g$ (@def:fub-convolution, @prop:fub-convolution-l1). Định lý Tonelli cũng cho $\int e^{-x^2} \, dx = \sqrt\pi$ mà không cần tọa độ cực (@ex:fub-gaussian).
- Phân phối đồng thời của các biến ngẫu nhiên độc lập là tích các phân phối của chúng. Các chữ số nhị phân của một điểm đều là những đồng xu cân đối độc lập (@thm:fub-binary-digits), và việc chia các chữ số cho một dãy các biến độc lập với phân phối bất kỳ (@prop:fub-independent-sequences, @alg:fub-digits). Công thức đuôi $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt$ đúng với mọi $X \ge 0$ (@prop:fub-tail-formula, @sec:fub-link-p1).
- Chứng minh của Etemadi cho luật mạnh số lớn với các biến độc lập từng đôi có cùng một phân phối và kỳ vọng hữu hạn (@thm:fub-strong-law). Nó dùng phép cắt cụt, bất đẳng thức Chebyshev dọc theo $k_n = \lfloor \alpha^n \rfloor$, bổ đề Borel và Cantelli, và các tổng đơn điệu. Vậy hầu hết mọi số đều chuẩn tắc (@sec:fub-strong-law).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{A} \otimes \mathcal{B}$ | σ-đại số tích, sinh bởi các hình chữ nhật đo được | @sec:fub-rectangles |
| $E_x$, $E^y$ | lát cắt thẳng đứng tại $x$ và lát cắt nằm ngang tại $y$ của một tập $E$ trong $X \times Y$ | @sec:fub-rectangles |
| $f_x$, $f^y$ | các lát cắt $y \mapsto f(x, y)$ và $x \mapsto f(x, y)$ của một hàm $f$ trên $X \times Y$ | @sec:fub-rectangles |
| $\mu \otimes \nu$ | độ đo tích của hai độ đo σ-hữu hạn | @sec:fub-product-measure |
| $f * g$ | tích chập của hai hàm khả tích trên $\mathbb{R}^n$ | @sec:fub-uses |
| $d_k(x)$ | chữ số nhị phân thứ $k$ của một số $x \in [0, 1)$ | @sec:fub-link-p1 |
