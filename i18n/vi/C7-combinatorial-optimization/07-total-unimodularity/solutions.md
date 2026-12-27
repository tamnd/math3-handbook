---
title: "Lời giải"
source: content/C7-combinatorial-optimization/07-total-unimodularity/solutions.md
source_hash: "ab0df093"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tuni-opening
1. Giá của giờ 4 là 2, nên cận là $57 + 2 = 59$. Cận này đạt được: thuê 2, 1, 0, 0, 3, 3 người. Kế hoạch này cho $2, 2, 3, 6, 4, 4, 3, 3$ người trong tám giờ và tốn $18 + 8 + 12 + 21 = 59$.
2. Hàng 1 và hàng 2 bằng nhau, và hàng 7 và hàng 8 cũng vậy. Các ca có giờ 1 cũng có giờ 2. Vậy trong hai số người cần, chỉ có số lớn hơn là quan trọng.
3. Giá trị là $\frac{63}{4} + 30 = 45.75$. Mọi điểm nguyên có giá trị nguyên, nên không điểm nào có giá trị lớn hơn 45. Điểm $(3, 3)$ có giá trị $21 + 24 = 45$, và nó thỏa cả hai điều kiện, vì $15 + 27 = 42$.
4. Bài toán quy hoạch tuyến tính cần $\frac{3k}{2}$: mỗi người làm trong hai khối, và $\frac k2$ người cho mỗi ca là đủ. Một kế hoạch nguyên cần ít nhất $\lceil \frac{3k}{2} \rceil$ người. Chừng ấy là đủ: với $k$ lẻ, lấy $\frac{k + 1}{2}$, $\frac{k + 1}{2}$ và $\frac{k - 1}{2}$.
:::

::: answer chk:tuni-integer-program
1. Các điểm nguyên là 1, 2, 3, nên $P_I = [1, 3]$. Các giá trị lớn nhất của $cx$ là $3c$ và $\frac72 c$ khi $c > 0$, và là $c$ và $\frac12 c$ khi $c < 0$. Chúng chỉ bằng nhau khi $c = 0$.
2. $(1 - x_u) + (1 - x_v) + (1 - x_w) \ge 1$, tức là $x_u + x_v + x_w \le 2$.
3. Giá trị của một điểm nguyên không nhất thiết là số nguyên. Với $x_1 \le 1$, $x_2 \le 0$ và $x \ge 0$, cả hai giá trị đều là $\frac12$, nhưng $\lfloor \frac12 \rfloor = 0$.
4. Chỉ với các mệnh đề tuyển có một literal hoặc không có literal nào. Một mệnh đề tuyển có $k$ literal có vế trái $\frac k2$, và số này ít nhất là 1 khi $k \ge 2$.
:::

::: answer chk:tuni-unimodular
1. Ma trận thứ nhất có định thức 2, nên nó không unimodular hoàn toàn. Ma trận thứ hai có các phần tử 1 và định thức 0, nên nó unimodular hoàn toàn.
2. Lấy $b = (1, 0)$. Cả hai hàng có dấu bằng tại $(\frac12, \frac12)$.
3. Hệ là $Ax \le b$, $-Ax \le -b$, $x \le u$, $-x \le 0$. Ma trận của hệ được tạo ra từ $A$ bằng các phép biến đổi của @lem:tuni-operations, và vế phải của hệ là một vectơ nguyên. Vậy @lem:tuni-integral áp dụng được.
4. Trong quy tắc Cramer: các tử số là định thức của những ma trận có một cột gồm các phần tử của $d$.
:::

::: answer chk:tuni-two-colors
1. Các dấu $+, -, +, -$ theo thứ tự này. Tổng của các hàng là $a_1 - a_2 + a_5 - a_8 = (0, 1, 0, 0, 1, -1)$.
2. Cho các đỉnh của $R$ ở một phía dấu 1 và các đỉnh của $R$ ở phía kia dấu $-1$. Hai số 1 của một cột nằm ở hai phía khác nhau. Vậy tổng trong $R$ là 0 nếu cả hai thuộc $R$, và là $\pm 1$ hoặc 0 trong trường hợp còn lại.
3. Có. Mỗi hàng có hai số 1, ở các vị trí $j$ và $j + 1$ trong một vòng gồm bốn cột. Vậy ma trận chuyển vị có hai số 1 trong mỗi cột và ứng với một chu trình có bốn đỉnh, tức là một đồ thị hai phía. Câu 2 cho các cách tô màu tốt.
4. Ở $yB \neq 0$ và ở $q \neq 0$, và khi ta chia cho $B$ trong $y = \varepsilon e_1 B^{-1}$.
:::

