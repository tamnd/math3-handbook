---
title: "Sắp xếp trong thời gian tuyến tính"
source: content/D12-algorithms/02-sorting-selection/05-srt-linear.md
source_hash: "be488d2f"
translator: agent
reviewed_by: ""
---

Các cận dưới của @sec:srt-lower-bound đúng với các phương pháp chỉ biết về các khóa bằng phép so sánh. Nhiều khóa là các số nguyên nhỏ, như tuổi, điểm hay các chữ số của một khóa dài hơn. Khi đó một thuật toán có thể dùng một khóa làm chỉ số của một mảng, và một bước như vậy có thể có $k$ kết quả, không phải hai. Mục này sắp xếp các số nguyên trong thời gian tuyến tính theo cách đó, và nó sắp xếp các số thực ngẫu nhiên trong thời gian kỳ vọng tuyến tính.

## Sắp xếp đếm

Giả sử các khóa là các số nguyên trong $\{0, 1, \dots, k - 1\}$. Đếm xem có bao nhiêu bản ghi có mỗi khóa. Sau đó các bản ghi có khóa $v$ đi vào các vị trí sau mọi bản ghi có khóa nhỏ hơn.

::: algorithm alg:srt-counting-sort (Sắp xếp đếm)
1. cho các bản ghi $a_0, \dots, a_{n-1}$ với các khóa trong $\{0, \dots, k - 1\}$, đặt $c_0 = c_1 = \dots = c_k = 0$
2. với $i = 0$ tới $n - 1$, cộng 1 vào $c_{v+1}$, trong đó $v$ là khóa của $a_i$
3. với $v = 1$ tới $k$, cộng $c_{v-1}$ vào $c_v$
4. với $i = 0$ tới $n - 1$, theo thứ tự này
5. | gọi $v$ là khóa của $a_i$; đặt $a_i$ vào $b_{c_v}$, và cộng 1 vào $c_v$
6. trả về $b_0, \dots, b_{n-1}$
:::

Sau dòng 3, $c_v$ là số bản ghi có khóa nhỏ hơn $v$, cũng là vị trí đầu tiên cho khóa $v$ ở đầu ra. Dòng 5 lấp các vị trí cho mỗi khóa từ bên trái, theo thứ tự của đầu vào. Vậy **sắp xếp đếm** trả về các bản ghi đã sắp xếp theo khóa, và nó ổn định. Nó hoàn toàn không so sánh các khóa. Các dòng 1 và 3 tốn $O(k)$ bước, và các dòng 2, 4 và 5 tốn $O(n)$ bước, nên phương pháp chạy trong $O(n + k)$ bước. Nó cần mảng thứ hai $b$ và $k + 1$ bộ đếm, nên nó không phải là tại chỗ. Nó nhanh khi $k = O(n)$.

```go file=examples/D12/sorting/sorting.go region=counting-sort
func CountingSort(a []Item, k int) []Item {
    count := make([]int, k+1)
    for _, x := range a {
        count[x.Key+1]++
    }
    for v := 1; v <= k; v++ {
        count[v] += count[v-1] // count[v] = number of keys < v
    }
    out := make([]Item, len(a))
    for _, x := range a {
        out[count[x.Key]] = x
        count[x.Key]++
    }
    return out
}
```

Tính ổn định là mục đích của phương pháp, không phải một tác dụng phụ. Nếu dòng 4 chạy từ $i = n - 1$ giảm dần tới 0 và dòng 5 lấp các vị trí từ bên phải, phương pháp vẫn ổn định. Nếu dòng 4 chạy giảm dần trong khi dòng 5 lấp từ bên trái, nó sẽ đảo ngược các bản ghi có khóa bằng nhau. Sắp xếp theo cơ số dưới đây thất bại nếu không có một sắp xếp ổn định.

## Sắp xếp theo cơ số

Một khóa gồm $d$ chữ số trong cơ số $b$ có dạng $x = x_{d-1} b^{d-1} + \dots + x_1 b + x_0$ với các chữ số $0 \le x_t < b$. Nó nằm trong $\{0, \dots, b^d - 1\}$, một khoảng quá lớn cho sắp xếp đếm khi $d$ lớn. Thay vào đó, **sắp xếp theo cơ số** sắp xếp theo từng chữ số một, và nó bắt đầu với chữ số cuối, chữ số ít quan trọng nhất. Thứ tự này trông như ngược, nhưng mỗi lượt giữ lại công việc của các lượt trước vì nó ổn định.

