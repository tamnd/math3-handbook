---
title: "Điểm trong không cần tôpô"
source: content/C17-convex-analysis/01-separation/03-csep-core.md
source_hash: "ee7173a3"
translator: agent
reviewed_by: ""
---

@thm:csep-separation cần một tập mở. Dọc theo mỗi đường thẳng qua một điểm, một tập lồi có thể trông như chứa điểm đó ở bên trong, mà vẫn không có điểm trong nào. Mục này tìm xem khi nào hai khái niệm trùng nhau, và điều gì thay cho chúng.

## Phần trong đại số

Trong $\mathbb{R}^2$, lấy hình vuông $Q = [0, 1]^2$ và điểm $a = (\frac12, \frac12)$. Dọc theo mỗi đường thẳng qua $a$, một đoạn thẳng nhỏ quanh $a$ nằm trong $Q$. Điểm $(\frac12, 0)$ của cạnh không có tính chất này theo hướng $(0, -1)$.

::: definition def:csep-core (Phần trong đại số) {lean="none: Mathlib không có phần trong đại số"}
Cho $A$ là một tập con của một không gian vectơ thực $X$. Một điểm $a \in A$ thuộc **phần trong đại số** $\operatorname{core} A$ của $A$ nếu với mỗi $x \in X$ có một $\delta > 0$ sao cho $a + t x \in A$ với $0 \le t \le \delta$.
:::

Định nghĩa không dùng tôpô nào. Trong một không gian vectơ tôpô, mỗi điểm trong của $A$ thuộc $\operatorname{core} A$, vì $t \mapsto a + t x$ liên tục. Với một tập lồi $A$ trong $\mathbb{R}^n$, hai khái niệm trùng nhau, vì bao lồi của các điểm $a \pm \delta e_i$ của $A$ chứa một hình cầu quanh $a$ (@fig:csep-core).

::: figure fig:csep-core {fig=c17-csep-core width=0.7}
Một tập lồi $C$ với một điểm $a$ của phần trong đại số của nó. Mỗi tia từ $a$ ở lại trong $C$ một đoạn, và các phần nét liền chỉ các đoạn đầu tiên. Tại điểm $b$ trên cạnh phẳng, tia đi lên rời khỏi $C$ ngay lập tức.
:::

Một tập lồi với một điểm $a$ của phần trong đại số có thêm hai tính chất. Với $a' \in A$ và $0 < \lambda \le 1$, điểm $\lambda a + (1 - \lambda) a'$ thuộc $\operatorname{core} A$: nếu $a + t x \in A$ với $0 \le t \le \delta$, thì $\lambda a + (1 - \lambda) a' + \lambda t x \in A$ với cùng các $t$ đó. Và tập $A - a$ là tập hút, nên phiếm hàm Minkowski $p$ của nó hữu hạn và dưới tuyến tính (@prop:hahn-gauge).

::: theorem thm:csep-core (Phần trong đại số và phần trong trong một không gian Banach) {lean="none: Mathlib không có phần trong đại số của một tập"}
Cho $C$ là một tập con lồi đóng của một không gian Banach $X$. Khi đó $\operatorname{core} C = \operatorname{int} C$.
:::

::: proof
Mỗi điểm trong thuộc phần trong đại số. Ngược lại, lấy $a \in \operatorname{core} C$. Sau một phép tịnh tiến, ta có thể giả sử $a = 0$. Với mỗi $x \in X$, một $t > 0$ nào đó có $t x \in C$, nên $x \in n C$ với mỗi số nguyên $n \ge 1/t$, theo tính lồi và $0 \in C$. Vậy $X = \bigcup_{n \ge 1} n C$, và mỗi $n C$ đóng. Không gian $X$ đầy đủ, nên một $n C$ nào đó có một điểm trong theo @cor:baire-category. Vậy $C$ có một điểm trong $c$, với một hình cầu $B(c, r) \subseteq C$.

Vì $0 \in \operatorname{core} C$, điểm $-\lambda c$ thuộc $C$ với một $\lambda > 0$ nào đó. Theo tính lồi, $C$ chứa
$$ \frac{\lambda}{1 + \lambda} B(c, r) + \frac{1}{1 + \lambda} (-\lambda c) = B\Bigl( 0, \frac{\lambda r}{1 + \lambda} \Bigr) . $$
Vậy $0 \in \operatorname{int} C$.
:::

