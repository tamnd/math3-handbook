---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/summary.md
source_hash: "cd61f782"
translator: agent
reviewed_by: ""
---

- Đối đồng điều de Rham đại số của một lược đồ trơn là siêu đối đồng điều của phức $\Omega^\bullet_X$ (@def:adrc-de-rham). Phức Čech toàn phần của một phủ afin hữu hạn tính được nó, và với $X$ afin, chỉ cần các dạng toàn cục là đủ (@prop:adrc-cech).
- Trong đặc số $0$, tích với $\mathbb{A}^1$ không làm thay đổi gì (@prop:adrc-homotopy). Trong đặc số $\ell > 0$, các lược đồ afin có thể có các nhóm với số chiều vô hạn.
- Trên mọi trường, $H^m_{\mathrm{dR}}(\mathbb{P}^n/k)$ là $k$ với $m$ chẵn và $0 \leq m \leq 2n$, và là $0$ trong các trường hợp còn lại (@thm:adrc-projective-space). Các lũy thừa của $c_1(\mathcal{O}(1))$ là một cơ sở (@prop:adrc-chern-powers).
- Dãy phổ $E_1^{p,q} = H^q(X, \Omega^p_X)$ hội tụ đến $H^{p+q}_{\mathrm{dR}}(X/k)$. Với $X$ riêng, nó cho ta một cận trên của các số chiều, và đẳng thức ở mọi bậc có nghĩa là nó suy biến tại $E_1$ (@thm:adrc-spectral).
- Dãy phổ này suy biến với các đường cong xạ ảnh trơn (@prop:adrc-curves) và với các mặt trơn trong $\mathbb{P}^3$ (@ex:adrc-surfaces), trong mọi đặc số.
- Đối đồng điều của một tích là tích tensor, cả với $H_{\mathrm{dR}}$ lẫn với đối đồng điều Hodge (@prop:adrc-kunneth).
- Các lớp khớp trong $H^n(X, \omega_X)$ bằng $0$ với $X$ xạ ảnh trơn có số chiều $n$ (@lem:adrc-trace-exact). Điều này cho ta vết trên $H^{2n}_{\mathrm{dR}}$ và đối ngẫu Poincaré trên mọi trường (@thm:adrc-poincare).
- Trên $\mathbb{C}$, các nhóm này trùng với đối đồng điều tôpô (@thm:adrc-grothendieck, phát biểu không kèm chứng minh). Với $X$ xạ ảnh, điều này được suy ra từ định lý của Serre (@thm:adrc-gaga, phát biểu không kèm chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Omega^\bullet_X$, $\Omega^{\geq p}_X$ | phức de Rham, và phần của nó ở các bậc $\geq p$ | @sec:adrc-definition, @sec:adrc-computations |
| $H^n_{\mathrm{dR}}(X/k)$ | đối đồng điều de Rham đại số | @sec:adrc-definition |
| $\check{d}$, $\partial$ | vi phân Čech, và vi phân toàn phần $d + (-1)^p\check{d}$ | @sec:adrc-definition |
| $c \cdot c'$ | tích của các đối xích gồm các dạng | @sec:adrc-definition |
| $h^{p,q}$ | số chiều của $H^q(X, \Omega^p_X)$ | @sec:adrc-spectral-sequence |
| $F^pH^n_{\mathrm{dR}}$ | bộ lọc Hodge | @sec:adrc-spectral-sequence |
| $c_1(\mathcal{L})$ | lớp Chern thứ nhất trong $H^2_{\mathrm{dR}}(X/k)$ | @sec:adrc-duality |
| $\Omega^p_X(\log D)$ | các dạng có cực điểm đơn $dt/t$ dọc theo $D$ | @sec:adrc-duality |
| $\operatorname{tr}$ | vết $H^{2n}_{\mathrm{dR}}(X/k) \to k$ | @sec:adrc-duality |
| $X^{\mathrm{an}}$, $\mathcal{F}^{\mathrm{an}}$ | đa tạp phức của $X$, và bó giải tích của $\mathcal{F}$ | @sec:adrc-comparison |
