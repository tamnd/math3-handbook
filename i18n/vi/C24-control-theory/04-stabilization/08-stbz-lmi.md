---
title: Bất đẳng thức ma trận
source: content/C24-control-theory/04-stabilization/08-stbz-lmi.md
source_hash: "abe19320"
translator: agent
reviewed_by: ""
---

Phép đặt cực điểm chọn các nghiệm trước và tính độ lợi từ chúng. Thay vào đó, mục này mô tả các độ lợi làm ổn định bằng một bất đẳng thức. Bất đẳng thức có một ưu điểm so với một danh sách các nghiệm của đa thức đặc trưng: một nghiệm của bất đẳng thức có thể dùng được cho nhiều hệ cùng một lúc. Trước hết ta xem xét tập các độ lợi làm ổn định.

## Tập các độ lợi làm ổn định

Cho $A$ có các hàng $(1, 1)$ và $(0, 2)$, cho $b = e_2$ và $K = (k_1, k_2)$. Khi đó $A + bK$ có các hàng $(1, 1)$ và $(k_1, 2 + k_2)$, và
$$ \det(sI - A - bK) = s^2 - (3 + k_2) s + 2 + k_2 - k_1 . $$
Theo tiêu chuẩn của Mục 1.6 cho bậc $2$, cả hai hệ số phải dương. Vậy $A + bK$ là Hurwitz khi và chỉ khi $k_2 < -3$ và $k_1 < 2 + k_2$. @fig:stbz-regions cho thấy tập này. Các cạnh của nó là các đường thẳng tại đó một hệ số bằng $0$. Độ lợi $K = (-6, -6)$ cho $s^2 + 3s + 2 = (s + 1)(s + 2)$.

::: figure fig:stbz-regions {fig=c24-stbz-regions width=0.62}
Các độ lợi $(k_1, k_2)$ làm $A + bK$ thành một ma trận Hurwitz, với $A$ có các hàng $(1, 1)$ và $(0, 2)$ và $b = e_2$. Các cạnh là các đường thẳng $k_2 = -3$ và $k_1 = 2 + k_2$, tại đó một hệ số của đa thức đặc trưng triệt tiêu. Chấm đánh dấu độ lợi có đa thức $(s + 1)(s + 2)$.
:::

Lấy một cặp điều khiển được với một đầu vào và $n = 2$, và viết đa thức của vòng kín là $s^2 + p_1 s + p_2$. Theo @thm:stbz-ackermann, độ lợi $K$ là một hàm afin của $(p_1, p_2)$, và hàm này là một song ánh. Vậy $p_1$ và $p_2$ là các hàm afin của $K$, và không hàm nào là hằng. Ma trận $A + bK$ là Hurwitz khi và chỉ khi cả hai đều dương. Vậy tập các độ lợi làm ổn định là giao của hai nửa mặt phẳng mở, và nó lồi. Với $n = 3$ tập này không nhất thiết lồi. Cho $A$ là ma trận đồng hành với $\chi_A = s^3$, tức là có các số $1$ ngay trên đường chéo và các số $0$ ở mọi chỗ khác, và cho $b = e_3$. Khi đó $A + bK$ có hàng cuối $(k_1, k_2, k_3)$, và $\det(sI - A - bK) = s^3 - k_3 s^2 - k_2 s - k_1$. Theo tiêu chuẩn của Mục 1.6 cho bậc $3$, các độ lợi

- $K_1 = (-\tfrac{9}{10}, -1, -1)$, với $s^3 + s^2 + s + \tfrac{9}{10}$ và $1 \cdot 1 > \tfrac{9}{10}$, và
- $K_2 = (-\tfrac{89}{10}, -3, -3)$, với $s^3 + 3 s^2 + 3 s + \tfrac{89}{10}$ và $3 \cdot 3 > \tfrac{89}{10}$,

đều làm ổn định. Trung bình của chúng $(-\tfrac{49}{10}, -2, -2)$ cho $s^3 + 2 s^2 + 2 s + \tfrac{49}{10}$, và $2 \cdot 2 < \tfrac{49}{10}$, nên nó không làm ổn định. Do đó việc tìm một độ lợi tốt không thể dựa vào tính lồi theo $K$. Một phép đổi ẩn khôi phục lại tính lồi.

## Một mô tả lồi

Với các ma trận đối xứng, $X < 0$ có nghĩa là $X$ xác định âm, và $X > 0$ có nghĩa là $X$ xác định dương.

