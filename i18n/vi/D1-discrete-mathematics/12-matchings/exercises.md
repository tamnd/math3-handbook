---
title: Bài tập
source: content/D1-discrete-mathematics/12-matchings/exercises.md
source_hash: "5cf25534"
translator: agent
reviewed_by: ""
---

::: exercise exr:match-find {level=1}
Với mỗi đồ thị, hãy tìm một cặp ghép lớn nhất và một phủ đỉnh nhỏ nhất, và dùng chúng để cho biết $\nu(G)$ và $\beta(G)$.

1. Đồ thị hai phía với $X = \{a, b, c, d\}$, $Y = \{1, 2, 3, 4\}$ và $N(a) = \{1, 2\}$, $N(b) = \{1\}$, $N(c) = \{2, 3, 4\}$, $N(d) = \{2\}$.
2. Hình lập phương $Q_3$.
3. Chu trình $C_7$.
:::

::: exercise exr:match-hall-check {level=1}
Hãy xét xem các tập sau có hệ đại diện phân biệt hay không. Cho biết các đại diện, hoặc một nhóm tập không thỏa mãn điều kiện Hall.

1. $A_1 = \{1, 2\}$, $A_2 = \{1, 2\}$, $A_3 = \{1, 2, 3, 4\}$, $A_4 = \{3\}$.
2. $A_1 = \{1, 2\}$, $A_2 = \{2, 3\}$, $A_3 = \{1, 3\}$, $A_4 = \{3, 4, 5\}$, $A_5 = \{1, 2, 3\}$.
:::

::: exercise exr:match-gs-run {level=1}
1. Chạy @alg:gale-shapley trên các danh sách của @fig:stable-blocking với những người nhận đóng vai người đề nghị. Chứng minh rằng kết quả là cặp ghép của @fig:gale-shapley-rounds.
2. Bốn người đề nghị $a$, $b$, $c$, $d$ và bốn người nhận $1$, $2$, $3$, $4$ có các danh sách
$$ \begin{gathered} a\colon 1, 2, 3, 4 \quad b\colon 1, 4, 3, 2 \quad c\colon 2, 1, 3, 4 \quad d\colon 4, 2, 3, 1 \\ 1\colon d, c, b, a \quad 2\colon a, c, d, b \quad 3\colon b, a, d, c \quad 4\colon c, b, a, d . \end{gathered} $$
Chạy thuật toán với $a$, $b$, $c$, $d$ là người đề nghị, và đếm số đề nghị. Sau đó chạy nó với $1$, $2$, $3$, $4$ là người đề nghị. Hai kết quả có giống nhau không?
:::

::: exercise exr:match-tutte-small {level=1}
1. Cho $G$ gồm ba tam giác và thêm một đỉnh $s$, với một cạnh từ $s$ tới mỗi tam giác. Dùng @eq:match-tutte-condition để chứng minh rằng $G$ không có cặp ghép hoàn hảo.
2. Chứng minh rằng $K_{2,4}$ không có cặp ghép hoàn hảo, bằng một tập $S$ gồm hai đỉnh.
3. Tìm một tập $S$ chứng tỏ rằng cây có các cạnh $12$, $23$, $24$, $45$, $46$ không có cặp ghép hoàn hảo.
:::

::: exercise exr:match-regular {level=2}
1. Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$ và cho $k \ge 1$. Mỗi đỉnh của $X$ có bậc ít nhất $k$, và mỗi đỉnh của $Y$ có bậc nhiều nhất $k$. Chứng minh rằng $G$ có một cặp ghép phủ $X$.
2. Trong một trường học, mỗi câu lạc bộ có ít nhất 3 thành viên, và mỗi học sinh ở trong nhiều nhất 3 câu lạc bộ. Chứng minh rằng mỗi câu lạc bộ có thể chọn một thành viên của mình làm chủ nhiệm, sao cho không học sinh nào làm chủ nhiệm hai câu lạc bộ.
3. Theo @sec:hall-theorem, các cạnh của một đồ thị hai phía $k$-chính quy chia được thành $k$ cặp ghép hoàn hảo. Chứng minh rằng điều này không đúng với các đồ thị không phải hai phía: đồ thị Petersen có một cặp ghép hoàn hảo, nhưng các cạnh của nó không chia được thành ba cặp ghép hoàn hảo. (Gợi ý: trong một cách chia như vậy, hai trong số các cặp ghép tạo thành một hợp các chu trình có độ dài chẵn đi qua cả mười đỉnh. Đồ thị Petersen không có chu trình nào có độ dài nhỏ hơn 5, và không có chu trình Hamilton theo @exr:conn-petersen-hamilton.)
:::

