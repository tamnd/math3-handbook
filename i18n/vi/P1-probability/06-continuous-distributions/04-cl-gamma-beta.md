---
title: Phân phối gamma và phân phối beta
source: content/P1-probability/06-continuous-distributions/04-cl-gamma-beta.md
source_hash: "4f86ec32"
translator: agent
reviewed_by: ""
---

Ở tổng đài hỗ trợ, các cuộc gọi đến với cường độ 3 cuộc mỗi phút. Thời gian chờ cuộc gọi đầu tiên là $\operatorname{Exp}(3)$. Thời gian chờ cuộc gọi thứ ba dài bao lâu? Trong Chương 5, thời gian chờ lần thành công thứ $r$ có phân phối nhị thức âm. Giới hạn của nó trong mô hình khe thời gian là phân phối gamma. Phân phối beta mô tả một tỉ lệ nằm giữa 0 và 1.

## Thời gian chờ biến cố thứ r

Lấy mô hình khe thời gian của @sec:dl-rare-events với cường độ $\lambda$, và gọi $T_r^{(n)}$ là thời điểm của biến cố thứ $r$. Biến cố thứ $r$ đến sau thời điểm $t$ khi và chỉ khi có nhiều nhất $r - 1$ biến cố đến trước hoặc tại $t$. Vậy, với số đếm $N_n(t)$ của @prop:dl-slots-limit,
$$ \mathbb{P}\big( T_r^{(n)} > t \big) = \mathbb{P}\big( N_n(t) \le r - 1 \big) \to \sum_{k=0}^{r-1} e^{-\lambda t} \frac{(\lambda t)^k}{k!} \qquad (n \to \infty) , $$
vì mỗi xác suất trong $r$ xác suất $\mathbb{P}(N_n(t) = k)$ tiến tới xác suất Poisson tương ứng. Gọi giới hạn này là $Q(t)$, với $t \ge 0$. Đạo hàm của nó là một tổng rút gọn:
$$ Q'(t) = \sum_{k=0}^{r-1} \Big( -\lambda e^{-\lambda t} \frac{(\lambda t)^k}{k!} + \lambda e^{-\lambda t} \frac{(\lambda t)^{k-1}}{(k-1)!} \Big) = -\lambda e^{-\lambda t} \frac{(\lambda t)^{r-1}}{(r-1)!} , $$
trong đó số hạng thứ hai không có mặt khi $k = 0$. Vậy $1 - Q$ là một hàm phân phối với mật độ $\lambda^r t^{r-1} e^{-\lambda t} / (r - 1)!$ trên $(0, \infty)$. Với $r = 1$, đây là mật độ mũ. Giai thừa $(r - 1)! = \Gamma(r)$ gợi ý thay $r$ bằng một số mũ thực.

## Phân phối gamma

::: definition def:gamma-law (Phân phối gamma)
Cho $\alpha > 0$ và $\lambda > 0$. Một biến ngẫu nhiên $X$ có **phân phối gamma** với hình dạng $\alpha$ và cường độ $\lambda$ nếu nó có mật độ
$$ f(x) = \begin{cases} \dfrac{\lambda^\alpha}{\Gamma(\alpha)} \, x^{\alpha - 1} e^{-\lambda x} , & x > 0 , \\[1ex] 0 , & x \le 0 . \end{cases} $$
Ta viết $X \sim \operatorname{Gamma}(\alpha, \lambda)$.
:::

::: lean def:gamma-law
:::

Phép đổi biến $t = \lambda x$ biến $\int_0^\infty \lambda^\alpha x^{\alpha - 1} e^{-\lambda x} \, dx$ thành $\int_0^\infty t^{\alpha - 1} e^{-t} \, dt = \Gamma(\alpha)$, nên $f$ là một mật độ. Phân phối $\operatorname{Gamma}(1, \lambda)$ chính là $\operatorname{Exp}(\lambda)$. Với $\alpha = r$ nguyên, phân phối này là phân phối giới hạn của thời gian chờ biến cố thứ $r$ mà ta tìm được ở trên. Chương 7 chứng minh rằng tổng của $r$ biến $\operatorname{Exp}(\lambda)$ độc lập có phân phối $\operatorname{Gamma}(r, \lambda)$, bản liên tục của @prop:dl-negative-binomial-sum.

