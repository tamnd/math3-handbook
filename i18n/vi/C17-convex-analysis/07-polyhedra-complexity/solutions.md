---
title: "Lời giải"
source: content/C17-convex-analysis/07-polyhedra-complexity/solutions.md
source_hash: "3b79d1da"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lpcx-opening
1. Hai đỉnh khác nhau ở các tọa độ $1$ và $2$, nên khoảng cách giữa chúng là $2$.
2. Một đỉnh cách $0$ một khoảng $k$ có đúng $k$ phần tử bằng $1$, nên có $\binom{d}{k}$ đỉnh như vậy.
3. Hình vuông có $n - d = 4 - 2 = 2$. Hành trình $0, e_1, \mathbf{1}, e_2$ đi qua mỗi đỉnh một lần và có $3$ cạnh. Vậy khoảng cách có thể nhỏ hơn độ dài của một hành trình dài.
:::

::: answer chk:lpcx-faces
1. Đánh số các hàng từ $1$ đến $4$. Hình vuông có $I = \emptyset$. Các cạnh $x_1 = 0$, $x_2 = 0$, $x_1 = 1$, $x_2 = 1$ có $\{ 1 \}$, $\{ 2 \}$, $\{ 3 \}$, $\{ 4 \}$. Các đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$ có $\{ 1, 2 \}$, $\{ 2, 3 \}$, $\{ 1, 4 \}$, $\{ 3, 4 \}$.
2. Giá trị nhỏ nhất của $c^{\mathsf T} x$ trên $P$ chỉ đạt được khi $c_2 = 0$ và $c_1 \ge 0$. Với $c = 0$, mặt là $P$, và với $c = (t, 0)$, $t > 0$, mặt là đường thẳng $x_1 = 0$. Cùng với mặt rỗng, đó là mọi mặt. $P$ không có đỉnh nào, vì nó chứa các đường thẳng.
3. Vectơ $p = (2 - 3t, t, 1 + 2t)$ bằng $(2, 0, 1)$ với $t = 0$ và bằng $(0, \frac23, \frac73)$ với $t = \frac23$, hai đầu mút của đoạn thẳng các giá tối ưu.
:::

::: answer chk:lpcx-hoffman
1. Các hàng riêng lẻ cho $\sigma_{\min} = 1$ và $\sqrt 2$. Với cả hai hàng, $M M^{\mathsf T} = \bigl[\begin{smallmatrix} 1 & 1 \\ 1 & 2 \end{smallmatrix}\bigr]$ có giá trị riêng nhỏ nhất $(3 - \sqrt 5)/2$, nên $\sigma_{\min} = (\sqrt 5 - 1)/2$. Vậy $H(A) = 2/(\sqrt 5 - 1) = (1 + \sqrt 5)/2 \approx 1.618$.
2. Điểm gần nhất của $P$ là $0$, nên $d(x, P) = 5$. Ngoài ra $(A x - b)_+ = (3, 4)$ có chuẩn $5$. Ở đây $H(A) = 1$, và dấu bằng xảy ra trong cận.
3. $H(A)$ là một giá trị lớn nhất trên mọi tập $J$ gồm các hàng độc lập. Với mỗi $b$, chứng minh dùng một tập $J$ như vậy, và giá trị lớn nhất bao gồm mọi tập đó.
:::

