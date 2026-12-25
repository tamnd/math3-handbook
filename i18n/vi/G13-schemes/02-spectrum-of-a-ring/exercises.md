---
title: "Bài tập"
source: content/G13-schemes/02-spectrum-of-a-ring/exercises.md
source_hash: "11a11f78"
translator: agent
reviewed_by: ""
---

::: exercise exr:aff-eighty-four {level=1}
1. Tìm các không điểm của $84$ trên $\operatorname{Spec}\mathbb{Z}$ cùng với cấp của chúng, và các giá trị của nó tại $5$, $11$, $13$ và tại điểm $(0)$.
2. Tìm số $n > 0$ nhỏ nhất có cùng các không điểm với $84$, không kể đến cấp, và có giá trị $1$ tại $5$.
:::

::: exercise exr:aff-real-points {level=1}
1. Tìm các không điểm của $f = x^4 - 1$ trên $\operatorname{Spec}\mathbb{R}[x]$ và trên $\operatorname{Spec}\mathbb{C}[x]$, cùng với các trường thặng dư của chúng.
2. Tìm giá trị của $x^3$ tại điểm $(x^2 + x + 1)$ của $\operatorname{Spec}\mathbb{R}[x]$.
3. Cho $f \in \mathbb{R}[x]$ với $f \ne 0$. Chứng tỏ rằng tổng của $\operatorname{ord}_x(f) \, [\kappa(x) : \mathbb{R}]$ trên các điểm đóng $x$ là $\deg f$. Ở đây $\operatorname{ord}_x(f)$ là số mũ trong $f$ của đa thức monic sinh ra $\mathfrak{p}_x$.
:::

::: exercise exr:aff-z12-open-sets {level=1}
Với mỗi tập mở $U$ của $\operatorname{Spec}\mathbb{Z}/12$, tìm mọi $f \in \mathbb{Z}/12$ với $D(f) = U$. Sau đó tìm vành các hàm trên mỗi $U$. Những $f$ nào là lũy đẳng?
:::

::: exercise exr:aff-value-fraction {level=1}
Cho $s = (x^2 + 1)/x$ trên tập mở $D(x)$ của $\operatorname{Spec}\mathbb{Q}[x]$.

1. Tìm các giá trị của $s$ tại $(x - 2)$ và tại $(x^2 - 2)$.
2. Tại những điểm nào $s$ có giá trị $0$? Tại những điểm nào nó có giá trị $2$?
:::

::: exercise exr:aff-empty-basic {level=2}
Cho $A$ là một vành và $s, f \in A$.

1. Chứng tỏ rằng $D(f)$ là rỗng khi và chỉ khi $f$ lũy linh. Chứng tỏ điều mạnh hơn: phần tử $s$ có giá trị $0$ tại mọi điểm của $D(f)$ khi và chỉ khi $fs$ lũy linh.
2. Chứng tỏ rằng $s$ là $0$ như một hàm trên $D(f)$ khi và chỉ khi $f^ns = 0$ với một $n \ge 0$ nào đó.
3. Tìm $n$ với $s = x$ và $f = y$ trong $k[x, y]/(x^2, xy^3)$. Mô tả tập mở mà trên đó $x$ là $0$.
:::

::: exercise exr:aff-product {level=2}
Cho $A$ và $B$ là các vành.

1. Chứng tỏ rằng $\operatorname{Spec}(A \times B)$ là hợp rời của hai không gian con mở đẳng cấu với $\operatorname{Spec} A$ và $\operatorname{Spec} B$. Mở rộng điều này cho các tích hữu hạn của các vành.
2. Chứng tỏ rằng phổ của một tích vô hạn của các vành khác không $A_i$ có các điểm nằm ngoài hợp của các tập mở $\operatorname{Spec} A_i$.
:::

::: exercise exr:aff-injective {level=2}
Cho $f : \operatorname{Spec} B \to \operatorname{Spec} A$ là cấu xạ của $\varphi : A \to B$.

1. Chứng tỏ rằng $\varphi$ là đơn ánh khi và chỉ khi $f^\flat : \mathcal{O}_{\operatorname{Spec} A} \to f_\ast\mathcal{O}_{\operatorname{Spec} B}$ là đơn ánh.
2. Chứng tỏ rằng khi đó ảnh của $f$ là trù mật. Có phải $\varphi$ là đơn ánh mỗi khi ảnh của $f$ trù mật không?
:::

::: exercise exr:aff-contact {level=2}
Cho $k$ là một trường.

