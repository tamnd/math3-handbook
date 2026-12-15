---
title: Sắp xếp
source: content/D1-discrete-mathematics/16-asymptotics/04-sorting.md
source_hash: "196553b7"
translator: agent
reviewed_by: ""
---

Sắp xếp một danh sách là đặt các phần tử của nó theo thứ tự tăng dần. Sắp xếp là một trong những nhiệm vụ phổ biến nhất của máy tính, và một danh sách đã sắp xếp làm cho các nhiệm vụ khác trở nên nhanh, như tìm kiếm nhị phân đã cho thấy. Trong mục này, đầu vào là một danh sách số $a_0, a_1, \dots, a_{n-1}$, và các thuật toán chỉ biết về các số thông qua các phép so sánh $a_i \le a_j$. Ta đếm các phép so sánh này. Các bước khác của hai thuật toán dưới đây không quá một hằng số nhân với số phép so sánh, cộng với một hằng số nhân với $n$.

Đầu ra phải là một danh sách đã sắp xếp với cùng các phần tử như đầu vào, mỗi phần tử xuất hiện số lần như trong đầu vào. Nói cách khác, đầu ra là $a_{\pi(0)} \le a_{\pi(1)} \le \dots \le a_{\pi(n-1)}$ với một hoán vị $\pi$ của $\{0, \dots, n-1\}$.

## Sắp xếp chèn

Sắp xếp chèn làm việc theo cách nhiều người sắp một tay bài. Nó lấy từng phần tử một, và chèn mỗi phần tử vào chỗ của nó giữa các phần tử đứng trước.

::: algorithm alg:insertion-sort (Sắp xếp chèn)
1. với $i = 1, \dots, n - 1$:
2. $\quad$ đặt $x = a_i$ và $j = i$
3. $\quad$ chừng nào $j > 0$ và $a_{j-1} > x$:
4. $\quad\quad$ đặt $a_j = a_{j-1}$ và $j = j - 1$
5. $\quad$ đặt $a_j = x$
:::

Dòng 4 dịch một phần tử lớn hơn sang phải một chỗ, và dòng 5 đặt $x$ vào chỗ trống. @fig:insertion-sort-trace cho thấy một lần chạy trên danh sách $5, 2, 4, 6, 1, 3$. Hàm `InsertionSort` của `examples/D1/sorting` đếm các phép so sánh ở dòng 3 giữa $a_{j-1}$ và $x$:

```go file=examples/D1/sorting/sorting.go region=insertion
for i := 1; i < len(a); i++ {
    x := a[i] // a[0:i] is sorted; insert x into it
    j := i
    for j > 0 {
        comps++
        if a[j-1] <= x {
            break
        }
        a[j] = a[j-1] // shift a larger element one place to the right
        j--
    }
    a[j] = x
}
```

::: figure fig:insertion-sort-trace {fig=d1-insertion-sort-trace width=0.9}
Sắp xếp chèn trên $5, 2, 4, 6, 1, 3$. Mỗi hàng cho thấy danh sách trước lượt với $i = 1, \dots, 5$, và hàng cuối cho thấy kết quả. Phần tô đậm $a_0, \dots, a_{i-1}$ đã được sắp xếp. Vòng tròn đánh dấu $x = a_i$, và mũi tên đưa nó tới chỗ của nó; các phần tử mà nó đi qua dịch sang phải một chỗ. Các cột bên phải đếm số phép so sánh và số lần dịch của mỗi lượt, tổng cộng là 12 và 9.
:::

::: proposition prop:asy-insertion-correct (Sắp xếp chèn là đúng)
Sắp xếp chèn biến danh sách thành một danh sách đã sắp xếp với cùng các phần tử.
:::

