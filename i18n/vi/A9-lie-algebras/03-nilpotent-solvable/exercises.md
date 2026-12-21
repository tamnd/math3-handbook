---
title: "Bài tập"
source: content/A9-lie-algebras/03-nilpotent-solvable/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:nsol-derived-b3 {level=1}
Tìm một cơ sở của mỗi số hạng trong dãy dẫn xuất của $\mathfrak{b}_3$. Kiểm tra rằng các số chiều là $6, 3, 1, 0$, như trong @ex:nsol-b3-derived. Những số hạng nào là abel?
:::

::: exercise exr:nsol-lower-central-n4 {level=1}
Tìm một cơ sở của mỗi số hạng trong dãy tâm dưới của $\mathfrak{n}_4$, và kiểm tra rằng các số chiều là $6, 3, 1, 0$. Sau đó tìm dãy dẫn xuất của $\mathfrak{n}_4$ và so sánh.
:::

::: exercise exr:nsol-b2 {level=1}
Cho $L = \mathfrak{b}_2$, với cơ sở $E_{11}, E_{12}, E_{22}$.

1. Tìm dãy dẫn xuất và dãy tâm dưới của $L$. Kết luận rằng $L$ giải được và không lũy linh.
2. Tìm ma trận của $\operatorname{ad} E_{11}$ trong cơ sở này. Phần tử $E_{11}$ có ad-lũy linh không? Giải thích vì sao điều này khớp với @thm:nsol-engel.
:::

::: exercise exr:nsol-ad-h {level=1}
Trong $\mathfrak{sl}_2$ với cơ sở $e, h, f$, viết các ma trận của $\operatorname{ad} e$, $\operatorname{ad} h$ và $\operatorname{ad} f$. Những phần tử nào trong $e$, $h$ và $f$ là ad-lũy linh? Dùng @thm:nsol-engel để chỉ ra một lần nữa rằng $\mathfrak{sl}_2$ không lũy linh khi $k$ có đặc số $0$.
:::

::: exercise exr:nsol-solvable-closed {level=2}
Bài tập này là phiên bản của @prop:nsol-solvable-closed cho các đại số lũy linh. Cho $L$ là một đại số Lie.

1. Chỉ ra rằng $K^i \subseteq L^i$ với một đại số con $K$, và rằng $\pi(L^i) = \pi(L)^i$ với một đồng cấu $\pi$. Kết luận rằng các đại số con và các thương của một đại số lũy linh đều lũy linh.
2. Chỉ ra rằng phần 3 của @prop:nsol-solvable-closed không đúng cho các đại số lũy linh: trong $\mathfrak{b}_2$, iđêan $J = kE_{12}$ và thương $\mathfrak{b}_2/J$ lũy linh.
3. Cho $L = \mathfrak{b}_2$. Tìm mọi iđêan $J$ của $L$ với $J \subseteq Z(L)$. Kiểm tra rằng $L/J$ không lũy linh với mỗi iđêan đó, như @prop:nsol-center đòi hỏi.
:::

::: exercise exr:nsol-center {level=2}
1. Chỉ ra rằng $Z(\mathfrak{n}_n) = kE_{1n}$ với $n \ge 2$.
2. Chỉ ra rằng $Z(\mathfrak{b}_n) = kI$ với $n \ge 2$.
3. Chỉ ra rằng chiều ngược lại của phần 1 trong @prop:nsol-center không đúng: tìm một đại số Lie $L$ với $Z(L) \ne 0$ không lũy linh.
4. Chỉ ra rằng số hạng khác không cuối cùng của dãy tâm dưới của $\mathfrak{n}_n$ là $Z(\mathfrak{n}_n)$. Chỉ ra rằng điều này không đúng cho $\mathfrak{n}_3 \oplus k$, tổng của $\mathfrak{n}_3$ và một đường thẳng nằm trong tâm.
:::

::: exercise exr:nsol-ad-of-nilpotent {level=2}
@lem:nsol-ad-of-nilpotent chỉ ra rằng $(\operatorname{ad} x)^{2n-1} = 0$ khi $x$ là một ma trận $n \times n$ với $x^n = 0$. Bài tập này chỉ ra rằng không thể làm số mũ $2n - 1$ nhỏ hơn.

