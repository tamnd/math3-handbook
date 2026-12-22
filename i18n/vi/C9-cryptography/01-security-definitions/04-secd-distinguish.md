---
title: "Phân biệt hai phân phối"
source: content/C9-cryptography/01-security-definitions/04-secd-distinguish.md
source_hash: "b11bff10"
translator: agent
reviewed_by: ""
---

## Phân biệt hai phân phối {#sec:secd-distinguish}

Một cái máy phải làm ra các dãy đệm gồm các bit cân đối, nhưng mỗi bit của nó bằng 1 với xác suất $0.6$. Bạn nhận một băng gồm 100 bit, hoặc từ máy này hoặc từ một đồng xu cân đối. Bạn nói “máy” khi băng có từ 56 số 1 trở lên. Bạn đúng thường xuyên đến đâu, và có quy tắc nào tốt hơn không?

::: definition def:secd-distinguisher (Bộ phân biệt)
Cho $X$ và $Y$ là các biến ngẫu nhiên nhận giá trị trong một tập hữu hạn $S$. Một **bộ phân biệt** $\mathcal{D}$ là một thuật toán xác suất nhận một phần tử của $S$ và trả về một bit. Nó biết các phân phối của $X$ và $Y$, và nó thấy một giá trị của một trong hai biến. Các lựa chọn ngẫu nhiên của riêng nó độc lập với giá trị này. Lợi thế của nó là
$$ \mathrm{Adv}(\mathcal{D}) = \lvert \Pr[\mathcal{D}(X) = 1] - \Pr[\mathcal{D}(Y) = 1] \rvert . $$ {#eq:secd-distinguisher}
:::

Đây là dạng có hai thế giới. Theo @prop:secd-two-forms, ai dùng $\mathcal{D}$ để đoán thế giới thì có lợi thế bằng một nửa số này.

::: proposition prop:secd-tv-optimal (Bộ phân biệt tốt nhất)
Lợi thế lớn nhất của một bộ phân biệt giữa $X$ và $Y$ là khoảng cách biến phân toàn phần
$$ \Delta(X, Y) = \frac12 \sum_{x \in S} \lvert \Pr[X = x] - \Pr[Y = x] \rvert . $$ {#eq:secd-tv}
Nó đạt được với bộ phân biệt trả về 1 đúng trên tập $B = \{x : \Pr[X = x] > \Pr[Y = x]\}$.
:::

::: proof
Đặt $d(x) = \Pr[X = x] - \Pr[Y = x]$ và $r(x) = \Pr[\mathcal{D}(x) = 1]$. Các lựa chọn của $\mathcal{D}$ độc lập với đầu vào của nó, nên
$$ \Pr[\mathcal{D}(X) = 1] - \Pr[\mathcal{D}(Y) = 1] = \sum_{x \in S} r(x)\, d(x) . $$
Vì $0 \le r(x) \le 1$, tổng này không quá $\sum_{x \in B} d(x)$, và theo @prop:markov-tv-formula, số đó bằng $\Delta(X, Y)$. Nó ít nhất là tổng của các $d(x)$ âm. Mọi $d(x)$ có tổng 0, nên tổng đó là $-\Delta(X, Y)$. Điều này chặn mọi lợi thế bởi $\Delta(X, Y)$. Với $r = 1$ trên $B$ và $r = 0$ ở ngoài, chặn thứ nhất trở thành đẳng thức.
:::

::: algorithm alg:secd-distinguish (Bộ phân biệt tốt nhất của hai phân phối hữu hạn)
1. đầu vào: các xác suất $p(x)$ của $X$ và $q(x)$ của $Y$ với mọi $x \in S$
2. $B := \emptyset$ và $\delta := 0$
3. với mỗi $x \in S$:
4. $\quad$ nếu $p(x) > q(x)$, đưa $x$ vào $B$ và cộng $p(x) - q(x)$ vào $\delta$
5. trả về $B$ và $\delta$, trong đó bộ phân biệt trả lời 1 trên $B$ và lợi thế của nó là $\delta = \Delta(X, Y)$
:::

```go file=examples/C9/games/games.go region=distinguish
// Best returns the set where the law p is larger than the law q, and
// the advantage p(set) - q(set) of the adversary that says 1 on it.
func Best(p, q []float64) (set []bool, advantage float64) {
    set = make([]bool, len(p))
    for x := range p {
        if p[x] > q[x] {
            set[x] = true
            advantage += p[x] - q[x]
        }
    }
    return set, advantage
}
```

::: example ex:secd-biased (Dãy đệm lệch)
Cho $X$ là $n$ bit độc lập với $\Pr[1] = 0.6$, và cho $Y$ là $n$ bit cân đối. Một xâu có $j$ số 1 có các xác suất $0.6^j\, 0.4^{n - j}$ và $2^{-n}$. Vậy $B$ chỉ phụ thuộc vào $j$: nó chứa các xâu có nhiều số 1. Với $n = 10$, nó là tập các xâu có từ 6 số 1 trở lên, như trong @fig:secd-tv. Với $n = 100$, nó bắt đầu từ 56 số 1, nên quy tắc của bạn là tốt nhất. Các khoảng cách là $0.1$ với một bit, $0.256150$ với 10 bit và $0.685472$ với 100 bit. Nếu hai nguồn có khả năng như nhau, 100 bit cho bạn đoán đúng với xác suất $1/2 + 0.685472/2 = 0.842736$.

Hãy dùng các bit lệch làm dãy đệm cho một bit. Bản mã của 0 bằng 1 với xác suất $0.6$, và bản mã của 1 bằng 1 với xác suất $0.4$. Hiệu là $0.2$ và lợi thế trong trò chơi một thông điệp là $0.1$.
:::

::: figure fig:secd-tv {fig=c9-secd-tv width=0.86}
Số các số 1 trong 10 bit, với phân phối $P$ cho $\Pr[1] = 0.6$ và $U$ cho các bit cân đối. Bộ phân biệt tốt nhất nói 1 ở phía tô màu, từ 6 số 1 trở lên, nơi phân phối lệch lớn hơn. Lợi thế $0.256150$ của nó là tổng các hiệu ở đó.
:::

::: proposition prop:secd-tv-map (Một ánh xạ không bao giờ làm tăng khoảng cách)
Cho $f$ là một ánh xạ từ $S$ đến một tập hữu hạn $T$, có thể dùng các lựa chọn ngẫu nhiên độc lập với $X$ và $Y$. Khi đó $\Delta(f(X), f(Y)) \le \Delta(X, Y)$.
:::

Lý do rất ngắn: ai phân biệt được $f(X)$ với $f(Y)$ thì cũng phân biệt được $X$ với $Y$, bằng cách áp dụng $f$ trước. Chứng minh là @exr:secd-tv-map. Vậy không phép tính nào về sau có thể thêm gì vào những điều mà một mẫu cho thấy.

Trong @fig:secd-biased, khoảng cách của dãy đệm lệch tăng theo độ dài. Một khoảng cách như vậy có thể tăng nhanh đến đâu? Hãy thay từng bit một, và xem các phân phối ở giữa.

::: figure fig:secd-biased {fig=c9-secd-biased width=0.86}
Khoảng cách từ dãy đệm lệch đến phân phối đều theo số bit $n$. Nó vượt $1/2$ ở 45 bit và bằng $0.685472$ ở 100 bit. Đường dốc đứt nét là chặn $0.1\,n$ từ @eq:secd-product.
:::

::: theorem thm:secd-hybrid (Lập luận lai)
Cho $H_0, H_1, \ldots, H_k$ với $k \ge 1$ là các biến ngẫu nhiên nhận giá trị trong $S$, và cho $\mathcal{D}$ là một bộ phân biệt. Đặt $\delta_i = \Pr[\mathcal{D}(H_i) = 1] - \Pr[\mathcal{D}(H_{i-1}) = 1]$ và $\delta = \Pr[\mathcal{D}(H_k) = 1] - \Pr[\mathcal{D}(H_0) = 1]$.

1. Có một $i$ với $1 \le i \le k$ và $\lvert \delta_i \rvert \ge \lvert \delta \rvert / k$.
2. Nếu $I$ phân phối đều trên $\{1, \ldots, k\}$ và độc lập với mọi thứ khác, thì $\Pr[\mathcal{D}(H_I) = 1] - \Pr[\mathcal{D}(H_{I-1}) = 1] = \delta / k$.
:::

::: proof
Tổng $\delta_1 + \cdots + \delta_k$ thu gọn thành $\delta$. Vậy $\lvert \delta \rvert \le \sum_i \lvert \delta_i \rvert$, và nếu mỗi $\lvert \delta_i \rvert$ đều nhỏ hơn $\lvert \delta \rvert / k$ thì tổng sẽ nhỏ hơn $\lvert \delta \rvert$. Điều này chứng minh 1. Theo công thức xác suất toàn phần, vế trái của 2 là $\frac1k \sum_i \delta_i = \delta/k$.
:::

Các $H_i$ được gọi là các biến lai, và một chứng minh dùng chúng là một **lập luận lai**. Phần 1 không nói bước nào có lợi cho $\mathcal{D}$. Phần 2 không cần biết điều đó, và kết quả tiếp theo dùng nó.

::: corollary cor:secd-many-samples (Nhiều mẫu)
Cho $X$ và $Y$ là các biến ngẫu nhiên mà một thuật toán lấy mẫu được. Cho $\mathcal{D}$ là một bộ phân biệt giữa $k$ bản sao độc lập của $X$ và $k$ bản sao độc lập của $Y$. Khi đó có một bộ phân biệt $\mathcal{B}$ giữa $X$ và $Y$ với $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{D})/k$. Nó chạy $\mathcal{D}$ một lần và lấy $k - 1$ mẫu. Nói riêng
$$ \Delta\bigl((X_1, \ldots, X_k), (Y_1, \ldots, Y_k)\bigr) \le k\, \Delta(X, Y) . $$ {#eq:secd-product}
:::

::: proof
Cho $H_i = (X_1, \ldots, X_i, Y_{i+1}, \ldots, Y_k)$ với các thành phần độc lập. Khi đó $H_k$ chỉ chứa các bản sao của $X$ và $H_0$ chỉ chứa các bản sao của $Y$. Với đầu vào $z$, $\mathcal{B}$ chọn $I$ đều từ $\{1, \ldots, k\}$ và trả về $\mathcal{D}(X_1, \ldots, X_{I-1}, z, Y_{I+1}, \ldots, Y_k)$, trong đó nó tự lấy mẫu các thành phần khác. Nếu $z$ là một bản sao của $X$, đầu vào của $\mathcal{D}$ có phân phối của $H_I$. Nếu $z$ là một bản sao của $Y$, nó có phân phối của $H_{I-1}$. Phần 2 của @thm:secd-hybrid cho $\mathrm{Adv}(\mathcal{B}) = \lvert \delta \rvert / k = \mathrm{Adv}(\mathcal{D})/k$. Với $\mathcal{D}$ tốt nhất, @prop:secd-tv-optimal biến điều này thành @eq:secd-product.
:::

::: example ex:secd-hybrid (Ba bước)
Lấy $k = 3$ với một bit lệch $X$ và một bit cân đối $Y$, và cho $\mathcal{D}$ nói 1 khi có từ hai số 1 trở lên. Các xác suất của câu trả lời 1 trên $H_0, \ldots, H_3$ là $0.5$, $0.55$, $0.6$ và $0.648$, như trong @fig:secd-hybrid. Các bước là $0.05$, $0.05$ và $0.048$, và tổng của chúng là $0.148$. Vậy $\mathcal{B}$ có lợi thế $0.148/3$, khoảng $0.0493$. Bộ phân biệt tốt nhất cho một bit có $0.1$.
:::

::: figure fig:secd-hybrid {fig=c9-secd-hybrid width=0.95}
Chuỗi các biến lai cho ba bit. Trong $H_i$, $i$ bit đầu lệch và các bit còn lại cân đối. Số dưới mỗi biến lai là xác suất để $\mathcal{D}$ nói 1, và mỗi mũi tên mang hiệu của hai đầu của nó.
:::

::: pitfall pit:secd-hybrid-sampling (Các biến lai phải dễ lấy mẫu)
$\mathcal{B}$ tự dựng $k - 1$ thành phần còn lại. Nếu một phân phối phụ thuộc vào một bí mật mà $\mathcal{B}$ không có, bước này thất bại, và lập luận lai không chứng minh được gì. Hai bản mã dưới cùng một khóa ẩn thuộc loại này (@exr:secd-one-not-two).
:::

::: check chk:secd-distinguish
1. Hãy tìm $\Delta(X, Y)$ với $X$ phân phối đều trên $\{1, 2, 3, 4\}$ và $Y$ phân phối đều trên $\{1, 2, 3\}$, và một bộ phân biệt tốt nhất.
2. Chặn từ lập luận lai cho dãy đệm lệch với 10 bit là $10 \cdot 0.1 = 1$. Khoảng cách đúng là bao nhiêu, và vì sao điều này không mâu thuẫn?
3. Một bộ phân biệt có lợi thế $2^{-20}$ giữa $2^{10}$ bản sao của $X$ và của $Y$. @cor:secd-many-samples cho gì với một bản sao?
:::
