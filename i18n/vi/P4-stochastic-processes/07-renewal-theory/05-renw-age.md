---
title: Tuổi, thời gian còn lại và nghịch lý kiểm tra
source: content/P4-stochastic-processes/07-renewal-theory/05-renw-age.md
source_hash: "d9917443"
translator: agent
reviewed_by: ""
---

Bóng đèn mà ta gặp tại thời điểm $t$ đã bao nhiêu tuổi? Khoảng cách phủ $t$ là $X_{N_t + 1}$. Nó tách thành hai phần và có độ dài $L_t$:
$$ A_t = t - S_{N_t} , \qquad R_t = S_{N_t + 1} - t , \qquad L_t = A_t + R_t = X_{N_t + 1} . $$ {#eq:renw-age}
*Tuổi* $A_t$ là thời gian kể từ lần đổi mới gần nhất, còn *thời gian còn lại* $R_t > 0$ là thời gian tới lần kế tiếp. @fig:renw-age vẽ cả hai như các hàm của $t$.

::: figure fig:renw-age {fig=p4-renw-age width=1.0 panels=2}
Tuổi (a) và thời gian còn lại (b) của bóng đèn trong chiếc đèn của @fig:renw-opening. Tuổi rơi về $0$ tại mỗi lần đổi mới. Thời gian còn lại nhảy lên bằng độ dài của khoảng cách mới.
:::

::: algorithm alg:renw-simulate (Mô phỏng một quá trình đổi mới)
Ta rút các khoảng cách cho tới khi tổng vượt quá $t$. Khoảng cách cuối cùng cho tuổi và thời gian còn lại tại thời điểm $t$.

```go file=examples/P4/renewal/renewal.go region=simulate
// Simulate returns the renewal times in (0, t], and the age and the residual life at the time t.
func Simulate(rng *rand.Rand, gap Law, t float64) (times []float64, age, residual float64) {
    last := 0.0
    for {
        next := last + gap(rng)
        if next > t {
            return times, t - last, next - t
        }
        times = append(times, next)
        last = next
    }
}
```
:::

::: lean alg:renw-simulate
:::

::: proposition prop:renw-age-limit (Phân phối giới hạn của tuổi và thời gian còn lại) {lean="none: chứng minh dựa vào định lý đổi mới then chốt, mà Lean chưa có"}
Cho phân phối của $X$ không có dạng lưới với $\mu < \infty$.

1. Với $a, r \ge 0$,
$$ \mathbb{P}(A_t > a, \ R_t > r) \to \frac1\mu \int_{a + r}^{\infty} \mathbb{P}(X > s) \, ds \quad \text{khi } t \to \infty . $$ {#eq:renw-joint}
Vậy cả $A_t$ và $R_t$ đều hội tụ theo phân phối tới phân phối có hàm mật độ $\mathbb{P}(X > s)/\mu$ trên $[0, \infty)$.
2. Với $x \ge 0$, ta có $\mathbb{P}(L_t \le x) \to \mathbb{E}\big[X \, \mathbf{1}_{\{X \le x\}}\big] / \mu$.
3. Nếu $\mathbb{E}[X^2] < \infty$ thì
$$ \mathbb{E}[A_t] \to \frac{\mathbb{E}[X^2]}{2\mu} , \qquad \mathbb{E}[R_t] \to \frac{\mathbb{E}[X^2]}{2\mu} , \qquad U(t) - \frac t\mu \to \frac{\mathbb{E}[X^2]}{2\mu^2} - 1 . $$ {#eq:renw-mean-residual}
:::

::: proof
Cho $g(a, x) \ge 0$ là một hàm đo được của một tuổi $a$ và độ dài $x > a$ của một khoảng cách, và đặt $Z(t) = \mathbb{E}[g(A_t, L_t)]$. Ta tách theo số $n$ các lần đổi mới tới $t$. Trên $\{S_n \le t < S_{n+1}\}$ ta có $A_t = t - S_n$ và $L_t = X_{n+1}$, và $X_{n+1}$ độc lập với $S_n$. Vậy
$$ Z(t) = \sum_{n=0}^{\infty} \mathbb{E}\big[z(t - S_n) \, \mathbf{1}_{\{S_n \le t\}}\big] , \qquad z(s) = \mathbb{E}\big[g(s, X) \, \mathbf{1}_{\{X > s\}}\big] , $$ {#eq:renw-age-z}
và đây chính là @eq:renw-solution. Trong mỗi trường hợp dưới đây, $z$ là hiệu của hai hàm như trong @lem:renw-dri-monotone, nên @thm:renw-key áp dụng được, và giới hạn là $\frac1\mu \int_0^\infty z(s) \, ds$.

1. Đặt $g(b, y) = 1$ nếu $b > a$ và $y - b > r$, và $g(b, y) = 0$ trong trường hợp còn lại. Khi đó $z(s) = \mathbf{1}_{\{s > a\}} \mathbb{P}(X > s + r)$. Đây là hàm giảm $\mathbb{P}(X > s + r)$ trừ đi hàm giảm $\mathbf{1}_{\{s \le a\}} \mathbb{P}(X > s + r)$, và $\int_0^\infty \mathbb{P}(X > s) \, ds = \mu$ hữu hạn. Tích phân của $z$ là $\int_{a + r}^\infty \mathbb{P}(X > s) \, ds$. Các trường hợp $r = 0$ và $a = 0$ cho hai phân phối, vì $R_t > 0$ và $\mathbb{P}(A_t > 0) \to 1$.
2. Đặt $g(b, y) = \mathbf{1}_{\{y \le x\}}$. Khi đó $z(s) = \mathbb{P}(s < X \le x)$ giảm theo $s$, và tích phân của nó là $\mathbb{E}[X \mathbf{1}_{\{X \le x\}}]$.
3. Với $g = x - a$ ta được $z(s) = \mathbb{E}[(X - s)^+]$, một hàm giảm có tích phân $\frac12 \mathbb{E}[X^2]$. Với $g = x$ ta được $z(s) = \mathbb{E}[X \mathbf{1}_{\{X > s\}}]$, một hàm giảm có tích phân $\mathbb{E}[X^2]$. Vậy $\mathbb{E}[L_t] \to \mathbb{E}[X^2]/\mu$, và đẳng thức $\mathbb{E}[A_t] = \mathbb{E}[L_t] - \mathbb{E}[R_t]$ cho giới hạn thứ nhất. Giới hạn thứ ba suy ra từ @eq:renw-count-residual.
:::

## Đọc kết quả

Phân phối giới hạn của $L_t$ có dạng đơn giản. Nếu $X$ có hàm mật độ $f$ thì giới hạn có hàm mật độ $x f(x)/\mu$. Một khoảng cách độ dài $x$ được gặp với xác suất tỉ lệ với $x$; đây là phân phối thiên lệch theo kích thước của $X$. Khi đó, theo @eq:renw-joint, điểm $t$ nằm đều trong khoảng cách: với độ dài $x$ cho trước, trong giới hạn tuổi có phân phối đều trên $[0, x]$ (@exr:renw-uniform-split).

Vì $\mathbb{E}[X^2] = \mu^2 + \sigma^2$ nên các giới hạn trong @eq:renw-mean-residual là
$$ \mathbb{E}[R_t] \to \frac\mu2 \Big( 1 + \frac{\sigma^2}{\mu^2} \Big) , \qquad \mathbb{E}[L_t] \to \mu + \frac{\sigma^2}{\mu} . $$ {#eq:renw-inspection}
Đây là nghịch lý kiểm tra cho một phân phối tổng quát. Thời gian chờ trung bình lớn hơn $\mu/2$, trừ khi các khoảng cách là hằng số. Nó bằng $\mu$ với các khoảng cách mũ, khi đó $\sigma = \mu$. Với các khoảng cách biến động nhiều hơn, nó dài hơn cả một khoảng cách trung bình.

::: example ex:renw-lamp-inspection (Bóng đèn trong chiếc đèn)
Với các tuổi thọ gamma, $\mu = 2$ và $\mathbb{E}[X^2] = 6$. Các giới hạn là $\mathbb{E}[A_t] \to \frac32$, $\mathbb{E}[R_t] \to \frac32$ và $\mathbb{E}[L_t] \to 3$, so với các giá trị mô phỏng $1.494$, $1.501$ và tổng của chúng $2.995$ trong Mục 7.1. Ngoài ra $U(t) - t/2 \to \frac68 - 1 = -\frac14$, chính là hằng số giữa $43.8$ và $43.55$.

Hàm mật độ thiên lệch theo kích thước là $\frac12 x \cdot x e^{-x}$, hàm mật độ gamma với tham số hình dạng $3$. Vậy bóng đèn mà ta gặp có đời sống gồm ba giai đoạn mũ chứ không phải hai (@fig:renw-inspection). Hàm mật độ giới hạn của thời gian còn lại là $\frac12 (1 + s) e^{-s}$.
:::

::: figure fig:renw-inspection {fig=p4-renw-inspection width=1.0 panels=2}
Bóng đèn điển hình và bóng đèn được gặp. (a) Biểu đồ tần suất đời sống của $20000$ bóng đèn mới, cùng hàm mật độ $x e^{-x}$. (b) Đời sống của các bóng đèn đang cháy tại thời điểm $50$ trong $20000$ chiếc đèn mô phỏng, cùng hàm mật độ thiên lệch theo kích thước $\frac12 x^2 e^{-x}$. Các đường nét đứt đánh dấu các trung bình $2$ và $3$.
:::

::: check chk:renw-age
1. Trong giới hạn, bóng đèn trong chiếc đèn có tuổi lớn hơn 1 với xác suất bao nhiêu?
2. Các khoảng cách có phân phối $\mathbb{P}(X > x) = (1 + x)^{-3}$ với $\mu = \frac12$. Hãy tìm phân phối giới hạn của $R_t$. Trung bình của nó có hữu hạn không?
3. Vì sao phân phối trong @prop:renw-age-limit phải không có dạng lưới? Hãy xét $A_t$ với các khoảng cách nguyên và $t$ nguyên.
:::
