---
title: "Lời giải"
source: content/C7-combinatorial-optimization/11-semidefinite/solutions.md
source_hash: "2f7bd0dc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdpr-opening
1. Lấy các mũi tên có góc 120 độ. Giá trị là $3 \cdot \frac12 (1 + \frac12) = \frac94$. Tính trung bình, một đường thẳng ngẫu nhiên tách $3 \cdot \frac23 = 2$ cặp, và lát cắt lớn nhất có 2 cạnh.
2. Hai mũi tên đối nhau lần lượt xen kẽ, $e, -e, e, -e, e, -e$. Mỗi số hạng bằng 1, và giá trị là 6. Mỗi đường thẳng không đi qua mũi tên nào tách cả sáu cặp.
3. Ba người ngồi liền nhau trong một phòng cho hai cặp ở cùng nhau. Vậy nhiều nhất 3 trong 5 cặp bị tách.
:::

::: answer chk:sdpr-vectors
1. Phần tử 1 nói rằng $v_1 = v_2$. Vậy $x_{23} = v_2 \cdot v_3 = v_1 \cdot v_3 = 0$, và đây là số duy nhất. Với $v_3$ trực giao với $v_1$ thì được.
2. Lấy $v_1 = -v_2$ với giá trị 5, và $y = (\frac52, \frac52)$ với tổng 5. Ma trận $\operatorname{Diag}(y) - \frac14 L$ có mọi phần tử bằng $\frac54$, nên nó nửa xác định dương.
3. Có. Cực đại hóa một số $t$ với điều kiện $2 - 2 v_i \cdot v_j \ge t$ với mọi $i \neq j$. Ở đây số $t$ ít nhất là 0, nên $t = v_0 \cdot v_0$ với một vectơ $v_0$ nữa, và mọi điều kiện tuyến tính theo các tích trong.
4. Nó nói rằng $v_1 = v_2$. Các đỉnh 1 và 2 phải ở cùng một phía.
:::

::: answer chk:sdpr-rounding
1. Cả hai số là $\frac12$.
2. Một phía có vectơ $e$ và phía kia có $-e$. Với xác suất 1, số $g \cdot e$ khác 0, và khi đó mặt phẳng tách hai phía. Mọi cạnh bị cắt.
3. Mọi đỉnh ở cùng một phía, và lát cắt rỗng. Giá trị của nghiệm này là $Z = 0$, nên định lý chỉ bảo đảm số 0. Nghiệm này chấp nhận được nhưng nói chung không tối ưu.
4. Với $\theta = 90^\circ$ và với $\theta = 180^\circ$. Theo bảng và @fig:sdpr-constant, mặt phẳng có số lớn hơn trước 90 độ, và bài toán quy hoạch có số lớn hơn giữa 90 và 180 độ.
:::

::: answer chk:sdpr-bound
1. Chu trình này là đồ thị hai phía, nên giá trị là 4. Trị riêng lớn nhất là $2 - 2\cos\pi = 4$, và $y = (1, 1, 1, 1)$ là một nghiệm tối ưu của bài toán đối ngẫu.
2. Theo @eq:sdpr-sandwich, nó có ít nhất $87.856$ cạnh, và đây là một số nguyên. Vậy nó có từ 88 đến 100 cạnh.
3. Mọi hoán vị giữ nguyên các trọng số, nên giá trị là $\frac{4 \cdot 4}{4} = 4$. Hai đỉnh ở mỗi phía cho một lát cắt có 4 cạnh.
4. Không hoán vị nào giữ nguyên các cạnh mà đưa tâm đến một lá. Vậy các phần tử trên đường chéo của $P$ không nhất thiết bằng nhau. Vectơ riêng ứng với 4 có tọa độ 3 ở tâm và $-1$ ở các lá, nên chúng là $\frac{9}{12}$ và $\frac{1}{12}$.
:::

::: answer chk:sdpr-solve
1. Không. Ma trận này không chấp nhận được, và cả giá trị của một ma trận chấp nhận được cũng không phải là cận trên nếu ma trận đó không tối ưu. Một cận trên đến từ bài toán đối ngẫu, sau khi nó được sửa.
2. Với $n = 3$, ta có $\frac{2 \cdot 3}{2} = 3$, nên định lý cho phép 2 chiều. Với $n = 10$, ta có $\frac{4 \cdot 5}{2} = 10$, nên định lý cho phép 4 chiều.
3. Ở đường đi. Nếu $X$ tối ưu, giá trị không thể tăng theo hướng nào, nên hệ số của $t$ bằng 0. Với một $X$ chỉ chấp nhận được, giá trị có thể giảm trên đường đến điểm cuối.
:::

::: answer chk:sdpr-quadratic
1. Dạng toàn phương là $(x_1 + \dots + x_n)^2$ với các dấu và $\lVert v_1 + \dots + v_n \rVert^2$ với các vectơ. Cả hai nhiều nhất là $n^2$, với dấu bằng nếu tất cả bằng nhau. Khi đó phép làm tròn cho các dấu bằng nhau và giá trị $n^2$ trong mọi lần.
2. Hai số hạng là $0.25$ và $\frac{1}{384} = 0.00260\ldots$, có tổng $0.25260\ldots$ Các số hạng tiếp theo cộng thêm ít hơn $0.0001$.
:::

::: answer chk:sdpr-two-sat
1. Các literal có các vectơ $-v_1$ và $-v_2$, nên mệnh đề tuyển được tính là $\frac14 (3 - v_0 \cdot v_1 - v_0 \cdot v_2 - v_1 \cdot v_2)$. Cả hai đúng: $\frac14 (3 - 3) = 0$. Một đúng, một sai: $\frac14 (3 - 1 + 1 + 1) = 1$. Cả hai sai: $\frac14 (3 + 1 + 1 - 1) = 1$.
2. Đúng một trong hai mệnh đề tuyển là đúng, nên giá trị tối ưu là 1. Bài toán quy hoạch có giá trị $\frac12 (1 + v_0 \cdot v_1) + \frac12 (1 - v_0 \cdot v_1) = 1$ với mọi vectơ. Sau khi làm tròn, đúng một mệnh đề tuyển là đúng.
3. Hơn $0.878 \, m$ mệnh đề tuyển. Một đồng xu cân đối cho $\frac34 m$.
:::

