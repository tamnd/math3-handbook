---
title: Hàm sinh mômen
source: content/P1-probability/09-generating-functions-and-transforms/04-gf-mgf.md
source_hash: "42ee8a62"
translator: agent
reviewed_by: ""
---

Một hàm sinh xác suất cần các giá trị trong $\{0, 1, 2, \ldots\}$. Một thời gian chờ hay một phép đo có thể nhận bất kỳ giá trị thực nào. Đặt $s = e^t$ trong $\mathbb{E}[s^X]$, và kết quả $\mathbb{E}[e^{tX}]$ có nghĩa với mọi biến ngẫu nhiên. Với $X \sim \operatorname{Exp}(\lambda)$ (@def:exponential-law) và $t < \lambda$,
$$ \mathbb{E}[e^{tX}] = \int_0^\infty e^{tx} \lambda e^{-\lambda x} \, dx = \lambda \int_0^\infty e^{-(\lambda - t) x} \, dx = \frac{\lambda}{\lambda - t} . $$
Khai triển nó thành một chuỗi hình học: $\frac{\lambda}{\lambda - t} = \sum_{n \ge 0} t^n / \lambda^n$. Ta sẽ thấy rằng hệ số của $t^n / n!$ là mômen $\mathbb{E}[X^n]$, nên $\mathbb{E}[X^n] = n! / \lambda^n$, không cần tích phân từng phần. Với $t \ge \lambda$ tích phân là vô hạn.

## Định nghĩa

::: definition def:mgf (Hàm sinh mômen)
Cho $X$ là một biến ngẫu nhiên. **Hàm sinh mômen** của $X$ là
$$ M_X(t) = \mathbb{E}[e^{tX}] , $$
với mọi số thực $t$ mà kỳ vọng này hữu hạn.
:::

::: lean def:mgf
:::

Trong tiếng Anh, hàm này thường được viết tắt là mgf. Biến $e^{tX}$ dương, nên kỳ vọng của nó luôn tồn tại trong $[0, \infty]$ (@def:expectation-general), và $M_X(0) = 1$. Hàm sinh mômen chỉ phụ thuộc vào phân phối của $X$. Theo @thm:lotus, $M_X(t) = \sum_x e^{tx} p_X(x)$ với $X$ rời rạc, và $M_X(t) = \int e^{tx} f_X(x) \, dx$ với $X$ có mật độ. Với một số đếm $X$, $M_X(t) = G_X(e^t)$.

Tập $D$ các $t$ với $M_X(t) < \infty$ là một khoảng chứa 0. Cho $0 < s < t$ với $t \in D$. Khi đó $e^{sX} \le 1$ ở nơi $X \le 0$, và $e^{sX} \le e^{tX}$ ở nơi $X > 0$. Vậy $e^{sX} \le 1 + e^{tX}$, và $s \in D$. Lập luận tương tự đúng với các giá trị âm. Khoảng này có thể là toàn bộ $\mathbb{R}$, một khoảng bị chặn, hoặc chỉ là điểm $\{0\}$.

::: example ex:gf-mgf-examples (Ví dụ: hàm sinh mômen của các phân phối kinh điển)
Cho $\lambda > 0$, $0 < p < 1$ và $q = 1 - p$.

1. Với $X \sim \operatorname{Ber}(p)$, $M_X(t) = q + p e^t$. Với $X \sim \operatorname{Poisson}(\lambda)$, $M_X(t) = G_X(e^t) = e^{\lambda (e^t - 1)}$. Cả hai đều hữu hạn với mọi $t$.
2. Với $X \sim \operatorname{Unif}(a, b)$ (@def:uniform-law) và $t \ne 0$, $M_X(t) = \dfrac{1}{b - a} \displaystyle\int_a^b e^{tx} \, dx = \dfrac{e^{tb} - e^{ta}}{t (b - a)}$, và $M_X(0) = 1$.
3. Với $X \sim \operatorname{Exp}(\lambda)$, $M_X(t) = \lambda / (\lambda - t)$ với $t < \lambda$, như ở trên.
4. Với $X \sim \operatorname{Gamma}(\alpha, \lambda)$ (@def:gamma-law) và $t < \lambda$, mật độ gamma với cường độ $\lambda - t$ có tích phân bằng 1, nên
$$ M_X(t) = \frac{\lambda^\alpha}{\Gamma(\alpha)} \int_0^\infty x^{\alpha - 1} e^{-(\lambda - t) x} \, dx = \frac{\lambda^\alpha}{(\lambda - t)^\alpha} = \Big( \frac{\lambda}{\lambda - t} \Big)^\alpha . $$
:::