::: answer chk:tuni-network
1. Đường đi là $6, 4, 5$. Nó dùng $a_5$ và $a_4$ theo chiều xuôi, nên cột là $(0, 0, 0, 1, 1)$.
2. Đường đi dùng $a_1$ theo chiều ngược và $a_2$ theo chiều xuôi. Nó đi từ 3 đến 2 rồi đến 1. Vậy cung đó là $(3, 1)$.
3. $1 + (-1)^4 = 2$.
4. Phần 1 nói $0 = 0$, vì $U = \{s\}$ không có cung nào. Phần 2 nói rằng cặp ghép rỗng và phủ rỗng có cỡ 0. Trong phần 3, cả hai số là 0: tập rỗng không cần xích nào.
:::

::: answer chk:tuni-chvatal-gomory
1. Với $\frac13$, ta được $x + \frac53 y \le \frac{11}{3}$, và nhát cắt là $x + y \le 3$. Với $\frac15$, nhát cắt là $0x + y \le 2$.
2. Ta được $3x + 4y \le \lfloor 21.75 \rfloor = 21$. Đây là tổng của $x + y \le 6$ và $2x + 3y \le 15$.
3. Với $k$ lẻ. Với $k$ chẵn, một nửa tổng của mọi bất đẳng thức đỉnh cho $x(E) \le \frac k2$, và cặp ghép có $\frac k2$ cạnh cho thấy $\frac12 (k - 1)$ không hợp lệ.
4. Khi đó $P = P_I$ với $P$ bị chặn, và $P_I \subseteq P' \subseteq P$. Trong trường hợp tổng quát, với một bất đẳng thức hợp lệ $wx \le \delta$ có $w$ nguyên, giá trị lớn nhất của $wx$ đạt tại một điểm nguyên, nên giá trị này là một số nguyên, và làm tròn $\delta$ xuống không cắt bỏ gì cả.
:::

::: answer chk:tuni-valid
1. Phủ $\{1, 2, 3\}$: tổng là $\frac{19}{7} > 2$. Với $\{2, 3, 5\}$, tổng là 2, và với các phủ khác, tổng nhỏ hơn.
2. Nếu ta lấy đồ vật 5, thì còn chỗ cho 7. Khi đó nhiều nhất một trong các đồ vật 1, 2, 3 vừa chỗ này, nên hệ số là $2 - 1 = 1$. Kết quả là $x_1 + x_2 + x_3 + x_5 \le 2$.
3. Nếu $a_j > b$, thì mọi điểm của $K$ có $x_j = 0$. Khi đó số chiều nhiều nhất là $n - 1$.
4. $x_1 + x_2 + x_3 \le 1$, vì $k = 1$.
:::

::: answer chk:tuni-lagrangian
1. $L(2) = 77 - 2 = 75$, đạt bởi các đồ vật 1 và 5.
2. Với các phương trình, số hạng $\lambda(b - Ax)$ bằng 0 với mỗi $x$ chấp nhận được, dù $\lambda$ có dấu nào. Vậy $L(\lambda) \ge \operatorname{opt}$ với mọi $\lambda$.
3. Không. Hình lập phương là một tập đa diện nguyên, nên cận tốt nhất là $\operatorname{lp}$.
4. Hệ số góc là $-1$. Nó là thời gian chưa dùng $7 - 8$ của tập $\{1, 5\}$: tập này vượt giới hạn một giờ.
:::

::: answer chk:tuni-computing
1. Giá trị của các nghiệm nguyên là số nguyên. Vậy không nghiệm nào ở phía dưới nút này tốt hơn $\lfloor v \rfloor$.
2. Bài toán quy hoạch tuyến tính đầu tiên có nghiệm $x_1 = \frac12$. Hai nút mới có $x_1 = 0$ và $x_1 = 1$, và cả hai đều không có nghiệm. Vậy danh sách trở thành rỗng, và câu trả lời là bài toán không có nghiệm.
3. Giá trị tốt nhất đã là 77 rồi, từ nút có $x_1 = 1$. Vì $\lfloor 75.75 \rfloor = 75 \le 77$, bước 4 kết thúc nút này.
4. Có, bước 3 có thể dừng sớm, và không khẳng định nào cần một thủ tục như thế. Chứng minh chỉ dùng việc mỗi nhát cắt là hợp lệ và mới. Chương trình vẫn đúng ngay cả khi thủ tục không tìm được gì cả; khi đó nó là nhánh và cận.
:::

