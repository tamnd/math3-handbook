---
title: "Lời giải"
source: content/C21-game-theory/04-computing-equilibria/solutions.md
source_hash: "d12fa04c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lmkh-opening
1. Không. Đối với hàng $1$, người chơi cột nhận $3, 4, 1$, nên cột $2$ tốt hơn cột $1$.
2. Năm: bốn cặp cỡ $1$ và một cặp cỡ $2$.
3. Người chơi hàng nhận $\frac52$, vì $A y = \frac52 \mathbf 1$, và người chơi cột nhận $3$.
:::

::: answer chk:lmkh-supports
1. Không. Đối với hàng $1$, cả hai cột đều cho người chơi cột $1$, nên chiến lược thuần $e_1$ có hai phản ứng tốt nhất.
2. Theo @prop:lmkh-supports, chỉ các cặp có cùng cỡ: $2 \cdot 3 = 6$ cặp cỡ $1$ và $\binom22 \binom32 = 3$ cặp cỡ $2$, vậy là $9$.
3. Phần 1 của @prop:lmkh-supports nói rằng các giá của một cân bằng có cùng cỡ.
:::

::: answer chk:lmkh-polytopes
1. Chỉ có nhãn $3$. Ở đây $x_3 = 0$, và cả hai cột đều cho $\frac9{10} < 1$.
2. Điểm $0$ của $P$ có các nhãn $1, \dots, m$, và điểm $0$ của $Q$ có các nhãn $m + 1, \dots, m + n$.
3. Các đỉnh $(\frac1{10}, \frac3{10})$ và $(\frac18, \frac14)$, tại đó $4 y_1 + 2 y_2 = 1$.
:::

::: answer chk:lmkh-algorithm
1. Nhãn $4$ thuộc về $y_1 = 0$, nên bước đầu tiên ở trong $Q$. Bước đó dời $v$ dọc theo trục $y_1$ đến $(\frac16, 0)$ và nhận nhãn $1$.
2. Nút $(0, 0)$ có bậc $1$, và phép đi rời nó theo cạnh duy nhất của nó. Để trở về, phép đi sẽ cần một cạnh thứ hai tại $(0, 0)$.
3. Tổng số cân bằng là lẻ, nên số các cân bằng khác là lẻ. Nói riêng, có một cân bằng thứ ba.
:::

::: answer chk:lmkh-long-paths
1. Với $3d/2 = 12$, ta được $N(8, 1) = f_{12} - 1 = 377 - 1 = 376$.
2. Một là một số lẻ.
3. Các giá của nó là đầy đủ, nên một vòng lặp bắt đầu với cặp cỡ $d$ tìm ra nó ở phép kiểm tra đầu tiên.
:::

::: answer chk:lmkh-ppad
1. Với $x \ne 0^n$, cả hai phương trình trong định nghĩa lời giải đều đúng. Với $x = 0^n$, ta được $\operatorname{pred}(\operatorname{succ}(0^n)) = \operatorname{succ}(0^n) \ne 0^n$. Vậy $0^n$ là lời giải duy nhất: nó là điểm cuối của một đường không có cạnh nào.
2. Cùng với $\operatorname{succ}(0^n) \ne 0^n$, điều kiện này bảo đảm rằng không cạnh nào đi vào $0^n$, để $0^n$ là một điểm đầu đã biết. Nếu không có nó, một hoán vị vòng quanh $\operatorname{succ}$ của mọi xâu cùng với nghịch đảo $\operatorname{pred}$ của nó sẽ là một thể hiện không có lời giải.
3. Ánh xạ $g$: nó đọc cặp $(u, v)$ từ xâu và trả về $(\bar x, \bar y)$.
:::

::: answer chk:lmkh-approximate
1. Có. Cả hai độ hối tiếc đều nhiều nhất là $\frac12 \le \frac34$.
2. Với $x = e_k$, độ hối tiếc của người chơi cột có thể bằng $1$, chẳng hạn nếu $B_{kj} = 0$ và $B_{kl} = 1$ với một $l$ nào đó. Phép trộn giữ một nửa ở hàng $i$, và đối với hàng này $j$ là tốt nhất.
3. $k = \lceil 1200 \ln 10^6 \rceil = \lceil 16578.6 \rceil = 16579$.
:::

