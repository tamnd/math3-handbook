---
title: Trường thặng dư và thớ
source: content/A7-commutative-algebra/02-localization/07-lclz-fibres.md
source_hash: "a97b8bfa"
translator: agent
reviewed_by: ""
---

Mỗi điểm của một phổ đều được gắn với một trường. Với $\mathbb{Z}$, điểm $(p)$ mang trường $\mathbb{F}_p$ và điểm $(0)$ mang trường $\mathbb{Q}$. Phép địa phương hóa dựng trường này tại mọi iđêan nguyên tố, và cùng với nó là các thớ của ánh xạ $\varphi^*$ của @prop:prsp-functorial.

::: definition def:lclz-residue-field (Trường thặng dư của một iđêan nguyên tố)
Cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$. **Trường thặng dư của một iđêan nguyên tố** $\mathfrak{p}$ là trường $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$, trường thặng dư của vành địa phương $A_{\mathfrak{p}}$.
:::

::: lean def:lclz-residue-field
:::

Theo @eq:lclz-quotient, $k(\mathfrak{p}) \cong (A/\mathfrak{p})_{\mathfrak{p}}$, địa phương hóa của miền nguyên $A/\mathfrak{p}$ tại ảnh của $A \setminus \mathfrak{p}$. Ảnh đó là tập mọi phần tử khác không của $A/\mathfrak{p}$, nên $k(\mathfrak{p})$ là trường các thương của $A/\mathfrak{p}$. Với một iđêan tối đại $\mathfrak{m}$, miền nguyên $A/\mathfrak{m}$ đã là một trường, và $k(\mathfrak{m}) = A/\mathfrak{m}$. Với $k[x, y]$, điểm $(x)$ có trường thặng dư $k(y)$, và điểm $(0)$ có trường thặng dư $k(x, y)$.

::: definition def:lclz-fibre (Thớ của một đồng cấu vành)
Cho $\varphi : A \to B$ là một đồng cấu vành và $\mathfrak{p}$ là một iđêan nguyên tố của $A$. **Thớ của một đồng cấu vành** $\varphi$ trên $\mathfrak{p}$ là tập $(\varphi^*)^{-1}(\mathfrak{p})$ gồm các iđêan nguyên tố $\mathfrak{q}$ của $B$ với $\varphi^{-1}(\mathfrak{q}) = \mathfrak{p}$.
:::

::: lean def:lclz-fibre
:::

::: theorem thm:lclz-fibre (Thớ là một phổ)
Cho $\varphi : A \to B$ là một đồng cấu vành và $\mathfrak{p}$ là một iđêan nguyên tố của $A$. Các iđêan nguyên tố của $B \otimes_A k(\mathfrak{p})$ tương ứng với các iđêan nguyên tố trong thớ của $\varphi$ trên $\mathfrak{p}$, qua phép co dọc theo $B \to B \otimes_A k(\mathfrak{p})$. Song ánh này bảo toàn quan hệ bao hàm.
:::

::: proof
Đặt $S = A \setminus \mathfrak{p}$ và $T = \varphi(S)$. Theo @sec:lclz-modules, $B \otimes_A A_{\mathfrak{p}} \cong T^{-1}B$ như các vành. Lấy tích tensor với $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$ trên $A_{\mathfrak{p}}$, ta được
$$ B \otimes_A k(\mathfrak{p}) \cong T^{-1}B / \mathfrak{p}\, T^{-1}B . $$
Theo @thm:lclz-prime-correspondence, các iđêan nguyên tố của $T^{-1}B$ tương ứng với các iđêan nguyên tố $\mathfrak{q}$ của $B$ không giao với $T$. Mà $\mathfrak{q}$ không giao với $T$ đúng khi $\varphi^{-1}(\mathfrak{q})$ không giao với $S$, tức là khi $\varphi^{-1}(\mathfrak{q}) \subseteq \mathfrak{p}$. Theo @prop:prsp-functorial, các iđêan nguyên tố của vành thương là các iđêan nguyên tố $T^{-1}\mathfrak{q}$ chứa $\mathfrak{p}T^{-1}B$. Vì $T^{-1}\mathfrak{q}$ co về $\mathfrak{q}$, theo @thm:lclz-prime-correspondence, điều này xảy ra đúng khi $\varphi(\mathfrak{p}) \subseteq \mathfrak{q}$, tức là khi $\mathfrak{p} \subseteq \varphi^{-1}(\mathfrak{q})$. Hai điều kiện gộp lại nói rằng $\varphi^{-1}(\mathfrak{q}) = \mathfrak{p}$.
:::

::: lean thm:lclz-fibre
:::

Với một vành thương $B = A[x]/(g)$, vành thớ là $k(\mathfrak{p})[x]/(\bar g)$. Với $\mathbb{Z} \to \mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$ và một số nguyên tố $p$, vành thớ là $\mathbb{F}_p[x]/(x^2 + 1)$. Có ba trường hợp (@fig:lclz-gaussian-fibres), và chúng chính là các điểm mà @sec:prsp-opening đã tìm bằng tay.

