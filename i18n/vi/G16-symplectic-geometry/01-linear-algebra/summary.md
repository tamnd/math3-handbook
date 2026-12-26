---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/01-linear-algebra/summary.md
source_hash: "a0c7eb01"
translator: agent
reviewed_by: ""
---

- Một dạng symplectic cộng các diện tích có hướng của các hình chiếu (@eq:slin-standard-form).
- $\dim W + \dim W^\omega = 2n$ và $W^{\omega\omega} = W$ (@def:slin-complement, @prop:slin-complement). Một không gian con có thể là đẳng hướng, đối đẳng hướng, Lagrange hoặc symplectic (@def:slin-subspaces), và số chiều cùng với hạng xác định nó sai khác một ánh xạ symplectic (@thm:slin-adapted-basis). Nếu $W$ đối đẳng hướng, thì $W/W^\omega$ là symplectic (@prop:slin-reduction).
- $P$ là symplectic khi và chỉ khi $P^{\mathsf T}J_0P = J_0$ (@def:slin-group). Các trị riêng của nó đi cùng với $1/\lambda$ và $\bar\lambda$ (@prop:slin-eigenvalues). Đại số Lie gồm các ma trận $-J_0S$ với $S$ đối xứng (@prop:slin-lie-algebra). $U(n)$ là giao của hai nhóm bất kỳ trong $\operatorname{Sp}(2n)$, $O(2n)$ và $\mathrm{GL}_n(\mathbb{C})$ (@prop:slin-unitary).
- Phép biến đổi Cayley đưa các cấu trúc bị thuần hóa đến các $W$ với $\lVert W \rVert < 1$ và $WJ_0 = -J_0W$, và đưa các cấu trúc tương thích đến các $W$ đối xứng (@def:slin-compatible, @thm:slin-cayley). Cả hai tập đều co rút được (@cor:slin-contractible).
- $P = US$ với $U$ unita và $S$ xác định dương (@thm:slin-polar). Vậy $\pi_1(\operatorname{Sp}(2n)) \cong \mathbb{Z}$ qua định thức của $U$ (@thm:slin-pi1), và số nguyên của một vòng là chỉ số Maslov của nó (@def:slin-maslov-loop).
- $\Lambda(n) = U(n)/O(n)$ có số chiều $n(n + 1)/2$ (@prop:slin-lagrangian-grassmannian). Bình phương của định thức cho chỉ số của một vòng các không gian con Lagrange (@thm:slin-maslov), và $\mu(PL) = \mu(L) + 2\mu(P)$ (@prop:slin-maslov-rules).
- Một ánh xạ symplectic đưa một dạng xác định dương về $\sum_j |z_j|^2/r_j^2$ với các $r_j$ duy nhất (@thm:slin-williamson), và các $r_j$ tăng theo ellipsoid (@cor:slin-williamson-monotone).
- Một ánh xạ symplectic affine chỉ đặt được $B^{2n}(r)$ vào trong $Z(R)$ nếu $r \le R$ (@thm:slin-nonsqueezing), và hình chiếu lên mặt phẳng của $q_1$ và $p_1$ có diện tích ít nhất là $\pi r^2$ (@prop:slin-shadow). Một ellipsoid có bề rộng tuyến tính $\pi r_1^2$ (@def:slin-linear-width, @thm:slin-width-ellipsoid).
- Nếu $P$ và $P^{-1}$ không nén hình cầu tuyến tính nào vào trong một hình trụ tuyến tính mảnh hơn, thì $P^*\omega_0 = \pm\omega_0$ (@thm:slin-rigidity).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\omega_0$ | dạng symplectic chính tắc của $\mathbb{R}^{2n}$, tổng của các $dq_i \wedge dp_i$ | @sec:slin-opening |
| $W^\omega$ | phần bù symplectic của một không gian con $W$, gồm các vectơ $v$ với $\omega(v, w) = 0$ với mọi $w$ trong $W$ | @sec:slin-subspaces |
| $\operatorname{Sp}(2n)$ | nhóm các ánh xạ tuyến tính symplectic của $\mathbb{R}^{2n}$ | @sec:slin-group |
| $J_0$ | cấu trúc phức chính tắc của $\mathbb{R}^{2n}$, phép nhân với $i$ trên $z = q + ip$ | @sec:slin-group |
| $\mathfrak{sp}(2n)$ | đại số Lie của $\operatorname{Sp}(2n)$ | @sec:slin-group |
| $J$ | một cấu trúc phức trên một không gian vectơ, tức là một ánh xạ tuyến tính có bình phương $-1$ | @sec:slin-compatible |
| $g_J$ | tích trong $\omega(v, Jw)$ của một cấu trúc phức tương thích $J$ | @sec:slin-compatible |
| $\mu(L)$ | chỉ số Maslov của một vòng các ánh xạ symplectic hoặc các không gian con Lagrange | @sec:slin-topology |
| $\Lambda(n)$ | không gian các không gian con Lagrange của $\mathbb{R}^{2n}$ | @sec:slin-lagrangian-grassmannian |
| $E(a_1, \dots, a_n)$ | ellipsoid mở với các diện tích $a_1, \dots, a_n$ | @sec:slin-williamson |
| $B^{2n}(r)$ | hình cầu mở bán kính $r$ có tâm tại $0$ trong $\mathbb{R}^{2n}$ | @sec:slin-nonsqueezing |
| $Z(R)$ | hình trụ mở bán kính $R$ trên một đĩa trong mặt phẳng của $q_1$ và $p_1$ | @sec:slin-nonsqueezing |
| $w_L(A)$ | bề rộng symplectic tuyến tính của một tập $A$, supremum của $\pi r^2$ trên các hình cầu bán kính $r$ mà một ánh xạ symplectic affine đặt vào trong $A$ | @sec:slin-nonsqueezing |
