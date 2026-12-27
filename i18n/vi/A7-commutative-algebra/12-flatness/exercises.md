---
title: "Bài tập"
source: content/A7-commutative-algebra/12-flatness/exercises.md
source_hash: "5d98686a"
translator: agent
reviewed_by: ""
---

::: exercise exr:flt-rationals {level=1}
Dùng @thm:flt-ideal-criterion để chứng tỏ rằng $\mathbb{Q}$ là một $\mathbb{Z}$-môđun phẳng và $\mathbb{Z}/2$ thì không. Cho một đồng cấu đơn ánh giữa các $\mathbb{Z}$-môđun không còn là đơn ánh sau khi lấy tích tensor với $\mathbb{Z}/2$.
:::

::: exercise exr:flt-summand {level=1}
Chứng tỏ từ định nghĩa rằng một hạng tử trực tiếp của một môđun phẳng là phẳng. Một môđun con của một môđun phẳng có phẳng không?
:::

::: exercise exr:flt-not-faithful {level=1}
Chứng tỏ rằng $\mathbb{Z} \to \mathbb{Q}$ là phẳng và không phẳng trung thành. Tìm một dãy các $\mathbb{Z}$-môđun không khớp nhưng trở thành khớp sau khi lấy tích tensor với $\mathbb{Q}$. Với những tập nhân $S \subseteq \mathbb{Z}$ nào có $0 \notin S$ thì $\mathbb{Z} \to S^{-1}\mathbb{Z}$ là phẳng trung thành?
:::

::: exercise exr:flt-dedekind {level=2}
Chứng minh @prop:flt-dedekind.

1. Chứng tỏ rằng một môđun phẳng trên một miền nguyên bất kỳ là không xoắn.
2. Cho $M$ là không xoắn trên miền Dedekind $A$. Chứng tỏ rằng $M_{\mathfrak{m}}$ không xoắn trên $A_{\mathfrak{m}}$, và nó phẳng.
3. Kết luận. Môđun $\mathbb{Z}[\sqrt{-5}]/(3)$ có phẳng trên $\mathbb{Z}[\sqrt{-5}]$ không?
:::

::: exercise exr:flt-xy-family {level=2}
Cho $B = k[x, y, t]/(xy - t)$.

1. Chứng tỏ rằng $B$ phẳng trên $k[t]$, bằng xoắn và bằng @eq:flt-xy-basis. Chứng minh rằng các phần tử trong @eq:flt-xy-basis độc lập tuyến tính trên $k[t]$.
2. Đồng cấu $k[t] \to B$ có phẳng trung thành không?
3. Biểu diễn phép nhân $x^i \cdot y^j$ theo cơ sở này. Nó trở thành gì trong thớ trên $t = 0$?
:::

::: exercise exr:flt-axes {level=2}
Cho $B = k[x, y]/(xy)$, xem như một đại số trên $A = k[x]$.

1. Chứng tỏ rằng $B$ không phẳng trên $A$, bằng một hệ thức không tầm thường.
2. Tìm hạt nhân của $\mu_I : I \otimes_A B \to B$ với $I = (x)$.
3. Với những iđêan nguyên tố $\mathfrak{p}$ nào của $A$ thì $B_{\mathfrak{p}}$ phẳng trên $A_{\mathfrak{p}}$?
:::

::: exercise exr:flt-local {level=2}
Chứng minh @prop:flt-local.

1. Cho $N$ là một $A_{\mathfrak{p}}$-môđun. Chứng tỏ rằng $N \otimes_A M \cong N \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{p}}$, và suy ra rằng phần 1 kéo theo phần 2.
2. Với một $A$-môđun $N$, chứng tỏ rằng $(N \otimes_A M)_{\mathfrak{m}} \cong N_{\mathfrak{m}} \otimes_{A_{\mathfrak{m}}} M_{\mathfrak{m}}$, và suy ra rằng phần 3 kéo theo phần 1.
:::

::: exercise exr:flt-local-faithful {level=2}
Cho $\varphi : A \to B$ là một đồng cấu vành giữa các vành địa phương.