::: algorithm alg:srt-radix-sort (Sắp xếp theo cơ số)
1. cho các bản ghi với khóa gồm $d$ chữ số trong cơ số $b$
2. với $t = 0$ tới $d - 1$
3. | sắp xếp các bản ghi theo chữ số $x_t$ bằng sắp xếp đếm (@alg:srt-counting-sort), với $k = b$
:::

::: proposition prop:srt-radix-correct (Sắp xếp theo cơ số là đúng) {lean="none: chứng minh cần sắp xếp theo cơ số như một dãy các phép sắp xếp ổn định theo các chữ số, mà thư viện này chưa phát biểu"}
Sau lượt $t$ của @alg:srt-radix-sort, các bản ghi được sắp xếp theo $t + 1$ chữ số cuối của chúng, tức là theo $x \bmod b^{t+1}$. Vậy sau $d$ lượt, chúng đã được sắp xếp. Phương pháp chạy trong $O(d(n + b))$ bước.
:::

::: proof
Ta dùng quy nạp theo $t$. Sau lượt $t = 0$, các bản ghi được sắp xếp theo $x_0 = x \bmod b$. Cho $t \ge 1$, và cho $x$ và $y$ là hai khóa với $x \bmod b^{t+1} < y \bmod b^{t+1}$. Nếu $x_t < y_t$, lượt $t$ đặt $x$ trước $y$. Nếu $x_t = y_t$ thì $x \bmod b^t < y \bmod b^t$, nên theo quy nạp, $x$ đứng trước $y$ sau lượt $t - 1$. Lượt $t$ ổn định và hai chữ số $x_t$ và $y_t$ bằng nhau, nên $x$ vẫn đứng trước $y$. Trong cả hai trường hợp, $x$ đứng trước $y$. Theo phân tích của sắp xếp đếm, mỗi lượt tốn $O(n + b)$ bước, và có $d$ lượt.
:::

@fig:srt-radix cho thấy ba lượt trên mười số có ba chữ số. Sau lượt đầu tiên, ba số tận cùng bằng 1 nằm theo thứ tự đầu vào của chúng. Lượt thứ hai sắp xếp theo chữ số giữa và giữ thứ tự đó giữa các số có chữ số giữa bằng nhau.

::: figure fig:srt-radix {fig=d12-srt-radix width=0.75}
Sắp xếp theo cơ số 10 trên mười số có ba chữ số. Mỗi cột là danh sách sau một lượt ổn định, theo chữ số in đậm: chữ số cuối, rồi chữ số giữa, rồi chữ số đầu. Sau lượt theo chữ số giữa, danh sách được sắp xếp theo hai chữ số cuối, và sau lượt thứ ba nó đã được sắp xếp.
:::

```go file=examples/D12/sorting/sorting.go region=radix-sort
func RadixSort(a []int, base, d int) []int {
    out, p := append([]int(nil), a...), 1
    for pass := 0; pass < d; pass++ {
        count := make([]int, base+1)
        for _, x := range out {
            count[x/p%base+1]++
        }
        for v := 1; v <= base; v++ {
            count[v] += count[v-1]
        }
        next := make([]int, len(out))
        for _, x := range out {
            g := x / p % base
            next[count[g]] = x
            count[g]++
        }
        out, p = next, p*base
    }
    return out
}
```

Cơ số là một lựa chọn tự do. Với $b = n$, các khóa trong $\{0, \dots, n^c - 1\}$ có $c$ chữ số, và sắp xếp theo cơ số chạy trong $O(cn)$ bước. Vậy có thể sắp xếp $n$ số nguyên bị chặn bởi một lũy thừa cố định của $n$ trong thời gian tuyến tính. Một số nguyên như vậy có $c \log_2 n$ bit, và một từ của máy RAM có ít nhất $\log_2 n$ bit (@def:amz-word-ram), nên số nguyên đó chiếm nhiều nhất $c$ từ. Chương 10 dùng nó trong mỗi lượt của một thuật toán sắp xếp các hậu tố của một xâu.

## Sắp xếp theo thùng

Bây giờ giả sử các khóa là các số thực trong $[0, 1)$, được rút độc lập và đều. Tạo $n$ thùng, trong đó thùng $i$ chứa các khóa trong $[i/n, (i + 1)/n)$. Đặt mỗi khóa $x$ vào thùng $\lfloor nx \rfloor$, sắp xếp mỗi thùng bằng sắp xếp chèn, và nối các thùng theo thứ tự. Đây là **sắp xếp theo thùng**. Nó đúng với mọi đầu vào, vì mọi khóa của một thùng nhỏ hơn mọi khóa của một thùng về sau. Chi phí của nó phụ thuộc vào kích thước của các thùng.