::: answer chk:lpcx-bits
1. $\operatorname{size}(-3/4) = 1 + \lceil \log_2 4 \rceil + \lceil \log_2 5 \rceil = 1 + 2 + 3 = 6$, và $\operatorname{size}(8) = 1 + \lceil \log_2 9 \rceil + \lceil \log_2 2 \rceil = 1 + 4 + 1 = 6$.
2. Các phần tử $2$, $3$ và $5$ có độ dài $4$, $4$ và $5$. Vậy $\operatorname{size}(A) = 2 + 8 = 10$, $\operatorname{size}(b) = 1 + 5 = 6$ và $L = 16$. Khi đó $L_0 = 3 + 3 + 4 = 10 = L - 2 m (n + 1)$, và $\sigma_1 = 10$, vì chỉ có một hàng.
3. Tập các $u \ge 0$ với $A'^{\mathsf T} u = 0$ là một nón. Nếu $b'^{\mathsf T} u < 0$, thì $u / (-b'^{\mathsf T} u)$ nằm trong nón và có $b'^{\mathsf T} u = -1$.
:::

::: answer chk:lpcx-ellipsoid
1. $E = E(1, 4)$, nên $z = 1$ và $Q = 4$. Khi đó $b = 4/\sqrt 4 = 2$, $z' = 1 - 1 = 0$ và $Q' = 1$. Vậy $E' = [-1, 1]$, chính là nửa $\{ x \in E : x \le 1 \}$.
2. Với $n = 2$, tỉ số là $\frac23 \sqrt{4/3} \approx 0.770$, nhỏ hơn $e^{-1/6} \approx 0.846$. Với $n = 3$, tỉ số là $\frac34 \cdot \frac98 = \frac{27}{32} \approx 0.844$, nhỏ hơn $e^{-1/8} \approx 0.882$.
3. Đường thẳng có thể tích $0$. Trong chứng minh, phương pháp phải dừng vì tập nằm trong mọi ellipsoid có thể tích dương, còn thể tích của các ellipsoid dần tới $0$. Không có $\varepsilon$ thì không hình cầu nào nằm trong tập nghiệm, nên lập luận này không cho cận nào cho số bước.
:::

::: answer chk:lpcx-diameter
1. Lấy $0 \le x_1 \le 3$, $x_2 \ge 0$, $x_2 \ge 2 - 2 x_1$ và $x_2 \ge 2 x_1 - 4$. Các đỉnh $(0, 2)$, $(1, 0)$, $(2, 0)$, $(3, 2)$ tạo thành một đường đi, và hai đầu mút cách nhau một khoảng $3 = n - 2$.
2. Trong một đa giác, $R_k(u)$ có $2 + 2k$ cạnh chừng nào các cạnh này chưa gặp nhau. Vậy $\lvert R_2(u) \rvert = 6 \le 7$ và $\lvert R_3(u) \rvert = 8 > 7$, và $k_u = 2$.
3. Hai đỉnh bất kỳ đều kề nhau, nên $\delta(P) = 1$. Ngoài ra $\dim P = d$, và $P$ có $n = d + 1$ mặt tối đa, nên $n - d = 1$. Cả hai cận của @prop:lpcx-zero-one đều đúng, và cận thứ hai đạt dấu bằng.
:::

::: answer chk:lpcx-spindles
1. Không. Với một đa diện con thoi, mỗi cạnh trong $6$ cạnh chứa $u$ hoặc $v$. Nhưng nhiều nhất $4$ cạnh chứa $u$ hoặc $v$, vì mỗi đỉnh nằm trong hai cạnh.
2. Đúng $4$ cặp $u$, $\mathbf{1} - u$. Mỗi mặt tối đa $x_j = 0$ hoặc $x_j = 1$ chứa một đỉnh trong cặp. Nếu $u$ và $w$ trùng nhau ở một tọa độ $j$, thì mặt tối đa $x_j = u_j$ chứa cả hai.
3. Cả bốn hàng. Hệ thức tuyến tính duy nhất của $a_1, \dots, a_4$ là một bội của $a_1 + a_2 - a_3 - a_4 = 0$, không có hệ số nào bằng không. Vậy mỗi ba hàng trong số đó là độc lập, và $I_u \setminus \{ g \}$ có hạng $3$ với mỗi $g$.
:::

::: answer chk:lpcx-strongly-polynomial
1. Phương pháp cần $k - 1 = 9$ nhát cắt.
2. Có. Ma trận của một bài toán vận tải có các phần tử $0$ và $\pm 1$, nên $\operatorname{size}(A) \le 4 m n$, như trong @ex:lpcx-network. Số phép toán không phụ thuộc vào lượng cung và các chi phí.
3. Mỗi phép xoay đi dọc theo một cạnh, nên một quy tắc xoay cần ít nhất $\delta(u, w)$ phép xoay để đi từ $u$ đến một đỉnh tối ưu $w$. Các thuật toán khác, như các phương pháp điểm trong, không đi trên các cạnh, nên đường kính không chặn số bước của chúng.
:::

## Bài tập

::: solution exr:lpcx-triangle-faces
1. Các mặt là tập rỗng, $T$, ba cạnh và ba đỉnh. Mặt $T$ đến từ $c = 0$ và có $I = \emptyset$. Cạnh trên $x_1 = 0$ đến từ $c = (1, 0)$, cạnh trên $x_2 = 0$ từ $(0, 1)$, và cạnh trên $x_1 + x_2 = 1$ từ $(-1, -1)$; chúng có $I = \{ 1 \}$, $\{ 2 \}$, $\{ 3 \}$. Đỉnh $0$ đến từ $(1, 1)$ và có $\{ 1, 2 \}$. Đỉnh $e_1$ đến từ $(-1, 1)$, với các giá trị $0, -1, 1$ tại $0, e_1, e_2$, và có $\{ 2, 3 \}$. Đỉnh $e_2$ đến từ $(1, -1)$ và có $\{ 1, 3 \}$.
2. $T$ có $\dim 2 = 2 - 0$. Mỗi cạnh có một hàng chặt, nên $\dim 1 = 2 - 1$. Mỗi đỉnh có hai hàng chặt độc lập, nên $\dim 0 = 2 - 2$.
3. Một hàm tuyến tính trên $T$ đạt giá trị nhỏ nhất tại một đỉnh, với các giá trị $0$, $c_1$, $c_2$ tại $0$, $e_1$, $e_2$. Nếu $0$ là điểm cực tiểu duy nhất, thì $c_1 > 0$ và $c_2 > 0$. Ngược lại, khi đó $c^{\mathsf T} x > 0$ với mỗi $x \in T \setminus \{ 0 \}$, vì $x \ge 0$ và $x \ne 0$.
:::

::: solution exr:lpcx-partition
1. Trên tập này, $x_1 \le 3$. Các điểm có $x_1 = 3$ thỏa mãn $x_2 \le 1$ theo hai hàng đầu. Vậy các điểm tối ưu là $(3, x_2)$ với $0 \le x_2 \le 1$. Bài toán đối ngẫu tìm $p \ge 0$ với $p_1 + p_2 + p_3 \ge 1$ và $p_1 + 3 p_2 \ge 0$ làm cực tiểu $4 p_1 + 6 p_2 + 3 p_3$. Điểm $p = (0, 0, 1)$ có giá trị $3$, nên nó tối ưu. Điều kiện bù đúng với mỗi cặp tối ưu (@prop:lpsx-complementary-slackness). Với $x = (3, \frac12)$ và $w = (\frac12, \frac32, 0)$, điều kiện này cho $p_1 = p_2 = 0$, và khi đó giá trị $3$ cho $p_3 = 1$. Vậy $p = (0, 0, 1)$ là giá tối ưu duy nhất.
2. Điểm $(3, \frac12)$ có $x_1, x_2, w_1, w_2 > 0$. Mỗi điểm tối ưu có $w_3 = 0$, và $p_3 = 1 > 0$. Vậy $B = \{ x_1, x_2, w_1, w_2 \}$ và $N = \{ w_3 \}$.
3. Cặp $x = (3, \frac12)$, $p = (0, 0, 1)$ là cặp bù chặt. Cặp $x = (3, 0)$, $p = (0, 0, 1)$ thì không: $x_2 = 0$, và hàng đối ngẫu của $x_2$ có phần bù $p_1 + 3 p_2 - 0 = 0$.
:::

::: solution exr:lpcx-size
1. Các độ dài là $\operatorname{size}(1) = 3$, $\operatorname{size}(-2) = 4$, $\operatorname{size}(\frac12) = 1 + 1 + 2 = 4$, $\operatorname{size}(3) = 4$ và $\operatorname{size}(0) = 1 + 0 + 1 = 2$. Vậy $\operatorname{size}(A) = 4 + 3 + 4 + 4 + 3 = 18$, $\operatorname{size}(b) = 2 + 4 + 2 = 8$ và $L = 26$. Khi đó $L_0 = L - 2 m (n + 1) = 26 - 12 = 14$.
2. Nhân hàng thứ hai với $2$ để được $x_1 + 2 x_2 \le 0$. Định thức của ma trận nguyên là $4$, và quy tắc Cramer cho đỉnh $(6, -3)/4 = (\frac32, -\frac34)$. Vậy $\alpha = (6, -3)$ và $\beta = 4$, nhỏ hơn rất nhiều so với $2^{14}$, và $2^{-14} < \frac34 < \frac32 < 2^{14}$.
:::

::: solution exr:lpcx-polygon
1. Mỗi cạnh là một mặt tối đa và là một đoạn thẳng, nên nó có hai đỉnh. Mỗi đỉnh $v$ nằm trong ít nhất hai cạnh, vì các hàng chặt tại nó có hạng $2$ và mỗi hàng là một cạnh. Các cạnh khác nhau tại $v$ có các đầu kia khác nhau. Vậy $v$ có ít nhất hai đỉnh kề. Giả sử $v$ có ba đỉnh kề $w_1, w_2, w_3$, và đặt $r_k = w_k - v$. Không $r_k$ nào là bội dương của một $r_k$ khác, vì hai cạnh có chung một đoạn thẳng thì bằng nhau. Nếu có hai vectơ ngược hướng nhau, thì $v$ nằm bên trong một đoạn thẳng trong $P$. Nếu chúng không nằm trong nửa mặt phẳng đóng nào qua $0$, thì $v$ nằm bên trong một hình tròn trong $P$. Trong cả hai trường hợp, $v$ không phải là một đỉnh. Trong trường hợp còn lại, sau khi đổi tên, $r_3 = \alpha r_1 + \beta r_2$ với $\alpha, \beta > 0$. Với $\varepsilon > 0$ nhỏ, điểm $v + \varepsilon r_3$ là trung điểm của $v + 2 \varepsilon \alpha r_1$ và $v + 2 \varepsilon \beta r_2$, hai điểm nằm trong $P$. Cạnh $[v, w_3]$ là tập các điểm cực tiểu của một $c$ nào đó, nên cả hai điểm đều làm cực tiểu $c$. Nhưng $v + 2 \varepsilon \alpha r_1$ không nằm trên đường thẳng qua $v$ và $w_3$. Đây là một mâu thuẫn, nên mỗi đỉnh có đúng hai đỉnh kề. Đồ thị liên thông theo @lem:lpcx-connected, nên nó là một chu trình, và nó có $n$ cạnh, nên nó có $n$ nút. Trên một chu trình có $n$ nút, hai nút cách nhau $k$ bước dọc theo chu trình có khoảng cách $\min(k, n - k)$, và giá trị lớn nhất là $\lfloor n/2 \rfloor$.
2. $\lfloor n/2 \rfloor = n - 2$ chỉ đúng với $n = 3$ và $n = 4$, vì $\lfloor n/2 \rfloor < n - 2$ với $n \ge 5$. Vậy các đa giác bị chặn có $n \ge 5$ cạnh không đạt $\Delta(2, n) = n - 2$; đa giác không bị chặn của @chk:lpcx-diameter thì đạt.
:::

::: solution exr:lpcx-product
1. Trên $P \times Q$, $c^{\mathsf T} x + d^{\mathsf T} y$ nhỏ nhất khi và chỉ khi $x$ làm cực tiểu $c^{\mathsf T} x$ trên $P$ và $y$ làm cực tiểu $d^{\mathsf T} y$ trên $Q$. Cả hai giá trị nhỏ nhất đều đạt được trên các đa diện lồi. Vậy mặt của $(c, d)$ là $F \times G$, trong đó $F$ là mặt của $c$ và $G$ là mặt của $d$, và mỗi tích như vậy đều xuất hiện. Bao afin của $F \times G$ là tích của các bao afin, nên các số chiều cộng lại.
2. Một đỉnh là một mặt số chiều $0$, nên nó là $\{ u \} \times \{ v \}$ với các đỉnh $u$ và $v$. Một cạnh có số chiều $1$, nên nó là $\{ u \} \times E$ với một cạnh $E$ của $Q$, hoặc $E \times \{ v \}$ với một cạnh $E$ của $P$.
3. Mỗi cạnh của $G(P \times Q)$ thay đổi một trong hai thành phần dọc theo một cạnh. Vậy một hành trình từ $(u, v)$ đến $(u', v')$ có ít nhất $\delta(u, u') + \delta(v, v')$ cạnh. Một hành trình ngắn nhất trong $P$ tiếp theo là một hành trình ngắn nhất trong $Q$ đạt giá trị này. Lấy các giá trị lớn nhất, ta được $\delta(P \times Q) = \delta(P) + \delta(Q)$. Một mặt tối đa $F \times G$ có số chiều $p + q - 1$, nên $F$ là một mặt tối đa của $P$ và $G = Q$, hoặc $F = P$ và $G$ là một mặt tối đa của $Q$. Vậy có $n_P + n_Q$ mặt tối đa. Khi đó $n - d$ cộng lại, và $\delta$ cũng vậy: khối lập phương $[0, 1]^d$ là tích của $d$ đoạn thẳng, mỗi đoạn có $\delta = n - d = 1$.
:::

::: solution exr:lpcx-hoffman-box
1. Các hàng $e_i$ và $-e_i$ phụ thuộc tuyến tính. Vậy một tập độc lập $J$ chứa nhiều nhất một trong hai hàng đó với mỗi $i$, và các hàng của $A_J$ là các vectơ trực chuẩn khác nhau. Khi đó $\lVert A_J^{\mathsf T} \mu \rVert = \lVert \mu \rVert$, nên $\sigma_{\min}(A_J) = 1$ với mỗi $J$, và $H(A) = 1$.
2. Điểm của $P$ gần $x$ nhất là điểm có các phần tử $\min(\max(x_i, l_i), u_i)$, vì bài toán tách thành $n$ bài toán một biến. Khoảng cách từ nó tới $x$ là căn bậc hai của $\sum_i ((x_i - u_i)_+^2 + (l_i - x_i)_+^2) = \lVert (A x - b)_+ \rVert^2$.
:::

::: solution exr:lpcx-farkas-infeasible
1. Nếu $c = A^{\mathsf T} y_0$ với $y_0 \ge 0$, lấy $y_1 \ge 0$ với $A^{\mathsf T} y_1 = 0$ và $b^{\mathsf T} y_1 < 0$ từ @cor:cvxs-farkas-inequalities. Khi đó $y = y_0 + t y_1$ có $y \ge 0$, $A^{\mathsf T} y = c$ và $b^{\mathsf T} y \le \delta$ với $t$ lớn. Chiều ngược lại là hiển nhiên. Vậy sự tương đương đúng với $c$ nằm trong nón của các hàng, và không đúng với các $c$ khác.
2. Lấy các hàng $x_1 \le -1$, $-x_1 \le 0$, $x_2 \le 0$ và $-x_2 \le 0$. Hai hàng đầu loại trừ nhau. Các hàng của $A$ là $\pm e_1$ và $\pm e_2$, và nón của chúng là $\mathbb{R}^2$.
:::

::: solution exr:lpcx-strict-pair
1. Hàm mục tiêu là $-(x_1 + x_2) \ge -1$ trên tập chấp nhận được, với dấu bằng khi $w = 0$. Vậy các đỉnh tối ưu là $(1, 0, 0)$ và $(0, 1, 0)$, và giá trị là $-1$. Bài toán đối ngẫu là $\max y$ với $y \le -1$, $y \le -1$ và $y \le 0$. Vậy $y = -1$ là điểm tối ưu duy nhất của nó, và $s = c - A^{\mathsf T} y = (0, 0, 1)$.
2. Tại $(1, 0, 0)$ ta có $x_2 = 0$ và $s_2 = 0$, và tại $(0, 1, 0)$ ta có $x_1 = s_1 = 0$. Vì $y$ là duy nhất, không đỉnh nào thuộc một cặp bù chặt. Trung điểm $(\frac12, \frac12, 0)$ với $s = (0, 0, 1)$ có $x + s > 0$.
3. Theo @thm:lpcx-goldman-tucker, lấy một cặp bù chặt $x^*$, $y^*$. Với $j \in N$, có một $y$ tối ưu với $s_j > 0$, nên điều kiện bù cho $x_j = 0$ với mỗi $x$ tối ưu. Vậy $x^*_j = 0$ và $s^*_j > 0$ với $j \in N$. Bây giờ cho $x$ tối ưu với $x_j > 0$ với $j \in B$. Khi đó $x + s^* > 0$, nên $x$, $y^*$ là cặp bù chặt. Ngược lại, cho $x$, $y$ là cặp bù chặt. Với $j \in B$, có một $x'$ tối ưu với $x'_j > 0$, nên $s_j = 0$, và suy ra $x_j > 0$.
:::

::: solution exr:lpcx-small-delta
1. Theo @thm:lpcx-diameter, $\Delta(2, n) = n - 2$, tức là $0, 1, 2, 3, 4$ với $n = 2, \dots, 6$. Tập đa diện của @chk:lpcx-diameter đạt $3$ với $n = 5$.
2. Phần (1) của @lem:lpcx-recursion cho $\Delta(3, 4) \le \Delta(2, 3) = 1$ và $\Delta(3, 5) \le \Delta(2, 4) = 2$. Một tứ diện có $4$ mặt tối đa và hai đỉnh kề nhau, nên $\Delta(3, 4) = 1$. Lăng trụ là tích của một tam giác và một đoạn thẳng có $5$ mặt tối đa, và theo @exr:lpcx-product, đường kính của nó là $1 + 1 = 2$. Vậy $\Delta(3, 5) = 2$.
3. Khối lập phương $[0, 1]^3$ có $6$ mặt tối đa và đường kính $3$. @thm:lpcx-diameter cho $\Delta(3, 6) \le 3^{\log_2 3} \approx 5.70$, và một đường kính là một số nguyên.
:::

::: solution exr:lpcx-half-ball
1. Ở đây $z = 0$, $Q = I$ và $b = -e_1$. Vậy $z' = e_1/(n + 1)$ và $Q' = \frac{n^2}{n^2 - 1} (I - \frac{2}{n + 1} e_1 e_1^{\mathsf T})$. Vectơ $e_1$ là một vectơ riêng với giá trị riêng $\frac{n^2}{n^2 - 1} \cdot \frac{n - 1}{n + 1} = \frac{n^2}{(n + 1)^2}$, và các $e_i$ khác có $\frac{n^2}{n^2 - 1}$. Vậy các bán trục là $\frac{n}{n + 1}$ theo $e_1$ và $\frac{n}{\sqrt{n^2 - 1}}$ theo các hướng khác. Theo bổ đề, $E'$ chứa $B^+$.
2. Cho các bán trục là $a$ theo $e_1$ và $a_2, \dots, a_n$. Điểm $e_1$ trên biên cho $(1 - z)^2 / a^2 = 1$, nên $a = 1 - z$. Các điểm $(0, y)$ với $\lVert y \rVert = 1$ cho $z^2/a^2 + \sum_i y_i^2 / a_i^2 = 1$ với mọi $y$ như vậy. Vậy mọi $a_i$ bằng cùng một số $\beta$ với $\beta^2 = 1/(1 - z^2/(1 - z)^2) = (1 - z)^2/(1 - 2z)$. Thể tích là $\omega_n a \beta^{n - 1} = \omega_n (1 - z)^n (1 - 2z)^{-(n - 1)/2}$.
3. Đặt $g(z) = n \ln(1 - z) - \frac{n - 1}{2} \ln(1 - 2z)$. Khi đó
$$ g'(z) = -\frac{n}{1 - z} + \frac{n - 1}{1 - 2z} = \frac{(n + 1) z - 1}{(1 - z)(1 - 2z)} , $$
và đạo hàm này âm khi $z < 1/(n + 1)$ và dương sau đó. Vậy thể tích nhỏ nhất tại $z = 1/(n + 1)$. Tại đó $a = \frac{n}{n + 1}$ và $\beta^2 = \frac{n^2}{(n + 1)^2} \cdot \frac{n + 1}{n - 1} = \frac{n^2}{n^2 - 1}$, như trong phần (1).
:::

::: solution exr:lpcx-random-walks
1. Phép thử `TestRandomPolytopes` dựng các hệ với hạt giống của phép thử. Thêm một dòng `t.Logf` để in các số. $20$ đa diện lồi có từ $14$ đến $22$ đỉnh và từ $9$ đến $13$ mặt tối đa, vì một số trong $20$ hàng là thừa.
2. Các đường kính nhỏ hơn nhiều so với $n - 3$:

| $n$ | số đa diện lồi | đường kính | $n - 3$ |
| --- | --- | --- | --- |
| $9$ | $2$ | $4, 4$ | $6$ |
| $10$ | $3$ | $4, 4, 5$ | $7$ |
| $11$ | $9$ | $4$ hai lần, $5$ bảy lần | $8$ |
| $12$ | $5$ | đều là $5$ | $9$ |
| $13$ | $1$ | $5$ | $10$ |

Điều này khớp với định lý của Klee rằng cận Hirsch đúng khi số chiều bằng $3$ [@santos2012, Section 1].

3. `Distances` là một phép tìm kiếm theo chiều rộng. Nó lấy mỗi nút ra khỏi một hàng đợi một lần và xem các đỉnh kề của nút đó một lần, nên chi phí là $O(V + E)$. `Diameter` chạy nó từ mỗi nút, nên chi phí là $O(V (V + E))$.
:::

::: solution exr:lpcx-transportation
1. Các phương trình cho $x_{2 j} = 1 - x_{1 j}$, và khi đó tổng hàng thứ hai là $n - k$ khi tổng hàng thứ nhất là $k$. Các điều kiện $x_{1 j} \ge 0$ và $x_{2 j} \ge 0$ nói rằng $0 \le y_j \le 1$. Vậy ánh xạ là một song ánh lên $S$ với ánh xạ ngược afin $y \mapsto (y, \mathbf{1} - y)$, và nó giữ nguyên các mặt và đồ thị.
2. Viết $S$ bằng các hàng $-y_j \le 0$, $y_j \le 1$, và $\sum_j y_j \le k$ và $-\sum_j y_j \le -k$. Nếu $y \in S$ có hai phần tử trong $(0, 1)$, chẳng hạn $y_i$ và $y_l$, thì các hàng chặt triệt tiêu trên $e_i - e_l$, nên chúng có hạng nhiều nhất là $n - 1$ và $y$ không phải là đỉnh. Nếu $y$ có đúng một phần tử như vậy, thì $\sum_j y_j$ không phải là số nguyên, trái với $\sum_j y_j = k$. Vậy mỗi đỉnh là một vectơ $0/1$ có $k$ phần tử bằng $1$. Ngược lại, tại $y_U$ các hàng $y_j \le 1$ với $j \in U$ và $-y_j \le 0$ với $j \notin U$ là chặt, và chúng có hạng $n$.
3. Tại $y_U$ và $y_{U'}$, các hàng chặt chung là $y_j \le 1$ với $j \in U \cap U'$, $-y_j \le 0$ với $j \notin U \cup U'$, và hai hàng của tổng. Cho $r = \lvert U \setminus U' \rvert = \lvert U' \setminus U \rvert \ge 1$. Các hàng đơn vị bỏ sót $2r$ tọa độ của $U \triangle U'$, và hàng tổng thêm $1$ vào hạng. Vậy hạng là $n - 2r + 1$, và theo @prop:lpcx-faces, hạng này bằng $n - 1$ khi và chỉ khi $r = 1$.
4. Mỗi cạnh đổi một phần tử của $U$ lấy một phần tử ở ngoài, nên nó thay đổi $\lvert U \setminus U' \rvert$ nhiều nhất $1$. Vậy $\delta(y_U, y_{U'}) \ge r$. Ở mỗi bước, đổi một phần tử của $U \setminus U'$ lấy một phần tử của $U' \setminus U$, ta đến $U'$ sau $r$ bước. Giá trị $r$ lớn nhất là $\min(k, n - k)$, nên $\delta(T) = \min(k, n - k)$.
:::