Tham số hình dạng quyết định dáng của mật độ (@fig:cl-gamma). Với $\alpha < 1$, mật độ không bị chặn gần 0. Với $\alpha = 1$, nó giảm từ giá trị $\lambda$ tại 0. Với $\alpha > 1$, nó bắt đầu từ 0, tăng tới giá trị lớn nhất tại $(\alpha - 1)/\lambda$, rồi giảm lại. Cường độ chỉ thay đổi tỉ lệ: nếu $X \sim \operatorname{Gamma}(\alpha, \lambda)$ và $c > 0$ thì $cX \sim \operatorname{Gamma}(\alpha, \lambda / c)$, theo @thm:density-transform với $g(x) = cx$ trên $(0, \infty)$.

::: figure fig:cl-gamma {fig=p1-gamma-family width=1}
Các mật độ gamma. (a) $\operatorname{Gamma}(\alpha, 1)$ với $\alpha = \frac12$, 1, 2 và 5. (b) $\operatorname{Gamma}(\alpha, \alpha)$ với $\alpha = 1$, 4 và 16. Cả ba đều có kỳ vọng 1, và phương sai $1/\alpha$ làm quả chuông hẹp lại khi $\alpha$ tăng.
:::

::: theorem thm:gamma-mean-variance (Các mômen của phân phối gamma)
Cho $X \sim \operatorname{Gamma}(\alpha, \lambda)$ và cho $s > -\alpha$ là một số thực. Khi đó
$$ \mathbb{E}[X^s] = \frac{\Gamma(\alpha + s)}{\Gamma(\alpha) \, \lambda^s} . $$
Nói riêng, $\mathbb{E}[X] = \dfrac{\alpha}{\lambda}$ và $\operatorname{Var}(X) = \dfrac{\alpha}{\lambda^2}$.
:::

::: proof
Theo @thm:lotus và phép đổi biến $t = \lambda x$,
$$ \mathbb{E}[X^s] = \frac{\lambda^\alpha}{\Gamma(\alpha)} \int_0^\infty x^{\alpha + s - 1} e^{-\lambda x} \, dx = \frac{\lambda^\alpha}{\Gamma(\alpha)} \cdot \frac{1}{\lambda^{\alpha + s}} \int_0^\infty t^{\alpha + s - 1} e^{-t} \, dt = \frac{\Gamma(\alpha + s)}{\Gamma(\alpha) \, \lambda^s} , $$
trong đó tích phân hội tụ vì $\alpha + s > 0$. Để tính kỳ vọng và phương sai, ta cần $\Gamma(x + 1) = x \Gamma(x)$ với mọi số thực $x > 0$. Lấy tích phân từng phần $t^x e^{-t}$ trên $[c, b]$ với $0 < c < b$, như trong chứng minh của @prop:gamma-factorial: các số hạng biên $c^x e^{-c}$ và $b^x e^{-b}$ tiến tới 0, và $x \int_c^b t^{x-1} e^{-t} \, dt$ tiến tới $x \Gamma(x)$ (@exr:tech-gamma-recursion). Vậy $\mathbb{E}[X] = \Gamma(\alpha + 1) / (\Gamma(\alpha) \lambda) = \alpha / \lambda$ và $\mathbb{E}[X^2] = (\alpha + 1) \alpha / \lambda^2$. Theo @prop:variance-formula, $\operatorname{Var}(X) = (\alpha^2 + \alpha - \alpha^2) / \lambda^2 = \alpha / \lambda^2$.
:::

::: lean thm:gamma-mean-variance
:::

