---
title: Phần trong, bao đóng và biên
source: content/N3-real-analysis/02-open-closed/04-mtop-closure.md
source_hash: "8d5aa5ca"
translator: agent
reviewed_by: ""
---

Mỗi tập nằm giữa một tập mở và một tập đóng. Tập mở lớn nhất nằm trong nó là phần trong của nó, và tập đóng nhỏ nhất bao quanh nó là bao đóng của nó. N2 định nghĩa các tập này trong $\mathbb{R}^n$ bằng các hình cầu, và cùng các định nghĩa đó dùng được trong mỗi không gian mêtric.

::: definition def:mtop-interior (Phần trong)
Cho $A \subseteq X$. Một điểm $x$ là một điểm trong của $A$ khi một hình cầu $B(x, r)$ nào đó nằm trong $A$. Tập các điểm trong của $A$ là **phần trong** của $A$, ký hiệu là $\operatorname{int} A$.
:::

::: lean def:mtop-interior
:::

::: definition def:mtop-closure (Bao đóng)
Cho $A \subseteq X$. **Bao đóng** của $A$ là tập $\overline{A}$ các điểm $x \in X$ với $d(x, A) = 0$. Nói cách khác, $x \in \overline{A}$ khi mỗi hình cầu $B(x, r)$ chứa một điểm của $A$.
:::

::: lean def:mtop-closure
:::

::: definition def:mtop-boundary (Biên)
**Biên** của $A \subseteq X$ là tập $\partial A = \overline{A} \setminus \operatorname{int} A$. Một điểm $x$ thuộc $\partial A$ khi mỗi hình cầu quanh $x$ chứa một điểm của $A$ và một điểm của $X \setminus A$.
:::

::: lean def:mtop-boundary
:::

Hai dạng của bao đóng trùng nhau, vì $d(x, A) = \inf_{a \in A} d(x, a)$ bằng 0 khi và chỉ khi có các điểm của $A$ gần $x$ tùy ý (@def:ms-distance-to-set). Hai dạng của biên trùng nhau, vì $x \notin \operatorname{int} A$ có nghĩa là mỗi hình cầu quanh $x$ giao với $X \setminus A$. Với một tập của mặt phẳng, @fig:mtop-interior-closure-boundary vẽ ba tập đó.

::: figure fig:mtop-interior-closure-boundary {fig=n3-mtop-interior-closure-boundary width=1}
Một tập $A$ của mặt phẳng và ba tập dựng từ nó. Thứ nhất, $A$: một miền có mép trên thuộc $A$ (nét liền) và mép dưới nằm ngoài $A$ (nét đứt), và một hàng điểm của $A$ dần tới một điểm $p$ nằm ngoài $A$. Thứ hai, phần trong, miền mở nằm bên trong mép. Thứ ba, bao đóng, miền cùng toàn bộ mép của nó, hàng điểm và $p$. Thứ tư, biên, toàn bộ mép, hàng điểm và $p$.
:::

::: theorem thm:mtop-closure-limits (Bao đóng, phần trong và giới hạn)
Cho $A \subseteq X$.

1. Bao đóng $\overline{A}$ là tập các giới hạn của các dãy hội tụ gồm các điểm của $A$. Nó cũng là hợp của $A$ và các điểm giới hạn của nó.
2. Bao đóng $\overline{A}$ là đóng, và nó nằm trong mỗi tập đóng chứa $A$. Vậy $A$ là đóng khi và chỉ khi $A = \overline{A}$.
3. Phần trong $\operatorname{int} A$ là mở, và nó chứa mỗi tập mở nằm trong $A$. Vậy $A$ là mở khi và chỉ khi $A = \operatorname{int} A$.
4. Phần bù của bao đóng là phần trong của phần bù: $X \setminus \overline{A} = \operatorname{int} (X \setminus A)$.
:::

::: proof
Với phần 1, nếu $x \in \overline{A}$, chọn $a_n \in A$ với $d(a_n, x) < 1/n$; khi đó $a_n \to x$. Ngược lại, nếu $a_n \in A$ và $a_n \to x$, mỗi hình cầu quanh $x$ chứa một $a_n$ nào đó, nên $x \in \overline{A}$. Một điểm của $\overline{A}$ hoặc thuộc $A$, hoặc mỗi hình cầu quanh nó chứa một điểm của $A$ khác chính nó, và khi đó nó là một điểm giới hạn.

Phần 4 suy ra từ các định nghĩa. Một điểm $x$ không thuộc $\overline{A}$ khi và chỉ khi một hình cầu nào đó quanh $x$ không giao $A$, tức là nằm trong $X \setminus A$.

Với phần 3, cho $x \in \operatorname{int} A$, với $B(x, r) \subseteq A$. Mỗi điểm $y$ của $B(x, r)$ có một hình cầu $B(y, s)$ nằm trong $B(x, r)$ theo @prop:mtop-ball-open, nên $y$ là một điểm trong của $A$. Vậy $B(x, r) \subseteq \operatorname{int} A$, và $\operatorname{int} A$ là mở. Nếu $U \subseteq A$ là mở, mỗi điểm của $U$ có một hình cầu nằm trong $U$, do đó nằm trong $A$, và $U \subseteq \operatorname{int} A$.