::: answer chk:sdpr-coloring
1. Quay $\frac67 \pi$ trong mỗi bước, tức là $154.28\ldots$ độ. Sau bảy bước, ta đã quay đúng ba vòng. Hai đỉnh kề nhau có góc lớn hơn 120 độ.
2. $t = \log_3 27 + 2 = 5$ mặt phẳng và nhiều nhất $2^5 = 32$ màu.
3. Nó tách hai phía, với xác suất 1. Vậy nó tìm được một cách tô hai màu.
:::

::: answer chk:sdpr-computing
1. Lát cắt lớn nhất nhiều nhất là 34. Định lý đúng với mọi vectơ đơn vị, nên có một mặt phẳng cho ít nhất $0.878 \cdot 31.2 = 27.3\ldots$ cạnh, và lát cắt lớn nhất có ít nhất 28 cạnh. Ta không biết các vectơ có tối ưu hay không. Giá trị tốt nhất nằm giữa 31.2 và 34.9.
2. Với đỉnh 1, $s_1 = v_2 + v_3 = (0, 2)$, nên $v_1$ trở thành $(0, -1)$. Giá trị trước đó là $\frac12 + \frac12 + 0 = 1$, và sau bước này là $1 + 1 + 0 = 2$. Với đỉnh 2, $s_2 = (0, -1) + (0, 1) = 0$, và $v_2$ giữ nguyên. Với đỉnh 3, cũng có $s_3 = 0$. Vòng này kết thúc với giá trị 2, dưới giá trị tốt nhất $\frac94$.
3. $0.95 > \frac{16}{17}$, nên P = NP theo định lý của Håstad.
:::

## Bài tập

::: solution exr:sdpr-two-vertices
Bài toán quy hoạch là: cực đại hóa $\frac w2 (1 - s)$ với $-1 \le s \le 1$, vì $s = v_1 \cdot v_2$ nhận đúng các giá trị này. Với $w > 0$, $s$ tốt nhất là $-1$, với giá trị $w$. Đây là lát cắt tách hai đỉnh. Với $w < 0$, $s$ tốt nhất là 1, với giá trị 0. Đây là lát cắt rỗng. Vậy trong cả hai trường hợp, giá trị là trọng số của một lát cắt.
:::

::: solution exr:sdpr-bipartite
Không số hạng $\frac12 (1 - v_i \cdot v_j)$ nào lớn hơn 1, nên giá trị nhiều nhất là tổng trọng số $W$. Lấy một vectơ đơn vị $e$, cho một phía $e$ và cho phía kia $-e$. Mọi số hạng bằng 1, nên giá trị là $W$.

Trong một nghiệm tối ưu, mỗi số hạng bằng 1, vì mọi trọng số là dương. Vậy $v_i \cdot v_j = -1$ và $v_j = -v_i$ với mỗi cạnh. Bắt đầu tại một đỉnh với vectơ $e$. Đồ thị liên thông, nên mọi vectơ khác được xác định theo: chúng là $e$ ở phía của đỉnh này và là $-e$ ở phía kia. Các nghiệm tối ưu đúng là các nghiệm này, mỗi vectơ đơn vị $e$ cho một nghiệm.
:::

::: solution exr:sdpr-right-angle
1. Xác suất là $\frac{90}{180} = \frac12$.
2. Mỗi cặp trong ba cặp bị tách với xác suất $\frac12$, nên số kỳ vọng là $\frac32$.
3. Một mặt phẳng không tách cặp nào hoặc tách đúng hai cặp, vì ba dấu đều bằng nhau hoặc chia thành 2 và 1. Gọi $p$ là xác suất của trường hợp hai cặp. Khi đó $2p = \frac32$, nên $p = \frac34$. Cả ba ở cùng một phía với xác suất $\frac14$.
:::

::: solution exr:sdpr-three-by-three
*Ma trận thứ nhất: có.* Lấy $v_1 = (1, 0)$, $v_2 = (0, 1)$ và $v_3 = (0.8, 0.6)$. Một chiều là không đủ, vì $v_1 \cdot v_2 = 0$.

*Ma trận thứ hai: không.* Nếu có các vectơ như vậy, thì
$$ \lVert v_2 + v_3 - 1.8 \, v_1 \rVert^2 = 2 + 2 \cdot 0.1 - 2 \cdot 1.8 \cdot 1.8 + 1.8^2 = 2.2 - 3.24 < 0 , $$
và điều này là không thể. Nói theo góc: $v_2$ và $v_3$ đều cách $v_1$ ít hơn 26 độ, nhưng chúng sẽ có góc lớn hơn 84 độ.
:::

::: solution exr:sdpr-complete
Ta có $0 \le \lVert v_1 + \dots + v_n \rVert^2 = n + 2 \sum_{i<j} v_i \cdot v_j$. Vậy tổng của mọi $v_i \cdot v_j$ với $i < j$ ít nhất là $-\frac n2$, và giá trị của bài toán quy hoạch là
$$ \frac12 \Bigl( \frac{n(n-1)}{2} - \sum_{i<j} v_i \cdot v_j \Bigr) \le \frac12 \Bigl( \frac{n(n-1)}{2} + \frac n2 \Bigr) = \frac{n^2}{4} . $$
Dấu bằng xảy ra nếu tổng của các vectơ bằng 0. Các đỉnh của một đa giác đều có $n$ đỉnh làm được điều này, và với $n = 2$ là hai vectơ đối nhau.

