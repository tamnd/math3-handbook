---
title: "Tóm tắt"
source: content/N12-spectral-theory/10-schrodinger-operators/summary.md
source_hash: "4d32a514"
translator: agent
reviewed_by: ""
---

- Trên $\mathcal{S}(\mathbb{R})$, $a = (x + \frac{d}{dx})/\sqrt 2$ và $a^*$ thỏa mãn $[a, a^*] = 1$ và $-\frac{d^2}{dx^2} + x^2 = 2a^*a + 1$ (@prop:schr-ladder). Bao đóng có phổ $\{ 2n + 1 \}$, gồm các trị riêng đơn với các hàm Hermite $\varphi_n$ là các vectơ riêng (@cor:schr-oscillator-spectrum).
- Nhân nhiệt của dao động tử được cho bởi công thức Mehler (@thm:schr-mehler), và vết của $e^{-t\bar H}$ là $1/(2 \sinh t)$ (@prop:schr-mehler-trace).
- Dạng Weyl của các hệ thức giao hoán chính tắc (@def:schr-ccr) có một nghiệm bất khả quy duy nhất, sai khác một tương đương unita. Trong $\mathbb{R}^n$, dao động tử có các trị riêng $2N + n$ với các bội $\binom{N + n - 1}{n - 1}$ (@prop:schr-oscillator-n).
- Không gian $L^2(S^2)$ là tổng trực giao của các không gian $\mathcal{H}_\ell$ gồm các hàm điều hòa cầu, có số chiều $2\ell + 1$ (@thm:schr-spherical-harmonics). Một toán tử xuyên tâm tác động lên $r^{-1} u(r) Y(\omega)$ qua $\tau_\ell = -\frac{d^2}{dr^2} + \frac{\ell(\ell + 1)}{r^2} + v(r)$ (@prop:schr-radial-reduction).
- Ta có $-\Delta - 1/|x| \ge -\frac14$, với trạng thái cơ bản $e^{-|x|/2}$ (@prop:schr-ground-state). Các trị riêng là $-1/(4n^2)$ với các bội $n^2$, và phổ cốt yếu là $[0, \infty)$ (@thm:schr-hydrogen).
- Một vectơ riêng thỏa mãn $2\langle \psi, -\Delta\psi \rangle = \langle \psi, (x \cdot \nabla V) \psi \rangle$ (@thm:schr-virial), và một thế thuần nhất bậc $-\beta$, $0 < \beta < \frac32$, không có trị riêng nào trong $[0, \infty)$ (@cor:schr-no-positive).
- Ta có $-\Delta - Z/|x| \ge -Z^2/4$; các hằng số của định lý Kato cho một cận kém hơn với $V \in L^2 + L^\infty$, và bất đẳng thức Lieb-Thirring chặn tổng của các trị riêng âm (@sec:schr-stability).
- Sai phân hữu hạn và phép chia đôi Sturm cho các mức của hiđrô, với sai số $h^2/(64n^4)$ khi $\ell = 0$ (@alg:schr-radial-eigen), và một hệ thức truy hồi ba số hạng cho các hàm Hermite (@alg:schr-hermite).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a$ | toán tử hủy hạt | @sec:schr-ladder |
| $a^*$ | toán tử sinh hạt, toán tử liên hợp của $a$ | @sec:schr-ladder |
| $\varphi_n$ | hàm Hermite thứ $n$ | @sec:schr-ladder |
| $g_s$ | hàm sinh của các hàm Hermite | @sec:schr-mehler |
| $K_t(x, y)$ | nhân của $e^{-t\bar H}$, nhân Mehler | @sec:schr-mehler |
| $P$, $Q$ | động lượng và vị trí, một cặp thỏa mãn các hệ thức Weyl | @sec:schr-ccr |
| $P_\ell$ | các đa thức thuần nhất bậc $\ell$ trên $\mathbb{R}^3$ | @sec:schr-radial |
| $h_\ell$ | các đa thức điều hòa trong $P_\ell$ | @sec:schr-radial |
| $\mathcal{H}_\ell$ | các hàm điều hòa cầu bậc $\ell$ | @sec:schr-radial |
| $Y_{\ell m}$ | một cơ sở trực chuẩn của $\mathcal{H}_\ell$ | @sec:schr-radial |
| $W$ | ánh xạ unita của phép đưa về phần xuyên tâm | @sec:schr-radial |
| $\tau_\ell$ | toán tử xuyên tâm ứng với mômen động lượng $\ell$ | @sec:schr-radial |
| $u_{n\ell}$, $v_{n\ell}$ | hàm riêng xuyên tâm và thừa số đa thức của nó | @sec:schr-hydrogen |
| $\psi_{n\ell m}$ | một vectơ riêng của hiđrô | @sec:schr-hydrogen |
| $T$ | động năng của một vectơ riêng | @sec:schr-virial |
