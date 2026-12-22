---
title: Các đẳng thức Rogers-Ramanujan
source: content/D2-combinatorics/05-partition-identities/06-ptid-rogers-ramanujan.md
source_hash: "1d136aa6"
translator: agent
reviewed_by: ""
---

Các đẳng thức của chương này cho đến giờ đều có chứng minh dài vài dòng khi đã tìm ra đúng song ánh hay phép đối hợp. Hai đẳng thức của mục này trông cũng đơn giản như vậy, nhưng chứng minh của chúng cần nhiều công cụ hơn những gì chương này có. Ta phát biểu chúng dưới hai dạng, đọc chúng như các mệnh đề về phân hoạch, và kiểm tra chúng bằng máy. Các chứng minh không được trình bày ở đây, và phần ghi chú ở cuối chương chỉ đến chúng.

## Hai dạng của các đẳng thức

::: theorem thm:ptid-rogers-ramanujan (Các đẳng thức Rogers-Ramanujan) {lean="none: a long proof"}
Dưới dạng chuỗi lũy thừa hình thức theo $q$,
$$ \sum_{k \ge 0} \frac{q^{k^2}}{(q)_k} = \prod_{n \ge 0} \frac{1}{(1 - q^{5n+1})(1 - q^{5n+4})} , $$ {#eq:ptid-rr-first}
$$ \sum_{k \ge 0} \frac{q^{k^2 + k}}{(q)_k} = \prod_{n \ge 0} \frac{1}{(1 - q^{5n+2})(1 - q^{5n+3})} . $$ {#eq:ptid-rr-second}
:::

Đây là **các đẳng thức Rogers-Ramanujan**. Trong ký hiệu của @def:ptid-q-pochhammer, các vế phải là $1/((q; q^5)_\infty (q^4; q^5)_\infty)$ và $1/((q^2; q^5)_\infty (q^3; q^5)_\infty)$. Cả hai vế của đẳng thức thứ nhất bắt đầu bằng $1 + q + q^2 + q^3 + 2q^4$, và cả hai vế của đẳng thức thứ hai bắt đầu bằng $1 + q^2 + q^3 + q^4 + q^5 + 2q^6$. Các vế trái trông giống chuỗi của @eq:qan-euler-distinct, và các vế phải đếm các phân hoạch có các phần thuộc các lớp cố định theo modulo 5. Không có gì trong các vế trái gợi đến số 5.

Vế phải của @eq:ptid-rr-first đếm các phân hoạch thành các phần đồng dư với 1 hoặc 4 theo modulo 5, như trong @sec:ptid-generating-functions. Vế trái cũng đếm các phân hoạch. Một phân hoạch thành $k$ phần $\lambda_1 > \lambda_2 > \dots > \lambda_k$ với $\lambda_i - \lambda_{i+1} \ge 2$ chứa bậc thang $2k - 1, 2k - 3, \dots, 3, 1$, có $k^2$ ô. Bỏ nó đi: các số $\lambda_i - (2k - 2i + 1)$ là một phân hoạch có nhiều nhất $k$ phần, được bổ sung bằng các số không. Đây là một song ánh, nên theo @prop:ptid-at-most-k-parts, số hạng $q^{k^2}/(q)_k$ đếm các phân hoạch thành $k$ phần hơn kém nhau ít nhất 2. Với đẳng thức thứ hai, bậc thang là $2k, 2k - 2, \dots, 2$, có $k^2 + k$ ô, và phần nhỏ nhất ít nhất bằng 2.

::: corollary cor:ptid-rr-partitions (Các đẳng thức dưới dạng mệnh đề về phân hoạch) {lean="none: rests on Rogers-Ramanujan"}
Với mỗi $n \ge 0$:

1. các phân hoạch của $n$ có các phần hơn kém nhau ít nhất 2 nhiều như các phân hoạch của $n$ thành các phần đồng dư với $\pm 1$ theo modulo 5;
2. các phân hoạch của $n$ có các phần hơn kém nhau ít nhất 2 và ít nhất bằng 2 nhiều như các phân hoạch của $n$ thành các phần đồng dư với $\pm 2$ theo modulo 5.
:::

Với $n = 9$, mỗi loại trong đẳng thức thứ nhất có năm phân hoạch, được vẽ trong @fig:ptid-rogers-ramanujan. Các phần hơn kém nhau ít nhất 2 cho $9$, $8 + 1$, $7 + 2$, $6 + 3$ và $5 + 3 + 1$. Các phần thuộc $\{1, 4, 6, 9\}$ cho $9$, $6 + 1 + 1 + 1$, $4 + 4 + 1$, $4 + 1 + 1 + 1 + 1 + 1$ và chín phần 1. Không có ánh xạ tự nhiên nào ghép cặp hai hàng.

::: figure fig:ptid-rogers-ramanujan {fig=d2-ptid-rogers-ramanujan width=0.95}
Các phân hoạch của 9 trong đẳng thức Rogers-Ramanujan thứ nhất. Hàng trên: năm phân hoạch có các phần hơn kém nhau ít nhất 2. Hàng dưới: năm phân hoạch thành các phần đồng dư với 1 hoặc 4 theo modulo 5. Mỗi hàng được tô một màu.
:::

Còn có một cách đọc thứ ba của vế trái của @eq:ptid-rr-first. Số hạng $q^{k^2}/(q)_k$ cũng đếm các phân hoạch có hình vuông Durfee cạnh $k$ và không có ô nào bên dưới nó, tức là các phân hoạch thành đúng $k$ phần, mọi phần ít nhất bằng $k$. Đó là đẳng thức Durfee @eq:ptid-durfee với một trong hai mảnh bị bỏ đi.

## Sơ lược lịch sử

L. J. Rogers chứng minh cả hai đẳng thức năm 1893, trong một bài báo dài về khai triển các tích vô hạn [@rogers1893]. Bài báo không gây được chú ý. S. Ramanujan tìm ra các đẳng thức trước năm 1913 mà không có chứng minh, và P. A. MacMahon phát biểu chúng trong cuốn sách của ông về phân hoạch, với các dạng của @cor:ptid-rr-partitions [@macmahon1916]. MacMahon không có chứng minh, và ông kiểm tra tay các hệ số của hai vế. Năm 1917, Ramanujan tìm thấy bài báo của Rogers, và I. Schur chứng minh lại các đẳng thức, một cách độc lập, bằng các đa thức xấp xỉ hai tổng [@schur1917]. Schur phát biểu các đẳng thức như các đẳng thức giữa các lớp phân hoạch, dạng mà ta đã dùng.

Một chứng minh bằng song ánh phải đợi đến năm 1981. A. M. Garsia và S. C. Milne dựng một chứng minh như vậy bằng nguyên lý đối hợp của Chương 1 (@thm:invol-garsia-milne) [@garsiamilne1981]. Ánh xạ của họ kết hợp các song ánh của một số đẳng thức đơn giản hơn, và nó dài. Chưa ai biết một song ánh đơn giản giữa hai họ của @fig:ptid-rogers-ramanujan.

## Kiểm tra bằng máy

Hai vế của mỗi đẳng thức có thể được so sánh với mọi $n \le N$ trong thời gian đa thức theo $N$, như MacMahon đã làm bằng tay với $n$ nhỏ. Hàm `RogersRamanujan` của `examples/D2/partitions` tính ba danh sách với $a = 0$ hoặc $a = 1$. Danh sách thứ nhất là các hệ số của $\sum_k q^{k^2 + ak}/(q)_k$, qua các phân hoạch thành nhiều nhất $k$ phần. Danh sách thứ hai đếm các phân hoạch có các phần hơn kém nhau ít nhất 2 và lớn hơn $a$. Nó dùng các số $g_m(n)$ các phân hoạch như vậy của $n$ có các phần nhiều nhất bằng $m$, và quy tắc
$$ g_m(n) = g_{m-1}(n) + g_{m-2}(n - m) , $$ {#eq:ptid-gap-recurrence}
trong đó số hạng thứ hai đếm các phân hoạch có phần lớn nhất bằng $m$, vì phần tiếp theo nhiều nhất bằng $m - 2$. Danh sách thứ ba đếm các phân hoạch thành các phần đồng dư với $a + 1$ hoặc $4 - a$ theo modulo 5, bằng phương pháp của @alg:partition-numbers.

```go file=examples/D2/partitions/partitions.go region=rogers-ramanujan
sum = make([]int64, N+1)
for k := 0; k*k+a*k <= N; k++ {
    // q^(k^2 + ak) times the partitions into at most k parts
    c := make([]int64, N+1)
    c[0] = 1
    for j := 1; j <= k; j++ {
        for m := j; m <= N; m++ {
            c[m] += c[m-j]
        }
    }
    for m := 0; m+k*k+a*k <= N; m++ {
        sum[m+k*k+a*k] += c[m]
    }
}
// g[m][n]: partitions of n, parts > a, at most m, differing by >= 2
g := make([][]int64, N+1)
for m := range g {
    g[m] = make([]int64, N+1)
    g[m][0] = 1
    for n := 1; n <= N; n++ {
        if m > 0 {
            g[m][n] = g[m-1][n]
        }
        if m > a && n >= m {
            g[m][n] += g[max(m-2, 0)][n-m]
        }
    }
}
gaps = g[N]
mod5 = make([]int64, N+1)
mod5[0] = 1
for j := 1; j <= N; j++ {
    if j%5 == a+1 || j%5 == 4-a {
        for m := j; m <= N; m++ {
            mod5[m] += mod5[m-j]
        }
    }
}
```

Các phép kiểm thử chạy hàm với $N = 200$ cho cả hai giá trị của $a$, và kiểm tra rằng ba danh sách trùng nhau. Tại $n = 200$, các số đếm là $36751595$ với đẳng thức thứ nhất và $22958885$ với đẳng thức thứ hai. Điều này kiểm tra @thm:ptid-rogers-ramanujan với $n \le 200$, còn xa mới là một chứng minh. Đó là một phép thử mà mọi chứng minh đều phải vượt qua, và nó sẽ phát hiện một lỗi in trong phát biểu.

::: check chk:ptid-rogers-ramanujan
1. Liệt kê các phân hoạch của 10 có các phần hơn kém nhau ít nhất 2, và các phân hoạch của 10 thành các phần đồng dư với $\pm 1$ theo modulo 5.
2. Làm như vậy với đẳng thức thứ hai và $n = 10$.
3. Tìm hệ số của $q^9$ trong $\sum_k q^{k^2}/(q)_k$ theo từng số hạng.
:::