1. Chứng tỏ mệnh đề đảo của @cor:flt-local-faithful: nếu $\varphi$ là phẳng trung thành thì nó là một đồng cấu địa phương. Cho một đồng cấu phẳng giữa các vành địa phương mà không phẳng trung thành.
2. Cho $\varphi$ là một đồng cấu địa phương phẳng. Chứng tỏ rằng $A$ là một miền nguyên nếu $B$ là miền nguyên, và $A$ là Noether nếu $B$ là Noether. Dùng @eq:flt-contract.
:::

::: exercise exr:flt-not-projective {level=2}
Cho $A = \prod_{n \ge 1} \mathbb{F}_2$, và cho $I$ là iđêan gồm các dãy chỉ có hữu hạn số hạng bằng một.

1. Chứng tỏ rằng mọi iđêan hữu hạn sinh của $A$ được sinh bởi một phần tử $e$, với $e^2 = e$. Suy ra rằng mọi $A$-môđun đều phẳng.
2. Chứng tỏ rằng $A/I$ không xạ ảnh.
:::

::: exercise exr:flt-cusp {level=2}
Cho $A = k[x^2, x^3] \subseteq B = k[x]$, $\mathfrak{q} = xB$ và $\mathfrak{p} = \mathfrak{q} \cap A$.

1. Chứng tỏ rằng $A \subseteq B$ có tính đi xuống.
2. Chứng tỏ rằng $B/\mathfrak{p}B$ có số chiều $2$ trên $k$, và $B$ không phẳng trên $A$. Dùng @thm:flt-local-free.
:::

::: exercise exr:flt-ideal-criterion {level=3}
Chứng minh rằng phần 2 của @thm:flt-ideal-criterion kéo theo phần 1 mà không dùng các môđun đặc trưng. Cho $\mu_I$ là đơn ánh với mọi iđêan $I$.

1. Cho $K \subseteq A^n$ là một môđun con. Chứng tỏ bằng quy nạp theo $n$ rằng $K \otimes_A M \to M^n$ là đơn ánh. Dùng $K \cap A^{n - 1}$ và iđêan gồm các tọa độ cuối của $K$.
2. Cho $N$ hữu hạn sinh và $N' \subseteq N$. Viết $N = A^n/K$ và $N' = L/K$, và chứng tỏ rằng $N' \otimes_A M \to N \otimes_A M$ là đơn ánh.
3. Bỏ điều kiện đặt lên $N$.
:::

::: exercise exr:flt-equational {level=3}
1. Suy ra phần 3 của @thm:flt-equational từ phần 2 bằng quy nạp theo số hàng $m$ của $P$, không dùng tích tensor.
2. Cho $M$ phẳng và $N$ có trình bày hữu hạn. Chứng tỏ rằng mọi ánh xạ tuyến tính $N \to M$ là một hợp $N \to A^q \to M$ với một $q$ nào đó.
3. Chứng tỏ rằng một môđun $M$ có tính chất trong phần 2 với mọi $N$ có trình bày hữu hạn là phẳng.
:::

::: exercise exr:flt-going-down {level=3}
Đây là một chứng minh thứ hai của @thm:flt-going-down. Cho $A \to B$ phẳng, $\mathfrak{p}' \subseteq \mathfrak{p}$ là các iđêan nguyên tố của $A$, và $\mathfrak{q}$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}$.

