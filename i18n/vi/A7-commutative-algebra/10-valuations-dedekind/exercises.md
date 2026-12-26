---
title: "Bài tập"
source: content/A7-commutative-algebra/10-valuations-dedekind/exercises.md
source_hash: "d9e4e2b2"
translator: agent
reviewed_by: ""
---

Ở đây $k$ là một trường, $P$, $Q$ và $Q'$ là các iđêan của @sec:dede-opening, và $v_{\mathfrak{p}}$ là định giá của một iđêan nguyên tố khác không $\mathfrak{p}$ của một miền Dedekind.

::: exercise exr:dede-p-squared {level=1}
Cho $A = \mathbb{Z}[\sqrt{-5}]$. Tính $P^2$ từ các phần tử sinh $2$ và $1 + \sqrt{-5}$, và chứng minh rằng $P^2 = (2)$. Suy ra $P^{-1} = A + \tfrac12(1 + \sqrt{-5})A$.
:::

::: exercise exr:dede-z-p {level=1}
Cho $p$ là một số nguyên tố. Từ các định nghĩa, chứng minh rằng $v_p$ là một định giá rời rạc trên $\mathbb{Q}$, rằng vành của nó là $\mathbb{Z}_{(p)}$, và rằng $p$ là một phần tử đơn trị hóa. Liệt kê các iđêan của $\mathbb{Z}_{(p)}$.
:::

::: exercise exr:dede-power-series {level=1}
Chứng minh rằng một chuỗi trong $k[[x]]$ có hệ số tự do khác không thì khả nghịch. Suy ra rằng các phần tử khác không của trường các thương của $k[[x]]$ là các $x^nu$ với $n \in \mathbb{Z}$ và $u$ khả nghịch, và rằng $k[[x]]$ là một DVR.
:::

::: exercise exr:dede-which {level=1}
Với mỗi miền nguyên $\mathbb{Q}$, $\mathbb{Z}_{(5)}$, $\mathbb{Z}[1/5]$, $\mathbb{Z}[\sqrt{-3}]$, $k[x, y]$ và vành của @ex:dede-lex, quyết định nó có phải là một vành định giá, một DVR và một miền Dedekind hay không.
:::

::: exercise exr:dede-intersection {level=2}
Cho $A$ là một vành con của một trường $K$, và cho $\alpha \in K$ không nguyên trên $A$.

1. Chứng minh rằng $\alpha^{-1}$ không khả nghịch trong $A[\alpha^{-1}]$.
2. Dùng @thm:dede-existence để tìm một vành định giá $V$ của $K$ với $A \subseteq V$ và $\alpha \notin V$. Điều này hoàn tất chứng minh của @cor:dede-intersection.
:::

::: exercise exr:dede-lex {level=2}
Cho $V \subset k(x, y)$ là vành định giá của @ex:dede-lex.

1. Chứng minh rằng $v(k(x, y)^\times) = \mathbb{Z}^2$, và rằng $V/(y) \cong k$.
2. Cho $W = k(y)[x]_{(x)}$, và viết $h(0, y) \in k(y)$ cho ảnh của $h \in W$ dưới phép thế $x \mapsto 0$. Chứng minh rằng $V = \{h \in W : h(0, y) \in k[y]_{(y)}\}$.
3. Chứng minh rằng $W = V_{\mathfrak{p}}$ với iđêan nguyên tố $\mathfrak{p} = xW$ của $V$.
:::

::: exercise exr:dede-three-splits {level=2}
Cho $A = \mathbb{Z}[\sqrt{-5}]$.

1. Chứng minh rằng $QQ' = (3)$, $PQ = (1 + \sqrt{-5})$ và $PQ' = (1 - \sqrt{-5})$ bằng chuẩn và quan hệ bao hàm.
2. Phân tích $(21)$, và tìm mọi cách phân tích số $21$ thành các số bất khả quy, sai khác thứ tự và các phần tử khả nghịch.
:::

::: exercise exr:dede-two-generators {level=2}
Cho $A$ là một miền Dedekind và $I$ là một iđêan khác không.

1. Với một iđêan nguyên tố khác không $\mathfrak{p}$ và $n \ge 1$, chứng minh rằng mọi iđêan của $A/\mathfrak{p}^n$ là iđêan chính.
2. Chứng minh rằng mọi iđêan của $A/I$ là iđêan chính.
3. Suy ra @prop:dede-two-generators cho các iđêan của $A$ từ phần 2.
:::

::: exercise exr:dede-semilocal {level=2}
Chứng minh rằng một miền Dedekind chỉ có hữu hạn iđêan nguyên tố là một miền iđêan chính. Chứng minh của bạn có bao gồm các trường không?
:::

::: exercise exr:dede-hyperelliptic {level=2}
Cho $k$ có đặc số khác $2$, cho $f \in k[x]$ không có nhân tử bình phương và có bậc ít nhất là $1$, và cho $B = k[x, y]/(y^2 - f)$.

1. Chứng minh rằng $B$ là bao đóng nguyên của $k[x]$ trong $k(x)(\sqrt f)$. Suy ra rằng $B$ là một miền Dedekind.
2. Chứng minh rằng $k[x, y]/(y^2 - x^2(x + 1))$ là một miền nguyên và không phải là một miền Dedekind.
:::

::: exercise exr:dede-dvr {level=3}
Cho $A$ là một miền nguyên Noether địa phương có số chiều $1$ với iđêan tối đại $\mathfrak{m}$.

