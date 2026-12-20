---
title: Các tập con liên thông của đường thẳng
source: content/N3-real-analysis/06-connectedness/02-mcon-intervals.md
source_hash: "42ba3349"
translator: agent
reviewed_by: ""
---

N1 gọi một tập $S \subseteq \mathbb{R}$ là lồi khi $x < z < y$ với $x, y \in S$ luôn cho $z \in S$. Sau @cor:int-image-interval, N1 đã chỉ ra rằng các tập khác rỗng có tính chất này chính là các khoảng của @def:reals-interval. Ở đây ta thấy rằng chúng cũng là các tập liên thông.

::: theorem thm:mcon-intervals (Các tập liên thông của đường thẳng)
Một tập con khác rỗng của $\mathbb{R}$ là liên thông khi và chỉ khi nó là một khoảng.
:::

::: proof
*Các tập liên thông là các khoảng.* Cho $A \subseteq \mathbb{R}$ liên thông. Lấy $x, y \in A$ và $z$ với $x < z < y$. Nếu $z \notin A$, thì các tập mở $(-\infty, z)$ và $(z, \infty)$ tách $A$: chúng rời nhau, chúng phủ $A$, và chúng chứa $x$ và $y$. Vậy $z \in A$, và $A$ là một khoảng.

*Các khoảng là liên thông.* Cho $I$ là một khoảng, và giả sử $(U, V)$ là một phép tách của không gian con $I$. Lấy $a \in U$ và $b \in V$. Nếu $b < a$, đổi tên $U$ và $V$ cho nhau, để có $a < b$. Khi đó $[a, b] \subseteq I$. Đặt
$$ S = \{ t \in [a, b] : [a, t] \subseteq U \} . $$
Tập $S$ chứa $a$ và bị chặn trên bởi $b$, nên nó có một cận trên đúng $s$ theo @def:reals-supremum, và $a \le s \le b$. Vậy $s \in I$, và $s$ nằm trong $U$ hoặc trong $V$. Vì $U$ và $V$ mở trong $I$, có một $\varepsilon > 0$ sao cho các điểm của $[a, b]$ trong $(s - \varepsilon, s + \varepsilon)$ đều nằm trong cùng tập với $s$. @fig:mcon-supremum-proof cho thấy hai trường hợp.

*Trường hợp $s \in U$.* Khi đó $s < b$, vì $b \in V$. Theo @prop:reals-sup-approx có một $t \in S$ với $t > s - \varepsilon$, và do đó $[a, t] \subseteq U$. Các điểm của $[t, s']$, với $s' = \min(s + \varepsilon/2, b)$, nằm trong $(s - \varepsilon, s + \varepsilon)$, và do đó nằm trong $U$. Vậy $[a, s'] \subseteq U$ và $s' \in S$. Nhưng $s' > s$, trong khi $s$ là một cận trên của $S$.

*Trường hợp $s \in V$.* Khi đó $s > a$, vì $a \in U$. Theo @prop:reals-sup-approx có một $t \in S$ với $s - \varepsilon < t \le s$. Vì $t \in S$, điểm $t$ nằm trong $U$. Vì $t \in [a, b] \cap (s - \varepsilon, s + \varepsilon)$, nó nằm trong $V$. Nhưng $U$ và $V$ rời nhau.

Cả hai trường hợp đều không thể xảy ra, nên $I$ không có phép tách nào.
:::

::: lean thm:mcon-intervals
:::

::: figure fig:mcon-supremum-proof {fig=n3-mcon-supremum-proof width=0.85}
Hai trường hợp của chứng minh. Đoạn đậm từ $a$ tới $s$ là tập $S$, tập này nằm trong $U$. Trên: nếu $s \in U$, một khoảng quanh $s$ nằm trong $U$, và $S$ vượt quá $s$. Dưới: nếu $s \in V$, một khoảng quanh $s$ nằm trong $V$ và giao với $S$.
:::

Chứng minh đã dùng tính đầy đủ của $\mathbb{R}$ qua cận trên đúng. Cùng tập $S$ đó trong $\mathbb{Q}$ không nhất thiết có cận trên đúng trong $\mathbb{Q}$, và @ex:mcon-not-connected đã tìm ra một phép tách của $\mathbb{Q}$ tại $\sqrt 2$.

Nói riêng, $\mathbb{R}$ liên thông. Vậy theo @prop:mcon-two-values, các tập con duy nhất của $\mathbb{R}$ vừa mở vừa đóng là $\emptyset$ và $\mathbb{R}$. Một điểm đơn lẻ là một khoảng $[a, a]$, và nó liên thông.

Định lý giá trị trung gian giờ đây đúng trên mỗi không gian liên thông. Chứng minh chỉ dùng định nghĩa, và không dùng cận trên đúng.

::: corollary cor:mcon-ivt (Định lý giá trị trung gian)
Cho $X$ là một không gian mêtric liên thông và cho $f \colon X \to \mathbb{R}$ liên tục. Nếu $x, y \in X$ và $c$ nằm giữa $f(x)$ và $f(y)$, thì $f(z) = c$ với một $z \in X$ nào đó.
:::

::: proof
Giả sử $f$ không nhận giá trị $c$. Các tập
$$ U = f^{-1}\big( (-\infty, c) \big) , \qquad V = f^{-1}\big( (c, \infty) \big) $$
là mở theo @thm:mcont-open-preimage, chúng rời nhau, và chúng phủ $X$. Một trong hai tập chứa $x$ và tập kia chứa $y$, trừ khi $c = f(x)$ hoặc $c = f(y)$, và khi đó $c$ là một giá trị của $f$. Vậy $(U, V)$ là một phép tách của $X$, điều này không thể xảy ra.
:::

::: lean cor:mcon-ivt
:::

Với $X = [a, b]$, tập liên thông theo @thm:mcon-intervals, đây là @thm:intermediate-value của N1. Phần việc của chứng minh trong N1 giờ nằm trong định lý về các khoảng, và bản thân hệ quả là một lập luận ngắn với nghịch ảnh.

Hệ quả không còn đúng khi không có tính liên thông. Trên $X = \{ x \in \mathbb{Q} : 0 \le x \le 2 \}$, hàm liên tục $f(x) = x^2$ nhận các giá trị $0$ và $4$, nhưng không nhận giá trị $2$.

::: check chk:mcon-intervals
1. Những tập nào sau đây là liên thông: $\{ 0 \}$, $\mathbb{Q} \cap [0, 1]$, $[0, 1] \setminus \{ \tfrac12 \}$, $\mathbb{R} \setminus \mathbb{Q}$?
2. Trong chứng minh của @thm:mcon-intervals, tại sao $s$ là một điểm của $I$?
3. Cho $f \colon [0, 1] \to \mathbb{R}$ liên tục với $f(0) = -1$ và $f(1) = 1$. Dùng @cor:mcon-ivt để chỉ ra rằng $f(x) = 0$ với một $x$ nào đó.
:::