## Bài tập

::: solution exr:tuni-three-by-four
Mỗi cột có nhiều nhất một phần tử $1$ và nhiều nhất một phần tử $-1$. Vậy với mỗi tập $R$ các hàng, hãy đặt mọi hàng vào lớp thứ nhất. Tổng của các hàng chỉ có các phần tử $0, 1, -1$.
:::

::: solution exr:tuni-cycle-det
Với các cạnh 12, 23, 34, 41, ma trận là
$$ \begin{pmatrix} 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 \end{pmatrix} , $$
và định thức của nó là $1 - 1 = 0$. Các dấu $+, -, +, -$ cho tổng 0: mỗi cạnh nối hai đỉnh có dấu khác nhau. Với năm đỉnh, các dấu như thế sẽ phải xen kẽ quanh một chu trình lẻ, và điều này không thể được. Quả vậy, khi đó định thức là 2, nên các hàng độc lập tuyến tính.
:::

::: solution exr:tuni-hull-triangle
Các điểm nguyên là $(0,0), (1,0), (2,0), (3,0)$, $(0,1), (1,1), (2,1)$ và $(0,2)$. Các góc của bao nguyên là $(0, 0)$, $(3, 0)$, $(2, 1)$ và $(0, 2)$. Các bất đẳng thức là $x, y \ge 0$, $x + y \le 3$ và $x + 2y \le 4$. Cả hai bất đẳng thức mới đều là nhát cắt: trọng số $\frac12$ cho $x + \lfloor \frac32 \rfloor y \le \lfloor \frac72 \rfloor = 3$, và trọng số $\frac23$ cho $\lfloor \frac43 \rfloor x + 2y \le \lfloor \frac{14}{3} \rfloor = 4$. Vậy một vòng là đủ.
:::

::: solution exr:tuni-half-half
Tổng là $3x + 5y \le 25.5$, và nhát cắt là $3x + 5y \le 25$. Tại góc đã cho, vế trái là $\frac{27}{4} + \frac{75}{4} = 25.5$. Đường thẳng của nhát cắt gặp $x + y = 6$ tại $(\frac52, \frac72)$, và tại đó giá trị là $\frac{25}{2} + 28 = 40.5$. Đây là giá trị tối ưu: $\frac12$ của $x + y \le 6$ cộng với $\frac32$ của $3x + 5y \le 25$ là $5x + 8y \le 3 + 37.5 = 40.5$.
:::

::: solution exr:tuni-add-identity
Gọi $R$ là một tập các hàng của $(A, I)$. Các hàng tương ứng của $A$ có một cách tô màu tốt. Trong một cột của $I$ có nhiều nhất một số 1, nên tổng có dấu của cột là $0$ hoặc $\pm 1$ với mỗi cách tô màu. Vậy cách tô màu ấy cũng tốt cho $(A, I)$. Với câu hỏi thứ hai, lấy $A = (1, -1)$. Khi thêm hàng $(1, 1)$, định thức là $1 + 1 = 2$.
:::

::: solution exr:tuni-two-ones
Giả sử $A$ unimodular hoàn toàn. Lấy một cách tô màu tốt của tất cả các hàng. Trong một cột có hai số 1, tổng có dấu là $2$, $-2$ hoặc $0$, và chỉ 0 được phép. Vậy hai số 1 thuộc hai lớp khác nhau.

Bây giờ giả sử đã có các lớp $R_1$ và $R_2$. Với một tập $R$ các hàng bất kỳ, hãy dùng các lớp $R \cap R_1$ và $R \cap R_2$. Trong mỗi cột, tổng có dấu có nhiều nhất một số hạng $1$ và nhiều nhất một số hạng $-1$. Vậy cách tô màu này là tốt, và $A$ unimodular hoàn toàn theo @thm:tuni-ghouila-houri.
:::

