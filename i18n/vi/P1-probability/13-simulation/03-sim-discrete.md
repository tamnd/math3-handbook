---
title: Các phân phối rời rạc
source: content/P1-probability/13-simulation/03-sim-discrete.md
source_hash: "2de86386"
translator: agent
reviewed_by: ""
---

Một phân phối trên hữu hạn giá trị $0, 1, \dots, n - 1$ là một danh sách các xác suất $p(0), \dots, p(n - 1)$. Các mô phỏng luôn cần những phân phối như vậy: trạng thái tiếp theo của một xích Markov, mặt của một con xúc xắc lệch, một từ được rút theo tần suất của nó trong một văn bản. Mục này đưa ra hai phương pháp. Phương pháp bảng là phép biến đổi ngược, và chi phí của nó tăng theo $n$. Phương pháp bí danh của Alastair Walker cần một bảng mà việc xây dựng tốn chút công sức, và sau đó mỗi mẫu tốn một thời gian cố định, bất kể $n$ là bao nhiêu.

## Phương pháp bảng

Hàm phân phối của phân phối nhảy một lượng $p(i)$ tại $i$. Cho $c(i) = p(0) + \dots + p(i)$ là các tổng tích lũy, với $c(n - 1) = 1$. Theo quy tắc đổi chỗ, hàm phân vị tại $u$ là $i$ đầu tiên với $u \le c(i)$. Vậy phép biến đổi ngược cho một phân phối rời rạc là: rút $U$, và trả về $i$ đầu tiên với $U < c(i)$. Giá trị $i$ xuất hiện khi $c(i - 1) \le U < c(i)$, một khoảng có độ dài $p(i)$. Bước 3 của @alg:markov-simulate chính là phương pháp này cho một hàng của một ma trận chuyển.

Một chương trình có thể tìm $i$ theo hai cách. Tìm kiếm tuyến tính chạy qua $i = 0, 1, 2, \dots$ cho đến khi $U < c(i)$. Nó cần $i + 1$ phép so sánh cho giá trị $i$, nên chi phí trung bình của nó là $\mathbb{E}[X] + 1$ phép so sánh. Cách này nhanh khi các xác suất lớn đứng trước, và chậm với $n$ giá trị bằng nhau, khi chi phí trung bình là $\frac{n + 1}{2}$. Tìm kiếm nhị phân trong danh sách đã sắp xếp $c(0) \le c(1) \le \dots$ cần khoảng $\log_2 n$ phép so sánh cho mỗi mẫu. Kiểu `Table` của `examples/P1/sampling` giữ các tổng tích lũy và dùng tìm kiếm nhị phân với hàm `sort.Search` của Go.

## Bảng bí danh

Phương pháp bí danh thay việc tìm kiếm bằng một lựa chọn đều trong $n$ cột. Hãy hình dung phân phối như $n$ thanh, thanh của $i$ có chiều cao $n \, p(i)$. Chiều cao trung bình là 1. Một số thanh cao hơn 1 và một số thấp hơn. Cắt các mẩu từ các thanh cao, và lấp các thanh thấp lên tới chiều cao 1, theo quy tắc sau: mỗi cột nhận một mẩu từ nhiều nhất một thanh khác. Khi đó mỗi cột chứa nhiều nhất hai giá trị, giá trị của chính nó ở dưới và một bí danh ở trên.

