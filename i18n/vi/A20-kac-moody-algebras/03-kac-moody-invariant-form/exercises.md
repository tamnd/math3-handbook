---
title: "Bài tập"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/exercises.md
source_hash: "42392531"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác, $A$ đối xứng hóa được và có một dạng bất biến chuẩn.

::: exercise exr:ivbf-sl2 {level=1}
Với $\mathfrak{sl}_2$, so sánh $(h \mid h)$ với $\kappa(h, h)$.
:::

::: exercise exr:ivbf-twisted-lengths {level=1}
Với $(2, -4; -1, 2)$, lấy $\varepsilon = (4, 1)$. Tính $(\alpha_1 \mid \alpha_1)$, $(\alpha_1 \mid \alpha_2)$ và $(\alpha_2 \mid \alpha_2)$, và so sánh với @ex:ivbf-cartan-twisted.
:::

::: exercise exr:ivbf-nu-k {level=1}
Với $A_1^{(1)}$ và dạng chuẩn hóa, tính các giá trị của $\nu(K)$ trên $\alpha_0^\vee$, $\alpha_1^\vee$, $d$ từ @eq:ivbf-cartan, và kiểm tra rằng $\nu(K) = \delta$.
:::

::: exercise exr:ivbf-rho-choices {level=1}
Với $A_1^{(1)}$, chỉ ra rằng các vectơ Weyl là các phần tử $2\Lambda_0 + \tfrac12 \alpha_1 + c\delta$ với $c \in \mathbb{C}$, và chỉ các phần tử ấy.
:::

::: exercise exr:ivbf-cycle {level=1}
Chỉ ra rằng với $A = \begin{pmatrix} 2 & -1 & -1 \\ -2 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$, đại số $\mathfrak{g}(A)$ không có dạng song tuyến bất biến không suy biến nào.
:::

::: exercise exr:ivbf-radical-ideal {level=2}
Cho $\varphi$ là một dạng song tuyến bất biến trên một đại số Lie $\mathfrak{g}$, không nhất thiết đối xứng. Chỉ ra rằng $\{x : \varphi(x, \mathfrak{g}) = 0\}$ và $\{y : \varphi(\mathfrak{g}, y) = 0\}$ là các iđêan.
:::

::: exercise exr:ivbf-weights {level=2}
Cho $\varphi$ là một dạng song tuyến bất biến bất kỳ trên $\mathfrak{g}(A)$, trong đó $A$ không nhất thiết đối xứng hóa được. Chỉ ra rằng $\varphi(\mathfrak{g}_\alpha, \mathfrak{g}_\beta) = 0$ trừ khi $\alpha + \beta = 0$, và $\varphi(\mathfrak{h}, \mathfrak{g}_\alpha) = 0$ với $\alpha \ne 0$.
:::

::: exercise exr:ivbf-killing-sln {level=2}
Với $A_{n-1}^{(1)}$, chỉ ra rằng dạng chuẩn hóa trùng với $\operatorname{tr}(xy)$ của @ex:ivbf-sl trên $\alpha_1^\vee, \dots, \alpha_{n-1}^\vee$. Sau đó chỉ ra rằng $\kappa(\alpha_1^\vee, \alpha_1^\vee) = 2h^\vee (\alpha_1^\vee \mid \alpha_1^\vee)$ trên $\mathfrak{sl}_n$, với $h^\vee = n$.
:::

::: exercise exr:ivbf-omega {level=2}
Chỉ ra rằng phép đối hợp Chevalley $\omega$ bảo toàn dạng.
:::

::: exercise exr:ivbf-casimir-sl3 {level=2}
Với $\mathfrak{sl}_3$ và dạng chuẩn, tính $\Omega$ trên môđun tầm thường và trên môđun phụ hợp. Phần tử Casimir của dạng Killing cho kết quả gì?
:::

::: exercise exr:ivbf-casimir-bases {level=2}
Chỉ ra rằng $T_\alpha$ và $\sum_k u_k u^k$ không phụ thuộc vào cách chọn các cơ sở.
:::

::: exercise exr:ivbf-gram-compute {level=2 compute=true}
Dùng chương trình để tính ma trận $P$ có các phần tử $-(\omega(b_p) \mid b_q)$ với $(2, -3; -3, 2)$. Ở đây $b_1, b_2, b_3$ là cơ sở của $\mathfrak{g}_{-3\alpha_1 - 3\alpha_2}$ mà chương trình dựng. Chỉ ra rằng $P$ xác định dương.
:::

::: exercise exr:ivbf-lean {level=2 lean=true}
Chỉ ra rằng `LinearMap.BilinForm.lieInvariant` của Mathlib, với môđun phụ hợp, chính là @def:kill-invariant. Dùng `LieAlgebra.InvariantForm.orthogonal` để phát biểu rằng phần bù trực giao của một iđêan là một iđêan.
:::

::: exercise exr:ivbf-unique-derived {level=3}
Cho $A$ không phân tích được. Chỉ ra rằng các dạng chuẩn ứng với hai cách chọn $D$ và $\mathfrak{h}''$ trùng nhau trên $\mathfrak{g}'(A)$, sai khác một thừa số dương.
:::

::: exercise exr:ivbf-blocks {level=3}
Cho $A$ có hai khối chéo, với $D$ và $\mathfrak{h}''$ được chọn theo từng khối. Trên một môđun hạn chế, chỉ ra rằng $\Omega = \Omega_1 + \Omega_2$, trong đó $\Omega_1$, $\Omega_2$ giao hoán với nhau và giao hoán với $\mathfrak{g}(A)$.
:::

::: exercise exr:ivbf-dd {level=3}
Với một ma trận afin không phân tích được $A$ và $c \in \mathbb{C}$, tìm một dạng đối xứng bất biến trùng với dạng chuẩn hóa trên $\mathfrak{g}'(A)$ và có $(d \mid d) = c$. Sau đó tìm một tự đẳng cấu đưa dạng ấy về dạng chuẩn hóa.
:::
