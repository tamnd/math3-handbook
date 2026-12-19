---
title: "Đếm hai lần"
source: content/D11-olympiad-combinatorics/06-counting-twice/01-dbc-twice.md
source_hash: "24e97cbf"
translator: agent
reviewed_by: ""
---

D1 Chương 1 đã chứng minh định lý đếm bằng hai cách (@thm:double-counting). Cho $R$ là một tập các cặp $(a, b)$ với $a$ thuộc một tập hữu hạn $A$ và $b$ thuộc một tập hữu hạn $B$. Đếm các cặp của $R$ theo thành phần thứ nhất và theo thành phần thứ hai, và bạn được cùng một số:
$$ \sum_{a \in A} r(a) = \lvert R \rvert = \sum_{b \in B} c(b) . $$
Ở đây $r(a)$ là số cặp bắt đầu bằng $a$, và $c(b)$ là số cặp kết thúc bằng $b$. Định lý chỉ là một dòng, và toàn bộ công việc của một chứng minh nằm ở việc chọn $R$. Cạm bẫy ở D1 (@pit:cnt-name-the-set) nói điều đó thật ngắn gọn: hãy gọi tên tập hợp.

## Điểm và tập

Phần lớn các bài toán của chương này có cùng một dáng. Có một tập hữu hạn các điểm, và một danh sách các tập con của nó. Một danh sách các tập con của một tập hữu hạn là một hệ tập, và các tập con của nó thường được gọi là các khối. Danh sách có thể chứa một tập con hai lần.

Viết hệ tập thành một bảng. Bảng có mỗi tập một hàng và mỗi điểm một cột, và phần tử ở hàng $S$ và cột $p$ bằng 1 khi $p \in S$ và bằng 0 trong trường hợp ngược lại. Bảng này là ma trận liên thuộc của hệ tập. Phía bên phải của @fig:dbc-opening là ma trận liên thuộc của mặt phẳng Fano.