::: proposition prop:stbz-lmi (Tính ổn định hóa được dưới dạng một bất đẳng thức ma trận) {lean="none: chưa có kế hoạch gắn với Lean"}
Cặp $(A, B)$ ổn định hóa được khi và chỉ khi có một ma trận đối xứng $P > 0$ trong $\mathbb{R}^{n \times n}$ và một $Y \in \mathbb{R}^{m \times n}$ với
$$ AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} < 0 . $$ {#eq:stbz-lmi}
Với mỗi cặp như vậy, $K = Y P^{-1}$ làm $A + BK$ thành một ma trận Hurwitz.
:::

::: proof
Cho $P$ và $Y$ thỏa @eq:stbz-lmi, và đặt $K = Y P^{-1}$ và $F = A + BK$. Khi đó $Y = KP$, và
$$ F P + P F^{\mathsf T} = AP + PA^{\mathsf T} + BKP + PK^{\mathsf T} B^{\mathsf T} = AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} . $$
Gọi ma trận đối của ma trận này là $Q$, nên $Q > 0$. Phương trình $(F^{\mathsf T})^{\mathsf T} P + P F^{\mathsf T} = -Q$ là @eq:lyap-equation cho ma trận $F^{\mathsf T}$, với một nghiệm xác định dương $P$. Theo điều kiện 3 của @thm:lyap-equation, $F^{\mathsf T}$ là Hurwitz. Các ma trận $F$ và $F^{\mathsf T}$ có cùng các trị riêng, nên $F$ là Hurwitz.

Ngược lại, cho $F = A + BK$ là Hurwitz với một $K$ nào đó. Khi đó $F^{\mathsf T}$ là Hurwitz, và điều kiện 2 của @thm:lyap-equation với $Q = I$ cho một ma trận đối xứng $P > 0$ với $F P + P F^{\mathsf T} = -I$. Với $Y = KP$, phép tính ở trên biến đẳng thức này thành @eq:stbz-lmi.
:::

Vế trái của @eq:stbz-lmi là afin theo cặp $(P, Y)$. Vậy tập các cặp thỏa @eq:stbz-lmi với $P > 0$ là lồi. Thật vậy, cho $(P_1, Y_1)$ và $(P_2, Y_2)$ thỏa nó, và cho $0 \le \theta \le 1$. Tại $(\theta P_1 + (1 - \theta) P_2, \theta Y_1 + (1 - \theta) Y_2)$, vế trái bằng $\theta$ lần giá trị của nó tại cặp thứ nhất cộng $1 - \theta$ lần giá trị của nó tại cặp thứ hai. Khi đó với mỗi $x \ne 0$, số $x^{\mathsf T} (\cdot) x$ là tổng của hai số hạng không dương, và một trong hai số hạng đó âm. Cùng lập luận đó cho thấy ma trận $P$ của tổ hợp lồi này là xác định dương. Điều kiện @eq:stbz-lmi là một bất đẳng thức ma trận tuyến tính. Một cặp như vậy tồn tại khi và chỉ khi có một $t > 0$ với $P \succeq tI$ và $-(AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T}) \succeq tI$. Nếu $(P, Y, t)$ thỏa các điều kiện này, thì $(cP, cY, ct)$ cũng thỏa chúng với mỗi $c > 0$. Vậy một cặp tồn tại khi và chỉ khi giá trị lớn nhất của $t$ dưới các điều kiện này và $t \le 1$ bằng $1$. Bài toán tìm giá trị lớn nhất này là một bài toán quy hoạch nửa xác định ở dạng đối ngẫu của @def:ipm-sdp, với một khối cho mỗi điều kiện, và các phương pháp điểm trong của C4, Chương 9 giải các bài toán như vậy.

::: example ex:stbz-lmi-cart
Lấy chiếc xe không chở tải, $x = (z, z')$ với $z'' = u$, nên $A$ có các hàng $(0, 1)$ và $(0, 0)$ và $B = e_2$. Cho $P$ có các hàng $(1, -\tfrac12)$ và $(-\tfrac12, 1)$, nên $\det P = \tfrac34$, và cho $Y = (-\tfrac12, -2)$. Khi đó $AP$ có các hàng $(-\tfrac12, 1)$ và $(0, 0)$, $BY$ có các hàng $(0, 0)$ và $(-\tfrac12, -2)$, và
$$ AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} = \begin{bmatrix} -1 & \tfrac12 \\ \tfrac12 & -4 \end{bmatrix} , $$
với định thức $\tfrac{15}{4} > 0$ và phần tử đầu tiên âm, nên nó xác định âm. Nghịch đảo $P^{-1}$ có các hàng $(\tfrac43, \tfrac23)$ và $(\tfrac23, \tfrac43)$, nên $K = Y P^{-1} = (-2, -3)$, và $\det(sI - A - BK) = s^2 + 3s + 2$.
:::

## Một độ lợi cho nhiều hệ

