---
title: Các tầng V_α
source: content/F3-set-theory/10-cumulative-hierarchy/01-cum-stages.md
source_hash: "110bd7ae"
translator: agent
reviewed_by: ""
---

Chương 1 đã dựng các tập hữu hạn di truyền theo các tầng $H_0 \subseteq H_1 \subseteq \dots$, mỗi tầng là tập lũy thừa của tầng trước. Bây giờ ta tiếp tục các tầng vượt qua $\omega$. Tại một số thứ tự giới hạn, ta lấy hợp của mọi tầng trước đó.

::: definition def:cum-stage (Tầng của phân cấp tích lũy)
Các **tầng** $V_\alpha$, mỗi tầng ứng với một số thứ tự $\alpha$, được định nghĩa bằng đệ quy siêu hạn:
$$
V_0 = \emptyset, \qquad V_{\alpha + 1} = \mathcal{P}(V_\alpha), \qquad V_\lambda = \bigcup_{\alpha < \lambda} V_\alpha \text{ với một số thứ tự giới hạn } \lambda .
$$ {#eq:cum-stages}
**Phân cấp tích lũy** là lớp $V = \bigcup_{\alpha} V_\alpha$ gồm các tập $x$ có $x \in V_\alpha$ với một số thứ tự $\alpha$ nào đó.
:::

::: lean def:cum-stage
:::

Phép đệ quy có ba trường hợp, như trong @prop:tfr-three-cases, và @thm:tfr-recursion cho đúng một dãy các tập thỏa @eq:cum-stages. Mỗi $V_\alpha$ là một tập, nhưng $V$ là một lớp: Mục 10.2 chỉ ra rằng nó chứa mỗi số thứ tự, nên nó không phải là một tập. Các tầng đầu tiên là
$$
V_1 = \{\emptyset\}, \qquad V_2 = \{\emptyset, \{\emptyset\}\}, \qquad V_3 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\} .
$$
@fig:cum-small-stages vẽ các phần tử của các tầng này thành cây.

::: figure fig:cum-small-stages {fig=f3-cum-small-stages width=0.9}
Các phần tử của $V_1$, $V_2$ và $V_3$ dưới dạng cây. Một tập là một nút, và các phần tử của nó treo bên dưới nó; tập rỗng là một nút đơn. Mỗi tầng chứa các cây của tầng trước nó, và các cây mới được tô màu.
:::

::: proposition prop:cum-stage-transitive (Các tầng là bắc cầu và lớn dần)
Với mọi số thứ tự $\alpha$ và $\beta$:

1. $V_\alpha$ là bắc cầu;
2. nếu $\beta \le \alpha$ thì $V_\beta \subseteq V_\alpha$;
3. nếu $\beta < \alpha$ thì $V_\beta \in V_\alpha$.
:::

::: proof
Ta chứng minh phần 1 và phần 2 cùng lúc bằng quy nạp theo $\alpha$ (@thm:tfr-induction). Với $\alpha = 0$ cả hai đều đúng, vì $V_0$ rỗng.

Cho $\alpha = \gamma + 1$. Cho $y \in x \in V_{\gamma + 1}$. Khi đó $x \subseteq V_\gamma$, nên $y \in V_\gamma$, và $y \subseteq V_\gamma$ vì $V_\gamma$ bắc cầu. Vậy $y \in \mathcal{P}(V_\gamma) = V_{\gamma + 1}$, và $V_{\gamma + 1}$ bắc cầu. Cùng lập luận đó chỉ ra rằng mỗi $y \in V_\gamma$ thuộc $V_{\gamma + 1}$, nên $V_\gamma \subseteq V_{\gamma + 1}$. Cùng với phần 2 cho $\gamma$, điều này cho $V_\beta \subseteq V_\alpha$ với mỗi $\beta \le \alpha$.

Cho $\alpha$ là một số thứ tự giới hạn. Một hợp các tập bắc cầu là bắc cầu, nên $V_\alpha$ bắc cầu. Mỗi $V_\beta$ với $\beta < \alpha$ là một trong các tập của hợp, nên $V_\beta \subseteq V_\alpha$.

Với phần 3, cho $\beta < \alpha$. Khi đó $V_\beta \in \mathcal{P}(V_\beta) = V_{\beta + 1}$, và $V_{\beta + 1} \subseteq V_\alpha$ theo phần 2.
:::

::: lean prop:cum-stage-transitive
:::

Các tầng đầu tiên là các tập $H_n$ của Chương 1: phép đệ quy là như nhau. Vậy $V_\omega = \bigcup_n H_n$ là tập $\mathrm{HF}$ các tập hữu hạn di truyền (@def:zfc-hereditarily-finite). @thm:zfc-ackermann mã hóa các tập này bằng các số tự nhiên: mã của $x$ là tổng các $2^{c(y)}$ trên các phần tử $y$ của $x$. Với cách mã hóa này, $V_n$ là tập các mã nhỏ hơn $|V_n|$.

