---
title: "Bài tập"
source: content/A7-commutative-algebra/04-primary-decomposition/exercises.md
source_hash: "ff12cb03"
translator: agent
reviewed_by: ""
---

::: exercise exr:pdec-integers {level=1}
Tìm một phân tích nguyên sơ tối tiểu của $(12)$ trong $\mathbb{Z}$ và của $(x^3 - x^2)$ trong $k[x]$. Trong mỗi trường hợp, liệt kê các căn và cho biết căn nào là nhúng.
:::

::: exercise exr:pdec-ass-z12 {level=1}
Tìm linh hóa tử của mỗi lớp trong mười hai lớp của $\mathbb{Z}/12$, và kiểm tra rằng $\operatorname{Ass} \mathbb{Z}/12 = \{(2), (3)\}$. Sau đó chứng minh rằng $\operatorname{Ass} \mathbb{Z}/n$ là tập các $(p)$ với $p$ là một ước nguyên tố của $n$, với mọi $n \ge 2$.
:::

::: exercise exr:pdec-not-power {level=1}
Chứng minh rằng $(x^2, y)$ là nguyên sơ trong $k[x, y]$, và nó không phải là lũy thừa của một iđêan nguyên tố.
:::

::: exercise exr:pdec-maximal-radical {level=2}
Chứng minh @prop:pdec-maximal-radical một cách chi tiết.

1. Chứng minh rằng trong một vành có đúng một iđêan nguyên tố, mọi phần tử đều khả nghịch hoặc lũy linh.
2. Suy ra mệnh đề, và chứng minh rằng $(p^n, x)$ là $(p, x)$-nguyên sơ trong $\mathbb{Z}[x]$ với một số nguyên tố $p$ và $n \ge 1$.
3. Chứng minh rằng $(x^2)$ là nguyên sơ trong $k[x, y]$, với căn không tối đại. Vậy chiều đảo của mệnh đề không đúng.
:::

::: exercise exr:pdec-power-not-primary {level=2}
Bổ sung các bước của chứng minh @prop:pdec-power-not-primary, với $A = k[x, y, z]/(xy - z^2)$.

1. Chứng minh rằng các lớp của các đơn thức $x^a y^b$ và $x^a y^b z$ lập thành một cơ sở của $A$ trên $k$. Suy ra $A$ là vành phân bậc, và $x \notin \mathfrak{p}^2$.
2. Chứng minh rằng $A/\mathfrak{p} \cong k[y]$ và $A/(x) \cong k[y, z]/(z^2)$.
3. Chứng minh rằng mọi ước của không của $k[y, z]/(z^2)$ đều nằm trong $(z)$, và $(x)$ là $\mathfrak{p}$-nguyên sơ.
:::

::: exercise exr:pdec-staircase {level=2}
Cho $I = (x^2, xy, y^3)$ trong $A = k[x, y]$.

1. Chứng minh rằng $I = (x^2, y) \cap (x, y^3)$, và $(x^2, y)$ và $(x, y^3)$ là các iđêan bất khả quy.
2. Chứng minh rằng $I = (x^2, y) \cap (x + y^2, y^3)$, và $(x + y^2, y^3)$ là bất khả quy.
3. Điều gì là duy nhất trong các phân tích của $I$, phân tích nguyên sơ và phân tích bất khả quy?
:::

::: exercise exr:pdec-ass-axes {level=2}
Tìm $\operatorname{Ass}$ của $k[x, y]/(xy)$ và của $k[x, y]/(x^2, xy)$ như các môđun trên $k[x, y]$. Với mỗi iđêan nguyên tố, hãy chỉ ra một lớp có linh hóa tử là iđêan đó. Mô tả các ước của không của mỗi vành.
:::

::: exercise exr:pdec-symbolic-square {level=2}
Cho $A = k[x, y, z]/(xy - z^2)$ và $\mathfrak{p} = (x, z)$. Chứng minh rằng $x \in \mathfrak{p}^{(2)}$ và $x \notin \mathfrak{p}^2$. Suy ra $\mathfrak{p}^{(2)} = (x)$. Chứng minh thêm rằng $z \notin \mathfrak{p}^{(2)}$.
:::

