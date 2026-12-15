---
title: Tính chất Markov
source: content/P1-probability/12-markov/01-markov-property.md
source_hash: "1cbbc8a7"
translator: agent
reviewed_by: ""
---

Các chương trước đã nghiên cứu các dãy biến độc lập. Nhiều hệ ngẫu nhiên không có các bước độc lập. Thời tiết ngày mai phụ thuộc vào thời tiết hôm nay, ô tiếp theo trong một trò chơi bàn cờ phụ thuộc vào ô hiện tại, và trang tiếp theo mà một người đọc web mở ra phụ thuộc vào trang đang ở trước mặt cô ấy. Trong mỗi trường hợp quá khứ có ảnh hưởng, nhưng chỉ thông qua trạng thái hiện tại. Mục này làm cho ý tưởng đó trở nên chính xác.

Cho $S$ là một tập hữu hạn hoặc đếm được, gọi là [không gian trạng thái]{.idx}. Các phần tử của nó là các trạng thái. Ta viết $i, j, k$ cho các trạng thái và $X_0, X_1, X_2, \dots$ cho một dãy các biến ngẫu nhiên nhận giá trị trong $S$, tất cả trên cùng một không gian xác suất. Ta xem $n$ là thời gian và $X_n$ là trạng thái tại thời điểm $n$.

::: definition def:transition-matrix (Ma trận chuyển)
Một **ma trận chuyển** trên $S$ là một họ các số $P(i, j)$, một số cho mỗi cặp trạng thái, với
$$ P(i, j) \ge 0 \quad \text{và} \quad \sum_{j \in S} P(i, j) = 1 \quad \text{với mọi } i \in S . $$
Hàng của $i$ là danh sách các số $P(i, j)$ với $j \in S$. Mỗi hàng là một phân phối trên $S$.
:::