::: solution exr:lpcx-hoffman-rate
1. Khai triển $\lVert x_{k + 1} - p \rVert^2 = \lVert x_k - p \rVert^2 - 2 r a_i^{\mathsf T} (x_k - p) + r^2$. Vì $a_i^{\mathsf T} p \le b_i$, ta có $a_i^{\mathsf T} (x_k - p) \ge a_i^{\mathsf T} x_k - b_i = r$. Vậy vế phải không vượt quá $\lVert x_k - p \rVert^2 - r^2$.
2. Lấy $p$ là điểm của $P$ gần $x_k$ nhất (@thm:cvxs-projection). Khi đó phần (1) cho $d(x_{k + 1}, P)^2 \le d(x_k, P)^2 - r^2$. Mỗi phần tử của $(A x_k - b)_+$ không vượt quá $r$, nên @thm:lpcx-hoffman cho $d(x_k, P)^2 \le H(A)^2 m r^2$. Kết hợp lại, $d(x_{k + 1}, P)^2 \le (1 - 1/(m H(A)^2)) \, d(x_k, P)^2$. Một hàng riêng lẻ $a_i$ có $\sigma_{\min} = \lVert a_i \rVert = 1$, nên $H(A) \ge 1$, và thừa số nằm trong $[0, 1)$.
:::