Một lát cắt có $k$ đỉnh ở một phía có $k(n - k)$ cạnh. Lát cắt lớn nhất có $\frac{n^2}{4}$ cạnh với $n$ chẵn và $\frac{n^2 - 1}{4}$ cạnh với $n$ lẻ. Vậy bài toán quy hoạch chính xác với $n$ chẵn, và với $n$ lẻ thì thương là $1 - \frac{1}{n^2}$.
:::

::: solution exr:sdpr-directed
*Phần 1.* Đỉnh $i$ ở trong $U$ nếu $v_i = v_0$, và ở ngoài nếu $v_i = -v_0$. Cung từ $i$ đến $j$ được tính nếu $i$ ở trong $U$ còn $j$ thì không. Với các dấu, điều này là
$$ \frac{1 + v_0 \cdot v_i}{2} \cdot \frac{1 - v_0 \cdot v_j}{2} = \frac{1 + v_0 \cdot v_i - v_0 \cdot v_j - v_i \cdot v_j}{4} . $$
Cực đại hóa tổng của $w$ nhân với vế phải trên mọi vectơ đơn vị.

*Phần 2.* Với chu trình $1, 2, 3$, các số hạng có $v_0$ triệt tiêu. Giá trị là $\frac14 (3 - v_1 \cdot v_2 - v_2 \cdot v_3 - v_3 \cdot v_1)$, và theo @ex:sdpr-triangle nó nhiều nhất là $\frac14 (3 + \frac32) = \frac98$. Ba vectơ có góc 120 độ đạt được số này. Giá trị tối ưu là 1: một tập gồm một hoặc hai đỉnh có một cung đi ra khỏi nó.

*Phần 3.* Lấy $v_0 = (1, 0, 0)$ và $v_i = (\frac12, \frac{\sqrt3}{2}, 0)$. Với $v_j = (-\frac12, a, b)$, ta cần $-\frac14 + \frac{\sqrt3}{2} a = -\frac12$, nên $a = -\frac{1}{2\sqrt3}$, và $b^2 = 1 - \frac14 - \frac1{12} = \frac23$. Bài toán quy hoạch gán cho cung này giá trị $\frac14 (1 + \frac12 + \frac12 + \frac12) = \frac58$.

Trong ba cặp của $v_0, v_i, v_j$, mặt phẳng không tách cặp nào hoặc tách hai cặp. Các góc là 60, 120 và 120 độ, nên các cặp bị tách với các xác suất $\frac13, \frac23, \frac23$. Cung được tính nếu $v_0, v_j$ và $v_i, v_j$ là hai cặp bị tách. Điều này có xác suất $\frac12 (\frac23 + \frac23 - \frac13) = \frac12$. Thương là $\frac12 : \frac58 = 0.8 < \alpha_{\mathrm{GW}}$. Vậy hằng số $\alpha_{\mathrm{GW}}$ không suy ra được theo từng số hạng. Chứng minh của @thm:sdpr-max-2sat không dùng được ở đây vì một hằng số âm: số hạng là một tổng của các số $\frac12 (1 \pm u \cdot v)$ với thừa số $\frac12$ và của hằng số $-\frac12$,
$$ \frac{1 + v_0 \cdot v_i - v_0 \cdot v_j - v_i \cdot v_j}{4} = \frac12 \cdot \frac{1 + v_0 \cdot v_i}{2} + \frac12 \cdot \frac{1 - v_0 \cdot v_j}{2} + \frac12 \cdot \frac{1 - v_i \cdot v_j}{2} - \frac12 . $$
:::

::: solution exr:sdpr-triangles
*Phần 1.* Với các dấu $a, b, c$, ta có $ab + bc + ac = \frac12 \bigl( (a + b + c)^2 - 3 \bigr) \ge \frac12 (1 - 3) = -1$, vì tổng của ba dấu là số lẻ. Đây là bất đẳng thức thứ nhất. Bất đẳng thức thứ hai là bất đẳng thức thứ nhất khi thay $x_k$ bằng $-x_k$. Vậy mỗi lát cắt vẫn chấp nhận được.

*Phần 2.* Dùng bất đẳng thức thứ nhất cho các đỉnh 1, 2, 3 và cho 3, 4, 5, và bất đẳng thức thứ hai với $i = 1$, $j = 5$, $k = 3$:
$$ x_{12} + x_{23} + x_{13} \ge -1 , \qquad x_{34} + x_{45} + x_{35} \ge -1 , \qquad x_{15} - x_{35} - x_{13} \ge -1 . $$
Trong tổng, $x_{13}$ và $x_{35}$ triệt tiêu, và còn lại $x_{12} + x_{23} + x_{34} + x_{45} + x_{15} \ge -3$. Vậy giá trị nhiều nhất là $\frac12 (5 + 3) = 4$, và lát cắt lớn nhất có giá trị này.

*Phần 3.* Không. Các vectơ 1 và 3 có góc $360 - 288 = 72$ độ, nên $x_{12} + x_{23} + x_{13} = 2 \cos 144^\circ + \cos 72^\circ = -1.309\ldots < -1$.
:::

::: solution exr:sdpr-half
*Phần 1.* Mọi góc là $\frac\pi2$, nên mỗi cạnh bị tách với xác suất $\frac12$, và trọng số kỳ vọng là $\frac12 W$. Có một mặt phẳng cho ít nhất giá trị trung bình.

*Phần 2.* Ma trận có các số 1 trên đường chéo và $-\frac{1}{n-1}$ ở ngoài là $\frac{n}{n-1} I - \frac{1}{n-1} J$, trong đó $J$ có mọi phần tử bằng 1. Với một vectơ $z$, giá trị dạng toàn phương của nó là $\frac{1}{n-1} \bigl( n \sum_i z_i^2 - (\sum_i z_i)^2 \bigr) \ge 0$, theo bất đẳng thức Cauchy-Schwarz. Vậy @prop:sdpr-gram cho các vectơ. Mỗi cạnh bị tách với xác suất
$$ \frac1\pi \arccos \Bigl( -\frac{1}{n-1} \Bigr) = \frac12 + \frac1\pi \arcsin \frac{1}{n-1} \ge \frac12 + \frac{1}{\pi(n-1)} , $$
vì $\arcsin t \ge t$ với $0 \le t \le 1$. Nhân với các trọng số rồi cộng lại.
:::

