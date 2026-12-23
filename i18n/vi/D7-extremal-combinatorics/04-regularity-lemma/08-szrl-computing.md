---
title: "Tính toán"
source: content/D7-extremal-combinatorics/04-regularity-lemma/08-szrl-computing.md
source_hash: "31ee35c0"
translator: agent
reviewed_by: ""
---

## Một phép kiểm tra cho một cặp

Để xác định từ định nghĩa xem một cặp $(A, B)$ có $\varepsilon$-chính quy hay không, ta sẽ phải thử mọi tập con của $A$ và $B$. Nhưng các đỉnh kề chung thì dễ đếm, và chúng chi phối mật độ của mọi cặp tập lớn.

Cho $A$ và $B$ là các tập đỉnh khác rỗng với $a = \lvert A \rvert$, $b = \lvert B \rvert$ và $d = d(A, B)$. Với $u, v \in A$, đặt $c(u, v) = \lvert N(u) \cap N(v) \cap B \rvert$. Trong một cặp ngẫu nhiên, $c(u, v) \approx d^2 b$ với $u \ne v$. Tổng của các độ lệch là
$$ \sigma(A, B) = \sum_{u, v \in A} \big\lvert c(u, v) - d^2 b \big\rvert . $$ {#eq:szrl-sigma}

::: proposition prop:szrl-codegree-test (Phép kiểm tra bằng đỉnh kề chung)
Cho $A$ và $B$ là các tập đỉnh khác rỗng của một đồ thị, với $a$, $b$, $d$ và $\sigma(A, B)$ như trên.

1. Cho $0 < \varepsilon \le 1$. Nếu $\sigma(A, B) \le \frac{\varepsilon^5}{4} a^2 b$ thì $(A, B)$ là $\varepsilon$-chính quy.
2. Cho $0 < \eta \le 1$. Nếu $\sigma(A, B) > \eta a^2 b$ thì có $X \subseteq A$ và $Y \subseteq B$ với $\lvert X \rvert \ge \frac{\eta}{8} a$, $\lvert Y \rvert \ge \frac{\eta}{8} b$ và $\lvert d(X, Y) - d \rvert > \frac{\eta}{8}$. Ở đây $Y$ là $B$ hoặc một tập $N(v) \cap B$ với $v \in A$.
:::

::: proof
Kế hoạch: với phần 1, ta viết độ lệch của một mật độ dưới dạng một tổng trên $B$ rồi bình phương nó, để các đỉnh kề chung xuất hiện. Với phần 2, một đỉnh $v$ có nhiều đỉnh $u$ mà cặp $(u, v)$ xấu cho ta nhân chứng.

*Phần 1.* Cho $X \subseteq A$ và $Y \subseteq B$ với $\lvert X \rvert \ge \varepsilon a$ và $\lvert Y \rvert \ge \varepsilon b$. Ta đi từ $d(X, Y)$ đến $d(A, Y)$ rồi đến $d$. Với $u \in A$, đặt $w(u) = \frac{1}{\lvert X \rvert} - \frac{1}{a}$ nếu $u \in X$, và $w(u) = -\frac{1}{a}$ nếu không. Các số này có tổng bằng 0, và $\lvert w(u) \rvert \le \frac{1}{\lvert X \rvert} \le \frac{1}{\varepsilon a}$. Với $y \in B$, gọi $f(y)$ là tổng của $w(u)$ trên mọi $u \in N(y) \cap A$. Khi đó $d(X, Y) - d(A, Y)$ là trung bình của $f$ trên $Y$. Vì tổng của tất cả các $w(u) w(v)$ bằng 0,
$$ \sum_{y \in B} f(y)^2 = \sum_{u, v \in A} w(u) w(v) \, c(u, v) = \sum_{u, v \in A} w(u) w(v) \big( c(u, v) - d^2 b \big) \le \frac{\sigma(A, B)}{\varepsilon^2 a^2} \le \frac{\varepsilon^3 b}{4} . $$
Theo bất đẳng thức Cauchy-Schwarz,
$$ \lvert d(X, Y) - d(A, Y) \rvert \le \Big( \frac{1}{\lvert Y \rvert} \sum_{y \in B} f(y)^2 \Big)^{1/2} \le \Big( \frac{\varepsilon^3 b}{4 \varepsilon b} \Big)^{1/2} = \frac{\varepsilon}{2} . $$
Bây giờ đặt $g(y) = \frac{1}{a} \lvert N(y) \cap A \rvert - d$ với $y \in B$. Trung bình của $g$ trên $B$ bằng 0, và
$$ \sum_{y \in B} g(y)^2 = \frac{1}{a^2} \sum_{u, v \in A} c(u, v) - d^2 b = \frac{1}{a^2} \sum_{u, v \in A} \big( c(u, v) - d^2 b \big) \le \frac{\sigma(A, B)}{a^2} \le \frac{\varepsilon^5 b}{4} . $$
Như trước, trung bình của $g$ trên $Y$ có giá trị tuyệt đối không quá $\big( \frac{\varepsilon^5 b}{4 \varepsilon b} \big)^{1/2} = \frac{\varepsilon^2}{2} \le \frac{\varepsilon}{2}$, và trung bình này là $d(A, Y) - d$. Cả hai bước cộng lại cho $\lvert d(X, Y) - d \rvert \le \varepsilon$.

*Phần 2.* Với $v \in A$, đặt $d_B(v) = \lvert N(v) \cap B \rvert$. Gọi $D^+$ là tập các $v \in A$ có $d_B(v) > (d + \frac{\eta}{8}) b$, và gọi $D^-$ là tập các đỉnh có $d_B(v) < (d - \frac{\eta}{8}) b$. Nếu một trong hai tập này có ít nhất $\frac{\eta}{8} a$ phần tử, ta lấy tập đó làm $X$, và lấy $Y = B$.

Nếu không, $D^+ \cup D^-$ có ít hơn $\frac{\eta}{4} a$ phần tử. Mỗi số hạng của @eq:szrl-sigma không quá $b$, nên các số hạng có $v \in D^+ \cup D^-$ có tổng không quá $\frac{\eta}{4} a^2 b$. Các số hạng còn lại có tổng lớn hơn $\frac{3\eta}{4} a^2 b$. Vậy có một đỉnh $v \in A$ nằm ngoài $D^+ \cup D^-$ với $\sum_{u \in A} \big\lvert c(u, v) - d^2 b \big\rvert > \frac{3 \eta}{4} ab$. Gọi $X^+$ là tập các $u \in A$ có $c(u, v) - d^2 b > \frac{\eta}{4} b$, và gọi $X^-$ là tập các đỉnh có $c(u, v) - d^2 b < -\frac{\eta}{4} b$. Các đỉnh nằm ngoài $X^+ \cup X^-$ đóng góp không quá $\frac{\eta}{4} ab$ vào tổng cuối cùng, nên $\lvert X^+ \rvert + \lvert X^- \rvert > \frac{\eta}{2} a$, và một trong hai tập có nhiều hơn $\frac{\eta}{4} a$ phần tử. Ta lấy tập này làm $X$, và lấy $Y = N(v) \cap B$.

Vì $v \notin D^+ \cup D^-$, số $d \lvert Y \rvert = d \cdot d_B(v)$ khác $d^2 b$ không quá $\frac{\eta}{8} b$. Với $u \in X^+$, điều này cho $\lvert N(u) \cap Y \rvert = c(u, v) > d \lvert Y \rvert + \frac{\eta}{8} b$. Nói riêng, $\lvert Y \rvert > \frac{\eta}{8} b$, và khi lấy trung bình theo $u \in X^+$ ta được $d(X^+, Y) - d > \frac{\eta b}{8 \lvert Y \rvert} \ge \frac{\eta}{8}$. Với $u \in X^-$, tương tự ta có $c(u, v) < d \lvert Y \rvert - \frac{\eta}{8} b$. Vì $c(u, v) \ge 0$, ta lại có $\lvert Y \rvert > \frac{\eta}{8} b$, và $d - d(X^-, Y) > \frac{\eta}{8}$.
:::

Giữa hai phần có một khoảng trống. Một cặp vượt qua phép kiểm tra là $\varepsilon$-chính quy. Một cặp không vượt qua, với $\eta = \frac{\varepsilon^5}{4}$, vẫn có thể $\varepsilon$-chính quy. Điều này đủ tốt cho bổ đề chính quy, vì một cặp không vượt qua cho các tập làm tăng năng lượng. Ta không thể hy vọng có một phép kiểm tra chính xác: việc xác định xem một cặp cho trước có $\varepsilon$-chính quy hay không là một bài toán khó theo nghĩa của lý thuyết NP-đầy đủ [@alonduke1994].

Hàm `Witness` theo sát phần thứ hai của chứng minh. Nó thử mọi đỉnh $v$ và giữ lại các tập làm năng lượng tăng nhiều nhất.

```go file=examples/D7/regularity/regularity.go region=test
var more, less []int // vertices with a degree that is too large or too small
for _, a := range as {
    if t := g.Density([]int{a}, bs) - d; t > eta/8 {
        more = append(more, a)
    } else if t < -eta/8 {
        less = append(less, a)
    }
}
try(more, bs)
try(less, bs)
for i, row := range g.Common(as, bs) {
    var near, up, down []int // the neighbors of as[i], and the vertices with too many or too few of them
    for _, y := range bs {
        if g[as[i]][y] {
            near = append(near, y)
        }
    }
    for j, c := range row {
        if t := float64(c) - d*d*b; t > eta*b/4 {
            up = append(up, as[j])
        } else if t < -eta*b/4 {
            down = append(down, as[j])
        }
    }
    try(up, near)
    try(down, near)
}
```

Ở đây `d` và `b` là $d$ và $\lvert B \rvert$, hàm `Common` trả về ma trận của tất cả các $c(u, v)$, còn `try` so sánh $\lvert X \rvert \lvert Y \rvert (d(X, Y) - d)^2$ với giá trị tốt nhất tính đến lúc đó.

## Thuật toán

::: algorithm alg:szrl-partition (Một phân hoạch chính quy)
Đầu vào: một đồ thị có tập đỉnh $V$, và một số $0 < \varepsilon \le 1$. Đặt $\eta = \frac{\varepsilon^5}{4}$.

1. Bắt đầu với phân hoạch $\mathcal{P} = \{V\}$.
2. Với mỗi cặp phần $V_i, V_j$ có $j \le i$, tính $\sigma(V_i, V_j)$. Cặp này *không đạt* nếu $\sigma(V_i, V_j) > \eta \, \lvert V_i \rvert^2 \, \lvert V_j \rvert$. Với mỗi cặp không đạt, tìm $X \subseteq V_i$ và $Y \subseteq V_j$ như trong @prop:szrl-codegree-test.
3. Nếu trọng số của tất cả các cặp không đạt, tính theo cả hai thứ tự, không quá $\varepsilon$ thì dừng. Kết quả là $\mathcal{P}$.
4. Nếu không, cắt mỗi phần theo tất cả các tập của bước 2 nằm trong nó. Kết quả là phân hoạch $\mathcal{P}$ mới. Quay lại bước 2.
:::

::: proposition prop:szrl-algorithm (Thuật toán là đúng)
@alg:szrl-partition dừng sau ít hơn $2^{20} \, \varepsilon^{-21}$ lượt cắt, và kết quả của nó là một phân hoạch $\varepsilon$-chính quy.
:::

::: proof
Khi thuật toán dừng, mọi cặp đạt đều $\varepsilon$-chính quy theo phần 1 của @prop:szrl-codegree-test, và các cặp còn lại có trọng số không quá $\varepsilon$. Trong một lượt cắt, các cặp không đạt có trọng số lớn hơn $\varepsilon$. Với mỗi cặp đó, phần 2 cho $\lvert X \rvert \lvert Y \rvert (d(X, Y) - d)^2 > \left( \frac{\eta}{8} \right)^4 \lvert V_i \rvert \lvert V_j \rvert$. Chứng minh của @lem:szrl-energy-boost, với các tập này thay cho các nhân chứng, chỉ ra rằng năng lượng tăng hơn $\varepsilon \left( \frac{\eta}{8} \right)^4 = \varepsilon \left( \frac{\varepsilon^5}{32} \right)^4 = 2^{-20} \varepsilon^{21}$. Năng lượng không quá 1.
:::

Việc tìm tất cả các số $c(u, v)$ cho một cặp cần khoảng $a^2 b$ bước, và tổng trên tất cả các cặp phần không quá $n^3$ trong mỗi lượt. Vậy với $\varepsilon$ cố định, thời gian là đa thức theo $n$. Hàm `Step` thực hiện một lượt.

## Điều xảy ra trong thực tế

Số $\eta = \frac{\varepsilon^5}{4}$ rất nhỏ: với $\varepsilon = 0.25$ nó khoảng $0.00024$. Các số hạng của @eq:szrl-sigma có $u = v$ có tổng ít nhất $a (d - d^2) b$. Tổng này lớn hơn $\eta a^2 b$ nếu $a < \frac{d - d^2}{\eta}$, nên với $d = \frac{1}{2}$, mỗi cặp mà $A$ có không quá 1000 đỉnh đều không đạt. Vì vậy với các đồ thị nhỏ, ta chạy chương trình với một số $\eta$ lớn hơn và theo dõi năng lượng.

Lấy đồ thị của @fig:szrl-iteration với ba nhóm ẩn, mỗi nhóm 80 đỉnh. Phân hoạch thành các nhóm ẩn có năng lượng $0.3107$. Bảng sau cho kết quả của `Partition` với $\varepsilon = 0.1$ và $\eta = 0.02$.

| lượt | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| số phần | 1 | 4 | 29 | 240 |
| năng lượng | 0.2209 | 0.2625 | 0.3159 | 0.4700 |

Sau hai lượt, chương trình đã tìm ra cấu trúc. Lượt thứ ba phá hỏng kết quả: các khác biệt ngẫu nhiên trong các phần nhỏ trông như có cấu trúc, và mỗi đỉnh trở thành một phần riêng. Khi đó năng lượng là mật độ $0.4700$ của đồ thị.

Hàm `Greedy` thận trọng hơn. Trong mỗi lượt, nó chỉ cắt một cặp, là cặp làm năng lượng tăng nhiều nhất. @fig:szrl-iteration cho thấy sáu bước của nó. Sau ba bước có 8 phần với năng lượng $0.3098$, gần với các nhóm ẩn. Cả ba bước tiếp theo cộng lại chỉ tăng thêm chưa đến $0.004$. Một đường cong trở nên phẳng như vậy là dấu hiệu thực tế cho thấy cấu trúc đã được tìm ra.

::: pitfall pit:szrl-practice (Bổ đề chính quy và dữ liệu)
Đừng dùng các hằng số của bổ đề để lên kế hoạch cho một phép tính. Dù vậy ý tưởng vẫn có ích: cắt ở nơi số đỉnh kề chung lệch nhiều nhất, và dừng khi năng lượng không tăng nữa.
:::

::: check chk:szrl-computing
1. Cho $A$ và $B$ có $k$ đỉnh mỗi tập, và cho các cạnh giữa chúng tạo thành một cặp ghép hoàn hảo. Tìm $\sigma(A, B)$.
2. Phép kiểm tra chấp nhận một cặp với $\eta = 0.02$. Khi đó @prop:szrl-codegree-test nói rằng nó $\varepsilon$-chính quy với những $\varepsilon$ nào?
3. Bước 3 của @alg:szrl-partition dùng trọng số của các cặp theo cả hai thứ tự. Vì sao phép kiểm tra cho $(V_i, V_j)$ với $j < i$ cũng cho biết điều gì đó về $(V_j, V_i)$?
:::
