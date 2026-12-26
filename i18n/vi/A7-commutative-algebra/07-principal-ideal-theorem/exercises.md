---
title: "Bài tập"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/exercises.md
source_hash: "ab0a518f"
translator: agent
reviewed_by: ""
---

::: exercise exr:kpit-heights-xyz {level=1}
Cho $k$ là một trường. Tìm độ cao của các iđêan $(x)$ và $(x, y)$ của $k[x, y, z]$, và chiều của các vành thương. Kiểm tra @eq:kpit-height-dim.
:::

::: exercise exr:kpit-heights-z {level=1}
Tìm độ cao của $(6)$ trong $\mathbb{Z}$ và của $(2, x)$ trong $\mathbb{Z}[x]$.
:::

::: exercise exr:kpit-principal-prime {level=1}
Chứng minh @prop:kpit-principal-prime từ @thm:kpit-principal.
:::

::: exercise exr:kpit-avoidance {level=2}
Chứng minh dạng mạnh hơn sau đây của @prop:kpit-avoidance. Cho $I_1, \dots, I_n$ là các iđêan của $A$, tất cả đều nguyên tố, có thể trừ $I_1$ và $I_2$. Nếu một iđêan $I$ nằm trong $I_1 \cup \dots \cup I_n$ thì nó nằm trong một $I_j$ nào đó.
:::

::: exercise exr:kpit-avoidance-fails {level=2}
Cho $A = \mathbb{F}_2[x, y]/(x, y)^2$ và $\mathfrak{m} = (x, y)$. Chứng tỏ rằng $\mathfrak{m}$ là hợp của ba iđêan $(x)$, $(y)$ và $(x + y)$, và nó không nằm trong iđêan nào trong số đó. Giả thiết nào của @prop:kpit-avoidance không thỏa mãn?
:::

::: exercise exr:kpit-local-finite {level=2}
Chứng minh @cor:kpit-local-finite.
:::

::: exercise exr:kpit-height-dim {level=2}
1. Cho $A$ là $k[x, y, z]/(xy, xz)$ địa phương hóa tại $(x, y, z)$, và $I = (y, z)$. Tìm $\operatorname{ht}(I)$, $\dim A/I$ và $\dim A$, và chứng tỏ bất đẳng thức @eq:kpit-height-dim là ngặt.
2. Cho $A$ là một miền địa phương Noether có chiều $1$. Chứng tỏ rằng đẳng thức xảy ra trong @eq:kpit-height-dim với mọi iđêan thực sự $I$.
:::

::: exercise exr:kpit-xy-zw {level=2}
Chứng tỏ rằng $xy - zw$ bất khả quy trong $k[x, y, z, w]$, và $(xy - zw)$ là một iđêan nguyên tố có độ cao $1$.
:::

::: exercise exr:kpit-nonzerodivisor {level=3}
Cho $A$ là một vành Noether và $x \in A$ khác $0$, không khả nghịch và không phải ước của không.

1. Cho $\mathfrak{p}$ là một iđêan nguyên tố tối tiểu của $A$. Chứng tỏ rằng mọi phần tử khác không của $\mathfrak{p}$ đều là ước của không. Hãy dùng việc $\mathfrak{p}A_{\mathfrak{p}}$ là iđêan nguyên tố duy nhất của $A_{\mathfrak{p}}$.
2. Suy ra rằng mọi iđêan nguyên tố tối tiểu trên $(x)$ có độ cao đúng bằng $1$, nên $\operatorname{ht}((x)) = 1$.
:::

::: exercise exr:kpit-height-quotient {level=3}
Cho $A$ là một vành Noether, $\mathfrak{p}$ là một iđêan nguyên tố và $x_1, \dots, x_n \in \mathfrak{p}$. Đặt $I = (x_1, \dots, x_n)$.

1. Với $n = 1$, chứng tỏ $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{p}/I) + 1$. Hãy áp dụng @thm:kpit-converse cho $\mathfrak{p}/I$ trong $A/I$, rồi áp dụng @thm:kpit-height trong $A$.
2. Chứng tỏ $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{p}/I) + n$ bằng quy nạp theo $n$.
:::

::: exercise exr:kpit-converse-ideals {level=3}
Cho $A$ là một vành Noether và $I$ là một iđêan thực sự với $\operatorname{ht}(I) = n$. Chứng tỏ rằng có $x_1, \dots, x_n \in I$ với $\operatorname{ht}((x_1, \dots, x_i)) = i$ với mỗi $i \le n$. Hãy làm theo chứng minh của @thm:kpit-converse.
:::

::: exercise exr:kpit-ufd {level=3}
Chứng minh @prop:kpit-ufd. Xét chiều từ các iđêan nguyên tố có độ cao $1$ đến tính phân tích duy nhất. Trước hết, hãy chứng tỏ rằng mọi phần tử khác không và không khả nghịch của một miền Noether là tích của các phần tử bất khả quy.
:::

::: exercise exr:kpit-polynomial-bound {level=3}
Cho $A \neq 0$ là một vành, không nhất thiết Noether.