::: solution exr:lpcx-kalai-kleitman
Đặt $f(d, n) = n^{\log_2 d + 2}$. Ta dùng quy nạp theo $n$. Với $d = 1$, $\Delta(1, n) \le 1 \le f(1, n)$, và với $n = d$, $\Delta(d, d) = 0$. Cho $2 \le d < n$. Nếu $n < 2d$, phần (1) của @lem:lpcx-recursion cho $\Delta(d, n) \le f(d - 1, n - 1) \le f(d, n)$. Cho $d \le \lfloor n/2 \rfloor$, nên $n \ge 4$ và $\log_2 n \ge 2$. Khi đó $f(d, \lfloor n/2 \rfloor) \le (n/2)^{\log_2 d + 2} = f(d, n)/(4d)$ và
$$ f(d - 1, n - 1) \le f(d, n) \, n^{\log_2 (1 - 1/d)} = f(d, n) \Bigl( 1 - \frac1d \Bigr)^{\log_2 n} \le f(d, n) \Bigl( 1 - \frac2d + \frac{1}{d^2} \Bigr) . $$
Phần (2) và giả thiết quy nạp cho $\Delta(d, n) \le f(d, n) (1 - \frac2d + \frac{1}{d^2} + \frac{1}{2d}) + 2$. Bây giờ $\frac{1}{d^2} \le \frac{1}{2d}$ với $d \ge 2$, nên $1 - \frac2d + \frac{1}{d^2} + \frac{1}{2d} \le 1 - \frac1d$, và cận không vượt quá $f(d, n) - f(d, n)/d + 2$. Cuối cùng $f(d, n) \ge n^2 \ge 4 d^2 \ge 2d$, nên $f(d, n)/d \ge 2$, và $\Delta(d, n) \le f(d, n)$.
:::