::: proof
Vòng lặp ở các dòng 1 đến 5 có bất biến sau. Trước lượt với $i$, các phần tử $a_0, \dots, a_{i-1}$ là $i$ phần tử đầu tiên của đầu vào theo thứ tự tăng dần, và $a_i, \dots, a_{n-1}$ vẫn là các phần tử đầu vào ở đúng chỗ của chúng. Nó đúng với $i = 1$, vì một danh sách một phần tử là đã sắp xếp. Trong lượt với $i$, vòng lặp trong ở các dòng 3 và 4 dịch các phần tử của $a_0, \dots, a_{i-1}$ lớn hơn $x$ sang phải một chỗ. Nó dừng tại vị trí đầu tiên $j$ với $j = 0$ hoặc $a_{j-1} \le x$. @exr:asy-insertion-invariant chứng minh điều này bằng một bất biến của vòng lặp trong. Sau đó dòng 5 đặt $x$ tại vị trí $j$. Mọi phần tử trước $j$ đều không quá $x$, mọi phần tử sau $j$ cho đến vị trí $i$ đều lớn hơn $x$, và cả hai phần vẫn đã được sắp xếp. Vậy $a_0, \dots, a_i$ đã được sắp xếp, và nó gồm $i + 1$ phần tử đầu tiên của đầu vào. Khi vòng lặp kết thúc, $i = n$, và cả danh sách đã được sắp xếp.
:::

## Đếm bằng nghịch thế

Sắp xếp chèn thực hiện bao nhiêu phép so sánh? Điều đó phụ thuộc vào việc đầu vào còn cách trạng thái đã sắp xếp bao xa. Một [nghịch thế]{.idx} của một danh sách là một cặp vị trí $i < j$ với $a_i > a_j$. Một danh sách đã sắp xếp không có nghịch thế nào, và danh sách $n - 1, n - 2, \dots, 0$ có cả $\binom{n}{2}$ cặp là nghịch thế. Danh sách của @fig:insertion-sort-trace có 9 nghịch thế: số 5 đứng trước 2, 4, 1 và 3, và cứ thế.

::: proposition prop:asy-insertion-cost (Chi phí của sắp xếp chèn)
Giả sử đầu vào có $I$ nghịch thế. Khi đó sắp xếp chèn thực hiện đúng $I$ lần dịch ở dòng 4, và từ $I$ đến $I + n - 1$ phép so sánh. Trong trường hợp xấu nhất, nó thực hiện $\binom{n}{2} = n(n-1)/2$ phép so sánh.
:::

::: proof
Một lần dịch ở dòng 4 xảy ra khi $a_{j-1} > x$, và thực chất nó đổi chỗ hai phần tử kề nhau tạo thành một nghịch thế. Một lần đổi chỗ như vậy loại bỏ đúng nghịch thế này và không thay đổi cặp nào khác. Thuật toán dừng với một danh sách đã sắp xếp, không có nghịch thế nào. Vậy có đúng $I$ lần dịch. Mỗi phép so sánh ở dòng 3 được theo sau bởi một lần dịch, trừ phép so sánh cuối cùng của một lượt, khi vòng lặp dừng với $a_{j-1} \le x$. Có $n - 1$ lượt, nên số phép so sánh nằm giữa $I$ và $I + n - 1$. Danh sách theo thứ tự giảm dần có $I = \binom{n}{2}$, và trong mỗi lượt, mọi phép so sánh đều dẫn đến một lần dịch, nên nó cần $\binom{n}{2}$ phép so sánh. Không đầu vào nào cần nhiều hơn, vì mỗi lượt $i$ thực hiện nhiều nhất $i$ phép so sánh và $1 + 2 + \dots + (n-1) = \binom{n}{2}$.
:::

Vậy thời gian chạy của sắp xếp chèn là $\Theta(n^2)$. Trên một danh sách đã sắp xếp, nó chỉ thực hiện $n - 1$ phép so sánh, và trên một danh sách có ít nghịch thế, nó chạy nhanh. Điều gì xảy ra trên một đầu vào điển hình? Chương 15 trả lời câu hỏi này.

