---
title: "Đồ thị chuẩn"
source: content/D7-extremal-combinatorics/03-bipartite-turan/04-zara-norm-graph.md
source_hash: "2e85689b"
translator: agent
reviewed_by: ""
---

Cận cho $K_{3,3}$ có cấp $n^{5/3}$. Để chỉ ra rằng cấp này là đúng, ta cần một đồ thị trong đó ba đỉnh không bao giờ có ba đỉnh kề chung, dù nhiều bộ ba đỉnh có hai đỉnh kề chung. Đồ thị của mục này đến từ đại số [@kollar1996; @alonronyai1999]. Những đồ thị đầu tiên thuộc loại này là của W. G. Brown, người đã dùng các mặt cầu trong $\mathbb{F}_p^3$ [@brown1966].

## Một trường có $p^2$ phần tử

Cho $p$ là một số nguyên tố lẻ. Một số khác 0 modulo $p$ [không là thặng dư bậc hai]{.idx} nếu nó không phải là một bình phương modulo $p$. Theo @prop:srg-squares-mod-p, có $\frac{1}{2}(p - 1)$ bình phương khác 0, nên cũng có $\frac{1}{2}(p - 1)$ số không là thặng dư bậc hai. Cố định một số $d$ không là thặng dư bậc hai. Gọi $\mathbb{F}_p[\sqrt d]$ là tập tất cả các biểu thức $X = x + y \sqrt d$ với $x, y \in \mathbb{F}_p$. Ta tính toán với chúng như thường lệ và thay $\sqrt d \cdot \sqrt d$ bằng $d$. Cách dựng này giống cách dựng các số phức từ các số thực, nơi $-1$ không phải là một bình phương. [Phần tử liên hợp]{.idx} của $X$ là $\bar X = x - y \sqrt d$, và [chuẩn]{.idx} là
$$ N(X) = X \bar X = x^2 - d y^2 \in \mathbb{F}_p . $$

::: lemma lem:zara-norm (Chuẩn)
Cho $p$ là một số nguyên tố lẻ và $d$ là một số không là thặng dư bậc hai modulo $p$.

1. Ta có $N(XY) = N(X) \, N(Y)$, và $N(X) = 0$ chỉ khi $X = 0$.
2. Tập $\mathbb{F}_p[\sqrt d]$ là một trường có $p^2$ phần tử.
3. Với mỗi $c \in \mathbb{F}_p$ mà $c \ne 0$, có đúng $p + 1$ phần tử $X$ với $N(X) = c$.
:::

::: proof
1. Một phép tính ngắn cho $\overline{XY} = \bar X \bar Y$. Vậy $N(XY) = X Y \bar X \bar Y = N(X) N(Y)$. Giả sử $x^2 = d y^2$. Nếu $y \ne 0$ thì $d = (x/y)^2$ là một bình phương, và điều này sai. Vậy $y = 0$ và khi đó $x = 0$.
2. Các quy tắc cho tổng và tích đúng như với số phức. Nếu $X \ne 0$ thì $N(X) \ne 0$, và $\bar X / N(X)$ là một phần tử nghịch đảo của $X$.
3. Trước hết ta chỉ ra rằng mỗi $c \ne 0$ là một chuẩn. Biểu thức $x^2$ nhận $\frac{1}{2}(p + 1)$ giá trị với $x \in \mathbb{F}_p$, và $c + d y^2$ với $y \in \mathbb{F}_p$ cũng vậy. Tổng cộng có $p + 1 > p$ giá trị, nên $x^2 = c + d y^2$ với $x$ và $y$ nào đó. Khi đó $N(x + y \sqrt d) = c$. Bây giờ cho $N(X_0) = c$. Theo phần 1, $N(X) = c$ khi và chỉ khi $N(X/X_0) = 1$. Vậy mọi $c \ne 0$ là chuẩn của cùng một số lượng phần tử. Có $p^2 - 1$ phần tử khác 0 chia đều cho $p - 1$ giá trị, và $(p^2 - 1)/(p - 1) = p + 1$.
:::