::: solution exr:lpcx-three-spindle
1. Lấy một hệ không thừa, khi đó $I_u = I(u)$ và $I_v = I(v)$ phân hoạch tập các hàng. Cho $x$ là một đỉnh khác $u$ và $v$, và đặt $J_u = I(x) \cap I_u$ và $J_v = I(x) \cap I_v$. Nếu $A_{J_u}$ có hạng $3$, thì $A_{J_u} z = b_{J_u}$ có đúng một nghiệm, nhưng cả $x$ lẫn $u$ đều là nghiệm. Vậy $J_u$, và tương tự $J_v$, có hạng nhiều nhất là $2$. Hợp $I(x)$ của chúng có hạng $3$, nên một trong hai tập có hạng $2$, chẳng hạn $J_u$. Khi đó $I(x) \cap I(u) = J_u$ có hạng $2 = 3 - 1$, và $x$ và $u$ kề nhau theo @prop:lpcx-faces.
2. Nếu $u$ và $v$ kề nhau, độ dài là $1$. Nếu không, cho $U$ là tập gồm $u$ và các đỉnh kề của nó. $G(P)$ liên thông (@lem:lpcx-connected), nên một hành trình từ $u$ đến $v$ rời khỏi $U$ qua một cạnh $[a, w]$ với $a \in U$ và $w \notin U$. Theo phần (1), $w = v$ hoặc $w$ kề với $v$. Vậy $\delta(u, v) \le 1 + 1 + 1 = 3$. Đa diện con thoi của @ex:lpcx-step-example đạt $3$.
3. Với $d = 4$, hạng của $J_u$ và $J_v$ có thể là $2$ và $2$, nên không tập nào có hạng $d - 1 = 3$. Santos gọi dạng cực của phần (2) là một bài tập dễ, và cho biết rằng mọi đa diện con thoi số chiều $4$ có độ dài nhiều nhất là $4$ [@santos2012, Sections 1 and 3].
:::

