---
title: "Phép đổi tọa độ và các mặt bậc hai"
source: content/G7-algebraic-varieties/02-projective-varieties/06-pvar-quadrics.md
source_hash: "89befd87"
translator: agent
reviewed_by: ""
---

## Nhóm tuyến tính xạ ảnh

Một ma trận khả nghịch $A$ cỡ $n + 1$ đưa các đường thẳng đi qua $0$ đến các đường thẳng đi qua $0$. Vậy nó cho một song ánh $[a] \mapsto [Aa]$ của $\mathbb{P}^n$, mà ta gọi là một *ánh xạ xạ ảnh* hoặc một *phép đổi tọa độ*.

::: lemma lem:pvar-pgl (Các ánh xạ xạ ảnh bằng nhau) {lean="none: Mathlib has the projective linear group as a quotient of GL by the scalars, but not the action of a matrix on Projectivization with this criterion"}
Hai ma trận khả nghịch $A$ và $B$ cho cùng một ánh xạ xạ ảnh của $\mathbb{P}^n$ khi và chỉ khi $B = \lambda A$ với một $\lambda \ne 0$ nào đó trong $k$.
:::

::: proof
Nếu $B = \lambda A$ thì $[Ba] = [Aa]$ với mọi $a$. Ngược lại cho hai ánh xạ bằng nhau. Khi đó $M = A^{-1}B$ giữ cố định mọi điểm, nên mọi vectơ khác không là một vectơ riêng của $M$. Với $u$ và $v$ độc lập cho $Mu = \lambda u$, $Mv = \mu v$ và $M(u + v) = \nu(u + v)$. So sánh các hệ số cho $\lambda = \nu = \mu$. Vậy mọi trị riêng bằng nhau, $M = \lambda I$ và $B = \lambda A$.
:::

Vậy nhóm các ánh xạ xạ ảnh là $\mathrm{PGL}_{n + 1}(k)$, tức là nhóm $\mathrm{GL}_{n + 1}(k)$ chia cho các bội khác không của ma trận đơn vị. Một ánh xạ xạ ảnh $T : [a] \mapsto [Aa]$ đưa tập không điểm của một dạng $F(x)$ đến tập không điểm của $F(A^{-1}x)$, là một dạng có cùng bậc. Vậy $T$ là một đồng phôi, và nó đưa các không gian con tuyến tính đến các không gian con tuyến tính có cùng số chiều. Hai đa tạp là *tương đương xạ ảnh* nếu có một ánh xạ xạ ảnh đưa đa tạp này đến đa tạp kia. Một ánh xạ xạ ảnh có thể chuyển một siêu phẳng bất kỳ đến một siêu phẳng bất kỳ khác, nên siêu phẳng ở vô cực không có vai trò đặc biệt nào ở đây.

::: example ex:pvar-swap (Từ parabol đến hypebol)
Ánh xạ xạ ảnh $[x : y : z] \mapsto [y : z : x]$ đưa đường cong $x^2 = yz$ đến đường cong $z^2 = xy$. Trong mảnh $z = 1$ đường cong thứ nhất là parabol $y = x^2$ và đường thứ hai là hypebol $xy = 1$. Trong các tọa độ afin ánh xạ là $(x, y) \mapsto (y/x, \, 1/x)$. Đường thẳng $x = 0$ đi ra vô cực.
:::

## Các mặt bậc hai theo hạng

Cho $\operatorname{char} k \ne 2$. Một dạng $Q$ bậc $2$ theo $x_0, \dots, x_n$ là $Q(x) = x^{\mathsf T}Mx$ với đúng một ma trận đối xứng $M$: phần tử $m_{ii}$ là hệ số của $x_i^2$, và $m_{ij}$ là một nửa hệ số của $x_ix_j$ (A2, @thm:form-polarization). *Hạng* của $Q$ là hạng của $M$. Một phép đổi tọa độ thay $M$ bằng một [[congruent-matrices|ma trận tương đẳng]] $P^{\mathsf T}MP$, nên nó không làm đổi hạng.

