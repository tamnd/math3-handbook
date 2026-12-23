---
title: Bổ đề
source: content/D4-probabilistic-method/06-dependent-random-choice/02-drch-lemma.md
source_hash: "c770af3b"
translator: agent
reviewed_by: ""
---

Lân cận chung $A$ của vài đỉnh ngẫu nhiên vẫn có thể chứa một số tập $r$ đỉnh có ít đỉnh kề chung. Ta đếm chúng, và bỏ một đỉnh khỏi mỗi tập. Bổ đề dưới đây đúng cho mọi đồ thị, hai phía hay không. Đó là dạng cơ bản của phương pháp, như trong bài tổng quan của Fox và Sudakov [@foxsudakov2011, Lemma 2.1].

::: theorem thm:drch-lemma (Lựa chọn ngẫu nhiên phụ thuộc)
Cho $a, m, n, r, t$ là các số nguyên dương, và $G$ là một đồ thị có $n$ đỉnh và bậc trung bình $d$. Giả sử
$$ \frac{d^t}{n^{t-1}} - \binom{n}{r} \left( \frac{m}{n} \right)^t \ge a . $$ {#eq:drch-condition}
Khi đó $G$ có một tập $U$ gồm ít nhất $a$ đỉnh sao cho mỗi $r$ đỉnh của $U$ có ít nhất $m$ đỉnh kề chung.
:::

::: proof
Chọn $t$ đỉnh $v_1, \dots, v_t$ của $G$, mỗi đỉnh chọn ngẫu nhiên đều, độc lập và có lặp lại. Đặt $T = (v_1, \dots, v_t)$ và $A = N(T)$. Như trong @eq:drch-mean-a, một đỉnh $v$ nằm trong $A$ với xác suất $(d(v)/n)^t$. Hàm $\varphi(z) = \max(z, 0)^t$ lồi trên $\mathbb{R}$. Gọi $W$ là một đỉnh ngẫu nhiên đều, để $\mathbb{E}[d(W)] = d$. Theo tính tuyến tính của kỳ vọng và bất đẳng thức Jensen (@thm:jensen),
$$ \mathbb{E} \lvert A \rvert = \sum_{v} \left( \frac{d(v)}{n} \right)^t = n \, \mathbb{E} \left[ \varphi \left( \frac{d(W)}{n} \right) \right] \ge n \left( \frac{d}{n} \right)^t = \frac{d^t}{n^{t-1}} . $$
Gọi một tập $S$ gồm $r$ đỉnh là *xấu* nếu $\lvert N(S) \rvert < m$, và gọi $Z$ là số tập xấu $S \subseteq A$. Theo @eq:drch-subset, một tập xấu nằm trong $A$ với xác suất $(\lvert N(S) \rvert / n)^t \le (m/n)^t$. Có không quá $\binom{n}{r}$ tập xấu, nên $\mathbb{E}[Z] \le \binom{n}{r} (m/n)^t$. Cùng với @eq:drch-condition,
$$ \mathbb{E} \bigl[ \lvert A \rvert - Z \bigr] \ge \frac{d^t}{n^{t-1}} - \binom{n}{r} \left( \frac{m}{n} \right)^t \ge a . $$
Một biến ngẫu nhiên nhận một giá trị không nhỏ hơn trung bình của nó với xác suất dương. Vậy ta có thể cố định một cách chọn $T$ với $\lvert A \rvert - Z \ge a$.

Bỏ một đỉnh khỏi mỗi tập xấu nằm trong $A$, và gọi $U$ là tập còn lại. Có không quá $Z$ đỉnh bị bỏ, nên $\lvert U \rvert \ge \lvert A \rvert - Z \ge a$. Mỗi tập xấu nằm trong $A$ đã mất một đỉnh, nên không có $r$ đỉnh nào của $U$ tạo thành một tập xấu. Vậy mỗi $r$ đỉnh của $U$ có ít nhất $m$ đỉnh kề chung.
:::

::: lean thm:drch-lemma
:::

Số $\lvert A \rvert - Z$ là một số nguyên. Vậy chứng minh cho một tập $U$ có cỡ ít nhất bằng vế trái của @eq:drch-condition làm tròn lên, và cỡ này có thể là $a + 1$.

::: pitfall pit:drch-small-u (Một tập có ít hơn $r$ đỉnh)
Nếu $\lvert U \rvert < r$ thì $U$ không có tập $r$ đỉnh nào, và kết luận của @thm:drch-lemma đúng một cách hiển nhiên. Phép nhúng ở @sec:drch-embedding cần $\lvert U \rvert \ge r$. Vì vậy mọi ứng dụng dưới đây đều lấy $a \ge r$.
:::

@fig:drch-bad-sets minh họa bước của chứng minh dùng @eq:drch-subset: một cặp có ít đỉnh kề chung hầu như không bao giờ nằm trong $A$.

::: figure fig:drch-bad-sets {fig=d4-drch-bad-sets width=1}
Hai cặp $S = \{u, v\}$ phía trên một tập 12 đỉnh, các đỉnh kề chung tô màu nhấn. Với $t = 2$ đỉnh ngẫu nhiên của hàng, $S$ nằm trong lân cận chung của chúng với xác suất $(\lvert N(S) \rvert / 12)^2$. (a) $\lvert N(S) \rvert = 6$, nên xác suất là $1/4$. (b) $\lvert N(S) \rvert = 2$, nên xác suất là $1/36$.
:::

## Cách chọn $t$

Số hạng thứ nhất của @eq:drch-condition là $n (d/n)^t$, và nó giảm chậm theo $t$ khi $d$ là một phần cố định của $n$. Số hạng thứ hai giảm như $(m/n)^t$, nhanh hơn nhiều khi $m$ nhỏ. Vậy $t$ nhỏ thì còn quá nhiều tập xấu, và $t$ lớn thì còn quá ít đỉnh. @fig:drch-lemma vẽ hai số hạng cho một đồ thị.

::: figure fig:drch-lemma {fig=d4-drch-lemma width=1}
Hai số hạng của @eq:drch-condition với $n = 1000$, $d = 300$, $r = 2$ và $m = 20$, theo $t$, trên thang lôgarit. Hiệu âm khi $t = 1$ và $t = 2$. Hiệu lớn nhất tại $t = 3$, khi nó bằng $27 - 3.996 = 23.004$.
:::

::: example ex:drch-million (Một đồ thị có một triệu đỉnh)
Cho $n = 10^6$, $d = 10^5$, $r = 3$ và $m = 100$. Với $t = 3$, số hạng thứ nhất là $1000$, và số hạng thứ hai là $\binom{10^6}{3} 10^{-12} \approx 166\,666$. Với $t = 4$, hai số hạng là
$$ \frac{10^{20}}{10^{18}} = 100 \qquad \text{và} \qquad \binom{10^6}{3} 10^{-16} \approx 16.67 , $$
và hiệu bằng $83.33$. Với $t = 5$, hiệu bằng $10 - 0.0017 = 9.998$. Vậy $t = 4$ là tốt nhất, và @thm:drch-lemma với $a = 83$ cho một tập ít nhất 83 đỉnh trong đó mỗi 3 đỉnh có ít nhất 100 đỉnh kề chung. Chứng minh cho 84.
:::

Với đồ thị hai phía, ta có thể làm tốt hơn bổ đề như đã phát biểu. Cho $G$ có hai phần $X$ và $Y$, mỗi phần $n$ đỉnh, và $e$ cạnh. Chọn $T$ trong $Y$, và chỉ đếm các $r$-tập xấu trong $X$. Chứng minh vẫn như cũ, với @eq:drch-mean-bound thay cho bước dùng Jensen, và nó chỉ cần
$$ n \left( \frac{e}{n^2} \right)^t - \binom{n}{r} \left( \frac{m}{n} \right)^t \ge a . $$ {#eq:drch-bipartite}
Khi đó $X$ chứa một tập $U$ gồm ít nhất $a$ đỉnh trong đó mỗi $r$ đỉnh có ít nhất $m$ đỉnh kề chung trong $Y$.

## Phương pháp như một chương trình

Chứng minh là một thuật toán với hai bước ngẫu nhiên và một bước sửa.

::: algorithm alg:drch-choose (Lựa chọn ngẫu nhiên phụ thuộc)
1. chọn ngẫu nhiên đều $t$ đỉnh của tập nguồn, có lặp lại, và gọi $A$ là lân cận chung của chúng
2. với mỗi $r$-tập con $S$ của $A$ theo thứ tự từ điển: nếu chưa đỉnh nào của $S$ bị bỏ và $\lvert N(S) \rvert < m$ thì bỏ đỉnh lớn nhất của $S$
3. trả về $T$, $A$ và tập $U$ gồm các đỉnh của $A$ không bị bỏ
:::

Tập nguồn là tập mà từ đó ta rút $T$: mọi đỉnh với @thm:drch-lemma, và phần $Y$ với @eq:drch-bipartite. Hàm `Choose` trong `examples/D4/dependent` làm theo các bước trên. Nó kiểm tra mỗi $r$-tập con của $A$, nên hợp với $r$ nhỏ và các tập $A$ có vài trăm đỉnh.

```go file=examples/D4/dependent/dependent.go region=choose
tset = make([]int, t)
for i := range tset {
    tset[i] = pool[rng.IntN(len(pool))]
}
a = g.CommonNeighbors(tset)
gone := make([]bool, len(a))
s := make([]int, r)
Subsets(len(a), r, func(pos []int) bool {
    for i, p := range pos {
        if gone[p] {
            return true
        }
        s[i] = a[p]
    }
    if len(g.CommonNeighbors(s)) < m {
        gone[pos[r-1]] = true
    }
    return true
})
for i, v := range a {
    if !gone[i] {
        u = append(u, v)
    }
}
```

Các phép kiểm thử dùng những đồ thị hai phía ngẫu nhiên có 100 đỉnh ở mỗi phần và mười hạt giống. Chúng kiểm tra rằng $A = N(T)$, rằng $U \subseteq A$, và rằng mỗi cặp của $U$ có ít nhất $m$ đỉnh kề chung. Một phép kiểm thử thứ hai kiểm tra rằng trung bình của $\lvert U \rvert$ trên 40 hạt giống ít nhất bằng @eq:drch-bipartite.

@fig:drch-sizes so sánh một phiên bản Python của `Choose` với @eq:drch-bipartite trên một dải mật độ. Trung bình của $\lvert U \rvert$ luôn nằm trên cận. Cận trừ đi $\binom{n}{2} (m/n)^t$, như thể mọi cặp đều xấu. Trong các đồ thị này có ít cặp xấu, nên bước xóa hầu như không bỏ gì.

::: figure fig:drch-sizes {fig=d4-drch-sizes width=1}
Các đồ thị hai phía ngẫu nhiên có $n = 200$ đỉnh ở mỗi phần và xác suất cạnh $p$, với $r = 2$, $m = 10$ và $t = 3$, là $t$ tốt nhất cho mọi $p$ ở đây. Đường cong là cận @eq:drch-bipartite với $e = p n^2$. Các chấm là trung bình của $\lvert U \rvert$ qua 20 lần chạy (hạt giống 1 đến 20), từ $6.85$ tại $p = 0.3$ đến $104$ tại $p = 0.8$.
:::

::: check chk:drch-lemma
1. Trong chứng minh, vì sao không có tập $r$ đỉnh nào của $U$ có ít hơn $m$ đỉnh kề chung?
2. Với $n = 1000$, $d = 300$, $r = 2$ và $m = 20$, @thm:drch-lemma và chứng minh của nó cho gì tại $t = 3$?
3. Vì sao $t$ lớn hơn không phải lúc nào cũng cho một tập lớn hơn?
:::