Các số 1 của ma trận liên thuộc là các cặp $(S, p)$ với $p \in S$. Đếm chúng theo hàng và bạn được kích thước của các tập. Đếm chúng theo cột và bạn được, với mỗi điểm, số tập chứa nó. Vậy
$$ \sum_{S} \lvert S \rvert = \sum_{p} r(p) , $$ {#eq:dbc-rows-columns}
trong đó $r(p)$ là số tập chứa $p$. Đây là @thm:double-counting cho quan hệ “nằm trong”. Bổ đề bắt tay ở D1 Chương 9 (@thm:handshake) là trường hợp các tập là các cạnh của một đồ thị: mỗi cạnh có hai điểm, và $r(v)$ là bậc của $v$.

Một bảng cũng có thể đếm các cặp số 1. Hai số 1 trong một hàng, ở các cột $p$ và $q$, nói rằng tập của hàng đó chứa cả $p$ lẫn $q$. Một hàng có $k$ số 1 chứa $\binom{k}{2}$ cặp như vậy. Một cặp cột $p, q$ chứa số cặp như vậy bằng số tập chứa cả hai điểm. Vậy
$$ \sum_{S} \binom{\lvert S \rvert}{2} = \sum_{\{p, q\}} \lambda(p, q) , $$ {#eq:dbc-pairs}
trong đó tổng ở vế phải chạy trên các cặp điểm khác nhau, và $\lambda(p, q)$ là số tập chứa cả $p$ lẫn $q$. Tập mà ta đếm hai lần là tập các bộ ba $(S, p, q)$ với $p \ne q$ đều thuộc $S$, trong đó thứ tự của $p$ và $q$ không quan trọng.

## Hệ tập đều

Các phép đếm trở thành phương trình khi hệ là đều. Trong mặt phẳng Fano của @fig:dbc-opening, mỗi đường có 3 điểm, mỗi điểm nằm trên 3 đường, và mỗi cặp điểm nằm trên 1 đường. Khi đó @eq:dbc-rows-columns nói $7 \cdot 3 = 7 \cdot 3$, chẳng có gì mới, và @eq:dbc-pairs nói $7 \binom{3}{2} = \binom{7}{2}$, tức là $21 = 21$. Hai phép đếm khớp nhau, như chúng phải thế. Điều thú vị nằm ở những hệ mà chúng không khớp, vì khi đó hệ không thể tồn tại.

::: proposition prop:dbc-design (Các phép đếm của một hệ đều)
Cho $m$ tập, mỗi tập $k$ điểm, nằm trong một tập gồm $n$ điểm, với $k \ge 2$. Giả sử mỗi điểm nằm trong đúng $r$ tập, và mỗi cặp điểm khác nhau nằm trong đúng $\lambda$ tập. Khi đó
$$ n r = m k , \qquad \lambda \binom{n}{2} = m \binom{k}{2} , \qquad \lambda (n - 1) = r (k - 1) . $$
:::

::: proof
Phương trình thứ nhất là @eq:dbc-rows-columns: mỗi hàng trong $m$ hàng có $k$ số 1, và mỗi cột trong $n$ cột có $r$ số 1. Phương trình thứ hai là @eq:dbc-pairs: mỗi hàng cho $\binom{k}{2}$ cặp, và mỗi cặp trong $\binom{n}{2}$ cặp điểm nằm trong $\lambda$ tập. Với phương trình thứ ba, cố định một điểm $p$, và đếm các cặp $(q, S)$ với $q \ne p$ và cả $p$ lẫn $q$ đều thuộc $S$. Mỗi điểm trong $n - 1$ điểm $q$ cho $\lambda$ tập. Mỗi tập trong $r$ tập $S$ chứa $p$ cho $k - 1$ điểm $q$.
:::

::: lean prop:dbc-design
:::

Vậy $r$ và $m$ được xác định bởi $n$, $k$ và $\lambda$, và cả hai phải là số nguyên. Phép thử này loại bỏ nhiều hệ cùng một lúc.

::: example ex:dbc-committees (Các ủy ban không thể tồn tại)
Mười người muốn lập các ủy ban bốn người, sao cho hai người bất kỳ ngồi cùng nhau trong đúng một ủy ban. Theo @prop:dbc-design với $n = 10$, $k = 4$ và $\lambda = 1$, mỗi người ngồi trong $r = 9/3 = 3$ ủy ban. Khi đó số ủy ban là $m = nr/k = 30/4$, không phải là một số nguyên. Vậy không có các ủy ban như vậy. Phương trình thứ hai nói cùng điều đó: $m \binom{4}{2} = 6m$ sẽ phải bằng $\binom{10}{2} = 45$.
:::

Phép thử là cần, nhưng không đủ. Lấy $n = 43$ điểm, các tập gồm $k = 7$ điểm và $\lambda = 1$. Các phép đếm cho $r = 42/6 = 7$ và $m = 43 \cdot 7/7 = 43$, đều là số nguyên. Thế nhưng không có hệ nào như vậy: điều này suy ra từ một định lý năm 1949 của R. H. Bruck và H. J. Ryser, định lý cần nhiều hơn phép đếm. Những trường hợp mà các phép đếm khớp và một hệ tồn tại là chủ đề của lý thuyết thiết kế.

::: example ex:dbc-grid (Lưới theo môđun 3)
Lấy chín điểm $(x, y)$ với $x$ và $y$ thuộc $\{0, 1, 2\}$. Một đường là tập các điểm với $ax + by \equiv c \pmod 3$, với $(a, b) \ne (0, 0)$. Có bốn hướng: ba hàng, ba cột, và hai họ ba đường chéo, nên có 12 đường, mỗi đường 3 điểm. Hai điểm khác nhau nằm trên đúng một đường, vì hiệu của hai điểm xác định hướng. Các phép đếm của @prop:dbc-design là $9r = 12 \cdot 3$, nên $r = 4$, và $\binom{9}{2} = 36 = 12 \binom{3}{2}$. Ở đây các phép đếm khớp, và hệ tồn tại.
:::

## Phép đếm như một chương trình

Chương trình examples/D11/doublecount dựng ma trận liên thuộc của một hệ tập và đếm cả hai vế của @eq:dbc-pairs. Các điểm là $0, 1, \dots, n - 1$, và `m[r][p]` là phần tử của bảng. Vòng lặp thứ nhất đếm theo các tập, vòng lặp thứ hai theo các cặp điểm. Tích `m[r][p] * m[r][q]` bằng 1 đúng khi tập $r$ chứa cả hai điểm.

```go file=examples/D11/doublecount/doublecount.go region=pairs
for _, s := range sets {
    k := len(s)
    bySets += k * (k - 1) / 2
}
least, most = len(sets), 0
for p := 0; p < n; p++ {
    for q := p + 1; q < n; q++ {
        both := 0
        for r := range sets {
            both += m[r][p] * m[r][q]
        }
        byPairs += both
        least, most = min(least, both), max(most, both)
    }
}
```

Chương trình cũng giữ giá trị nhỏ nhất và lớn nhất của $\lambda(p, q)$. Với mặt phẳng Fano, các phép thử tìm ra 21 và 21, với mọi $\lambda$ bằng 1. Với 12 đường của @ex:dbc-grid, chúng tìm ra 36 và 36, lại với mọi $\lambda$ bằng 1, và mỗi điểm nằm trên 4 đường. Trên 500 hệ tập ngẫu nhiên, hai phép đếm luôn khớp nhau, như @eq:dbc-pairs nói chúng phải thế.

Vòng lặp thứ hai mất khoảng $n^2 m / 2$ bước, và vòng lặp thứ nhất mất $m$ bước. Đây là một mẫu thường gặp. Một vế của phép đếm hai cách dễ tính và vế kia dễ chặn, và một chứng minh cần cả hai.

::: check chk:dbc-twice
1. Mỗi người trong 30 học sinh thuộc đúng 4 câu lạc bộ, và mỗi câu lạc bộ có 8 thành viên. Có bao nhiêu câu lạc bộ? Mỗi câu lạc bộ có thể có 7 thành viên thay vào đó không?
2. Với $n = 7$, $k = 3$ và $\lambda = 1$, tính $r$ và $m$ theo @prop:dbc-design, và so sánh chúng với mặt phẳng Fano.
3. Liệt kê hai đường của @ex:dbc-grid đi qua điểm $(0, 0)$ mà không phải là hàng hay cột của điểm đó. Tổng cộng có bao nhiêu đường đi qua $(0, 0)$?
:::