::: exercise exr:match-latin-square {level=2}
1. Chứng minh rằng mỗi hình chữ nhật Latin $r \times n$ với $r < n$ có thể được mở rộng thành một hình vuông Latin $n \times n$, mỗi lần thêm một hàng.
2. Mở rộng hình chữ nhật của @fig:latin-rectangle cùng với hàng mới của nó thành một hình vuông Latin $5 \times 5$.
3. Chứng minh rằng có ít nhất $n! \, (n-1)! \cdots 2! \, 1!$ hình vuông Latin cỡ $n$. Bạn có thể dùng mà không cần chứng minh sự kiện rằng một đồ thị hai phía $k$-chính quy có ít nhất $k!$ cặp ghép hoàn hảo, điều này suy ra từ một định lý của Marshall Hall năm 1948 [@hall1948].
:::

::: exercise exr:match-greedy-half {level=2}
Cho $M$ là một cặp ghép tối đại trong một đồ thị $G$, và cho $M^*$ là một cặp ghép lớn nhất.

1. Chứng minh rằng $2 \lvert M \rvert$ đầu mút của các cạnh của $M$ tạo thành một phủ đỉnh.
2. Suy ra rằng $\lvert M^* \rvert \le 2 \lvert M \rvert$ và $\beta(G) \le 2 \nu(G)$.
3. Hãy cho một đồ thị và một cặp ghép tối đại sao cho $\lvert M^* \rvert = 2 \lvert M \rvert$.
:::

::: exercise exr:match-chessboard {level=2}
Một quân domino phủ hai ô của bàn cờ có chung một cạnh. Một cách lát một bàn cờ bằng domino là một cặp ghép hoàn hảo của đồ thị có các đỉnh là các ô và các cạnh nối các ô có chung một cạnh.

1. Chứng minh rằng đồ thị này là đồ thị hai phía.
2. Bỏ hai góc đối nhau khỏi một bàn cờ $8 \times 8$. Chứng minh rằng 62 ô còn lại không thể lát được bằng domino, và tìm một tập $S$ các ô trắng với $\lvert N(S) \rvert < \lvert S \rvert$.
3. Chứng minh rằng một bàn cờ $2 \times n$ có $F_{n+1}$ cách lát, trong đó $F_1 = F_2 = 1$ và $F_{k+1} = F_k + F_{k-1}$ là các số Fibonacci.
:::

::: exercise exr:match-sdr {level=2}
1. 52 lá bài của một bộ bài được chia thành 13 chồng, mỗi chồng 4 lá. Chứng minh rằng có thể chọn một lá từ mỗi chồng sao cho 13 lá được chọn có 13 giá trị khác nhau $A, 2, \dots, 10, J, Q, K$.
2. Cho $A_1, \dots, A_n$ là các tập con của một tập $n$ phần tử, mỗi tập có $k \ge 1$ phần tử, sao cho mỗi phần tử nằm trong đúng $k$ tập. Chứng minh rằng các tập này có hệ đại diện phân biệt.
:::

::: exercise exr:match-tutte-hall {level=2}
Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$ thỏa mãn @eq:match-tutte-condition.

1. Với $S \subseteq X$, chứng minh rằng mỗi đỉnh của $S$ là một thành phần liên thông có một đỉnh của $G - N(S)$. Suy ra rằng $\lvert S \rvert \le \lvert N(S) \rvert$.
2. Suy ra từ @thm:hall rằng $G$ có một cặp ghép hoàn hảo. Điều này chứng minh @thm:tutte cho đồ thị hai phía.
:::

::: exercise exr:match-bipartite-compute {level=2 compute=true}
Dùng `Max` từ `examples/D1/matching`. Trong đồ thị hai phía ngẫu nhiên $G(n, n, p)$, mỗi cặp trong $n^2$ cặp $xy$ với $x \in X$ và $y \in Y$ là một cạnh với xác suất $p$, một cách độc lập.

1. Cho $n = 100$ và $p = (\ln n + c)/n$. Ước lượng xác suất có một cặp ghép hoàn hảo với $c = 0.5, 1, 1.5, 2$, với 2000 đồ thị cho mỗi giá trị.
2. So sánh các kết quả với giới hạn $e^{-2 e^{-c}}$ khi $n$ lớn, do Erdős và Rényi tìm ra.
3. Ước lượng xác suất có một đỉnh bậc 0, và so sánh nó với phần 1. Điều này gợi ý gì?
:::

::: exercise exr:match-gs-compute {level=2 compute=true}
Dùng `Match` từ `examples/D1/galeshapley`. Cho mỗi người trong $2n$ người một danh sách ngẫu nhiên, với mọi thứ tự có cùng xác suất.

