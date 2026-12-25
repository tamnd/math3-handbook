---
title: "Trò chơi, vận tải và độ phức tạp"
source: content/C4-optimization/05-linear-programming/07-lpsx-applications.md
source_hash: "e4cf8750"
translator: agent
reviewed_by: ""
---

Mục này áp dụng định lý đối ngẫu cho hai bài toán kinh điển, trò chơi ma trận và vận tải. Sau đó nó hỏi phương pháp đơn hình cần bao nhiêu phép xoay, và đưa ra một bài toán mà trên đó quy tắc Dantzig đi qua mọi đỉnh.

## Trò chơi ma trận

::: definition def:lpsx-matrix-game (Trò chơi ma trận)
Một ma trận $P$ cỡ $m \times n$ xác định một **trò chơi ma trận**. Người chơi hàng chọn một hàng $i$ và người chơi cột chọn một cột $j$, cùng một lúc, và người chơi cột trả $P_{ij}$ cho người chơi hàng. Một **chiến lược hỗn hợp** của người chơi hàng là một vectơ $y \in \Delta_m$, các xác suất của các hàng, và một chiến lược hỗn hợp của người chơi cột là một $x \in \Delta_n$. Khi cả hai chơi các chiến lược hỗn hợp, một cách độc lập, khoản trả kỳ vọng là $\langle y, Px \rangle$.
:::

::: lean def:lpsx-matrix-game
:::

Ở đây $\Delta_m = \{ y \in \mathbb{R}^m : y \ge 0 , \ \sum_i y_i = 1 \}$ là đơn hình các vectơ xác suất, như trong Chương 4. Với $y$ cố định, hàm $x \mapsto \langle y, Px \rangle = \langle P^{\mathsf T} y, x \rangle$ tuyến tính trên $\Delta_n$, nên cực tiểu của nó đạt tại một đỉnh: $\min_{x \in \Delta_n} \langle y, Px \rangle = \min_j (P^{\mathsf T} y)_j$. Cách đáp tốt nhất của người chơi cột trước một $y$ đã biết là một chiến lược thuần túy. Tương tự, $\max_{y \in \Delta_m} \langle y, Px \rangle = \max_i (Px)_i$.