::: exercise exr:pdec-variables {level=2}
Cho $A = k[x_1, \dots, x_n]$ và $\mathfrak{p} = (x_1, \dots, x_r)$ với $1 \le r \le n$. Chứng minh rằng $\mathfrak{p}^m$ là $\mathfrak{p}$-nguyên sơ với mọi $m \ge 1$, và suy ra $\mathfrak{p}^{(m)} = \mathfrak{p}^m$. Làm theo chứng minh phần 1 của @lem:pdec-monomial-pieces.
:::

::: exercise exr:pdec-first-uniqueness {level=3}
Viết ra chứng minh của @thm:pdec-first-uniqueness.

1. Chứng minh rằng $(I : x) = \bigcap_i (\mathfrak{q}_i : x)$, và căn của một giao hữu hạn các iđêan là giao của các căn.
2. Chứng minh rằng một iđêan nguyên tố chứa một giao hữu hạn các iđêan thì chứa một trong các iđêan đó.
3. Chứng minh rằng $(x) = (x) \cap (x, y)$ trong $k[x, y]$, và $(x, y)$ không là căn của bất kỳ $((x) : a)$ nào. Điều kiện nào của @def:pdec-minimal-decomposition không thỏa?
:::

::: exercise exr:pdec-zero-divisors {level=3}
1. Chứng minh @thm:pdec-zero-divisors, và chứng minh rằng $\operatorname{Ass} M$ khác rỗng với $M \neq 0$ khi $A$ là Noether.
2. Cho $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$. Chứng minh rằng $A$ có đúng một iđêan nguyên tố, $\mathfrak{m} = (x_1, x_2, \dots)$, và không phần tử nào của $A$ có linh hóa tử $\mathfrak{m}$.
3. Suy ra $\operatorname{Ass}_A A$ là rỗng, và cả hai kết luận của phần 1 đều không đúng với $M = A$.
:::

::: exercise exr:pdec-second-uniqueness {level=3}
Cho $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ là một phân tích nguyên sơ tối tiểu với các căn $\mathfrak{p}_i$. Gọi một tập $\Sigma$ gồm các căn này là cô lập nếu $\mathfrak{p}_j \subseteq \mathfrak{p}_i$ và $\mathfrak{p}_i \in \Sigma$ kéo theo $\mathfrak{p}_j \in \Sigma$.

1. Tránh nguyên tố: chứng minh rằng một iđêan nằm trong một hợp hữu hạn các iđêan nguyên tố thì nằm trong một trong số chúng.
2. Cho $S = A \setminus \bigcup_{\mathfrak{p}_i \in \Sigma} \mathfrak{p}_i$. Chứng minh rằng $S$ là tập nhân, và $\mathfrak{p}_j \cap S = \emptyset$ đúng khi $\mathfrak{p}_j \in \Sigma$.
3. Chứng minh rằng $\bigcap_{\mathfrak{p}_i \in \Sigma} \mathfrak{q}_i = \{a \in A : sa \in I \text{ với một } s \in S\}$. Suy ra @thm:pdec-second-uniqueness, và tìm các tập cô lập của $(x^2, xy)$.
:::

::: exercise exr:pdec-monomial {level=3}
1. Chứng minh @prop:pdec-monomial, và chỉ ra bằng một ví dụ rằng nó sai khi $u$ và $v$ có biến chung.
2. Phân tích $(xy, xz, yz)$ trong $k[x, y, z]$ bằng tay, và kiểm tra @eq:pdec-three-lines bằng cách lấy giao của ba iđêan nguyên tố.
3. Chứng minh rằng phân tích này là tối tiểu, và mọi iđêan nguyên tố của nó đều cô lập.
:::

::: exercise exr:pdec-monomial-witness {level=3}
Cho $I$ là một iđêan đơn thức của $A = k[x_1, \dots, x_n]$ và $L$ là bội chung nhỏ nhất của các phần tử sinh tối tiểu của nó.