Với thời gian chờ cuộc gọi thứ $r$, kỳ vọng và phương sai bằng $r$ lần kỳ vọng và phương sai của một lần chờ. Chương 7 giải thích điều này bằng tổng của các thời gian chờ độc lập.

::: example ex:cl-third-call (Ví dụ mẫu: cuộc gọi thứ ba)
Các cuộc gọi đến với cường độ $\lambda = 3$ cuộc mỗi phút. Tìm xác suất để cuộc gọi thứ ba đến sau hơn một phút, và kỳ vọng cùng độ lệch chuẩn của thời điểm đó.

Thời điểm đó là $T_3 \sim \operatorname{Gamma}(3, 3)$. Từ đuôi $Q$ ở trên, với $\lambda t = 3$,
$$ \mathbb{P}(T_3 > 1) = e^{-3} \Big( 1 + 3 + \frac{9}{2} \Big) = 8.5 \, e^{-3} \approx 0.423 . $$
Vậy trong 42% số phút, tổng đài nhận được nhiều nhất hai cuộc gọi. Theo @thm:gamma-mean-variance, kỳ vọng là $\frac33 = 1$ phút, và độ lệch chuẩn là $\sqrt 3 / 3 \approx 0.58$ phút.
:::

Một phản ví dụ: một văn phòng nhận thư điện tử với cường độ 3 thư mỗi phút, nhưng thư đến theo từng đợt. Số thư trong các khoảng rời nhau không độc lập, nên thời gian chờ thư thứ ba không có phân phối gamma.

## Hàm beta và phân phối beta

Một cỗ máy rót chai, và một tỉ lệ nào đó số chai bị rót thiếu. Tỉ lệ này thay đổi theo ngày, và các phân phối beta mô hình hóa nó. Chúng cũng xuất hiện từ các số ngẫu nhiên đều. Nếu $U_1, \ldots, U_n$ độc lập và có phân phối đều trên $[0, 1]$ thì giá trị lớn nhất $M$ của chúng có hàm phân phối $x^n$ trên $[0, 1]$, và mật độ $n x^{n-1}$ (@exr:rv-max-uniforms). Mật độ này có dạng $x^{\alpha - 1} (1 - x)^{\beta - 1}$ sai khác một hằng số, với $\alpha = n$ và $\beta = 1$.