::: definition def:alias-table (Bảng bí danh)
Một **bảng bí danh** với $n$ cột là một cặp danh sách $\mathrm{Prob}(0), \dots, \mathrm{Prob}(n - 1)$ trong $[0, 1]$ và $\mathrm{Alias}(0), \dots, \mathrm{Alias}(n - 1)$ trong $\{0, \dots, n - 1\}$. Nó cho phân phối
$$ q(j) = \frac1n \Big( \mathrm{Prob}(j) + \sum_{i \,:\, \mathrm{Alias}(i) = j} \big( 1 - \mathrm{Prob}(i) \big) \Big) , \qquad j = 0, \dots, n - 1 . $$ {#eq:sim-alias-law}
Bảng là một bảng bí danh cho phân phối $p$ nếu $q = p$.
:::

Bộ lấy mẫu rút một cột $I$ đều trên $\{0, \dots, n - 1\}$ và một số đều $V$ trên $[0, 1)$, độc lập. Nó trả về $I$ nếu $V < \mathrm{Prob}(I)$ và $\mathrm{Alias}(I)$ trong trường hợp ngược lại. Giá trị $j$ xuất hiện theo hai cách. Cột $j$ giữ giá trị của chính nó với xác suất $\frac1n \mathrm{Prob}(j)$. Và mỗi cột $i$ có bí danh $j$ cho ra $j$ với xác suất $\frac1n (1 - \mathrm{Prob}(i))$. Tổng là $q(j)$ của @eq:sim-alias-law. Vậy bộ lấy mẫu rút từ $q$, và từ $p$ khi bảng là một bảng bí danh cho $p$.

::: proposition prop:alias-correct (Mọi phân phối đều có một bảng bí danh)
Cho $p$ là một phân phối trên $\{0, \dots, n - 1\}$. Khi đó $p$ có một bảng bí danh, và phép san bằng dưới đây xây dựng một bảng như vậy trong $O(n)$ bước. Nhiều nhất $n - 1$ cột của bảng có $\mathrm{Prob}(i) < 1$.
:::

::: proof
Ta chứng minh một khẳng định mạnh hơn bằng quy nạp theo số $m$ các giá trị: cho $h(j) \ge 0$ là các chiều cao trên một tập $J$ gồm $m \ge 1$ giá trị với $\sum_{j \in J} h(j) = m$. Khi đó có $m$ cột, mỗi cột cho một $i \in J$, mỗi cột có chiều cao 1. Mỗi cột được cắt thành nhiều nhất hai mẩu, một mẩu dưới cho $i$ và một mẩu trên cho một giá trị khác. Các mẩu của mỗi giá trị $j$ cộng lại bằng $h(j)$. Nhiều nhất $m - 1$ cột có hai mẩu.

Với $m = 1$, chiều cao duy nhất là 1, và một cột đầy là đủ. Cho $m \ge 2$. Nếu mọi chiều cao đều bằng 1, lấy $m$ cột đầy. Nếu không, có một chiều cao dưới 1, vì trung bình là 1, và khi đó có một chiều cao trên 1. Chọn $s$ với $h(s) < 1$ và $l$ với $h(l) \ge 1$. Cho cột của $s$ có mẩu dưới $h(s)$ cho $s$ và mẩu trên $1 - h(s)$ cho $l$. Bỏ $s$ khỏi $J$ và cho $l$ chiều cao mới $h'(l) = h(l) - (1 - h(s))$. Nó ít nhất là $h(s) \ge 0$, vì $h(l) \ge 1$. Các chiều cao khác giữ nguyên. $m - 1$ giá trị còn lại có các chiều cao với tổng $m - h(s) - (1 - h(s)) = m - 1$. Theo giả thiết quy nạp, chúng có $m - 1$ cột, với nhiều nhất $m - 2$ cột gồm hai mẩu. Thêm cột của $s$. Khi đó giá trị $l$ có các mẩu $h'(l) + (1 - h(s)) = h(l)$, giá trị $s$ có $h(s)$, và các giá trị khác không đổi. Nhiều nhất $m - 1$ cột có hai mẩu.

Áp dụng khẳng định cho $J = \{0, \dots, n - 1\}$ và $h(j) = n \, p(j)$, với tổng $n$. Đặt $\mathrm{Prob}(i)$ là chiều cao của mẩu dưới của cột $i$ và $\mathrm{Alias}(i)$ là giá trị của mẩu trên của nó, hoặc là $i$ nếu không có mẩu trên. Các mẩu của $j$ cộng lại bằng $n \, q(j)$ theo @eq:sim-alias-law, và bằng $h(j) = n \, p(j)$ theo khẳng định. Vậy $q = p$. Mỗi bước của phép quy nạp bỏ đi một giá trị với một số cố định phép toán, nên có $O(n)$ bước nếu chương trình có thể tìm ngay một giá trị thấp và một giá trị cao. Hai danh sách các giá trị thấp và các giá trị cao làm được điều này.
:::

Thuật toán dưới đây là phép san bằng của chứng minh trong dạng của Michael Vose (1991), người giữ các giá trị thấp và các giá trị cao trong hai danh sách [@walker1977; @vose1991].

::: algorithm alg:alias-method (Phương pháp bí danh)
Đầu vào: một phân phối $p$ trên $\{0, \dots, n - 1\}$. Đầu ra: một bảng bí danh, và một mẫu cho mỗi lần gọi bộ lấy mẫu.

1. Với mỗi $i$, đặt $h(i) = n \, p(i)$. Đưa $i$ vào danh sách Small nếu $h(i) < 1$, và vào danh sách Large trong trường hợp ngược lại.
2. Trong khi Small và Large đều không rỗng:
3. | Lấy $s$ từ Small và $l$ từ Large. Đặt $\mathrm{Prob}(s) = h(s)$ và $\mathrm{Alias}(s) = l$.
4. | Đặt $h(l) = h(l) - (1 - h(s))$. Nếu $h(l) < 1$, chuyển $l$ từ Large sang Small.
5. Với mỗi $i$ còn lại trong Small hoặc Large, đặt $\mathrm{Prob}(i) = 1$ và $\mathrm{Alias}(i) = i$.
6. Để lấy mẫu: rút $I$ đều trên $\{0, \dots, n - 1\}$ và $V$ đều trên $[0, 1)$. Trả về $I$ nếu $V < \mathrm{Prob}(I)$, nếu không thì trả về $\mathrm{Alias}(I)$.
:::

Trong số học chính xác, bước 2 dừng với cả hai danh sách đều rỗng hoặc chỉ còn lại các giá trị có chiều cao đúng bằng 1. Trong số học dấu phẩy động, một giá trị có thể còn lại với chiều cao như $0.9999999999999998$, và bước 5 đặt cột của nó thành cột đầy. Sai số có cỡ của sai số làm tròn. Mã Go đi theo thuật toán từng dòng một.

```go file=examples/P1/sampling/sampling.go region=alias-build
n := len(p)
a := &Alias{Prob: make([]float64, n), Alias: make([]int, n)}
h := make([]float64, n) // the heights n p(i); the mean height is 1
var small, large []int
for i, x := range p {
    h[i] = float64(n) * x
    if h[i] < 1 {
        small = append(small, i)
    } else {
        large = append(large, i)
    }
}
for len(small) > 0 && len(large) > 0 {
    s, l := small[len(small)-1], large[len(large)-1]
    small = small[:len(small)-1]
    a.Prob[s], a.Alias[s] = h[s], l // l fills the top of column s
    h[l] -= 1 - h[s]
    if h[l] < 1 {
        large = large[:len(large)-1]
        small = append(small, l)
    }
}
for _, i := range append(small, large...) {
    a.Prob[i], a.Alias[i] = 1, i // full columns, up to rounding
}
return a, nil
```

Bộ lấy mẫu dùng một lần gọi `IntN` và một lần gọi `Float64`.

```go file=examples/P1/sampling/sampling.go region=alias-sample
i := rng.IntN(len(a.Prob))
if rng.Float64() < a.Prob[i] {
    return i
}
return a.Alias[i]
```

::: example ex:sim-alias-five (Một ví dụ mẫu: một bảng bí danh cho năm giá trị)
Lấy $p = (0.30, 0.25, 0.20, 0.15, 0.10)$ trên $\{0, 1, 2, 3, 4\}$. Các chiều cao $5 p(i)$ là $1.5, 1.25, 1, 0.75, 0.5$. Vậy Small là $(3, 4)$ và Large là $(0, 1, 2)$, vì một chiều cao đúng bằng 1 đi vào Large. Mã Go lấy phần tử cuối cùng của mỗi danh sách.

1. $s = 4$, $l = 2$: $\mathrm{Prob}(4) = 0.5$, $\mathrm{Alias}(4) = 2$. Bây giờ $h(2) = 1 - 0.5 = 0.5 < 1$, nên 2 chuyển sang Small.
2. $s = 2$, $l = 1$: $\mathrm{Prob}(2) = 0.5$, $\mathrm{Alias}(2) = 1$, và $h(1) = 1.25 - 0.5 = 0.75$ chuyển sang Small.
3. $s = 1$, $l = 0$: $\mathrm{Prob}(1) = 0.75$, $\mathrm{Alias}(1) = 0$, và $h(0) = 1.5 - 0.25 = 1.25$.
4. $s = 3$, $l = 0$: $\mathrm{Prob}(3) = 0.75$, $\mathrm{Alias}(3) = 0$, và $h(0) = 1.25 - 0.25 = 1$.
5. Small rỗng, và 0 còn lại trong Large: $\mathrm{Prob}(0) = 1$, $\mathrm{Alias}(0) = 0$.

Bảng là $\mathrm{Prob} = (1, 0.75, 0.5, 0.75, 0.5)$ và $\mathrm{Alias} = (0, 0, 1, 0, 2)$, như @fig:alias-table cho thấy. Kiểm tra bằng @eq:sim-alias-law: giá trị 0 nhận $\frac15 (1 + 0.25 + 0.25) = 0.30$, giá trị 1 nhận $\frac15 (0.75 + 0.5) = 0.25$, giá trị 2 nhận $\frac15 (0.5 + 0.5) = 0.20$, và các giá trị 3 và 4 nhận $\frac{0.75}{5} = 0.15$ và $\frac{0.5}{5} = 0.10$.
:::

::: figure fig:alias-table {fig=p1-alias-table width=1}
Phương pháp bí danh cho $p = (0.30, 0.25, 0.20, 0.15, 0.10)$. (a) Các thanh có chiều cao $5 \, p(i)$, với chiều cao trung bình 1 (nét đứt). (b) Bảng bí danh sau phép san bằng của @ex:sim-alias-five. Mỗi cột có chiều cao 1. Phần dưới của nó giữ giá trị $i$, và phần trên của nó, được đánh dấu bằng giá trị của nó, cho $\mathrm{Alias}(i)$. Diện tích của mỗi màu là $5 \, p(i)$, như trong (a).
:::

Phép thử của gói rút $10^5$ mẫu từ bảng này, với một hạt giống cố định. Các số đếm là $30309$, $24993$, $19993$, $14883$ và $9822$, so với các giá trị kỳ vọng $30000$, $25000$, $20000$, $15000$ và $10000$. @sec:sim-testing đo mức khớp như vậy bằng thống kê khi bình phương. Ở đây nó là $7.27$, và một giá trị tới $9.49$ là bình thường đối với một bộ lấy mẫu đúng với năm giá trị. Phương pháp bảng cho các số đếm $29774$, $24874$, $20142$, $15057$ và $10153$, với thống kê $5.90$.

## Nên dùng phương pháp nào

| phương pháp | chuẩn bị | một mẫu | bộ nhớ |
|---|---|---|---|
| tìm kiếm tuyến tính | $O(n)$ | $\mathbb{E}[X] + 1$ phép so sánh | $n$ số |
| tìm kiếm nhị phân | $O(n)$ | khoảng $\log_2 n$ phép so sánh | $n$ số |
| bảng bí danh | $O(n)$ | 2 số đều, 1 phép so sánh | $2n$ số |

Với một phân phối chỉ được dùng một lần, việc chuẩn bị chiếm phần lớn chi phí, và tìm kiếm tuyến tính là đơn giản nhất. Với nhiều mẫu từ một phân phối có nhiều giá trị, như các từ của một mô hình ngôn ngữ, phương pháp bí danh là nhanh nhất. Khi phân phối thay đổi sau mỗi mẫu, như các hàng của một xích Markov khi mỗi hàng chỉ được dùng vài lần, phương pháp bảng là lựa chọn thông thường.

Với các phân phối trên vô hạn giá trị, như phân phối Poisson, một bảng không thể chứa mọi giá trị. Phép biến đổi ngược với tìm kiếm tuyến tính vẫn dùng được: tính $p(0), p(1), \dots$ bằng một hệ thức truy hồi, ở đây là $p(k) = p(k - 1) \lambda / k$, và dừng tại $k$ đầu tiên với $U < c(k)$. Chi phí trung bình là $\mathbb{E}[X] + 1 = \lambda + 1$ bước.

::: pitfall pit:sim-modulo-bias (Độ lệch mô-đun)
Một chương trình cần một giá trị đều trong $\{0, \dots, 5\}$ và tính $x \bmod 6$ từ một số nguyên ngẫu nhiên $x$ 32 bit. $2^{32}$ giá trị của $x$ không chia thành sáu lớp có cỡ bằng nhau, vì $2^{32} = 6 \cdot 715827882 + 4$. Các giá trị từ 0 đến 3 có xác suất $715827883 / 2^{32}$ và các giá trị 4 và 5 có $715827882 / 2^{32}$. Ở đây độ lệch nhỏ, nhưng với một miền giá trị gần $2^{31}$ nó gần một thừa số 2. Phương thức `IntN` của Go tránh độ lệch này bằng phép loại bỏ, phương pháp của @sec:sim-rejection.
:::

::: check chk:sim-discrete
1. Rút phân phối $(0.1, 0.2, 0.7)$ trên $\{0, 1, 2\}$ bằng phương pháp bảng với tìm kiếm tuyến tính, cho $U = 0.05$, $0.25$ và $0.95$. Số phép so sánh trung bình là bao nhiêu?
2. Một bảng bí danh có $\mathrm{Prob} = (1, 0.6, 0.3)$ và $\mathrm{Alias} = (0, 0, 1)$. Tìm phân phối mà nó cho.
3. Vì sao một cột của bảng bí danh không bao giờ cần nhiều hơn hai giá trị?
:::