::: answer chk:lmkh-classes
1. Quy hoạch tuyến tính của @alg:lpsx-game dùng sự kiện rằng cái được của một người chơi là cái mất của người kia. Trong một trò chơi tổng quát, hai bài toán của hai người chơi không đối ngẫu với nhau, và điều kiện rằng mỗi chiến lược được dùng là một phản ứng tốt nhất không phải là tuyến tính.
2. Một lời giải tồn tại, vì tập các cân bằng là compact và tổng lợi ích là liên tục. Nhưng chưa biết phép kiểm tra nhanh nào cho biết một cân bằng đã cho có tổng lớn nhất, nên chưa biết bài toán có thuộc TFNP hay không.
:::

::: answer chk:lmkh-next
1. Một cân bằng của một trò chơi tổng bằng không, bằng quy hoạch tuyến tính; bài toán tìm một cân bằng Nash của một trò chơi hai ma trận là PPAD-đầy đủ.
2. @thm:lmkh-ppad-complete: các cân bằng Nash khó tìm, còn các cân bằng tương quan là nghiệm của một quy hoạch tuyến tính.
:::

## Bài tập

::: solution exr:lmkh-two-by-two
Cột tốt nhất đối với các hàng $1$ và $2$ lần lượt là $2$ và $1$, và hàng tốt nhất đối với các cột $1$ và $2$ lần lượt là $1$ và $2$. Vậy trong mỗi cặp thuần, một người chơi được lợi khi thay đổi: tại $(1, 1)$ và $(2, 2)$ là người chơi cột, tại $(1, 2)$ và $(2, 1)$ là người chơi hàng. Với các giá đầy đủ, người chơi cột bàng quan khi $2 x_2 = x_1$, nên $x = (\frac23, \frac13)$, và người chơi hàng bàng quan khi $2 y_1 = y_2$, nên $y = (\frac13, \frac23)$. Cả hai đều dương, nên đây là cân bằng duy nhất.
:::

::: solution exr:lmkh-labels-two-by-two
Bây giờ $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 2 \\ 3 & 1 \end{pmatrix}$. $P$ có $x_1 + 3 x_2 \le 1$ (nhãn $3$) và $2 x_1 + x_2 \le 1$ (nhãn $4$), với các đỉnh $(0, 0)$, $(\frac12, 0)$, $(0, \frac13)$, $(\frac25, \frac15)$ và các tập nhãn $\{ 1, 2 \}$, $\{ 2, 4 \}$, $\{ 1, 3 \}$, $\{ 3, 4 \}$. $Q$ có $3 y_1 + y_2 \le 1$ (nhãn $1$) và $y_1 + 2 y_2 \le 1$ (nhãn $2$), với các đỉnh $(0, 0)$, $(\frac13, 0)$, $(0, \frac12)$, $(\frac15, \frac25)$ và các tập nhãn $\{ 3, 4 \}$, $\{ 1, 4 \}$, $\{ 2, 3 \}$, $\{ 1, 2 \}$. Ngoài $(0, 0)$, cặp đủ nhãn duy nhất là $[(\frac25, \frac15) \mid (\frac15, \frac25)]$, tức là cân bằng của @exr:lmkh-two-by-two. Với $k = 1$: $u \to (\frac12, 0)$ nhận $4$; $v \to (0, \frac12)$ nhận $2$; $u \to (\frac25, \frac15)$ nhận $3$; $v \to (\frac15, \frac25)$ nhận $1$.
:::

::: solution exr:lmkh-degenerate
Hàng $1$ cho $2$ đối với mọi $y$ và hàng $2$ cho $y_1 \le 1$, nên hàng $2$ không bao giờ là một phản ứng tốt nhất và mọi cân bằng có $x = e_1$. Đối với $e_1$, cả hai cột đều cho $1$, nên mọi $y$ là một phản ứng tốt nhất. Vậy các cân bằng là các cặp $(e_1, y)$ với $y \in \Delta_2$. Với $y = (\frac12, \frac12)$, các giá có cỡ $1$ và $2$. Điều kiện không thỏa tại $x = e_1$: $|\mathrm{BR}_2(e_1)| = 2 > 1 = |\operatorname{supp} e_1|$.
:::