::: solution exr:tuni-mixed-intervals
Ma trận chuyển vị là một ma trận khoảng, nên nó unimodular hoàn toàn theo @cor:tuni-interval, và khi đó ma trận ban đầu cũng vậy theo @lem:tuni-operations. Với phần thứ hai, lấy các hàng $(1, 1, 0)$ và $(0, 1, 1)$ làm ma trận phía trên và hàng $(1, 0, 1)$ làm ma trận phía dưới. Một ma trận chỉ có một hàng thì có các khoảng trong mọi cột. Định thức là $1 \cdot 1 - 1 \cdot (0 - 1) = 2$.
:::

::: solution exr:tuni-dilworth-matching
*Các xích.* Gọi $M$ là một cặp ghép có $k$ cạnh. Nếu $v'w'' \in M$, thì gọi $w$ là phần tử kế tiếp của $v$. Mỗi phần tử có nhiều nhất một phần tử kế tiếp, và là phần tử kế tiếp của nhiều nhất một phần tử. Vì $v < w$, không có chu trình nào. Vậy các phần tử được chia thành các xích. Mỗi cạnh của $M$ nối hai phần với nhau, nên có $n - k$ xích.

*Một phản xích.* Theo @thm:konig, có một phủ đỉnh với $k$ đỉnh. Gọi $Z$ là tập các phần tử $v$ mà cả $v'$ và $v''$ đều không thuộc phủ này. Mỗi đỉnh của phủ loại nhiều nhất một phần tử, nên $\lvert Z \rvert \ge n - k$. Nếu có $v < w$ trong $Z$, thì cạnh $v'w''$ không được phủ. Vậy $Z$ là một phản xích. Một phản xích có nhiều nhất một phần tử trong mỗi xích của $n - k$ xích, nên $\lvert Z \rvert = n - k$, và cả hai số đều là tốt nhất.
:::

::: solution exr:tuni-clique-rounds
Ta chứng minh bằng quy nạp theo $t$: trên $P^{(t)}$, bất đẳng thức $x(S) \le 1$ đúng với mỗi $S \subseteq Q$ có nhiều nhất $2^t + 1$ phần tử. Với $t = 0$, đó là các cạnh và các đỉnh đơn lẻ của $Q$. Một đỉnh $u$ có $x_u \le x_u + x_v \le 1$ với một đỉnh $v \in Q$ khác.

Giả sử điều này đúng với $t$, và đặt $p = 2^t + 1$. Cho $S$ có $s$ phần tử với $p < s \le 2p - 1 = 2^{t + 1} + 1$. Cộng các bất đẳng thức của tất cả $\binom{s}{p}$ tập con có $p$ phần tử. Mỗi đỉnh thuộc $\binom{s - 1}{p - 1}$ tập con trong số đó. Chia cho số này:
$$ x(S) \le \binom{s}{p} \Big/ \binom{s - 1}{p - 1} = \frac{s}{p} < 2 . $$
Các hệ số là số nguyên, nên thêm một vòng nữa cho $x(S) \le 1$. Bây giờ lấy $S = Q$: chỉ cần $q \le 2^t + 1$ là đủ.
:::

::: solution exr:tuni-coloring-system
Cho $x_{vi} = 1$ có nghĩa là đỉnh $v$ có màu $i$, và $y_i = 1$ có nghĩa là màu $i$ được dùng. Bài toán là
$$ \min \sum_{i=1}^k y_i, \qquad \sum_{i=1}^k x_{vi} = 1 \ (v \in V), \qquad x_{ui} + x_{vi} \le y_i \ (uv \in E), \qquad x_{vi} \le y_i , $$
với mọi ẩn bằng 0 hoặc 1. Các bất đẳng thức cuối cần cho các đỉnh không có cạnh. Một cách tô màu với nhiều nhất $k$ màu cho một nghiệm, và một nghiệm cho một cách tô màu với các màu $i$ có $y_i = 1$.

Trong bài toán nới lỏng, đặt $x_{vi} = \frac1k$ và $y_i = \frac2k \le 1$. Mọi điều kiện đều đúng, và giá trị là 2. Vậy bài toán nới lỏng gần như không nói gì về các đồ thị cần nhiều màu.
:::