::: solution exr:sdpr-corners
*Phần 1.* Ba phần tử ở ngoài đường chéo là 1 hoặc $-1$. Nếu một ma trận như vậy là $(1 - t) Y + t Z$ với $0 < t < 1$ và $Y, Z \in K$, thì mỗi phần tử 1 là một trung bình của hai số nhiều nhất là 1, nên cả hai số bằng 1. Với $-1$ cũng như vậy. Do đó $Y = Z$.

*Phần 2.* Cho $X$ có các vectơ đơn vị $v_1, v_2, v_3$ trong mặt phẳng. Không có hai vectơ nào trong số đó song song, vì không phần tử nào là 1 hoặc $-1$. Ba vectơ trong mặt phẳng thỏa mãn một phương trình $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ với $c \neq 0$. Nếu một $c_i$ bằng 0, thì hai vectơ kia song song. Vậy mọi $c_i$ khác 0, và $c^{\mathsf T} X c = 0$.

Giả sử $X = (1 - t) Y + t Z$ với $0 < t < 1$. Cả $c^{\mathsf T} Y c$ và $c^{\mathsf T} Z c$ ít nhất là 0, và trung bình của chúng bằng 0, nên cả hai bằng 0. Với các vectơ $u_i$ của $Y$, điều này nói rằng $c_1 u_1 + c_2 u_2 + c_3 u_3 = 0$. Do đó $c_3^2 = \lVert c_1 u_1 + c_2 u_2 \rVert^2 = c_1^2 + c_2^2 + 2 c_1 c_2 \, y_{12}$, và phương trình này xác định $y_{12}$. Với $y_{13}$ và $y_{23}$ cũng như vậy. Vậy $Y$ được xác định bởi $c$, và $Y = Z = X$.

*Phần 3.* Nếu $X$ có hạng 3, nó xác định dương. Các thay đổi nhỏ của $x_{12}$ theo cả hai hướng vẫn ở trong $K$, nên $X$ không là điểm cực biên. Nếu hạng là 2 và có một phần tử bằng $\pm 1$, chẳng hạn $x_{12} = \sigma$, thì $v_2 = \sigma v_1$ và $x_{23} = \sigma x_{13}$. Các ma trận với $x_{12} = \sigma$, $x_{13} = s$, $x_{23} = \sigma s$ với $-1 \le s \le 1$ là một đoạn thẳng trong $K$. Vì hạng là 2, $\lvert x_{13} \rvert < 1$, và $X$ ở bên trong đoạn thẳng. Nếu hạng là 1, mọi vectơ là $e$ hoặc $-e$, và $X$ là một trong bốn ma trận của phần 1.
:::

::: solution exr:sdpr-near-bipartite
*Phần 1.* Đặt $\beta = \frac12 (\pi - \theta) \in [0, \frac\pi2]$. Khi đó $q = \frac12 (1 + \cos\theta) = \cos^2 \frac\theta2 = \sin^2 \beta$. Cạnh không bị tách với xác suất $1 - \frac\theta\pi = \frac{2\beta}{\pi}$. Hàm sin lõm trên $[0, \frac\pi2]$ và bằng 0 và 1 tại hai đầu, nên $\frac{2\beta}{\pi} \le \sin\beta = \sqrt q$.

*Phần 2.* Với các vectơ tối ưu, gọi $q_{ij}$ là phần mất trên cạnh $ij$. Trung bình của phần mất với các trọng số $\frac{w_{ij}}{W}$ là $\sum_{ij} \frac{w_{ij}}{W} q_{ij} = x$. Theo phần 1, trọng số kỳ vọng của các cạnh không bị tách nhiều nhất là
$$ \sum_{ij} w_{ij} \sqrt{q_{ij}} = W \sum_{ij} \frac{w_{ij}}{W} \sqrt{q_{ij}} \le W \sqrt x , $$
vì hàm căn bậc hai lõm (@prop:jensen-finite). Vậy trọng số kỳ vọng của lát cắt ít nhất là $(1 - \sqrt x) W$.

*Phần 3.* Với $n$ lẻ, bài toán quy hoạch mất một phần $x = \frac12 (1 - \cos\frac\pi n) = \sin^2 \frac{\pi}{2n}$ của số cạnh của $C_n$, và lát cắt lớn nhất mất một phần $\frac1n$. Với $n$ lớn, ta có $\sqrt x \approx \frac{\pi}{2n}$, nên lát cắt mất khoảng $\frac2\pi \sqrt x$. Vậy căn bậc hai là cần thiết, và chỉ hệ số đứng trước nó có thể tốt hơn.
:::

::: solution exr:sdpr-dimension
*Phần 1.* Các vectơ đơn vị của $\mathbb{R}^1$ là 1 và $-1$. Hai đỉnh kề nhau có tích nhiều nhất là $-\frac12$, nên chúng nhận hai dấu khác nhau. Đây là một cách tô hai màu. Ngược lại, hai màu 1 và $-1$ là một phép tô màu vectơ.

*Phần 2.* Nếu có một cách tô ba màu, hãy dùng ba vectơ có góc 120 độ. Bây giờ cho một phép tô màu vectơ trong mặt phẳng. Chia đường tròn thành ba cung 120 độ, trong đó mỗi cung chứa điểm đầu và không chứa điểm cuối của nó. Hai điểm trong cùng một cung có góc nhỏ hơn 120 độ, nên chúng không kề nhau. Ba cung là ba màu.