```go file=examples/D12/sorting/sorting.go region=bucket-sort
func BucketSort(a []float64) ([]float64, []int) {
    n := len(a)
    b := make([][]float64, n)
    for _, x := range a {
        i := int(x * float64(n))
        b[i] = append(b[i], x)
    }
    out := make([]float64, 0, n)
    sizes := make([]int, n)
    for i, bucket := range b {
        for j := 1; j < len(bucket); j++ {
            for k := j; k > 0 && bucket[k-1] > bucket[k]; k-- {
                bucket[k-1], bucket[k] = bucket[k], bucket[k-1]
            }
        }
        sizes[i] = len(bucket)
        out = append(out, bucket...)
    }
    return out, sizes
}
```

::: proposition prop:srt-bucket-expected (Chi phí kỳ vọng của sắp xếp theo thùng) {lean="none: thư viện này chưa có sắp xếp theo thùng, và chứng minh cần giá trị trung bình của bình phương một biến đếm nhị thức"}
Cho $n$ khóa độc lập và phân phối đều trên $[0, 1)$, và gọi $n_i$ là số khóa trong thùng $i$. Khi đó $\mathbb{E}[n_i^2] = 2 - 1/n$ với mỗi $i$. Vậy sắp xếp theo thùng thực hiện trung bình nhiều nhất $(n - 1)/2$ phép so sánh, và nó chạy trong $O(n)$ bước kỳ vọng.
:::

::: proof
Gọi $X_j$ là biến chỉ thị của biến cố khóa $j$ rơi vào thùng $i$. Xác suất của nó là độ dài $1/n$ của khoảng của thùng. Khi đó $n_i = \sum_j X_j$, và
$$
n_i^2 = \sum_{j} X_j^2 + \sum_{j \ne l} X_j X_l = \sum_j X_j + \sum_{j \ne l} X_j X_l ,
$$
vì $X_j^2 = X_j$. Với $j \ne l$, các khóa độc lập, nên $\mathbb{E}[X_j X_l] = \mathbb{P}(X_j = 1)\,\mathbb{P}(X_l = 1) = 1/n^2$. Theo tính tuyến tính của kỳ vọng,
$$
\mathbb{E}[n_i^2] = n \cdot \frac1n + n(n - 1) \cdot \frac{1}{n^2} = 2 - \frac1n .
$$
Sắp xếp chèn thực hiện nhiều nhất $m(m - 1)/2$ phép so sánh trên $m$ khóa, nên số phép so sánh kỳ vọng nhiều nhất là
$$
\sum_{i=0}^{n-1} \frac{\mathbb{E}[n_i^2] - \mathbb{E}[n_i]}{2} = n \cdot \frac{(2 - 1/n) - 1}{2} = \frac{n - 1}{2} .
$$
Các bước khác, đặt các khóa vào các thùng và nối các thùng, tốn $O(n)$ bước.
:::

Giá trị trung bình của $n_i$ là 1, và giá trị trung bình của $n_i^2$ nhỏ hơn 2. Vậy trung bình các thùng là nhỏ, dù một vài thùng chứa nhiều khóa. Các phép thử Go kiểm tra $\mathbb{E}[n_0^2]$ với $n = 100$ qua 2000 lần chạy.

::: pitfall pit:srt-bucket-uniform (Sắp xếp theo thùng cần các khóa trải đều)
@prop:srt-bucket-expected là một giá trị trung bình trên các đầu vào ngẫu nhiên, và nó dùng phân phối đều của chúng. Nếu cả $n$ khóa rơi vào $[0, 1/n)$, tất cả chúng đi vào thùng 0, và sắp xếp chèn thực hiện tới $n(n-1)/2$ phép so sánh. Sắp xếp theo thùng chạy tốt với các khóa có một phân phối đã biết mà các thùng có thể theo, và nó không chạy tốt với các khóa do một đối thủ chọn.
:::

::: check chk:srt-linear
1. Chạy sắp xếp đếm với $k = 4$ trên các khóa $2, 0, 3, 2, 0, 1, 2$. Hãy cho các bộ đếm sau dòng 3.
2. Sắp xếp $47, 12, 40, 17, 42$ bằng sắp xếp theo cơ số 10, và viết danh sách sau mỗi lượt.
3. Vì sao sắp xếp theo cơ số thất bại nếu mỗi lượt dùng một sắp xếp không ổn định? Hãy cho một ví dụ với hai khóa.
:::