Phần 2 suy ra từ phần 3 và phần 4 bằng cách lấy phần bù. Tập $\overline{A}$ là phần bù của tập mở $\operatorname{int}(X \setminus A)$, nên nó là đóng. Nếu $F \supseteq A$ là đóng, thì $X \setminus F$ là một tập mở nằm trong $X \setminus A$, nên nó nằm trong $\operatorname{int}(X \setminus A) = X \setminus \overline{A}$, và $\overline{A} \subseteq F$.
:::

::: lean thm:mtop-closure-limits
:::

Theo phần 2, bao đóng của $A$ là giao của mọi tập đóng chứa $A$, và theo phần 3, phần trong là hợp của mọi tập mở nằm trong $A$. Biên $\partial A = \overline{A} \cap \overline{X \setminus A}$ là đóng, vì nó là giao của hai tập đóng.

::: example ex:mtop-closure-examples (Phần trong, bao đóng và biên)
1. Trong $\mathbb{R}$, tập $A = [0, 1)$ có phần trong $(0, 1)$, bao đóng $[0, 1]$ và biên $\{0, 1\}$.
2. Trong $\mathbb{R}$, tập $\mathbb{Q}$ có phần trong rỗng, vì mỗi khoảng chứa các số vô tỉ, và có bao đóng $\mathbb{R}$, vì mỗi khoảng chứa các số hữu tỉ. Biên của nó là toàn bộ $\mathbb{R}$.
3. Trong $\mathbb{R}^2$, tập $A = \{ (x, y) : y > 0 \} \cup \{ (0, -1) \}$ có phần trong là nửa mặt phẳng trên mở, bao đóng là nửa mặt phẳng trên đóng cùng với $(0, -1)$, và biên là trục $x$ cùng với $(0, -1)$.
4. Trong $C[0, 1]$ với $d_\infty$, tập $F$ của @ex:mtop-closed-depends là đóng và có phần trong rỗng. Mỗi hình cầu quanh $f \in F$ chứa $f + \tfrac{r}{2}$, hàm này không thuộc $F$.
:::

## Bao đóng của một hình cầu

Trong $\mathbb{R}^n$, bao đóng của hình cầu mở $B(x, r)$ là hình cầu đóng $\overline{B}(x, r)$. Điều này giải thích ký hiệu, nhưng trong một không gian mêtric tổng quát nó có thể sai. Bao đóng của một hình cầu mở luôn nằm trong hình cầu đóng cùng bán kính, vì hình cầu đóng là một tập đóng chứa hình cầu mở (phần 2). Hai tập này có thể khác nhau.

::: example ex:mtop-discrete-closure (Một hình cầu có bao đóng không phải là hình cầu đóng)
Cho $X$ có mêtric rời rạc và có ít nhất hai điểm. Hình cầu mở $B(x, 1)$ là $\{x\}$, và nó là đóng, nên bao đóng của nó là $\{x\}$. Hình cầu đóng $\overline{B}(x, 1)$ là toàn bộ $X$ (@ex:ms-ball-gallery). Với một ví dụ thứ hai, cho $X = [0, 1] \cup \{2\}$ với khoảng cách của $\mathbb{R}$. Hình cầu $B(1, 1)$ là $(0, 1]$, bao đóng của nó là $[0, 1]$, và hình cầu đóng $\overline{B}(1, 1)$ là $[0, 1] \cup \{2\}$ (@fig:mtop-discrete-closure).
:::

::: figure fig:mtop-discrete-closure {fig=n3-mtop-discrete-closure width=0.85}
Trái: một tập $X$ gồm năm điểm với mêtric rời rạc. Hình cầu mở bán kính 1 quanh $x$ là $\{x\}$, bao đóng của nó cũng vậy, còn hình cầu đóng bán kính 1 là toàn bộ $X$. Phải: không gian $X = [0, 1] \cup \{2\}$. Bao đóng của $B(1, 1)$ là $[0, 1]$, còn hình cầu đóng $\overline{B}(1, 1)$ chứa thêm điểm $2$.
:::

Vậy ta viết $\overline{B(x, r)}$ cho bao đóng của một hình cầu mở và $\overline{B}(x, r)$ cho hình cầu đóng, và hai tập này có thể khác nhau. Trong một không gian định chuẩn, như $\mathbb{R}^n$, $\ell^\infty$ hoặc $C[a, b]$, chúng trùng nhau. Nếu $d(x, y) = r$, các điểm $y_t = x + t(y - x)$ với $0 < t < 1$ thuộc $B(x, r)$ và dần tới $y$ khi $t \to 1$.

::: check chk:mtop-closure
1. Hãy tìm phần trong, bao đóng và biên của $\{1/n : n \ge 1\}$ trong $\mathbb{R}$.
2. Hãy tìm phần trong, bao đóng và biên của tập $\{ (x, y) : 0 < x^2 + y^2 \le 1 \}$ trong mặt phẳng.
3. Chứng minh rằng $\overline{A \cup B} = \overline{A} \cup \overline{B}$ với các tập con $A$ và $B$ của $X$.
:::