1. Tìm vành của giao theo nghĩa lược đồ của $y = x^2$ và $y = x^3$. Chứng tỏ rằng vành địa phương của nó tại gốc tọa độ có độ dài $2$.
2. Cho $F, G \in k[x]$ khác nhau, với $F(0) = G(0)$. Tìm độ dài của vành địa phương tại $(0, F(0))$ của giao của $y = F(x)$ và $y = G(x)$.
:::

::: exercise exr:aff-reducible-curve {level=2}
Cho $B = \mathbb{Z}[x]/(4x - 2)$. Tìm mọi điểm của $\operatorname{Spec} B$. Chứng tỏ rằng $B \cong \mathbb{F}_2[x] \times \mathbb{Z}[1/2]$, và tìm phần tử lũy đẳng của $B$ ứng với tích này.
:::

::: exercise exr:aff-infinite-cover {level=3}
1. Cho $(f_i)_{i \in I}$ là một họ bất kỳ trong $A$ sinh ra iđêan đơn vị, và cho $M$ là một $A$-môđun. Từ @thm:aff-exact, suy ra rằng $0 \to M \to \prod_i M_{f_i} \to \prod_{i, j} M_{f_if_j}$ là khớp.
2. Cho $A = k[x]$, và lấy họ chỉ có một phần tử $f_1 = x$. Tìm một môđun mà ánh xạ đầu tiên không phải là đơn ánh, và một môđun mà dãy không khớp ở giữa.
:::

::: exercise exr:aff-punctured-ring {level=3}
Cho $A$ là một vành bất kỳ, $X = \operatorname{Spec} A[x, y]$ và $U = D(x) \cup D(y)$.

1. Chứng tỏ rằng phép thu hẹp $A[x, y] \to \Gamma(U, \mathcal{O}_X)$ là một đẳng cấu.
2. Với những vành $A$ nào thì $U$ là một lược đồ afin?
:::

::: exercise exr:aff-quasi-compact {level=3}
Cho $U$ là một tập con mở của $\operatorname{Spec} A$.

1. Chứng tỏ rằng $U$ là tựa compact khi và chỉ khi nó là hợp của hữu hạn tập mở cơ bản. Chứng tỏ rằng điều này cũng tương đương với việc phần bù của nó là $V(J)$ với một iđêan hữu hạn sinh $J$.
2. Cho $A$ là vành gồm mọi dãy $(a_1, a_2, \dots)$ trong $\mathbb{F}_2$, và cho $I$ là iđêan gồm các dãy chỉ có hữu hạn số hạng bằng $1$. Chứng tỏ rằng $U = \operatorname{Spec} A \setminus V(I)$ là một không gian rời rạc vô hạn, và nó không tựa compact.
3. Chứng tỏ rằng phép thu hẹp $A \to \Gamma(U, \mathcal{O})$ vẫn là một đẳng cấu.
:::

::: exercise exr:aff-ultrafilters {level=3}
Một *siêu lọc* trên một tập $S$ là một tập $F$ gồm các tập con của $S$ với ba tính chất. Nếu $P, Q \in F$ thì $P \cap Q \in F$. Nếu $P \in F$ và $P \subseteq Q \subseteq S$ thì $Q \in F$. Với mỗi $P \subseteq S$, đúng một trong hai tập $P$ và $S \setminus P$ nằm trong $F$. Cho $A$ là vành gồm mọi hàm $\mathbb{N} \to \mathbb{F}_2$, và cho $1_P \in A$ là hàm bằng $1$ trên $P$ và bằng $0$ bên ngoài $P$.

1. Chứng tỏ rằng $\mathfrak{p} \mapsto \{ P : 1_P \notin \mathfrak{p} \}$ là một song ánh từ $\operatorname{Spec} A$ đến tập các siêu lọc trên $\mathbb{N}$.
2. Những siêu lọc nào nằm trong $D(1_P)$? Những siêu lọc nào ứng với các số $n \in \mathbb{N}$? Chứng tỏ rằng còn có những siêu lọc khác.
:::

::: exercise exr:aff-unit-counit {level=3}
Theo @thm:aff-adjunction, hàm tử $\Gamma$ từ các không gian vành địa phương đến phạm trù đối của phạm trù các vành có liên hợp phải là $\operatorname{Spec}$ (@def:adj-adjunction).

