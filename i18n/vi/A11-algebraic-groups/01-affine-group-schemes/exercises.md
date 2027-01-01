---
title: "Bài tập"
source: content/A11-algebraic-groups/01-affine-group-schemes/exercises.md
source_hash: "a3637d25"
translator: agent
reviewed_by: ""
---

Trong mọi bài tập, $k$ là một trường có số mũ đặc số $p$, và $R$ là một $k$-đại số giao hoán.

::: exercise exr:agsc-gl2-antipode {level=1}
Viết ánh xạ đối cực của $\mathcal{O}(\mathrm{GL}_2)$ trên các phần tử sinh $x_{11}, x_{12}, x_{21}, x_{22}, t$, và kiểm tra luật $\sum_l S(x_{1l})x_{l1} = x_{11}(e)$.
:::

::: exercise exr:agsc-ga-gm-points {level=1}
Dùng tích $gh = [g, h] \circ \Delta$ của @eq:tnag-group-law để chứng minh rằng $\mathbb{G}_a(R) = R$ với phép cộng và $\mathbb{G}_m(R) = R^\times$ với phép nhân.
:::

::: exercise exr:agsc-ker-det {level=1}
Dùng @prop:agsc-kernel để chứng minh rằng hạt nhân của $\det \colon \mathrm{GL}_n \to \mathbb{G}_m$ có đại số $k[x_{ij}]/(\det(x) - 1)$, nên hạt nhân đó là $\mathrm{SL}_n$.
:::

::: exercise exr:agsc-lie-sp2 {level=1}
Chứng minh rằng $\operatorname{Lie}(\mathrm{Sp}_2) = \mathfrak{sl}_2$: một ma trận $X \in \mathfrak{gl}_2$ thỏa mãn $X^{\mathsf T}J_1 + J_1X = 0$ khi và chỉ khi $\operatorname{tr} X = 0$.
:::

::: exercise exr:agsc-mu-n-kernel {level=2}
1. Chứng minh rằng hạt nhân của đồng cấu $\mathbb{G}_m \to \mathbb{G}_m$, $r \mapsto r^n$, là $\mu_n$.
2. Cho $k$ đóng đại số với $n \neq 0$ trong $k$. Chứng minh rằng $\mu_n$ đẳng cấu với nhóm hằng $\mathbb{Z}/n$.
:::

::: exercise exr:agsc-sln-reduced {level=2}
Chứng minh rằng $\mathrm{SL}_n$ trơn. Chứng minh rằng $\det(x) - 1$ và các đạo hàm riêng của nó không có không điểm chung trong $\overline{k}^{n^2}$, và suy ra rằng $\det(x) - 1$ không có nhân tử bình phương trong $\overline{k}[x_{ij}]$.
:::

::: exercise exr:agsc-frobenius-gln {level=2}
Cho $G = \mathrm{GL}_n$ trên một trường có đặc số $p$. Tính $F_G(1 + \varepsilon X)$ với $X \in \mathfrak{gl}_n$, và chứng minh lại rằng $\operatorname{Lie}(G_{(1)}) = \operatorname{Lie}(G)$.
:::

::: exercise exr:agsc-ga-invariant {level=2}
Chứng minh rằng các phép suy dẫn bất biến trái của $\mathcal{O}(\mathbb{G}_a) = k[x]$ là các ánh xạ $c \, d/dx$ với $c \in k$.
:::

::: exercise exr:agsc-alpha-p-squared {level=2}
Cho $\operatorname{char} k = p$, và cho $G \subseteq \mathbb{G}_a^2$, với $\mathcal{O}(\mathbb{G}_a^2) = k[x, y]$ và $x, y$ nguyên thủy, được cho bởi $x^p = 0$ và $y^p = 0$. Chứng minh rằng $G$ là một lược đồ nhóm con đóng, rằng $\dim \mathcal{O}(G) = p^2$, rằng $G(K) = \{0\}$ với mọi trường $K \supseteq k$, và rằng $\dim \operatorname{Lie}(G) = 2$.
:::

::: exercise exr:agsc-mu-p2 {level=2}
Cho $\operatorname{char} k = p$. Các nhóm $\mu_{p^2} = \mathbb{G}_{m,(2)}$ và $\mathbb{G}_{a,(2)}$ đều có cấp $p^2$, có một điểm duy nhất và có đại số Lie với số chiều $1$. Chứng minh rằng chúng không đẳng cấu, bằng cách đếm các phần tử kiểu nhóm của các đại số của chúng.
:::

::: exercise exr:agsc-sl2-comodule {level=2}
Cho $\mathrm{SL}_2$ tác động trên $V = k^2$ bằng phép nhân ma trận. Chứng minh rằng ánh xạ đối môđun là $\rho(e_j) = \sum_i e_i \otimes x_{ij}$, và kiểm tra hai tiên đề đối môđun.
:::

::: exercise exr:agsc-sl2-kernel-f3 {level=2 compute=true}
Dùng gói `examples/A11/hopf` để tính $\dim \mathcal{O}(\mathrm{SL}_{2,(1)})$ trên $\mathbb{F}_3$. Sau đó giải thích đáp số $27$ bằng tay: với $y_{ij} = x_{ij} - \delta_{ij}$, hãy tìm một cơ sở gồm các đơn thức theo $y_{11}, y_{12}, y_{21}$.
:::

::: exercise exr:agsc-perfect-smooth {level=3}
Cho $k$ hoàn chỉnh và $G$ là một lược đồ nhóm đại số với $\mathcal{O}(G)$ rút gọn. Chứng minh rằng $G$ trơn.
:::

::: exercise exr:agsc-end-alpha-p {level=3}
Cho $\operatorname{char} k = p$. Chứng minh rằng các tự đồng cấu của $\alpha_p$ là các ánh xạ $r \mapsto cr$ với $c \in k$. Hãy dùng các phần tử nguyên thủy của $\mathcal{O}(\alpha_p)$.
:::

::: exercise exr:agsc-p-power {level=3}
Cho $\operatorname{char} k = p$ và cho $X$ là một phép suy dẫn bất biến trái của $A = \mathcal{O}(G)$.

1. Chứng minh rằng $X^p$ cũng là một phép suy dẫn bất biến trái.
2. Với $G = \mathbb{G}_m$ và $X = c \, x \, d/dx$, chứng minh rằng $X^p = c^p \, x \, d/dx$. Vậy trên $\operatorname{Lie}(\mathbb{G}_m) = k$, ánh xạ $X \mapsto X^p$ là $c \mapsto c^p$.
:::

::: exercise exr:agsc-laurent-lean {level=2 lean=true}
Trong Mathlib, đại số $\mathcal{O}(\mathbb{G}_m) = \mathbb{Q}[x, x^{-1}]$ là `LaurentPolynomial ℚ`, và $x^n$ là `LaurentPolynomial.T n`. Hãy tìm cấu trúc đại số Hopf và ảnh của $x^n$ qua ánh xạ đối cực.

```lean
import Mathlib

noncomputable example : HopfAlgebra ℚ (LaurentPolynomial ℚ) := by
  sorry

example (n : ℤ) :
    HopfAlgebra.antipode ℚ (LaurentPolynomial.T n : LaurentPolynomial ℚ) = LaurentPolynomial.T (-n) := by
  sorry
```
:::
