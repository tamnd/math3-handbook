---
title: Bài tập
source: content/A7-commutative-algebra/02-localization/exercises.md
source_hash: "21f16c34"
translator: agent
reviewed_by: ""
---

::: exercise exr:lclz-z6 {level=1}
Cho $S = \{1, 2, 4\}$ trong $\mathbb{Z}/6$. Chứng minh rằng ánh xạ $S^{-1}(\mathbb{Z}/6) \to \mathbb{Z}/3$ của @thm:lclz-universal là một đẳng cấu. Tìm $1/2$ và $5/4$ như các phần tử của $\mathbb{Z}/3$.
:::

::: exercise exr:lclz-odd {level=1}
Cho $S$ là tập các số nguyên lẻ. Chứng minh rằng $S^{-1}\mathbb{Z} = \mathbb{Z}_{(2)}$, và tìm các iđêan nguyên tố của nó nhờ @thm:lclz-prime-correspondence.
:::

::: exercise exr:lclz-nilpotent {level=1}
Chứng minh rằng $A_f = 0$ đúng khi $f$ lũy linh.
:::

::: exercise exr:lclz-residue {level=1}
Tìm các trường thặng dư của các iđêan nguyên tố $(0)$, $(3)$, $(x)$ và $(3, x)$ của $\mathbb{Z}[x]$.
:::

::: exercise exr:lclz-away-quotient {level=2}
Chứng minh @prop:lclz-away-quotient. Hãy dựng ánh xạ ngược từ ánh xạ $A[x] \to A_f$ biến $x$ thành $1/f$.
:::

::: exercise exr:lclz-z12 {level=2}
Chứng minh rằng $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$ với một số nguyên tố $p \mid n$, trong đó $p^e$ là lũy thừa lớn nhất của $p$ chia hết $n$. Liệt kê các địa phương hóa của $\mathbb{Z}/12$ tại mọi iđêan nguyên tố của nó.
:::

::: exercise exr:lclz-radical {level=2}
Chứng minh phần 4 của @prop:lclz-operations: $S^{-1}\operatorname{rad}(I) = \operatorname{rad}(S^{-1}I)$.
:::

::: exercise exr:lclz-support-qz {level=2}
Chứng minh rằng $\operatorname{Supp}_{\mathbb{Z}}(\mathbb{Q}/\mathbb{Z})$ là tập các iđêan nguyên tố khác không, và tập này không đóng trong $\operatorname{Spec}\mathbb{Z}$. Tìm $\operatorname{Ann}(\mathbb{Q}/\mathbb{Z})$.
:::

::: exercise exr:lclz-ann-local {level=2}
Cho $M$ là một $A$-môđun hữu hạn sinh. Chứng minh rằng $S^{-1}\operatorname{Ann}(M) = \operatorname{Ann}(S^{-1}M)$. Chứng minh rằng điều này sai với $M = \mathbb{Q}/\mathbb{Z}$ và $S = \mathbb{Z} \setminus \{0\}$.
:::

::: exercise exr:lclz-domain-not-local {level=2}
Cho $k$ là một trường. Chứng minh rằng mọi địa phương hóa của $k \times k$ tại một iđêan nguyên tố đều là một trường, và $k \times k$ không phải miền nguyên. Vậy tính chất là miền nguyên không phải một tính chất địa phương.
:::

::: exercise exr:lclz-prime-correspondence {level=3}
Chứng minh @thm:lclz-prime-correspondence. Với một iđêan nguyên tố $\mathfrak{p}$ không giao với $S$, chứng minh rằng $a/s \in S^{-1}\mathfrak{p}$ kéo theo $a \in \mathfrak{p}$, và $S^{-1}\mathfrak{p}$ là nguyên tố.
:::

::: exercise exr:lclz-fitting-generators {level=3}
Chứng minh @prop:lclz-fitting-generators theo hai bước nêu ngay sau nó.
:::

::: exercise exr:lclz-product-fields {level=3}
Cho $A = \prod_{n \ge 1} \mathbb{F}_2$.

1. Chứng minh rằng mọi phần tử của $A$ đều lũy đẳng, và $A$ không phải vành Noether.
2. Chứng minh rằng mọi iđêan nguyên tố của $A$ đều tối đại, và $A_{\mathfrak{p}} \cong A/\mathfrak{p} \cong \mathbb{F}_2$ với mỗi iđêan nguyên tố $\mathfrak{p}$.
:::

::: exercise exr:lclz-sqrt-5 {level=3}
Tìm các thớ của $\mathbb{Z} \to \mathbb{Z}[\sqrt{-5}]$ trên $2$, $3$ và $5$, cùng các vành thớ của chúng. Những thớ nào chứa một phần tử lũy linh khác không? Chứng minh rằng điểm nằm trên $2$ là iđêan $(2, 1 + \sqrt{-5})$.
:::

::: exercise exr:lclz-krull {level=4 source=krull1938}
Krull gọi một vành Noether có một iđêan tối đại duy nhất là Stellenring, “vành của một vị trí”, và xây dựng lý thuyết số chiều trên các vành này.

1. Chứng minh rằng $\dim A = \sup_{\mathfrak{m}} \dim A_{\mathfrak{m}}$, lấy trên các iđêan tối đại $\mathfrak{m}$ của $A$.
2. Với $A = k[x_1, \dots, x_n]$ và iđêan tối đại $\mathfrak{m}$ của một điểm $a \in k^n$, hãy mô tả các phần tử của $A_{\mathfrak{m}}$ như các hàm gần $a$. Giải thích vì sao cái tên này hợp lý.
:::

::: exercise exr:lclz-chevalley {level=4 source=chevalley1943}
Cho $V$ là một đa tạp afin trên một trường đóng đại số $k$, với vành tọa độ $A$, và cho $P$ là một điểm với iđêan tối đại $\mathfrak{m}$. Giả sử $A$ là một miền nguyên với trường các thương $K$. Một hàm hữu tỉ $f \in K$ xác định tại $P$ khi $f = g/h$ với $g, h \in A$ và $h(P) \neq 0$.

1. Chứng minh rằng $A_{\mathfrak{m}}$ là vành các hàm hữu tỉ xác định tại $P$. Đây là vành địa phương của $V$ tại $P$, và Chevalley đã đặt tên vành địa phương cho những vành như vậy.
2. Chứng minh rằng $\bigcap_{\mathfrak{m}} A_{\mathfrak{m}} = A$ bên trong $K$: một hàm xác định tại mọi điểm thì nằm trong $A$.
:::

::: exercise exr:lclz-compute-360 {level=2 compute=true}
Dùng @alg:lclz-zn-local và @alg:lclz-fraction để tìm các địa phương hóa của $\mathbb{Z}/360$ tại các iđêan nguyên tố của nó. Kiểm tra rằng ánh xạ $\mathbb{Z}/360 \to \prod_p (\mathbb{Z}/360)_{(p)}$ là một song ánh, và tìm ảnh của $100$.
:::

::: exercise exr:lclz-lean {level=2 lean=true}
Trong Mathlib, địa phương hóa của `R` tại một iđêan nguyên tố `P` là `Localization.AtPrime P`. Hãy chứng minh @prop:lclz-local dưới dạng: vành này là vành địa phương.

```lean
import Mathlib

example (R : Type*) [CommRing R] (P : Ideal R) [P.IsPrime] :
    IsLocalRing (Localization.AtPrime P) := by
  sorry
```
:::

::: lean exr:lclz-lean
:::