::: solution exr:tuni-two-parts
Đặt $Z = X \times Y$, và viết bài toán thành $\max \{cx : x - y = 0, \ (x, y) \in Z\}$. Tập $Z$ hữu hạn, và bao lồi của nó là $\operatorname{conv} X \times \operatorname{conv} Y$. Quả vậy, nếu $x = \sum_i \alpha_i x_i$ và $y = \sum_j \beta_j y_j$, thì $(x, y) = \sum_{i, j} \alpha_i \beta_j (x_i, y_j)$. Bao lồi này là một tập đa diện hữu tỉ $Q$ có các góc nguyên, nên $Q_I = Q$. Nó có thể chứa nhiều điểm nguyên hơn $Z$, nhưng các điểm này không làm thay đổi giá trị lớn nhất $L(\lambda)$ của một hàm tuyến tính. Vậy @thm:tuni-geoffrion, áp dụng cho các phương trình, cho ta
$$ \min_\lambda L(\lambda) = \max \{cx : x = y, \ x \in \operatorname{conv} X, \ y \in \operatorname{conv} Y\} , $$
và đó là khẳng định. Ở đây $L(\lambda) = \max_{x \in X} (c - \lambda)x + \max_{y \in Y} \lambda y$: hai bài toán dễ.
:::

::: solution exr:tuni-ratio
Lấy $n \ge 2r$ và $n \ge 2$, và xét $\max x_1 + \dots + x_n$ với $x_i + x_j \le 1$ cho mọi $i < j$. Một nghiệm nguyên có nhiều nhất một số 1, nên $\operatorname{opt} = 1$. Điểm có mọi phần tử $\frac12$ cho $\operatorname{lp} \ge \frac n2 \ge r$. Với một ma trận unimodular hoàn toàn và các vế phải nguyên, điều này không thể xảy ra: khi đó $\operatorname{lp} = \operatorname{opt}$ theo @cor:tuni-both-integer.
:::

::: solution exr:tuni-inverse
Giả sử $A$ có $n$ hàng. Khi đó $\det A = \pm 1$, và $(A, I)$ unimodular hoàn toàn. Ta có $A^{-1}(A, I) = (I, A^{-1})$. Gọi $S$ là ma trận con của $A^{-1}$ với các hàng $I_0$ và các cột $J_0$, trong đó $\lvert I_0 \rvert = \lvert J_0 \rvert = k$. Trong $(I, A^{-1})$, chọn $n - k$ cột đơn vị $e_i$ với $i \notin I_0$ và các cột $J_0$ của $A^{-1}$. Chúng tạo thành một ma trận vuông $C$. Khai triển định thức của nó theo các cột đơn vị. Phần còn lại là $\det C = \pm \det S$. Gọi $B$ là ma trận gồm các cột tương ứng của $(A, I)$. Khi đó $C = A^{-1}B$, nên $\det S = \pm \det B / \det A$. Vì $\det B \in \{0, 1, -1\}$ và $\det A = \pm 1$, chứng minh xong.
:::

::: solution exr:tuni-odd-cycles
Gọi $C$ là một chu trình có $2k + 1$ đỉnh. Mỗi đỉnh thuộc hai cạnh của $C$, nên độ dài của $C$ là $(2k + 1) - 2x(V(C))$. Số này nhỏ hơn 1 khi và chỉ khi $x(V(C)) > k$. Các độ dài không âm nhờ các bất đẳng thức của các cạnh.

Lấy hai đỉnh $v^+$ và $v^-$ cho mỗi đỉnh $v$, và với mỗi cạnh $uv$, lấy các cạnh $u^+v^-$ và $u^-v^+$ có độ dài của $uv$. Một đường đi từ $v^+$ đến $v^-$ là một hành trình khép kín có số cạnh lẻ đi qua $v$. Một hành trình như thế chứa một chu trình lẻ: nếu một đỉnh xuất hiện hai lần, ta tách hành trình thành hai hành trình khép kín, và một trong hai có số cạnh lẻ. Các phần khác có độ dài ít nhất là 0, nên chu trình lẻ này không dài hơn hành trình. Ngược lại, một chu trình lẻ đi qua $v$ cho một đường đi từ $v^+$ đến $v^-$ có cùng độ dài. Vậy với mỗi $v$, hãy tính một đường đi ngắn nhất từ $v^+$ đến $v^-$ bằng thuật toán Dijkstra. Nếu độ dài nhỏ nhất nhỏ hơn 1, thì hành trình của nó chứa một chu trình bị vi phạm. Nếu độ dài nhỏ nhất ít nhất là 1, thì mọi bất đẳng thức chu trình lẻ đều đúng.
:::

::: solution exr:tuni-long-triangle
Với $0 < x \le k$, các điểm $(x, y)$ của $P_k$ có $\frac{x}{2k} \le y \le 1 - \frac{x}{2k}$, nên $0 < y < 1$. Vậy $(0, 0)$ và $(0, 1)$ là những điểm nguyên duy nhất, và bao nguyên là đoạn thẳng nối hai điểm này.