Giả sử các ma trận của hệ không được biết chính xác, hoặc chúng thay đổi theo thời gian. Nếu chúng luôn nằm trong bao lồi của hữu hạn cặp $(A_i, B_i)$, và một cặp $(P, Y)$ thỏa @eq:stbz-lmi với mỗi $i$, thì một độ lợi dùng được cho tất cả các hệ đó. Bao lồi được lấy cho các cặp: $(A, B) = \sum_i \theta_i (A_i, B_i)$ với cùng các trọng số $\theta_i \ge 0$, $\sum_i \theta_i = 1$, cho cả hai ma trận.

::: proposition prop:stbz-polytope (Một độ lợi cho một bao lồi các hệ) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(A_1, B_1), \dots, (A_N, B_N)$ là các cặp có cùng cỡ, và cho một ma trận đối xứng $P > 0$ và một $Y$ thỏa @eq:stbz-lmi với $(A_i, B_i)$ thay cho $(A, B)$ với mỗi $i$. Đặt $K = Y P^{-1}$. Khi đó có các hằng số $c \ge 1$ và $\beta > 0$ với tính chất sau. Cho $(A(t), B(t))$ đo được trên $[0, \infty)$ với giá trị trong bao lồi của các cặp $(A_i, B_i)$. Khi đó mỗi nghiệm của
$$ x' = (A(t) + B(t) K) x $$ {#eq:stbz-polytope-loop}
thỏa $|x(t)| \le c \, e^{-\beta t} |x(0)|$ với mọi $t \ge 0$. Các hằng số chỉ phụ thuộc vào $P$, $Y$ và các cặp $(A_i, B_i)$, chứ không phụ thuộc vào các hàm $A(t)$ và $B(t)$.
:::

Các giá trị của $A(t)$ và $B(t)$ nằm trong một tập compact, nên chúng bị chặn. Theo @prop:fbck-linear, mỗi điểm xuất phát có đúng một nghiệm trên $[0, \infty)$, và nghiệm đó liên tục tuyệt đối.

::: proof
*Một bất đẳng thức cho bao lồi.* Cho $Q_i > 0$ là ma trận đối của vế trái của @eq:stbz-lmi với $(A_i, B_i)$, và cho $\varepsilon > 0$ là số nhỏ nhất trong các trị riêng của mọi $Q_i$. Khi đó $x^{\mathsf T} Q_i x \ge \varepsilon |x|^2$ với mọi $i$ và $x$. Cho $(A, B) = \sum_i \theta_i (A_i, B_i)$ là một điểm của bao lồi và $F = A + BK$. Như trong chứng minh của @prop:stbz-lmi, và vì vế trái của @eq:stbz-lmi là afin theo $(A, B)$,
$$ F P + P F^{\mathsf T} = -\sum_i \theta_i Q_i , \qquad x^{\mathsf T} (F P + P F^{\mathsf T}) x \le -\varepsilon |x|^2 . $$

*Hàm $V$.* Đặt $V(x) = x^{\mathsf T} P^{-1} x$. Nhân $F P + P F^{\mathsf T}$ với $P^{-1}$ ở cả hai bên:
$$ P^{-1} F + F^{\mathsf T} P^{-1} = P^{-1} (F P + P F^{\mathsf T}) P^{-1} . $$
Với $w = P^{-1} x$ điều này cho $x^{\mathsf T} (P^{-1} F + F^{\mathsf T} P^{-1}) x \le -\varepsilon |w|^2$. Ngoài ra $V(x) = w^{\mathsf T} P w \le \lVert P \rVert \, |w|^2$. Do đó
$$ x^{\mathsf T} (P^{-1} F + F^{\mathsf T} P^{-1}) x \le -\beta_0 V(x) , \qquad \beta_0 = \varepsilon / \lVert P \rVert . $$ {#eq:stbz-polytope-decay}

*Dọc theo một nghiệm.* Cho $x$ là một nghiệm của @eq:stbz-polytope-loop. Hàm $v(t) = V(x(t))$ liên tục tuyệt đối trên mỗi khoảng $[0, T]$, vì $x$ liên tục tuyệt đối và bị chặn ở đó và $V$ là một đa thức. Với hầu hết mọi $t$, $x'(t) = F(t) x(t)$ với $F(t) = A(t) + B(t) K$, và @eq:stbz-polytope-decay tại điểm $(A(t), B(t))$ của bao lồi cho
$$ v'(t) = x(t)^{\mathsf T} (P^{-1} F(t) + F(t)^{\mathsf T} P^{-1}) x(t) \le -\beta_0 v(t) . $$
Vậy $e^{\beta_0 t} v(t)$ liên tục tuyệt đối với đạo hàm $\le 0$ hầu khắp nơi, và nó không tăng. Do đó $v(t) \le e^{-\beta_0 t} v(0)$.

*Trở lại $|x|$.* Các trị riêng của $P^{-1}$ nằm giữa $1 / \lVert P \rVert$ và $\lVert P^{-1} \rVert$. Vậy $|x|^2 / \lVert P \rVert \le V(x) \le \lVert P^{-1} \rVert \, |x|^2$, và
$$ |x(t)|^2 \le \lVert P \rVert \, v(t) \le \lVert P \rVert \, \lVert P^{-1} \rVert \, e^{-\beta_0 t} |x(0)|^2 . $$
Khẳng định đúng với $c = (\lVert P \rVert \, \lVert P^{-1} \rVert)^{1/2}$ và $\beta = \beta_0 / 2$.
:::

::: example ex:stbz-cart-load
Một tải $M$ kilôgam, giữa $1$ và $3$, nằm trên chiếc xe, và lực $u$ làm nó chuyển động: $z'' = u / M$. Với $\beta_M = 1 / M$, cặp là $A$ như trong @ex:stbz-lmi-cart và $B = \beta_M e_2$, với $\beta_M \in [\tfrac13, 1]$. Đây là bao lồi của hai cặp với $\beta_M = \tfrac13$ và $\beta_M = 1$. Giữ $P$ và $Y$ của @ex:stbz-lmi-cart. Khi đó
$$ AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} = \begin{bmatrix} -1 & 1 - \beta_M / 2 \\ 1 - \beta_M / 2 & -4 \beta_M \end{bmatrix} . $$
Tại $\beta_M = 1$ định thức là $4 - \tfrac14 = \tfrac{15}{4}$. Tại $\beta_M = \tfrac13$ nó là $\tfrac43 - \tfrac{25}{36} = \tfrac{23}{36}$. Cả hai đều dương, và phần tử đầu tiên là $-1$, nên bất đẳng thức đúng tại cả hai đầu. Theo @prop:stbz-polytope, một độ lợi duy nhất $K = (-2, -3)$ đưa chiếc xe về đứng yên với mọi tải trong $[1, 3]$, ngay cả với một tải thay đổi theo thời gian. Với một tải không đổi, đa thức là $s^2 + 3 \beta_M s + 2 \beta_M$. @fig:stbz-polytope cho thấy các chuyển động với các tải không đổi và với một tải thay đổi.

