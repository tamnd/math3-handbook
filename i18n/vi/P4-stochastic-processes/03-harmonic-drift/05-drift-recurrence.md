---
title: Tính hồi quy qua độ trôi
source: content/P4-stochastic-processes/03-harmonic-drift/05-drift-recurrence.md
source_hash: "4da0c0c2"
translator: agent
reviewed_by: ""
---

Một hàm thử bị chặn nhỏ hơn ở xa chứng minh tính tạm thời. Bây giờ ta muốn một hàm lớn hơn ở xa, giống như một độ cao, và giảm theo trung bình. Thay đổi trung bình trong một bước được đặt một cái tên.

::: definition def:drift-drift (Độ trôi của hàm)
Cho $V : S \to [0, \infty)$ và $x \in S$ với $PV(x) < \infty$. **Độ trôi của hàm** $V$ tại $x$ là
$$ PV(x) - V(x) = \mathbb{E}_x\big[ V(X_1) - V(X_0) \big] . $$ {#eq:drift-def}
:::

::: lean def:drift-drift
:::

Một hàm $V \ge 0$ siêu điều hòa trên $D$ khi và chỉ khi độ trôi của nó không vượt quá $0$ trên $D$. Thuật toán tiếp theo tính một độ trôi từ hàng của $P$ tại một trạng thái, cho một xích trên một tập $S$ bất kỳ.

::: algorithm alg:drift-check (Độ trôi của một hàm thử)
```go file=examples/P4/drift/drift.go region=drift
// Move is a transition of a chain on S: the next state and its probability.
type Move[S any] struct {
    To S
    P  float64
}

// Drift returns the drift PV(x) - V(x), the sum of P(x, y) (V(y) - V(x)) over the moves y from x. The function row
// lists the moves from each state.
func Drift[S any](row func(x S) []Move[S], V func(x S) float64, x S) float64 {
    d, v := 0.0, V(x)
    for _, m := range row(x) {
        d += m.P * (V(m.To) - v)
    }
    return d
}
```
:::

::: lean alg:drift-check
:::

Ta nói rằng $V$ tiến ra vô cùng trên $S$ nếu tập $\{x : V(x) \le M\}$ hữu hạn với mỗi số $M$.

::: proposition prop:drift-recurrence-criterion (Tính hồi quy qua độ trôi) {lean="none: chứng minh dựa vào mối liên hệ giữa tính hồi quy và hàm siêu điều hòa, mà Lean chưa có"}
Cho $P$ tối giản. Cho $V : S \to [0, \infty)$ tiến ra vô cùng trên $S$, và giả sử độ trôi của $V$ không vượt quá $0$ tại mỗi trạng thái nằm ngoài một tập hữu hạn $F$. Khi đó $P$ hồi quy.
:::

::: proof
Kế hoạch: một xích tạm thời có thể tránh $F$, và khi đó $V(X_n)$ vừa tiến ra vô cùng vừa tiến đến một giới hạn hữu hạn.

Ta có thể thêm trạng thái vào $F$, nên giả sử $F \ne \emptyset$. Giả sử $P$ tạm thời. Khi đó, từ mỗi điểm xuất phát, hầu chắc chắn xích chỉ thăm mỗi trạng thái hữu hạn lần (@prop:markov-returns-geometric cùng với tính Markov mạnh). Trước hết giả sử $\mathbb{P}_y(\tau_F < \infty) = 1$ với mọi $y \in S$. Theo tính Markov tại các thời điểm $1, 2, \ldots$, xích sẽ thăm $F$ vô hạn lần. Vì $F$ hữu hạn, với một xác suất dương xích sẽ thăm một trạng thái nào đó vô hạn lần, một mâu thuẫn. Vậy có một $y$ với $\mathbb{P}_y(\tau_F = \infty) > 0$.

Theo @lem:drift-supermartingale, dãy $V(X_n)$ hội tụ hầu chắc chắn đến một giới hạn hữu hạn trên $\{\tau_F = \infty\}$. Vậy dãy bị chặn bởi một số $M$ nào đó, phụ thuộc vào quỹ đạo, và quỹ đạo ở lại trong tập hữu hạn $\{V \le M\}$. Khi đó nó thăm một trạng thái nào đó vô hạn lần. Biến cố này có xác suất $0$, một mâu thuẫn.
:::

::: example ex:drift-recurrent-walks (Hai bước ngẫu nhiên không có độ trôi)
1. Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, đặt $V(x) = |x|$. Độ trôi bằng $0$ tại mỗi $x \ne 0$, nên bước ngẫu nhiên là hồi quy.
2. Với hàng đợi @eq:drift-queue, đặt $V(x) = x$. Độ trôi là
$$ PV(x) - V(x) = \rho - 1 \ (x \ge 1) , \qquad PV(0) - V(0) = \rho . $$ {#eq:drift-queue-x}
Với $\rho \le 1$, độ trôi không vượt quá $0$ ngoài $F = \{0\}$, nên hàng đợi là hồi quy. Điều này giải quyết câu hỏi của @fig:drift-opening với $\rho = 1$: hàng chờ lại trống với xác suất $1$.
:::

::: pitfall pit:drift-bounded-v (Một hàm bị chặn không chứng minh được gì)
Không thể bỏ điều kiện $V$ tiến ra vô cùng. Bước ngẫu nhiên phản xạ với $p = 0.6$ là tạm thời, và độ trôi của $V(x) = (\frac23)^x$ bằng $0$ tại mọi $x \ge 1$. Hàm hằng $V = 1$ có độ trôi $0$ đối với mọi xích.
:::

## Một lực đẩy nhỏ ra ngoài

Bước ngẫu nhiên phản xạ là hồi quy khi $p = \frac12$ và tạm thời khi $p > \frac12$. Ta xét trường hợp ở giữa hai điều đó, một bước ngẫu nhiên trên $\mathbb{N}$ có lực đẩy ra ngoài yếu dần theo khoảng cách. Cho nó bước từ $x$ lên với xác suất
$$ p_x = \frac12 + \frac{c}{x} $$ {#eq:drift-near-half}
và xuống với xác suất $1 - p_x$. Quy tắc này vô nghĩa tại $x = 0$, và với $x$ nhỏ nó có thể hỏng theo một cách khác. Với $c = \frac12$, nó cho $p_1 = 1$, nên bước ngẫu nhiên không bao giờ có thể quay lại từ $1$ về $0$ và sẽ không tối giản. Vì vậy ta chỉ đòi hỏi @eq:drift-near-half từ một trạng thái $x_0$ nào đó trở đi. Trong các hình và trong Go, ta dùng $p_x = \min(\frac12 + \frac{c}{x}, \frac34)$ với $x \ge 1$. Kết quả tiếp theo không phụ thuộc vào lựa chọn này.

::: proposition prop:drift-birth-death (Một bước ngẫu nhiên với lực đẩy cấp 1/x) {lean="none: chứng minh dựa vào các tiêu chuẩn độ trôi cho tính hồi quy và tính tạm thời trong chương này, mà Lean chưa có"}
Cho $c \in \mathbb{R}$ và $x_0 > 2|c|$. Một xích trên $\mathbb{N}$ bước từ $0$ đến $1$, và từ $x \ge 1$ bước lên với xác suất $p_x \in (0, 1)$ và bước xuống với xác suất $1 - p_x$, trong đó $p_x = \frac12 + \frac{c}{x}$ với mọi $x \ge x_0$. Xích này hồi quy nếu $c \le \frac14$ và tạm thời nếu $c > \frac14$.
:::

::: proof
Xích này tối giản. Cho $x \ge x_0$ và $x \ge 2$, và viết $t = 1/x$. Độ trôi của một hàm $V$ tại $x$ là
$$ \tfrac12 \big( V(x + 1) + V(x - 1) - 2 V(x) \big) + c \, t \, \big( V(x + 1) - V(x - 1) \big) . $$ {#eq:drift-near-half-drift}

Cho $c \le \frac14$. Lấy $V(x) = \log x$ với $x \ge 1$ và $V(0) = 0$. Hàm này tiến ra vô cùng. Theo @eq:drift-near-half-drift và chuỗi lũy thừa của hàm lôgarit, độ trôi của nó tại $x$ là
$$ \tfrac12 \log(1 - t^2) + ct \log \frac{1 + t}{1 - t} = \sum_{k=1}^{\infty} \Big( \frac{2c}{2k - 1} - \frac{1}{2k} \Big) t^{2k} \le - \sum_{k=1}^{\infty} \frac{k - 1}{2k (2k - 1)} \, t^{2k} \le 0 . $$
Bất đẳng thức thứ nhất dùng $2c \le \frac12$. Vậy xích hồi quy theo @prop:drift-recurrence-criterion.

Cho $c > \frac14$. Lấy $f(x) = x^{-\alpha}$ với $x \ge 1$ và $f(0) = 1$, với $0 < \alpha < 4c - 1$. Theo @eq:drift-near-half-drift và chuỗi nhị thức,
$$ Pf(x) - f(x) = x^{-\alpha} \Big( \frac{\alpha (\alpha + 1)}{2} t^2 - 2 c \alpha \, t^2 + O(t^4) \Big) = \frac{\alpha}{2} \, x^{-\alpha - 2} \big( \alpha + 1 - 4c + O(x^{-2}) \big) . $$
Biểu thức này âm với mọi $x \ge R$, với một $R$ nào đó. Với $F = \{0, \ldots, R - 1\}$, hàm $f$ bị chặn và giảm về $0$, nên @prop:drift-transience-criterion cho thấy xích là tạm thời.
:::

Giá trị tới hạn là $\frac14$. Với $c = \frac14$ xích hồi quy, nhưng @fig:drift-birth-death cho thấy nó quay lại chậm đến mức nào. Sau $10^4$ bước, khoảng $30\%$ số bước ngẫu nhiên vẫn còn ở xa, dù mỗi bước ngẫu nhiên đều quay lại với xác suất $1$.

::: figure fig:drift-birth-death {fig=p4-drift-birth-death width=1.0}
Tỉ lệ trong $20\,000$ bước ngẫu nhiên đã quay lại $0$ tính đến thời điểm $n$, với $p_x = \min(\frac12 + \frac{c}{x}, \frac34)$, từ hạt giống numpy $12$. Với $c = 0.1$ và $c = 0.25$ bước ngẫu nhiên là hồi quy, và các đường cong tăng chậm lên $1$. Với $c = 0.5$ nó là tạm thời, và đường cong chững lại ở xác suất quay lại $\frac25$ (@ex:drift-half-exact).
:::

::: example ex:drift-half-exact (Xác suất quay lại khi c = 1/2)
Cho $c = \frac12$ với quy tắc của @fig:drift-birth-death. Khi đó $p_1 = \frac34$ và $p_x = \frac{x + 1}{2x}$ với $x \ge 2$. Hàm $w(x) = \frac{2}{5x}$ với $x \ge 1$, cùng với $w(0) = 1$, thỏa mãn hệ phương trình cho $h(x) = \mathbb{P}_x(\tau_0 < \infty)$. Tại $x \ge 2$ ta có $\frac{x + 1}{2x} \cdot \frac{1}{x + 1} + \frac{x - 1}{2x} \cdot \frac{1}{x - 1} = \frac1x$, và tại $1$ ta có $\frac34 \cdot \frac15 + \frac14 = \frac25$. Vậy $h \le w$, và $h$ tiến đến $0$. Hiệu $w - h$ bị chặn, điều hòa ngoài $0$ và bằng $0$ tại $0$. Theo @prop:mkv-harmonic-hitting, với phép dừng tại $\tau_0 \wedge \tau_n$, hiệu này không vượt quá $\max(w(n), h(n))$ với mỗi $n$. Vậy $h = w$, và bước ngẫu nhiên quay lại $0$ với xác suất $h(1) = \frac25$.
:::

::: check chk:drift-recurrence
1. Hãy tìm độ trôi của $V(x) = x^2$ cho bước ngẫu nhiên của @prop:drift-birth-death tại $x \ge x_0$.
2. Với hàng đợi có $\rho = 1$, hãy tìm độ trôi của $x^2$ tại $x \ge 1$ và tại $0$. Nó có giúp chứng minh tính hồi quy không?
3. Trong @prop:drift-recurrence-criterion, vì sao $\{V \le M\}$ phải hữu hạn, chứ không chỉ riêng $F$?
:::
