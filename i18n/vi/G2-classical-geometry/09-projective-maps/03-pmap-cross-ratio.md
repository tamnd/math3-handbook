---
title: Tỉ số kép
source: content/G2-classical-geometry/09-projective-maps/03-pmap-cross-ratio.md
source_hash: "3c45df40"
translator: agent
reviewed_by: ""
---

Một ánh xạ xạ ảnh có thể đưa ba điểm của một đường thẳng đến ba điểm bất kỳ của một đường thẳng, như @sec:pmap-perspectivities chỉ ra. Vậy ba điểm không có bất biến nào, nhưng bốn điểm thì có một bất biến.

Cho $L$ là một đường thẳng của $\mathbf{P}^2(F)$, tức là $L = \mathbf{P}(W)$ với một không gian con $W$ có số chiều $2$. Cố định một cơ sở của $W$. Với các vectơ $x = (x_1, x_2)$ và $y = (y_1, y_2)$ của $W$ trong cơ sở này, ta viết
$$|x\, y| = x_1 y_2 - x_2 y_1.$$
Đây là [[determinant|định thức]] của hai cột tọa độ. Nó bằng $0$ khi và chỉ khi $[x] = [y]$.

::: definition def:pmap-cross-ratio (Tỉ số kép)
Cho $A = [a]$, $B = [b]$, $C = [c]$ và $D = [d]$ là các điểm của một đường thẳng, với $A$, $B$, $C$ phân biệt và $D \ne A$. **Tỉ số kép xạ ảnh** của chúng, gọi tắt là tỉ số kép, là
$$(A, B; C, D) = \frac{|c\, a|\, |d\, b|}{|c\, b|\, |d\, a|}.$$
:::

::: lean def:pmap-cross-ratio
:::

::: lemma lem:pmap-cross-ratio-coordinates (Tỉ số kép theo một tọa độ)
Tỉ số kép không phụ thuộc vào các vectơ $a, b, c, d$ hay vào cơ sở của $W$. Nếu một điểm của $L$ là $[t : 1]$ với $t \in F$, hoặc $\infty = [1 : 0]$, thì
$$(A, B; C, D) = \frac{(c - a)(d - b)}{(c - b)(d - a)},$$
trong đó các thừa số chứa $\infty$ được bỏ đi.
:::

::: proof
Mỗi vectơ $a$, $b$, $c$, $d$ xuất hiện một lần ở tử số và một lần ở mẫu số. Vậy một thừa số $\lambda \ne 0$ trên một vectơ bị triệt tiêu. Một phép đổi cơ sở với ma trận $M$ nhân mỗi $|x\, y|$ với $\det M$, và các thừa số này cũng triệt tiêu. Với $x = (s, 1)$ và $y = (t, 1)$ ta được $|x\, y| = s - t$, và điều này cho công thức. Nếu $a = (1, 0)$, thì $|c\, a| = |d\, a| = -1$, và hai thừa số này triệt tiêu. Các trường hợp khác tương tự.
:::

::: lean lem:pmap-cross-ratio-coordinates
:::

Với $A = \infty$, $B = 0$ và $C = 1$, công thức cho $(\infty, 0; 1, d) = d$. Vậy tỉ số kép là tọa độ của $D$ trong hệ tọa độ đặt $A$, $B$, $C$ tại $\infty$, $0$, $1$. Đặc biệt $(A, B; C, B) = 0$ và $(A, B; C, C) = 1$.