Mỗi nhát cắt có được từ một bất đẳng thức $\alpha x + \beta y \le \delta$ đúng trên $P_k$ với $\alpha$ và $\beta$ nguyên. Ta phải chứng minh $(k - 1)\alpha + \frac{\beta}{2} \le \lfloor \delta \rfloor$. Từ các góc, ta biết $\delta \ge 0$, $\delta \ge \beta$ và $\delta \ge k\alpha + \frac{\beta}{2}$. Nếu $\alpha \ge 1$, thì vế trái nhiều nhất là $\delta - \alpha \le \delta - 1 < \lfloor \delta \rfloor$. Nếu $\alpha \le 0$, thì vế trái nhiều nhất là $\frac{\beta}{2} \le \max(0, \beta)$, và đây là một số nguyên không lớn hơn $\delta$.

Các góc $(0, 0)$ và $(0, 1)$ vẫn nằm trong mọi bao đóng. Vậy $P_k'$ chứa $P_{k-1}$. Nếu $P \subseteq Q$, thì $P' \subseteq Q'$. Vậy $P_k^{(i)}$ chứa $P_{k - i}$ với $i < k$, và $P_k^{(k - 1)}$ chứa $(1, \frac12)$, một điểm không thuộc bao nguyên. Vậy cần ít nhất $k$ vòng.
:::

::: solution exr:tuni-cube-rounds
*Phần 1.* Một nhát cắt của $P$ đúng trên $F$ như một nhát cắt của $F$, nên $F' \subseteq P' \cap F$. Giả sử $ux \le \gamma$ đúng trên $F$ với một hàng nguyên $u$. Theo tính đối ngẫu, có một $\lambda$ như trong gợi ý; vì $wx \le \delta$ trên $P$, mọi $\lambda$ lớn hơn cũng dùng được, nên ta chọn được một số nguyên. Nếu $F$ rỗng, thì với $\gamma$ bất kỳ, hãy chọn $\lambda$ đủ lớn để bất đẳng thức đúng. Sau khi làm tròn, $(u + \lambda w)x \le \lfloor \gamma \rfloor + \lambda \delta$ đúng trên $P'$. Trên $P' \cap F$, điều này nói rằng $ux \le \lfloor \gamma \rfloor$.

*Phần 2.* Với $n = 1$, ta có $\varepsilon \le x_1 \le 1 - \varepsilon$ trên $P$ với một $\varepsilon > 0$ nào đó, hoặc $P$ rỗng. Một vòng cho $x_1 \ge 1$ và $x_1 \le 0$. Với $n \ge 2$, phần $F$ của $P$ có $x_n = 0$ nằm trong một hình lập phương có số chiều $n - 1$ và không có điểm nguyên nào. Vậy $F^{(n-1)} = \emptyset$, và theo phần 1, dùng $n - 1$ lần, $P^{(n-1)}$ không có điểm nào với $x_n = 0$. Với $x_n = 1$ cũng vậy. Vậy $\varepsilon \le x_n \le 1 - \varepsilon$ trên $P^{(n - 1)}$, và thêm một vòng nữa làm cho nó rỗng.

*Phần 3.* Gọi $F$ là phần của $P^{(s)}$ có $ux = \delta$. Nó không có điểm nguyên nào, vì $\delta > \gamma$. Theo phần 2, bao đóng của nó sau $n$ vòng là rỗng, nên theo phần 1, trong $P^{(s + n)}$ không có điểm nào với $ux = \delta$. Vậy giá trị lớn nhất của $ux$ trên đa diện lồi này nhỏ hơn $\delta$, và thêm một vòng nữa cho $ux \le \delta - 1$.

*Phần 4.* Nếu $P_I = \emptyset$, thì $t = n$ là đủ. Nếu $P_I$ khác rỗng, thì $P_I$ có hữu hạn bất đẳng thức $ux \le \gamma$ với dữ liệu nguyên. Trên hình lập phương, $ux$ nhiều nhất là tổng $u^+$ của các phần tử dương của $u$. Vậy $(n + 1)(u^+ - \gamma)$ vòng là đủ cho bất đẳng thức này, và $t$ là số lớn nhất trong các số ấy.
:::