1. Cho $x = E_{12} + E_{23}$ trong $\mathfrak{gl}_3$ trên $\mathbb{Q}$. Chỉ ra rằng $(\operatorname{ad} x)^4 E_{31} = 6E_{13}$. Kết luận rằng $k$ nhỏ nhất với $(\operatorname{ad} x)^k = 0$ là $5$.
2. Cho $x$ là ma trận $n \times n$ có $1$ ở các vị trí $(i, i+1)$ và $0$ ở mọi chỗ khác. Chỉ ra rằng $(\operatorname{ad} x)^{2n-2} E_{n1} = (-1)^{n-1} \binom{2n-2}{n-1} E_{1n}$.
:::

::: exercise exr:nsol-sl2-nilpotent-basis {level=2}
Cho $k$ có đặc số $0$. Đặt $h_i = E_{ii} - E_{i+1,i+1}$ trong $\mathfrak{sl}_n$, với $1 \le i \le n - 1$.

1. Chỉ ra rằng các ma trận $E_{ij}$ với $i \ne j$, cùng với các ma trận $h_i + E_{i,i+1} - E_{i+1,i}$, tạo thành một cơ sở của $\mathfrak{sl}_n$ gồm các ma trận lũy linh. Với $n = 2$ đây là cơ sở $e, f, h + e - f$ của @ex:nsol-sl2-nilpotent-basis.
2. Chỉ ra rằng $\mathfrak{sl}_n$ không lũy linh với $n \ge 2$, và tìm một phần tử của nó không ad-lũy linh.
3. Chỉ ra rằng $\mathfrak{gl}_n$ không có cơ sở gồm các ma trận lũy linh.
:::

::: exercise exr:nsol-irreducible-one {level=2}
Cho $k = \mathbb{C}$ và $L = \mathfrak{b}_2$.

1. Cho $V$ là một môđun có số chiều $1$ trên $L$. Chỉ ra rằng $E_{12}$ tác động lên $V$ như $0$. Chỉ ra rằng mỗi cặp số $(a, b)$ cho một môđun như thế, với $E_{11}$ tác động như $a$ và $E_{22}$ tác động như $b$.
2. Dùng @cor:nsol-irreducible-one để chỉ ra rằng mỗi môđun bất khả quy hữu hạn chiều là một trong số này.
3. Chỉ ra rằng môđun tự nhiên $\mathbb{C}^2$ không bất khả quy, và nó không phải là tổng trực tiếp của hai môđun con có số chiều $1$.
:::

::: exercise exr:nsol-dim-three-series {level=2}
Với mỗi đại số trong danh sách của @prop:nsol-dim-three, tìm các số chiều của dãy dẫn xuất, của dãy tâm dưới và của tâm. Những đại số nào giải được, và những đại số nào lũy linh?
:::

::: exercise exr:nsol-compute-series {level=2 compute=true}
Dùng các hàm Go `DerivedSeries`, `LowerCentralSeries`, `Borel` và `StrictUpper` của @alg:nsol-derived-series và @alg:nsol-lower-central. Tìm các số chiều của hai dãy của $\mathfrak{b}_n$ và của $\mathfrak{n}_n$ với $n = 3, 4, 5, 6$. Kiểm tra bảng của @fig:nsol-series-table. Ở đây độ dài dẫn xuất của $L$ là $d$ nhỏ nhất với $L^{(d)} = 0$, và độ dài tâm dưới là $c$ nhỏ nhất với $L^c = 0$. Với những $n$ nào độ dài dẫn xuất của $\mathfrak{n}_n$ nhỏ hơn độ dài tâm dưới của nó?
:::

::: exercise exr:nsol-lean {level=2 lean=true}
Trong Mathlib, `LieAlgebra.ad K L x` là ánh xạ $\operatorname{ad} x$, và `LieRing.IsNilpotent L` nói rằng $L$ lũy linh. Chứng minh chiều khó của @thm:nsol-engel ở dạng này bằng `LieAlgebra.isNilpotent_iff_forall`.

```lean
import Mathlib

example (K L : Type*) [Field K] [LieRing L] [LieAlgebra K L] [FiniteDimensional K L]
    (h : ∀ x : L, IsNilpotent (LieAlgebra.ad K L x)) : LieRing.IsNilpotent L := by
  sorry
```
:::

::: exercise exr:nsol-engel-common {level=3}
Bài tập này cho một chứng minh thứ hai của @thm:nsol-engel-common, bằng một dãy đại số con. Cho $L \subseteq \mathfrak{gl}(V)$ là một đại số Lie gồm các ánh xạ lũy linh, với $V \ne 0$, và dùng quy nạp theo $\dim L$.