::: solution exr:lmkh-eol-eight
Các cạnh là $000 \to 011 \to 101$, $110 \to 001$ và chu trình $010 \to 111 \to 010$. Xâu $100$ có $\operatorname{succ}(100) = \operatorname{pred}(100) = 100$ và là một nút đơn lẻ. Các lời giải là $001$ và $101$, với $\operatorname{pred}(\operatorname{succ}(x)) \ne x$, và $110$, với $\operatorname{succ}(\operatorname{pred}(110)) = 001 \ne 110$. Phép đi đi qua $000$, $011$, $101$ và dừng tại $101$ sau hai bước.
:::

::: solution exr:lmkh-support-three
Các cột tốt nhất đối với các hàng $1, 2, 3$ là $2, 3, 3$, và các hàng tốt nhất đối với các cột $1, 2, 3$ là $1, 3, 2$. Một cặp thuần là một cân bằng chỉ nếu mỗi chiến lược là tốt nhất đối với chiến lược kia, và điều này chỉ đúng với $(2, 3)$. Vậy $8$ cặp thuần không qua được bước 3. Với cỡ $2$, cặp $(\{ 1, 3 \}, \{ 1, 2 \})$ là cân bằng của @sec:lmkh-opening, và tám cặp kia không qua được như sau.

| $I$ | $J$ | Lý do không qua |
| --- | --- | --- |
| $1, 2$ | $1, 2$ | $x = (0, 1, 0)$ không dương trên $I$ |
| $1, 2$ | $1, 3$ | $x = (\frac13, \frac23, 0)$; cột $2$ cho $\frac{10}3 > 3$ |
| $1, 2$ | $2, 3$ | $y = (0, 1, 0)$ không dương trên $J$ |
| $1, 3$ | $1, 3$ | $y = (-\frac12, 0, \frac32)$ |
| $1, 3$ | $2, 3$ | $x = (\frac25, 0, \frac35)$; cột $1$ cho $3 > \frac{14}5$ |
| $2, 3$ | $1, 2$ | $x = (0, 1, 0)$ |
| $2, 3$ | $1, 3$ | không có nghiệm: $3 (x_2 + x_3) = 4 (x_2 + x_3)$ |
| $2, 3$ | $2, 3$ | $x = (0, 2, -1)$ |
:::

::: solution exr:lmkh-by-hand
$P$ có $x_1 + x_2 + 3 x_3 \le 1$ (nhãn $4$) và $4 x_1 + 2 x_2 + 2 x_3 \le 1$ (nhãn $5$). Các đỉnh của nó là $0$ $\{ 1, 2, 3 \}$, $(\frac14, 0, 0)$ $\{ 2, 3, 5 \}$, $(0, \frac12, 0)$ $\{ 1, 3, 5 \}$, $(0, 0, \frac13)$ $\{ 1, 2, 4 \}$, $(\frac1{10}, 0, \frac3{10})$ $\{ 2, 4, 5 \}$ và $(0, \frac14, \frac14)$ $\{ 1, 4, 5 \}$. $Q$ có $3 y_1 + y_2 \le 1$, $4 y_1 + 3 y_2 \le 1$ và $2 y_1 + 5 y_2 \le 1$ (các nhãn $1, 2, 3$), với các đỉnh $0$ $\{ 4, 5 \}$, $(\frac14, 0)$ $\{ 2, 5 \}$, $(0, \frac15)$ $\{ 3, 4 \}$ và $(\frac17, \frac17)$ $\{ 2, 3 \}$. Hàng $2$ trội thực sự so với hàng $1$, nên $(A y)_1 < (A y)_2 \le 1$ với $y \ne 0$, và không điểm nào của $Q$ có nhãn $1$. Cân bằng duy nhất là $\bar x = (0, \frac12, \frac12)$, $\bar y = (\frac12, \frac12)$. Các đường đi, với nhãn mới sau mỗi đỉnh:

| $k$ | Số bước | Đường đi |
| --- | --- | --- |
| $1$ | $5$ | $u = (\frac14, 0, 0)$ $5$; $v = (0, \frac15)$ $3$; $u = (\frac1{10}, 0, \frac3{10})$ $4$; $v = (\frac17, \frac17)$ $2$; $u = (0, \frac14, \frac14)$ $1$ |
| $2$ | $4$ | $u = (0, \frac12, 0)$ $5$; $v = (0, \frac15)$ $3$; $u = (0, \frac14, \frac14)$ $4$; $v = (\frac17, \frac17)$ $2$ |
| $3$ | $4$ | $u = (0, 0, \frac13)$ $4$; $v = (\frac14, 0)$ $2$; $u = (0, \frac14, \frac14)$ $5$; $v = (\frac17, \frac17)$ $3$ |
| $4$ | $4$ | $v = (\frac14, 0)$ $2$; $u = (0, \frac12, 0)$ $5$; $v = (\frac17, \frac17)$ $3$; $u = (0, \frac14, \frac14)$ $4$ |
| $5$ | $4$ | $v = (0, \frac15)$ $3$; $u = (0, 0, \frac13)$ $4$; $v = (\frac17, \frac17)$ $2$; $u = (0, \frac14, \frac14)$ $5$ |
:::

::: solution exr:lmkh-different-ends
$P$ có $2 x_1 + x_2 \le 1$ (nhãn $3$) và $x_1 + 3 x_2 \le 1$ (nhãn $4$), với các đỉnh $(\frac12, 0)$ $\{ 2, 3 \}$, $(0, \frac13)$ $\{ 1, 4 \}$ và $(\frac25, \frac15)$ $\{ 3, 4 \}$ ngoài $0$. $Q$ có $3 y_1 + y_2 \le 1$ (nhãn $1$) và $y_1 + 2 y_2 \le 1$ (nhãn $2$), với $(\frac13, 0)$ $\{ 1, 4 \}$, $(0, \frac12)$ $\{ 2, 3 \}$ và $(\frac15, \frac25)$ $\{ 1, 2 \}$. Với $k = 1$, đường đi là $u = (\frac12, 0)$, $v = (\frac13, 0)$, và với $k = 3$, đường đi là $v = (\frac13, 0)$, $u = (\frac12, 0)$: cả hai kết thúc tại $(e_1, e_1)$. Với $k = 2$ và $k = 4$, các bước tương tự trên các trục của $x_2$ và $y_2$ kết thúc tại $(e_2, e_2)$. Cân bằng thứ ba là $[(\frac25, \frac15) \mid (\frac15, \frac25)]$, tức là $\bar x = (\frac23, \frac13)$, $\bar y = (\frac13, \frac23)$. Trong $G_1$, bỏ nhãn $1$ của nó trong $Q$: $v \to (0, \frac12)$ nhận $3$; rồi $u \to (0, \frac13)$ nhận $1$. Vậy đường đi này của $G_1$ nối cân bằng hỗn hợp với $(e_2, e_2)$.
:::

::: solution exr:lmkh-dominant
Cho $(x, y)$ là một cân bằng. Với $i \ne 1$, $(A y)_1 > (A y)_i$, nên hàng $i$ không phải là một phản ứng tốt nhất, và $x_i = 0$ theo @prop:sgam-support. Vậy $x = e_1$. Các cột trong $\operatorname{supp} y$ là các phản ứng tốt nhất với $e_1$, và theo tính không suy biến, $e_1$ có một phản ứng tốt nhất $j$. Vậy $y = e_j$. Ngược lại, $(e_1, e_j)$ là một cân bằng, vì hàng $1$ là tốt nhất đối với mọi $y$. Vậy trò chơi có đúng một cân bằng, phù hợp với @prop:lmkh-odd.
:::