::: example ex:asy-insertion-average (Số nghịch thế trung bình)
Giả sử đầu vào là một thứ tự ngẫu nhiên đều của $n$ số phân biệt, để mỗi thứ tự trong $n!$ thứ tự có xác suất $1/n!$. Với các vị trí $i < j$, gọi $X_{ij}$ là biến chỉ báo (@def:indicator-variable) của biến cố $(i, j)$ là một nghịch thế. Đổi chỗ hai phần tử ở các vị trí $i$ và $j$ là một song ánh giữa các thứ tự trong đó $(i, j)$ là một nghịch thế và các thứ tự trong đó nó không phải. Vậy $\mathbb{E}[X_{ij}] = 1/2$. Theo tính tuyến tính (@thm:linearity-expectation-finite), số nghịch thế $I = \sum_{i<j} X_{ij}$ có kỳ vọng
$$ \mathbb{E}[I] = \binom{n}{2} \cdot \frac{1}{2} = \frac{n(n-1)}{4} . $$
Vậy trung bình sắp xếp chèn thực hiện khoảng $n^2/4$ phép so sánh, bằng một nửa trường hợp xấu nhất và vẫn là $\Theta(n^2)$.
:::

## Sắp xếp trộn

Sắp xếp trộn chia danh sách thành hai nửa, sắp xếp mỗi nửa bằng cùng phương pháp, và trộn hai nửa đã sắp xếp. Việc trộn thì dễ: phần tử nhỏ nhất của kết quả là phần tử nhỏ hơn trong hai phần tử đầu tiên.

::: algorithm alg:merge-sort (Sắp xếp trộn)
Để sắp xếp một danh sách $a$ có độ dài $n$:

1. nếu $n \le 1$: trả về $a$
2. sắp xếp $\lfloor n/2 \rfloor$ phần tử đầu tiên bằng sắp xếp trộn, và gọi kết quả là $x$
3. sắp xếp $\lceil n/2 \rceil$ phần tử còn lại bằng sắp xếp trộn, và gọi kết quả là $y$
4. trả về kết quả trộn của $x$ và $y$

Để trộn các danh sách đã sắp xếp $x_0 \le \dots \le x_{p-1}$ và $y_0 \le \dots \le y_{q-1}$: bắt đầu với $i = j = 0$ và một đầu ra rỗng. Chừng nào $i < p$ và $j < q$, so sánh $x_i$ với $y_j$, nối phần tử nhỏ hơn vào đầu ra (lấy $x_i$ nếu chúng bằng nhau) và đi qua nó. Cuối cùng, nối phần còn lại của danh sách chưa dùng hết.
:::

Trong Go, với một bộ đếm phép so sánh:

```go file=examples/D1/sorting/sorting.go region=mergesort
if len(a) <= 1 {
    return append([]int(nil), a...), 0
}
m := len(a) / 2
left, c1 := MergeSort(a[:m])
right, c2 := MergeSort(a[m:])
out, c3 := Merge(left, right)
return out, c1 + c2 + c3
```

và phép trộn:

```go file=examples/D1/sorting/sorting.go region=merge
for i < len(x) && j < len(y) {
    comps++
    if x[i] <= y[j] {
        out = append(out, x[i])
        i++
    } else {
        out = append(out, y[j])
        j++
    }
}
out = append(out, x[i:]...) // one of the two rests is empty
out = append(out, y[j:]...)
```

::: lemma lem:asy-merge (Trộn)
Kết quả trộn của các danh sách đã sắp xếp $x$ và $y$ có độ dài $p$ và $q$ là một danh sách đã sắp xếp chứa các phần tử của $x$ và $y$. Nó cần nhiều nhất $p + q - 1$ phép so sánh, nếu $p + q \ge 1$.
:::