*Phần 3.* Tam giác không là đồ thị hai phía, và nó có một cách tô ba màu, nên số chiều là 2. Đồ thị Petersen chứa một chu trình có năm đỉnh, nên nó không là đồ thị hai phía. Các đỉnh của nó là các cặp lấy từ $\{1, \dots, 5\}$, và hai cặp rời nhau thì kề nhau. Tô đỏ các cặp có 1, tô xanh lam các cặp có 2 và không có 1, và tô xanh lục các cặp $34, 35, 45$. Hai cặp cùng màu có một phần tử chung. Vậy số chiều cũng là 2. Đồ thị Grötzsch không có cách tô ba màu nào, nên 2 chiều là không đủ, và @ex:sdpr-groetzsch cần 3. Số chiều là 3.
:::

::: solution exr:sdpr-exactly-two
*Phần 1.* Một mệnh đề tuyển có hai literal của hai biến khác nhau thì sai trong một trong bốn trường hợp, nên nó đúng với xác suất $\frac34$. Trọng số kỳ vọng là $\frac34 W$. Khi không có đồng xu, hãy quyết định lần lượt từng biến, và mỗi lần chọn giá trị làm cho trọng số kỳ vọng của các mệnh đề tuyển đúng lớn hơn, trong đó các biến chưa được quyết định vẫn là ngẫu nhiên. Trọng số kỳ vọng không bao giờ giảm, xem @prop:lpro-derandomize. Cuối cùng, nó là trọng số của các mệnh đề tuyển đúng.

*Phần 2.* Lấy bốn mệnh đề tuyển “$x$ hoặc $y$”, “$x$ hoặc $\neg y$”, “$\neg x$ hoặc $y$”, “$\neg x$ hoặc $\neg y$” với các trọng số bằng nhau. Mỗi cách chọn các giá trị chân lý làm cho đúng một mệnh đề tuyển trong số đó sai.
:::

::: solution exr:sdpr-derandomize
*Phần 1.* Bốn giá trị của $h$ tại các điểm khác nhau $x_1, \dots, x_4$ xác định $a, b, c, d$ theo môđun số nguyên tố $p$, vì ma trận có các hàng $(1, x_i, x_i^2, x_i^3)$ có định thức $\prod_{i < j} (x_j - x_i) \not\equiv 0$. Ta có $p \ge k \ge 18$, nên có bốn $x$ khác nhau. Vậy $p^4$ cách chọn $(a, b, c, d)$ tương ứng một-một với $p^4$ bộ giá trị có thể có. Do đó bốn giá trị độc lập, và mỗi giá trị phân phối đều trên $\{0, \dots, p-1\}$. Khi đó $h - \frac{p-1}{2}$ phân phối đều trên $\{-m, \dots, m\}$ với $p = 2m + 1$. Trung bình của nó là 0, mômen bậc hai của nó là $\frac{p^2 - 1}{12}$, và mômen bậc bốn của nó là $\frac{(p^2 - 1)(3p^2 - 7)}{240}$. Vậy $\mathbb{E}[\sigma^2] = 1$ và
$$ \mathbb{E}[\sigma^4] = \frac{144}{(p^2-1)^2} \cdot \frac{(p^2 - 1)(3p^2 - 7)}{240} = \frac35 \cdot \frac{3p^2 - 7}{p^2 - 1} < \frac95 < 3 . $$

*Phần 2.* Gọi $s_1, \dots, s_k$ là các hàng của $S$, và gọi $v, w$ là hai trong các vectơ $v_i$. Khi đó tích trong của hai vectơ mới là $\frac1k \sum_a Y_a$ với $Y_a = (s_a \cdot v)(s_a \cdot w)$. Ta có $\mathbb{E}[Y_a] = \sum_x v(x) w(x) = v \cdot w$. Với $a \neq b$, tích $Y_a Y_b$ là một tổng của các số hạng có hai phần tử của hàng $a$ và hai phần tử của hàng $b$. Có nhiều nhất bốn phần tử khác nhau xuất hiện, nên chúng độc lập, và $\mathbb{E}[Y_a Y_b] = \mathbb{E}[Y_a] \mathbb{E}[Y_b]$.

Với một hàng, hãy khai triển bình phương. Một tích của bốn phần tử của $s_a$ có trung bình 0, trừ khi các phần tử bằng nhau theo từng cặp. Điều này cho
$$ \mathbb{E}[Y_a^2] = \sum_x v(x)^2 w(x)^2 \, \mathbb{E}[\sigma^4] + \sum_{x \neq y} \bigl( v(x)^2 w(y)^2 + 2 v(x) w(x) v(y) w(y) \bigr) \le 1 + 2 (v \cdot w)^2 , $$
vì $\mathbb{E}[\sigma^4] \le 3$ và $v, w$ có độ dài 1. Vậy phương sai của $Y_a$ nhiều nhất là $1 + (v \cdot w)^2 \le 2$. Phương sai của trung bình của $k$ số có $\mathbb{E}[Y_a Y_b] = \mathbb{E}[Y_a] \mathbb{E}[Y_b]$ bằng tổng các phương sai chia cho $k^2$, nên nó nhiều nhất là $\frac2k$.

*Phần 3.* Với hai đỉnh, đặt $A = \lVert u_i \rVert^2 - 1$ và $B = \lVert u_j \rVert^2 - 1$. Nếu cả hai vectơ khác vectơ không, thì $u_i \cdot u_j = \lVert u_i \rVert \lVert u_j \rVert \, \hat u_i \cdot \hat u_j$, và điều này cũng đúng nếu một trong hai bằng 0. Vậy
$$ \lvert \hat u_i \cdot \hat u_j - u_i \cdot u_j \rvert \le \bigl\lvert 1 - \lVert u_i \rVert \lVert u_j \rVert \bigr\rvert \le \lvert A \rvert + \lvert B \rvert . $$
Bước cuối đúng vì $\lVert u_i \rVert \lVert u_j \rVert$ nằm giữa số nhỏ hơn và số lớn hơn trong hai bình phương $1 + A$ và $1 + B$. Theo phần 2 và $\mathbb{E}[\lvert Y \rvert] \le \sqrt{\mathbb{E}[Y^2]}$, mỗi số trong ba số $\lvert A \rvert$, $\lvert B \rvert$ và $\lvert u_i \cdot u_j - v_i \cdot v_j \rvert$ có trung bình nhiều nhất là $\sqrt{2/k}$. Vậy tính trung bình, $\hat u_i \cdot \hat u_j$ lệch khỏi $v_i \cdot v_j$ nhiều nhất $3 \sqrt{2/k}$, và giá trị kỳ vọng của bài toán quy hoạch tại các vectơ $\hat u_i$ ít nhất là
$$ \operatorname{sdp}(G, w) - \frac W2 \cdot 3 \sqrt{2/k} \ge \Bigl( 1 - 3 \sqrt{2/k} \Bigr) \operatorname{sdp}(G, w) \ge (1 - \delta) \operatorname{sdp}(G, w) . $$
Ở đây ta đã dùng $W \le 2 \operatorname{opt} \le 2 \operatorname{sdp}(G, w)$ và $k \ge 18 / \delta^2$. Có một cách chọn $a, b, c, d$ ít nhất tốt bằng trung bình.