1. Tại $p = 2$, ta có $x^2 + 1 = (x + 1)^2$. Thớ là một điểm $(1 + i)$, và vành thớ $\mathbb{F}_2[x]/((x + 1)^2)$ có phần tử lũy linh $x + 1$.
2. Tại $p = 3$ và $p = 7$, đa thức $x^2 + 1$ bất khả quy. Thớ là một điểm $(p)$, với trường thặng dư $\mathbb{F}_{p^2}$.
3. Tại $p = 5$, ta có $x^2 + 1 = (x - 2)(x - 3)$, và theo định lý phần dư Trung Hoa vành thớ là $\mathbb{F}_5 \times \mathbb{F}_5$. Thớ có hai điểm, $(2 + i) = (5, i - 3)$ và $(2 - i) = (5, i - 2)$. Trường hợp $p = 13$ cũng vậy, với các nghiệm $5$ và $8$.

Trên $(0)$ vành thớ là $\mathbb{Q}[x]/(x^2 + 1) = \mathbb{Q}(i)$, một điểm, đó là iđêan không của $\mathbb{Z}[i]$.

Mặt phẳng $\operatorname{Spec}\mathbb{Z}[x]$ của Chương 1 là một họ cùng loại. Với $\mathbb{Z} \to \mathbb{Z}[x]$, vành thớ trên $p$ là $\mathbb{F}_p[x]$, nên thớ là đường thẳng $\operatorname{Spec}\mathbb{F}_p[x]$, và thớ trên $(0)$ là $\operatorname{Spec}\mathbb{Q}[x]$. Các thớ của $\mathbb{Z}[i]$ là các điểm của những đường thẳng này chứa $x^2 + 1$.

::: figure fig:lclz-gaussian-fibres {fig=a7-lclz-gaussian-fibres width=0.9}
Các thớ của $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ trên năm số nguyên tố. Trên $2$, một điểm mang một phần tử lũy linh, được vẽ có vòng bao quanh. Trên $3$ và $7$, một điểm có trường thặng dư $\mathbb{F}_{p^2}$, được vẽ lớn và rỗng. Trên $5$ và $13$, thớ có hai điểm.
:::

Phép thử này cũng dùng được cho $\mathbb{Z}[\sqrt{d}] = \mathbb{Z}[x]/(x^2 - d)$ với $d$ không chính phương. Chương trình dưới đây phân tích $x^2 - d$ theo môđun $p$ bằng `rings.Fibre`, hàm tìm nghiệm của gói `rings` của A7, và gọi tên trường hợp. Các phép kiểm thử chạy nó cho $\mathbb{Z}[i]$ trên $2, 3, 5, 7, 13$ và cho $\mathbb{Z}[\sqrt{-5}]$ trên $2, 3, 5, 7$.

::: algorithm alg:lclz-fibre-quadratic (Thớ của $\mathbb{Z} \to \mathbb{Z}[\sqrt{d}]$ trên $p$)
Đầu vào: một số nguyên $d$ không chính phương, và một số nguyên tố $p$. Đầu ra: phân rã, trơ hoặc phân nhánh, cùng các nghiệm của $x^2 - d$ theo môđun $p$.

```go file=examples/A7/localize/localize.go region=fibre-quadratic
pts := rings.Fibre(0, -d, p) // the roots of x^2 - d in F_p, or one point -1 when there is none
switch {
case pts[0].Root < 0:
    return Fibre{Kind: "inert"} // x^2 - d is irreducible, the fibre ring is the field F_{p^2}
case pts[0].Double:
    return Fibre{Kind: "ramified", Roots: []int{pts[0].Root}, Nilpotent: true} // (x - r)^2 gives x - r nilpotent
default:
    return Fibre{Kind: "split", Roots: []int{pts[0].Root, pts[1].Root}} // F_p x F_p by the Chinese remainder theorem
}
```
:::

Một thớ có thể rỗng. Ánh xạ $k[x] \to k[x, y]/(xy - 1)$ chiếu hypebol xuống đường thẳng (@fig:lclz-hyperbola). Trên điểm $(x - a)$, vành thớ là $k[y]/(ay - 1)$. Với $a \neq 0$ vành này là $k$, một điểm $y = 1/a$. Với $a = 0$ nó là $k[y]/(-1) = 0$, không có iđêan nguyên tố nào. Trên mọi iđêan nguyên tố $\mathfrak{p}$ khác, lớp của $x$ là phần tử khả nghịch của $k(\mathfrak{p})$, và vành thớ $k(\mathfrak{p})[y]/(\bar{x}y - 1) \cong k(\mathfrak{p})$ cho một điểm. Vậy ảnh của $\varphi^*$ là $D(x)$.

::: figure fig:lclz-hyperbola {fig=a7-lclz-hyperbola width=0.7}
Hypebol $xy = 1$ nằm trên đường thẳng. Trên mỗi $a \neq 0$, đường thẳng đứng cắt đường cong tại một điểm. Trên $a = 0$ nó không cắt gì, và thớ là rỗng.
:::

::: check chk:lclz-fibres
1. Tìm $k(\mathfrak{p})$ với $\mathfrak{p} = (y - x^2)$ trong $k[x, y]$.
2. Mô tả thớ của $\mathbb{Z} \to \mathbb{Z}[\sqrt{-5}]$ trên $3$.
3. Mô tả thớ của $k[x] \to k[x, y]/(y^2 - x)$ trên $(x - 1)$ và trên $(x)$, với $k$ có đặc số khác $2$.
:::
