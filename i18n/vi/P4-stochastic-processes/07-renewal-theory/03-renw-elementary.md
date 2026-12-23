---
title: Định lý đổi mới sơ cấp
source: content/P4-stochastic-processes/07-renewal-theory/03-renw-elementary.md
source_hash: "2d64c608"
translator: agent
reviewed_by: ""
---

Sự hội tụ hầu chắc chắn của $N_t / t$ tự nó không cho giới hạn của các trung bình $U(t)/t$. Đẳng thức Wald cho giới hạn đó.

::: theorem thm:renw-elementary (Định lý đổi mới sơ cấp) {lean="none: chứng minh kết hợp luật mạnh số lớn với đẳng thức Wald và trường hợp kỳ vọng vô hạn, một lập luận dài mà Lean chưa có"}
Với mọi quá trình đổi mới, $\dfrac{U(t)}{t} \to \dfrac1\mu$ khi $t \to \infty$. Đây là **định lý đổi mới sơ cấp**, và nó cũng đúng khi $\mu = \infty$.
:::

::: proof
*Cận dưới.* Cho $\mu < \infty$. Vì $S_{N_t + 1} > t$ nên @eq:renw-wald cho $\mu (U(t) + 1) > t$. Vậy $U(t)/t > 1/\mu - 1/t$, và $\liminf U(t)/t \ge 1/\mu$. Khi $\mu = \infty$, cận này là hiển nhiên.

*Cận trên.* Khoảng cách chứa $t$ có thể dài, nên ta cắt cụt các khoảng cách. Cho $c > 0$, và đặt $X_n^c = \min(X_n, c)$ với kỳ vọng $\mu_c \in (0, c]$. Đây là các khoảng cách của một quá trình đổi mới $(S_n^c)$ với các số đếm $N_t^c$ và hàm đổi mới $U^c$. Khoảng cách ngắn hơn cho nhiều lần đổi mới hơn, nên $N_t \le N_t^c$. Lần đổi mới sau $t$ đến muộn nhất là $c$ sau $t$, vì $S^c_{N^c_t} \le t$. Theo @eq:renw-wald cho các khoảng cách cắt cụt, $\mu_c \, (U^c(t) + 1) = \mathbb{E}[S^c_{N^c_t + 1}] \le t + c$. Vậy $U(t) \le U^c(t) \le (t + c)/\mu_c$ và $\limsup U(t)/t \le 1/\mu_c$ với mọi $c$. Khi $c \to \infty$, ta có $\mu_c \to \mu$ theo định lý hội tụ đơn điệu.
:::

Trong @fig:renw-function, hiệu $U(t) - t/\mu$ có một giới hạn. Để thấy điều này, ta cần một phương trình cho $U$.

## Phương trình đổi mới