::: proof
Bất biến của vòng lặp là: đầu ra gồm $x_0, \dots, x_{i-1}$ và $y_0, \dots, y_{j-1}$, nó đã được sắp xếp, và phần tử cuối của nó không quá $x_i$ (nếu $i < p$) và không quá $y_j$ (nếu $j < q$). Nó đúng lúc bắt đầu, với một đầu ra rỗng. Giả sử $x_i \le y_j$, nên thuật toán nối $x_i$. Đầu ra vẫn đã được sắp xếp, vì phần tử cuối của nó không quá $x_i$. Phần tử cuối mới $x_i$ không quá $x_{i+1}$, vì $x$ đã được sắp xếp, và không quá $y_j$. Trường hợp $x_i > y_j$ cũng vậy, với vai trò đổi chỗ cho nhau. Khi vòng lặp dừng, một danh sách đã dùng hết, và phần còn lại của danh sách kia đã được sắp xếp và bắt đầu bằng một phần tử ít nhất bằng phần tử cuối của đầu ra. Vậy đầu ra cuối cùng đã được sắp xếp và chứa cả $p + q$ phần tử.

Mỗi phép so sánh nối một phần tử, và phần tử cuối cùng luôn được nối mà không cần so sánh. Vậy có nhiều nhất $p + q - 1$ phép so sánh.
:::

::: theorem thm:merge-sort-correct (Sắp xếp trộn là đúng)
Với mỗi danh sách $a$ có độ dài $n$, sắp xếp trộn trả về một danh sách đã sắp xếp với cùng các phần tử như $a$.
:::

::: proof
Bằng quy nạp mạnh theo $n$ (@thm:strong-induction). Với $n \le 1$, danh sách đã được sắp xếp, và thuật toán trả về nó. Cho $n \ge 2$, và giả sử khẳng định đúng với mọi danh sách ngắn hơn. Hai nửa có độ dài $\lfloor n/2 \rfloor$ và $\lceil n/2 \rceil$, cả hai đều nhỏ hơn $n$ và ít nhất bằng 1. Theo giả thiết quy nạp, $x$ và $y$ đã được sắp xếp, và gộp lại chúng có các phần tử của $a$. Theo @lem:asy-merge, kết quả trộn của chúng đã được sắp xếp và có các phần tử này.
:::

@fig:merge-sort-tree cho thấy các lời gọi của sắp xếp trộn trên 8 phần tử dưới dạng một cây. Mỗi tầng của cây thực hiện các phép trộn có tổng độ dài $n$, nên nó thực hiện ít hơn $n$ phép so sánh, và có $\log_2 n$ tầng có phép trộn. Điều này cho cận dưới đây. Với các lũy thừa của 2, Chương 6 đã giải hệ thức truy hồi $M(n) = 2 M(n/2) + n$ với $M(1) = 0$, và tìm được $M(n) = n \log_2 n$ (@ex:rec-merge). Ở đây ta chứng minh một cận cho mọi $n$.

::: figure fig:merge-sort-tree {fig=d1-merge-sort-tree width=1.0}
Sắp xếp trộn trên 8 phần tử. Nửa trên chia danh sách cho đến khi còn các phần tử đơn lẻ; nửa dưới trộn các mảnh đã sắp xếp lại với nhau. Mỗi tầng trong ba tầng trộn trộn các danh sách có tổng độ dài 8, với nhiều nhất 7 phép so sánh; các số bên phải là số phép so sánh mà đầu vào này cần ở mỗi tầng.
:::

::: proposition prop:asy-merge-cost (Chi phí của sắp xếp trộn)
Gọi $C(n)$ là số phép so sánh lớn nhất mà sắp xếp trộn thực hiện trên một danh sách có độ dài $n$. Khi đó $C(1) = 0$ và $C(n) \le n \lceil \log_2 n \rceil$ với mọi $n \ge 1$. Vậy thời gian chạy của sắp xếp trộn là $O(n \log n)$.
:::