Với một phép tịnh tiến và co giãn bởi hằng số, quy tắc rất trực tiếp: $M_{a + bX}(t) = \mathbb{E}[e^{at} e^{(bt) X}] = e^{at} M_X(bt)$.

::: proposition prop:mgf-normal (Hàm sinh mômen của một phân phối chuẩn)
Nếu $X \sim \mathcal{N}(\mu, \sigma^2)$ thì $M_X(t) = \exp\big( \mu t + \tfrac12 \sigma^2 t^2 \big)$ với mọi số thực $t$.
:::

::: proof
Trước hết cho $Z \sim \mathcal{N}(0, 1)$. Hoàn thành bình phương: $tz - \frac12 z^2 = \frac12 t^2 - \frac12 (z - t)^2$. Vậy
$$ M_Z(t) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{tz - z^2/2} \, dz = e^{t^2/2} \cdot \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{-(z - t)^2/2} \, dz = e^{t^2/2} , $$
vì tích phân cuối là tích phân của mật độ của $\mathcal{N}(t, 1)$ (@thm:normal-density-integrates). Theo @thm:normal-affine, $X$ có cùng phân phối với $\mu + \sigma Z$. Quy tắc cho phép tịnh tiến và co giãn cho $M_X(t) = e^{\mu t} M_Z(\sigma t) = e^{\mu t + \sigma^2 t^2 / 2}$.
:::

::: lean prop:mgf-normal
:::

@fig:gf-mgf-curves cho thấy hàm sinh mômen của cả hai loại. Ba phân phối với kỳ vọng 0 và phương sai 1 có các hàm sinh mômen tiếp xúc nhau tại $t = 0$ với cùng hệ số góc và cùng độ cong. Hàm sinh mômen của phân phối mũ và phân phối gamma chỉ hữu hạn ở bên trái $t = \lambda$.

::: figure fig:gf-mgf-curves {fig=p1-mgf-curves width=1}
Các hàm sinh mômen. (a) Hàm sinh mômen của $\mathcal{N}(0, 1)$, của $\operatorname{Unif}(-\sqrt3, \sqrt3)$ và của phân phối nhận các giá trị $\pm 1$ với xác suất $\frac12$ mỗi giá trị: $e^{t^2/2}$, $\sinh(\sqrt3 t)/(\sqrt3 t)$ và $\cosh t$. Cả ba phân phối có kỳ vọng 0 và phương sai 1, nên các đường cong trùng nhau tại $t = 0$ đến đạo hàm cấp hai. (b) Hàm sinh mômen $1/(1 - t)$ của $\operatorname{Exp}(1)$ và $1/(1 - t)^2$ của $\operatorname{Gamma}(2, 1)$. Cả hai dần tới $\infty$ tại đường nét đứt $t = 1$ và vô hạn ở bên phải nó.
:::

## Mômen từ hàm sinh mômen

Cái tên nói lên việc hàm sinh mômen làm: nó sinh ra các mômen (@def:moment). Chứng minh đổi chỗ một kỳ vọng với một tổng vô hạn. Với các số hạng cùng dấu, điều này luôn được phép.

::: lemma lem:gf-series-expectation (Kỳ vọng của một chuỗi)
Cho $Y_0, Y_1, Y_2, \ldots$ là các biến ngẫu nhiên với $Y_k \ge 0$, và đặt $S = \sum_{k \ge 0} Y_k$, với giá trị trong $[0, \infty]$. Khi đó $\mathbb{E}[S] = \sum_{k \ge 0} \mathbb{E}[Y_k]$, trong đó cả hai vế có thể bằng $+\infty$.
:::

::: proof
Chứng minh tổng quát nằm trong N6. Sau đây là trường hợp mọi $Y_k$ là hàm của một biến rời rạc $X$, với $Y_k = g_k(X)$. Theo @thm:lotus, $\mathbb{E}[S] = \sum_x \sum_k g_k(x) p_X(x)$. Các số hạng không âm, nên thứ tự của hai tổng không thay đổi giá trị, và kết quả là $\sum_k \sum_x g_k(x) p_X(x) = \sum_k \mathbb{E}[Y_k]$.
:::

