---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/summary.md
source_hash: "c7c7b684"
translator: agent
reviewed_by: ""
---

- Với một ma trận $G$ cỡ $k \times d$ gồm các phần tử chuẩn tắc độc lập và $f(x) = Gx/\sqrt k$, ta có $\lVert f(x) \rVert^2 = \lVert x \rVert^2 Y/k$ với $Y \sim \chi^2(k)$, và $\mathbb{E}[e^{sY}] = (1 - 2s)^{-k/2}$ với $s < \frac12$ (@eq:dimr-length, @eq:dimr-mgf).
- Với $D = \varepsilon^2/2 - \varepsilon^3/3$, cả hai đuôi $\mathbb{P}(Y \ge (1 + \varepsilon)k)$ và $\mathbb{P}(Y \le (1 - \varepsilon)k)$ đều nhiều nhất là $e^{-kD/2}$ (@lem:dimr-chi-square).
- Bổ đề của Johnson và Lindenstrauss: $k \ge 4 \ln n/D$ hàng giữ mọi bình phương khoảng cách giữa $n$ điểm trong phạm vi các thừa số $1 \pm \varepsilon$ với xác suất ít nhất là $1/n$, và $k \ge 6 \ln n/D$ hàng làm được như vậy với xác suất ít nhất là $1 - 1/n$ (@thm:dimr-jl). Số $k$ không phụ thuộc vào $d$.
- Một ma trận gồm các dấu ngẫu nhiên cũng tốt như vậy. Đuôi trên suy ra từ $\mathbb{E}[Q^{2m}] \le \mathbb{E}[N^{2m}]$, và đuôi dưới suy ra từ $\mathbb{E}[Q^4] \le 3$ (@thm:dimr-achlioptas).
- Một ánh xạ như vậy giữ các tích trong của các vectơ có độ dài nhiều nhất là $1$ trong phạm vi $\pm\varepsilon$ (@prop:dimr-inner-product), và giữ cosin của góc giữa hai vectơ đơn vị trong phạm vi $\pm 2\varepsilon/(1 - \varepsilon)$. Với các tích trong của $n = 10^3$ điểm, nó cần $6516$, $1755$ và $365$ hàng cho $\varepsilon = 0.1$, $0.2$ và $0.5$ (@sec:dimr-keeps).
- Bài toán láng giềng gần xấp xỉ đòi một điểm nằm trong khoảng cách $cr$ tính từ truy vấn khi có một điểm nằm trong khoảng cách $r$ (@def:dimr-ann). Một họ là nhạy $(r, cr, p_1, p_2)$ nếu các điểm gần xung đột với xác suất ít nhất là $p_1$ và các điểm xa xung đột với xác suất nhiều nhất là $p_2$; số mũ của họ là $\rho = \ln(1/p_1)/\ln(1/p_2)$ (@def:dimr-lsh).
- Với $k = \lceil \log_{1/p_2} n \rceil$ và $L = \lceil n^\rho/p_1 \rceil$, $L$ bảng băm trả lời một truy vấn bằng nhiều nhất $4L$ phép tính khoảng cách và thành công với xác suất lớn hơn $0.38$; một điểm được trả về luôn nằm trong khoảng cách $cr$ (@thm:dimr-lsh, @alg:dimr-lsh-query).
- Phép lấy mẫu bit là nhạy $(r, cr, 1 - r/d, 1 - cr/d)$ với khoảng cách Hamming, với $\rho \le 1/c$ (@prop:dimr-bit-sampling).
- MinHash xung đột với xác suất $J(A, B)$, độ tương đồng Jaccard (@prop:dimr-minhash). SimHash tách hai vectơ hợp với nhau góc $\theta$ với xác suất $\theta/\pi$ (@prop:dimr-simhash).
- Tính đến ngày 2026-12-29, cận $k = O(\varepsilon^{-2} \log n)$ là tối ưu với mọi ánh xạ khi $1/\min\{n, d\}^{0.4999} < \varepsilon < 1$, theo Larsen và Nelson (@sec:dimr-known).
- Tính đến ngày 2026-12-29, phép lấy mẫu bit, MinHash và họ của Andoni và Indyk là tối ưu, sai khác các số hạng dần tới $0$, trong số các họ nhạy địa phương không phụ thuộc dữ liệu (@sec:dimr-known). Điều này đúng với một bán kính $r$ phù hợp và với các họ có $p_2$ không nhỏ theo hàm mũ của $d$. Phép băm phụ thuộc dữ liệu làm tốt hơn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D$ | số $\varepsilon^2/2 - \varepsilon^3/3$ trong các cận của $k$ | @sec:dimr-jl |
| $f(x)$ | ảnh $Gx/\sqrt k$ hoặc $Rx/\sqrt k$ của một điểm $x$ | @sec:dimr-jl |
| $Y$ | tổng $Z_1^2 + \dots + Z_k^2$ các bình phương của các số chuẩn tắc độc lập | @sec:dimr-jl |
| $Q$ | tổng $r_1 x_1 + \dots + r_d x_d$ với các dấu ngẫu nhiên $r_j$ | @sec:dimr-achlioptas |
| $\rho$ | số mũ $\ln(1/p_1)/\ln(1/p_2)$ của một họ nhạy địa phương | @sec:dimr-lsh |
| $g_j(p)$ | khóa $(h_1(p), \dots, h_k(p))$ của điểm $p$ trong bảng băm $j$ | @sec:dimr-lsh |
| $J(A, B)$ | độ tương đồng Jaccard $\lvert A \cap B \rvert/\lvert A \cup B \rvert$ | @sec:dimr-minhash |
| $h_g(x)$ | giá trị SimHash, bằng $1$ nếu $\langle g, x \rangle \ge 0$ và bằng $0$ nếu không | @sec:dimr-minhash |