::: proposition prop:cum-stage-sizes (Lực lượng của các tầng)
Đặt $t(0) = 0$ và $t(n + 1) = 2^{t(n)}$. Khi đó $|V_n| = t(n)$ với mỗi $n \in \omega$, và các phần tử của $V_n$ có các mã $0, 1, \dots, t(n) - 1$. Vậy $|V_n|$ là $0, 1, 2, 4, 16, 65536$ với $n \le 5$. Tầng $V_\omega$ đếm được, và $|V_{\omega + \alpha}| = \beth_\alpha$ với mỗi số thứ tự $\alpha$.
:::

::: proof
Một tập có $m$ phần tử có $2^m$ tập con, nên $|V_{n+1}| = 2^{|V_n|}$, và $|V_n| = t(n)$ bằng quy nạp. Với các mã, ta cũng dùng quy nạp. Các phần tử của $V_{n+1}$ là các tập con của $V_n$. Mã của chúng là các tổng của các lũy thừa phân biệt $2^c$ với $c < t(n)$, tức là các số nhỏ hơn $2^{t(n)} = t(n + 1)$. Tầng $V_\omega$ là một hợp đếm được các tập hữu hạn, và các mã Ackermann liệt kê các phần tử của nó thành các tập có mã $0, 1, 2, \dots$. Vậy $V_\omega$ đếm được, và chứng minh không dùng tiên đề chọn. Khi đó $|V_{\omega + 1}| = 2^{\aleph_0} = \beth_1$, và khẳng định cuối suy ra bằng quy nạp theo $\alpha$ với @def:crd-beth; @exr:cum-v-omega-countable yêu cầu các chi tiết.
:::

::: lean prop:cum-stage-sizes
:::

Lực lượng tăng như một tháp lũy thừa của $2$. @fig:cum-stage-sizes vẽ $\log_2 \log_2 |V_n|$, vì chính các lực lượng này cách nhau quá xa để vẽ trong một hình. Tầng $V_6$ có $2^{65536}$ phần tử, một số có 19729 chữ số thập phân.

::: figure fig:cum-stage-sizes {fig=f3-cum-stage-sizes width=0.7}
Lực lượng $|V_n|$ với $2 \le n \le 5$, vẽ dưới dạng $\log_2 \log_2 |V_n|$. Sau giá trị đầu $0$, các giá trị $1, 2, 4$ gấp đôi ở mỗi bước, nên trên thang đo này tháp $4, 16, 65536$ tăng gấp $2$ ở mỗi bước.
:::

Chứng minh của @prop:cum-stage-sizes cũng là một thuật toán. Nó liệt kê mã của các phần tử của $V_{n+1}$ từ mã của các phần tử của $V_n$: mỗi tập con của $V_n$ cho một mã.

::: algorithm alg:cum-stage (Các mã của tầng $V_n$)
1. đầu vào: một số $n \le 5$
2. $v \gets$ danh sách rỗng
3. lặp lại $n$ lần:
4. | $w \gets$ danh sách rỗng
5. | với mỗi tập con $s$ của danh sách $v$:
6. | | thêm $\sum_{m \in s} 2^m$ vào cuối $w$
7. | $v \gets w$, theo thứ tự tăng dần
8. xuất ra $v$
:::

Gói `examples/F3/hfset` chứa các mã Ackermann của Chương 1, và chương này thêm một tệp vào đó. Một tập con của $v$ là một mặt nạ bit trên các vị trí trong $v$.

```go file=examples/F3/hfset/cum.go region=stage
v := []uint64{} // V_0 is the empty set
for k := 0; k < n; k++ {
    next := make([]uint64, 0, 1<<len(v))
    for mask := uint64(0); mask < 1<<len(v); mask++ { // each subset of V_k
        var c uint64
        for i, m := range v {
            if mask>>i&1 == 1 {
                c |= 1 << m // the member with code m is in the subset: add 2^m
            }
        }
        next = append(next, c)
    }
    sort.Slice(next, func(i, j int) bool { return next[i] < next[j] })
    v = next // V_(k+1) = P(V_k)
}
```

Các phép kiểm thử kiểm tra rằng $V_n$ có các mã $0, 1, \dots, t(n) - 1$ với $n \le 5$, nên $|V_5| = 65536$. Với $n = 6$, các mã không vừa trong một từ máy.

::: check chk:cum-stages
1. $\{\{\{\emptyset\}\}\}$ có thuộc $V_3$ không? Có thuộc $V_4$ không? Mã Ackermann của nó là gì?
2. Những phần tử nào của $V_3$ không thuộc $V_2$?
3. Vì sao $V_\omega$ không phải là một phần tử của $V_\omega$?
:::