Với $\alpha > 0$ và $\beta > 0$, hàm beta là
$$ \mathrm{B}(\alpha, \beta) = \int_0^1 x^{\alpha - 1} (1 - x)^{\beta - 1} \, dx . $$ {#eq:cl-beta-function}
Tích phân này suy rộng tại 0 khi $\alpha < 1$ và tại 1 khi $\beta < 1$. Nó hội tụ theo tiêu chuẩn so sánh (@prop:improper-comparison): trên $(0, \frac12]$, hàm dưới dấu tích phân không vượt quá $2^{\lvert \beta - 1 \rvert} x^{\alpha - 1}$, và trên $[\frac12, 1)$ nó không vượt quá $2^{\lvert \alpha - 1 \rvert} (1 - x)^{\beta - 1}$.

::: proposition prop:cl-beta-function (Hàm beta)
Cho $\alpha, \beta > 0$. Khi đó:

1. $\mathrm{B}(\alpha, \beta) = \mathrm{B}(\beta, \alpha)$;
2. $\mathrm{B}(\alpha + 1, \beta) = \dfrac{\alpha}{\alpha + \beta} \, \mathrm{B}(\alpha, \beta)$;
3. với các số nguyên $m, n \ge 1$, $\mathrm{B}(m, n) = \dfrac{(m - 1)! \, (n - 1)!}{(m + n - 1)!}$.
:::

::: proof
1. Đổi biến $x = 1 - u$ trong @eq:cl-beta-function, trên $[c, d]$ với $0 < c < d < 1$, rồi cho $c \to 0$ và $d \to 1$.
2. Vì $x^{\alpha} = x^{\alpha - 1} - x^{\alpha - 1}(1 - x)$, ta có $\mathrm{B}(\alpha + 1, \beta) = \mathrm{B}(\alpha, \beta) - \mathrm{B}(\alpha, \beta + 1)$. Bây giờ lấy tích phân từng phần $\mathrm{B}(\alpha + 1, \beta)$ trên $[c, d]$, với các thừa số $x^\alpha$ và $(1 - x)^{\beta - 1} = \big( -(1 - x)^\beta / \beta \big)'$:
$$ \int_c^d x^\alpha (1 - x)^{\beta - 1} \, dx = \Big[ -\frac{x^\alpha (1 - x)^\beta}{\beta} \Big]_c^d + \frac{\alpha}{\beta} \int_c^d x^{\alpha - 1} (1 - x)^\beta \, dx . $$
Khi $c \to 0$ và $d \to 1$, biểu thức trong ngoặc vuông tiến tới 0, vì $\alpha, \beta > 0$. Vậy $\mathrm{B}(\alpha + 1, \beta) = \frac\alpha\beta \mathrm{B}(\alpha, \beta + 1) = \frac\alpha\beta \big( \mathrm{B}(\alpha, \beta) - \mathrm{B}(\alpha + 1, \beta) \big)$. Giải ra $\mathrm{B}(\alpha + 1, \beta)$: nó bằng $\frac{\alpha}{\alpha + \beta} \mathrm{B}(\alpha, \beta)$.
3. Với $m = 1$, $\mathrm{B}(1, n) = \int_0^1 (1 - x)^{n - 1} \, dx = \frac1n = \frac{(n - 1)!}{n!}$. Nếu công thức đúng với $m$ thì phần 2 cho $\mathrm{B}(m + 1, n) = \frac{m}{m + n} \cdot \frac{(m - 1)! (n - 1)!}{(m + n - 1)!} = \frac{m! \, (n - 1)!}{(m + n)!}$, đó là công thức với $m + 1$.
:::

::: lean prop:cl-beta-function
:::

Phần 3 gợi ý đẳng thức tổng quát
$$ \mathrm{B}(\alpha, \beta) = \frac{\Gamma(\alpha) \, \Gamma(\beta)}{\Gamma(\alpha + \beta)} , $$ {#eq:cl-beta-gamma}
đẳng thức này đúng với mọi $\alpha, \beta > 0$. Chứng minh của nó viết $\Gamma(\alpha)\Gamma(\beta)$ thành một tích phân trên một phần tư mặt phẳng rồi đổi biến. Chương 7 trình bày chứng minh này, cùng với các mật độ đồng thời mà nó cần.

::: definition def:beta-law (Phân phối beta)
Cho $\alpha > 0$ và $\beta > 0$. Một biến ngẫu nhiên $X$ có **phân phối beta** với các tham số $\alpha$ và $\beta$ nếu nó có mật độ
$$ f(x) = \begin{cases} \dfrac{x^{\alpha - 1} (1 - x)^{\beta - 1}}{\mathrm{B}(\alpha, \beta)} , & 0 < x < 1 , \\[1ex] 0 , & \text{trường hợp khác.} \end{cases} $$
Ta viết $X \sim \operatorname{Beta}(\alpha, \beta)$.
:::

::: lean def:beta-law
:::

Phân phối $\operatorname{Beta}(1, 1)$ chính là $\operatorname{Unif}(0, 1)$. Giá trị lớn nhất của $n$ số ngẫu nhiên đều độc lập có phân phối $\operatorname{Beta}(n, 1)$, vì $\mathrm{B}(n, 1) = \frac1n$. Nếu $X \sim \operatorname{Beta}(\alpha, \beta)$ thì $1 - X \sim \operatorname{Beta}(\beta, \alpha)$, theo @thm:density-transform và phần 1 của @prop:cl-beta-function. @fig:cl-beta cho thấy các dáng của mật độ. Với $\alpha = \beta$, mật độ đối xứng qua $\frac12$. Nó có hình chữ U khi cả hai tham số nhỏ hơn 1, và có một bướu khi cả hai lớn hơn 1.

::: figure fig:cl-beta {fig=p1-beta-family width=1}
Các mật độ beta. (a) Các phân phối đối xứng $\operatorname{Beta}(a, a)$ với $a = \frac12$, 1, 2 và 8: hình chữ U, mật độ đều phẳng, một bướu và một bướu hẹp quanh $\frac12$. (b) $\operatorname{Beta}(2, 5)$ và ảnh đối xứng của nó $\operatorname{Beta}(5, 2)$, với các kỳ vọng $\frac27$ và $\frac57$ được đánh dấu.
:::

::: proposition prop:cl-beta-moments (Kỳ vọng và phương sai của phân phối beta)
Nếu $X \sim \operatorname{Beta}(\alpha, \beta)$ thì
$$ \mathbb{E}[X] = \frac{\alpha}{\alpha + \beta} , \qquad \operatorname{Var}(X) = \frac{\alpha \beta}{(\alpha + \beta)^2 (\alpha + \beta + 1)} . $$
:::

::: proof
Theo @thm:lotus, $\mathbb{E}[X] = \mathrm{B}(\alpha + 1, \beta) / \mathrm{B}(\alpha, \beta) = \frac{\alpha}{\alpha + \beta}$, theo phần 2 của @prop:cl-beta-function. Áp dụng phần 2 hai lần: $\mathbb{E}[X^2] = \mathrm{B}(\alpha + 2, \beta) / \mathrm{B}(\alpha, \beta) = \frac{(\alpha + 1) \alpha}{(\alpha + \beta + 1)(\alpha + \beta)}$. Khi đó
$$ \operatorname{Var}(X) = \frac{\alpha (\alpha + 1)}{(\alpha + \beta)(\alpha + \beta + 1)} - \frac{\alpha^2}{(\alpha + \beta)^2} = \frac{\alpha \big( (\alpha + 1)(\alpha + \beta) - \alpha (\alpha + \beta + 1) \big)}{(\alpha + \beta)^2 (\alpha + \beta + 1)} , $$
và biểu thức trong ngoặc ở tử số bằng $\beta$.
:::

::: lean prop:cl-beta-moments
:::

Kỳ vọng của $\operatorname{Beta}(\alpha, \beta)$ là phần của $\alpha$ trong $\alpha + \beta$. Khi cả hai tham số cùng tăng với một tỉ số cố định, phương sai tiến tới 0 và phân phối tập trung gần kỳ vọng.

::: pitfall pit:cl-gamma-parameters (Hai chữ gamma và hai quy ước)
Hàm gamma $\Gamma(x)$ là một số với mỗi $x > 0$. Phân phối gamma $\operatorname{Gamma}(\alpha, \lambda)$ là một phân phối, và $\Gamma(\alpha)$ chỉ là hằng số chuẩn hóa của nó. Ngoài ra, tham số thứ hai của phân phối gamma là một cường độ trong sách này và trong Mathlib (`ProbabilityTheory.gammaMeasure a r`), nhưng nhiều sách và chương trình dùng tham số tỉ lệ $\theta = 1/\lambda$. Hãy kiểm tra quy ước trước khi dùng một công thức hay một chương trình.
:::

::: check chk:cl-gamma-beta
1. Cho $X \sim \operatorname{Gamma}(4, 2)$. Tìm $\mathbb{E}[X]$, $\operatorname{Var}(X)$ và $\mathbb{E}[1/X]$.
2. Tính $\mathrm{B}(2, 3)$ và mật độ của $\operatorname{Beta}(2, 3)$. Tìm kỳ vọng và giá trị lớn nhất của mật độ đó.
3. Mười số ngẫu nhiên độc lập có phân phối đều trên $[0, 1]$. Tìm phân phối của giá trị lớn nhất của chúng, và xác suất để giá trị lớn nhất nhỏ hơn 0.8.
:::
