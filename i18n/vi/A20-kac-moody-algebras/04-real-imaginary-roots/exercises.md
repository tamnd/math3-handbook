---
title: "Bài tập"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/exercises.md
source_hash: "7a4a7a8a"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $A$ là một ma trận Cartan suy rộng. Với $A_1^{(1)}$ và $A_2^{(2)}$, ta viết $(x, y) = x\alpha_0 + y\alpha_1$, như trong bài.

::: exercise exr:rirt-a11-orbit {level=1}
Với $A_1^{(1)}$, tính $r_0r_1(\alpha_0)$ bằng @eq:rirt-a11-reflections. Sau đó tìm $(r_0r_1)^m(\alpha_0)$ với mọi $m \in \mathbb{Z}$.
:::

::: exercise exr:rirt-order-six {level=1}
Với $(2, -1; -3, 2)$, viết $r_1r_2$ thành một ma trận $2 \times 2$ trên $Q$, và chỉ ra rằng cấp của nó là $6$.
:::

::: exercise exr:rirt-fixed {level=1}
Chỉ ra rằng $\lambda \in \mathfrak{h}^*$ được $W$ cố định khi và chỉ khi $\langle \lambda, \alpha_i^\vee \rangle = 0$ với mọi $i$. Với một ma trận afin không phân tích được, chỉ ra rằng các $\lambda$ này là các bội của $\delta$.
:::

::: exercise exr:rirt-connected-sum {level=1}
Cho $J$ là một tập chỉ số khác rỗng có biểu đồ liên thông. Dùng @prop:rirt-string để chỉ ra rằng $\sum_{j \in J} \alpha_j$ là một nghiệm.
:::

::: exercise exr:rirt-simple-string {level=1}
Với $i \neq j$, chỉ ra rằng dây $\alpha_i$ qua $\alpha_j$ có $1 - a_{ij}$ phần tử.
:::

::: exercise exr:rirt-translation-form {level=2}
Trong khung cảnh của Mục 4.8, chỉ ra rằng $(t_\beta\lambda \mid t_\beta\mu) = (\lambda \mid \mu)$ với mọi $\lambda, \mu \in \mathfrak{h}^*$, và $t_\beta = 1$ chỉ khi $\beta = 0$.
:::

::: exercise exr:rirt-translation-length {level=2}
Với $A_1^{(1)}$, chỉ ra rằng $\ell(t_{m\alpha_1}) = 2|m|$ với mọi $m \in \mathbb{Z}$.
:::

::: exercise exr:rirt-parabolic {level=2}
Cho $J$ là một tập chỉ số, $A_J$ là ma trận con chính trên $J$, và $W_J \subseteq W$ là nhóm con sinh bởi các $r_j$ với $j \in J$. Chỉ ra rằng phép hạn chế xuống $Q_J = \sum_{j \in J} \mathbb{Z}\alpha_j$ là một đẳng cấu từ $W_J$ lên nhóm Weyl của $A_J$ tác động trên dàn nghiệm của nó. Suy ra rằng $W$ vô hạn nếu có một ma trận con chính không thuộc kiểu hữu hạn.
:::

::: exercise exr:rirt-tits-a11 {level=2}
Với $A_1^{(1)}$, dùng các tọa độ của Mục 4.4 để chỉ ra trực tiếp rằng hợp của các nón trên các đoạn $[k, k + 1]$, cùng với $\mathbb{R}K$, là $\{h : \langle \delta, h \rangle > 0\} \cup \mathbb{R}K$.
:::

::: exercise exr:rirt-stabilizer {level=2}
Với một ma trận afin không xoắn, chỉ ra rằng nhóm con ổn định của $\Lambda_0$ trong $W$ là $\dot W$. Cho hai chứng minh: một chứng minh bằng @thm:rirt-affine-weyl, và một chứng minh bằng @prop:rirt-tits và $\nu(d) = \Lambda_0$.
:::

::: exercise exr:rirt-a22-height {level=2}
Với $A_2^{(2)}$, liệt kê các nghiệm thực dương có chiều cao nhiều nhất $10$ theo hai cách: từ phần 2 của @prop:rirt-affine-real, và bằng các phép phản xạ bắt đầu từ $\alpha_0$ và $\alpha_1$. Cho bình phương độ dài của mỗi nghiệm.
:::

::: exercise exr:rirt-hyperbolic-compute {level=2 compute=true}
Với $(2, -3; -3, 2)$, tìm mọi nghiệm dương có chiều cao nhiều nhất $12$ theo hai cách. Tìm các nghiệm thực bằng các phép phản xạ bắt đầu từ $\alpha_1$ và $\alpha_2$, và tìm các nghiệm ảo như các ảnh của $\mathcal{K}$. Sau đó so sánh với điều kiện $q < 0$ của Mục 4.9.
:::

::: exercise exr:rirt-multiples {level=1}
Cho $\alpha$ là một nghiệm ảo. Chỉ ra rằng $n\alpha$ là một nghiệm ảo với mọi số nguyên $n \neq 0$.
:::

::: exercise exr:rirt-hyperbolic-general {level=3}
Cho $A$ là một ma trận hyperbolic đối xứng hóa được, với dạng chuẩn. Chỉ ra rằng các nghiệm ảo là các $\alpha \in Q$ có $\alpha \neq 0$ và $(\alpha \mid \alpha) \le 0$, và chỉ các phần tử ấy.
:::

::: exercise exr:rirt-a2-count {level=3}
Với nhóm Weyl afin kiểu $A_2$, chỉ ra rằng có đúng $3m$ phần tử có độ dài $m$ với mỗi $m \ge 1$.
:::

::: exercise exr:rirt-lean-dihedral {level=2 lean=true}
Trong Mathlib, một phần tử $M_{ii'} = 0$ của một `CoxeterMatrix` có nghĩa là không có hệ thức nào giữa $s_i$ và $s_{i'}$, và `CoxeterSystem.simple_mul_simple_pow` phát biểu $(s_i s_{i'})^{M_{ii'}} = 1$. Với ma trận trên hai chỉ số có $M_{01} = 0$, giải thích vì sao bổ đề này không cho thông tin gì, và chứng minh $(s_0s_1)^{-1} = s_1s_0$ từ `CoxeterSystem.simple_mul_simple_self`. Vì sao @thm:rirt-coxeter cho một `CoxeterSystem` của nhóm Weyl của $A_1^{(1)}$ với ma trận này?
:::