::: solution exr:lmkh-half-tight
Từ hàng $1$: hàng $1$ của $B$ là $(0, 1)$, nên $j = 2$, và cột $2$ của $A$ là $(0, 1)$, nên $k = 2$. Khi đó $x = (\frac12, \frac12)$ và $y = e_2$. Người chơi hàng nhận $\frac12$ và có thể nhận $1$, và người chơi cột nhận $\frac12$ từ mỗi cột. Vậy độ hối tiếc lớn nhất là $\frac12$. Từ hàng $2$, ta được $j = k = 1$, $y = e_1$, và một lần nữa độ hối tiếc $\frac12$ của người chơi hàng. Cặp $x = y = (\frac12, \frac12)$ là một cân bằng chính xác.
:::

::: solution exr:lmkh-late-support
Ở đây $A_{ij} = c(j - i)$, với $c(0) = 2$, $c(1) = 1$, $c(2) = 3$ và các chỉ số lấy theo mod $3$, và $B_{ij} = c(i - j)$. Vậy phép dịch biến trò chơi thành chính nó, và biến một cặp $(I, J)$ thành một cặp qua được hoặc không qua được cùng các phép kiểm tra. Hàng tốt nhất đối với cột $j$ là $i = j + 1$, và cột tốt nhất đối với hàng $i$ là $j = i + 1$. Ghép hai điều này cho $i = i + 2$, nên không cặp thuần nào là một cân bằng. Một cặp cỡ $2$ là $I = [3] \setminus \{ a \}$, $J = [3] \setminus \{ b \}$, và sai khác một phép dịch, $a = 3$. Với $b = 3$, người chơi cột cần $2 x_1 + x_2 = 3 x_1 + 2 x_2$, nên $x_1 + x_2 = 0$: không có nghiệm. Với $b = 2$, $x = (\frac23, \frac13, 0)$, và cột $2$ cho $\frac83 > \frac53$. Với $b = 1$, $y = (0, \frac23, \frac13)$, và hàng $3$ cho $\frac83 > \frac53$. Vậy cả $9$ cặp cỡ $2$ đều không qua được. Mọi hàng của $A$ và mọi cột của $B$ có tổng bằng $6$, nên $A \frac13 \mathbf 1 = B^{\mathsf T} \frac13 \mathbf 1 = 2 \cdot \mathbf 1$, và cặp đều là một cân bằng. Theo @prop:lmkh-supports, đó là cân bằng duy nhất, và vòng lặp đến nó ở cặp thứ $19$.
:::

::: solution exr:lmkh-random-games
Từ thư mục `examples`, lệnh `LMKH_EX11=1000 go test -v -timeout 30m -run Exercise11 ./C21/lemke/` chạy phép thử `TestExercise11`, với hạt giống $11$. Lần chạy của chúng tôi mất khoảng $12$ phút, nhiều hơn giới hạn mặc định là $10$ phút, và `-v` in ra các kết quả. Bảng đếm các trò chơi theo số cân bằng phân biệt mà $20$ đường đi tìm được.

| Số cân bằng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| ------------ | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Số trò chơi | 37 | 117 | 287 | 272 | 183 | 76 | 22 | 4 | 2 |

Giá trị trung bình là $3.795$. Trên $20000$ đường đi, độ dài có giá trị nhỏ nhất $2$, trung vị $8$, trung bình $10.68$ và giá trị lớn nhất $95$. Vậy trên các trò chơi ngẫu nhiên, các đường đi là ngắn, thấp hơn rất xa cận $\binom{20}{10}^2$ của số cặp đỉnh, và các đường đi dài của @thm:lmkh-savani-von-stengel đến từ một cấu trúc đặc biệt.
:::

::: solution exr:lmkh-lmm-constant
Mỗi biến cố trong $2n$ biến cố có xác suất nhiều nhất là $2 e^{-k \varepsilon^2 / 2}$, nên hợp của chúng có xác suất nhiều nhất là $4 n e^{-k \varepsilon^2 / 2}$. Số này nhỏ hơn $1$ khi và chỉ khi $k > 2 \ln(4n) / \varepsilon^2$, và phần còn lại của chứng minh không đổi. Với $n \ge 3$, ta có $4 < n^2$, nên $2 \ln(4n) < 6 \ln n$, và mọi $k \ge 6 \ln n / \varepsilon^2$ đều dùng được. Với $n = 100$ và $\varepsilon = 0.1$, các cận là $k = 1199$ từ $200 \ln 400 \approx 1198.3$, $k = 2764$ từ $600 \ln 100 \approx 2763.1$, và $k = 5527$ từ bài.
:::

