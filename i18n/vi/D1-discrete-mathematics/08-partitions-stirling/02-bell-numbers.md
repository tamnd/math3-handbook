---
title: Các số Bell
source: content/D1-discrete-mathematics/08-partitions-stirling/02-bell-numbers.md
source_hash: "c34eb7cf"
translator: agent
reviewed_by: ""
---

Bốn người bạn ở đầu chương có thể ngồi theo tổng cộng 15 cách. Số này đếm các phân hoạch của một tập 4 phần tử với số khối tùy ý.

::: definition def:bell-number (Số Bell)
Với một số nguyên $n \ge 0$, **số Bell** $B_n$ là số phân hoạch của $[n]$. Theo quy tắc cộng,
$$ B_n = \sum_{k=0}^{n} S(n, k) . $$
:::

::: lean def:bell-number
:::

Tổng các hàng của @fig:ptn-stirling-triangle cho
$$ B_0, B_1, \dots, B_{10} = 1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975 . $$
Giá trị $B_3 = 5$ là số đếm ở F1 Chương 6 (@ex:rel-partitions-small). Theo @thm:equivalence-partition, $B_n$ cũng là số quan hệ tương đương trên một tập $n$ phần tử.

::: example ex:ptn-rhymes (Sơ đồ vần)
Một bài thơ có bốn dòng. Sơ đồ vần của nó cho biết dòng nào vần với dòng nào, chẳng hạn $abab$ hoặc $aabb$. Việc vần với nhau là một quan hệ tương đương trên các dòng, nên một sơ đồ vần là một phân hoạch của $[4]$: $abab$ là $13|24$, và $aabb$ là $12|34$. Có $B_4 = 15$ sơ đồ vần cho bốn dòng, và $B_{14} = 190\,899\,322$ sơ đồ vần cho một bài sonnet mười bốn dòng.
:::

## Một hệ thức truy hồi

Các số Bell có một hệ thức truy hồi riêng, với các hệ số nhị thức làm trọng số.