Cả hai giả thiết đều cần thiết. Khi không có tính đóng, tập $\{ x : \lvert \varphi(x) \rvert \le 1 \}$ với một phiếm hàm tuyến tính không liên tục $\varphi$ có $0$ trong phần trong đại số của nó mà không có điểm trong nào (@exr:csep-discontinuous). Khi không có tính đầy đủ, lấy $X = c_{00}$ với chuẩn $\lVert x \rVert_\infty$ và
$$ C = \{ x \in c_{00} : \lvert x_n \rvert \le 1/n \text{ với mỗi } n \} . $$
Tập $C$ lồi, và nó đóng, vì mỗi tọa độ là một phiếm hàm liên tục. Với $x \in c_{00}$ có $x_n = 0$ với $n > m$, điểm $t x$ thuộc $C$ khi $t \, n \lvert x_n \rvert \le 1$ với $n \le m$. Vậy $0 \in \operatorname{core} C$. Nhưng $C$ không có điểm trong. Với $c \in C$ và $r > 0$, chọn $n > 2/r$ với $c_n = 0$. Khi đó $c + \frac{r}{2} e_n$ thuộc hình cầu $B(c, r)$ và không thuộc $C$.

## Phép tách với phần trong đại số

::: theorem thm:csep-core-separation (Phép tách với phần trong đại số) {lean="none: Mathlib không có phần trong đại số"}
Cho $A$ và $B$ là hai tập con lồi khác rỗng của một không gian vectơ thực $X$, với $\operatorname{core} A \ne \emptyset$ và $\operatorname{core} A \cap B = \emptyset$. Khi đó có một phiếm hàm tuyến tính khác không $f$ trên $X$ và một $\alpha \in \mathbb{R}$ sao cho
$$ f(a) \le \alpha \le f(b) \qquad (a \in A , \ b \in B) , $$
và $f(a) < \alpha$ với mỗi $a \in \operatorname{core} A$.
:::

::: proof
Cố định $a_0 \in \operatorname{core} A$, và cho $p$ là phiếm hàm Minkowski của $A - a_0$. Ta khẳng định $\operatorname{core} A = a_0 + \{ x : p(x) < 1 \}$. Nếu $a_0 + x \in \operatorname{core} A$, thì $a_0 + (1 + \delta) x \in A$ với một $\delta > 0$ nào đó, nên $p(x) < 1$. Nếu $p(x) < 1$, thì $x \in t (A - a_0)$ với một $t < 1$ nào đó, nên $a_0 + x = (1 - t) a_0 + t a$ với $a \in A$, và điểm này thuộc $\operatorname{core} A$ theo tính chất ở trên.

Vậy $\operatorname{core} A$ lồi. Nó cũng bằng phần trong đại số của chính nó: nếu $p(x) < 1$, thì $p(x + t v) \le p(x) + t p(v) < 1$ với $t > 0$ nhỏ. Cố định $b_0 \in B$, đặt $z_0 = b_0 - a_0$, và cho $D = \operatorname{core} A - B + z_0$. Khi đó $D$ lồi, mỗi điểm của $D$ thuộc $\operatorname{core} D$, và $0 \in D$. Ngoài ra $z_0 \notin D$, vì $\operatorname{core} A \cap B = \emptyset$.

Cho $q$ là phiếm hàm Minkowski của $D$. Như trong chứng minh của @thm:csep-separation, $D = \{ x : q(x) < 1 \}$, lần này với phần trong đại số thay cho phần trong. Vậy $q(z_0) \ge 1$, và @thm:hahn-dominated cho một $f \le q$ tuyến tính với $f(z_0) = 1$. Với $a \in \operatorname{core} A$ và $b \in B$ ta được $f(a) - f(b) + 1 < 1$. Cho $\alpha = \inf_B f$, nên $f \le \alpha$ trên $\operatorname{core} A$.

Với $a \in A$, các điểm $\lambda a_0 + (1 - \lambda) a$ với $0 < \lambda \le 1$ thuộc $\operatorname{core} A$. Cho $\lambda \to 0$ để được $f(a) \le \alpha$. Sau cùng, với $a \in \operatorname{core} A$ ta có $a + t z_0 \in \operatorname{core} A$ với $t > 0$ nhỏ, nên $f(a) + t \le \alpha$, và $f(a) < \alpha$.
:::