::: solution exr:tuni-random-tests
Các hàm `ByDeterminants` và `ByColors` của gói `examples/C7/integer` thực hiện hai phép thử. Trong lần chạy của chúng tôi, 117 trong 1000 ma trận unimodular hoàn toàn, và hai phép thử cho cùng câu trả lời trên mọi ma trận, như @thm:tuni-ghouila-houri nói. Con số của bạn sẽ gần với con số này. Trong một ma trận lớn hơn có nhiều ma trận con vuông hơn, và ma trận con nào cũng có thể làm hỏng tính chất. Vậy tỉ lệ các ma trận unimodular hoàn toàn trở nên nhỏ hơn.
:::

::: solution exr:tuni-lean-incidence
Chứng minh là một phép quy nạp theo cỡ của ma trận con. Nếu có một cột có nhiều nhất một phần tử khác 0, hãy khai triển theo cột này. Nếu không có cột nào như thế, thì mỗi cột có một $1$ và một $-1$, nên tổng của các hàng là 0, và định thức là 0.

```lean
import Mathlib

open Matrix in
/-- The incidence matrix of a directed graph, with -1 at the tail and 1 at the head. -/
theorem incidence_isTotallyUnimodular {V E : Type*} [DecidableEq V] (tail head : E → V) :
    (Matrix.of fun (v : V) (e : E) =>
      (if head e = v then (1 : ℤ) else 0) - (if tail e = v then 1 else 0)).IsTotallyUnimodular := by
  set A : Matrix V E ℤ := Matrix.of fun v e =>
    (if head e = v then (1 : ℤ) else 0) - (if tail e = v then 1 else 0) with hA
  intro k
  induction k with
  | zero => intro f g _ _; exact ⟨1, by simp⟩
  | succ k ih =>
    intro f g hf hg
    by_cases h : ∃ j, ∃ i₀, ∀ i, i ≠ i₀ → A (f i) (g j) = 0
    · -- a column with at most one entry that is not 0
      obtain ⟨j, i₀, h0⟩ := h
      rw [det_succ_column _ j, Finset.sum_eq_single i₀
        (fun i _ hi => by simp [h0 i hi]) (by simp)]
      obtain ⟨s, hs⟩ := ih (f ∘ i₀.succAbove) (g ∘ j.succAbove)
        (hf.comp Fin.succAbove_right_injective) (hg.comp Fin.succAbove_right_injective)
      have hm : ((A.submatrix f g).submatrix i₀.succAbove j.succAbove).det = s := by
        rw [submatrix_submatrix]; exact hs.symm
      rw [hm, submatrix_apply]
      have ha : A (f i₀) (g j) = 0 ∨ A (f i₀) (g j) = 1 ∨ A (f i₀) (g j) = -1 := by
        simp only [hA, of_apply]; split_ifs <;> simp
      rcases neg_one_pow_eq_or ℤ (i₀ + j : ℕ) with hp | hp <;> rw [hp] <;>
        rcases ha with ha | ha | ha <;> rw [ha]
      · exact ⟨0, by simp⟩
      · exact ⟨s, by simp⟩
      · exact ⟨-s, by simp⟩
      · exact ⟨0, by simp⟩
      · exact ⟨-s, by simp⟩
      · exact ⟨s, by simp⟩
    · -- each column has a 1 and a -1, and the sum of the rows is 0
      push Not at h
      have hd : (A.submatrix f g).det = 0 := by
        rw [← exists_vecMul_eq_zero_iff]
        refine ⟨fun _ => 1, fun h1 => by simpa using congrFun h1 0, ?_⟩
        funext j
        obtain ⟨i₁, -, h₁⟩ := h j 0
        obtain ⟨i₂, h₂₁, h₂⟩ := h j i₁
        have hne : f i₂ ≠ f i₁ := fun e => h₂₁ (hf e)
        have key : (∃ i, head (g j) = f i) ∧ ∃ i, tail (g j) = f i := by
          simp only [hA, of_apply] at h₁ h₂
          split_ifs at h₁ h₂ <;> simp_all
        obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := key
        simp [vecMul, dotProduct, hA, ha, hb, hf.eq_iff, Finset.sum_sub_distrib]
      exact ⟨0, by simp [hd]⟩
```

Định nghĩa trong Mathlib chỉ yêu cầu với các ma trận con có các hàng và các cột khác nhau, và ở đây điều này quan trọng: `hf` nói rằng các hàng khác nhau.
:::