1. Mô tả đơn vị $u_X : X \to \operatorname{Spec}\Gamma(X, \mathcal{O}_X)$ của phép liên hợp trên các điểm, và mô tả đối đơn vị. Kiểm tra hai đẳng thức tam giác.
2. Tìm $u_X$ khi $X$ là hợp rời của vô hạn bản sao của $\operatorname{Spec}\mathbb{F}_2$, mỗi $n \in \mathbb{N}$ một bản. Ánh xạ $u_X$ có phải là một ánh xạ mở không?
:::

::: exercise exr:aff-hausdorff {level=3}
1. Chứng tỏ rằng $\operatorname{Spec} A$ là một không gian Hausdorff khi và chỉ khi mọi iđêan nguyên tố của $A$ là tối đại. Bạn có thể dùng @exr:prsp-reduced-dim-zero.
2. Cho $A$ là một vành rút gọn có phổ Hausdorff. Chứng tỏ rằng mọi thớ của bó cấu trúc là một trường. Có đúng là $A$ là một tích của các trường không?
:::

::: exercise exr:aff-finite-space {level=4 source=hochster1969}
Cho $X$ là một không gian $T_0$ hữu hạn. Chứng tỏ rằng $X$ đồng phôi với $\operatorname{Spec} A$ với một vành $A$ nào đó. Gợi ý: dùng quy nạp theo số điểm, với các $\mathbb{Q}$-đại số. Lấy một điểm $w$ sao cho $\{ w \}$ là mở, và một vành $C$ cho $X \setminus \{ w \}$. Sau đó nối $C$ với một vành con của một miền nguyên có hữu hạn iđêan tối đại, trong đó $w$ là iđêan nguyên tố $(0)$.
:::

::: exercise exr:aff-five-fractions {level=2 compute=true}
Dùng @alg:aff-glue.

1. Trên $\operatorname{Spec}\mathbb{Z}$, dán năm phân số $\frac{19635}{1155}$, $\frac{13090}{770}$, $\frac{7854}{462}$, $\frac{5610}{330}$, $\frac{3570}{210}$. Bạn có thể bỏ đi một trong số chúng không?
2. Trong $\mathbb{F}_7[x]$ cho $f_i = \prod_{j \ne i}(x - j)$ với $i, j = 0, \dots, 4$, cho $g = 5x^3 + x^2 + 3$, và dán các $gf_i/f_i$ trên $\operatorname{Spec}\mathbb{F}_7[x]$. Sau đó dán $v_if_i/f_i$ với $v = (3, 2, 5, 0, 3)$ trên lược đồ con đóng $x(x - 1)(x - 2)(x - 3)(x - 4) = 0$. Vì sao kết quả giống nhau?
3. Cho $m = 27720 = 8 \cdot 9 \cdot 5 \cdot 7 \cdot 11$. Trên $\operatorname{Spec}\mathbb{Z}/m$, lấy $f_i = m/q_i$ với $q = (8, 9, 5, 7, 11)$, và dán các phân thức $i f_i/f_i$, $i = 1, \dots, 5$. Kết quả là nghiệm của năm đồng dư thức nào?
:::

::: exercise exr:aff-lean {level=2 lean=true}
Chứng minh $D(fg) = D(f) \cap D(g)$, trước hết trên giấy rồi trong Lean. Trong Mathlib, các điểm của `PrimeSpectrum R` là các iđêan nguyên tố `x.asIdeal`, và `⊓` là giao của các tập mở. Đừng dùng `PrimeSpectrum.basicOpen_mul`.

```lean
import Mathlib.RingTheory.Spectrum.Prime.Topology

open PrimeSpectrum in
example (R : Type*) [CommRing R] (f g : R) :
    basicOpen (f * g) = basicOpen f ⊓ basicOpen g := by
  sorry
```
:::

::: lean exr:aff-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn một con số có thể là một hàm như thế nào, và cực điểm của $7/12$ tại $3$ là gì.
- Thảo luận với nhóm của bạn: bạn được gì khi kể $(0)$ là một điểm của $\operatorname{Spec}\mathbb{Z}$?
- Dạy cách dán $42/6$, $70/10$ và $105/15$ cho một người biết các phân hoạch đơn vị trong giải tích. Cái gì thay chỗ các hàm bướu?
- Dự án: vẽ $\operatorname{Spec}\mathbb{Z}[x]$ trên các số nguyên tố đến $13$ với đường cong $x^3 - x - 1 = 0$. Tìm các điểm của nó bằng một chương trình. Sau đó tìm cả thớ trên $23$, và giải thích những gì bạn thấy.
