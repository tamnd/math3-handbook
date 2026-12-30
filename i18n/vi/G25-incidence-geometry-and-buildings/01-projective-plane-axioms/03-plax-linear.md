---
title: "v điểm cần bao nhiêu đường thẳng?"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/03-plax-linear.md
source_hash: "d38bf749"
translator: agent
reviewed_by: ""
---

Hãy đánh dấu năm điểm trên giấy, không cùng nằm trên một đường thẳng, và vẽ mỗi đường thẳng nối hai điểm trong số đó. Nếu bốn điểm nằm trên một đường thẳng, bạn vẽ năm đường thẳng. Nếu có đúng ba điểm trên một đường thẳng, và chỉ một lần như vậy, bạn vẽ tám đường thẳng. Bạn có thể đặt các điểm sao cho chỉ cần bốn đường thẳng không? Câu trả lời là không, và lý do không nằm ở tờ giấy. Điều này đúng cho mỗi hình học hữu hạn trong đó hai điểm bất kỳ nằm trên một đường thẳng chung.

::: definition def:plax-linear-space (Không gian tuyến tính, gần chùm) {lean="none: Mathlib có lớp Configuration.HasLines cho tiên đề về phép nối; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Một **không gian tuyến tính của điểm và đường** là một không gian tuyến tính bộ phận trong đó hai điểm khác nhau bất kỳ nằm trên một đường thẳng chung. Trong cuốn sách này, ta nói ngắn gọn là không gian tuyến tính.

Một **gần chùm** là một không gian tuyến tính có ít nhất ba điểm, trong đó một đường thẳng $L$ nào đó chứa mọi điểm trừ một. Nếu $Q$ là điểm còn lại, thì các đường thẳng là $L$ và các đường thẳng $\{P, Q\}$ với $P$ trên $L$.
:::

Một không gian tuyến tính theo nghĩa này không phải là một không gian vectơ. Nó không có phép cộng và không có vô hướng. Các điểm và đường thẳng của một mặt phẳng afin hay xạ ảnh tạo thành một không gian tuyến tính. Các điểm của một tập $S$ bất kỳ gồm ít nhất hai điểm trong một mặt phẳng cũng vậy, với các đường thẳng là các tập $L \cap S$ có ít nhất hai điểm. Một gần chùm có $v$ điểm thì có $v$ đường thẳng. Với $v = 3$, nó là một tam giác.

Năm điểm ở trên cho thấy hai đường thẳng của một không gian tuyến tính có thể không cắt nhau như thế nào. Nếu điều đó không bao giờ xảy ra, thì ta đã biết hình học ấy là gì.

::: lemma lem:plax-no-quadrangle (Các tập không có tứ đỉnh) {lean="none: thư viện này chưa phát biểu nó"}
Cho $S$ là một tập điểm của một không gian tuyến tính có ít nhất một đường thẳng, và giả sử trong bốn điểm bất kỳ của $S$ có ba điểm nằm trên một đường thẳng. Khi đó mọi điểm của $S$ nằm trên một đường thẳng, hoặc mọi điểm của $S$ trừ một điểm nằm trên một đường thẳng.
:::

::: proof
Giả sử $S$ không nằm trên một đường thẳng. Khi đó $S$ chứa ba điểm $a, b, c$ không cùng nằm trên một đường thẳng. Cho $d$ là một điểm khác của $S$. Ba trong các điểm $a, b, c, d$ nằm trên một đường thẳng, còn $a, b, c$ thì không, nên $d$ nằm trên một trong các đường thẳng $ab$, $bc$, $ca$. Nó chỉ nằm trên một trong các đường thẳng này, vì hai trong số chúng chỉ cắt nhau tại $a$, $b$ hoặc $c$.

Nếu mọi điểm của $S$ khác $a, b, c$ nằm trên cùng một đường thẳng trong số đó, thì mọi điểm của $S$ trừ một điểm nằm trên đường thẳng này. Giả sử không phải như vậy. Sau khi đổi tên, có các điểm $d$ và $e$ của $S$ với $d$ trên $ab$ và $e$ trên $bc$, cả hai khác $a, b, c$. Đường thẳng qua $a$ và $d$ là $ab$. Nó không chứa $c$, và nó không chứa $e$, vì $ab$ và $bc$ chỉ cắt nhau tại $b$. Đường thẳng qua $c$ và $e$ là $bc$, và tương tự nó không chứa $a$ cũng không chứa $d$. Ba trong các điểm $a, d, c, e$ luôn chứa $a, d$ hoặc $c, e$. Vậy không có ba điểm nào trong số đó nằm trên một đường thẳng. Đây là một mâu thuẫn.
:::

::: proposition prop:plax-meeting (Nếu mọi đường thẳng cắt nhau) {lean="none: thư viện này chưa phát biểu nó"}
Cho một không gian tuyến tính có ít nhất một đường thẳng, trong đó hai đường thẳng bất kỳ có một điểm chung và không phải mọi điểm đều nằm trên một đường thẳng. Khi đó nó là một mặt phẳng xạ ảnh hoặc một gần chùm.
:::

::: proof
P1 và P2 đúng. Nếu P3 cũng đúng, thì không gian này là một mặt phẳng xạ ảnh. Nếu P3 sai, thì @lem:plax-no-quadrangle áp dụng được cho tập mọi điểm. Chúng không cùng nằm trên một đường thẳng, nên tất cả trừ một điểm nằm trên một đường thẳng $L$. Đường thẳng $L$ có ít nhất hai điểm, nên có ít nhất ba điểm. Đây là một gần chùm.
:::

## Định lý de Bruijn-Erdős

Với một điểm $p$, cho $r_p$ là số đường thẳng qua $p$. Với một đường thẳng $L$, cho $k_L$ là số điểm trên $L$. Nếu $p$ không nằm trên $L$, thì các đường thẳng nối $p$ với các điểm của $L$ đều khác nhau. Một đường thẳng chứa hai điểm của $L$ là $L$, và $p$ không nằm trên nó. Vậy
$$ r_p \ge k_L \qquad \text{nếu } p \text{ không nằm trên } L. $$ {#eq:plax-degree}
Dấu bằng xảy ra khi và chỉ khi mỗi đường thẳng qua $p$ cắt $L$. Định lý tiếp theo của de Bruijn và Erdős [@debruijnerdos1948] được gọi là **định lý de Bruijn-Erdős**.

::: theorem thm:plax-de-bruijn-erdos (De Bruijn và Erdős) {lean="none: Mathlib có bất đẳng thức này với tên Configuration.HasLines.card_le; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Cho một không gian tuyến tính hữu hạn có $v$ điểm và $b \ge 2$ đường thẳng. Khi đó $b \ge v$. Hơn nữa, $b = v$ khi và chỉ khi hai đường thẳng bất kỳ có một điểm chung, và khi đó không gian này là một mặt phẳng xạ ảnh hoặc một gần chùm.
:::

::: proof
Kế hoạch: ta giả sử $b \le v$ và so sánh hai tổng các phân số lấy trên mọi cặp gồm một điểm và một đường thẳng không chứa điểm đó. Cả hai tổng bằng $1$, và @eq:plax-degree so sánh chúng theo từng số hạng.

*Không điểm nào nằm trên mọi đường thẳng, và không đường thẳng nào có mọi điểm.* Cho $L$ là một đường thẳng và $M$ là một đường thẳng khác. Đường thẳng $M$ có hai điểm, và hai điểm đó không cùng nằm trên $L$. Vậy $L$ không chứa mọi điểm. Giả sử mọi đường thẳng đi qua một điểm $p$. Lấy $x \ne p$ trên $L$ và $y \ne p$ trên $M$. Đường thẳng $xy$ chứa $p$, nên nó chứa $p$ và $x$, và nó là $L$. Nó cũng chứa $p$ và $y$, nên nó là $M$. Đây là một mâu thuẫn. Vậy $v - k_L > 0$ và $b - r_p > 0$ với mọi $L$ và $p$.

*Các tổng.* Giả sử $b \le v$. Cho $p$ là một điểm không nằm trên đường thẳng $L$. Theo @eq:plax-degree, $v \, r_p \ge b \, k_L$. Vậy $v (b - r_p) \le b (v - k_L)$, và
$$ \frac{1}{v (b - r_p)} \ge \frac{1}{b (v - k_L)} . $$ {#eq:plax-conway}
Ta cộng bất đẳng thức này trên mọi cặp $(p, L)$ với $p$ không nằm trên $L$. Một điểm $p$ có mặt trong $b - r_p$ cặp như vậy, nên các vế trái cộng lại thành $\sum_p \frac1v = 1$. Một đường thẳng $L$ có mặt trong $v - k_L$ cặp như vậy, nên các vế phải cộng lại thành $\sum_L \frac1b = 1$. Hai tổng bằng nhau, nên @eq:plax-conway là một đẳng thức với mỗi cặp, và $v \, r_p = b \, k_L$. Có một cặp như vậy, và $r_p \ge k_L \ge 2$ và $v \ge b$. Vậy $v = b$, và $r_p = k_L$ với mỗi cặp.

Điều này cho thấy $b < v$ là không thể, nên $b \ge v$. Nó cũng cho thấy rằng $b = v$ kéo theo $r_p = k_L$ nếu $p$ không nằm trên $L$. Cho $L \ne M$ là hai đường thẳng, và lấy một điểm $p$ trên $M$ không nằm trên $L$. Theo trường hợp dấu bằng của @eq:plax-degree, mỗi đường thẳng qua $p$ cắt $L$, nên $M$ cắt $L$.

*Chiều ngược lại.* Cho hai đường thẳng bất kỳ cắt nhau. Không đường thẳng nào chứa mọi điểm, nên @prop:plax-meeting áp dụng được. Một gần chùm có số đường thẳng bằng số điểm, và một mặt phẳng xạ ảnh hữu hạn cũng vậy.
:::

Chứng minh này bằng các tổng phân số được cho là của Motzkin hoặc Conway [@aigner2018, Chapter 11]. Hai tổng bằng $1$ trong mỗi không gian tuyến tính hữu hạn với $b \ge 2$. Chỉ phép so sánh mới cần $b \le v$.

::: example ex:plax-conway-sum (Hai tổng với năm điểm)
Lấy các điểm $1, \dots, 5$ và các đường thẳng $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{2, 4\}$, $\{2, 5\}$, $\{3, 4\}$, $\{3, 5\}$. Đây là một không gian tuyến tính với $v = 5$ và $b = 6$. Điểm $1$ nằm trên hai đường thẳng, và mỗi điểm khác nằm trên ba đường thẳng. Vậy các cặp với $p = 1$ có $\frac{1}{v(b - r_p)} = \frac{1}{5 \cdot 4} = \frac{1}{20}$, và có bốn cặp như vậy. Các điểm khác cho mười hai cặp với $\frac{1}{5 \cdot 3} = \frac{1}{15}$. Tổng là $\frac{4}{20} + \frac{12}{15} = 1$.

Mỗi đường thẳng trong hai đường thẳng dài có đúng hai điểm nằm ngoài nó, nên ta có bốn cặp với $\frac{1}{b(v - k_L)} = \frac{1}{6 \cdot 2} = \frac{1}{12}$. Mỗi đường thẳng trong bốn đường thẳng ngắn có đúng ba điểm nằm ngoài nó, nên ta có mười hai cặp với $\frac{1}{6 \cdot 3} = \frac{1}{18}$. Tổng là $\frac{4}{12} + \frac{12}{18} = 1$. Với cặp gồm $4$ và $\{1, 2, 3\}$, các số hạng là $\frac{1}{15} < \frac{1}{12}$. Với cặp gồm $4$ và $\{2, 5\}$, chúng là $\frac{1}{15} > \frac{1}{18}$. Ở đây $b > v$, và không tổng nào lớn hơn tổng kia ở mọi số hạng.
:::

Định lý cũng nói một điều về các bộ bài. Hãy xem các lá của một bộ bài như các điểm, và các hình như các đường thẳng: một lá nằm trên những đường thẳng là các hình của nó. Hai lá khác nhau nằm trên đúng một đường thẳng chung. Nếu mỗi hình có trên ít nhất hai lá, thì đây là một không gian tuyến tính. Nếu không hình nào có trên mọi lá, thì nó có ít nhất hai đường thẳng. Vậy một bộ bài như thế có số hình ít nhất bằng số lá.

::: check chk:plax-linear
1. Một không gian tuyến tính có $13$ điểm, và nó có một đường thẳng với $12$ điểm. Nó có bao nhiêu đường thẳng?
2. Một không gian tuyến tính có bảy điểm và bảy đường thẳng, và không đường thẳng nào có sáu điểm. Nó là gì?
3. Chứng minh của @thm:plax-de-bruijn-erdos dùng $b \ge 2$ ở đâu? Điều gì xảy ra với $b = 1$?
:::
