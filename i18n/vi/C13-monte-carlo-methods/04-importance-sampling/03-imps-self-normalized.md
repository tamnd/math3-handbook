---
title: "Các hằng số chưa biết"
source: content/C13-monte-carlo-methods/04-importance-sampling/03-imps-self-normalized.md
source_hash: "b94357f1"
translator: agent
reviewed_by: ""
---

Trong thống kê Bayes, phân phối mục tiêu là một phân phối hậu nghiệm, và ta chỉ biết mật độ của nó sai khác một hằng số: $\pi = \pi_u/c$, với $\pi_u$ đã biết và $c = \int \pi_u \, d\lambda$ chưa biết. Khi đó ta không tính được trọng số $w = \pi/q$, nhưng tính được $w_u = \pi_u/q = c \, w$. Chia cho tổng các trọng số sẽ khử hằng số đó.

## Ước lượng

::: definition def:imps-self-normalized (Lấy mẫu quan trọng tự chuẩn hóa) {lean="none: Mathlib has no name for this estimator"}
Cho $w_u = c \, w$ với một hằng số $c > 0$ mà ta không cần biết, và cho $X_1, X_2, \dots$ độc lập với mật độ $q$. Ước lượng **lấy mẫu quan trọng tự chuẩn hóa** của $\theta = \pi(f)$ là

$$ \tilde{\theta}_n = \frac{\sum_{i=1}^{n} w_u(X_i) f(X_i)}{\sum_{i=1}^{n} w_u(X_i)} , $$

với $\tilde{\theta}_n = 0$ khi mẫu số bằng 0.
:::

Ước lượng không đổi khi ta nhân $w_u$ với một hằng số, nên ta có thể tính nó với bất kỳ bội nào của $w$. Nó là một trung bình có trọng số của các giá trị $f(X_i)$, với các trọng số đã chuẩn hóa $\bar{w}_i = w_u(X_i)/\sum_j w_u(X_j)$. Chương trình cũng trả về sai số chuẩn mà định lý tiếp theo biện minh.

```go file=examples/C13/impsamp/impsamp.go region=selfnorm
var sw, swf float64
for i, w := range ws {
    sw += w
    swf += w * fs[i]
}
est = swf / sw
var s2 float64
for i, w := range ws {
    d := w * (fs[i] - est)
    s2 += d * d
}
se = math.Sqrt(s2) / sw
```

## Tính vững và phân phối giới hạn

::: theorem thm:imps-self-normalized (Lấy mẫu quan trọng tự chuẩn hóa) {lean="none: the strong law is ProbabilityTheory.strong_law_ae; the statement is not in Mathlib"}
Giả sử $q(x) > 0$ với $\lambda$-hầu hết mọi $x$ có $\pi(x) > 0$.