::: example ex:zara-field-nine (Trường có 9 phần tử)
Với $p = 3$, các bình phương là 0 và 1, nên $d = 2$ là số duy nhất không là thặng dư bậc hai. Chuẩn là $N(x + y \sqrt 2) = x^2 - 2 y^2 = x^2 + y^2$. Các phần tử $1, 2, \sqrt 2, 2 \sqrt 2$ có chuẩn 1, và bốn phần tử với $x \ne 0$ và $y \ne 0$ có chuẩn 2. Vậy mỗi giá trị trong hai giá trị khác 0 ứng với $p + 1 = 4$ phần tử (@fig:zara-norm-field). Phần tử nghịch đảo có được từ phần tử liên hợp: ta có $N(1 + \sqrt 2) = 2$, nên $(1 + \sqrt 2)^{-1} = 2 (1 - \sqrt 2) = 2 + \sqrt 2$.
:::

::: figure fig:zara-norm-field {fig=d7-zara-norm-field width=0.62}
Chín phần tử $x + y \sqrt 2$ trên $\mathbb{F}_3$, với $x$ hướng sang phải và $y$ hướng lên trên. Số trong mỗi ô là chuẩn $x^2 + y^2$ modulo 3. Có bốn phần tử có chuẩn 1 và bốn phần tử có chuẩn 2.
:::

## Đồ thị

::: definition def:zara-norm-graph (Đồ thị chuẩn)
Cho $p$ là một số nguyên tố lẻ và $d$ là một số không là thặng dư bậc hai modulo $p$. **Đồ thị chuẩn** có các đỉnh là tất cả các cặp $(A, a)$ với $A \in \mathbb{F}_p[\sqrt d]$ và $a \in \mathbb{F}_p$, $a \ne 0$. Hai đỉnh khác nhau $(A, a)$ và $(B, b)$ kề nhau nếu $N(A + B) = ab$.
:::

Trong các tài liệu, đồ thị này được gọi là đồ thị chuẩn xạ ảnh (projective norm graph), và tên đồ thị chuẩn còn được dùng cho một dạng trước đó. Ta chỉ cần dạng này.

::: theorem thm:zara-norm-graph (Đồ thị chuẩn)
Cho $p$ là một số nguyên tố lẻ.

1. Đồ thị chuẩn có $p^3 - p^2$ đỉnh. Mỗi đỉnh có bậc $p^2 - 1$ hoặc $p^2 - 2$.
2. Ba đỉnh khác nhau có không quá 2 đỉnh kề chung. Vậy đồ thị chuẩn không chứa $K_{3,3}$.
:::

Với phần 2, ta lấy ba phương trình có hai ẩn và chia cho một trong ba phương trình đó. Khi đó còn lại hai phương trình cho một phần tử $Y$. Hiệu của chúng là tuyến tính, nên $Y$ chạy trên một đường thẳng. Trên một đường thẳng, một phương trình chuẩn là một phương trình bậc hai một biến.

::: proof
*Phần 1.* Có $p^2$ cách chọn $A$ và $p - 1$ cách chọn $a$. Cố định một đỉnh $(A, a)$. Với $B = -A$, phương trình $N(A + B) = ab$ nói rằng $0 = ab$, và điều này sai. Với mỗi phần tử $B$ trong $p^2 - 1$ phần tử còn lại, có đúng một nghiệm $b = N(A + B)/a$, và $b \ne 0$. Một trong $p^2 - 1$ cặp này có thể là chính $(A, a)$, và cặp đó không được tính. Vậy bậc là $p^2 - 1$ hoặc $p^2 - 2$.