1. Chứng minh rằng các điều kiện của @thm:dede-dvr tương đương với mỗi điều kiện sau: (5) $\dim_{A/\mathfrak{m}} \mathfrak{m}/\mathfrak{m}^2 = 1$; (6) $A$ là một vành định giá.
2. Chứng minh bước từ 2 đến 3 của định lý bằng ngôn ngữ của @eq:dede-inverse. Chứng minh rằng $\mathfrak{m}^{-1} \ne A$, và rằng $\mathfrak{m}\mathfrak{m}^{-1} = A$ nếu $A$ đóng nguyên. Sau đó chứng minh rằng một iđêan khả nghịch của một miền nguyên địa phương là iđêan chính.
:::

::: exercise exr:dede-factorization {level=3}
Chứng minh phần 1 của @thm:dede-factorization mà không dùng iđêan nghịch đảo. Cho $I$ là một iđêan khác không của một miền Dedekind $A$.

1. Chứng minh rằng chỉ có hữu hạn iđêan nguyên tố chứa $I$.
2. Với một iđêan nguyên tố khác không $\mathfrak{p}$, cho $n_{\mathfrak{p}}$ là số mũ với $IA_{\mathfrak{p}} = \mathfrak{p}^{n_{\mathfrak{p}}}A_{\mathfrak{p}}$. Chứng minh rằng $I$ và $\prod_{\mathfrak{p}} \mathfrak{p}^{n_{\mathfrak{p}}}$ có cùng địa phương hóa tại mọi iđêan tối đại, và kết luận rằng chúng bằng nhau.
3. Chứng minh rằng $I$ xác định các số mũ này.
:::

::: exercise exr:dede-class-group {level=3}
Chứng minh @prop:dede-class-z-sqrt-5 mà không dùng dàn. Cho $A = \mathbb{Z}[\sqrt{-5}]$ và $K = \mathbb{Q}(\sqrt{-5})$, với $N(a + b\sqrt{-5}) = a^2 + 5b^2$ cho $a, b \in \mathbb{Q}$.

1. Chứng minh rằng với mỗi $\alpha \in K$, có $t \in \{1, 2\}$ và $\gamma \in A$ với $N(t\alpha - \gamma) < 1$.
2. Cho $I$ là một iđêan khác không và $\beta \in I$ là một phần tử khác không có chuẩn nhỏ nhất. Chứng minh rằng $2I \subseteq \beta A$.
3. Suy ra rằng mọi lớp chứa một iđêan chia hết $(2)$, và hoàn tất chứng minh.
:::

::: exercise exr:dede-sum {level=3}
Cho $R$ là một miền Dedekind.

1. Cho $I$ và $J$ là các iđêan khác không sao cho $a + b = 1$ với $a \in I$, $b \in J$ nào đó. Chứng minh rằng $(x, y) \mapsto (x + y, bx - ay)$ là một đẳng cấu $I \oplus J \to R \oplus IJ$. Viết nó ra cho $P \oplus Q$.
2. Suy ra @prop:dede-sum và phần 2 của @thm:dede-steinitz.
3. Cho $M$, $M'$ và $N$ là các $R$-môđun xạ ảnh hữu hạn sinh với $M \oplus N \cong M' \oplus N$. Chứng minh rằng $M \cong M'$.
:::

::: exercise exr:dede-kummer {level=4 source=kummer1847}
Kummer thấy rằng các số nguyên dựng từ một căn bậc 23 của đơn vị không phân tích theo một cách duy nhất. Cho $\zeta = e^{2\pi i/23}$ và $A = \mathbb{Z}[\zeta]$.

1. Chứng minh rằng $\zeta \mapsto 2$ xác định một đồng cấu vành từ $A$ lên $\mathbb{F}_{47}$. Cho $\mathfrak{q}$ là hạt nhân của nó. Khi đó $\mathfrak{q}$ có chỉ số $47$.
2. Trường $\mathbb{Q}(\zeta)$ chứa $\mathbb{Q}(\sqrt{-23})$ (A5, @prop:cycl-quadratic-subfield). Chứng minh rằng chuẩn từ $\mathbb{Q}(\zeta)$ xuống $\mathbb{Q}$ của một phần tử của $A$ có dạng $(a^2 + 23b^2)/4$ với $a, b \in \mathbb{Z}$.
3. Chứng minh rằng $\mathfrak{q}$ không phải là iđêan chính. Theo ngôn ngữ của Kummer, $47$ có một nhân tử nguyên tố lý tưởng mà không phần tử nào của $A$ biểu diễn được.
:::

::: exercise exr:dede-pruefer {level=4 source=prufer1932}
Một miền nguyên $A$ là một *miền Prüfer* khi mọi iđêan hữu hạn sinh khác không của $A$ đều khả nghịch.

1. Chứng minh rằng $A$ là một miền Prüfer khi và chỉ khi $A_{\mathfrak{p}}$ là một vành định giá với mọi iđêan nguyên tố $\mathfrak{p}$.
2. Chứng minh rằng một miền nguyên Noether là một miền Prüfer đúng khi nó là một miền Dedekind. Nêu một miền Prüfer không phải là vành Noether.
:::

::: exercise exr:dede-compute {level=2 compute=true}
Với mỗi số nguyên tố $p < 30$, liệt kê các iđêan nguyên tố của $\mathbb{Z}[\sqrt{-5}]$ có chuẩn $p$. Quyết định những iđêan nào là iđêan chính, và cho một phần tử sinh. So sánh kết quả với $p$ modulo $20$.
:::

::: exercise exr:dede-lean {level=2 lean=true}
Một miền iđêan chính là một miền Dedekind. Chứng minh điều này trong Lean, và tìm ba sự kiện về vành mà chứng minh trong Mathlib dùng.

```lean
import Mathlib

example (A : Type*) [CommRing A] [IsDomain A] [IsPrincipalIdealRing A] :
    IsDedekindDomain A := by
  sorry
```
:::

::: lean exr:dede-lean
:::