::: solution exr:lpcx-common-facet
1. Lấy một hệ không thừa. Theo @prop:lpcx-facets, các hàng của nó ứng với $n$ mặt tối đa. Một đỉnh có các hàng chặt với hạng $d$, nên nó nằm trong ít nhất $d$ mặt tối đa. Vì $d + d > n$, hai đỉnh có chung một mặt tối đa.
2. Đặt $k = 2d - n$. Với $j < k$ ta có $n - j < 2(d - j)$ và $d - j \ge n - d + 1 \ge 2$, nên phần (1) của @lem:lpcx-recursion áp dụng được cho $(d - j, n - j)$. Áp dụng $k$ lần, ta được $\Delta(d, n) \le \Delta(d - k, n - k) = \Delta(n - d, 2n - 2d)$.
3. Trong khối lập phương $[0, 1]^d$ với $n = 2d$, các đỉnh $0$ và $\mathbf{1}$ không có mặt tối đa chung nào.
:::

::: solution exr:lpcx-decision
1. Một hàm tuyến tính trên một đa diện lồi khác rỗng đạt giá trị lớn nhất tại một đỉnh $v$. Theo @lem:lpcx-vertex-bits, $v = \alpha/\beta$ với $\lvert \alpha_j \rvert, \lvert \beta \rvert < 2^{L_0}$. Viết $c_j = p_j/q_j$, khi đó $\lvert p_j \rvert, q_j < 2^{\operatorname{size}(c_j)}$. Khi đó $c^{\mathsf T} v$ có mẫu số $\lvert \beta \rvert \prod_j q_j < 2^{L_0 + \operatorname{size}(c)}$. Ngoài ra $\lvert c^{\mathsf T} v \rvert \le \sum_j \lvert p_j \rvert \lvert v_j \rvert < 2^{L_0} \, n \max_j 2^{\operatorname{size}(c_j)} \le 2^{L_0} 2^{\operatorname{size}(c)}$, vì $\operatorname{size}(c) = n + \sum_j \operatorname{size}(c_j)$.
2. Hai phân số khác nhau có mẫu số nhỏ hơn $2^K$ khác nhau nhiều hơn $2^{-2K}$. Bắt đầu với $\mathrm{lo} = -2^K$ và $\mathrm{hi} = 2^K$, khi đó $\mathrm{lo} \le w^* < \mathrm{hi}$. Thử $t = (\mathrm{lo} + \mathrm{hi})/2$: hệ có nghiệm khi và chỉ khi $t \le w^*$. Thay $\mathrm{lo}$ hoặc $\mathrm{hi}$ bằng $t$. Sau $3K + 1$ phép thử, $\mathrm{hi} - \mathrm{lo} = 2^{-2K}$, nên $t_1 = \mathrm{lo} > w^* - 2^{-2K}$. Mỗi giá trị tại một đỉnh nhỏ hơn $w^*$ thì nhỏ hơn $w^* - 2^{-2K}$, nên nó nhỏ hơn $t_1$.
3. Làm các bước của phần (2) trong chứng minh của @thm:lpcx-khachiyan với hệ $A x \le b$, $c^{\mathsf T} x \ge t_1$, nhưng chỉ biến các hàng của $A$ thành phương trình. Ở cuối, $R = \{ x \in P : A_J x = b_J, \ c^{\mathsf T} x \ge t_1 \}$ khác rỗng, và $R \cap \{ a_i^{\mathsf T} x = b_i \} = \emptyset$ với $i \notin J$. Mặt $P_J$ của $P$ là một đa diện lồi gặp $R$. Cho $z$ là một đỉnh của $P_J$ làm cực đại $c^{\mathsf T} x$ trên $P_J$. Nó là một đỉnh của $P$ theo @prop:lpcx-faces, và $c^{\mathsf T} z \ge t_1$, nên $c^{\mathsf T} z = w^*$ theo phần (2), và $z \in R$. Một hàng $i \notin J$ chặt tại $z$ sẽ đặt $z$ vào một tập rỗng. Vậy $I(z) = J$, $A_J$ có hạng $n$, và phép khử Gauss trên $A_J x = b_J$ cho $z$. Có $3K + 1 + m$ phép thử. Mỗi $t$ là một phân số có mẫu số nhiều nhất là $2^{3K + 1}$ và giá trị tuyệt đối nhiều nhất là $2^K$, nên $\operatorname{size}(t) = O(K)$. Mỗi hệ có độ dài bit nhiều nhất là $2L + \operatorname{size}(c) + \operatorname{size}(t) + n + 1$. Với $K \le L + \operatorname{size}(c)$, mọi thứ đều là đa thức.
:::