Hãy nhìn vào khoảng cách đầu tiên. Nếu $X_1 > t$ thì $N_t = 0$. Nếu $X_1 = x \le t$ thì $N_t$ bằng $1$ cộng với số đếm đến thời điểm $t - x$ của quá trình bắt đầu tại $X_1$, và quá trình này có cùng phân phối. Với hàm phân phối $F$ của $X$, ta được
$$ U(t) = F(t) + \mathbb{E}\big[U(t - X) \, \mathbf{1}_{\{X \le t\}}\big] . $$ {#eq:renw-function-equation}
Nhiều trung bình khác cũng thỏa mãn một phương trình như vậy. Một **phương trình đổi mới** cho một hàm cho trước $z : [0, \infty) \to \mathbb{R}$ là
$$ Z(t) = z(t) + \mathbb{E}\big[Z(t - X) \, \mathbf{1}_{\{X \le t\}}\big] \quad (t \ge 0) . $$ {#eq:renw-equation}
Ẩn là hàm $Z$. Một hàm trên $[0, \infty)$ là *bị chặn địa phương* nếu nó bị chặn trên mỗi khoảng $[0, t]$.

::: proposition prop:renw-equation (Phương trình đổi mới) {lean="none: tính duy nhất nghiệm của phương trình đổi mới cần các lũy thừa tích chập của phân phối khoảng cách, mà Lean chưa có"}
Cho $z$ đo được và bị chặn địa phương. Khi đó @eq:renw-equation có đúng một nghiệm đo được, bị chặn địa phương, và nghiệm đó là
$$ Z(t) = \mathbb{E}\Big[\sum_{n=0}^{N_t} z(t - S_n)\Big] . $$ {#eq:renw-solution}
:::

::: proof
Cố định $T > 0$ và đặt $B = \sup_{[0, T]} |z|$. Với $t \le T$, tổng trong @eq:renw-solution có $N_t + 1$ số hạng, mỗi số hạng có độ lớn không quá $B$. Vậy $|Z(t)| \le B (1 + U(T))$, và $Z$ bị chặn địa phương.

*Đó là một nghiệm.* Số hạng ứng với $n = 0$ là $z(t)$. Các số hạng khác chỉ xuất hiện khi $X_1 \le t$. Khi biết $X_1 = x \le t$, các thời điểm $S_n - X_1$ với $n \ge 1$ tạo thành một quá trình đổi mới có cùng phân phối, nên trung bình của các số hạng khác là $Z(t - x)$. Lấy tích phân theo phân phối của $X_1$.

*Chỉ có một nghiệm.* Gọi $D$ là hiệu của hai nghiệm bị chặn địa phương. Hàm này thỏa mãn $D(t) = \mathbb{E}[D(t - X) \mathbf{1}_{\{X \le t\}}]$. Ta áp dụng điều này $n$ lần, mỗi lần với một khoảng cách độc lập mới, và được $D(t) = \mathbb{E}[D(t - S_n) \mathbf{1}_{\{S_n \le t\}}]$. Vậy $|D(t)| \le \sup_{[0, t]} |D| \cdot \mathbb{P}(S_n \le t)$, và vế phải tiến tới $0$ khi $n \to \infty$. Vậy $D = 0$.
:::

Nếu $X$ có hàm mật độ $f$ thì phương trình có dạng $Z(t) = z(t) + \int_0^t Z(t - s) f(s) \, ds$. Trên một lưới, giá trị tại $t = mh$ chỉ phụ thuộc vào các giá trị trước nó.

::: algorithm alg:renw-equation (Giải một phương trình đổi mới trên một lưới)
Tích phân được thay bằng công thức hình thang. Ẩn $Z(mh)$ xuất hiện trong số hạng với $s = 0$ và được chuyển sang vế trái. Chi phí có cấp $n^2$.

```go file=examples/P4/renewal/renewal.go region=equation
// Equation solves Z(t) = z(t) + (integral of Z(t-s) f(s) over 0 < s < t) at the times 0, h, ..., nh, where f is the
// density of the gaps.
func Equation(z, f func(float64) float64, h float64, n int) []float64 {
    Z, d := make([]float64, n+1), make([]float64, n+1)
    for j := range d {
        d[j] = f(float64(j) * h)
    }
    Z[0] = z(0)
    for m := 1; m <= n; m++ {
        sum := Z[0] * d[m] / 2
        for j := 1; j < m; j++ {
            sum += Z[m-j] * d[j]
        }
        Z[m] = (z(float64(m)*h) + h*sum) / (1 - h*d[0]/2)
    }
    return Z
}
```
:::

::: lean alg:renw-equation
:::

Với các khoảng cách mũ có trung bình $1$, nghiệm là $U(t) = t$. Với bước $h = 0.0025$, chương trình chính xác đến sai số $4 \cdot 10^{-5}$ trên $[0, 10]$. Với chiếc đèn, các sai số ứng với $h = 0.1$, $0.05$ và $0.01$ là $0.0124$, $0.0031$ và $0.00012$, nên chúng giảm như $h^2$.

## Dao động của số đếm

Định lý giới hạn trung tâm cho $S_n$ cho một định lý tương tự cho $N_t$, nhờ @eq:renw-inverse.

::: corollary cor:renw-clt-counts (Định lý giới hạn trung tâm cho số lần đổi mới) {lean="none: phép chuyển từ định lý giới hạn trung tâm cho các thời điểm đổi mới sang số lần đổi mới là dài và Lean chưa có"}
Cho $0 < \sigma^2 = \operatorname{Var}(X) < \infty$. Khi đó, khi $t \to \infty$,
$$ \frac{N_t - t/\mu}{\sqrt{\sigma^2 t / \mu^3}} \to N(0, 1) \quad \text{theo phân phối.} $$
:::

::: proof
Cố định $u \in \mathbb{R}$, và gọi $n = n(t)$ là số nguyên nhỏ nhất với $n \ge t/\mu + u \sqrt{\sigma^2 t / \mu^3}$. Với $t$ lớn, số này dương. Tỉ số trong hệ quả nhỏ hơn $u$ khi và chỉ khi $N_t < n$, tức là $S_n > t$, vì $N_t$ là một số nguyên. Ta có $n = t/\mu + u \sqrt{\sigma^2 t/\mu^3} + O(1)$, nên $n \sim t/\mu$ và
$$ \frac{t - n \mu}{\sigma \sqrt n} = \frac{- u \, \sigma \sqrt{t/\mu} + O(1)}{\sigma \sqrt n} \to -u . $$
Theo định lý giới hạn trung tâm (@thm:clt), các hàm phân phối của $(S_n - n \mu)/(\sigma \sqrt n)$ hội tụ về hàm phân phối của $N(0, 1)$. Chúng hội tụ đều, vì giới hạn $\Phi$ liên tục. Vậy
$$ \mathbb{P}(S_n > t) = \mathbb{P}\Big( \frac{S_n - n \mu}{\sigma \sqrt n} > \frac{t - n \mu}{\sigma \sqrt n} \Big) \to 1 - \Phi(-u) = \Phi(u) . $$
Đây là sự hội tụ của $\mathbb{P}(\text{tỉ số} < u)$ với mỗi $u$. Vì $\Phi$ liên tục nên ta có hội tụ theo phân phối.
:::

Với chiếc đèn, $\sigma^2 = 2$ và $\mu = 2$, nên $N_t$ có phương sai gần $t/4$. Trong mười năm, chiếc đèn cần $43.6$ bóng mới với độ lệch chuẩn $\sqrt{21.9} \approx 4.7$. Một kho $52$ bóng là đủ với xác suất khoảng $0.97$ (@exr:renw-stock).

::: check chk:renw-elementary
1. Đặt $Z(t) = \mathbb{P}(N_t \text{ chẵn})$. Hãy tìm một phương trình cho $Z$ có dạng @eq:renw-equation, với các khoảng cách $X_1 + X_2$. Hãy lấy điều kiện theo lần đổi mới thứ hai.
2. Chứng minh cận trên trong @thm:renw-elementary thất bại ở đâu nếu ta không cắt cụt các khoảng cách?
3. Các khoảng cách có phân phối đều trên $[0, 1]$. Với $t \le 1$, hãy giải @eq:renw-function-equation. Gợi ý: hãy lấy đạo hàm.
:::