::: lean lem:gf-series-expectation
:::

::: theorem thm:mgf-moments (Mômen từ hàm sinh mômen)
Cho $h > 0$, và cho $M_X(t) < \infty$ với mọi $t$ trong $(-h, h)$. Khi đó mọi mômen của $X$ đều hữu hạn, và với $|t| < h$,
$$ M_X(t) = \sum_{n \ge 0} \frac{\mathbb{E}[X^n]}{n!} \, t^n . $$
Vậy $M_X$ có đạo hàm mọi cấp trên $(-h, h)$, và $M_X^{(n)}(0) = \mathbb{E}[X^n]$ với mọi $n$.
:::

::: proof
Cố định $t$ với $|t| < h$, và đặt $u = |t|$. Vì $e^{u|X|} \le e^{uX} + e^{-uX}$, ta có $\mathbb{E}[e^{u|X|}] \le M_X(u) + M_X(-u) < \infty$. Chuỗi $e^{u|X|} = \sum_n u^n |X|^n / n!$ có các số hạng không âm, nên @lem:gf-series-expectation cho
$$ \sum_{n \ge 0} \frac{u^n \, \mathbb{E}[|X|^n]}{n!} = \mathbb{E}[e^{u|X|}] < \infty . $$
Nói riêng, mỗi $\mathbb{E}[|X|^n]$ hữu hạn. Bây giờ tách mỗi số hạng của $e^{tX} = \sum_n (tX)^n / n!$ thành phần dương $P_n$ và phần âm $N_n$ của nó, để $(tX)^n / n! = P_n - N_n$ và $P_n + N_n = u^n |X|^n / n!$. Áp dụng @lem:gf-series-expectation cho $\sum P_n$ và cho $\sum N_n$. Cả hai kỳ vọng đều hữu hạn, nên tính tuyến tính (@thm:linearity-expectation) cho
$$ M_X(t) = \mathbb{E}\Big[ \sum_n P_n \Big] - \mathbb{E}\Big[ \sum_n N_n \Big] = \sum_n \big( \mathbb{E}[P_n] - \mathbb{E}[N_n] \big) = \sum_n \frac{t^n \, \mathbb{E}[X^n]}{n!} . $$
Vậy $M_X$ là một [[power-series|chuỗi lũy thừa]] với bán kính ít nhất bằng $h$. Theo @thm:power-series-differentiable nó có đạo hàm mọi cấp trên $(-h, h)$, và đạo hàm cấp $n$ tại 0 bằng $n!$ nhân với hệ số của $t^n$, tức là $\mathbb{E}[X^n]$.
:::

::: lean thm:mgf-moments
:::

Vậy $\mathbb{E}[X] = M_X'(0)$ và $\operatorname{Var}(X) = M_X''(0) - M_X'(0)^2$. @fig:gf-mgf-moments cho thấy hai số hạng đầu của chuỗi với phân phối mũ.

::: example ex:gf-mgf-moments (Ví dụ: mômen từ hàm sinh mômen)
1. Với $X \sim \operatorname{Exp}(\lambda)$, $M_X(t) = \sum_n t^n / \lambda^n$ với $|t| < \lambda$. Hệ số của $t^n$ là $\mathbb{E}[X^n] / n!$, nên $\mathbb{E}[X^n] = n! / \lambda^n$. Nói riêng $\mathbb{E}[X] = 1/\lambda$ và $\operatorname{Var}(X) = 2/\lambda^2 - 1/\lambda^2 = 1/\lambda^2$.
2. Với $Z \sim \mathcal{N}(0, 1)$, $e^{t^2/2} = \sum_k t^{2k} / (2^k k!)$. Các mômen bậc lẻ bằng 0, và $\mathbb{E}[Z^{2k}] = (2k)! / (2^k k!) = 1 \cdot 3 \cdot 5 \cdots (2k - 1)$. Vậy $\mathbb{E}[Z^2] = 1$ và $\mathbb{E}[Z^4] = 3$.
3. Với $X \sim \operatorname{Poisson}(\lambda)$, $M_X'(t) = \lambda e^t M_X(t)$ và $M_X''(t) = (\lambda e^t + \lambda^2 e^{2t}) M_X(t)$. Tại 0 chúng cho $\mathbb{E}[X] = \lambda$ và $\mathbb{E}[X^2] = \lambda + \lambda^2$, nên $\operatorname{Var}(X) = \lambda$, như trong @thm:poisson-mean-variance.
:::