::: definition def:markov-chain (Xích Markov)
Cho $P$ là một ma trận chuyển trên $S$ và $\mu$ là một phân phối trên $S$. Một dãy $X_0, X_1, \dots$ nhận giá trị trong $S$ là một [xích Markov]{.idx} với phân phối ban đầu $\mu$ và ma trận chuyển $P$ nếu $\mathbb{P}(X_0 = i) = \mu(i)$ với mọi $i$, và
$$ \mathbb{P}(X_{n+1} = j \mid X_0 = i_0, \dots, X_{n-1} = i_{n-1}, X_n = i) = P(i, j) $$ {#eq:markov-property}
với mọi $n \ge 0$ và mọi trạng thái $i_0, \dots, i_{n-1}, i, j$ với $\mathbb{P}(X_0 = i_0, \dots, X_n = i) > 0$.
:::

Phương trình @eq:markov-property là **tính chất Markov**. Nó nói hai điều. Phân phối của trạng thái tiếp theo khi biết toàn bộ quá khứ chỉ phụ thuộc vào trạng thái hiện tại $i$. Và phân phối này như nhau tại mọi thời điểm $n$: hàng $P(i, \cdot)$ không phụ thuộc vào $n$. Các xích có tính chất thứ hai này được gọi là thuần nhất theo thời gian. Trong sách này mọi xích đều thuần nhất theo thời gian.

Khái niệm xích Markov có trước lý thuyết độ đo. Andrei Markov đưa ra nó năm 1906 để chứng minh rằng luật số lớn đúng với một số biến phụ thuộc nhau [@markov1906]. A1 đã gặp xích Markov như tích của một ma trận với một vectơ. Chương này xây dựng chúng như các dãy ngẫu nhiên, với các tổng thay cho ma trận. Người đọc A1 sẽ tìm thấy dạng ma trận trong một mục liên kết ở cuối @sec:markov-n-step.

## Các đường đi và xác suất của chúng

Tính chất Markov cho xác suất của mỗi đường đi hữu hạn. Quy tắc nhân của xác suất có điều kiện (@prop:cp-multiplication-rule) làm việc này.

::: proposition prop:markov-path (Xác suất của một đường đi)
Cho $(X_n)$ là một xích Markov với phân phối ban đầu $\mu$ và ma trận chuyển $P$. Với mọi $n \ge 0$ và mọi trạng thái $i_0, \dots, i_n$,
$$ \mathbb{P}(X_0 = i_0, X_1 = i_1, \dots, X_n = i_n) = \mu(i_0) \, P(i_0, i_1) \, P(i_1, i_2) \cdots P(i_{n-1}, i_n) . $$ {#eq:markov-path}
Ngược lại, một dãy thỏa mãn @eq:markov-path với mọi $n$ và mọi trạng thái là một xích Markov với phân phối ban đầu $\mu$ và ma trận chuyển $P$.
:::

::: proof
Quy nạp theo $n$. Với $n = 0$ công thức là $\mathbb{P}(X_0 = i_0) = \mu(i_0)$. Cho $A_n$ là biến cố $\{X_0 = i_0, \dots, X_n = i_n\}$, và giả sử công thức đúng với $A_n$. Nếu $\mathbb{P}(A_n) = 0$ thì cũng có $\mathbb{P}(A_{n+1}) = 0$, vì $A_{n+1} \subset A_n$. Khi đó vế phải cũng bằng 0, vì nó là vế phải của $A_n$ nhân với $P(i_n, i_{n+1})$. Nếu $\mathbb{P}(A_n) > 0$ thì
$$ \mathbb{P}(A_{n+1}) = \mathbb{P}(A_n) \, \mathbb{P}(X_{n+1} = i_{n+1} \mid A_n) = \mathbb{P}(A_n) \, P(i_n, i_{n+1}) $$
theo tính chất Markov, và giả thiết quy nạp cho công thức với $A_{n+1}$.

Với chiều ngược lại, lấy một biến cố $A_n$ với $\mathbb{P}(A_n) > 0$ và trạng thái cuối $i_n = i$ của nó. Định nghĩa xác suất có điều kiện (@def:conditional-probability) và @eq:markov-path với $n$ và $n + 1$ cho
$$ \mathbb{P}(X_{n+1} = j \mid A_n) = \frac{\mathbb{P}(A_n \cap \{X_{n+1} = j\})}{\mathbb{P}(A_n)} = \frac{\mu(i_0) P(i_0, i_1) \cdots P(i_{n-1}, i) P(i, j)}{\mu(i_0) P(i_0, i_1) \cdots P(i_{n-1}, i)} = P(i, j) . $$
:::

Vậy cặp $(\mu, P)$ xác định phân phối của mỗi đoạn hữu hạn của đường đi. Hai xích Markov với cùng $\mu$ và $P$ có cùng xác suất cho mọi biến cố chỉ phụ thuộc vào hữu hạn thời điểm. Ta viết $\mathbb{P}_i$ cho các xác suất của xích với phân phối ban đầu đặt khối lượng 1 tại trạng thái $i$, và $\mathbb{E}_i$ cho các kỳ vọng của nó. “Xích bắt đầu tại $i$” nghĩa là xích này.

Mỗi cặp $(\mu, P)$ đều có một xích. Thuật toán tiếp theo xây dựng một xích từ các số đều độc lập, và đó cũng là cách mô phỏng một xích trên máy tính.

::: algorithm alg:markov-simulate (Mô phỏng một xích Markov)
Đầu vào: một ma trận chuyển $P$ trên các trạng thái $0, 1, \dots, m - 1$, một trạng thái xuất phát $x_0$, số bước $n$. Đầu ra: một đường đi $x_0, x_1, \dots, x_n$.

1. Với $t = 1, 2, \dots, n$:
2. | Đặt $i = x_{t-1}$. Lấy $U$ đều trên $[0, 1)$, độc lập với mọi lần lấy trước.
3. | Đặt $x_t$ là trạng thái $j$ đầu tiên với $U < P(i, 0) + P(i, 1) + \dots + P(i, j)$.
4. Trả về $x_0, x_1, \dots, x_n$.
:::

Bước 3 là phương pháp biến đổi ngược của Chương 3 (@thm:quantile-transform) cho phân phối trên hàng $i$: trạng thái $j$ xuất hiện với xác suất $P(i, j)$, bất kể các trạng thái trước là gì. Vậy đường đi thỏa mãn @eq:markov-path với $\mu$ là khối lượng điểm tại $x_0$, và nó là một xích Markov theo @prop:markov-path. Một điểm xuất phát ngẫu nhiên $x_0$ lấy từ $\mu$ cho phân phối ban đầu $\mu$. Gói Go `examples/P1/markov` lưu một xích dưới dạng ma trận `P` của nó. Phương thức `Step` thực hiện bước 3, và vòng lặp của `Simulate` là thuật toán.

```go file=examples/P1/markov/markov.go region=simulate
path := make([]int, steps+1)
path[0] = start
for t := 1; t <= steps; t++ {
    path[t] = c.Step(rng, path[t-1]) // depends only on the present state
}
return path
```

Cùng cách xây dựng này chứng minh rằng mọi cặp $(\mu, P)$ đều có một xích Markov trên một không gian xác suất nào đó: không gian của Chương 1 mang một dãy vô hạn các biến đều độc lập là đủ.

## Đồ thị của một xích

Một ma trận chuyển là một đồ thị có hướng có trọng số. Vẽ một chấm cho mỗi trạng thái và một mũi tên từ $i$ đến $j$ cho mỗi cặp với $P(i, j) > 0$, và viết $P(i, j)$ trên mũi tên. Một mũi tên từ $i$ đến $i$ là một khuyên. Hình này là **đồ thị chuyển** của xích. Các trọng số trên các mũi tên rời một trạng thái có tổng bằng 1, và xích di chuyển dọc theo các mũi tên như một quân cờ trong trò chơi bàn cờ: ở mỗi nhịp nó rời trạng thái của mình theo một mũi tên, được chọn theo các trọng số.

::: example ex:markov-three (Một xích trên ba trạng thái)
Trên $S = \{1, 2, 3\}$ cho xích đi từ 1 đến 2 một cách chắc chắn, từ 2 đến 1 hoặc 3 với xác suất $\frac12$ mỗi trạng thái, và từ 3 đến mỗi trạng thái với xác suất $\frac13$. @fig:markov-chain-diagram cho thấy đồ thị của nó. Các phần tử 0 không có mũi tên, nên đồ thị có 6 mũi tên cho 9 phần tử. Đường đi $1, 2, 3, 3, 1$ từ điểm xuất phát 1 có xác suất
$$ P(1, 2) \, P(2, 3) \, P(3, 3) \, P(3, 1) = 1 \cdot \tfrac12 \cdot \tfrac13 \cdot \tfrac13 = \tfrac{1}{18} . $$
Đường đi $1, 3$ có xác suất $P(1, 3) = 0$: không có mũi tên nào đi từ 1 đến 3.
:::

::: figure fig:markov-chain-diagram {fig=p1-chain-diagram width=0.85}
Xích của @ex:markov-three như một đồ thị có hướng có trọng số, bên cạnh ma trận chuyển của nó. Hàng $i$ của ma trận liệt kê trọng số của các mũi tên rời $i$. Một phần tử 0, như $P(1, 3)$, là một mũi tên không có mặt.
:::

Một đường đi của xích là một [[walk|hành trình]] dọc theo các mũi tên của đồ thị, theo nghĩa của D1 (@def:walk) với các cạnh có hướng. Xác suất @eq:markov-path của nó là tích các trọng số dọc theo hành trình, nhân với $\mu$ của điểm xuất phát.

::: example ex:markov-weather (Xích thời tiết)
Một thị trấn có ba loại ngày: nắng, nhiều mây và mưa. Một mô hình đơn giản nói rằng thời tiết ngày mai chỉ phụ thuộc vào thời tiết hôm nay, với các xác suất trong các hàng
$$ \begin{array}{c|ccc} & \text{nắng} & \text{nhiều mây} & \text{mưa} \\ \hline \text{nắng} & 0.7 & 0.2 & 0.1 \\ \text{nhiều mây} & 0.3 & 0.4 & 0.3 \\ \text{mưa} & 0.2 & 0.3 & 0.5 \end{array} $$
Một ngày nắng được theo sau bởi một ngày nắng với xác suất 0.7, nên các ngày nắng đến thành chuỗi. Độ dài một chuỗi ngày nắng có phân phối hình học (@def:geometric) với tham số $1 - 0.7 = 0.3$ và kỳ vọng $\frac{1}{0.3} \approx 3.3$ ngày, vì mỗi ngày của chuỗi kết thúc nó với xác suất 0.3, độc lập với quá khứ. @fig:weather-chain cho thấy đồ thị và 60 ngày của xích, vẽ bằng @alg:markov-simulate.
:::

## Bốn xích sẽ quay lại

Bốn xích xuất hiện lặp đi lặp lại trong chương này.

1. Bước ngẫu nhiên đơn giản trên các số nguyên. Các trạng thái là các số nguyên $\mathbb{Z}$, và $P(i, i + 1) = p$, $P(i, i - 1) = 1 - p$. Với $X_0 = 0$ và các bước độc lập $\xi_1, \xi_2, \dots$ bằng $+1$ với xác suất $p$ và bằng $-1$ với xác suất $1 - p$, bước ngẫu nhiên là $X_n = \xi_1 + \dots + \xi_n$. Với $p = \frac12$ nó là **bước ngẫu nhiên đơn giản**. Mục 5 cũng xét bước ngẫu nhiên trên lưới $\mathbb{Z}^d$, di chuyển đến một trong $2d$ điểm lân cận của nó với xác suất $\frac{1}{2d}$ mỗi điểm.
2. Bài toán phá sản của con bạc. Một con bạc có $i$ đơn vị và chơi các ván cược một đơn vị. Cô ấy thắng một ván với xác suất $p$ và thua với xác suất $q = 1 - p$. Cô ấy dừng khi có $N$ đơn vị hoặc không còn gì. Các trạng thái là $0, 1, \dots, N$; với $0 < i < N$ các hàng là các hàng của bước ngẫu nhiên, và các trạng thái $0$ và $N$ có $P(0, 0) = P(N, N) = 1$.
3. Các bình Ehrenfest. Paul và Tatiana Ehrenfest đề xuất mô hình này cho dòng khí giữa hai hộp vào năm 1907 [@ehrenfest1907]. Có $M$ quả bóng trong hai bình. Ở mỗi bước, một quả bóng được chọn ngẫu nhiên đều và được chuyển sang bình kia. Trạng thái là số $k$ quả bóng trong bình bên trái, và $P(k, k - 1) = \frac{k}{M}$, $P(k, k + 1) = \frac{M - k}{M}$.
4. Bước ngẫu nhiên trên một đồ thị. Cho $G$ là một [[simple-graph|đồ thị]] hữu hạn không có đỉnh cô lập. Từ một đỉnh $u$, bước ngẫu nhiên di chuyển đến một đỉnh kề của $u$ được chọn đều: $P(u, v) = \frac{1}{\deg u}$ nếu $v$ kề với $u$ và bằng 0 trong trường hợp còn lại. [[vertex-degree|Bậc]] $\deg u$ là số đỉnh kề (@def:degree).

Trong mỗi xích, hãy kiểm tra rằng các hàng có tổng bằng 1. Với các bình Ehrenfest, $\frac{k}{M} + \frac{M - k}{M} = 1$; với đồ thị, hàng của $u$ có $\deg u$ phần tử bằng $\frac{1}{\deg u}$.

## Bắt đầu lại

Tính chất Markov có một dạng mạnh hơn. Biết rằng xích ở $i$ tại thời điểm $m$, toàn bộ tương lai sau $m$ là một xích mới bắt đầu tại $i$, độc lập với quá khứ. Đây là dạng mà các chứng minh của chương này dùng.

::: proposition prop:markov-restart (Xích bắt đầu lại)
Cho $(X_n)$ là một xích Markov với ma trận chuyển $P$, cho $m \ge 0$, và cho $i$ là một trạng thái với $\mathbb{P}(X_m = i) > 0$. Cho $A$ là một biến cố chỉ phụ thuộc vào $X_0, \dots, X_m$, với $A \subset \{X_m = i\}$ và $\mathbb{P}(A) > 0$. Khi đó với mọi $n \ge 0$ và mọi trạng thái $j_1, \dots, j_n$,
$$ \mathbb{P}(X_{m+1} = j_1, \dots, X_{m+n} = j_n \mid A) = \mathbb{P}_i(X_1 = j_1, \dots, X_n = j_n) . $$
Nói cách khác: biết $A$, dãy $X_m, X_{m+1}, \dots$ là một xích Markov với ma trận chuyển $P$ bắt đầu tại $i$.
:::

::: proof
Biến cố $A$ là hợp rời của các biến cố $\{X_0 = i_0, \dots, X_m = i_m\}$ với $i_m = i$, một biến cố cho mỗi đường đi trong một tập $B$ các đường đi. Lấy tổng @eq:markov-path theo các đường đi này:
$$ \mathbb{P}(A \cap \{X_{m+1} = j_1, \dots, X_{m+n} = j_n\}) = \sum_{(i_0, \dots, i_m) \in B} \mu(i_0) P(i_0, i_1) \cdots P(i_{m-1}, i) \cdot P(i, j_1) P(j_1, j_2) \cdots P(j_{n-1}, j_n) . $$
Tổng của các thừa số đầu là $\mathbb{P}(A)$, và các thừa số cuối không phụ thuộc vào đường đi. Vậy vế trái là $\mathbb{P}(A) \, P(i, j_1) \cdots P(j_{n-1}, j_n)$. Chia cho $\mathbb{P}(A)$ và dùng @eq:markov-path cho xích bắt đầu tại $i$.
:::

Mệnh đề này là lý do vì sao một xích Markov “quên” quá khứ của nó. Hai con bạc mỗi người có 5 đơn vị có cùng một tương lai, bất kể họ đã chơi những ván nào để đến đó.

::: pitfall pit:markov-not-independent
Tính chất Markov không nói rằng $X_{n+1}$ độc lập với $X_{n-1}$. Trong xích thời tiết, một ngày mưa cách đây hai ngày làm cho mưa hôm nay dễ xảy ra hơn, thông qua ngày hôm qua. Tính chất nói rằng $X_{n+1}$ và quá khứ độc lập khi biết hiện tại $X_n$. Ngoài ra, một hàm của một xích Markov không nhất thiết là một xích Markov. @exr:markov-function cho một ví dụ.
:::

::: check chk:markov-property
1. Trong xích của @ex:markov-three, hãy tìm xác suất của đường đi $2, 3, 2, 1$ từ điểm xuất phát 2.
2. Trong xích thời tiết, xác suất để một ngày nắng được theo sau bởi đúng hai ngày nắng nữa rồi một ngày không nắng là bao nhiêu?
3. Hãy viết các hàng của xích Ehrenfest với $M = 2$ quả bóng.
:::