Phiếm hàm $f$ không nhất thiết liên tục. Nếu $X$ là một không gian định chuẩn và $A$ có một điểm trong $a$ với $B(a, r) \subseteq A$, thì $f(a + z) \le \alpha$ với $\lVert z \rVert < r$. Vậy $f(z) \le (\alpha - f(a)) / r$ trên hình cầu đơn vị, và $f$ liên tục. Theo @thm:csep-core, điều này đúng khi $X$ là một không gian Banach và $A$ đóng với $\operatorname{core} A \ne \emptyset$.

::: example ex:csep-last-entry (Một tập lồi không có phiếm hàm tách)
Trong $c_{00}$, cho $A$ là tập các $x \ne 0$ có tọa độ khác không cuối cùng dương. Khi đó $A$ lồi, $0 \notin A$, và không phiếm hàm tuyến tính khác không nào tách $A$ khỏi $\{ 0 \}$.
:::

::: proof
Cho $x, y \in A$ có tọa độ khác không cuối cùng ở vị trí $m$ và $m'$, với $m \le m'$, và cho $0 < \lambda < 1$. Nếu $m < m'$, thì tọa độ thứ $m'$ của $\lambda x + (1 - \lambda) y$ là $(1 - \lambda) y_{m'} > 0$. Nếu $m = m'$, tọa độ này là $\lambda x_m + (1 - \lambda) y_m > 0$. Trong cả hai trường hợp, các tọa độ sau đó bằng không, nên $\lambda x + (1 - \lambda) y \in A$.

Cho $f$ tuyến tính với $f(a) \ge 0$ với mỗi $a \in A$. Với $x \in c_{00}$, chọn $m$ ở sau vị trí của tọa độ khác không cuối cùng của $x$. Với $t > 0$, cả $x + t e_m$ và $-x + t e_m$ đều thuộc $A$. Vậy $f(x) + t f(e_m) \ge 0$ và $-f(x) + t f(e_m) \ge 0$, và $t \to 0$ cho $f(x) = 0$. Bất đẳng thức $f(a) \le 0$ trên $A$ cho $f = 0$ theo cùng cách đó.
:::

Ví dụ này không mâu thuẫn với @thm:csep-core-separation, vì $\operatorname{core} A$ rỗng. Với $a \in A$ có tọa độ khác không cuối cùng ở vị trí $m$, các điểm $a - t e_{m+1}$ với $t > 0$ không thuộc $A$.

## Phần trong tựa tương đối

Nhiều tập lồi của giải tích có phần trong đại số rỗng. Trong $\ell^2$, nón $\ell^2_+$ gồm các dãy có $x_n \ge 0$ không có điểm trong: với $x \in \ell^2_+$ và $r > 0$, một $n$ nào đó có $x_n < r$, nên $x - r e_n \notin \ell^2_+$. Nón này đóng và $\ell^2$ đầy đủ, nên phần trong đại số của nó cũng rỗng (@thm:csep-core). Một khái niệm yếu hơn về phần trong vẫn giữ được tính chất tách.

::: definition def:csep-quasi-relative-interior (Phần trong tựa tương đối) {lean="none: Mathlib không có phần trong tựa tương đối"}
Cho $A$ là một tập con lồi của một không gian lồi địa phương $X$. Một điểm $x \in A$ thuộc **phần trong tựa tương đối** $\operatorname{qri} A$ nếu bao đóng của nón $\{ t (a - x) : t \ge 0 , \ a \in A \}$ là một không gian con tuyến tính của $X$.
:::

::: proposition prop:csep-quasi-relative-interior (Các điểm nằm ngoài phần trong tựa tương đối) {lean="none: Mathlib không có phần trong tựa tương đối"}
Cho $A$ là một tập con lồi của một không gian lồi địa phương $X$, và cho $x \in A$. Khi đó $x \notin \operatorname{qri} A$ khi và chỉ khi có một $f \in X^*$ không là hằng trên $A$ sao cho $f(x) = \sup_A f$.
:::

::: proof
Cho $K$ là bao đóng của nón của $A - x$. Nó là một nón lồi đóng. Trước hết, lấy $f$ như trong phát biểu. Khi đó $f(a - x) \le 0$ với $a \in A$, nên $f \le 0$ trên nón và trên $K$. Nếu $K$ là một không gian con, thì $f \le 0$ trên $K$ và trên $-K = K$ sẽ cho $f = 0$ trên $K$, và $f$ sẽ là hằng trên $A$.

Ngược lại, giả sử $K$ không phải là một không gian con. Một nón lồi $K$ với $K = -K$ là một không gian con, nên một $z \in K$ nào đó có $-z \notin K$. Phần 2 của @thm:csep-separation tách điểm $-z$ khỏi $K$: một $f \in X^*$ nào đó có $f(-z) > \sup_K f$. Vì $K$ là một nón chứa $0$, $\sup_K f = 0$. Vậy $f \le 0$ trên $K$, và $f(z) < 0$. Bất đẳng thức thứ nhất cho $f(a) \le f(x)$ với $a \in A$, nên $f(x) = \sup_A f$. Nếu $f$ là hằng trên $A$, thì $f$ sẽ triệt tiêu trên nón của $A - x$ và trên bao đóng $K$ của nó, trái với $f(z) < 0$.
:::

Với $\ell^2_+$, phần trong tựa tương đối là tập các $x$ có $x_n > 0$ với mỗi $n$. Nếu $x_m = 0$, phiếm hàm $f(z) = -z_m$ có $f(x) = 0 = \sup f(\ell^2_+)$, và nó không là hằng. Nếu $x_n > 0$ với mỗi $n$, cho $z \in \ell^2$ và cho $z^N$ là vectơ giữ lại $N$ tọa độ đầu tiên của $z$. Với $t \ge \max_{n \le N} \lvert z_n \rvert / x_n$ ta có $x + z^N / t \in \ell^2_+$. Vậy $z^N$ thuộc nón của $\ell^2_+ - x$, và $z^N \to z$. Bao đóng của nón là $\ell^2$.

::: theorem thm:csep-qri-nonempty (Phần trong tựa tương đối khác rỗng) {lean="none: Mathlib không có phần trong tựa tương đối"}
Cho $A$ là một tập con lồi đóng khác rỗng của một không gian Banach khả li $X$. Khi đó $\operatorname{qri} A \ne \emptyset$.
:::

::: proof
Một tập con của một không gian mêtric khả li là khả li, nên $A$ có một dãy trù mật $(a_n)$. Cho $\mu_n = 2^{-n} / (1 + \lVert a_n \rVert)$, cho $s = \sum_n \mu_n$, và cho $\lambda_n = \mu_n / s$. Khi đó $\lambda_n > 0$, $\sum_n \lambda_n = 1$, và $\sum_n \lambda_n \lVert a_n \rVert \le 1/s$. Vậy chuỗi $x = \sum_n \lambda_n a_n$ hội tụ, vì $X$ đầy đủ. Các điểm $\bigl( \sum_{n \le N} \lambda_n a_n \bigr) / \sum_{n \le N} \lambda_n$ thuộc $A$ và dần tới $x$, nên $x \in A$.

Cho $f \in X^*$ có $f(x) = \sup_A f$. Khi đó
$$ \sum_n \lambda_n \bigl( f(x) - f(a_n) \bigr) = f(x) - f(x) = 0 , $$
và mỗi số hạng là $\ge 0$. Vậy $f(a_n) = f(x)$ với mỗi $n$, và $f$ là hằng trên $A$ theo tính trù mật. @prop:csep-quasi-relative-interior cho $x \in \operatorname{qri} A$.
:::

Tính khả li là cần thiết: trong $\ell^2(I)$ với một tập không đếm được $I$, phần trong tựa tương đối của nón không âm là rỗng (@exr:csep-qri-uncountable).

::: check chk:csep-core
1. Tìm $\operatorname{core} A$ với $A = \{ (s, t) \in \mathbb{R}^2 : t \ge s^2 \}$.
2. Trong $c_{00}$, $e_1$ có phải là một điểm của phần trong đại số của tập $C$ trong ví dụ sau @thm:csep-core không?
3. Tìm phần trong tựa tương đối của $\{ x \in \ell^2 : x_1 \ge 0 \}$.
:::