::: solution exr:lmkh-sperner-eol
Gọi một cửa của một ô là một lối vào của ô nếu phép đi qua cửa đi vào ô, và là một lối ra nếu ngược lại. Một cửa nằm trong hai ô là lối ra của một ô và lối vào của ô kia. Theo @lem:nfix-doors, phần 2, cửa duy nhất chỉ nằm trong một ô là cửa ở cạnh dưới, và cách vẽ làm cho nó là một lối vào. Đi quanh một ô ngược chiều kim đồng hồ. Nếu các nhãn trên một cạnh đọc là $0$ rồi $1$, thì cạnh đó là một lối vào, và nếu chúng đọc là $1$ rồi $0$, thì cạnh đó là một lối ra. Một ô có các nhãn $0, 0, 1$ hoặc $0, 1, 1$ có một cạnh của mỗi loại và một cạnh có hai nhãn bằng nhau. Một ô đủ nhãn có một cửa: một lối vào nếu các nhãn của nó đọc là $0, 1, 2$ và một lối ra nếu chúng đọc là $0, 2, 1$.

Mã hóa một ô bằng gốc và hoán vị của nó, như trong @lem:nfix-kuhn-cells. Cho $\operatorname{succ}(C)$ là ô ở bên kia lối ra của $C$ và $\operatorname{pred}(C)$ là ô ở bên kia lối vào của nó, và cho $\operatorname{succ}(O)$ là ô của cửa ở cạnh dưới và $\operatorname{pred}(O) = O$ với phần bên ngoài $O$. Ở chỗ thiếu một cửa, và trên các xâu không mã hóa ô nào, ánh xạ trả về đối số của nó. Các mạch tính $\lambda$ tại ba điểm và áp dụng các quy tắc của @lem:nfix-kuhn-cells, nên cỡ của chúng là đa thức theo $\log k$ và theo cỡ của $\lambda$. Các cạnh là các phép đi qua cửa. Một ô có hai cửa có một cạnh đi vào và một cạnh đi ra, và một ô không có cửa là một nút đơn lẻ. Vậy một lời giải là một ô có đúng một cửa, và theo @lem:nfix-doors, nó là đủ nhãn. Đồ thị là hợp của các đường đi và các chu trình. Đường đi từ $O$ và mỗi đường đi khác đều có một điểm cuối, và chỉ các đường đi khác mới có một điểm đầu khác $O$. Vậy số điểm cuối nhiều hơn số điểm đầu đúng một.
:::

::: solution exr:lmkh-symmetric
Với $B = C^{\mathsf T}$, ta được $P = \{ x \ge 0 : C x \le \mathbf 1 \} = S$, và cũng có $Q = S$. Cho $z \in S$ có đủ mọi nhãn, và xét cặp $(z, z)$. Một hàng $i$ là một nhãn của $x = z$ nếu $z_i = 0$ và là một nhãn của $y = z$ nếu $(C z)_i = 1$. Một cột $n + j$ là một nhãn của $x = z$ nếu $(C z)_j = 1$ và là một nhãn của $y = z$ nếu $z_j = 0$. Vậy $(z, z)$ là đủ nhãn, và theo @prop:lmkh-labels, $(\bar z, \bar z)$ là một cân bằng. Với đường đi, đọc các nhãn của $S$ như các nhãn của $P$, với $n + j$ đọc là $j$. Theo @lem:lmkh-simple, mỗi đỉnh của $S$ nằm trên đúng $n$ bất đẳng thức, và bỏ một bất đẳng thức trong số đó dẫn dọc theo một cạnh đến một bất đẳng thức mới. Cho $H_k$ nối các đỉnh có tập nhãn chứa $[n] \setminus \{ k \}$ dọc theo các cạnh này. Một đỉnh có đủ $n$ nhãn có một cạnh được phép, là cạnh bỏ $k$, và $0$ là một đỉnh như vậy. Mọi đỉnh khác của $H_k$ có nhãn $h \ne k$ hai lần và có hai cạnh được phép. Bây giờ chứng minh của @thm:lmkh-lemke-howson cho thấy rằng đường đi từ $0$ kết thúc tại một đỉnh $z \ne 0$ có đủ $n$ nhãn.
:::

