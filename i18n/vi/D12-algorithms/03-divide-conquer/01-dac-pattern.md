---
title: "Lược đồ và cây đệ quy của nó"
source: content/D12-algorithms/03-divide-conquer/01-dac-pattern.md
source_hash: "ebee2307"
translator: agent
reviewed_by: ""
---

Một thuật toán chia để trị có ba bước. Nó chia đầu vào thành các phần nhỏ hơn, nó giải mỗi phần bằng một lời gọi tới chính nó, và nó kết hợp các đáp án của các phần thành đáp án cho đầu vào. Các đầu vào nhỏ được giải trực tiếp. Sắp xếp trộn (@alg:merge-sort) chia một mảng thành hai nửa, sắp xếp mỗi nửa và trộn hai nửa đã sắp xếp. Mục này vẽ các lời gọi của một thuật toán như vậy thành một cây, đọc [[running-time|thời gian chạy]] từ cây, và dùng sắp xếp trộn để đếm số nghịch thế.

## Cây đệ quy

Giả sử một thuật toán trên đầu vào có kích thước $n$ thực hiện các lời gọi trên các đầu vào có kích thước $n_1, \dots, n_a$ và thực hiện $f(n)$ bước nữa để chia và để kết hợp. Khi đó chi phí trong trường hợp xấu nhất của nó thỏa một hệ thức truy hồi
$$
T(n) = T(n_1) + \dots + T(n_a) + f(n) ,
$$
với $T(n) = \Theta(1)$ cho các kích thước nhỏ. Một cây cho thấy chi phí của hệ thức truy hồi đến từ đâu.

::: definition def:dac-recursion-tree (Cây đệ quy)
**Cây đệ quy** của hệ thức truy hồi ở trên, với kích thước $n$, là một cây có gốc mà các nút được gán nhãn bằng các kích thước. Gốc có kích thước $n$. Một nút có kích thước $m$ không nhỏ có một con với mỗi kích thước $m_1, \dots, m_a$ của các lời gọi trên $m$, và một nút có kích thước nhỏ là một lá. Chi phí của một nút có kích thước $m$ là $f(m)$, và chi phí của một lá là $T(m)$.
:::

::: lean def:dac-recursion-tree
:::

Bằng [[strong-induction|quy nạp mạnh]] theo $n$, $T(n)$ là tổng chi phí của mọi nút của cây. Cây của gốc là gốc cùng với các cây của các con của nó ở bên dưới, và các chi phí cộng lại đúng như hệ thức truy hồi. Tổng này được tính tốt nhất theo từng mức. Mức $j$ chứa các nút ở độ sâu $j$, và tổng của mức là tổng chi phí của các nút này.

Với $T(n) = aT(n/b) + f(n)$ và $n = b^k$, mức $j$ có $a^j$ nút có kích thước $n/b^j$ với $j < k$, và mức $k$ có $a^k$ lá. Các tổng của mức là $a^j f(n/b^j)$ và $a^k T(1)$. Với hệ thức truy hồi $T(n) = 3T(n/2) + n$ của @fig:dac-opening, tổng của mức là $3^j \cdot n/2^j = (\frac32)^j n$. Các tổng của mức tạo thành một [[geometric-series|tổng hình học]] với công bội $\frac32$, nên mức cuối chiếm ưu thế, và $T(n) = \Theta(3^k) = \Theta(n^{\log_2 3})$.

Định lý thợ của D1 (@thm:master-theorem) giải $T(n) = aT(n/b) + cn^d$ theo cách này. Tổng của mức là $c n^d r^j$ với $r = a/b^d$, như trong @eq:asy-master-sum. Nếu $r < 1$, các tổng giảm theo cấp số nhân và gốc chiếm ưu thế: $T(n) = \Theta(n^d)$. Nếu $r = 1$, $\log_b n$ mức thực hiện cùng một lượng công việc: $T(n) = \Theta(n^d \log n)$. Nếu $r > 1$, các tổng tăng theo cấp số nhân và các lá chiếm ưu thế: $T(n) = \Theta(n^{\log_b a})$. Cây có ích khi không định lý nào áp dụng được. Nó cho một dự đoán, và sau đó một chứng minh bằng quy nạp xác nhận dự đoán.

## Đếm số nghịch thế