*Phần 4.* Lấy $n$ vectơ bất kỳ $\hat u_1, \dots, \hat u_n$ trong $\mathbb{R}^k$, và đếm các mẫu dấu $(\operatorname{sign}(g \cdot \hat u_i))_{i \le n}$ của mọi $g$ mà không số nào trong các số này bằng 0. Gọi $f(n, k)$ là số mẫu lớn nhất trên mọi cách chọn các vectơ. Với $k = 1$ và với $n = 1$, nó nhiều nhất là 2. Giả sử $n, k \ge 2$. Mỗi mẫu của $n$ vectơ cho một mẫu của $n - 1$ vectơ đầu. Nếu một mẫu như vậy đến từ hai mẫu, thì có $g$ và $g'$ cho cùng các dấu trên $n - 1$ vectơ đầu và cho hai dấu khác nhau trên $\hat u_n$. Trên đoạn thẳng từ $g$ đến $g'$ có một điểm $z$ với $z \cdot \hat u_n = 0$, và nó vẫn cho cùng các dấu trên $n - 1$ vectơ đầu. Vậy mẫu này cũng đến từ các hình chiếu của những vectơ đó lên không gian $\{ z : z \cdot \hat u_n = 0 \}$ có số chiều $k - 1$. Có nhiều nhất $f(n - 1, k - 1)$ mẫu như vậy. Bằng quy nạp,
$$ f(n, k) \le f(n - 1, k) + f(n - 1, k - 1) \le 2 (n-1)^{k-1} + 2 (n-1)^{k-2} = 2 n (n-1)^{k-2} \le 2 n^{k-1} . $$

Để tìm các mẫu, hãy lấy lần lượt từng vectơ và giữ danh sách mọi mẫu của $j$ vectơ đầu. Với mỗi mẫu $\varepsilon$ trong danh sách và với mỗi dấu của vectơ tiếp theo, kiểm tra xem các bất đẳng thức $\varepsilon_i \, \hat u_i \cdot g \ge 1$ với $i \le j + 1$ có một nghiệm $g \in \mathbb{R}^k$ hay không. Nếu chúng có nghiệm, thì ta có thể dùng phần 3 và phần 4 của @thm:pldy-faces. Chúng cho một tập gồm nhiều nhất $k$ bất đẳng thức có tính chất này: nếu ta biến các bất đẳng thức trong tập thành phương trình, thì mọi nghiệm của các phương trình đó thỏa mãn các bất đẳng thức còn lại. Vậy ta thử mọi tập gồm nhiều nhất $k$ bất đẳng thức, giải các phương trình tuyến tính, và kiểm tra một nghiệm. Với $k$ cố định, có nhiều nhất $4 n^{k-1}$ ứng viên, và với mỗi ứng viên, số hệ nhỏ cần giải bị chặn bởi một đa thức.

*Phần 5.* Vì $\delta$ cố định, $k$ cố định. Ta có thể lấy $r \le n$. Giữa $kr$ và $2kr$ có một số nguyên tố, theo định đề Bertrand, mà ta dùng nhưng không chứng minh. Vậy $p \le 2kn$. Thử cả $p^4$ cách chọn $a, b, c, d$ và giữ các vectơ $\hat u_i \in \mathbb{R}^k$ có giá trị lớn nhất, và giá trị này ít nhất là $(1 - \delta) \operatorname{sdp}(G, w)$. Theo @thm:sdpr-goemans-williamson, một mặt phẳng ngẫu nhiên cho các vectơ này cho trọng số kỳ vọng ít nhất là $\alpha_{\mathrm{GW}} (1 - \delta) \operatorname{sdp}(G, w)$. Với xác suất 1, nó không chứa $\hat u_i$ nào, nên lát cắt của nó nằm trong các cách chia của phần 4. Cách chia tốt nhất trong danh sách có ít nhất trọng số này.
:::

::: solution exr:sdpr-clusters
*Phần 1.* Đánh số các nhóm, và cho các bức ảnh trong nhóm $k$ vectơ đơn vị $e_k$. Khi đó $v_i \cdot v_j$ bằng 1 trong cùng một nhóm và bằng 0 trong trường hợp còn lại, nên các vectơ chấp nhận được, và giá trị của bài toán quy hoạch đúng bằng tổng lợi ích.

*Phần 2.* Hai mặt phẳng độc lập, nên xác suất là $(1 - s)^2$ với $s = \frac\theta\pi$. Điều kiện $v_i \cdot v_j \ge 0$ nói rằng $0 \le s \le \frac12$.