::: proposition prop:ptn-bell-recurrence (Hệ thức truy hồi cho $B_n$)
Với mỗi $n \ge 0$,
$$ B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k . $$ {#eq:ptn-bell-rule}
:::

::: proof
Sắp xếp các phân hoạch của $[n + 1]$ theo khối $T$ chứa $n + 1$. Giả sử $T \setminus \{n + 1\}$ có $n - k$ phần tử. Có $\binom{n}{n-k} = \binom{n}{k}$ cách chọn các phần tử này trong $[n]$. Các khối còn lại tạo thành một phân hoạch của $k$ phần tử còn lại của $[n]$, và có $B_k$ phân hoạch như vậy. Vậy quy tắc nhân cho $\binom{n}{k} B_k$ phân hoạch với mỗi $k$, và quy tắc cộng cộng chúng lại.
:::

::: lean prop:ptn-bell-recurrence
:::

Chẳng hạn, $B_5 = \binom{4}{0} \cdot 1 + \binom{4}{1} \cdot 1 + \binom{4}{2} \cdot 2 + \binom{4}{3} \cdot 5 + \binom{4}{4} \cdot 15 = 1 + 4 + 12 + 20 + 15 = 52$. Chương 7 đã tìm ra cùng quy tắc này từ hàm sinh mũ của các số Bell (@exr:gf-bell-egf).

## Tam giác Bell

Hệ thức truy hồi cần một hàng của tam giác Pascal cho mỗi số mới. Một tam giác mà C. S. Peirce tìm ra năm 1880 chỉ cần phép cộng. Nó thường được gọi là tam giác Bell. Các hàng của nó được xây dựng theo hai quy tắc:

1. hàng 0 là một số duy nhất 1, và mỗi hàng sau bắt đầu bằng số cuối cùng của hàng phía trên nó;
2. mỗi số tiếp theo của một hàng bằng số bên trái nó cộng với số ở phía trên số bên trái đó.

Viết $A(n, k)$ cho số thứ $k$ của hàng $n$, với $0 \le k \le n$. Các quy tắc nói rằng $A(0, 0) = 1$, $A(n, 0) = A(n - 1, n - 1)$ với $n \ge 1$, và $A(n, k) = A(n, k - 1) + A(n - 1, k - 1)$ với $1 \le k \le n$. @fig:ptn-bell-triangle cho thấy các hàng 0 đến 6.

::: figure fig:ptn-bell-triangle {fig=d1-bell-triangle width=0.8}
Tam giác Bell, các hàng 0 đến 6. Mỗi hàng bắt đầu bằng số cuối cùng của hàng phía trên, và mỗi số tiếp theo bằng số bên trái nó cộng với số ở phía trên số đó, chẳng hạn $37 = 27 + 10$. Cột đầu tiên, được tô bóng, chứa các số Bell $B_0, \dots, B_6$, và số cuối cùng của hàng $n$ là $B_{n+1}$.
:::

::: proposition prop:ptn-bell-triangle (Tam giác Bell)
Với $0 \le k \le n$,
$$ A(n, k) = \sum_{j=0}^{k} \binom{k}{j} B_{n-k+j} . $$
Nói riêng, $A(n, 0) = B_n$ và $A(n, n) = B_{n+1}$.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, cả hai vế bằng 1. Cho $n \ge 1$, và giả sử công thức đúng với hàng $n - 1$. Khi đó $A(n, 0) = A(n - 1, n - 1) = \sum_j \binom{n-1}{j} B_j = B_n$ theo @eq:ptn-bell-rule, đó là công thức với $k = 0$.

Bây giờ cho $1 \le k \le n$, và giả sử công thức đúng với $A(n, k - 1)$. Theo quy tắc của tam giác và hai công thức,
$$ A(n, k) = \sum_{j} \binom{k-1}{j} B_{n-k+1+j} + \sum_{j} \binom{k-1}{j} B_{n-k+j} = \sum_{j} \Bigl( \binom{k-1}{j-1} + \binom{k-1}{j} \Bigr) B_{n-k+j} , $$
trong đó tổng thứ nhất được dời chỉ số từ $j$ sang $j - 1$. Quy tắc Pascal @eq:bin-pascal-rule biến biểu thức trong ngoặc thành $\binom{k}{j}$. Điều này chứng minh công thức với $k$. Với $k = n$, nó cho $A(n, n) = \sum_j \binom{n}{j} B_j = B_{n+1}$, lại theo @eq:ptn-bell-rule.
:::

::: lean prop:ptn-bell-triangle
:::

Tam giác cần khoảng $n^2/2$ phép cộng cho $B_0, \dots, B_n$ và mỗi lúc chỉ giữ một hàng. Các số Bell tăng nhanh: $B_{25}$ vẫn vừa trong 64 bit, nhưng $B_{26}$ thì không. Phiên bản Go trong `examples/D1/stirling` dùng các số nguyên lớn của `math/big`:

```go file=examples/D1/stirling/stirling.go region=triangle
B := []*big.Int{big.NewInt(1)}
row := []*big.Int{big.NewInt(1)}
for len(B) <= n {
    next := []*big.Int{row[len(row)-1]}
    for _, a := range row {
        next = append(next, new(big.Int).Add(next[len(next)-1], a))
    }
    B = append(B, next[0])
    row = next
}
return B
```

Phép kiểm thử trong gói so sánh các số của tam giác với tổng các hàng của các số Stirling cho đến $n = 100$, và ví dụ in ra số Bell đầu tiên lớn hơn $2^{64}$:

```text
26 4638590332229999353 49631246523618756274
846749014511809332450147
```
Dòng thứ nhất cho $n = 26$, $B_{25}$ và $B_{26}$, và dòng thứ hai cho $B_{30}$.

::: check chk:ptn-bell
1. Tính hàng 7 của tam giác Bell từ hàng 6 trong @fig:ptn-bell-triangle, và đọc ra $B_7$ và $B_8$.
2. Một tập 5 phần tử có bao nhiêu quan hệ tương đương?
3. Trong 15 phân hoạch của $[4]$, có bao nhiêu phân hoạch có 1 và 4 trong cùng một khối?
:::