1. Cho $K$ là một đại số con với $K \ne L$. Chỉ ra rằng một $y \in L$ nào đó với $y \notin K$ có $[y, K] \subseteq K$. Gợi ý: áp dụng định lý cho ảnh của $K$ trong $\mathfrak{gl}(L/K)$.
2. Dựng các đại số con $0 = K_0 \subset K_1 \subset \dots \subset K_m = L$ với $\dim K_i = i$ và mỗi $K_i$ là một iđêan của $K_{i+1}$.
3. Gọi $W_i$ là tập các $v \in V$ với $av = 0$ cho mọi $a \in K_i$. Chỉ ra rằng $W_i \ne 0$ với mọi $i$.
:::

::: exercise exr:nsol-invariance {level=3}
Cho $k$ đóng đại số với đặc số $p > 0$, và cho $V$ có số chiều $n < p$.

1. Chỉ ra rằng @lem:nsol-invariance đúng cho mọi đại số con $L$ của $\mathfrak{gl}(V)$.
2. Chỉ ra rằng mọi đại số con giải được của $\mathfrak{gl}(V)$ có một vectơ riêng chung, như trong @thm:nsol-lie.
3. Dùng @prop:nsol-char-p để chỉ ra rằng không thể thay giả thiết $n < p$ bằng $n \le p$.
:::

::: exercise exr:nsol-char-p {level=3}
Cho $k$ có đặc số $p > 0$, và cho $x$ và $y$ là các ánh xạ của $k^p$ trong @prop:nsol-char-p.

1. Với $p = 5$, tìm mọi vectơ riêng của $x$ và mọi vectơ riêng của $y$ trên $\mathbb{F}_5$. Kiểm tra rằng không có vectơ nào chung.
2. Chỉ ra rằng $k^p$ là một môđun bất khả quy trên không gian $L$ sinh bởi $x$ và $y$. Vậy kết luận của @cor:nsol-irreducible-one không đúng trong đặc số $p$.
3. Giờ cho $x, y \in \mathfrak{gl}_n(\mathbb{C})$ với $[y, x] = x$. Chỉ ra rằng $[y, x^j] = jx^j$ và $\operatorname{tr}(x^j) = 0$ với mọi $j \ge 1$. Suy ra rằng $x$ lũy linh. Vì sao lập luận này không dùng được cho ánh xạ $x$ của phần 2?
:::

::: exercise exr:nsol-no-abelian {level=3}
Cho $L \ne 0$ là một đại số Lie hữu hạn chiều.

1. Chỉ ra rằng $L$ nửa đơn khi và chỉ khi nó không có iđêan lũy linh khác không.
2. Trong $\mathfrak{b}_2$, chỉ ra rằng $N = kE_{12} + kI$ là một iđêan lũy linh, và mọi iđêan lũy linh của $\mathfrak{b}_2$ nằm trong $N$. So sánh $N$ với $\operatorname{Rad} \mathfrak{b}_2$.
:::

::: exercise exr:nsol-weakly-closed {level=4 source=jacobson1962}
Cho $V$ là một không gian vectơ hữu hạn chiều trên $k$. Một tập $W$ các ánh xạ tuyến tính của $V$ là đóng yếu khi với mọi $a, b \in W$ có $\gamma \in k$ với $ab + \gamma ba \in W$. Với một tập $S$ các ánh xạ, gọi $S^*$ là tập mọi tổng của các tích $s_1 s_2 \cdots s_r$ với $r \ge 1$ và mỗi $s_i \in S$. Chứng minh định lý Jacobson: nếu $W$ đóng yếu và mọi phần tử của $W$ lũy linh, thì $(W^*)^N = 0$ với một $N$ nào đó. Nghĩa là, mọi tích của $N$ phần tử của $W^*$ là $0$. Suy ra @thm:nsol-engel-common và @thm:nsol-engel.
:::

::: exercise exr:nsol-vector-fields {level=4 source=hawkins2000}
Một trường vectơ đa thức trên đường thẳng là $p\,\partial$, với $p \in \mathbb{C}[x]$ và $\partial = d/dx$. Móc là $[p\,\partial, q\,\partial] = (pq' - p'q)\,\partial$.

1. Chỉ ra rằng móc này biến các trường vectơ thành một đại số Lie vô hạn chiều.
2. Chỉ ra rằng $e = \partial$, $h = -2x\,\partial$ và $f = -x^2\,\partial$ sinh ra một bản sao của $\mathfrak{sl}_2$.
3. Chứng minh kết quả của Lie: mọi đại số con hữu hạn chiều có số chiều nhiều nhất $3$. Gợi ý: xét bậc của các đa thức $p$ trong một đại số con.
:::
