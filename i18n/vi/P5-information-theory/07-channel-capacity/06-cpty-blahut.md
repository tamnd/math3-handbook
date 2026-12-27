---
title: "Một thuật toán"
source: content/P5-information-theory/07-channel-capacity/06-cpty-blahut.md
source_hash: "bff70143"
translator: agent
reviewed_by: ""
---

Với một kênh có 50 đầu vào, phân phối tốt nhất có quá nhiều giá có thể có, nên ta không thể phỏng đoán. Phép kiểm tra gợi ý một cách tốt hơn. Bắt đầu với một phân phối dùng mọi chữ cái. Tính độ phân kỳ của mỗi hàng so với phân phối đầu ra. Một chữ cái có độ phân kỳ lớn thì được dùng quá ít, vậy hãy cho nó trọng số lớn hơn, rồi lặp lại. Quy tắc của mục này nhân mỗi trọng số với lũy thừa của 2 có số mũ là độ phân kỳ của chữ cái tương ứng.

**Thuật toán Blahut-Arimoto** bắt đầu với phân phối đều $p_0$ trên $\mathcal{X}$. Với $t \ge 0$, đặt $q_t = p_t W$ và
$$ p_{t+1}(x) = \frac{p_t(x) \, 2^{D(W_x \,\Vert\, q_t)}}{Z_t} , \qquad Z_t = \sum_{x} p_t(x) \, 2^{D(W_x \,\Vert\, q_t)} . $$ {#eq:cpty-step}

Mọi trọng số luôn dương. Nếu $p_t(x) > 0$ với mỗi $x$, thì $q_t(y) \ge p_t(x) W(y \mid x) > 0$ mỗi khi $W(y \mid x) > 0$. Vậy mọi độ phân kỳ đều hữu hạn, $Z_t$ là một số dương hữu hạn, và $p_{t+1}(x) > 0$. Một chữ cái không nên dùng nhận một trọng số dần tới 0, nhưng không bao giờ nhận trọng số 0.

::: theorem thm:cpty-blahut-arimoto (Thuật toán hội tụ) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$, và cho $p_t$ và $Z_t$ như trong @eq:cpty-step.

1. Ta có $I(p_t, W) \le \log Z_t \le I(p_{t+1}, W) \le C$ với mỗi $t \ge 0$.
2. Ta có $C - I(p_t, W) \le \dfrac{\log |\mathcal{X}|}{t}$ với mỗi $t \ge 1$.
3. Các phân phối $p_t$ hội tụ tới một phân phối đầu vào tốt nhất.
4. Ta có $C \le \max_x D(W_x \,\Vert\, q_t)$ với mỗi $t$, và cận trên này dần tới $C$.
:::

Chứng minh có bốn phần. Bất đẳng thức Jensen và bất đẳng thức xử lý dữ liệu cho dãy bất đẳng thức trong phần 1. Sau đó ta đo khoảng cách $D(p^* \,\Vert\, p_t)$ từ một phân phối tốt nhất, và chỉ ra rằng mỗi bước làm khoảng cách này giảm ít nhất $C - \log Z_t$. Tổng của tất cả các mức giảm này không vượt quá khoảng cách lúc bắt đầu, và từ đó ta có phần 2. Vì khoảng cách không bao giờ tăng, một dãy con hội tụ tới một phân phối tốt nhất kéo cả dãy theo nó.

::: proof
*Phần 1.* Hàm $u \mapsto 2^u$ là hàm lồi. Theo @thm:jensen, trung bình của $2^{D(W_x \Vert q_t)}$ theo $p_t$ ít nhất bằng lũy thừa của $2$ có số mũ là trung bình của $D(W_x \,\Vert\, q_t)$, và theo @eq:cpty-mean trung bình này là $I(p_t, W)$. Vậy $Z_t \ge 2^{I(p_t, W)}$.

Với bất đẳng thức thứ hai, lấy lôgarit trong @eq:cpty-step:
$$ \log \frac{p_{t+1}(x)}{p_t(x)} = D(W_x \,\Vert\, q_t) - \log Z_t \qquad \text{với mỗi } x . $$ {#eq:cpty-log-step}
Lấy trung bình theo $p_{t+1}$. Vế trái trở thành $D(p_{t+1} \,\Vert\, p_t)$. Theo @lem:cpty-compensation với $p = p_{t+1}$ và $r = q_t$, vế phải trở thành $I(p_{t+1}, W) + D(q_{t+1} \,\Vert\, q_t) - \log Z_t$. Vậy
$$ I(p_{t+1}, W) - \log Z_t = D(p_{t+1} \,\Vert\, p_t) - D(q_{t+1} \,\Vert\, q_t) . $$
Hai phân phối đầu ra nhận được từ $p_{t+1}$ và $p_t$ qua cùng một kênh. Theo @thm:mutu-divergence-processing, vế phải ít nhất bằng 0. Bất đẳng thức cuối cùng của phần 1 là định nghĩa của $C$.

*Mức giảm của một bước.* Cho $p^*$ là một phân phối tốt nhất bất kỳ. Phân phối đầu ra của nó là $q^*$ (@cor:cpty-minimax). Lấy trung bình của @eq:cpty-log-step theo $p^*$. Mọi trọng số của $p_t$ và $p_{t+1}$ đều dương, nên $D(p^* \,\Vert\, p_t)$ và $D(p^* \,\Vert\, p_{t+1})$ hữu hạn, và vế trái là hiệu của hai số này. Vế phải suy ra từ @lem:cpty-compensation với $p = p^*$ và $r = q_t$:
$$ D(p^* \,\Vert\, p_t) - D(p^* \,\Vert\, p_{t+1}) = C + D(q^* \,\Vert\, q_t) - \log Z_t \ge C - \log Z_t \ge 0 . $$ {#eq:cpty-gain}

*Phần 2.* Cho $t \ge 1$ và lấy tổng của @eq:cpty-gain theo các bước $s = 0, 1, \ldots, t - 1$:
$$ \sum_{s=0}^{t-1} (C - \log Z_s) \le D(p^* \,\Vert\, p_0) - D(p^* \,\Vert\, p_t) \le D(p^* \,\Vert\, p_0) = \log |\mathcal{X}| - H(p^*) \le \log |\mathcal{X}| . $$
Theo phần 1, dãy số $\log Z_s$ không giảm. Vậy số hạng cuối của tổng là số hạng nhỏ nhất, và $t (C - \log Z_{t-1}) \le \log |\mathcal{X}|$. Lại theo phần 1, $I(p_t, W) \ge \log Z_{t-1}$. Từ đó suy ra phần 2.

*Phần 3.* Các phân phối trên $\mathcal{X}$ lập thành một tập đóng và bị chặn. Theo @prop:cpt-rm-sequential, một dãy con $p_{t_k}$ hội tụ tới một phân phối $p'$. Theo phần 2 và @prop:mutu-continuous, $I(p', W) = \lim I(p_{t_k}, W) = C$. Vậy $p'$ là một phân phối tốt nhất, và ta có thể dùng @eq:cpty-gain với $p^* = p'$. Hệ thức này nói rằng các số $D(p' \,\Vert\, p_t)$ không tăng theo $t$. Dọc theo dãy con,
$$ D(p' \,\Vert\, p_{t_k}) = \sum_{x : p'(x) > 0} p'(x) \log \frac{p'(x)}{p_{t_k}(x)} \to 0 . $$
Một dãy không tăng và có một dãy con với giới hạn 0 thì có giới hạn 0. Vậy $D(p' \,\Vert\, p_t) \to 0$ dọc theo cả dãy.

Giả sử $p_t$ không hội tụ tới $p'$. Khi đó, lại theo @prop:cpt-rm-sequential, một dãy con nào đó hội tụ tới một phân phối $p'' \ne p'$. Nếu $p''(x) = 0$ với một $x$ nào đó có $p'(x) > 0$, thì $D(p' \,\Vert\, p_t)$ dần tới $\infty$ dọc theo dãy con này, vì các số hạng khác bị chặn dưới. Điều này sai. Vậy dọc theo dãy con này, độ phân kỳ hội tụ tới $D(p' \,\Vert\, p'')$, và số này bằng 0. Theo @thm:mutu-nonnegative, $p'' = p'$, mâu thuẫn.

*Phần 4.* Cận này là @eq:cpty-upper với $r = q_t$. Theo phần 3 và @cor:cpty-minimax, $q_t \to p' W = q^*$. Như chứng minh của @thm:cpty-kkt đã chỉ ra, $q^*(y) > 0$ với mỗi $y$ sao cho $W(y \mid x) > 0$ với một $x$ nào đó. Vậy mỗi $D(W_x \,\Vert\, q_t)$ là một tổng hữu hạn của các số hạng hội tụ, và nó dần tới $D(W_x \,\Vert\, q^*)$. Số lớn nhất trong các giới hạn này là $C$.
:::

Phần 1 và phần 4 cho một quy tắc dừng. Sau khi tính mọi $D(W_x \,\Vert\, q_t)$, ta biết rằng
$$ \log Z_t \le C \le \max_x D(W_x \,\Vert\, q_t) . $$ {#eq:cpty-stop}
Hãy dừng khi hai số này chênh nhau ít hơn sai số mà bạn cho phép. Theo định lý, điều này xảy ra sau hữu hạn bước. Để tính hai cận, ta không cần biết gì về phân phối tốt nhất, và chúng đúng với mỗi phân phối ban đầu có các trọng số dương.

::: example ex:cpty-blahut (Kênh Z với sai số $\frac12$)
Ở đây ta biết đáp số, $C = \log \frac54 = 0.321928$ với xác suất 0.4 cho đầu vào 1. Thuật toán bắt đầu với xác suất 0.5.

| $t$ | $p_t(1)$ | $\log Z_t$ | $\max_x D(W_x \Vert q_t)$ |
| --- | --- | --- | --- |
| 0 | 0.50000 | 0.315006 | 0.415037 |
| 1 | 0.46410 | 0.319074 | 0.380917 |
| 5 | 0.41007 | 0.321857 | 0.331040 |
| 10 | 0.40096 | 0.321927 | 0.322798 |
| 20 | 0.40001 | 0.321928 | 0.321936 |

Sau 20 bước, hai cận chênh nhau ít hơn $10^{-5}$. Phần 2 chỉ bảo đảm rằng sai số của thông tin không vượt quá $\log 2/20 = 0.05$. Ở đây thuật toán nhanh hơn định lý rất nhiều.
:::

@fig:cpty-blahut cho thấy các cận của hai kênh. Cận dưới đã tốt sau vài bước, còn cận trên cần nhiều thời gian hơn. Trọng số của một chữ cái hội tụ chậm hơn thông tin, vì thông tin phẳng ở đỉnh. Nếu các hàng độc lập tuyến tính và phân phối tốt nhất đặt trọng số lên mọi chữ cái, thì sai số không vượt quá $c \varrho^t$ với các hằng số $c$ và $\varrho < 1$ (@exr:cpty-fixed-factor).

::: figure fig:cpty-blahut {fig=p5-cpty-blahut width=1.0 panels=2}
Hai cận của @eq:cpty-stop trong 12 bước đầu tiên. Bên trái: kênh Z với sai số $\frac12$. Bên phải: kênh thứ nhất của @ex:cpty-three-rows, với ba đầu vào. Đường thẳng là dung lượng.
:::

Bước của thuật toán gói gọn trong vài dòng Go.

```go file=examples/P5/capacity/capacity.go region=step
// Step returns the law after p in the algorithm for the channel with the rows
// w, and two bounds for the capacity. All weights of p must be positive.
func Step(w [][]float64, p []float64) (next []float64, low, high float64) {
    q := Output(w, p)
    next = make([]float64, len(p))
    z := 0.0
    for x, row := range w {
        d := Divergence(row, q)
        high = max(high, d)
        next[x] = p[x] * math.Exp2(d)
        z += next[x]
    }
    for x := range next {
        next[x] /= z
    }
    return next, math.Log2(z), high
}
```

::: check chk:cpty-blahut
1. Thực hiện một bước của thuật toán bằng tay cho kênh Z với sai số $\frac12$, và so sánh với bảng.
2. Thuật toán làm gì với một kênh đối xứng?
3. Vì sao phân phối ban đầu phải cho mỗi chữ cái một trọng số dương?
:::