::: theorem thm:pvar-quadrics (Các mặt bậc hai theo hạng) {lean="none: Mathlib has the diagonalization of quadratic forms, but not the normal form x_0^2 + ... + x_(r-1)^2 over an algebraically closed field with the classes of quadrics in P^n"}
Cho $k$ đóng đại số với $\operatorname{char} k \ne 2$. Cho $n \ge 1$, và cho $Q$ là một dạng khác không bậc $2$ trên $\mathbb{P}^n$, có hạng $r$.

1. Có một ma trận khả nghịch $P$ với $Q(Px) = x_0^2 + x_1^2 + \dots + x_{r - 1}^2$.
2. Hai mặt bậc hai $V(Q)$ và $V(Q')$ tương đương xạ ảnh khi và chỉ khi $Q$ và $Q'$ có cùng hạng. Vậy có $n + 1$ lớp mặt bậc hai trong $\mathbb{P}^n$, với $r = 1, \dots, n + 1$.
3. $Q$ là một tích của hai dạng tuyến tính khi và chỉ khi $r \le 2$.
:::

::: proof
1. Ma trận $M$ tương đẳng với một ma trận đường chéo $\operatorname{diag}(d_0, \dots, d_n)$ (A2, @thm:form-orthogonal-basis). Quan hệ tương đẳng giữ nguyên hạng, nên có đúng $r$ trong số các $d_i$ khác $0$, và sau một phép hoán vị các tọa độ, đó là $d_0, \dots, d_{r - 1}$. Trường chứa $c_i$ với $c_i^2 = d_i$. Thay $x_i$ bằng $x_i/c_i$ với $i < r$.
2. Nếu các hạng bằng nhau thì phần 1 cho một ánh xạ xạ ảnh từ mỗi mặt bậc hai đến mặt bậc hai $x_0^2 + \dots + x_{r - 1}^2 = 0$, nên chúng tương đương. Ngược lại cho một ánh xạ xạ ảnh đưa $V(Q)$ đến $V(Q')$. Hãy đổi tọa độ trong $Q'$, điều này giữ nguyên hạng của nó, và giả sử $V(Q) = V(Q')$. Theo @thm:pvar-nullstellensatz, $\operatorname{rad}(Q) = \operatorname{rad}(Q')$, vì $V(Q) \ne \emptyset$ theo @prop:pvar-line-hypersurface. Nếu $Q$ không có nhân tử lặp thì $\operatorname{rad}(Q) = (Q)$, nên $Q$ là ước của $Q'$. Cả hai có bậc $2$, nên $Q' = cQ$ và các hạng bằng nhau. Điều tương tự đúng nếu $Q'$ không có nhân tử lặp. Nếu cả hai có nhân tử lặp thì mỗi dạng là một hằng số nhân với bình phương của một dạng tuyến tính, và cả hai có hạng $1$.
3. Nếu $r \le 2$ thì theo phần 1 ta có thể lấy $Q = x_0^2$ hoặc $Q = x_0^2 + x_1^2 = (x_0 + ix_1)(x_0 - ix_1)$ với $i^2 = -1$. Ngược lại cho $Q = \ell m$ với các dạng tuyến tính $\ell$ và $m$. Chọn các tọa độ trong đó $\ell$ là $y_0$ và $m$ là $cy_0$ hoặc $y_1$. Ma trận của $Q$ trong các tọa độ này bằng $0$ ngoài khối cỡ $2$ ở góc trên bên trái, nên $r \le 2$.
:::

Hạt nhân của $M$ có một ý nghĩa hình học. Trong các tọa độ của phần 1 nó là không gian $x_0 = \dots = x_{r - 1} = 0$, và không gian con tuyến tính $\mathbb{P}(\ker M)$ có số chiều $n - r$ là *đỉnh* của mặt bậc hai. Với $n \ge 2$ một mặt bậc hai có hạng $r \le n$ là một mặt nón: nó là hợp của các đường thẳng nối các điểm của nó với một điểm $v$ của đỉnh. Thật vậy $Q(sa + tv) = s^2Q(a)$ khi $Mv = 0$. @fig:pvar-ranks cho thấy bốn trường hợp trong $\mathbb{P}^3$.

::: figure fig:pvar-ranks {fig=g7-pvar-ranks width=0.98}
Các mặt bậc hai trong $\mathbb{P}^3$ theo hạng, trong một mảnh afin. (a) Hạng $4$, mặt $x^2 + y^2 - z^2 = 1$ với hai họ đường thẳng. (b) Hạng $3$, một mặt nón có một đỉnh. (c) Hạng $2$, hai mặt phẳng. (d) Hạng $1$, một mặt phẳng được đếm hai lần. Các hình chỉ cho thấy các điểm thực.
:::

Trên $\mathbb{R}$ có nhiều lớp hơn: $x_0^2 + x_1^2 - x_2^2$ và $x_0^2 + x_1^2 + x_2^2$ có cùng hạng, và chỉ dạng thứ nhất có một không điểm thực. Với các đường conic trên $k$ có ba lớp: một đường conic hạng $3$, một cặp đường thẳng, và một đường thẳng kép.

::: example ex:pvar-rank-example (Tìm hạng)
Cho $Q = x^2 + 2xy + 4yz - 4z^2$. Bổ sung thành bình phương: $Q = (x + y)^2 - y^2 + 4yz - 4z^2 = (x + y)^2 - (y - 2z)^2$. Vậy hạng là $2$, và $Q = (x + 2y - 2z)(x + 2z)$. Đường conic là một cặp đường thẳng, gặp nhau tại đỉnh $[-2 : 2 : 1]$.
:::

## Đường conic hạng 3

Theo @thm:pvar-quadrics mọi đường conic hạng $3$ tương đương xạ ảnh với nhau khi $\operatorname{char} k \ne 2$. Điều này trả lời câu hỏi của Mục 1. Các bao đóng của một elip, một parabol và một hypebol trên $\mathbb{C}$ là một đường cong, nhìn trong ba mảnh. Một phương trình tốt cho nó là $xz = y^2$, vì phương trình này đi kèm một danh sách mọi điểm của nó.

::: proposition prop:pvar-conic-line (Đường conic như một đường thẳng) {lean="none: the bijection from P^1 to the conic xz = y^2 is a computation with representatives in Projectivization that Mathlib does not give as a short proof"}
Ánh xạ $[s : t] \mapsto [s^2 : st : t^2]$ là một song ánh từ $\mathbb{P}^1$ đến đường conic $V(xz - y^2)$ trong $\mathbb{P}^2$. Điều này đúng trên mọi trường.
:::

::: proof
Ánh xạ được xác định tốt: nếu ta nhân $s$ và $t$ với $\lambda$ thì ba tọa độ nhận thừa số $\lambda^2$, và chúng không cùng bằng $0$. Ảnh nằm trên đường conic. Cho $[a : b : c]$ thỏa mãn $ac = b^2$. Nếu $a \ne 0$ thì ta có thể lấy $a = 1$, nên $c = b^2$ và điểm này là ảnh của $[1 : b]$. Nó không là ảnh của điểm nào khác, vì $s \ne 0$ và $t/s = b$ được xác định. Nếu $a = 0$ thì $b = 0$, và điểm này là $[0 : 0 : 1]$, chỉ là ảnh của $[0 : 1]$.
:::

Với $s = 1$ đây là ánh xạ $t \mapsto [1 : t : t^2]$ từ $\mathbb{A}^1$ đến đường conic. Nó bỏ sót một điểm của đường conic, là ảnh của $t = \infty$. Chương 3 chứng tỏ rằng đường conic và $\mathbb{P}^1$ là các đa tạp đẳng cấu.

::: pitfall pit:pvar-char-two (Đặc số 2)
Trong đặc số $2$ nói chung một dạng bậc $2$ không được cho bởi một ma trận đối xứng, vì ta không thể lấy một nửa của một hệ số. Một dạng chéo $\sum_i d_ix_i^2$ ở đó là bình phương của dạng tuyến tính $\sum_i c_ix_i$ với $c_i^2 = d_i$. Vậy $x^2 + yz$, vốn không là một bình phương, không có dạng chéo nào. @exr:pvar-char-two cho thấy một tính chất của đường conic này mà không có đường conic hạng $3$ nào có trong một đặc số khác.
:::

::: check chk:pvar-quadrics
1. Hạng của $x_0x_1 + x_2x_3$ là bao nhiêu, và hạng của $x_0x_1$ là bao nhiêu?
2. Những ma trận nào cho ánh xạ đồng nhất của $\mathbb{P}^n$?
3. Một mặt bậc hai trong $\mathbb{P}^3$ có hạng $3$: đỉnh của nó là gì?
:::
