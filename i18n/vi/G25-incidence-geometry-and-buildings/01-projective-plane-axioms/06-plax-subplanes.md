---
title: "Mặt phẳng trong mặt phẳng"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/06-plax-subplanes.md
source_hash: "b48e4f37"
translator: agent
reviewed_by: ""
---

Các điểm của $\mathbf{P}^2(\mathbb{C})$ có tọa độ thực tạo thành một bản sao của $\mathbf{P}^2(\mathbb{R})$. Tương tự, $\mathbf{P}^2(\mathbb{F}_4)$ chứa bảy điểm có tọa độ $0$ và $1$. Một mặt phẳng nằm trong một mặt phẳng có thể lớn đến đâu?

::: definition def:plax-subplane (Mặt phẳng con) {lean="none: Mathlib không có mặt phẳng con; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Cho $\Pi$ là một mặt phẳng xạ ảnh. Một **mặt phẳng con** $\Pi_0$ của $\Pi$ là một tập gồm các điểm và đường thẳng của $\Pi$ với ba tính chất. Đường thẳng qua hai điểm khác nhau của $\Pi_0$ thuộc $\Pi_0$. Điểm chung của hai đường thẳng khác nhau của $\Pi_0$ thuộc $\Pi_0$. Có bốn điểm của $\Pi_0$, trong đó không có ba điểm nào cùng nằm trên một đường thẳng. Mặt phẳng con là thực sự nếu $\Pi_0 \ne \Pi$.
:::

Với quan hệ liên thuộc của $\Pi$, một mặt phẳng con thỏa P1, P2 và P3. Vậy nó là một mặt phẳng xạ ảnh. Một đường thẳng của $\Pi_0$ chứa ít nhất ba điểm của $\Pi_0$, và một đường thẳng của $\Pi$ không thuộc $\Pi_0$ chứa nhiều nhất một điểm của $\Pi_0$. Theo đối ngẫu, một điểm của $\Pi$ không thuộc $\Pi_0$ nằm trên nhiều nhất một đường thẳng của $\Pi_0$. Các điểm và đường thẳng của $\Pi_0$ cũng tạo thành một mặt phẳng con của đối ngẫu của $\Pi$: không có ba đường thẳng nào trong các đường thẳng $AB, BC, CD, DA$ của một tứ đỉnh cùng đi qua một điểm.

## Định lý Bruck

::: theorem thm:plax-bruck (Cận của Bruck cho mặt phẳng con) {lean="none: thư viện này chưa phát biểu nó"}
Cho $\Pi$ là một mặt phẳng xạ ảnh có cấp hữu hạn $n$ với một mặt phẳng con thực sự $\Pi_0$ cấp $m$. Khi đó $n = m^2$ hoặc $n \ge m^2 + m$. Hơn nữa, các điều sau tương đương:

1. $n = m^2$;
2. mỗi đường thẳng của $\Pi$ chứa một điểm của $\Pi_0$;
3. mỗi điểm của $\Pi$ nằm trên một đường thẳng của $\Pi_0$.
:::

::: proof
Một đường thẳng của $\Pi_0$ có $m + 1$ điểm trong $\Pi_0$ và $n + 1$ điểm trong $\Pi$, nên $m \le n$. Nếu $m = n$, thì $\Pi_0$ có số điểm và số đường thẳng bằng của $\Pi$, nên $\Pi_0 = \Pi$. Vậy $m < n$.

*Cận.* Cho $L$ là một đường thẳng của $\Pi_0$, và cho $p$ là một trong $n - m$ điểm của $L$ không thuộc $\Pi_0$. Đường thẳng $L$ là đường thẳng duy nhất của $\Pi_0$ qua $p$. Mặt phẳng con có $m^2 + m + 1$ điểm, và $m + 1$ điểm trong số đó nằm trên $L$. Nối $p$ với $m^2$ điểm còn lại. Các đường thẳng này không phải là $L$, nên chúng không thuộc $\Pi_0$, và mỗi đường chỉ chứa một điểm của $\Pi_0$. Vậy chúng là $m^2$ đường thẳng khác nhau qua $p$, và không đường nào là $L$. Có $n$ đường thẳng qua $p$ khác $L$, nên $m^2 \le n$.

Cho $m^2 < n$. Khi đó có một đường thẳng $M$ qua $p$ không chứa điểm nào của $\Pi_0$. Mỗi đường thẳng trong $m^2 + m + 1$ đường thẳng của $\Pi_0$ cắt $M$. Giao điểm của đường thẳng đó với $M$ không thuộc $\Pi_0$, nên nó chỉ nằm trên một đường thẳng của $\Pi_0$. Vậy đây là $m^2 + m + 1$ điểm khác nhau của $M$. Đường thẳng $M$ có $n + 1$ điểm, nên $n + 1 \ge m^2 + m + 1$. Tức là $n \ge m^2 + m$.

*Sự tương đương.* Nếu $n \ne m^2$, thì $n > m^2$, và đường thẳng $M$ cho thấy 2 sai. Vậy 2 kéo theo 1. Cho $n = m^2$, và cho $M$ là một đường thẳng của $\Pi$. Một đường thẳng của $\Pi_0$ chứa một điểm của $\Pi_0$, nên ta có thể giả sử $M$ không thuộc $\Pi_0$. Lấy một đường thẳng $L$ bất kỳ của $\Pi_0$ và điểm $p = L \cap M$. Nếu $p$ thuộc $\Pi_0$ thì xong. Nếu không, $m^2$ đường thẳng từ $p$ tới các điểm của $\Pi_0$ nằm ngoài $L$ là toàn bộ $n$ đường thẳng qua $p$ khác $L$. Vậy $M$ là một trong số đó, và nó chứa một điểm của $\Pi_0$. Điều này cho thấy 1 và 2 tương đương. Đối ngẫu của $\Pi_0$ là một mặt phẳng con cấp $m$ của mặt phẳng đối ngẫu, và mặt phẳng này có cấp $n$. Vậy 1 và 3 cũng tương đương.
:::

Với $m = 2$, định lý cho phép $n = 4$ và $n \ge 6$. Với $m = 3$, định lý cho phép $n = 9$ và $n \ge 12$. Vậy một mặt phẳng cấp $8$ không có mặt phẳng con cấp $3$, và một mặt phẳng cấp $5$ không có mặt phẳng con thực sự nào.

::: definition def:plax-baer (Mặt phẳng con Baer) {lean="none: Mathlib không có mặt phẳng con; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Cho $\Pi$ là một mặt phẳng xạ ảnh, hữu hạn hoặc vô hạn. Một **mặt phẳng con Baer** của $\Pi$ là một mặt phẳng con thực sự $\Pi_0$ sao cho mỗi đường thẳng của $\Pi$ chứa một điểm của $\Pi_0$ và mỗi điểm của $\Pi$ nằm trên một đường thẳng của $\Pi_0$.
:::

Theo @thm:plax-bruck, một mặt phẳng con thực sự cấp $m$ của một mặt phẳng có cấp hữu hạn $n$ là một mặt phẳng con Baer khi và chỉ khi $n = m^2$. Các mặt phẳng con Baer là các mặt phẳng con thực sự lớn nhất của các mặt phẳng hữu hạn. Một đường thẳng không thuộc mặt phẳng con Baer chứa đúng một điểm của nó, và một điểm không thuộc nó nằm trên đúng một đường thẳng của nó.

::: example ex:plax-baer-field (Mở rộng bậc hai)
Cho $F$ là một trường con của một trường $K$ sao cho $K$ có chiều $2$ khi xem như một không gian vectơ trên $F$, với cơ sở $1, \theta$. Các điểm của $\mathbf{P}^2(K)$ có tọa độ trong $F$, và các đường thẳng có một phương trình với hệ số trong $F$, tạo thành một mặt phẳng con là một bản sao của $\mathbf{P}^2(F)$. Thật vậy, đường thẳng nối và điểm chung là các tích có hướng (@thm:rpp-join-meet), và chúng có tọa độ trong $F$. Các điểm $[1:0:0]$, $[0:1:0]$, $[0:0:1]$, $[1:1:1]$ là một tứ đỉnh.

Đây là một mặt phẳng con Baer. Điểm $[1 : \theta : 0]$ không thuộc nó, nên mặt phẳng con này là thực sự. Cho một đường thẳng của $\mathbf{P}^2(K)$ có các hệ số $u = s + \theta t$ với $s, t \in F^3$. Hai phương trình $s \cdot x = 0$ và $t \cdot x = 0$ với $x \in F^3$ là hai phương trình tuyến tính với ba ẩn, nên chúng có một nghiệm $x \ne 0$ trong $F^3$. Điểm $[x]$ thuộc $\mathbf{P}^2(F)$ và nằm trên đường thẳng. Cùng lập luận đó, đổi chỗ điểm và đường thẳng, cho thấy mỗi điểm nằm trên một đường thẳng của $\mathbf{P}^2(F)$.

Vậy $\mathbf{P}^2(\mathbb{R})$ là một mặt phẳng con Baer của $\mathbf{P}^2(\mathbb{C})$: mỗi đường thẳng phức có một điểm thực. Và $\mathbf{P}^2(\mathbb{F}_q)$ là một mặt phẳng con Baer của $\mathbf{P}^2(\mathbb{F}_{q^2})$.
:::

::: example ex:plax-order-four (Một mặt phẳng với 21 điểm)
Lấy các điểm $0, 1, \dots, 20$ là các lớp dư modulo $21$, và các đường thẳng
$$ M_i = \{ 3 + i, \ 6 + i, \ 7 + i, \ 12 + i, \ 14 + i \} \pmod{21}, \qquad i = 0, 1, \dots, 20 . $$ {#eq:plax-order-four}
Có $20$ hiệu của hai phần tử khác nhau của $\{3, 6, 7, 12, 14\}$, đó là $1, 2, 3, 4, 5, 6, 7, 8, 9, 11$ và các số đối $20, 19, 18, 17, 16, 15, 14, 13, 12, 10$ của chúng. Vậy mỗi lớp dư khác $0$ xuất hiện đúng một lần. Như trong @ex:plax-small-decks, hai điểm bất kỳ nằm trên đúng một đường thẳng và hai đường thẳng bất kỳ cắt nhau tại đúng một điểm. Theo @prop:plax-meeting, đây là một mặt phẳng xạ ảnh, vì không đường thẳng nào có $20$ điểm. Cấp của nó là $4$.

Modulo $3$, các phần tử $3, 6, 7, 12, 14$ là $0, 0, 1, 0, 2$. Vậy một đường thẳng $M_i$ chứa ba bội của $3$ nếu $i$ là một bội của $3$, và chứa một bội của $3$ nếu không. Bảy bội của $3$, cùng với bảy đường thẳng $M_0, M_3, \dots, M_{18}$, là một không gian tuyến tính với $v = b = 7$. Không đường thẳng nào trong bảy đường thẳng này chứa sáu trong bảy điểm. Vậy theo @thm:plax-de-bruijn-erdos, nó là một mặt phẳng xạ ảnh. Nó là một mặt phẳng con cấp $2$, và nó là một mặt phẳng con Baer vì $4 = 2^2$. @fig:plax-baer cho thấy nó cùng với hai đường thẳng.

Ánh xạ $x \mapsto x + 1$ biến $M_i$ thành $M_{i+1}$, nên nó là một phép cộng tuyến. Nó biến các bội của $3$ thành các lớp dư bằng $1$ modulo $3$, và biến các lớp dư này thành các lớp dư bằng $2$ modulo $3$. Vậy $21$ điểm là hợp rời của ba mặt phẳng con Baer.
:::

::: figure fig:plax-baer {fig=g25-plax-baer width=0.65}
21 điểm của một mặt phẳng cấp 4, với bảy điểm của một mặt phẳng con Baer có màu đen. Ngũ giác nét liền nối năm điểm của đường thẳng $M_0$, đường này chứa ba điểm đen. Ngũ giác nét đứt nối năm điểm của đường thẳng $M_1$, đường này chứa một điểm đen. Mỗi đường thẳng của mặt phẳng thuộc một trong hai loại này.
:::

::: check chk:plax-subplanes
1. @thm:plax-bruck có cho phép một mặt phẳng con cấp $2$ trong một mặt phẳng cấp $9$ không? Còn một mặt phẳng con cấp $4$ thì sao?
2. Một mặt phẳng cấp $m^2$ có một mặt phẳng con Baer cấp $m$. Có bao nhiêu điểm của mặt phẳng nằm trên đúng một đường thẳng của mặt phẳng con?
3. Tìm điểm thực trên đường thẳng $x + i y + (1 + i) z = 0$ của $\mathbf{P}^2(\mathbb{C})$.
:::