::: solution exr:lpcx-klee-walkup
Gợi ý. Điểm $\frac{1}{100} \mathbf{1}$ thỏa mãn ngặt mọi hàng, nên số chiều là $4$. Tại $0$, bốn hàng $x \ge 0$ là chặt, nên $0$ là một đỉnh. Cả bốn hàng còn lại đều chặt tại $(1, 1, 8, 8)$, nên điểm này cũng là một đỉnh, và không hàng nào chặt tại cả hai đỉnh. Hướng $e_3$ có $a_i^{\mathsf T} e_3 \le 0$ với mỗi hàng, nên tập đa diện không bị chặn. Với các mặt tối đa, tìm cho mỗi hàng một điểm mà tại đó nó là hàng chặt duy nhất, và dùng phần (2) của @prop:lpcx-facets.

Lời giải bằng gói. `TestKleeWalkup` tìm ra $15$ đỉnh, $4$ tia cực biên $(0, 1, 6, 3)$, $(1, 0, 3, 6)$, $e_3$ và $e_4$, và $8$ mặt tối đa. Phép tìm kiếm theo chiều rộng cho đường kính $5$, và cặp duy nhất cách nhau một khoảng $5$ là $0$ và $(1, 1, 8, 8)$. Chứng minh rằng không hành trình nào gồm $4$ cạnh nối hai đỉnh này là phép tìm kiếm hữu hạn này trên đồ thị. Cận của @thm:lpcx-diameter là $(8 - 4)^{\log_2 4} = 16 \ge 5$. Tập đa diện này chỉ bác bỏ cận $n - d = 4$ cho các tập đa diện không bị chặn. Giả thuyết Hirsch cho các đa diện lồi không bị ảnh hưởng, vì tập đa diện này không bị chặn.
:::