1. Chứng tỏ rằng $A_{\mathfrak{p}}/\mathfrak{p}'A_{\mathfrak{p}}$ là một vành con của $k(\mathfrak{p}')$. Suy ra rằng $B_{\mathfrak{q}} \otimes_A k(\mathfrak{p}') \neq 0$, và tìm $\mathfrak{q}'$.
2. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $B$ tối tiểu trên $\mathfrak{p}B$, trong đó bây giờ $\mathfrak{p}$ là một iđêan nguyên tố bất kỳ của $A$. Chứng tỏ rằng $\mathfrak{q}$ nằm trên $\mathfrak{p}$. Dùng @eq:flt-blow-up và $\mathfrak{p} = (y)$ để chứng tỏ rằng điều này có thể sai khi đồng cấu không phẳng.
:::

::: exercise exr:flt-blow-up {level=3}
Cho $\varphi : A = k[x, y] \to B = k[x, u]$ với $y \mapsto xu$.

1. Dùng @prop:flt-dimension-formula để chứng tỏ rằng $\varphi$ không phẳng.
2. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $B$ và $\mathfrak{p} = \varphi^{-1}(\mathfrak{q})$. Chứng tỏ rằng $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ phẳng đúng khi $x \notin \mathfrak{q}$.
:::

::: exercise exr:flt-serre {level=4 source=serre1956}
Cho $A = \mathbb{C}[x_1, \dots, x_n]_{(x_1, \dots, x_n)}$, và cho $H$ là vành các chuỗi lũy thừa theo $x_1, \dots, x_n$ hội tụ ở gần $0$. Serre đã chứng tỏ rằng $H$ phẳng trên $A$. Bạn có thể dùng việc $H$ là một vành địa phương Noether với iđêan tối đại $\mathfrak{n} = (x_1, \dots, x_n)H$.

1. Chứng tỏ rằng $A$ và $H$ có cùng một đầy đủ hóa $C = \mathbb{C}[[x_1, \dots, x_n]]$, đối với $\mathfrak{m} = (x_1, \dots, x_n)A$ và $\mathfrak{n}$.
2. Cho $A \to H \to C$ là các đồng cấu vành với $C$ phẳng trên $A$ và phẳng trung thành trên $H$. Chứng tỏ rằng $H$ phẳng trên $A$.
3. Chứng tỏ rằng $A \to H$ là phẳng trung thành. Cho $f, f_1, \dots, f_m$ là các đa thức với $f = \sum_i h_i f_i$ và mọi $h_i \in H$. Chứng tỏ rằng có một đa thức $g$ với $g(0) \ne 0$ và $gf \in (f_1, \dots, f_m)$ trong $\mathbb{C}[x_1, \dots, x_n]$.
:::

::: exercise exr:flt-local-criterion {level=4 source=grothendieck1961}
Cho $(A, \mathfrak{m}) \to (B, \mathfrak{n})$ là một đồng cấu địa phương giữa các vành địa phương Noether và $M$ là một $B$-môđun hữu hạn sinh. Tiêu chuẩn địa phương của Grothendieck kéo theo rằng $M$ phẳng trên $A$ ngay khi $\mu_{\mathfrak{m}} : \mathfrak{m} \otimes_A M \to M$ là đơn ánh. Hãy chứng minh điều này. Nói rằng một $A$-môđun $N$ là tốt nếu $X \otimes_A M \to Y \otimes_A M$ là đơn ánh với mọi dãy khớp $0 \to X \to Y \to N \to 0$.

1. Cho $0 \to X \to F \to N \to 0$ khớp với $F$ tự do và $X \otimes_A M \to F \otimes_A M$ đơn ánh. Chứng tỏ rằng $N$ là tốt. Với một dãy khác $0 \to X' \to Y' \to N \to 0$, dùng môđun $P$ gồm các cặp trong $Y' \times F$ có cùng ảnh trong $N$. Suy ra rằng $A/\mathfrak{m}$ là tốt.
2. Cho $N_1 \subseteq N$ với $N_1$ và $N/N_1$ là tốt. Chứng tỏ rằng $N$ là tốt. Vậy mọi $A$-môđun có độ dài hữu hạn đều tốt.
3. Cho $I$ là một iđêan của $A$ và $z \in I \otimes_A M$ với $\mu_I(z) = 0$. Chứng tỏ rằng $z$ nằm trong ảnh của $(I \cap \mathfrak{m}^n) \otimes_A M$ với mọi $n$. Kết luận bằng bổ đề Artin-Rees và @thm:acmp-krull-intersection cho $B$-môđun $I \otimes_A M$.
:::

::: exercise exr:flt-compute {level=2 compute=true}
Chạy @alg:flt-fibres trên $k[x, y] \to k[x, u]$, $y \mapsto xu$, với các điểm $(0, 0)$, $(1, 0)$ và $(1, 2)$. Viết ra các thớ và chiều của chúng. Làm tương tự với $(x, u) \mapsto (x^2, u^2)$, và giải thích sự khác nhau bằng tính phẳng.
:::

::: exercise exr:flt-lean {level=2 lean=true}
Trong Mathlib, một môđun phẳng là `Module.Flat`. Chứng minh rằng một môđun phẳng có trình bày hữu hạn trên một vành địa phương là tự do.

```lean
import Mathlib

example (A M : Type*) [CommRing A] [IsLocalRing A] [AddCommGroup M] [Module A M]
    [Module.FinitePresentation A M] [Module.Flat A M] : Module.Free A M := by
  sorry
```
:::

::: lean exr:flt-lean
:::
