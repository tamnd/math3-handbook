---
title: "Đồ thị giãn nở hai phía"
source: content/D5-coding-theory/12-expander-codes/03-expc-expanders.md
source_hash: "0df26c66"
translator: agent
reviewed_by: ""
---

Với một tập $S$ các vị trí, gọi $N(S)$ là tập các phép kiểm tra được nối với ít nhất một vị trí của $S$. Nếu mọi vị trí đều có bậc $c$ thì $|N(S)| \le c|S|$. Ta muốn những đồ thị đạt gần cận này với mọi tập nhỏ.

::: definition def:expc-expander (Đồ thị giãn nở hai phía)
Cho $c \ge 1$, $0 < \gamma \le 1$ và $0 < \alpha < 1$. Một đồ thị hai phía với $n$ vị trí, mỗi vị trí có bậc $c$, là một **đồ thị giãn nở hai phía** $(c, \gamma, \alpha)$ nếu
$$ |N(S)| > \alpha c |S| \quad \text{với mọi tập khác rỗng } S \text{ gồm nhiều nhất } \gamma n \text{ vị trí.} $$ {#eq:expc-expansion}
:::

::: lean def:expc-expander
:::

Điều này đúng với một vị trí đơn lẻ, vì $|N(S)| = c$. Khi $\gamma n < 1$, điều kiện là rỗng. Nó không thể đúng với các tập lớn, vì $|N(S)| \le m$. Nếu $\alpha$ gần 1 thì hầu như không có hai cạnh nào đi ra từ một tập nhỏ gặp nhau.

## Láng giềng duy nhất

::: definition def:expc-unique-neighbour (Láng giềng duy nhất)
Cho $S$ là một tập các vị trí. Một **láng giềng duy nhất** của $S$ là một phép kiểm tra được nối với đúng một vị trí của $S$.
:::

::: lean def:expc-unique-neighbour
:::

::: theorem thm:expc-unique (Độ giãn nở cho láng giềng duy nhất)
Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ với $\alpha \ge 1/2$. Khi đó mọi tập khác rỗng $S$ gồm nhiều nhất $\gamma n$ vị trí có nhiều hơn $(2\alpha - 1)c|S|$ láng giềng duy nhất. Nói riêng, nó có ít nhất một láng giềng duy nhất.
:::

::: proof
Gọi $u$ là số láng giềng duy nhất của $S$ (@fig:expc-expansion vẽ một tập với $u = 6$). Mỗi phép kiểm tra trong $|N(S)| - u$ phép kiểm tra còn lại của $N(S)$ có ít nhất hai cạnh tới $S$. Có $c|S|$ cạnh tại $S$, nên
$$ c|S| \ge u + 2(|N(S)| - u) = 2|N(S)| - u . $$
Vậy $u \ge 2|N(S)| - c|S| > (2\alpha - 1)c|S|$ theo @eq:expc-expansion. Với $\alpha \ge 1/2$, vế phải ít nhất là 0, nên $u > 0$.
:::

::: lean thm:expc-unique
:::

::: figure fig:expc-expansion {fig=d5-expc-expansion width=0.72}
Bốn vị trí bậc 3 (tô đậm) và chín láng giềng của chúng trong số các phép kiểm tra. Sáu láng giềng là duy nhất (vòng tròn kép) và ba láng giềng có hai cạnh. Chứng minh đếm 12 cạnh: $6 + 2 \cdot 3 = 12$.
:::

::: example ex:expc-lines (Một đồ thị từ các điểm và các đường thẳng)
Các vị trí là 169 điểm $(x, y)$ của mặt phẳng $\mathbb{F}_{13}^2$. Các phép kiểm tra là 143 đường thẳng $y + ix = b$ với $0 \le i \le 10$ và $b \in \mathbb{F}_{13}$. Nối mỗi điểm với các đường thẳng chứa nó. Với mỗi $i$, mỗi điểm nằm trên đúng một đường thẳng, nên $c = 11$, và mỗi đường thẳng có 13 điểm.

Hai điểm nằm trên nhiều nhất một đường thẳng chung. Ta thêm lần lượt từng điểm của một tập $S$. Điểm thứ $r$ mang lại ít nhất $11 - (r - 1)$ đường thẳng mới, nên với $s = |S|$
$$ |N(S)| \ge 11s - \frac{s(s - 1)}{2} . $$
Số này lớn hơn $\frac{3}{4} \cdot 11s$ khi và chỉ khi $s - 1 < 11/2$, tức là với $s \le 6$. Vậy đồ thị là một đồ thị giãn nở hai phía $(11, 6/169, 3/4)$. Một chương trình tìm được rằng 143 phép kiểm tra có hạng 133, nên mã có số chiều 36.
:::

## Tìm các tập có ít láng giềng

Độ hao hụt của một tập $S$ là $c|S| - |N(S)|$. Để tìm độ giãn nở chính xác, ta cần mọi tập kích thước $s$ có độ hao hụt lớn. Có $\binom{n}{s}$ tập, nhưng ta không cần duyệt hết. Theo @exr:expc-peel, một tập gồm $r \ge 2$ vị trí với độ hao hụt $\ell$ có một vị trí mà khi bỏ nó đi, độ hao hụt còn lại ít nhất là $\ell - \lfloor 2\ell/r \rfloor$. Vì vậy ta có thể dựng các tập bằng cách thêm từng vị trí một.

::: algorithm alg:expc-expansion (Mọi tập có độ hao hụt lớn)
1. đầu vào: một đồ thị có mọi vị trí bậc $c$, một kích thước $s \ge 1$ và một độ hao hụt $\ell_s \ge 0$
2. với $r = s, \dots, 2$: $\ell_{r-1} = \ell_r - \lfloor 2\ell_r/r \rfloor$
3. danh sách gồm mọi tập $\{i\}$ nếu $\ell_1 \le 0$, và là rỗng nếu $\ell_1 > 0$
4. với $r = 2, \dots, s$: thay danh sách bằng mọi tập $S \cup \{i\}$ với $S$ trong danh sách, $i \notin S$ và độ hao hụt ít nhất là $\ell_r$
5. đầu ra: danh sách
:::

Trong chương trình, `shared[i]` là số phép kiểm tra của $i$ nằm trong $N(S)$, và `need[r]` là $\ell_r$.

```go file=examples/D5/expander/expander.go region=search
for r := 2; r <= s; r++ {
    var larger [][]int
    seen := map[string]bool{}
    for _, set := range sets {
        near := neighbours(g, set)
        shared := make([]int, len(g.Left)) // how many checks of i are in near
        for j := range near {
            for _, i := range g.Right[j] {
                shared[i]++
            }
        }
        for i := range g.Left {
            if c*(r-1)-len(near)+shared[i] < need[r] || slices.Contains(set, i) {
                continue
            }
            t := append(slices.Clone(set), i)
            slices.Sort(t)
            if k := key(t); !seen[k] {
                seen[k] = true
                larger = append(larger, t)
            }
        }
    }
    sets = larger
}
```

Với $G_{1000}$, phép tìm kiếm này cho các giá trị nhỏ nhất chính xác của $|N(S)|$ với $|S| = 1, \dots, 6$. Đó là $5, 7, 10, 13, 16$ và $19$. Giá trị 7 đến từ một cặp vị trí duy nhất có ba phép kiểm tra chung. Với cặp này, tỉ số $|N(S)|/(5|S|)$ bằng $0.7$, nên $G_{1000}$ không phải là đồ thị giãn nở với $\alpha = 3/4$ và $\gamma n \ge 2$. Với các tập lớn hơn, phép tìm kiếm mất quá nhiều thời gian. Khi đó một phép tìm kiếm tham lam cho các tập có ít láng giềng, và do đó chỉ cho các cận trên của tỉ số nhỏ nhất (@fig:expc-random).

::: figure fig:expc-random {fig=d5-expc-random width=0.9}
Các cận trên của tỉ số nhỏ nhất $|N(S)|/(c|S|)$ trong số các tập có cùng một kích thước, trong ba đồ thị $(c, 2c)$-chính quy ngẫu nhiên với $n = 1000$. Các tập đến từ một phép tìm kiếm tham lam với cả 1000 điểm xuất phát. Với $c = 5$ và $|S| \le 6$, các giá trị là chính xác.
:::

## Đồ thị ngẫu nhiên là đồ thị giãn nở

Các tập nhỏ có thể gặp vận rủi, như cặp vị trí trong $G_{1000}$ cho thấy. Với $n$ lớn và $c \ge 5$, điều này xảy ra với xác suất nhỏ, ngay cả với $\alpha = 3/4$.

::: theorem thm:expc-random (Đồ thị ngẫu nhiên là đồ thị giãn nở) {lean="none: chứng minh cần cận hợp trên mọi tập vị trí trong một đồ thị hai phía ngẫu nhiên, cùng với các giới hạn; chứng minh dài"}
Cho $c \ge 2$, $\beta > 0$ và $0 < \alpha < 1 - 1/c$. Tồn tại $\gamma \in (0, 1]$ có tính chất sau. Cho $m = \lceil \beta n \rceil$, và nối mỗi vị trí trong $n$ vị trí với $c$ phép kiểm tra khác nhau trong số $m$ phép kiểm tra, một cách đều và độc lập. Khi $n \to \infty$, xác suất để đồ thị này là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ dần tới 1.
:::

::: proof
Đặt $\delta = (1 - \alpha)c - 1$, nên $\delta > 0$. Cho $n$ đủ lớn để $m \ge c$. Ta sẽ chọn $\gamma$ sau, với $\alpha c \gamma \le \beta$.

*Một kích thước.* Cho $1 \le s \le \gamma n$ và $t = \lfloor \alpha c s \rfloor$, nên $t \le \beta n \le m$. Gọi $p_s$ là xác suất để một tập $S$ nào đó có kích thước $s$ thỏa $|N(S)| \le \alpha c s$. Khi đó $N(S)$ nằm trong một tập $T$ gồm $t$ phép kiểm tra. Với $t < c$, điều này không thể xảy ra. Với $t \ge c$, cố định $S$ và $T$. Xác suất để một vị trí có mọi phép kiểm tra của nó nằm trong $T$ là $\binom{t}{c}/\binom{m}{c} \le (t/m)^c$. Vậy xác suất để cả $s$ vị trí đều như vậy nhiều nhất là $(t/m)^{cs}$. Xác suất để điều này xảy ra với một cặp $(S, T)$ nào đó không vượt quá kỳ vọng của số các cặp như vậy (@eq:dp-count-mean), nên
$$ p_s \le \binom{n}{s} \binom{m}{t} \Bigl( \frac{t}{m} \Bigr)^{cs} . $$ {#eq:expc-union}
Vì $b^b/b! \le e^b$ nên $\binom{a}{b} \le (ea/b)^b$. Khi đó vế phải nhiều nhất là
$$ \Bigl( \frac{en}{s} \Bigr)^{s} e^{t} \Bigl( \frac{t}{m} \Bigr)^{cs - t} . $$
Ở đây $t \le \alpha c s$, nên $cs - t \ge (1 - \alpha)cs$. Ngoài ra $t/m \le \alpha c s/(\beta n) \le 1$. Vậy
$$ p_s \le \Bigl[ K \Bigl( \frac{s}{n} \Bigr)^{\delta} \Bigr]^{s} , \qquad K = e^{1 + \alpha c} \Bigl( \frac{\alpha c}{\beta} \Bigr)^{(1 - \alpha)c} . $$ {#eq:expc-term}

*Mọi kích thước.* Chọn $\gamma$ đủ nhỏ để có thêm $K \gamma^{\delta} \le 1/2$. Với $s \le \sqrt{n}$, biểu thức trong ngoặc vuông nhiều nhất là $\varepsilon_n = K n^{-\delta/2}$. Khi $\varepsilon_n \le 1/2$, tổng của các $p_s$ này nhiều nhất là $\varepsilon_n + \varepsilon_n^2 + \dots \le 2\varepsilon_n$. Với $\sqrt{n} < s \le \gamma n$ ta có $p_s \le 2^{-s}$, và tổng của các $p_s$ này nhiều nhất là $2 \cdot 2^{-\sqrt{n}}$. Cả hai cận đều dần tới 0.
:::

Điều kiện $\alpha < 1 - 1/c$ là cần thiết, ít nhất là với các đồ thị chính quy (@exr:expc-cycles). Vì vậy $\alpha \ge 3/4$ đòi hỏi $c \ge 5$, và $\alpha \ge 1/2$ đòi hỏi $c \ge 3$. Số $\gamma$ trong chứng minh là nhỏ. Với $\beta = 1/2$ và $\alpha = 3/4$, nó vào khoảng $2.4 \cdot 10^{-5}$ khi $c = 10$ và $2.2 \cdot 10^{-4}$ khi $c = 20$.

Định lý không cho một đồ thị cụ thể nào, và không có phép thử nhanh nào cho tính chất @eq:expc-expansion đi kèm với nó. Người ta biết những đồ thị tường minh. Phát biểu tiếp theo là một định lý của M. Capalbo, O. Reingold, S. Vadhan và A. Wigderson, mà ta không chứng minh.

::: proposition prop:expc-capalbo (Đồ thị giãn nở tường minh, chỉ phát biểu) {lean="none: Mathlib không có phép dựng của Capalbo, Reingold, Vadhan và Wigderson; sách không chứng minh kết quả này"}
Cho $0 < \varepsilon < 1$ và $0 < \beta \le 1$. Tồn tại $c$ và $\gamma > 0$ cùng một thuật toán có tính chất sau. Với vô hạn giá trị $n$, thuật toán dựng một đồ thị giãn nở hai phía $(c, \gamma, 1 - \varepsilon)$ có $n$ vị trí và nhiều nhất $\beta n$ phép kiểm tra. Thời gian chạy của nó là đa thức theo $n$.
:::

Điều này suy ra từ [@capalbo2002, Theorem 7.1], với tỉ số $n/m$ là hằng số và $\varepsilon$ là hằng số. Các đồ thị có $\alpha$ gần 1 được gọi là đồ thị giãn nở không hao hụt.

::: check chk:expc-expanders
1. Trong @ex:expc-lines, cho $S$ có 3 điểm. Cận của ví dụ và @thm:expc-unique, vốn cần $\alpha \ge 1/2$, nói gì về số láng giềng duy nhất?
2. Một đồ thị có $c = 3$, và hai vị trí có cùng ba phép kiểm tra. Với những $\alpha$ nào thì nó có thể là một đồ thị giãn nở hai phía $(3, \gamma, \alpha)$ với $\gamma n \ge 2$?
3. Với những $c$ nào thì @thm:expc-random, vốn cần $\alpha < 1 - 1/c$, cho các đồ thị giãn nở với $\alpha = 0.9$?
:::