*Phần 3.* Lợi ích kỳ vọng của cặp này là $p_{ij} (1 - s)^2 + m_{ij} (2s - s^2)$, và bài toán quy hoạch gán cho cặp này giá trị $p_{ij} \cos \pi s + m_{ij} (1 - \cos \pi s)$. Vậy với $0 \le s \le \frac12$ ta cần
$$ (1 - s)^2 \ge \tfrac34 \cos \pi s \qquad \text{và} \qquad 2s - s^2 \ge \tfrac34 (1 - \cos \pi s) . $$
Với bất đẳng thức thứ nhất, đặt $f(s) = (1 - s)^2 - \frac34 \cos \pi s$. Đạo hàm bậc hai $2 + \frac34 \pi^2 \cos \pi s$ là dương, nên $f$ lồi và nằm phía trên mỗi tiếp tuyến của nó. Tại $s_0 = 0.23$, ta có $f(s_0) = 0.0303\ldots$ và $f'(s_0) = 0.018\ldots$ Vậy $f(s) \ge 0.030 - 0.019 \cdot 0.23 > 0$ với $0 \le s \le s_0$, và $f(s) \ge 0.030$ với $s$ lớn hơn.

Với bất đẳng thức thứ hai, đặt $h(s) = 2s - s^2 - \frac34 + \frac34 \cos \pi s$. Đạo hàm bậc hai $-2 - \frac34 \pi^2 \cos \pi s$ là âm, nên $h$ lõm. Vì $h(0) = 0$ và $h(\frac12) = 1 - \frac14 - \frac34 = 0$, nó ít nhất là 0 ở giữa hai điểm này.

Nhân với $p_{ij}$ và $m_{ij}$ rồi cộng trên mọi cặp. Lợi ích kỳ vọng ít nhất bằng $\frac34$ giá trị của bài toán quy hoạch, nên cũng ít nhất bằng $\frac34$ lợi ích lớn nhất có thể.
:::