::: solution exr:lpcx-lean-duality
```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem lpcx_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  rw [sub_dotProduct, mulVec_transpose, ← dotProduct_mulVec, hx, dotProduct_comm y b]

theorem lpcx_weak_duality (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) : b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  have h : 0 ≤ (c - Aᵀ *ᵥ y) ⬝ᵥ x :=
    Finset.sum_nonneg fun j _ => mul_nonneg (sub_nonneg.mpr (hy j)) (hx0 j)
  rw [lpcx_gap A b c x y hx] at h
  linarith

theorem lpcx_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) (heq : c ⬝ᵥ x = b ⬝ᵥ y) (j : n) :
    x j = 0 ∨ (c - Aᵀ *ᵥ y) j = 0 := by
  have h0 : (c - Aᵀ *ᵥ y) ⬝ᵥ x = 0 := by
    rw [lpcx_gap A b c x y hx, heq, sub_self]
  have hterm : ∀ i ∈ Finset.univ, 0 ≤ (c - Aᵀ *ᵥ y) i * x i :=
    fun i _ => mul_nonneg (sub_nonneg.mpr (hy i)) (hx0 i)
  have hj := (Finset.sum_eq_zero_iff_of_nonneg hterm).mp h0 j (Finset.mem_univ j)
  rcases mul_eq_zero.mp hj with h | h
  · exact Or.inr h
  · exact Or.inl h
```

Trong `lpcx_gap`, `sub_dotProduct` tách vế trái. Sau đó `mulVec_transpose` và `dotProduct_mulVec` chuyển $A$ từ $y$ sang $x$, và `hx` biến $A x$ thành $b$. Trong hai định lý còn lại, tích vô hướng là một tổng các tích $s_j x_j \ge 0$. Bổ đề `Finset.sum_nonneg` cho đối ngẫu yếu. Bổ đề `Finset.sum_eq_zero_iff_of_nonneg` nói rằng một tổng các số hạng không âm bằng $0$ chỉ khi mỗi số hạng bằng $0$.
:::