::: theorem thm:lpsx-minimax (Định lý minimax)
Với mọi ma trận thực $P$ cỡ $m \times n$, tồn tại $y^* \in \Delta_m$, $x^* \in \Delta_n$ và một số $v$ với
$$ \min_j \, (P^{\mathsf T} y^*)_j = v = \max_i \, (P x^*)_i . $$ {#eq:lpsx-minimax}
Do đó $\max_{y \in \Delta_m} \min_{x \in \Delta_n} \langle y, Px \rangle = v = \min_{x \in \Delta_n} \max_{y \in \Delta_m} \langle y, Px \rangle$.
:::

::: proof
Người chơi cột muốn $s$ nhỏ nhất với $Px \le s \mathbf 1$ cho một $x \in \Delta_n$ nào đó, và người chơi hàng muốn $t$ lớn nhất với $P^{\mathsf T} y \ge t \mathbf 1$ cho một $y \in \Delta_m$ nào đó:
$$ \begin{aligned} & \text{cực tiểu hóa } s \quad \text{với ràng buộc} \quad s \mathbf 1 - Px \ge 0 , \quad \textstyle\sum_j x_j = 1 , \quad x \ge 0 , \quad s \text{ tự do} ; \\ & \text{cực đại hóa } t \quad \text{với ràng buộc} \quad t \mathbf 1 - P^{\mathsf T} y \le 0 , \quad \textstyle\sum_i y_i = 1 , \quad y \ge 0 , \quad t \text{ tự do} . \end{aligned} $$
Theo bảng của @sec:lpsx-duality, bài toán thứ hai là bài toán đối ngẫu của bài toán thứ nhất. $m$ ràng buộc $\ge$ của bài toán thứ nhất nhận các biến đối ngẫu $y_i \ge 0$, và phương trình của nó nhận biến tự do $t$. Cột của $x_j \ge 0$ cho ràng buộc $t - (P^{\mathsf T} y)_j \le 0$, và biến tự do $s$ cho phương trình $\sum_i y_i = 1$. Cả hai bài toán đều chấp nhận được: lấy một $x \in \Delta_n$ bất kỳ với $s = \max_i (Px)_i$, và một $y \in \Delta_m$ bất kỳ với $t = \min_j (P^{\mathsf T} y)_j$. Vậy bài toán thứ nhất có giá trị hữu hạn, bị chặn dưới bởi giá trị của mọi $t$ chấp nhận được. Theo @thm:lpsx-duality, cả hai có nghiệm tối ưu $(x^*, s^*)$ và $(y^*, t^*)$ với $s^* = t^* =: v$, và tại điểm tối ưu $s^* = \max_i (Px^*)_i$ và $t^* = \min_j (P^{\mathsf T} y^*)_j$. Đây là @eq:lpsx-minimax. Khi đó
$$ \max_y \min_x \langle y, Px \rangle \ge \min_j (P^{\mathsf T} y^*)_j = v = \max_i (P x^*)_i \ge \min_x \max_y \langle y, Px \rangle , $$
và @prop:ldual-minimax-inequality cho bất đẳng thức còn lại.
:::

::: lean thm:lpsx-minimax
:::

**Định lý minimax** là @thm:ldual-von-neumann, giờ được chứng minh bằng quy hoạch tuyến tính, và cặp $(y^*, x^*)$ là một điểm yên ngựa của $\langle y, Px \rangle$ như trong @def:ldual-saddle-point. Số $v$ là giá trị của trò chơi. Người chơi hàng có thể bảo đảm được $v$ bằng cách chơi $y^*$, và người chơi cột có thể giữ khoản trả ở mức $v$ bằng cách chơi $x^*$.

Để giải một trò chơi bằng phương pháp đơn hình, trước hết cộng một hằng số $k$ vào mọi khoản trả, để $P + k$ có các phần tử $\ge 1$. Việc này cộng $k$ vào giá trị, và giá trị trở thành $\ge 1$. Sau đó thay $u = x / s$: bài toán của người chơi cột trở thành "cực đại hóa $\sum_j u_j$ với ràng buộc $(P + k) u \le \mathbf 1$, $u \ge 0$", với cơ sở các biến bù tại $u = 0$ chấp nhận được. Tại điểm tối ưu $\sum_j u_j = 1 / s^*$, $x^* = s^* u$, và giá trị của $P$ là $s^* - k$. Chiến lược của người chơi hàng đến từ các nhân tử.

::: algorithm alg:lpsx-game (Giải một trò chơi ma trận) {lean="none: thủ tục chạy phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Đầu vào: một ma trận số nguyên $P$ cỡ $m \times n$.
1. chọn $k$ với $P_{ij} + k \ge 1$ với mọi $i, j$
2. giải "cực tiểu hóa $-\sum_j u_j$ với ràng buộc $(P + k) u + w = \mathbf 1$, $u, w \ge 0$" bằng @alg:lpsx-tableau với quy tắc Bland, từ cơ sở của $w$
3. đặt $\sigma = \sum_j u_j$ tại điểm tối ưu, và gọi $\pi$ là các nhân tử của cơ sở cuối cùng
4. trả về giá trị $1 / \sigma - k$, chiến lược $x = u / \sigma$ của người chơi cột và chiến lược $y = -\pi / \sigma$ của người chơi hàng
:::

Chương trình:

```go file=examples/C4/simplex/simplex.go region=game
k := int64(1)
for _, row := range P {
    for _, p := range row {
        if 1-p > k {
            k = 1 - p // now every payoff p + k is at least 1
        }
    }
}
A := make([][]*big.Rat, m) // [P + k | I]
b := make([]*big.Rat, m)
for i := range A {
    A[i] = make([]*big.Rat, n+m)
    for j := 0; j < n; j++ {
        A[i][j] = big.NewRat(P[i][j]+k, 1)
    }
    for l := 0; l < m; l++ {
        A[i][n+l] = new(big.Rat)
    }
    A[i][n+i].SetInt64(1)
    b[i] = big.NewRat(1, 1)
}
c := make([]*big.Rat, n+m) // minimize −Σu
basis := make([]int, m)
for j := range c {
    c[j] = new(big.Rat)
    if j < n {
        c[j].SetInt64(-1)
    }
}
for i := range basis {
    basis[i] = n + i
}
t, _ := NewTableau(A, b, c, basis)
t.Solve(Bland, 1<<20)
total := new(big.Rat).Neg(t.Value()) // Σu, which is positive
```

Các nhân tử $\pi$ của bước 3 đều $\le 0$, vì các chi phí rút gọn của các cột biến bù là $-\pi_i \ge 0$, và bài toán đối ngẫu của bài toán ở bước 2 nói rằng $\sum_i (-\pi_i) = \sigma$. Vậy $y = -\pi / \sigma$ nằm trong $\Delta_m$.

Xét trò chơi với các hàng $(3, -1, 2)$ và $(-2, 2, 0)$. Nếu người chơi hàng chơi hàng thứ nhất với xác suất $q$, ba cột trả $5q - 2$, $2 - 3q$ và $2q$. Người chơi cột lấy giá trị nhỏ nhất trong ba, và người chơi hàng cực đại hóa bao dưới này. Điểm cao nhất của nó tại $q = \frac12$, nơi $5q - 2 = 2 - 3q = \frac12$. Vậy giá trị là $\frac12$ và $y^* = (\frac12, \frac12)$. Người chơi cột trộn hai cột đầu theo $x^* = (\frac38, \frac58, 0)$, cho $Px^* = (\frac12, \frac12)$. Cột thứ ba trả $1$ trước $y^*$, nhiều hơn giá trị, nên theo điều kiện bù $x^*_3 = 0$. @fig:lpsx-game cho thấy bao dưới.

::: figure fig:lpsx-game {fig=c4-lpsx-game width=0.75}
Trò chơi với các hàng $(3, -1, 2)$ và $(-2, 2, 0)$. Ba đường thẳng là các khoản trả $5q - 2$, $2 - 3q$ và $2q$ của các cột khi người chơi hàng chơi hàng thứ nhất với xác suất $q$. Đường đậm màu nhấn là bao dưới của chúng. Điểm cao nhất của nó tại $q = \frac12$, với giá trị $\frac12$, nơi các đường của hai cột đầu cắt nhau. Đường của cột thứ ba đi qua phía trên điểm đó.
:::

Trong trò oẳn tù tì, mỗi người chơi ra búa, bao hoặc kéo. Bao thắng búa, kéo thắng bao, và búa thắng kéo, và người thua trả $1$. Theo thứ tự búa, bao, kéo,
$$ P = \begin{pmatrix} 0 & -1 & 1 \\ 1 & 0 & -1 \\ -1 & 1 & 0 \end{pmatrix} . $$
Ma trận này phản đối xứng, $P^{\mathsf T} = -P$, nên $\langle y, Py \rangle = 0$ với mọi $y$. Nếu người chơi hàng chơi $y^*$, người chơi cột có thể đáp bằng $x = y^*$ và trả $0$, nên $v \le 0$. Tương tự $v \ge 0$. Vậy giá trị là $0$, như với mọi trò chơi có ma trận phản đối xứng. Chiến lược $(\frac13, \frac13, \frac13)$ tối ưu cho cả hai người chơi, vì $P \mathbf 1 = 0$ và $P^{\mathsf T} \mathbf 1 = 0$: nó giữ khoản trả ở mức $0$ trước mọi cách đáp. Phép kiểm `TestGames` kiểm tra cả hai trò chơi.

## Vận tải

::: proposition prop:lpsx-transport-dual (Bài toán đối ngẫu của bài toán vận tải) {lean="none: phép thử tính tối ưu cần định lý đối ngẫu, mà Mathlib không có"}
Bài toán đối ngẫu của bài toán vận tải @eq:lpsx-transport là
$$ \text{cực đại hóa } \ \sum_j d_j v_j - \sum_i s_i w_i \quad \text{với ràng buộc} \quad v_j - w_i \le c_{ij} \ \text{với mọi } i, j . $$ {#eq:lpsx-transport-dual}
Một phương án $x$ và các giá $(v, w)$, cả hai đều chấp nhận được, là tối ưu khi và chỉ khi $x_{ij} > 0$ chỉ trên các tuyến có $v_j - w_i = c_{ij}$.
:::

::: proof
Biến $x_{ij}$ xuất hiện trong phương trình cung của nhà máy $i$ và trong phương trình cầu của thị trường $j$, cả hai với hệ số $1$. Gán cho các phương trình cung các biến đối ngẫu $-w_i$ và cho các phương trình cầu các biến $v_j$. Khi đó @def:lpsx-dual cho hàm mục tiêu $\sum_j d_j v_j - \sum_i s_i w_i$ và ràng buộc $-w_i + v_j \le c_{ij}$ cho cột của $x_{ij}$. Khẳng định thứ hai là @prop:lpsx-complementary-slackness.
:::

Bài toán đối ngẫu có một cách hiểu như một thị trường. Một nhà buôn mua hàng tại nhà máy $i$ với giá $w_i$ và bán tại thị trường $j$ với giá $v_j$. Ràng buộc nói rằng trên không tuyến nào lãi của nhà buôn vượt quá chi phí vận chuyển, nên công ty không có lý do gì để tự vận chuyển. Nhà buôn cực đại hóa thu nhập, và theo định lý đối ngẫu, thu nhập tốt nhất bằng chi phí vận chuyển nhỏ nhất. Các giá chỉ được xác định sai khác một hằng số chung, vì các phương trình có một hàng thừa, nên ta có thể đặt $w_1 = 0$.

Với ví dụ của @sec:lpsx-programs, phương pháp hai pha tìm ra phương án $x_{11} = 20$, $x_{13} = 10$, $x_{22} = 25$ và $x_{23} = 15$, với chi phí $4 \cdot 20 + 9 \cdot 10 + 3 \cdot 25 + 7 \cdot 15 = 350$. Pha một xóa hàng thừa. Các giá
$$ w = (0, 2) , \qquad v = (4, 5, 9) $$
thỏa mãn $v_j - w_i = c_{ij}$ trên bốn tuyến được dùng, và $v_2 - w_1 = 5 \le 6$ và $v_1 - w_2 = 2 \le 5$ trên hai tuyến còn lại. Giá trị đối ngẫu là $20 \cdot 4 + 25 \cdot 5 + 25 \cdot 9 - 40 \cdot 2 = 350$. Phép kiểm `TestTransport` kiểm tra phương án này.

Bài toán vận tải có một tính chất hữu ích: nếu các lượng cung và cầu là số nguyên, thì mọi nghiệm cơ sở chấp nhận được là một vectơ nguyên. Lý do là mọi ma trận con vuông của ma trận của nó có định thức bằng $0$ hoặc $\pm 1$. Điều tương tự đúng với bài toán luồng cực đại trong một mạng. Bài toán đối ngẫu của nó là bài toán lát cắt cực tiểu, và định lý đối ngẫu với các nghiệm tối ưu nguyên cho định lý luồng cực đại lát cắt cực tiểu của L. Ford và D. Fulkerson [@ford1956]: luồng lớn nhất từ một nguồn tới một đích bằng dung lượng nhỏ nhất của một tập cạnh mà khi bỏ đi thì nguồn và đích bị tách rời. C7 chứng minh định lý này và các thuật toán của nó.

## Bao nhiêu phép xoay?

@thm:lpsx-bland chặn số phép xoay bởi số cơ sở, $\binom{n}{m}$, một số tăng theo hàm mũ. V. Klee và G. Minty đã chỉ ra rằng quy tắc Dantzig có thể tiến gần tới cận này [@klee1972]. Theo dạng của V. Chvátal [@chvatal1983, Chapter 4], bài toán của họ là
$$ \text{cực đại hóa } \sum_{j=1}^n 10^{n-j} x_j \quad \text{với ràng buộc} \quad 2 \sum_{j < i} 10^{i-j} x_j + x_i \le 100^{i-1} \ (i = 1, \dots, n) , \quad x \ge 0 . $$ {#eq:lpsx-klee-minty}
Mỗi ràng buộc $i$ cho $x_i \le 100^{i-1}$. Vậy tại một điểm có $x_i = 0$, vế trái của ràng buộc $i$ không vượt quá $2 \sum_{j < i} 10^{i-j} \, 100^{j-1} < \frac29 \, 100^{i-1}$, và ràng buộc $i$ và ràng buộc $x_i \ge 0$ không bao giờ cùng tích cực. Một đỉnh có $n$ ràng buộc tích cực, nên nó có đúng một ràng buộc của mỗi cặp. Ngược lại, mỗi cách trong $2^n$ cách chọn một ràng buộc từ mỗi cặp cho một đỉnh, tìm được bằng phép thế tiến. Tập chấp nhận được là một khối lập phương bị bóp méo, **khối lập phương Klee-Minty**. Điểm tối ưu của nó là $x = (0, \dots, 0, 100^{n-1})$, với giá trị $100^{n-1}$.

::: proposition prop:lpsx-klee-minty (Khối lập phương Klee-Minty) {lean="none: khẳng định nói về các lần chạy của phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Trên @eq:lpsx-klee-minty, từ đỉnh $x = 0$, phương pháp đơn hình với quy tắc Dantzig thực hiện $2^n - 1$ phép xoay và đi qua cả $2^n$ đỉnh.
:::

::: proof
Ta phác thảo phép quy nạp của [@chvatal1983, Chapter 4]. Các ràng buộc $1, \dots, n - 1$ không chứa $x_n$. Với $x_n = 0$, phương pháp trước hết chạy như trên bài toán cỡ $n - 1$, và nó thực hiện $2^{n-1} - 1$ phép xoay tới đỉnh tốt nhất của mặt $x_n = 0$. Sau đó $x_n$ vào cơ sở. Trên mặt nơi ràng buộc $n$ tích cực, chi phí của $n - 1$ biến đầu đổi dấu, và $2^{n-1} - 1$ phép xoay tiếp theo chạy đường đi cỡ $n - 1$ theo chiều ngược lại. Tổng cộng có $2 (2^{n-1} - 1) + 1 = 2^n - 1$ phép xoay. Các hệ số chi phí $10^{n-j}$ được chọn để quy tắc Dantzig thực hiện đúng các lựa chọn này, và chương được trích dẫn kiểm tra chúng. Phép kiểm `TestKleeMinty` kiểm tra số phép xoay với $n = 3, \dots, 10$.
:::

Với $n = 3$, các giá trị dọc theo đường đi là $0$, $100$, $900$, $1000$, $9000$, $9100$, $9900$ và $10000$. Quy tắc Bland cần ít phép xoay hơn trên các bài toán này: $5, 9, 15, 25, 41, 67, 109$ và $177$ với $n = 3, \dots, 10$. Các số này thỏa mãn $a_n = a_{n-1} + a_{n-2} + 1$, nên chúng cũng tăng theo hàm mũ, như các lũy thừa của tỉ số vàng. @fig:lpsx-klee-minty cho thấy đường đi và các số đếm. Các khối lập phương bị bóp méo khác đánh bại các quy tắc khác, và chưa biết quy tắc xoay nào có số phép xoay bị chặn bởi một đa thức theo $m$ và $n$ trên mọi bài toán.

::: figure fig:lpsx-klee-minty {fig=c4-lpsx-klee-minty width=0.95}
(a) Khối lập phương Klee-Minty với $n = 3$, được bóp méo để dễ vẽ. Quy tắc Dantzig chạy dọc theo $7$ cạnh từ gốc tọa độ và đi qua cả $8$ đỉnh trước khi dừng tại đỉnh trên cùng. (b) Số phép xoay với $n = 3, \dots, 10$ trên thang lôgarit. Quy tắc Dantzig, màu nhấn, cần $2^n - 1$ phép xoay, từ $7$ tới $1023$. Quy tắc Bland, màu đen, cần từ $5$ tới $177$.
:::

Trong thực tế phương pháp đơn hình chạy nhanh. Trên các bài toán ngẫu nhiên nó cần ít phép xoay, như @fig:lpsx-pivots cho thấy, và trên các bài toán công nghiệp số phép xoay là một bội nhỏ của $m$. Phép kiểm `TestRandomPivots` giải 20 bài toán ngẫu nhiên cỡ $20 \times 40$ với quy tắc Bland, và số phép xoay lớn nhất là $26$, trong khi số cơ sở vào khoảng $\binom{40}{20} \approx 1.4 \cdot 10^{11}$.

::: figure fig:lpsx-pivots {fig=c4-lpsx-pivots width=0.75}
Số phép xoay trung bình của phương pháp đơn hình trên các bài toán ngẫu nhiên với $m$ hàng và $2m$ cột, với $m = 5, 10, \dots, 40$, mười bài toán cho mỗi $m$. Quy tắc Dantzig, màu nhấn, ở dưới $10$, và quy tắc Bland, màu đen, tăng tới khoảng $23$. Cả hai tăng chậm, gần như tỉ lệ với $m$, trong khi số cơ sở tại $m = 40$ vào khoảng $10^{23}$.
:::

Ba kết quả giải thích khoảng cách giữa cận và thực tế. Năm 1979 L. Khachiyan chỉ ra rằng phương pháp ellipsoid giải bài toán quy hoạch tuyến tính trong thời gian bị chặn bởi một đa thức theo số bit của dữ liệu [@khachiyan1979]. Đó là thuật toán đa thức đầu tiên, nhưng nó chạy chậm trong thực tế. Năm 1984 N. Karmarkar tìm ra một phương pháp điểm trong đa thức cũng chạy nhanh trong thực tế [@karmarkar1984]. Các phương pháp điểm trong đi qua phần trong của $P$, không dọc theo các cạnh của nó, và Chương 9 xây dựng chúng. Năm 2004 D. Spielman và S.-H. Teng chứng minh rằng nếu dữ liệu của một bài toán bất kỳ bị nhiễu bởi các lượng ngẫu nhiên nhỏ, thì số phép xoay kỳ vọng của một phiên bản của phương pháp đơn hình bị chặn bởi một đa thức [@spielman2004]. Phân tích trơn này giúp giải thích vì sao các trường hợp xấu như khối lập phương Klee-Minty hiếm gặp trong thực tế.

::: check chk:lpsx-applications
Giải trò chơi với ma trận $P = \begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$: tìm giá trị và các chiến lược tối ưu của cả hai người chơi.
:::
