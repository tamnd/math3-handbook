---
title: "Điểm, đường thẳng và một đồ thị"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/02-plax-graph.md
source_hash: "0a02581d"
translator: agent
reviewed_by: ""
---

Bộ bài có hình và lá bài, còn mặt phẳng có điểm và đường thẳng. Ta cần một từ cho cả hai, và một hình vẽ không ưu tiên điểm hơn đường thẳng.

## Các hình học

::: definition def:plax-geometry (Hình học điểm-đường) {lean="none: Mathlib dùng một thể hiện Membership giữa hai kiểu; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Một **hình học điểm-đường** là một bộ ba $(\mathcal{P}, \mathcal{L}, I)$ gồm một tập $\mathcal{P}$ các điểm, một tập $\mathcal{L}$ các đường thẳng rời với $\mathcal{P}$, và một quan hệ $I \subseteq \mathcal{P} \times \mathcal{L}$. Nếu $(P, L) \in I$, thì ta nói rằng $P$ nằm trên $L$, hay $L$ chứa $P$. Đối ngẫu của nó là hình học với các điểm là $\mathcal{L}$, các đường thẳng là $\mathcal{P}$, và cũng quan hệ đó đọc theo chiều ngược lại.

Một đẳng cấu từ một hình học tới một hình học khác gồm một song ánh giữa các điểm và một song ánh giữa các đường thẳng. Nó bảo toàn quan hệ liên thuộc theo cả hai chiều, nên $P$ nằm trên $L$ khi và chỉ khi ảnh của $P$ nằm trên ảnh của $L$. Một đẳng cấu của một hình học với chính nó được gọi là một phép cộng tuyến.
:::

Một đường thẳng không nhất thiết là một tập điểm. Hai đường thẳng khác nhau có thể chứa cùng những điểm, và một đường thẳng có thể không chứa điểm nào. Trong phần lớn các hình học của cuốn sách này, điều đó không xảy ra.

::: definition def:plax-partial-linear (Không gian tuyến tính bộ phận) {lean="none: Mathlib có lớp Configuration.Nondegenerate, lớp này còn đòi hỏi một điểm nằm ngoài mỗi đường thẳng; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Một **không gian tuyến tính bộ phận** là một hình học điểm-đường trong đó mỗi đường thẳng chứa ít nhất hai điểm, và hai điểm khác nhau nằm trên nhiều nhất một đường thẳng chung.
:::

Trong một không gian tuyến tính bộ phận, hai đường thẳng khác nhau có nhiều nhất một điểm chung, vì hai điểm chung sẽ nằm trên hai đường thẳng chung. Một đường thẳng được xác định bởi tập các điểm của nó, nên ta thường xem các đường thẳng là các tập điểm. Khi đó một phép cộng tuyến là một song ánh của tập điểm biến tập các đường thẳng lên chính tập đó. Với một mặt phẳng xạ ảnh, điều này khớp với @def:pmap-collineation. Cho $\alpha$ là một song ánh của tập điểm biến mỗi đường thẳng lên một đường thẳng. Đường thẳng qua $\alpha(P)$ và $\alpha(Q)$ là ảnh của $PQ$, nên mỗi đường thẳng là một ảnh.

Mỗi mặt phẳng xạ ảnh và mỗi mặt phẳng afin là một không gian tuyến tính bộ phận. Lưới cũng vậy: chín điểm $(i, j)$ với $i, j \in \{1, 2, 3\}$, với các đường thẳng là ba hàng và ba cột. Ở đây $(1, 1)$ và $(2, 2)$ không nằm trên đường thẳng chung nào. Các đường tròn và các điểm của $\mathbb{R}^2$ không tạo thành một không gian tuyến tính bộ phận, vì hai điểm nằm trên nhiều đường tròn.

## Đồ thị liên thuộc

Vẽ một chấm cho mỗi điểm và một chấm cho mỗi đường thẳng của một hình học. Nối các chấm của $P$ và $L$ nếu $P$ nằm trên $L$. Không có hai chấm cùng loại nào được nối.

::: definition def:plax-incidence-graph (Đồ thị liên thuộc) {lean="none: liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
**Đồ thị liên thuộc** của một hình học điểm-đường có các đỉnh là các điểm và các đường thẳng. Một cạnh nối một điểm và một đường thẳng nếu điểm nằm trên đường thẳng.

Một đường đi có độ dài $m$ từ $x$ tới $y$ là một dãy đỉnh $x = x_0, x_1, \dots, x_m = y$ trong đó hai đỉnh liên tiếp được nối bởi một cạnh. Đồ thị là liên thông nếu có một đường đi giữa hai đỉnh bất kỳ. Khi đó khoảng cách $d(x, y)$ là độ dài nhỏ nhất của một đường đi từ $x$ tới $y$, và đường kính là khoảng cách lớn nhất, nếu có. Một chu trình có độ dài $m \ge 3$ là một dãy gồm $m$ đỉnh khác nhau $x_1, \dots, x_m$ trong đó hai đỉnh liên tiếp được nối, và $x_m$ và $x_1$ cũng được nối. Chu vi vòng là độ dài nhỏ nhất của một chu trình, và nó là $\infty$ nếu không có chu trình nào.
:::

Trên một đường đi, điểm và đường thẳng xen kẽ nhau. Vậy khoảng cách giữa hai điểm là số chẵn, khoảng cách giữa hai đường thẳng là số chẵn, và khoảng cách giữa một điểm và một đường thẳng là số lẻ. Cũng vì lý do đó, mỗi chu trình có độ dài chẵn. Một chu trình có độ dài $4$ là $P, L, Q, M$ với hai điểm trên hai đường thẳng chung. Vậy một hình học mà các đường thẳng có ít nhất hai điểm là một không gian tuyến tính bộ phận khi và chỉ khi đồ thị liên thuộc của nó không có chu trình độ dài $4$. Một chu trình có độ dài $6$ là một tam giác: ba điểm $P, Q, R$ và ba đường thẳng khác nhau nối chúng theo từng cặp.

::: example ex:plax-heawood (Đồ thị liên thuộc của mặt phẳng Fano)
Lấy các đường thẳng $L_i = \{i, i + 1, i + 3\}$ của @eq:plax-fano-lines. Đồ thị liên thuộc có $7 + 7 = 14$ đỉnh. Mỗi đường thẳng có ba điểm, nên đồ thị có $21$ cạnh, và mỗi đỉnh nằm trên ba cạnh. Bắt đầu tại điểm $0$. Nó nằm trên $L_0$, $L_6$ và $L_4$. Các điểm khác của các đường thẳng này là $1, 3$ trên $L_0$, rồi $6, 2$ trên $L_6$, và $4, 5$ trên $L_4$. Bốn đường thẳng còn lại $L_1, L_2, L_3, L_5$ có khoảng cách $3$ tới $0$. Vậy số đỉnh ở các khoảng cách $0, 1, 2, 3$ là $1 + 3 + 6 + 4 = 14$.

Điểm $i$ nằm trên $L_i$, và $i + 1$ nằm trên $L_i$. Vậy dãy $0, L_0, 1, L_1, 2, \dots, 6, L_6$ là một chu trình qua cả $14$ đỉnh. @fig:plax-heawood vẽ nó thành một đường tròn, và vẽ bảy cạnh từ $L_i$ tới $i + 3$ thành các dây cung. Đồ thị này được gọi là đồ thị Heawood.
:::

::: figure fig:plax-heawood {fig=g25-plax-heawood width=0.6}
Đồ thị liên thuộc của mặt phẳng cấp 2. Các chấm đen là các điểm 0 đến 6, và các chấm trắng là các đường thẳng. Một đường thẳng $L_i$ nằm cạnh các điểm $i$ và $i + 1$ trên đường tròn, và một dây cung nối nó với điểm $i + 3$. Các cạnh đậm cho thấy một chu trình có độ dài 6, là tam giác với các điểm 0, 1, 2. Không có chu trình nào ngắn hơn.
:::

Từ đồ thị này, có thể nhận ra một mặt phẳng nhờ hai số.

::: proposition prop:plax-graph (Đồ thị của một mặt phẳng) {lean="none: thư viện này chưa phát biểu nó"}
Cho một hình học điểm-đường có ít nhất một điểm, với ít nhất ba điểm trên mỗi đường thẳng và ít nhất ba đường thẳng qua mỗi điểm. Nó là một mặt phẳng xạ ảnh khi và chỉ khi đồ thị liên thuộc của nó liên thông, có đường kính $3$ và chu vi vòng $6$.
:::

::: proof
Trước hết, giả sử hình học này là một mặt phẳng xạ ảnh. Hai điểm khác nhau có khoảng cách $2$ theo P1, và hai đường thẳng khác nhau có khoảng cách $2$ theo P2. Cho $P$ là một điểm không nằm trên đường thẳng $L$. Lấy một điểm $Q$ trên $L$. Đường đi $P, PQ, Q, L$ có độ dài $3$. Khoảng cách là số lẻ và khác $1$, nên nó là $3$. Theo P3, có một đường thẳng $L$ và một điểm $P$ không nằm trên $L$. Vậy đồ thị liên thông với đường kính $3$. Theo P1, không có chu trình độ dài $4$. Ba điểm $A, B, C$ không cùng nằm trên một đường thẳng cho chu trình $A, AB, B, BC, C, CA$. Vậy chu vi vòng là $6$.

Ngược lại, cho đồ thị liên thông, có đường kính $3$ và chu vi vòng $6$. Khoảng cách của hai điểm khác nhau là số chẵn và không quá $3$, nên nó là $2$: hai điểm nằm trên một đường thẳng chung. Chúng không nằm trên hai đường thẳng chung, vì không có chu trình độ dài $4$. Đây là P1. Cùng lập luận đó cho hai đường thẳng cho P2. Với P3, lấy một điểm $x$, hai đường thẳng $L \ne M$ qua $x$, hai điểm $A \ne A'$ trên $L$ khác $x$, và hai điểm $B \ne B'$ trên $M$ khác $x$. Chúng tồn tại theo các giả thiết. Các đường thẳng $L$ và $M$ chỉ có chung $x$. Một đường thẳng chứa ba trong các điểm $A, A', B, B'$ thì chứa $A, A'$ hoặc $B, B'$, nên nó là $L$ hoặc $M$. Nhưng $L$ không chứa $B$ cũng không chứa $B'$, và $M$ không chứa $A$ cũng không chứa $A'$. Vậy không đường thẳng nào chứa ba trong bốn điểm.
:::

Mệnh đề nói rằng một mặt phẳng là một đồ thị có đường kính nhỏ và không có chu trình ngắn. Cho một đồ thị liên thông có đường kính $d$ và có một chu trình, và lấy một chu trình ngắn nhất, có độ dài $g$. Hai đỉnh đối nhau trên chu trình này có khoảng cách $\lfloor g/2 \rfloor$, vì một đường đi ngắn hơn giữa chúng sẽ cho một chu trình ngắn hơn. Vậy $\lfloor g/2 \rfloor \le d$, và $g \le 2d$ nếu mỗi chu trình có độ dài chẵn. Vậy đồ thị của một mặt phẳng có chu vi vòng lớn nhất mà đường kính của nó cho phép. Trong Chương 8, các số $3$ và $6$ trở thành $n$ và $2n$. Các hình học với những đồ thị này là các đa giác suy rộng, và một mặt phẳng xạ ảnh là một tam giác suy rộng.

::: pitfall pit:plax-two-sides (Một đối xứng của đồ thị có thể đổi chỗ điểm và đường thẳng)
Trong đồ thị Heawood, cho $\sigma$ biến điểm $i$ thành đường thẳng $L_{-i}$, và biến đường thẳng $L_j$ thành điểm $-j$, modulo $7$. Điểm $i$ nằm trên $L_j$ khi $i - j \in \{0, 1, 3\}$. Điểm $-j$ nằm trên $L_{-i}$ khi $-j + i \in \{0, 1, 3\}$. Hai điều kiện này là một, nên $\sigma$ là một đối xứng của đồ thị. Nó không phải là một phép cộng tuyến. Nó là một đẳng cấu của mặt phẳng với đối ngẫu của nó. Một phép cộng tuyến là một đối xứng của đồ thị biến điểm thành điểm.
:::

::: check chk:plax-graph
1. Trong đồ thị Heawood, tìm mọi đường đi có độ dài $3$ từ điểm $2$ tới đường thẳng $L_0 = \{0, 1, 3\}$.
2. Đường kính và chu vi vòng của đồ thị liên thuộc của lưới có chín điểm và sáu đường thẳng là gì?
3. Tiên đề nào của mặt phẳng xạ ảnh nói rằng hai đỉnh cùng loại không bao giờ có khoảng cách lớn hơn $2$?
:::