1. Nếu $\pi(\lvert f \rvert) < \infty$, thì $\tilde{\theta}_n \to \theta$ hầu chắc chắn.
2. Nếu $\mathbb{E}_q[w^2(1 + f^2)] < \infty$, thì $\sqrt{n}(\tilde{\theta}_n - \theta)$ hội tụ theo phân phối tới $\mathcal{N}(0, \tau^2)$, với

   $$ \tau^2 = \frac{\mathbb{E}_q[w_u^2 (f - \theta)^2]}{(\mathbb{E}_q w_u)^2} = \int_{\{q > 0\}} \frac{(f - \theta)^2 \pi^2}{q} \, d\lambda . $$ {#eq:imps-sn-variance}
:::

::: proof
*Kế hoạch.* Viết sai số thành tỉ số của hai trung bình, dùng luật mạnh số lớn cho mẫu số và định lý giới hạn trung tâm cho tử số, rồi nối chúng bằng bổ đề Slutsky.

*Tỉ số.* Đặt $A_i = w_u(X_i)(f(X_i) - \theta)$ và $B_i = w_u(X_i)$, với các trung bình $\bar{A}_n$ và $\bar{B}_n$. Giả thiết về $q$ là giả thiết của @prop:imps-unbiased với mọi $f$. Với $f = 1$, nó cho $\mathbb{E} B_1 = c \int \pi \, d\lambda = c$. Với $f$ và $1$, nó cho $\mathbb{E} A_1 = c(\theta - \theta) = 0$, và $\mathbb{E} \lvert A_1 \rvert \le c(\pi(\lvert f \rvert) + \lvert \theta \rvert) < \infty$. Trên biến cố $\{\bar{B}_n > 0\}$,

$$ \tilde{\theta}_n - \theta = \frac{\sum_i w_u(X_i)(f(X_i) - \theta)}{\sum_i w_u(X_i)} = \frac{\bar{A}_n}{\bar{B}_n} . $$

*Phần 1.* Các $A_i$ độc lập và có cùng một phân phối, và các $B_i$ cũng vậy. Theo luật mạnh số lớn (@prop:slaw-iid-truncation), $\bar{A}_n \to 0$ và $\bar{B}_n \to c > 0$ hầu chắc chắn. Vậy hầu chắc chắn $\bar{B}_n > 0$ với mọi $n$ đủ lớn, và khi đó $\tilde{\theta}_n - \theta = \bar{A}_n/\bar{B}_n \to 0$.

*Phần 2.* Bây giờ $\mathbb{E} A_1^2 = c^2 \mathbb{E}_q[w^2 (f - \theta)^2] \le 2c^2 \mathbb{E}_q[w^2 (f^2 + \theta^2)] < \infty$. Nếu $\mathbb{E} A_1^2 > 0$, định lý giới hạn trung tâm (@thm:chf-clt) cho $\sqrt{n}\bar{A}_n \Rightarrow \mathcal{N}(0, \mathbb{E} A_1^2)$. Nếu $\mathbb{E} A_1^2 = 0$, thì $A_i = 0$ hầu chắc chắn và $\sqrt{n}\bar{A}_n = 0$, nên điều đó vẫn đúng với khối lượng điểm $\mathcal{N}(0, 0)$ tại 0. Đặt $Y_n = \bar{B}_n$ trên $\{\bar{B}_n > 0\}$ và $Y_n = c$ ở những nơi khác. Khi đó $Y_n \to c$ hầu chắc chắn, nên cũng theo xác suất. Bổ đề Slutsky (@thm:wconv-slutsky) cho

$$ \frac{\sqrt{n}\bar{A}_n}{Y_n} \Rightarrow \mathcal{N}\Big(0, \frac{\mathbb{E} A_1^2}{c^2}\Big) . $$

Biến $D_n = \sqrt{n}(\tilde{\theta}_n - \theta) - \sqrt{n}\bar{A}_n/Y_n$ bằng 0 ngoài $\{\bar{B}_n = 0\}$, và $\mathbb{P}(\bar{B}_n = 0) \to 0$ theo phần 1. Vậy $D_n \to 0$ theo xác suất, và bổ đề Slutsky một lần nữa cho $\sqrt{n}(\tilde{\theta}_n - \theta) \Rightarrow \mathcal{N}(0, \mathbb{E} A_1^2/c^2)$. Cuối cùng $\mathbb{E} A_1^2/c^2 = \mathbb{E}_q[w^2(f - \theta)^2]$, và theo mật độ $q$ của $X_1$, đây là tích phân trong @eq:imps-sn-variance.
:::

Chứng minh không cần giới hạn đồng thời của $(\bar{A}_n, \bar{B}_n)$: mẫu số dần tới một hằng số, và bổ đề Slutsky làm phần còn lại. @exr:imps-joint-limit tính giới hạn đồng thời bằng mô phỏng. Chương trình ước lượng $\tau^2$ bằng $n \sum_i w_u(X_i)^2 (f(X_i) - \tilde{\theta}_n)^2/(\sum_i w_u(X_i))^2$, và sai số chuẩn của nó là $\tau/\sqrt{n}$, với giá trị ước lượng này thay cho $\tau$.

Giả thiết về giá ở đây mạnh hơn giả thiết trong @prop:imps-unbiased. Mẫu số ước lượng $\int \pi \, d\lambda$, nên $q$ phải phủ toàn bộ giá của $\pi$, cả những nơi $f = 0$.

## Độ chệch

Tỉ số của hai trung bình không chệch thì không phải là không chệch. @exr:imps-bias-two cho một ví dụ với $n = 2$. Độ chệch có cấp $1/n$, và nó nhỏ so với sai số $\tau/\sqrt{n}$.

::: proposition prop:imps-bias (Độ chệch của ước lượng tự chuẩn hóa) {lean="none: not in Mathlib"}
Giả sử $q > 0$ ở mọi nơi mà $\pi > 0$, và $\lvert f \rvert \le K$ và $w \le M$ trên $\{q > 0\}$. Khi đó

$$ \lvert \mathbb{E} \tilde{\theta}_n - \theta \rvert \le \frac{\lvert \mathbb{E}_q[w^2(f - \theta)] \rvert + 2K \operatorname{Var}_q w}{n} \le \frac{2K(2M - 1)}{n} . $$
:::

::: proof
Ước lượng không đổi nếu ta thay $w_u$ bằng $w$, nên ta lấy $c = 1$. Khi đó $\mathbb{E} B_1 = 1$, và $1 \le \mathbb{E}_q w^2 \le M$. Đặt $R = \tilde{\theta}_n - \theta$. Ta khẳng định rằng

$$ R = \bar{A}_n - \bar{A}_n (\bar{B}_n - 1) + R \, (\bar{B}_n - 1)^2 . $$

Trên $\{\bar{B}_n > 0\}$, $R = \bar{A}_n/\bar{B}_n$, và vế phải là $\bar{A}_n (\bar{B}_n - \bar{B}_n(\bar{B}_n - 1) + (\bar{B}_n - 1)^2)/\bar{B}_n = \bar{A}_n/\bar{B}_n$. Trên $\{\bar{B}_n = 0\}$, mọi $w(X_i)$ đều bằng 0, nên $\bar{A}_n = 0$, và cả hai vế đều bằng $R$.

Lấy kỳ vọng. $\mathbb{E}\bar{A}_n = 0$. Vì các cặp $(A_i, B_i)$ độc lập và $\mathbb{E} A_i = 0$, chỉ các số hạng với $i = j$ còn lại trong

$$ \mathbb{E}[\bar{A}_n(\bar{B}_n - 1)] = \frac{1}{n^2} \sum_{i, j} \mathbb{E}[A_i (B_j - 1)] = \frac{1}{n} \mathbb{E}[A_1 B_1] = \frac{1}{n} \mathbb{E}_q[w^2(f - \theta)] . $$

Ước lượng $\tilde{\theta}_n$ là một trung bình có trọng số của các giá trị trong $[-K, K]$, hoặc bằng 0, nên $\lvert R \rvert \le 2K$, và $\mathbb{E}(\bar{B}_n - 1)^2 = \operatorname{Var}_q w/n$. Điều này cho cận thứ nhất. Với cận thứ hai, $\lvert \mathbb{E}_q[w^2(f - \theta)] \rvert \le 2K \mathbb{E}_q w^2 \le 2KM$ và $\operatorname{Var}_q w = \mathbb{E}_q w^2 - 1 \le M - 1$.
:::

## Kỳ vọng của một phân phối hậu nghiệm

Cho tham số $t$ có phân phối tiên nghiệm Cauchy, với mật độ tỉ lệ với $1/(1 + t^2)$, và cho một quan sát $y = 3$ có phân phối $\mathcal{N}(t, 1)$. Mật độ hậu nghiệm tỉ lệ với $\varphi(3 - t)/(1 + t^2)$, và ta không biết hằng số của nó dưới dạng đóng. Lấy phân phối đề xuất $q = \mathcal{N}(3, 1)$. Khi đó $w_u(t) = 1/(1 + t^2)$, không quá 1, và trọng số đã chuẩn hóa là $w = w_u/0.136301$. Chương trình tính kỳ vọng hậu nghiệm chính xác $2.285139$ bằng cầu phương, và $\tau = 1.67509$ từ @eq:imps-sn-variance.

| $n$ | $\tilde{\theta}_n$ | sai số chuẩn | sai số chia cho sai số chuẩn |
| --- | --- | --- | --- |
| $10^2$ | $2.09929$ | $0.16977$ | $1.09$ |
| $10^4$ | $2.28365$ | $0.01653$ | $0.09$ |

Các lần chạy dùng hạt giống $(2026, 6)$. Sai số chuẩn ước lượng được tại $n = 10^4$ gần với $\tau/\sqrt{n} = 0.01675$. Phân phối tiên nghiệm kéo kỳ vọng từ $y = 3$ về phía 0, và chính các trọng số $1/(1 + t^2)$ thực hiện việc kéo này.

::: pitfall pit:imps-sn-error-bar (Thanh sai số sai)
Độ lệch chuẩn mẫu của các số hạng $w_u(X_i) f(X_i)$ không phải là thanh sai số đúng cho $\tilde{\theta}_n$. Nó bỏ qua mẫu số ngẫu nhiên và phụ thuộc vào thang đo chưa biết của $w_u$. Hãy dùng $\tau$ của @eq:imps-sn-variance, trong đó các trọng số nhân với $f - \theta$, tức là $f$ được định tâm tại $\theta$.
:::

::: check chk:imps-self-normalized

1. Chỉ ra rằng $\tilde{\theta}_n$ cho giá trị chính xác khi $f$ là hằng số, với mọi $n$ có $\sum_i w_u(X_i) > 0$.
2. Khi $q = \pi$, $\tau^2$ bằng bao nhiêu?
3. Trong ví dụ về phân phối hậu nghiệm, vì sao $\mathbb{E}_q[w^2(1 + f^2)]$ hữu hạn?
:::