1. Với $n = 100$ và $n = 1000$, tìm số đề nghị trung bình qua 200 lần chạy, và so sánh nó với $n \ln n$.
2. Tìm vị trí trung bình của bạn ghép trong danh sách của một người đề nghị, và trong danh sách của một người nhận. So sánh chúng với $\ln n$ và $n / \ln n$.
:::

::: exercise exr:match-konig-hall {level=3}
@thm:konig đã được chứng minh từ @thm:hall. Hãy chứng minh chiều ngược lại: giả sử @thm:konig đúng, và cho $G$ thỏa mãn @eq:match-hall-condition. Cho $C$ là một phủ đỉnh nhỏ nhất, và cho $S = X \setminus C$.

1. Chứng minh rằng $N(S) \subseteq C \cap Y$.
2. Suy ra rằng $\lvert C \rvert \ge \lvert X \rvert$, và $G$ có một cặp ghép phủ $X$.
:::

::: exercise exr:match-gs-optimal {level=3}
Gọi một người nhận $r$ là [khả dĩ]{.idx} đối với một người đề nghị $p$ nếu có một cặp ghép ổn định ghép $p$ với $r$.

1. Chứng minh rằng không người đề nghị nào từng bị từ chối bởi một người nhận khả dĩ đối với mình. (Gợi ý: xét lần từ chối đầu tiên như vậy, khi $r$ từ chối $p$ để giữ $q$, và xét một cặp ghép ổn định ghép $p$ với $r$.)
2. Suy ra rằng @alg:gale-shapley cho mỗi người đề nghị người nhận khả dĩ tốt nhất của mình, bất kể thứ tự của các đề nghị.
3. Chứng minh rằng trong cặp ghép này mỗi người nhận nhận được người đề nghị khả dĩ tệ nhất của mình.
4. Dùng phần 1 của @exr:match-gs-run để chứng minh rằng các danh sách của @fig:stable-blocking có đúng một cặp ghép ổn định.
:::

::: exercise exr:match-tree-perfect {level=3}
1. Chứng minh rằng một cây có nhiều nhất một cặp ghép hoàn hảo. (Gợi ý: một lá phải được ghép với đỉnh kề của nó.)
2. Chứng minh rằng một cây $T$ có một cặp ghép hoàn hảo khi và chỉ khi $\operatorname{odd}(T - v) = 1$ với mọi đỉnh $v$.
:::

::: exercise exr:match-receiver-lies {level=3}
Ba người đề nghị $A$, $B$, $C$ và ba người nhận $1$, $2$, $3$ có các danh sách
$$ A\colon 3, 2, 1 \quad B\colon 3, 2, 1 \quad C\colon 2, 3, 1 \qquad 1\colon C, B, A \quad 2\colon A, C, B \quad 3\colon C, A, B . $$

1. Chạy @alg:gale-shapley và tìm bạn ghép của người nhận $2$.
2. Người nhận $2$ đưa ra danh sách sai $A, B, C$. Chạy lại thuật toán, và chứng minh rằng $2$ nhận được một bạn ghép mà $2$ thật sự thích hơn.
3. Tìm mọi cặp ghép ổn định với các danh sách thật.
:::

::: exercise exr:match-birkhoff {level=4}
Bài tập này dùng ma trận từ A1, và bạn có thể bỏ qua nó. Một ma trận vuông có các phần tử $a_{ij} \ge 0$ là ngẫu nhiên kép nếu tổng mỗi hàng và mỗi cột bằng 1. Một ma trận hoán vị có một phần tử bằng 1 trong mỗi hàng và mỗi cột, và 0 ở các vị trí khác. Năm 1946 Birkhoff đã chứng minh [@birkhoff1946] rằng mỗi ma trận ngẫu nhiên kép $A$ là một tổng $t_1 P_1 + \dots + t_k P_k$ của các ma trận hoán vị với $t_i > 0$ và $t_1 + \dots + t_k = 1$.

1. Nối hàng $i$ với cột $j$ khi $a_{ij} > 0$. Với một tập $S$ các hàng, hãy cộng các phần tử trong các hàng này theo hai cách, và chứng minh rằng $\lvert N(S) \rvert \ge \lvert S \rvert$.
2. Cho $P$ là ma trận hoán vị của một cặp ghép hoàn hảo của đồ thị này, và cho $t$ là phần tử nhỏ nhất của $A$ tại các vị trí của các số 1 của $P$. Chứng minh rằng nếu $t < 1$ thì $(A - tP)/(1 - t)$ là ngẫu nhiên kép, với ít phần tử khác 0 hơn $A$. Chứng minh định lý bằng quy nạp theo số phần tử khác 0.
3. Viết ma trận có các hàng $(\tfrac12, \tfrac12, 0)$, $(0, \tfrac12, \tfrac12)$, $(\tfrac12, 0, \tfrac12)$ dưới dạng này.
:::