1. Chứng minh rằng mọi iđêan nguyên tố liên kết của $A/I$ đều có dạng $(I : m)$ với một đơn thức $m$. Dùng @eq:pdec-split, @lem:pdec-monomial-pieces và chứng minh của @prop:pdec-ass-decomposition.
2. Chứng minh rằng có thể chọn $m$ là ước của $L$. So sánh $(I : m)$ với $(I : m')$, trong đó $m'$ thu được bằng cách chặn mỗi số mũ của $m$ bởi số mũ tương ứng của $L$.
3. Suy ra $\operatorname{Ass}(A/I)$ là tập các iđêan nguyên tố trong số các $(I : m)$ với hữu hạn đơn thức $m$ chia hết $L$.
:::

::: exercise exr:pdec-lasker {level=4 source=lasker1905}
Lasker đã chứng minh rằng mọi iđêan của một vành đa thức với hệ số phức hoặc hệ số nguyên đều là giao của hữu hạn iđêan nguyên sơ. Điều đó cũng đúng trên mọi trường.

1. Suy ra điều này từ định lý cơ sở Hilbert của A4, Chương 11, và A4, @thm:noeth-lasker-noether.
2. Một định nghĩa cũ hơn gọi một iđêan $\mathfrak{q} \neq A$ là nguyên sơ nếu $JK \subseteq \mathfrak{q}$ và $J \not\subseteq \mathfrak{q}$ kéo theo $K \subseteq \operatorname{rad}(\mathfrak{q})$, với mọi iđêan $J$ và $K$. Chứng minh rằng định nghĩa này trùng với A4, @def:noeth-primary.
3. Trong $\mathbb{Z}[x]$, chứng minh rằng $(4, 2x) = (2) \cap (4, x)$ là một phân tích nguyên sơ tối tiểu, và tìm iđêan nguyên tố nhúng của nó.
:::

::: exercise exr:pdec-macaulay {level=4 source=macaulay1916}
Macaulay gọi một iđêan là không trộn lẫn khi các thành phần nguyên sơ của nó đều có cùng số chiều. Nói riêng, một iđêan không trộn lẫn không có iđêan nguyên tố nhúng.

1. Chứng minh rằng $(x^2, xy)$ trong $k[x, y]$ có một iđêan nguyên tố nhúng, nên nó không phải là không trộn lẫn.
2. Cho $f \in k[x_1, \dots, x_n]$ khác $0$ và không khả nghịch, với sự phân tích $f = c f_1^{e_1} \cdots f_r^{e_r}$ thành các nhân tử bất khả quy phân biệt. Chứng minh rằng $(f) = (f_1^{e_1}) \cap \dots \cap (f_r^{e_r})$ là một phân tích nguyên sơ tối tiểu không có iđêan nguyên tố nhúng.
3. Chứng minh rằng $(xy, xz) = (x) \cap (y, z)$ trong $k[x, y, z]$. Iđêan này không có iđêan nguyên tố nhúng. Vì sao nó không phải là không trộn lẫn theo nghĩa của Macaulay?
:::

::: exercise exr:pdec-compute {level=2 compute=true}
Chạy @alg:pdec-monomial và @alg:pdec-associated trên $I = (x^3, x^2 y, x y^2 z, z^2)$ trong $k[x, y, z]$. Kiểm tra rằng $I = (x, z)^2 \cap (x^3, x^2 y, y^2, z^2)$ và $\operatorname{Ass}(A/I) = \{(x, z), (x, y, z)\}$, với $(x, y, z)$ là nhúng. Tìm một đơn thức $m$ với $(I : m) = (x, y, z)$.
:::

::: exercise exr:pdec-lean {level=2 lean=true}
Trong Mathlib, một iđêan nguyên sơ là `Ideal.IsPrimary`. Chứng minh rằng căn của nó là nguyên tố.

```lean
import Mathlib

example (R : Type*) [CommRing R] {I : Ideal R} (hI : I.IsPrimary) :
    I.radical.IsPrime := by
  sorry
```
:::

::: lean exr:pdec-lean
:::