Các hằng số của chứng minh ở đây là tường minh. Các ma trận $Q_i$ có trị riêng nhỏ nhất $(5 - \sqrt{10})/2$ với $\beta_M = 1$ và $(7 - \sqrt{26})/6 \approx 0.317$ với $\beta_M = \tfrac13$, nên $\varepsilon = (7 - \sqrt{26})/6$. Các trị riêng của $P$ là $\tfrac12$ và $\tfrac32$, nên $\lVert P \rVert = \tfrac32$ và $\lVert P^{-1} \rVert = 2$. Điều này cho $c = \sqrt 3$ và $\beta = (7 - \sqrt{26})/18$.
:::

::: figure fig:stbz-polytope {fig=c24-stbz-polytope width=0.95}
Chiếc xe với độ lợi $K = (-2, -3)$ từ $z(0) = 1$, $z'(0) = 0$. (a) Các tải không đổi $1$, $2$ và $3$ kg; đường cong nét đứt là tải $2$ kg. (b) Một tải nhảy giữa $1$ kg và $3$ kg sau mỗi giây, với các cận $\pm \sqrt 3 \, e^{-\beta t}$ của @prop:stbz-polytope, trong đó $\beta = (7 - \sqrt{26})/18$.
:::

Cận trong @fig:stbz-polytope còn xa mới là tốt nhất có thể. Giá trị của nó nằm ở chứng minh của nó: một hàm $V$ duy nhất giảm dọc theo mọi chuyển động, bất kể tải làm gì.

## Khi thiếu một giả thiết

Bao lồi phải được lấy cho các cặp. Lấy $n = m = 1$, hai cặp $(A_1, B_1) = (0, 1)$ và $(A_2, B_2) = (2, 3)$, và $P = 1$, $Y = -1$, nên $K = -1$. Vế trái của @eq:stbz-lmi là $2 A_i + 2 B_i Y$, bằng $-2$ với cả hai cặp. Trên bao lồi của các cặp, $A = 2\theta$ và $B = 1 + 2\theta$ với $0 \le \theta \le 1$, nên $A + BK = -1$. Nhưng $A = 2$ nằm giữa $0$ và $2$, và $B = 1$ nằm giữa $1$ và $3$. Với cặp này, không nằm trong bao lồi của các cặp, $A + BK = 1$, và vòng kín không ổn định.

::: check chk:stbz-lmi
1. Với bộ tích phân kép và $K = (-1, -2)$, tìm $P$ với $(A + BK) P + P (A + BK)^{\mathsf T} = -I$, và $Y$ tương ứng.
2. Với bộ tích phân kép, tập các $K = (k_1, k_2)$ làm ổn định có lồi không?
3. Trong @ex:stbz-cart-load, vì sao chỉ cần kiểm tra hai đầu $\beta_M = \tfrac13$ và $\beta_M = 1$?
:::
