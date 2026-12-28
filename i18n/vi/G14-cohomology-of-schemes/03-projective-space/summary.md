---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/03-projective-space/summary.md
source_hash: "22c599fa"
translator: agent
reviewed_by: ""
---

- Phức Čech của $\mathcal{O}(m)$ là tổng của các phức $C_{N(a)}^\bullet$, lấy trên các đơn thức $x^a$. Chỉ các trường hợp $N(a) = \varnothing$ và $N(a) = \{0, \dots, n\}$ cho đối đồng điều khác không (@thm:cpsp-cohomology).
- Vậy $H^0(\mathbb{P}^n_A, \mathcal{O}(m))$ có một cơ sở là các đơn thức bậc $m$, $H^n$ có một cơ sở là các đơn thức có mọi số mũ âm, và mọi nhóm khác bằng $0$. Điều này đúng trên mọi vành $A$ và giao hoán với phép đổi cơ sở.
- Đặc trưng Euler của $\mathcal{O}(m)$ là $\binom{m+n}{n}$, xem như một đa thức theo $m$ (@cor:cpsp-numbers).
- Tích $H^0(\mathcal{O}(m)) \times H^n(\mathcal{O}(-m-n-1)) \to A\eta$ là hoàn hảo (@thm:cpsp-pairing). Khi lấy $\omega$ thay cho $\mathcal{O}(-n-1)$, có một ánh xạ vết không phụ thuộc vào các tọa độ (@prop:cpsp-trace).
- Với một giao đầy đủ $X$ có số chiều $D \geq 1$, chỉ $H^0$ và $H^D$ của $\mathcal{O}_X(m)$ có thể khác $0$, và mọi dạng thuần nhất trên $X$ đến từ $\mathbb{P}^n$ (@thm:cpsp-intersection). Vậy $X$ liên thông (@cor:cpsp-connected).
- Công thức Bott: số $h^q(\Omega^p(m))$ khác $0$ chỉ khi $q = 0$ và $m > p$, khi $q = p$ và $m = 0$, hoặc khi $q = n$ và $m < p - n$ (@thm:cpsp-bott).
- Mỗi phân thớ vectơ trên $\mathbb{P}^1_k$ là một tổng các phân thớ đường, duy nhất sai khác thứ tự (@thm:cpsp-splitting). Các phép biến đổi hàng và cột trên ma trận chuyển cho ta tìm được kiểu phân rã (@cor:cpsp-matrix).
- Trên $\mathbb{P}^n_k$, một phân thớ là một tổng các phân thớ đường khi và chỉ khi các nhóm $H^i(\mathcal{E}(m))$ với $0 < i < n$ đều bằng $0$ (@thm:cpsp-horrocks).
- Với $\pi : \mathbb{P}(\mathcal{E}) \to Y$, ta có $\pi_\ast\mathcal{O}(m) = \operatorname{Sym}^m\mathcal{E}$, và ảnh trực tiếp duy nhất còn lại của $\mathcal{O}(m)$ là $R^{r-1}\pi_\ast\mathcal{O}(m)$ (@thm:cpsp-projective-bundle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h^i(\mathcal{F})$ | số chiều của $H^i(X, \mathcal{F})$ trên trường $k$ | @sec:cpsp-opening |
| $N(a)$ | tập các vị trí $j$ có $a_j < 0$ | @sec:cpsp-cohomology |
| $C_N^\bullet$ | phần của phức Čech ứng với các đơn thức có $N(a) = N$ | @sec:cpsp-cohomology |
| $\chi(\mathcal{O}(m))$ | đặc trưng Euler $\sum_i (-1)^ih^i(\mathcal{O}(m))$ | @sec:cpsp-cohomology |
| $\eta$ | lớp của $\frac{1}{x_0 \cdots x_n}$ trong $H^n(\mathcal{O}(-n-1))$ | @sec:cpsp-pairing |
| $\sigma$ | dạng vi phân $\sum_i (-1)^ix_i\,dx_0 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_n$ | @sec:cpsp-pairing |
| $t$ | ánh xạ vết $H^n(P, \omega) \to A$, và $x_1/x_0$ trong Mục 3.6 | @sec:cpsp-pairing |
| $\Omega^p$ | bó $\Lambda^p\Omega_{P/A}$ gồm các dạng vi phân bậc $p$ | @sec:cpsp-pairing |
| $\mathcal{K}_p$ | bó $\Lambda^pV \otimes \mathcal{O}(-p)$ của phức Koszul | @sec:cpsp-bott |
| $\operatorname{Sym}^m\mathcal{E}$ | lũy thừa đối xứng của một bó tự do địa phương | @sec:cpsp-projective-bundles |
