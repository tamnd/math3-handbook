---
title: "Hai hình chữ nhật"
source: content/G26-convex-geometry/05-brunn-minkowski/01-brmk-opening.md
source_hash: "a438160e"
translator: agent
reviewed_by: ""
---

## Một hình chữ nhật cao và một hình chữ nhật rộng

Trong chương này $\operatorname{vol}$ là độ đo Lebesgue trên $\mathbb{R}^n$, và $A + B = \{ a + b : a \in A, \ b \in B \}$ là tổng Minkowski của @def:cbod-minkowski-sum. Với $\lambda \in \mathbb{R}$, tập $\lambda A$ là $\{ \lambda a : a \in A \}$. Ta bắt đầu với hai hình chữ nhật trong mặt phẳng.

::: example ex:brmk-rectangles (Một hình chữ nhật cao và một hình chữ nhật rộng)
Cho $A = [0, 1] \times [0, 4]$ và $B = [0, 4] \times [0, 1]$, như trong @fig:brmk-rectangles. Một điểm của $A + B$ có dạng $(a_1 + b_1, a_2 + b_2)$, trong đó $a_1 \in [0, 1]$, $b_1 \in [0, 4]$, $a_2 \in [0, 4]$ và $b_2 \in [0, 1]$. Tổng của hai đoạn là một đoạn, $[0, 1] + [0, 4] = [0, 5]$, nên
$$ A + B = [0, 5] \times [0, 5] , \qquad \operatorname{vol}(A + B) = 25 . $$
Cả hai hình chữ nhật có diện tích $4$, và $25$ lớn hơn nhiều so với $4 + 4 = 8$. Các căn bậc hai cho $\sqrt{25} = 5$, so với $\sqrt{4} + \sqrt{4} = 4$.
:::

Bây giờ lấy hai hình vuông bằng nhau $Q = [0, 2]^2$. Khi đó $Q + Q = [0, 4]^2$ có diện tích $16$, và các căn bậc hai cho $4 = 2 + 2$. Vậy căn bậc hai của diện tích có thể cộng lại vừa đúng, còn chính diện tích thì ở đây không bao giờ như vậy: $16 > 4 + 4$.

