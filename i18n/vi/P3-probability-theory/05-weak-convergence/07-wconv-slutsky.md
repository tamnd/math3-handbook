---
title: Bổ đề Slutsky và khoảng cách giữa các phân phối
source: content/P3-probability-theory/05-weak-convergence/07-wconv-slutsky.md
source_hash: "e9f225a0"
translator: agent
reviewed_by: ""
---

Trong thống kê, ta thường chia một tổng đã chuẩn hóa cho một ước lượng của thang đo của nó. Tổng đó tiến theo phân phối tới một biến chuẩn, còn ước lượng tiến theo xác suất tới một hằng số. **Bổ đề Slutsky** nói rằng khi đó thương tiến theo phân phối như thể ước lượng chính là hằng số đó. Nửa sau của mục này đo hai phân phối cách nhau bao xa, bằng một khoảng cách tiến tới $0$ khi và chỉ khi có hội tụ yếu.

## Thống kê t

::: example ex:wconv-t-statistic (Chia cho độ lệch chuẩn mẫu)
Cho $X_1, \ldots, X_n$ độc lập cùng phân phối chuẩn tắc, với trung bình mẫu $\bar X_n$ và phương sai mẫu $s_n^2 = \frac{1}{n-1} \sum_{i=1}^n (X_i - \bar X_n)^2$. Thống kê t là
$$ T_n = \frac{\sqrt{n} \, \bar X_n}{s_n} . $$ {#eq:wconv-t}
Tử số có đúng phân phối chuẩn tắc, và $s_n \to 1$. Chương trình Go rút $10^5$ giá trị của $T_n$ với hạt giống $7$ và đếm tỉ lệ các giá trị có $|T_n| > 1.96$:

| $n$ | $5$ | $30$ | $200$ | giới hạn |
| --- | --- | --- | --- | --- |
| $\mathbb{P}(\lvert T_n \rvert > 1.96)$ | $0.1220$ | $0.0598$ | $0.0522$ | $0.0500$ |

Với $n$ nhỏ, ước lượng $s_n$ đôi khi nhỏ hơn $1$ rất nhiều, và $T_n$ có đuôi nặng hơn $Z$. Khi $n$ tăng, tỉ lệ này giảm xuống $\mathbb{P}(|Z| > 1.96) = 0.05$. @fig:wconv-slutsky cho thấy các biểu đồ tần suất.
:::

::: figure fig:wconv-slutsky {fig=p3-wconv-slutsky width=1.0 panels=3}
Biểu đồ tần suất của $20000$ giá trị của thống kê t @eq:wconv-t tính từ $n$ giá trị chuẩn tắc (hạt giống $3$), so với hàm mật độ chuẩn tắc (nét đứt). (a) $n = 5$. (b) $n = 30$. (c) $n = 200$. Chú thích của mỗi hình cho tỉ lệ các giá trị có $\lvert T_n \rvert > 1.96$.
:::

## Bổ đề Slutsky

::: theorem thm:wconv-slutsky (Bổ đề Slutsky)
Với mỗi $n$, cho $X_n$ và $Y_n$ là các biến ngẫu nhiên trên cùng một không gian xác suất. Giả sử $X_n \Rightarrow X$, và $Y_n \to c$ theo xác suất với một hằng số $c$. Khi đó $(X_n, Y_n) \Rightarrow (X, c)$ trong $\mathbb{R}^2$. Nói riêng
$$ X_n + Y_n \Rightarrow X + c, \qquad X_n Y_n \Rightarrow c X, \qquad X_n / Y_n \Rightarrow X / c \ \text{ nếu } c \ne 0 . $$ {#eq:wconv-slutsky}
:::

::: proof
Ta dùng dạng (2) của @thm:wconv-portmanteau trên $\mathbb{R}^2$ với mêtric Euclid. Cho $f$ bị chặn bởi $M$ và Lipschitz với hằng số $C$. Khi đó
$$ \big| \mathbb{E}[f(X_n, Y_n)] - \mathbb{E}[f(X_n, c)] \big| \le \mathbb{E}\big[\min(2M, C |Y_n - c|)\big] \le C \varepsilon + 2M \, \mathbb{P}(|Y_n - c| > \varepsilon) $$
với mỗi $\varepsilon > 0$. Số hạng cuối tiến tới $0$. Hàm $x \mapsto f(x, c)$ bị chặn và liên tục trên $\mathbb{R}$, nên $\mathbb{E}[f(X_n, c)] \to \mathbb{E}[f(X, c)]$. Gộp lại, $\limsup_n |\mathbb{E}[f(X_n, Y_n)] - \mathbb{E}[f(X, c)]| \le C \varepsilon$ với mỗi $\varepsilon > 0$, nên giới hạn bằng $0$.

Ba giới hạn @eq:wconv-slutsky suy ra từ @thm:wconv-mapping, như trong @ex:wconv-quotient. Với thương, đường thẳng $\{y = 0\}$ có khối lượng $0$ dưới phân phối của $(X, c)$ khi $c \ne 0$.
:::

::: lean thm:wconv-slutsky
:::

Bổ đề cần một giới hạn là hằng số. Nếu $Y_n \Rightarrow Y$ với một biến ngẫu nhiên $Y$, cặp đó không nhất thiết hội tụ, như @pit:wconv-marginals cho thấy.

::: example ex:wconv-t-general (Thống kê t cho mọi phân phối có phương sai)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với kỳ vọng $\mu$ và phương sai $\sigma^2 \in (0, \infty)$, không có điều kiện nào khác trên phân phối. Khi đó $\sqrt{n}(\bar X_n - \mu)/\sigma \Rightarrow Z$ theo @thm:clt. Phương sai mẫu là
$$ s_n^2 = \frac{n}{n-1} \Big( \frac{1}{n} \sum_{i=1}^n X_i^2 - \bar X_n^2 \Big) , $$
và theo luật mạnh (@prop:slaw-iid-truncation), hai trung bình này tiến hầu chắc chắn tới $\sigma^2 + \mu^2$ và $\mu$. Vậy $s_n \to \sigma$ hầu chắc chắn, và do đó theo xác suất. Theo @thm:wconv-slutsky với $Y_n = s_n / \sigma$,
$$ \frac{\sqrt{n} \, (\bar X_n - \mu)}{s_n} \Rightarrow Z . $$
Đây là lý do khoảng $\bar X_n \pm 1.96 \, s_n / \sqrt{n}$ phủ $\mu$ với xác suất tiến tới $0.95$ với mọi phân phối có phương sai hữu hạn.
:::

## Khoảng cách Lévy

Khoảng cách Kolmogorov $\sup_x |F_n(x) - F(x)|$ giữa hai hàm phân phối là lựa chọn tự nhiên đầu tiên, và @prop:berry-esseen chặn nó trong định lý giới hạn trung tâm. Nhưng nó không phù hợp với hội tụ yếu. Cho $F_n$ là hàm phân phối của $\delta_{1/n}$ và $F$ là hàm phân phối của $\delta_0$. Khi đó $\delta_{1/n} \Rightarrow \delta_0$, nhưng $F_n(0) = 0$ và $F(0) = 1$, nên khoảng cách Kolmogorov bằng $1$ với mọi $n$. Dịch một nguyên tử đi một chút là một thay đổi nhỏ của phân phối, và khoảng cách phải xem nó là nhỏ.

::: definition def:wconv-levy-distance (Khoảng cách Lévy)
*Khoảng cách Lévy* giữa hai hàm phân phối $F$ và $G$ trên $\mathbb{R}$ là
$$ L(F, G) = \inf \big\{ \varepsilon > 0 : F(x - \varepsilon) - \varepsilon \le G(x) \le F(x + \varepsilon) + \varepsilon \text{ với mọi } x \in \mathbb{R} \big\} . $$ {#eq:wconv-levy}
:::

::: lean def:wconv-levy-distance
:::

Điều kiện này nói rằng đồ thị của $G$, với các bước nhảy được lấp bằng các đoạn thẳng đứng, nằm trong một dải quanh đồ thị của $F$. Dải này rộng $\varepsilon$ theo hướng $x$ và cao $\varepsilon$ theo hướng $y$. Vậy $L(F, G)$ là cạnh của hình vuông lớn nhất nằm vừa giữa hai đồ thị dọc theo một đường chéo có hệ số góc $-1$, như trong @fig:wconv-levy-distance. Điều kiện chỉ yếu đi khi $\varepsilon$ tăng, và nó đúng với $\varepsilon = 1$, nên $0 \le L(F, G) \le 1$. Nó đối xứng theo $F$ và $G$: bất đẳng thức bên phải với mọi $x$ chính là bất đẳng thức bên trái khi đổi chỗ $F$ và $G$, tại điểm $x + \varepsilon$.

Với $\delta_0$ và $\delta_a$, $0 < a \le 1$, khoảng cách Lévy bằng $a$, nên $L(F_n, F) = 1/n$ ở trên.

::: figure fig:wconv-levy-distance {fig=p3-wconv-levy-distance width=1.0 panels=2}
Khoảng cách Lévy như một hình vuông giữa hai đồ thị. (a) Hàm phân phối chuẩn và phép dịch của nó đi $1$, với một hình vuông cạnh $L = 0.2808$ giữa chúng. (b) Hàm phân phối của số đếm nhị thức chuẩn hóa với $n = 10$ và $p = 0.3$ nằm trong dải $\Phi(x - L) - L$, $\Phi(x + L) + L$ (nét đứt), với $L = 0.1070$.
:::

Hai khoảng cách này dễ tính khi $G$ là một phân phối lưới và $F$ liên tục. Giữa hai nguyên tử, $G$ là hằng số, nên chỉ cần kiểm tra tại mỗi nguyên tử và tại các điểm ngay bên trái nó.

::: algorithm alg:wconv-kolmogorov-distance (Khoảng cách Kolmogorov của một phân phối lưới) {lean="none: được các phép thử Go kiểm tra"}
Đi qua các nguyên tử theo thứ tự. Tại mỗi nguyên tử, so sánh $F$ với $G$ ngay bên trái bước nhảy và tại bước nhảy.

```go file=examples/P3/weakconv/weakconv.go region=kolmogorov
d, cum := 0.0, 0.0
for i, x := range l.X {
    f := F(x)
    d = max(d, math.Abs(f-cum)) // just before the jump: G(x-) = cum
    cum += l.P[i]
    d = max(d, math.Abs(f-cum)) // at the jump: G(x) = cum
}
return d
```
:::

::: algorithm alg:wconv-levy-distance (Khoảng cách Lévy bằng phương pháp chia đôi) {lean="none: được các phép thử Go kiểm tra"}
Điều kiện của @eq:wconv-levy không đúng tại $\varepsilon = 0$ với hai phân phối khác nhau và đúng tại $\varepsilon = 1$, và nó chỉ yếu đi khi $\varepsilon$ tăng. Vậy phương pháp chia đôi theo $\varepsilon$ tìm được $L$, và $60$ vòng cho giá trị đó với độ chính xác của số dấu phẩy động. Phép kiểm tra chạy qua các nguyên tử của $G$ và các điểm ngay bên trái chúng.

```go file=examples/P3/weakconv/weakconv.go region=levy
lo, hi := 0.0, 1.0 // the condition fails at lo and holds at hi
for range 60 {
    mid := (lo + hi) / 2
    if LevyHolds(F, G, xs, mid) {
        hi = mid
    } else {
        lo = mid
    }
}
return hi
```
:::

::: example ex:wconv-distances (Hai khoảng cách cho số đếm nhị thức)
Với số đếm nhị thức chuẩn hóa có tham số $p$, so với phân phối chuẩn, chương trình Go cho khoảng cách Kolmogorov $K_n$ và khoảng cách Lévy $L_n$:

| $n$ | $10$ | $100$ | $1000$ | $10^4$ |
| --- | --- | --- | --- | --- |
| $K_n$, $p = 0.5$ | $0.12305$ | $0.03979$ | $0.01261$ | $0.00399$ |
| $L_n$, $p = 0.5$ | $0.08799$ | $0.02845$ | $0.00902$ | $0.00285$ |
| $K_n$, $p = 0.3$ | $0.14961$ | $0.04912$ | $0.01559$ | $0.00493$ |
| $L_n$, $p = 0.3$ | $0.10700$ | $0.03512$ | $0.01115$ | $0.00353$ |

Cả hai giảm như $1/\sqrt{n}$. Với $p = 0.5$, $\sqrt{n} \, K_n \to 0.3989 = 1/\sqrt{2\pi}$: sai số lớn nhất bằng một nửa bước nhảy ở giữa, có độ cao khoảng $0.7979/\sqrt{n}$. Cận Berry-Esseen của @prop:berry-esseen là $0.4748/\sqrt{n}$ với $p = 0.5$, vì khi đó $\rho = \sigma^3$, và $0.601/\sqrt{n}$ với $p = 0.3$. Các giá trị thật $0.3989/\sqrt{n}$ và $0.4933/\sqrt{n}$ không thấp hơn bao nhiêu. Khoảng cách Lévy nhỏ hơn với hệ số khoảng $0.71$, vì dải của nó cũng cho phép dịch theo $x$, và một bước nhảy dốc của $G$ nằm vừa trong một dải hẹp.

Với hai phân phối chuẩn $N(0, 1)$ và $N(a, 1)$, khoảng cách Lévy bằng $0.1420$ khi $a = 0.5$ và $0.2808$ khi $a = 1$. Các khoảng cách Kolmogorov là $0.1974$ và $0.3829$.
:::

## Một mêtric cho hội tụ yếu

::: definition def:wconv-levy-prokhorov (Khoảng cách Lévy-Prokhorov)
Cho $(S, d)$ là một không gian mêtric. Với một tập $A \subseteq S$ và $\varepsilon > 0$, đặt $A^\varepsilon = \{x : d(x, A) < \varepsilon\}$. **Mêtric Lévy-Prokhorov**, hay khoảng cách Lévy-Prokhorov, giữa hai phân phối $\mu$ và $\nu$ trên $S$ là
$$ \pi(\mu, \nu) = \inf \big\{ \varepsilon > 0 : \mu(A) \le \nu(A^\varepsilon) + \varepsilon \text{ và } \nu(A) \le \mu(A^\varepsilon) + \varepsilon \text{ với mọi tập Borel } A \big\} . $$ {#eq:wconv-prokhorov-metric}
:::

::: lean def:wconv-levy-prokhorov
:::

Trên $\mathbb{R}$, lấy $A$ là các nửa đường thẳng $(-\infty, x]$. Khi đó điều kiện trở thành điều kiện của @eq:wconv-levy, sai khác ở chỗ đầu mút đóng hay mở. Vậy $L(F, G) \le \pi(\mu, \nu)$ với các phân phối $\mu$ và $\nu$ của $F$ và $G$.

::: proposition prop:wconv-metric (Các mêtric cho hội tụ yếu)
1. Khoảng cách Lévy là một mêtric trên các hàm phân phối trên $\mathbb{R}$, và $\mu_n \Rightarrow \mu$ khi và chỉ khi $L(F_n, F) \to 0$.
2. Trên một không gian mêtric khả li $S$, khoảng cách Lévy-Prokhorov là một mêtric trên các phân phối, và $\mu_n \Rightarrow \mu$ khi và chỉ khi $\pi(\mu_n, \mu) \to 0$.
3. Nếu $S$ là không gian Ba Lan thì không gian các phân phối trên $S$ với mêtric $\pi$ cũng vậy.
:::

::: proof
Ta chứng minh rằng $L(F_n, F) \to 0$ kéo theo $\mu_n \Rightarrow \mu$. Cho $x$ là một điểm liên tục của $F$ và cho $\varepsilon > 0$. Với mọi $n$ đủ lớn, $L(F_n, F) < \varepsilon$, nên $F(x - \varepsilon) - \varepsilon \le F_n(x) \le F(x + \varepsilon) + \varepsilon$. Do đó
$$ F(x - \varepsilon) - \varepsilon \le \liminf_n F_n(x) \le \limsup_n F_n(x) \le F(x + \varepsilon) + \varepsilon . $$
Cho $\varepsilon \to 0$. Vì $F$ liên tục tại $x$, ta có $F_n(x) \to F(x)$, và $\mu_n \Rightarrow \mu$ theo @prop:wconv-cdf. Chiều đảo và các tiên đề mêtric cho $L$ là @exr:wconv-levy-metric. Với các phần 2 và 3, xem Mục 6 trong lần xuất bản thứ hai của sách của Billingsley [@billingsley1999].
:::

::: lean prop:wconv-metric
:::

Mêtric $\pi$ biến hội tụ yếu thành hội tụ trong một không gian mêtric. Khi đó các tập compact của các phân phối là các tập chặt và đóng, theo @thm:wconv-prokhorov, và các công cụ của không gian mêtric áp dụng được. Mathlib định nghĩa mêtric này trên một bản sao của không gian các phân phối, và chứng minh rằng trên một không gian khả li, tôpô của nó là tôpô của hội tụ yếu.

## Thống kê t và phương pháp delta trong thống kê {#sec:wconv-link-p2 link=P2}

Trong P2, kết quả của @thm:wconv-slutsky là [[slutsky-theorem|định lý Slutsky]], và nó được dùng để biện minh cho hầu hết các kiểm định và khoảng tin cậy mẫu lớn. Với các mẫu chuẩn, thống kê @eq:wconv-t có [[t-distribution|phân phối t]] với $n - 1$ bậc tự do. Đuôi chính xác $\mathbb{P}(|T_n| > 1.96)$ của nó bằng $0.1216$, $0.0597$ và $0.0514$ khi $n = 5$, $30$ và $200$, gần với các giá trị mô phỏng của @ex:wconv-t-statistic. Vì các $X_i$ có phân phối chuẩn tắc, bình phương đã nhân hệ số $(n-1) s_n^2$ của mẫu số có [[chi-squared-distribution|phân phối khi bình phương]] với $n - 1$ bậc tự do.

[[delta-method|Phương pháp delta]] kết hợp bổ đề Slutsky với một khai triển Taylor. Nếu $\sqrt{n}(\hat\theta_n - \theta) \Rightarrow N(0, \sigma^2)$ và $g$ khả vi tại $\theta$, thì $\sqrt{n}(g(\hat\theta_n) - g(\theta)) \Rightarrow N(0, g'(\theta)^2 \sigma^2)$. Ở đây ước lượng $\hat\theta_n$ là một [[consistent-estimator|ước lượng vững]] của $\theta$, và phần dư của khai triển tiến tới $0$ theo xác suất. @exr:wconv-delta-method yêu cầu bạn chứng minh điều này.

::: check chk:wconv-slutsky
1. Cho $X_n \Rightarrow Z$ chuẩn tắc và $Y_n = 1 + 1/n$. Giới hạn theo phân phối của $X_n Y_n + Y_n$ là gì?
2. Tính khoảng cách Kolmogorov và khoảng cách Lévy giữa $\delta_0$ và $\delta_{0.3}$.
3. Vì sao $Y_n \to c$ theo phân phối đã kéo theo $Y_n \to c$ theo xác suất, để bổ đề Slutsky cũng có thể phát biểu với $Y_n \Rightarrow c$?
:::
