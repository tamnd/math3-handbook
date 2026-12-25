---
title: "Nguyên lý phản xạ"
source: content/P4-stochastic-processes/12-continuous-martingales/06-ctm-reflection.md
source_hash: "f586d414"
translator: agent
reviewed_by: ""
---

Trong mục này $d = 1$. Cho $\tau$ là một thời điểm dừng. Ta đi theo quỹ đạo cho đến $\tau$, rồi phản xạ phần còn lại qua mức $B_\tau$ (@fig:ctm-reflection). Chuyển động sau $\tau$ có tính đối xứng và không phụ thuộc vào quá khứ, nên quỹ đạo mới có cùng phân phối. D1 làm điều này cho các quỹ đạo của một bước đi (@thm:reflection-principle), còn P3 làm điều đó cho một bước ngẫu nhiên (@thm:brown-walk-reflection).

::: theorem thm:ctm-reflection (Nguyên lý phản xạ cho chuyển động Brown) {lean="none: chứng minh dựa vào tính Markov mạnh của chuyển động Brown, mà Lean chưa có"}
Cho $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$. Khi đó quá trình phản xạ
$$ \widetilde{B}_t = \begin{cases} B_t & \text{nếu } t \le \tau , \\ 2 B_\tau - B_t & \text{nếu } t > \tau \end{cases} $$ {#eq:ctm-reflected}
là một chuyển động Brown. Đây là **nguyên lý phản xạ cho chuyển động Brown**.
:::

::: proof
Trước hết, giả sử $\tau < \infty$ hầu chắc chắn. Đặt $Y_t = B_{\tau \wedge t}$ và $W_t = B_{\tau + t} - B_\tau$. Khi đó
$$ B_t = Y_t + W_{\max(t - \tau, 0)} , \qquad \widetilde{B}_t = Y_t - W_{\max(t - \tau, 0)} . $$
Thời điểm $\tau$ và mọi $Y_t$ đều $\mathcal{F}_{\tau+}$-đo được. Theo @thm:ctm-strong-markov, $W$ là một chuyển động Brown độc lập với $(\tau, Y)$, và $-W$ cũng vậy (@thm:brown-invariance). Do đó $(\tau, Y, W)$ và $(\tau, Y, -W)$ có cùng phân phối. Giá trị $W_{\max(t - \tau, 0)}$ là giới hạn của $W_{\lceil n \max(t - \tau, 0) \rceil / n}$, nên nó là một hàm đo được của $\tau$ và của đếm được biến $W_r$. Vậy $B$ và $\widetilde{B}$ là ảnh của hai bộ ba này qua cùng một ánh xạ đo được, và chúng có cùng các phân phối hữu hạn chiều. Các quỹ đạo của $\widetilde{B}$ liên tục.

Với $\tau$ tổng quát, lấy $T > 0$ và áp dụng kết quả này cho $\tau \wedge T$. Quỹ đạo phản xạ tại $\tau \wedge T$ trùng với $\widetilde{B}$ trên $[0, T]$. Vậy $\widetilde{B}$ có các phân phối hữu hạn chiều của $B$ trên mỗi $[0, T]$.
:::

::: figure fig:ctm-reflection {fig=p4-ctm-reflection width=1.0}
Một quỹ đạo mô phỏng từ hạt giống numpy $32$ và quỹ đạo phản xạ của nó sau thời điểm $T_a$ chạm mức $a = 1$ lần đầu tiên. Quỹ đạo kết thúc tại $x = B_t$ ở dưới $a$, và quỹ đạo phản xạ kết thúc tại $2a - x$ ở trên $a$.
:::

## Cực đại

Đặt $M_t = \max_{s \le t} B_s$ và $T_a = \inf\{t \ge 0 : B_t = a\}$. Với $a \ge 0$, hai biến cố $\{M_t \ge a\}$ và $\{T_a \le t\}$ bằng nhau.

::: corollary cor:ctm-maximum (Cực đại và giá trị cuối) {lean="none: chứng minh dựa vào nguyên lý phản xạ cho chuyển động Brown, mà Lean chưa có"}
Cho $t > 0$.

1. Với $a \ge 0$ và $x \le a$, ta có $\mathbb{P}(M_t \ge a, \, B_t \le x) = \mathbb{P}(B_t \ge 2a - x)$.
2. Với $a \ge 0$, ta có $\mathbb{P}(M_t \ge a) = 2 \, \mathbb{P}(B_t \ge a) = \mathbb{P}(\lvert B_t \rvert \ge a)$.
3. Cặp $(M_t, B_t)$ có một hàm mật độ. Hàm này bằng $0$ bên ngoài tập các điểm có $m \ge 0$ và $x \le m$, và trên tập đó nó là
$$ h(m, x) = \frac{2 (2m - x)}{\sqrt{2 \pi t^3}} \, e^{-(2m - x)^2 / (2t)} . $$ {#eq:ctm-joint-density}
:::

::: proof
1. Cho $\widetilde{B}$ là quá trình phản xạ tại $\tau = T_a$. Nếu $T_a \le t$ thì $\widetilde{B}_t = 2a - B_t$. Nếu $T_a > t$ thì $\widetilde{B}_t = B_t < a \le 2a - x$. Vậy biến cố ở vế trái là $\{\widetilde{B}_t \ge 2a - x\}$, và @thm:ctm-reflection cho xác suất của nó.
2. Nếu $B_t > a$ thì $M_t \ge a$. Vậy $\mathbb{P}(M_t \ge a) = \mathbb{P}(M_t \ge a, B_t \le a) + \mathbb{P}(B_t > a)$, và phần 1 với $x = a$ cho $2 \, \mathbb{P}(B_t \ge a)$.
3. Gọi $\phi_t$ là hàm mật độ của $B_t$. Khi đó $h(m, x) = -2 \phi_t'(2m - x)$. Lấy tích phân trên $m \ge a$ rồi trên $x' \le x$. Với $x \le a$, kết quả là $\int_{-\infty}^x \phi_t(2a - x') \, dx' = \mathbb{P}(B_t \ge 2a - x)$. Vậy phân phối của $(M_t, B_t)$ và độ đo có mật độ $h$ trùng nhau trên các tập $[a, \infty) \times (-\infty, x]$ với $0 \le a$ và $x \le a$. Các tập này tạo thành một π-hệ sinh ra các tập Borel của $\{m > 0, \, x < m\}$, và một họ đếm được các tập như thế phủ tập này. Tích phân của $h$ trên tập này là $\int_0^\infty 2 \phi_t(m) \, dm = 1$, nên phần còn lại của mặt phẳng không có khối lượng nào.
:::

Phần 2 là @prop:brown-maximum, mà P3 phát biểu không chứng minh. Nói riêng, $\mathbb{P}(M_1 > 1) = 2 (1 - \Phi(1)) = 0.3173$, trong đó $\Phi$ là hàm phân phối của $N(0, 1)$. @fig:ctm-maximum so sánh phần 2 với một mô phỏng.

::: figure fig:ctm-maximum {fig=p4-ctm-maximum width=1.0 panels=2}
Cực đại $M_1$ trong $20000$ quỹ đạo mô phỏng với $100$ bước, từ hạt giống numpy $5$, so với mật độ của $\lvert B_1 \rvert$. (a) Cực đại trên các thời điểm lưới. Có quá nhiều giá trị nhỏ. (b) Trong mỗi bước, cực đại giữa hai thời điểm lưới được rút từ phân phối chính xác của nó, theo @ex:ctm-bridge.
:::

::: example ex:ctm-bridge (Cực đại giữa hai thời điểm lưới)
Chia $h(m, x)$ cho mật độ của $B_t$ tại $x$, rồi lấy tích phân trên $m \ge a$. Với $a \ge \max(0, x)$,
$$ \mathbb{P}(M_t \ge a \mid B_t = x) = e^{-((2a - x)^2 - x^2)/(2t)} = e^{-2a(a - x)/t} . $$ {#eq:ctm-bridge}
Với $t = 1$, phân phối có điều kiện của quỹ đạo là phân phối của $(X_s + sx)_{0 \le s \le 1}$, trong đó $X$ là một [[brownian-bridge|cầu Brown]] (@prop:gpr-bridge). Xác suất để quỹ đạo này đạt tới $a$ tăng theo $x$, nên công thức đúng với mỗi $x < a$. Với $x = 0$, cực đại của cầu ít nhất bằng $a$ với xác suất $e^{-2a^2}$.

Vậy một quỹ đạo đi từ $x$ đến $y$ trong khoảng thời gian $h$, với cả hai đều ở dưới $a$, đạt tới $a$ với xác suất $e^{-2(a - x)(a - y)/h}$. Độ trôi không thay đổi gì: quá trình $X_s = B_s + \mu s$ có $X_s - \frac sh X_h = B_s - \frac sh B_h$ với $s \le h$, và quá trình này độc lập với $B_h$. Vậy khi biết giá trị cuối $X_h = y$, phân phối của quỹ đạo không chứa $\mu$. Nếu các giá trị tại các thời điểm lưới đã cho, thì các giá trị giữa các thời điểm lưới độc lập từ bước này sang bước khác. Vậy một chương trình có thêm bước này tìm ra biến cố $\{T_a \le kh\}$ với đúng xác suất của nó, với mọi $h$.
:::

::: algorithm alg:ctm-passage (Chạm mức lần đầu trên một lưới)
```go file=examples/P4/ctmart/ctmart.go region=passage
// Passage returns the first k <= n for which a Brownian path reaches the
// level a > 0 in the step from (k-1)h to kh, and 0 if there is none. With
// bridge = false it looks only at the times of the grid.
func Passage(rng *rand.Rand, a, h float64, n int, bridge bool) int {
    x := 0.0
    for k := 1; k <= n; k++ {
        y := x + math.Sqrt(h)*rng.NormFloat64()
        if y >= a || bridge && Crosses(rng, x, y, a, h) {
            return k
        }
        x = y
    }
    return 0
}
```
:::

::: lean alg:ctm-passage
:::

Với $10^5$ quỹ đạo và hạt giống $3$, tỉ lệ các quỹ đạo có $M_1 \ge 1$ là $0.3163$ khi dùng $50$ bước. Không có bước cầu, tỉ lệ này là $0.2821$. Với chỉ một bước, nó là $0.3157$ khi có bước cầu và $0.1598$ khi không có.

## Các thời điểm chạm mức

::: proposition prop:ctm-first-passage (Các thời điểm chạm mức) {lean="none: chứng minh dựa vào phân phối đồng thời của cực đại và giá trị cuối, mà Lean chưa có"}
1. Với $a > 0$, thời điểm $T_a$ hữu hạn hầu chắc chắn và có phân phối của $a^2 / B_1^2$. Mật độ của nó là $\frac{a}{\sqrt{2 \pi t^3}} \, e^{-a^2/(2t)}$ với $t > 0$, và $\mathbb{E}[T_a] = \infty$.
2. Với $a \ge 0$ và $\lambda \ge 0$, ta có $\mathbb{E}[e^{-\lambda T_a}] = e^{-a \sqrt{2 \lambda}}$.
3. Quá trình $(T_a)_{a \ge 0}$ có số gia độc lập, $T_b - T_a$ có phân phối của $T_{b-a}$ với $a < b$, và các quỹ đạo của nó tăng và liên tục trái. Quá trình $T_{a+} = \inf\{t : B_t > a\}$ là một bản sửa đổi của nó, và bản sửa đổi này là một [[levy-process|quá trình Lévy]].
:::

::: proof
1. Theo @cor:ctm-maximum và phép co giãn, $\mathbb{P}(T_a \le t) = \mathbb{P}(\lvert B_t \rvert \ge a) = \mathbb{P}(a^2 / B_1^2 \le t)$. Xác suất này tiến tới $1$ khi $t \to \infty$. Đạo hàm của $2 \big(1 - \Phi(a/\sqrt t)\big)$ là hàm mật độ. Với $t$ lớn, tích của mật độ với $t$ gần bằng $a / \sqrt{2 \pi t}$, nên trung bình là vô hạn.
2. Với $\theta = \sqrt{2 \lambda}$, martingale $e^{\theta B_t - \lambda t}$ không vượt quá $e^{\theta a}$ khi $t \le T_a$. Theo @cor:ctm-unbounded, $1 = \mathbb{E}[e^{\theta a - \lambda T_a}]$.
3. Với $a < b$, hiệu $T_b - T_a$ là thời điểm đầu tiên mà $W_t = B_{T_a + t} - a$ bằng $b - a$. Theo @thm:ctm-strong-markov, nó có phân phối của $T_{b-a}$ và độc lập với $\mathcal{F}_{T_a+}$. Mọi $T_c$ với $c \le a$ đều $\mathcal{F}_{T_a+}$-đo được. Vậy các số gia trên các khoảng liên tiếp là độc lập. Nếu $a_n \uparrow a$, thì $T_{a_n}$ tăng tới một thời điểm $S \le T_a$ với $B_S = \lim_n a_n = a$, nên $S = T_a$. Với khẳng định cuối, hầu chắc chắn mọi $T_b$ đều hữu hạn. Nếu $B_t > a$, thì $T_b \le t$ với mọi $b > a$ đủ gần $a$, và $T_b \ge T_{a+}$ với mọi $b > a$. Vậy $T_{a+} = \lim_{b \downarrow a} T_b$. Giới hạn này tăng và liên tục phải theo $a$, và có giới hạn bên trái. Số gia $T_{a+} - T_a$ có phân phối của $\lim_n T_{1/n}$. Giới hạn này bằng $0$ vì $T_{1/n}$ có phân phối của $n^{-2} T_1$. Vậy $T_{a+} = T_a$ hầu chắc chắn với mỗi $a$, và phân phối của các số gia được chuyển sang.
:::

Các thời điểm chạm mức có đuôi nặng. Trung vị của $T_1$ là $2.198$, nhưng $\mathbb{P}(T_1 > 100) = 0.0797$ (@fig:ctm-passage). Quỹ đạo $a \mapsto T_a$ có bước nhảy tại mỗi mức $a$ mà ở đó quỹ đạo $B$ không vượt quá cực đại $a$ của nó trong một khoảng thời gian.

::: figure fig:ctm-passage {fig=p4-ctm-passage width=1.0 panels=2}
(a) Mật độ của $T_1$, cùng với trung vị của nó. (b) Xác suất $\mathbb{P}(T_1 > t)$ trên thang lôgarit ở cả hai trục, và đường $\sqrt{2/(\pi t)}$ mà nó tiệm cận. Các chấm đến từ $20000$ quỹ đạo mô phỏng với bước cầu của @alg:ctm-passage, cho đến thời điểm $40$, từ hạt giống numpy $4$.
:::

::: example ex:ctm-round-trips (Các chuyến khứ hồi giữa hai mức)
Gọi $R_1$ là thời điểm đầu tiên quỹ đạo ở $0$ sau $T_1$, gọi $R_2$ là thời điểm đầu tiên nó ở $0$ sau lần thăm tiếp theo tới $1$, và cứ thế tiếp tục. Theo tính Markov mạnh, một chuyến khứ hồi gồm hai lần đi độc lập, mỗi lần qua khoảng cách $1$, và các chuyến liên tiếp là độc lập. Vậy $R_n$ có phân phối của $T_{2n}$. Gọi $K_t$ là số chuyến khứ hồi đã hoàn thành cho đến thời điểm $t$. Khi đó với $n \ge 1$
$$ \mathbb{P}(K_t \ge n) = \mathbb{P}(R_n \le t) = \mathbb{P}(T_{2n} \le t) = \mathbb{P}(\lvert B_t \rvert \ge 2n) . $$
Vậy $K_t$ có phân phối của $\big\lfloor \tfrac12 \lvert B_t \rvert \big\rfloor$. Số chuyến tăng theo $\sqrt t$, không theo $t$, vì các chuyến không có thời gian trung bình hữu hạn. Với $t = 100$, trung bình của $K_t$ là $3.5027$, và với xác suất $0.1585$ không có chuyến nào hoàn thành.
:::

## Không điểm cuối cùng

::: proposition prop:ctm-arcsine-last-zero (Luật arcsin cho không điểm cuối cùng) {lean="none: chứng minh dựa vào phân phối đồng thời của cực đại và giá trị cuối, mà Lean chưa có"}
Đặt $g = \sup\{t \le 1 : B_t = 0\}$. Với $0 \le s \le 1$,
$$ \mathbb{P}(g \le s) = \frac2\pi \arcsin \sqrt s . $$ {#eq:ctm-arcsine}
Phân phối có hàm phân phối này là **luật arcsin**. Mật độ của nó là $\frac{1}{\pi \sqrt{s (1 - s)}}$ trên $(0, 1)$, trung bình của nó là $\frac12$ và phương sai của nó là $\frac18$.
:::

::: proof
Cho $0 < s < 1$, và đặt $W_u = B_{s + u} - B_s$, quá trình này độc lập với $B_s$. Khi đó $g < s$ khi và chỉ khi $W$ không đạt tới $-B_s$ cho đến thời điểm $1 - s$. Do tính đối xứng và @cor:ctm-maximum, xác suất để $W$ đạt tới mức $-x$ không muộn hơn thời điểm này là $\mathbb{P}(\lvert W_{1 - s} \rvert \ge \lvert x \rvert)$. Theo định lý Fubini, với $Z, Z' \sim N(0, 1)$ độc lập,
$$ \mathbb{P}(g < s) = \mathbb{P}\big(\sqrt{1 - s} \, \lvert Z' \rvert < \sqrt s \, \lvert Z \rvert\big) = \frac2\pi \arctan \sqrt{\frac{s}{1 - s}} = \frac2\pi \arcsin \sqrt s , $$
vì hướng của $(Z, Z')$ có phân phối đều. Biểu thức này liên tục theo $s$, nên $\mathbb{P}(g \le s)$ có cùng giá trị. Mật độ đối xứng quanh $\frac12$, và điều này cho trung bình. Phép đổi biến $s = \sin^2 \alpha$ cho $\mathbb{E}[g^2] = \frac2\pi \int_0^{\pi/2} \sin^4 \alpha \, d\alpha = \frac38$, nên phương sai là $\frac38 - \frac14$.
:::

Mật độ lớn nhất ở hai đầu (@fig:ctm-arcsine). Trong một trò chơi với đồng xu cân đối, lần hòa cuối cùng nhiều khả năng ở gần lúc bắt đầu hoặc gần lúc kết thúc.

::: figure fig:ctm-arcsine {fig=p4-ctm-arcsine width=1.0 panels=2}
(a) Năm quỹ đạo mô phỏng từ hạt giống numpy $27$, mỗi quỹ đạo có đánh dấu không điểm cuối cùng của nó trước $1$. (b) Không điểm cuối cùng trong $20000$ quỹ đạo mô phỏng với $100$ bước và bước cầu, chia thành $20$ lớp, so với mật độ arcsin.
:::

::: algorithm alg:ctm-last-zero (Không điểm cuối cùng)
Giữa hai giá trị cùng dấu, quỹ đạo có một không điểm với xác suất của @ex:ctm-bridge. Vậy bước chứa không điểm cuối cùng có đúng phân phối của nó.

```go file=examples/P4/ctmart/ctmart.go region=last
// LastZero cuts [0, 1] into n steps and returns the number k of the last step,
// from (k-1)/n to k/n, in which a Brownian path has a zero.
func LastZero(rng *rand.Rand, n int) (last int) {
    h := 1 / float64(n)
    x := 0.0
    for k := 1; k <= n; k++ {
        y := x + math.Sqrt(h)*rng.NormFloat64()
        if x*y <= 0 || Crosses(rng, -math.Abs(x), -math.Abs(y), 0, h) {
            last = k
        }
        x = y
    }
    return last
}
```
:::

::: lean alg:ctm-last-zero
:::

::: check chk:ctm-reflection
1. Hãy tính $\mathbb{P}(M_1 \ge 1, B_1 \le 0)$.
2. Với $t$ cố định, $M_t$ và $\lvert B_t \rvert$ có cùng phân phối. Hai quá trình $(M_t)$ và $(\lvert B_t \rvert)$ có cùng phân phối không?
3. Hãy tính $\mathbb{P}(g \le \frac14)$ và $\mathbb{P}(\frac14 < g \le \frac34)$.
:::