::: solution exr:sdpr-clebsch
*Phần 1.* Nếu hai từ $x$ và $x'$ khác nhau ở đúng vị trí $k$, thì $z_a(x') = (-1)^{a_k} z_a(x)$. Nếu chúng khác nhau ở mọi vị trí, thì $z_a(x') = (-1)^{\lvert a \rvert} z_a(x)$, trong đó $\lvert a \rvert$ là số các số 1 trong $a$. Vậy $z_a$ là một vectơ riêng của $L$ với trị riêng
$$ 5 - \sum_{k=1}^{4} (-1)^{a_k} - (-1)^{\lvert a \rvert} = 1 + 2 \lvert a \rvert - (-1)^{\lvert a \rvert} . $$
Với $\lvert a \rvert = 0, 1, 2, 3, 4$, số này là $0, 4, 4, 8, 8$. Hai vectơ $z_a$ khác nhau thì trực giao: nếu $a$ và $b$ khác nhau ở vị trí $k$, thì khi ghép các từ $x$ thành các cặp chỉ khác nhau ở vị trí $k$, ta được các số hạng $\pm 1$ triệt tiêu nhau. Vậy ta có một cơ sở gồm 16 vectơ riêng, và các trị riêng là 0 một lần, 4 mười lần và 8 năm lần.

*Phần 2.* Với hai từ $x$ và $y$, hoán vị cộng $x + y$ theo môđun 2 vào mỗi từ giữ nguyên các cạnh và đưa $x$ đến $y$. Theo @prop:sdpr-eigenvalue-bound, giá trị là $\frac{16 \cdot 8}{4} = 32$. Đồ thị có $\frac{16 \cdot 5}{2} = 40$ cạnh. Đặt các từ có một số chẵn các số 1 ở một phía. Khi đó cả 32 cạnh thay đổi một bit bị cắt. Vậy lát cắt lớn nhất có 32 cạnh, và bài toán quy hoạch chính xác.

*Phần 3.* Mọi góc là $\arccos(-\frac35) = 126.86\ldots$ độ, nên mặt phẳng tách mỗi cạnh với xác suất $0.7048\ldots$ Số cạnh kỳ vọng của lát cắt là $40 \cdot 0.7048\ldots = 28.19\ldots$, tức là 88.1 phần trăm của 32. Lát cắt lớn nhất là một nghiệm tối ưu khác, có các vectơ trong một chiều, và mặt phẳng ngẫu nhiên giữ nguyên nó. Vậy kết quả làm tròn phụ thuộc vào nghiệm tối ưu mà chương trình giải tìm được.
:::

::: solution exr:sdpr-two-over-pi
*Phần 1.* $A$ là một bảng các tích trong nhân với thừa số $\frac{1}{N^2} > 0$, nên $A \succeq 0$. Phần tử $(k, l)$ của $\sum_i v_i v_i^{\mathsf T}$ là $\sum_i v_i(k) v_i(l)$. Với $k = l$, mỗi số hạng là $\frac1d$, và tổng là $\frac Nd$. Với $k \neq l$, một nửa số hạng là $\frac1d$ và một nửa là $-\frac1d$, nên tổng bằng 0.

*Phần 2.* Ta có
$$ \sum_{k,l} M_{kl}^2 = \frac{1}{N^2} \sum_{k,l} \sum_{i,j} u_i(k) v_i(l) u_j(k) v_j(l) = \frac{1}{N^2} \sum_{i,j} (u_i \cdot u_j)(v_i \cdot v_j) = \sum_{i,j} a_{ij} \, u_i \cdot u_j . $$
Gọi số này là $F$. Ta cũng có $F = \sum_{k,l} M_{kl} \cdot \frac1N \sum_i u_i(k) v_i(l) = \frac1N \sum_i u_i \cdot M v_i$. Vì các $u_i$ là vectơ đơn vị, dùng bất đẳng thức Cauchy-Schwarz hai lần cho
$$ F \le \frac1N \sum_i \lVert M v_i \rVert \le \sqrt{ \frac1N \sum_i \lVert M v_i \rVert^2 } = \sqrt{ \operatorname{tr} \Bigl( M \cdot \frac1N \sum_i v_i v_i^{\mathsf T} \cdot M^{\mathsf T} \Bigr) } = \sqrt{ \frac Fd } . $$
Vậy $F^2 \le \frac Fd$ và $F \le \frac1d$. Với $u_i = v_i$, ta được $M = \frac1d I$ và $F = d \cdot \frac{1}{d^2} = \frac1d$. Vậy các vectơ này tối ưu.

*Phần 3.* Với $i$ cố định và $j$ ngẫu nhiên, $d$ tích của các dấu của các tọa độ là các dấu cân đối độc lập $\eta_1, \dots, \eta_d$, và $T = \frac1d \sum_k \eta_k$. Trung bình của $(\sum_k \eta_k)^2$ là $d$. Trong lũy thừa bậc bốn, chỉ các tích gồm những cặp bằng nhau có trung bình khác 0: $d$ số hạng $\eta_k^4$ và $3 d(d-1)$ số hạng $\eta_k^2 \eta_l^2$. Vậy trung bình là $3d^2 - 2d$. Do đó $\mathbb{E}[T^2] = \frac1d$ và $\mathbb{E}[T^4] = \frac{3d^2 - 2d}{d^4} \le \frac{3}{d^2}$.

*Phần 4.* Theo @eq:sdpr-series, $t \arcsin t = t^2 + \sum_{k \ge 1} c_k t^{2k+2}$ với $c_k > 0$. Với $\lvert t \rvert \le 1$ và $k \ge 1$, ta có $t^{2k+2} \le t^4$. Tại $t = 1$, chuỗi nói rằng $\sum_{k \ge 1} c_k = \frac\pi2 - 1$.

*Phần 5.* Theo @eq:sdpr-arcsine, giá trị kỳ vọng là $\frac2\pi \sum_{i,j} a_{ij} \arcsin(v_i \cdot v_j)$. Số này là $\frac2\pi$ lần trung bình của $T \arcsin T$ trên mọi cặp $i, j$, và theo các phần 3 và 4,
$$ \frac2\pi \, \mathbb{E}[T \arcsin T] \le \frac2\pi \Bigl( \frac1d + \Bigl( \frac\pi2 - 1 \Bigr) \frac{3}{d^2} \Bigr) < \frac2\pi \Bigl( 1 + \frac2d \Bigr) \frac1d , $$
vì $3 (\frac\pi2 - 1) = 1.712\ldots$ Giá trị của bài toán quy hoạch là $\frac1d$ theo phần 2. Vậy với mỗi $\varepsilon > 0$ có một ma trận $A \succeq 0$ và các vectơ tối ưu mà với chúng, tính trung bình, phép làm tròn đạt ít hơn $\frac2\pi + \varepsilon$ lần giá trị của bài toán quy hoạch. Không hằng số lớn hơn nào có thể đứng trong @thm:sdpr-nesterov.

*Phần 6.* Đặt $x_i = \sqrt d \, v_i(1)$, là dấu của tọa độ thứ nhất. Khi đó $\sum_{i,j} a_{ij} x_i x_j = \lVert \frac1N \sum_i x_i v_i \rVert^2$. Theo phần 1, tổng trong đó là $\sqrt d$ lần cột thứ nhất của $\frac Nd I$. Vậy giá trị là $\bigl( \frac{\sqrt d}{d} \bigr)^2 = \frac1d$. Bài toán quy hoạch chính xác với ma trận này, và chỉ việc làm tròn các vectơ này làm mất thừa số đó.
:::

::: solution exr:sdpr-cubic
Chúng tôi giải bài toán quy hoạch với số chiều $r$ nhỏ nhất có $\frac{r(r+1)}{2} > n$, và lấy $q = 10000$ cho chứng chỉ. Bảng cho thương của lát cắt và cận, với mười đồ thị cho mỗi cỡ.

| $n$ | một mặt phẳng, trung bình | tốt nhất trong 100, thấp nhất | tốt nhất trong 100, trung bình | tốt nhất trong 100, cao nhất |
| --- | ---: | ---: | ---: | ---: |
| 10 | 0.924 | 0.947 | 0.964 | 0.996 |
| 20 | 0.921 | 0.937 | 0.960 | 0.973 |
| 50 | 0.922 | 0.955 | 0.968 | 0.977 |

Tính trung bình, một mặt phẳng riêng lẻ đạt khoảng 92 phần trăm, cao hơn $\alpha_{\mathrm{GW}} = 0.8785\ldots$ Các góc của các cạnh phân tán, và chỉ các cạnh gần 133.56 độ mất nhiều như hằng số nói. Mặt phẳng tốt nhất trong 100 mặt phẳng đạt khoảng 96 phần trăm. Phần còn thiếu để đủ 100 phần trăm có thể do lát cắt hoặc do cận. Các số của bạn phụ thuộc vào các đồ thị ngẫu nhiên của bạn, nhưng lát cắt tốt nhất không bao giờ có thể ở trên cận. Hàm `TestCubic` trong `examples/C7/maxcut` lập bảng này.
:::

::: solution exr:sdpr-lean-gram
Giá trị của dạng toàn phương tại $z$ là bình phương độ dài của $\sum_i z_i v_i$.

```lean
import Mathlib

open Matrix

theorem table_posSemidef {n d : ℕ} (v : Fin n → EuclideanSpace ℝ (Fin d)) :
    (Matrix.of fun i j => inner ℝ (v i) (v j)).PosSemidef := by
  refine .of_dotProduct_mulVec_nonneg ?_ fun z => ?_
  · ext i j
    simp [real_inner_comm]
  · have h : star z ⬝ᵥ ((Matrix.of fun i j => inner ℝ (v i) (v j)) *ᵥ z)
        = inner ℝ (∑ i, z i • v i) (∑ j, z j • v j) := by
      simp only [dotProduct, mulVec, star_trivial, of_apply, sum_inner, inner_sum,
        real_inner_smul_left, real_inner_smul_right, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [real_inner_comm]
      ring
    rw [h]
    exact real_inner_self_nonneg

example {n d : ℕ} (v : Fin n → EuclideanSpace ℝ (Fin d)) :
    (Matrix.gram ℝ v).PosSemidef := Matrix.posSemidef_gram ℝ v
```

Trong Mathlib, bảng các tích trong là `Matrix.gram`, và phát biểu là `Matrix.posSemidef_gram`.
:::