::: figure fig:gf-mgf-moments {fig=p1-mgf-moments width=1}
Hàm sinh mômen $1/(1 - t)$ của $\operatorname{Exp}(1)$ gần $t = 0$, cùng tiếp tuyến $1 + t$ và parabol $1 + t + t^2$. Hệ số góc tại 0 là kỳ vọng $\mathbb{E}[X] = 1$, và hệ số của $t^2$ là $\mathbb{E}[X^2]/2! = 1$.
:::

## Tổng của các biến độc lập

Quy tắc tích của @thm:pgf-sum-independent đúng với hàm sinh mômen, với cùng chứng minh.

::: theorem thm:mgf-sum-independent (Hàm sinh mômen của một tổng)
Cho $X$ và $Y$ là các biến ngẫu nhiên độc lập. Khi đó $M_{X+Y}(t) = M_X(t) \, M_Y(t)$ với mọi $t$ mà cả $M_X(t)$ và $M_Y(t)$ đều hữu hạn. Với $X_1, \ldots, X_n$ độc lập, hàm sinh mômen của $X_1 + \cdots + X_n$ là tích của $n$ hàm sinh mômen.
:::

::: proof
Theo @prop:jd-functions-independent, $e^{tX}$ và $e^{tY}$ độc lập. Kỳ vọng của chúng hữu hạn, nên @thm:expectation-product-independent cho $\mathbb{E}[e^{tX} e^{tY}] = \mathbb{E}[e^{tX}] \, \mathbb{E}[e^{tY}]$, và $e^{tX} e^{tY} = e^{t(X+Y)}$. Với $n$ biến, tổng $X_1 + \cdots + X_{n-1}$ độc lập với $X_n$, nên quy nạp theo $n$ cho khẳng định thứ hai.
:::

::: lean thm:mgf-sum-independent
:::

Ví dụ, cho $X_1$ và $X_2$ độc lập với phân phối $\operatorname{Exp}(1)$. Hàm sinh mômen của $X_1 + X_2$ là $1/(1 - t)^2$ với $t < 1$, hàm sinh mômen của $\operatorname{Gamma}(2, 1)$ (@fig:gf-mgf-sum). Mục tiếp theo cho thấy sự kiện này xác định phân phối của tổng.

::: figure fig:gf-mgf-sum {fig=p1-mgf-sum width=1}
Tổng của hai biến $\operatorname{Exp}(1)$ độc lập. (a) Mật độ $e^{-x}$ của $\operatorname{Exp}(1)$ và mật độ $x e^{-x}$ của $\operatorname{Gamma}(2, 1)$. (b) Hàm sinh mômen của chúng, $1/(1 - t)$ và $1/(1 - t)^2$, trên $(-1, 0.6)$. Đường cong thứ hai là bình phương của đường cong thứ nhất.
:::

::: pitfall pit:gf-mgf-infinite (Hàm sinh mômen có thể vô hạn)
Không phải phân phối nào cũng có hàm sinh mômen gần 0. Với phân phối Cauchy chuẩn tắc (@def:cauchy-law) và $t > 0$, hàm dưới dấu tích phân $e^{tx} / (\pi (1 + x^2))$ dần tới $\infty$ khi $x \to \infty$, nên $M_X(t) = \infty$. Điều tương tự đúng với $t < 0$. Ở đây khoảng $D$ là $\{0\}$, và @thm:mgf-moments không nói gì. Một phân phối có mọi mômen hữu hạn cũng có thể có $M_X(t) = \infty$ với mọi $t > 0$, như @sec:gf-uniqueness cho thấy.
:::

::: check chk:gf-mgf
1. Hãy tìm hàm sinh mômen của phân phối với $\mathbb{P}(X = -1) = \mathbb{P}(X = 1) = \frac12$, và dùng nó để tìm $\mathbb{E}[X^4]$.
2. Cho $X \sim \mathcal{N}(0, 4)$. Hãy tìm $M_X(t)$ và $\mathbb{E}[X^2]$.
3. Cho $M_X(t) = (1 - 2t)^{-3}$ với $t < \frac12$. Hãy tìm $\mathbb{E}[X]$.
:::