*Phần 2, các phần tử khác nhau.* Cho $(A_1, a_1)$, $(A_2, a_2)$, $(A_3, a_3)$ là ba đỉnh khác nhau, và cho $(X, x)$ là một đỉnh kề chung. Khi đó
$$ N(A_i + X) = a_i x \qquad (i = 1, 2, 3) . $$ {#eq:zara-three-norms}
Nếu $A_i = A_j$ thì $a_i x = a_j x$. Vì $x \ne 0$, điều này cho $a_i = a_j$, nên hai đỉnh đó trùng nhau. Vậy $A_1, A_2, A_3$ khác nhau nếu có ít nhất một đỉnh kề chung, và từ đây ta giả sử điều này. Các số $a_i x$ khác 0, nên $A_i + X \ne 0$.

*Phép chia.* Đặt $Y = 1/(A_3 + X)$, và với $i = 1, 2$ đặt $B_i = 1/(A_i - A_3)$. Ta chia @eq:zara-three-norms với $i = 1, 2$ cho phương trình với $i = 3$. Vì $(A_i + X)/(A_3 + X) = 1 + (A_i - A_3) Y = (A_i - A_3)(B_i + Y)$ và chuẩn có tính nhân, ta được
$$ N(Y + B_i) = b_i, \qquad b_i = \frac{a_i}{a_3 \, N(A_i - A_3)} \qquad (i = 1, 2) . $$ {#eq:zara-two-norms}
Phần tử $Y$ xác định $X = 1/Y - A_3$ và sau đó $x = N(A_3 + X)/a_3$. Vậy chỉ cần chỉ ra rằng @eq:zara-two-norms có không quá hai nghiệm $Y$. Các số $b_1, b_2$ và các phần tử $B_1 \ne B_2$ chỉ phụ thuộc vào ba đỉnh.

*Đường thẳng.* Viết $Y = y_1 + y_2 \sqrt d$ và $B_i = u_i + v_i \sqrt d$. Khi đó $N(Y + B_i) = (y_1 + u_i)^2 - d (y_2 + v_i)^2$. Các bình phương của $y_1$ và $y_2$ triệt tiêu trong hiệu của hai phương trình, và ta được
$$ 2 (u_1 - u_2) \, y_1 - 2 d (v_1 - v_2) \, y_2 = c $$
với một số $c \in \mathbb{F}_p$ không phụ thuộc vào $Y$. Các số 2 và $d$ khác 0 modulo $p$, và $B_1 \ne B_2$. Vậy ít nhất một hệ số ở vế trái khác 0. Do đó các nghiệm của phương trình này là $Y = P + zQ$ với $z \in \mathbb{F}_p$, trong đó $P$ và $Q \ne 0$ là các phần tử cố định.

*Phương trình bậc hai.* Thay điều này vào phương trình thứ nhất của @eq:zara-two-norms. Với $R = P + B_1$ ta được
$$ N(R + zQ) = (R + zQ)(\bar R + z \bar Q) = N(Q) \, z^2 + (R \bar Q + \bar R Q) \, z + N(R) = b_1 . $$
Các hệ số nằm trong $\mathbb{F}_p$, và $N(Q) \ne 0$. Một phương trình bậc hai trên một trường có không quá hai nghiệm $z$. Vậy có không quá hai phần tử $Y$, và không quá hai đỉnh kề chung.
:::

::: example ex:zara-norm-three (Đồ thị chuẩn với p = 3)
Có $27 - 9 = 18$ đỉnh. Một đỉnh $(A, a)$ có bậc nhỏ hơn nếu $N(2A) = a^2$. Ở đây $a^2 = 1$ với cả hai giá trị của $a$, và $N(2A) = 4 N(A) = N(A)$. Vậy điều này xảy ra với 4 phần tử có chuẩn 1 và với cả hai giá trị của $a$, nên có 8 đỉnh bậc 7. Có 10 đỉnh còn lại, đều có bậc 8. Số cạnh là $(8 \cdot 7 + 10 \cdot 8)/2 = 68$. Với $p = 7$ có $343 - 49 = 294$ đỉnh, và theo @exr:zara-loops có 7032 cạnh.

@fig:zara-norm-graph cho thấy các lân cận của ba đỉnh $(0, 1)$, $(1, 1)$ và $(\sqrt 2, 1)$. Các phương trình cho một đỉnh kề chung $(X, x)$ là $N(X) = N(1 + X) = N(\sqrt 2 + X) = x$. Với $X = x_1 + x_2 \sqrt 2$, hai biểu thức đầu cho $2 x_1 + 1 = 0$, nên $x_1 = 1$, còn biểu thức đầu và biểu thức cuối cho $x_2 = 1$. Vậy $X = 1 + \sqrt 2$ và $x = 2$, và có đúng một đỉnh kề chung.
:::

::: figure fig:zara-norm-graph {fig=d7-zara-norm-graph width=1}
Đồ thị chuẩn với $p = 3$. Mỗi khung cho thấy tất cả 18 đỉnh $(x + y \sqrt 2, a)$ dưới dạng hai hình vuông gồm chín vị trí. Hình dưới ứng với $a = 1$ và hình trên ứng với $a = 2$, với $x$ hướng sang phải và $y$ hướng lên trên. Vòng tròn là đỉnh $(0, 1)$ ở (a), $(1, 1)$ ở (b) và $(\sqrt 2, 1)$ ở (c). Các vị trí được tô là các đỉnh kề của nó. Hình vuông nhỏ đánh dấu đỉnh kề chung duy nhất của ba đỉnh, $(1 + \sqrt 2, 2)$.
:::

::: corollary cor:zara-k33 (Cấp của $\operatorname{ex}(n, K_{3,3})$)
Khi $n \to \infty$, ta có $\operatorname{ex}(n, K_{3,3}) \ge \left( \frac{1}{2} - o(1) \right) n^{5/3}$.
:::

::: proof
Cho $n \ge 27$, và gọi $p$ là số nguyên tố lớn nhất với $p^3 \le n$. Lấy đồ thị chuẩn ứng với $p$ và thêm các đỉnh cô lập cho đến khi có $n$ đỉnh. Theo @thm:zara-norm-graph, đồ thị này không chứa $K_{3,3}$, và có ít nhất $\frac{1}{2} (p^3 - p^2)(p^2 - 2)$ cạnh. Số này là $(\frac{1}{2} - o(1)) p^5$ khi $p \to \infty$. Như trong chứng minh của @thm:tur-c4, ta dùng việc với mọi $\varepsilon > 0$ và mọi $x$ đủ lớn, có một số nguyên tố nằm giữa $(1 - \varepsilon) x$ và $x$. Với $x = n^{1/3}$, điều này cho $p \ge (1 - o(1)) n^{1/3}$.
:::

Cận trên của @thm:tur-kst là $\frac{1}{2} \sqrt[3]{2} \, n^{5/3} + n$. Füredi đã giảm hằng số $\frac{1}{2} \sqrt[3]{2}$ xuống $\frac{1}{2}$ [@furedi1996b]. Vậy $\operatorname{ex}(n, K_{3,3}) = (\frac{1}{2} + o(1)) n^{5/3}$, và đồ thị chuẩn là tốt nhất, sai khác các số hạng cấp thấp hơn. Ta phát biểu điều này mà không chứng minh.

## Các đồ thị hai phía đầy đủ lớn hơn

Cách dựng này có một dạng cho mọi $s \ge 2$. Lấy trường có $p^{s-1}$ phần tử thay cho $\mathbb{F}_p[\sqrt d]$, và lấy chuẩn $N(X) = X^{1 + p + \dots + p^{s-2}}$. Alon, Rónyai và Szabó chứng minh rằng đồ thị này không chứa $K_{s,t}$ với $t = (s - 1)! + 1$ [@alonronyai1999]. Một dạng trước đó của Kollár, Rónyai và Szabó có $t = s! + 1$ [@kollar1996]. Vậy với $t > (s - 1)!$, cấp của $\operatorname{ex}(n, K_{s,t})$ là $n^{2 - 1/s}$, với các hằng số phụ thuộc vào $s$ và $t$. Chứng minh cần một định lý về các hệ phương trình đa thức, và ta không trình bày chứng minh đó. Với $s = 3$, đây là định lý của mục này, vì $2! + 1 = 3$.

Với $s = 2$, ngay cả hằng số cũng đã được biết: ta có $\operatorname{ex}(n, K_{2,t}) = \left( \frac{1}{2} \sqrt{t - 1} + o(1) \right) n^{3/2}$ với mỗi $t \ge 2$ cố định, cũng là một định lý của Füredi [@furedi1996]. Trường hợp nhỏ nhất còn mở là $K_{4,4}$. Cấp của nó ít nhất là $n^{5/3}$, vì một đồ thị không chứa $K_{3,3}$ thì không chứa $K_{4,4}$, và không quá $n^{7/4}$.

::: pitfall pit:zara-plus (Một tổng chứ không phải một hiệu)
Điều kiện là $N(A + B) = ab$ chứ không phải $N(A - B) = ab$. Chuẩn của $-1$ là 1, nên $N(A - B) = N(B - A)$, và cả hai điều kiện đều đối xứng. Cả hai đồ thị đều không chứa $K_{3,3}$. Nhưng với $A - B$, không cặp nào kề với chính nó, nên đồ thị ứng với hiệu là đồ thị chính quy bậc $p^2 - 1$. Tổng là lựa chọn thường gặp trong các tài liệu, và @exr:zara-loops đếm các khuyên của nó.
:::

::: check chk:zara-norm-graph
1. Với $p = 5$, số $d = 2$ không là thặng dư bậc hai. Tính $N(1 + \sqrt 2)$ và phần tử nghịch đảo của $1 + \sqrt 2$ trong $\mathbb{F}_5[\sqrt 2]$.
2. Chứng minh dùng việc $d$ không là thặng dư bậc hai ở chỗ nào?
3. Đồ thị chuẩn với $p = 5$ có bao nhiêu đỉnh, và các bậc là bao nhiêu?
:::