Một ánh xạ $\varphi \colon \mathbf{P}(W) \to \mathbf{P}(W')$ giữa các đường thẳng là ánh xạ xạ ảnh khi $\varphi([w]) = [Tw]$ với một song ánh tuyến tính $T \colon W \to W'$. Một phép biến đổi xạ ảnh của mặt phẳng, khi hạn chế trên mỗi đường thẳng, cho một ánh xạ như vậy.

::: theorem thm:pmap-cross-ratio-invariant (Ánh xạ xạ ảnh giữ nguyên tỉ số kép)
Cho $\varphi$ là một ánh xạ xạ ảnh giữa các đường thẳng. Khi đó $(\varphi A, \varphi B; \varphi C, \varphi D) = (A, B; C, D)$.
:::

::: proof
Tính tỉ số kép của $A$, $B$, $C$, $D$ trong một cơ sở $u_1, u_2$ của $W$, và tỉ số kép của các ảnh trong cơ sở $Tu_1, Tu_2$ của $W'$. Vectơ $Tx$ có tọa độ trong cơ sở thứ hai giống tọa độ của $x$ trong cơ sở thứ nhất. Vậy bốn định thức là như nhau.
:::

::: lean thm:pmap-cross-ratio-invariant
:::

Vì $D \mapsto (A, B; C, D)$ là một tọa độ trên $L$, hai điểm $D$ và $D'$ có cùng tỉ số kép thì bằng nhau.

## Sáu giá trị

Bốn điểm có $24$ thứ tự. Chúng cho nhiều nhất sáu giá trị.

::: theorem thm:pmap-six-values (Hoán vị của tỉ số kép) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $A$, $B$, $C$, $D$ là bốn điểm phân biệt của một đường thẳng với $(A, B; C, D) = \lambda$. Khi đó $\lambda \ne 0, 1$, và
$$(B, A; C, D) = \frac{1}{\lambda}, \qquad (A, C; B, D) = 1 - \lambda, \qquad (B, A; D, C) = (C, D; A, B) = \lambda.$$
$24$ thứ tự cho sáu giá trị $\lambda$, $1/\lambda$, $1 - \lambda$, $1/(1 - \lambda)$, $(\lambda - 1)/\lambda$ và $\lambda/(\lambda - 1)$.
:::

::: proof
Các giá trị $0$ và $1$ chỉ xuất hiện khi $D = B$ và $D = C$. Đổi chỗ $A$ và $B$ làm nghịch đảo phân số của @def:pmap-cross-ratio. Với $(C, D; A, B)$, mỗi định thức đổi dấu, và các dấu triệt tiêu. Với công thức thứ hai, ta dùng đồng nhất thức
$$|a\, b|\,|c\, d| - |a\, c|\,|b\, d| + |a\, d|\,|b\, c| = 0.$$
Vế trái của nó tuyến tính theo $d$. Nó bằng $0$ với $d = a$ và với $d = b$, nên nó bằng $0$ với mọi $d$. Chia nó cho $|c\, b|\,|d\, a|$ và dùng $|x\, y| = -|y\, x|$: ta được $(A, C; B, D) = 1 - \lambda$.

Các phép đổi chỗ $(A B)$ và $(B C)$ cho $\lambda \mapsto 1/\lambda$ và $\lambda \mapsto 1 - \lambda$. Chúng sinh ra mọi thứ tự của $A$, $B$, $C$. Các thứ tự giữ nguyên $\lambda$ bao gồm các phép đổi chỗ kép, và cùng với chúng ta đạt được cả $24$ thứ tự. Hai ánh xạ sinh ra một nhóm gồm sáu ánh xạ, và nhóm này cho sáu giá trị.
:::

## Hàng điểm điều hòa

Giá trị $-1$ đặc biệt, vì nó là nghịch đảo của chính nó.

::: definition def:pmap-harmonic (Hàng điểm điều hòa)
Bốn điểm phân biệt $A$, $B$, $C$, $D$ của một đường thẳng tạo thành một **hàng điểm điều hòa** khi $(A, B; C, D) = -1$. Khi đó $D$ là điểm liên hợp điều hòa của $C$ đối với $A$ và $B$.
:::

::: lean def:pmap-harmonic
:::

Theo @thm:pmap-six-values, ta cũng có $(B, A; C, D) = -1$, nên điều quan trọng là cặp $\{A, B\}$, không phải thứ tự của nó. Trong [[characteristic|đặc số]] $2$ (@def:fld-characteristic), $-1 = 1$, và một hàng điểm điều hòa sẽ cần $D = C$. Vậy định nghĩa là rỗng ở đó.

::: example ex:pmap-midpoint (Trung điểm và điểm ở vô cực)
Cho $\operatorname{char} F \ne 2$. Trên đường thẳng của một bản đồ, cho $M$ là trung điểm của $A$ và $B$, nên $m = (a + b)/2$. Khi đó
$$(A, B; M, \infty) = \frac{m - a}{m - b} = \frac{(b - a)/2}{(a - b)/2} = -1.$$
Vậy trung điểm là điểm liên hợp điều hòa của điểm ở vô cực. Một ánh xạ xạ ảnh giữ nguyên hàng điểm điều hòa, kể cả khi nó di chuyển điểm ở vô cực.
:::

Một **tứ đỉnh toàn phần** là một tập gồm bốn điểm $P$, $Q$, $R$, $S$, không có ba điểm nào nằm trên một đường thẳng, cùng với sáu đường thẳng nối chúng. Các điểm chéo của nó là $PQ \cap RS$, $PR \cap QS$ và $PS \cap QR$.

::: proposition prop:pmap-complete-quadrilateral (Tính chất điều hòa của tứ đỉnh toàn phần) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\operatorname{char} F \ne 2$, và cho $PQRS$ là một tứ đỉnh toàn phần. Cho $A = PQ \cap RS$ và $B = PS \cap QR$. Đường thẳng $AB$ cắt $PR$ tại $C$ và cắt $QS$ tại $D$. Khi đó $(A, B; C, D) = -1$.
:::

::: proof
Bốn điểm tạo thành một mục tiêu. Theo @thm:pmap-frame và @thm:pmap-cross-ratio-invariant, ta có thể lấy $P = [1 : 0 : 0]$, $Q = [0 : 1 : 0]$, $R = [0 : 0 : 1]$ và $S = [1 : 1 : 1]$. Các tích có hướng của @thm:rpp-join-meet cho $A = [1 : 1 : 0]$ và $B = [0 : 1 : 1]$. Đường thẳng $AB$ là $x - y + z = 0$. Nó cắt $PR$, tức là đường thẳng $y = 0$, tại $C = [1 : 0 : -1]$, và cắt $QS$, tức là đường thẳng $x = z$, tại $D = [1 : 2 : 1]$. Với $a = (1, 1, 0)$ và $b = (0, 1, 1)$ làm cơ sở của đường thẳng, $c = a - b$ và $d = a + b$, với các tọa độ $(1, -1)$ và $(1, 1)$. Vậy
$$(A, B; C, D) = \frac{|c\, a|\,|d\, b|}{|c\, b|\,|d\, a|} = \frac{1 \cdot 1}{1 \cdot (-1)} = -1.$$
:::

@fig:pmap-harmonic cho một cách dựng $D$ từ $A$, $B$, $C$ bằng thước kẻ, không dùng compa. @exr:pmap-fourth-harmonic yêu cầu các chi tiết. Trong đặc số $2$, chứng minh cho $C = D$, nên ba điểm chéo nằm trên một đường thẳng. Đây là mặt phẳng Fano của @exr:rpp-fano-axiom.

::: figure fig:pmap-harmonic {fig=g2-pmap-harmonic width=0.75}
Tứ đỉnh toàn phần $PQRS$. Các cạnh của nó cắt nhau tại $A = PQ \cap RS$ và $B = PS \cap QR$. Các đường chéo $PR$ và $QS$ cắt đường thẳng $AB$ tại $C$ và $D$, và $(A, B; C, D) = -1$.
:::

::: check chk:pmap-cross-ratio
1. Tính $(0, \infty; 1, 3)$ và $(1, 2; 3, 4)$ trên đường thẳng thực.
2. Nếu $(A, B; C, D) = 3$, hãy tìm $(A, C; B, D)$ và $(B, A; C, D)$.
3. Tìm điểm liên hợp điều hòa của $0$ đối với $1$ và $-1$.
:::
