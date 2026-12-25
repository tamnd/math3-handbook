---
title: Hai nghĩa của một hệ số nhị thức
source: content/D1-discrete-mathematics/03-binomial/01-two-meanings.md
source_hash: "c4985675"
translator: agent
reviewed_by: ""
---

Ta đã gặp ký hiệu $\binom{n}{k}$ hai lần. F1 Chương 7 định nghĩa nó bằng một quy tắc: $\binom{n}{0} = 1$, $\binom{0}{k+1} = 0$, và quy tắc Pascal
$$ \binom{n+1}{k+1} = \binom{n}{k} + \binom{n}{k+1} . $$ {#eq:bin-pascal-rule}
Chương 2 dùng nó cho một số đếm, số tập con $k$ phần tử của một tập $n$ phần tử, và tìm được công thức $n!/(k!\,(n-k)!)$ cho số đếm đó. Hai định nghĩa của cùng một ký hiệu chỉ an toàn khi chúng cho cùng những số. Mục này chứng minh rằng chúng cho cùng những số, và chứng minh đó là khuôn mẫu cho phần còn lại của chương.

## Quy tắc và số đếm trùng nhau

::: theorem thm:choose-counts-subsets (Hệ số nhị thức đếm các tập con)
Cho $A$ là một tập hữu hạn có $n$ phần tử, và cho $k \ge 0$ là một số nguyên. Số tập con $k$ phần tử của $A$ bằng hệ số nhị thức $\binom{n}{k}$ của quy tắc Pascal.
:::

::: proof
Ký hiệu $s(A, k)$ là số tập con $k$ phần tử của $A$. Theo @prop:cnt-same-size, một song ánh $A \to B$ biến các tập con $k$ phần tử của $A$ một đối một lên các tập con $k$ phần tử của $B$. Vậy $s(A, k)$ chỉ phụ thuộc vào $n = \lvert A \rvert$, và ta có thể viết $s(n, k)$. Ta chỉ ra rằng $s$ thỏa mãn ba đẳng thức của quy tắc; khi đó $s(n, k) = \binom{n}{k}$ với mọi $n$ và $k$, bằng quy nạp theo $n$.

Mỗi tập có đúng một tập con có 0 phần tử, đó là tập rỗng, nên $s(n, 0) = 1$. Tập rỗng không có tập con nào có $k + 1$ phần tử, nên $s(0, k + 1) = 0$.

Với quy tắc Pascal, cho $A$ có $n + 1$ phần tử và cố định một phần tử $a$ của nó. Chia các tập con $(k+1)$ phần tử $S$ của $A$ thành hai lớp. Nếu $a \notin S$ thì $S$ là một tập con $(k+1)$ phần tử của $A \setminus \{a\}$, một tập có $n$ phần tử; có $s(n, k+1)$ tập $S$ như thế. Nếu $a \in S$ thì $S \setminus \{a\}$ là một tập con $k$ phần tử của $A \setminus \{a\}$, và ánh xạ $S \mapsto S \setminus \{a\}$ là một song ánh lên tập các tập con $k$ phần tử của $A \setminus \{a\}$, có ánh xạ ngược là $T \mapsto T \cup \{a\}$. Có $s(n, k)$ tập $S$ như thế. Hai lớp rời nhau và phủ hết các tập con $(k+1)$ phần tử, nên quy tắc cộng cho $s(n+1, k+1) = s(n, k) + s(n, k+1)$.
:::

::: lean thm:choose-counts-subsets
:::

F1 Chương 7 đã chứng minh cùng sự kiện này cho tập $\{1, \dots, n\}$, với $n + 1$ là phần tử cố định. Chứng minh trên đúng cho mọi tập hữu hạn, và đó là dạng ta sẽ dùng. Ý tưởng của chứng minh, cố định một phần tử và hỏi xem một tập con có chứa nó hay không, là công cụ đầu tiên để chứng minh các đẳng thức nhị thức. @fig:subset-layers minh họa ý tưởng này với $n + 1 = 3$ và $a = 3$. Trong ba tập con 2 phần tử, một tập nằm trên mặt màu xám và không chứa 3, hai tập nằm trên mặt có màu và chứa 3, nên $\binom{3}{2} = \binom{2}{2} + \binom{2}{1}$.

Từ đây suy ra ngay ba sự kiện. Thứ nhất, @thm:count-combinations của Chương 2 cho
$$ \binom{n}{k} = \frac{n^{\underline{k}}}{k!} = \frac{n!}{k!\,(n-k)!} \qquad (0 \le k \le n) , $$ {#eq:bin-factorial-formula}
một chứng minh thứ hai cho công thức giai thừa của F1 Chương 7, bằng phép đếm thay vì quy nạp. Thứ hai, với $k > n$, một tập $n$ phần tử không có tập con $k$ phần tử nào, nên $\binom{n}{k} = 0$. Thứ ba, các tập con của một tập $n$ phần tử chia thành các lớp có $0, 1, \dots, n$ phần tử, nên quy tắc cộng và @thm:count-subsets cho tổng của hàng $n$.

::: corollary cor:bin-row-sum (Tổng của một hàng)
Với mọi $n \ge 0$,
$$ \sum_{k=0}^{n} \binom{n}{k} = 2^n . $$
:::

::: lean cor:bin-row-sum
:::

Vậy tổng của hàng 4 bằng 16, như phần mở đầu đã thấy. Trong các tổng của chương này, một chỉ số chạy trên “mọi $k$” sẽ chạy trên mọi số nguyên, và ta đặt $\binom{n}{k} = 0$ với $k < 0$ và với $k > n$. Với quy ước này, quy tắc Pascal @eq:bin-pascal-rule đúng với mọi số nguyên $k$, và nhiều tổng không cần ghi cận.

## Ba cách đọc một con số

Mỗi nghĩa của $\binom{n}{k}$ gợi ý một kiểu chứng minh riêng.

1. Là một số đếm, $\binom{n}{k}$ là số tập con $k$ phần tử của một tập $n$ phần tử, hay số đường đi trên lưới có $k$ bước E và $n - k$ bước N (@prop:sel-lattice-paths). Một đẳng thức được chứng minh khi cả hai vế cùng đếm một tập.
2. Là một quy tắc, $\binom{n}{k}$ là một số trong tam giác Pascal. Một đẳng thức được chứng minh bằng quy nạp theo $n$ với @eq:bin-pascal-rule.
3. Là một hệ số, $\binom{n}{k}$ là hệ số của $x^k$ trong $(1 + x)^n$, theo định lý nhị thức. Một đẳng thức được chứng minh khi ta so sánh các hệ số, hoặc thay một giá trị cho $x$.

Ba cách đọc này tương đương nhau, nên việc chọn chứng minh nào là chuyện sở thích và sự nhạy bén. Một chứng minh bằng phép đếm thường cho biết vì sao đẳng thức đúng; một chứng minh bằng đại số thường ngắn hơn và không cần ý tưởng nào. Một thói quen tốt là tìm cả hai.

::: example ex:bin-two-proofs (Một đẳng thức, hai chứng minh)
Ta chứng minh $\binom{n}{2} + \binom{n+1}{2} = n^2$ với $n \ge 1$. Bằng đại số: $\frac{n(n-1)}{2} + \frac{(n+1)n}{2} = \frac{n(2n)}{2} = n^2$. Bằng phép đếm: $n^2$ đếm các cặp $(i, j)$ trong $[n] \times [n]$. Các cặp có $i < j$ chính là các tập con 2 phần tử của $[n]$, có $\binom{n}{2}$ cặp như thế. Các cặp có $i \ge j$ ứng với các tập con 2 phần tử $\{j, i + 1\}$ của $[n + 1]$, vì $j < i + 1$, và phép tương ứng này là một song ánh; vậy có $\binom{n+1}{2}$ cặp như thế.
:::

Một chương trình dựng các hàng bằng quy tắc, chỉ dùng phép cộng, như ở F1 Chương 7:

```go file=examples/D1/binomial/binomial.go region=pascal
rows := make([][]uint64, n+1)
for m := 0; m <= n; m++ {
    row := make([]uint64, m+1)
    row[0], row[m] = 1, 1
    for k := 1; k < m; k++ {
        row[k] = rows[m-1][k-1] + rows[m-1][k] // Pascal's rule
    }
    rows[m] = row
}
return rows
```

Các phép kiểm thử của `examples/D1/binomial` so sánh mọi số đến hàng 60 với công thức giai thừa, tính bằng số nguyên lớn. Chúng cũng kiểm tra tính đối xứng của mỗi hàng, các tổng hàng $2^n$, và các đẳng thức của hai mục tiếp theo.

::: check chk:bin-meanings
1. Dùng @thm:choose-counts-subsets để giải thích vì sao $\binom{5}{2} = \binom{4}{1} + \binom{4}{2}$, với $A = \{1, \dots, 5\}$ và $a = 5$.
2. Có bao nhiêu tập con của $\{1, \dots, 10\}$ có nhiều nhất 2 phần tử?
3. Đọc $\binom{6}{2}$ theo cả ba cách: như một số tập con, như một số đường đi, và như một hệ số.
:::