Điều này cũng đúng với mọi vật thể lồi $K$ (@def:cbod-convex-body) và mọi $\lambda \ge 0$. Một điểm $x + \lambda y$ với $x, y \in K$ bằng $(1 + \lambda)$ lần tổ hợp lồi $\frac{1}{1 + \lambda} x + \frac{\lambda}{1 + \lambda} y$ của hai điểm của $K$. Vậy $K + \lambda K \subseteq (1 + \lambda) K$, và đẳng thức $(1 + \lambda) x = x + \lambda x$ cho bao hàm ngược lại. Phép vị tự hệ số $\lambda$ nhân thể tích với $\lambda^n$ (@prop:omeas-dilation), nên
$$ \operatorname{vol}(K + \lambda K)^{1/n} = (1 + \lambda) \operatorname{vol}(K)^{1/n} = \operatorname{vol}(K)^{1/n} + \operatorname{vol}(\lambda K)^{1/n} . $$ {#eq:brmk-homothetic}
Phép tịnh tiến không làm thay đổi thể tích, và $(K + x) + (\lambda K + y) = (K + \lambda K) + (x + y)$. Vậy @eq:brmk-homothetic cũng đúng cho $K + x$ và $\lambda K + y$.

## Căn bậc n

Mục tiêu của chương là bất đẳng thức
$$ \operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} $$ {#eq:brmk-bm}
cho các tập compact khác rỗng $A, B \subseteq \mathbb{R}^n$. Các tập phải khác rỗng, vì $\varnothing + B = \varnothing$. Theo @eq:brmk-homothetic, bất đẳng thức là một đẳng thức cho hai vật thể lồi vị tự với nhau.

Tại sao lại là căn bậc $n$? Ta tìm một bất đẳng thức $\operatorname{vol}(A + B)^p \ge \operatorname{vol}(A)^p + \operatorname{vol}(B)^p$ với một số $p > 0$. Hình lập phương $C = [0, 1]^n$ có $C + C = [0, 2]^n$, nên với $A = B = C$ bất đẳng thức trở thành $2^{np} \ge 2$, và nó sai khi $p < 1/n$. Khi $p > 1/n$, nó suy ra từ @eq:brmk-bm. Đặt $q = np > 1$. Với $x, y \ge 0$ sao cho $x + y > 0$, và với $s = x/(x + y)$,
$$ x^q + y^q = (x + y)^q \big( s^q + (1 - s)^q \big) \le (x + y)^q , $$
vì $s^q \le s$ và $(1 - s)^q \le 1 - s$. Lấy $x = \operatorname{vol}(A)^{1/n}$ và $y = \operatorname{vol}(B)^{1/n}$, ta được bất đẳng thức với số mũ $p$. Vậy số mũ $1/n$ cho bất đẳng thức mạnh nhất có dạng này.

## Đường thẳng

Trong số chiều $1$, bất đẳng thức có một chứng minh dài ba dòng, và chứng minh này cho thấy ý chính: tổng chứa một bản sao của mỗi tập, và hai bản sao chỉ chung nhau một điểm.

::: example ex:brmk-line (Các tập compact trên đường thẳng)
Cho $A, B \subseteq \mathbb{R}$ khác rỗng và compact. Khi đó $\operatorname{vol}(A + B) \ge \operatorname{vol}(A) + \operatorname{vol}(B)$.

Tịnh tiến $A$ hay $B$ sẽ dời $A + B$ đi cùng một đoạn và không làm thay đổi độ dài nào. Vậy ta có thể giả sử $\max A = 0 = \min B$; cả hai số này tồn tại vì các tập là compact. Khi đó $A = A + 0 \subseteq A + B$ và $B = 0 + B \subseteq A + B$. Ngoài ra $A \subseteq (-\infty, 0]$ và $B \subseteq [0, \infty)$, nên $A \cap B \subseteq \{0\}$, một tập có độ đo không. Do đó $\operatorname{vol}(A + B) \ge \operatorname{vol}(A \cup B) = \operatorname{vol}(A) + \operatorname{vol}(B)$.
:::

Với hai đoạn, $[a, b] + [c, d] = [a + c, b + d]$, và các độ dài cộng lại vừa đúng. Trong số chiều $1$, mỗi vật thể lồi là một đoạn, nên dấu bằng xảy ra với mọi cặp vật thể lồi. Hai đoạn luôn vị tự với nhau: khi $a < b$, ta có $[c, d] = \lambda [a, b] + x$ với $\lambda = (d - c)/(b - a)$.

::: example ex:brmk-far-intervals (Hai đoạn ở xa nhau cộng với một đoạn ngắn)
Cho $A = [0, 1] \cup [5, 6]$ và $B = [0, 0.5]$. Khi đó $A + B = [0, 1.5] \cup [5, 6.5]$ có độ dài $3$, so với $\operatorname{vol}(A) + \operatorname{vol}(B) = 2.5$. Mỗi mảnh trong hai mảnh của $A$ dài thêm đúng bằng độ dài của $B$. Với $m$ mảnh ở xa nhau, tổng dài thêm $m \operatorname{vol}(B)$, lớn hơn nhiều so với $\operatorname{vol}(B)$.
:::

::: pitfall pit:brmk-null-set
Một tập có thể tích $0$ có thể làm cho tổng lớn hơn nhiều. Với $A = \{0, 1\}$ và $B = [0, 1]$, tổng $A + B = [0, 2]$ có độ dài $2$, trong khi $\operatorname{vol}(A) + \operatorname{vol}(B) = 1$. Vậy ở đây bất đẳng thức là ngặt, dù $B$ là một vật thể lồi. Trường hợp dấu bằng xảy ra trong @sec:brmk-equality là cho hai vật thể lồi có điểm trong.
:::

::: check chk:brmk-opening

1. Tìm $A + B$ với $A = [0, 2] \times [0, 1]$ và $B = [0, 1] \times [0, 2]$. So sánh căn bậc hai của diện tích của nó với tổng các căn bậc hai của hai diện tích.
2. Tìm độ dài của $\{0, 1, 2\} + [0, 1]$.
3. Tại sao @eq:brmk-bm cần các tập khác rỗng?
:::