::: solution exr:lmkh-index
Cho $w$ là một đỉnh của một đa diện lồi đơn trong $\mathbb{R}^d$, nằm trên các mặt tối đa có các pháp tuyến độc lập $N_1, \dots, N_d$. Rời mặt tối đa $i$ dọc theo cạnh có hướng $t$: khi đó $N_j^{\mathsf T} t = 0$ với $j \ne i$ và $N_i^{\mathsf T} t < 0$. Ở đầu kia, một mặt tối đa mới có pháp tuyến $N'$ trở thành chặt, nên $N'^{\mathsf T} t > 0$. Viết $N' = \sum_j \alpha_j N_j$. Khi đó $N'^{\mathsf T} t = \alpha_i N_i^{\mathsf T} t$, nên $\alpha_i < 0$. Nếu $N'$ thay cho $N_i$ trong cùng cột, thì định thức được nhân với $\alpha_i$, và dấu của nó đổi.

Áp dụng điều này cho $P \times Q$, ở đó một bước của $G_k$ là một cạnh của tích. Tại một nút $w$ của một đường đi, cho $e$ là mặt tối đa mà đường đi rời tiếp theo. Cho $M(w, e)$ có $e$ ở cột $k$ và mỗi mặt tối đa khác ở cột của nhãn của nó. Tại một nút không đủ nhãn, mặt tối đa thứ hai có nhãn chung $h$ nằm ở cột $h$. Cho $\sigma(w, e) = \operatorname{sgn} \det M(w, e)$. Bước đi thay $e$ bằng mặt tối đa mới $e'$ ở cột $k$, và dấu đổi. Nếu nhãn $h'$ của $e'$ là $k$, thì đường đi kết thúc, và ma trận là ma trận của điểm cuối theo thứ tự nhãn. Nếu không, đường đi tiếp theo rời mặt tối đa kia $f$ có nhãn $h'$, mặt này nằm ở cột $h'$, và $M(w', f)$ có được bằng cách đổi chỗ các cột $k$ và $h'$, nên dấu đổi trở lại. Vậy $\sigma$ không đổi dọc theo đường đi. Tại điểm xuất phát, $M$ là ma trận theo thứ tự nhãn, nên $\sigma$ là dấu của điểm xuất phát, và điểm cuối có dấu ngược lại. Trong $G_1$, các đường đi ghép các cặp đủ nhãn, trong đó có $(0, 0)$, thành các cặp có dấu ngược nhau. Vậy số cân bằng có dấu ngược với dấu của $(0, 0)$ nhiều hơn số cân bằng còn lại một.
:::

::: solution exr:lmkh-lean-eol
Giả sử không xâu nào là lời giải loại thứ nhất, tức là $\operatorname{pred}(\operatorname{succ}(x)) = x$ với mọi $x$. Khi đó $\operatorname{succ}$ là đơn ánh, vì $\operatorname{succ}(x) = \operatorname{succ}(x')$ cho $x = \operatorname{pred}(\operatorname{succ}(x)) = \operatorname{pred}(\operatorname{succ}(x')) = x'$. Và $\operatorname{succ}$ bỏ sót $0^n$: $\operatorname{succ}(x) = 0^n$ cho $x = \operatorname{pred}(0^n) = 0^n$, và khi đó $\operatorname{succ}(0^n) = 0^n$, điều mà thể hiện loại trừ. Điều này mâu thuẫn với định lý dưới đây, với $V = \{ 0, 1 \}^n$ và điểm $0^n$. Lean 4 với Mathlib chấp nhận tệp này.
```lean
import Mathlib

/-- A map of a finite type into itself that misses a point is not injective. -/
theorem eol_total {V : Type*} [Finite V] (s : V → V) (src : V) (h : ∀ x, s x ≠ src) :
    ¬ Function.Injective s := by
  intro hs
  obtain ⟨x, hx⟩ := (Finite.injective_iff_surjective.mp hs) src
  exact h x hx
```
:::