1. Chứng tỏ rằng một xích iđêan nguyên tố của $A[x]$ chứa nhiều nhất hai iđêan nguyên tố có cùng co về $A$. Hãy dùng @thm:lclz-fibre.
2. Suy ra $\dim A + 1 \le \dim A[x] \le 2 \dim A + 1$.
3. Chứng minh của @thm:kpit-polynomial dùng giả thiết $A$ là Noether ở đâu?
:::

::: exercise exr:kpit-nagata {level=4 source=nagata1962}
Chứng minh theo từng bước các khẳng định về vành của Nagata $B = S^{-1}A$ trong @sec:kpit-examples.

1. Cho $J$ là một iđêan của $A$ nằm trong $\bigcup_i \mathfrak{p}_i$. Chứng tỏ rằng $J$ nằm trong một $\mathfrak{p}_i$ nào đó. Hãy lấy $f \neq 0$ trong $J$, và làm việc trong vành đa thức theo hữu hạn biến xuất hiện trong $f$ và trong một vài phần tử khác của $J$.
2. Suy ra rằng các iđêan tối đại của $B$ là các $\mathfrak{p}_i B$, và một phần tử khác không của $B$ chỉ nằm trong hữu hạn iđêan trong số đó.
3. Chứng tỏ rằng $B_{\mathfrak{p}_i B} \cong A_{\mathfrak{p}_i}$ là một địa phương hóa của một vành đa thức theo $i$ biến trên một trường. Vậy nó là Noether và có chiều $i$.
4. Cho $R$ là một vành mà mọi vành địa phương $R_{\mathfrak{m}}$ tại một iđêan tối đại đều là Noether, và mọi phần tử khác không chỉ nằm trong hữu hạn iđêan tối đại. Chứng tỏ rằng $R$ là Noether. Kết luận rằng $B$ là Noether với $\dim B = \infty$.
:::

::: exercise exr:kpit-not-noetherian {level=3}
Cho $k$ là một trường, $K = k(t)$, $D = k[t]_{(t)}$, và $A = \{ f \in K[s] : f(0) \in D \}$.

1. Chứng tỏ rằng $\mathfrak{q} = sK[s]$ và $\mathfrak{m} = \{ f \in A : f(0) \in tD \}$ là các iđêan nguyên tố của $A$, và $\mathfrak{m}$ là tối đại.
2. Chứng tỏ rằng $\mathfrak{m} = tA$. Vậy $\mathfrak{m}$ là tối tiểu trên một iđêan chính, trong khi $(0) \subsetneq \mathfrak{q} \subsetneq \mathfrak{m}$ cho $\operatorname{ht}(\mathfrak{m}) \ge 2$.
3. Giả thiết nào của @thm:kpit-principal không thỏa mãn? Tìm một xích tăng các iđêan của $A$ không dừng.
:::

::: exercise exr:kpit-krull-argument {level=4 source=beachyweakley1984}
Lập luận lũy thừa ký hiệu trong @thm:kpit-principal cần ít hơn giả thiết Noether. Cho $(A, \mathfrak{m})$ là một vành địa phương, không nhất thiết Noether, và $x \in \mathfrak{m}$ sao cho $A/(x)$ có độ dài hữu hạn như một $A$-môđun. Cho $\mathfrak{q} \subsetneq \mathfrak{m}$ là một iđêan nguyên tố sao cho $\mathfrak{q}^{(n)}$ hữu hạn sinh với vô hạn giá trị $n$.

1. Chứng tỏ rằng $x \notin \mathfrak{q}$, và có $N$ sao cho $\mathfrak{q}^{(n)} + (x) = \mathfrak{q}^{(n + 1)} + (x)$ với mọi $n \ge N$.
2. Chứng tỏ rằng $\mathfrak{q}^{(n)} = \mathfrak{q}^{(n + 1)}$ với mọi $n \ge N$ mà $\mathfrak{q}^{(n)}$ hữu hạn sinh.
3. Suy ra $\operatorname{ht}(\mathfrak{q}) = 0$.
4. Suy ra @thm:kpit-principal. Với vành $A$ của @exr:kpit-not-noetherian địa phương hóa tại $\mathfrak{m}$, hãy suy ra rằng chỉ có hữu hạn lũy thừa ký hiệu của $\mathfrak{q}A_{\mathfrak{m}}$ là hữu hạn sinh.
:::

::: exercise exr:kpit-compute {level=2 compute=true}
Chạy @alg:kpit-monomial-height cho $(xy, xz)$ và cho $(xy, yz, xz)$ trong $k[x, y, z]$. Liệt kê các iđêan nguyên tố tối tiểu và các độ cao, và mô tả các tập không điểm. Sau đó chạy @alg:kpit-minors cho ma trận có các hàng $(x, y, z, w)$ và $(y, z, w, v)$, và đếm số định thức con.
:::

::: exercise exr:kpit-lean {level=2 lean=true}
Trong Mathlib, độ cao của một iđêan là `Ideal.height`, và các iđêan nguyên tố tối tiểu trên $I$ là `I.minimalPrimes`. Hãy chứng minh định lý iđêan chính.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] (x : R) (p : Ideal R)
    (hp : p ∈ (Ideal.span {x}).minimalPrimes) : p.height ≤ 1 := by
  sorry
```
:::

::: lean exr:kpit-lean
:::