Một nghịch thế của một dãy $a_1, \dots, a_n$ là một cặp $i < j$ với $a_i > a_j$ (@def:srt-inversion). Hai danh sách ưu tiên, ví dụ hai bảng xếp hạng cùng các bộ phim, có thể được so sánh bằng số nghịch thế của một bảng xếp hạng theo thứ tự của bảng kia. Đếm qua mọi cặp cần $\Theta(n^2)$ bước. Sắp xếp trộn đếm chúng trong $O(n \log n)$ bước.

Tách dãy thành một nửa trái $L$ và một nửa phải $R$. Mỗi nghịch thế có cả hai phần tử trong $L$, cả hai trong $R$, hoặc mỗi nửa một phần tử. Các lời gọi đếm hai loại đầu. Loại thứ ba được đếm trong phép trộn. Khi phép trộn chuyển một phần tử $y$ của $R$ ra đầu ra, các phần tử của $L$ vẫn còn chờ chính là các phần tử của $L$ lớn hơn $y$. Vậy $y$ tạo thành một nghịch thế với mỗi phần tử đó.

::: algorithm alg:dac-count-inversions (Đếm số nghịch thế)
1. cho một mảng $a_1, \dots, a_n$; thuật toán sắp xếp nó và trả về số nghịch thế của nó
2. nếu $n \le 1$, trả về 0
3. đặt $m = \lfloor n/2 \rfloor$, $L = a_1, \dots, a_m$ và $R = a_{m+1}, \dots, a_n$
4. đặt $c$ là tổng các số đếm của $L$ và của $R$, việc này sắp xếp cả hai
5. trộn $L$ và $R$ vào $a$, và lấy phần tử của $L$ khi hai phần tử bằng nhau
6. | mỗi lần một phần tử của $R$ được chuyển đi trong khi $t$ phần tử của $L$ đang chờ, cộng $t$ vào $c$
7. trả về $c$
:::

```go file=examples/D12/divide/inversions.go region=count-inversions
func CountInversions(a []int) int {
    if len(a) < 2 {
        return 0
    }
    m := len(a) / 2
    left, right := slices.Clone(a[:m]), slices.Clone(a[m:])
    c := CountInversions(left) + CountInversions(right)
    i, j := 0, 0
    for k := range a {
        if j == len(right) || (i < len(left) && left[i] <= right[j]) {
            a[k] = left[i]
            i++
        } else {
            // right[j] is less than the len(left)-i keys left[i:]
            a[k] = right[j]
            j++
            c += len(left) - i
        }
    }
    return c
}
```

::: proposition prop:dac-inversions (Nghịch thế bằng sắp xếp trộn) {lean="none: thư viện này chưa phát biểu sắp xếp trộn có đếm nghịch thế như một chương trình có đếm số bước"}
@alg:dac-count-inversions trả về số nghịch thế của đầu vào và sắp xếp nó trong $O(n \log n)$ bước.
:::

::: proof
Dùng quy nạp mạnh theo $n$. Với $n \le 1$ không có nghịch thế nào. Ngược lại, theo giả thiết quy nạp, các lời gọi trả về các nghịch thế bên trong $L$ và bên trong $R$, và để lại cả hai nửa đã sắp xếp. Một cặp với $x$ trong $L$ và $y$ trong $R$ là một nghịch thế đúng khi $x > y$. Dòng 5 lấy $x$ trước $y$ nếu $x \le y$, nên $x$ vẫn còn chờ khi $y$ được chuyển đi đúng khi $x > y$. Vậy dòng 6 cộng mỗi cặp như vậy một lần, và việc sắp xếp không thay đổi các cặp nằm ở hai nửa. Số bước thỏa $T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + \Theta(n)$, như với sắp xếp trộn, nên $T(n) = O(n \log n)$ theo @prop:asy-merge-cost.
:::

Với $2, 4, 1, 3, 5$, hai nửa là $2, 4$ và $1, 3, 5$, không có nghịch thế bên trong. Phép trộn chuyển 1 đi trong khi 2 và 4 chờ, và chuyển 3 đi trong khi 4 chờ, nên số đếm là 3: các cặp $(2, 1)$, $(4, 1)$ và $(4, 3)$.

::: check chk:dac-pattern
1. Viết các tổng của mức của $T(n) = 2T(n/2) + n^2$ với $n = 2^k$. Mức nào chiếm ưu thế?
2. Cây đệ quy của $T(n) = 4T(n/2) + n$ với $n = 2^k$ có bao nhiêu lá?
3. Chạy @alg:dac-count-inversions trên $3, 1, 2$. Những phần tử nào chờ khi mỗi phần tử của $R$ được chuyển đi?
:::