::: proof
Bằng quy nạp mạnh theo $n$. Với $n = 1$, không có phép so sánh nào. Cho $n \ge 2$ và $k = \lceil \log_2 n \rceil$, để $2^{k-1} < n \le 2^k$. Các nửa có độ dài $\lfloor n/2 \rfloor$ và $\lceil n/2 \rceil$, cả hai đều không quá $2^{k-1}$. Vậy $\lceil \log_2 m \rceil \le k - 1$ với mỗi độ dài $m$ trong hai độ dài đó. Theo giả thiết quy nạp và @lem:asy-merge,
$$ C(n) \le \lfloor n/2 \rfloor (k - 1) + \lceil n/2 \rceil (k - 1) + (n - 1) = n(k - 1) + n - 1 < n k . $$
:::

Trường hợp xấu nhất chính xác là $C(n) = n \lceil \log_2 n \rceil - 2^{\lceil \log_2 n \rceil} + 1$, tức là $0, 1, 3, 5, 8, 11, 14, 17$ với $n = 1, \dots, 8$. Các kiểm thử của `examples/D1/sorting` kiểm tra công thức này trên mọi hoán vị của tối đa 7 phần tử.

## Thời gian đo được

Số phép so sánh dự đoán tốc độ tăng của thời gian. @fig:timing-plot đem dự đoán này ra thử. Chúng tôi chạy cả hai hàm Go trên các danh sách số ngẫu nhiên trên máy chủ của chúng tôi, từ 1000 đến 128 000 phần tử, và lấy thời gian nhỏ nhất trong năm lần chạy. Trên một thang logarit theo cả hai chiều, một thời gian $C n^e$ trở thành một đường thẳng có hệ số góc $e$, vì $\log t = \log C + e \log n$.

::: figure fig:timing-plot {fig=d1-timing-plot width=0.9}
Thời gian đo được của sắp xếp chèn (các hình vuông) và sắp xếp trộn (các chấm) trên các danh sách ngẫu nhiên có độ dài $n$, trên một thang logarit theo cả hai chiều. Các đường màu xám là $c n^2$ và $c' n \log_2 n$, được khớp với số đo lớn nhất. Các hệ số góc khớp được là 2.09 và 0.98.
:::

Hệ số góc của sắp xếp chèn gần bằng 2, như số đếm $\Theta(n^2)$ dự đoán. Sắp xếp trộn cho một hệ số góc gần bằng 1. Thừa số $\log_2 n$ tăng từ 10 đến 17 trên khoảng này, quá chậm để thấy được trong một hệ số góc, và các chương trình khác trên máy chủ làm nhiễu các lần chạy ngắn. Tại $n = 128\,000$, sắp xếp chèn mất 3.9 giây và sắp xếp trộn mất 0.06 giây. Với một triệu phần tử, sắp xếp trộn mất 0.42 giây và sắp xếp chèn mất 6 phút 54 giây.

Còn nhiều thuật toán sắp xếp khác. Quicksort, một thuật toán được dùng rộng rãi, chọn ngẫu nhiên một phần tử và chia danh sách thành các phần tử nhỏ hơn và các phần tử lớn hơn. Nó thực hiện $\binom{n}{2}$ phép so sánh trong trường hợp xấu nhất, nhưng trung bình khoảng $2 n \ln n$, như @exr:dp-quicksort chỉ ra bằng các biến chỉ báo.

::: check chk:asy-sorting
1. Danh sách $3, 1, 2, 5, 4$ có bao nhiêu nghịch thế? Sắp xếp chèn thực hiện bao nhiêu phép so sánh trên nó?
2. Trên những danh sách nào thì sắp xếp chèn không dịch lần nào? Nó thực hiện bao nhiêu phép so sánh trên các danh sách đó?
3. Trộn các danh sách $1, 4, 9$ và $2, 3, 10, 12$. Bạn cần bao nhiêu phép so sánh?
:::
