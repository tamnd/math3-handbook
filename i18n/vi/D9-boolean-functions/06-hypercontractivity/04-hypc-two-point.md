---
title: "Bất đẳng thức hai điểm"
source: content/D9-boolean-functions/06-hypercontractivity/04-hypc-two-point.md
source_hash: "7413c966"
translator: agent
reviewed_by: ""
---

Với các số mũ tổng quát, chứng minh lại bắt đầu với một bit. Một hàm trên $\{-1, 1\}$ có dạng $f = a + b x$, và $T_\rho f = a + \rho b x$. Chuẩn bậc $r$ của nó là trung bình trên hai điểm:
$$ \lVert a + b x \rVert_r = \Big( \frac{\lvert a + b \rvert^r + \lvert a - b \rvert^r}{2} \Big)^{1/r} . $$
Lấy $p = 2$, $q = 4$ và $f = 1 + x$, với các giá trị $2$ và $0$. Khi đó $\lVert f \rVert_2 = \sqrt{2} \approx 1.414$. Với $\rho = 1/\sqrt{3}$, các giá trị của $T_\rho f$ là $1.577$ và $0.423$, và $\lVert T_\rho f \rVert_4 \approx 1.328$. Với $\rho = 0.7$, các giá trị là $1.7$ và $0.3$, và $\lVert T_\rho f \rVert_4 \approx 1.430$, giá trị này quá lớn. Trong mục này, $\rho^* = \sqrt{(p - 1)/(q - 1)}$, số phân tách hai trường hợp đó.

::: theorem thm:hypc-two-point (Bất đẳng thức hai điểm) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $1 < p < q < \infty$, cho $a$ và $b$ là các số thực, và cho $x$ là một dấu có phân phối đều.

1. Nếu $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$ thì $\lVert a + \rho b x \rVert_q \le \lVert a + b x \rVert_p$. Đẳng thức xảy ra nếu $b = 0$.
2. Nếu $\rho > \sqrt{(p - 1)/(q - 1)}$ thì $\lVert 1 + \rho \varepsilon x \rVert_q > \lVert 1 + \varepsilon x \rVert_p$ với mọi $\varepsilon > 0$ đủ nhỏ.
:::

Đây là **bất đẳng thức hai điểm**. Các giá trị $a + b$ và $a - b$ có thể có dấu bất kỳ, và định lý bao gồm mọi trường hợp như vậy. Chứng minh có bốn bước.

1. Đưa về $\rho = \rho^*$, $a = 1$ và $b = \varepsilon$ với $0 < \varepsilon < 1$.
2. Với $1 < p < q \le 2$, khai triển cả hai vế theo các lũy thừa của $\varepsilon^2$, và so sánh hai chuỗi theo từng số hạng.
3. Với $2 \le p < q$, dùng đối ngẫu để chuyển sang các số mũ liên hợp, các số này nằm trong $(1, 2]$.
4. Với $p < 2 < q$, viết $\rho^*$ thành tích của hai hệ số tương quan, một cho $(p, 2)$ và một cho $(2, q)$.

::: proof
*Bước 1.* Cố định $a$ và $b$, và cho $\varphi(t) = \lVert a + t b x \rVert_q$. Theo bất đẳng thức Minkowski (@thm:lsp-minkowski), $\varphi$ lồi: với $0 \le \lambda \le 1$, $a + ((1 - \lambda) s + \lambda t) b x$ là tổng của $(1 - \lambda)(a + s b x)$ và $\lambda (a + t b x)$. Vì $-x$ có cùng phân phối với $x$, $\varphi(-t) = \varphi(t)$. Với $0 \le s \le t$ và $t > 0$, viết $s = \lambda t + (1 - \lambda)(-t)$ với $\lambda = (1 + s/t)/2$. Khi đó $\varphi(s) \le \lambda \varphi(t) + (1 - \lambda) \varphi(-t) = \varphi(t)$. Vậy $\varphi$ không giảm trên $[0, \infty)$, và chỉ cần chứng minh phần 1 với $\rho = \rho^*$.

Nếu $b = 0$ thì cả hai vế bằng $\lvert a \rvert$. Nếu $a = 0$ thì vế trái là $\rho \lvert b \rvert$ và vế phải là $\lvert b \rvert$, và $\rho^* < 1$. Vậy giả sử $a \ne 0$ và $b \ne 0$. Nếu nhân $a$ và $b$ với $c$ thì cả hai vế được nhân với $\lvert c \rvert$. Với $c = 1/a$, ta có thể lấy $a = 1$ và $b = \varepsilon \ne 0$. Nếu $\varepsilon < 0$, thay $x$ bằng $-x$, phép thay này không làm thay đổi phân phối. Vậy cho $\varepsilon > 0$.

Cho $\varepsilon > 1$ và $\delta = 1/\varepsilon < 1$. Các giá trị của $\lvert \delta + x \rvert$ là $1 + \delta$ và $1 - \delta$, cũng là các giá trị của $1 + \delta x$, nên $\lVert 1 + \varepsilon x \rVert_p = \varepsilon \lVert \delta + x \rVert_p = \varepsilon \lVert 1 + \delta x \rVert_p$. Ở vế trái, $\lVert 1 + \rho \varepsilon x \rVert_q = \varepsilon \lVert \delta + \rho x \rVert_q$. Bây giờ so sánh $\delta + \rho x$ với $1 + \rho \delta x$ tại hai điểm, với $0 \le \rho \le 1$:
$$ \begin{aligned} (1 + \rho \delta) - (\delta + \rho) &= (1 - \rho)(1 - \delta) \ge 0 , \\ (1 - \rho \delta) - \lvert \delta - \rho \rvert &= \min\big( (1 + \rho)(1 - \delta), (1 - \rho)(1 + \delta) \big) \ge 0 . \end{aligned} $$
Vậy $\lvert \delta + \rho x \rvert \le \lvert 1 + \rho \delta x \rvert$ tại cả hai điểm, và trường hợp $\delta < 1$ cho $\lVert \delta + \rho x \rVert_q \le \lVert 1 + \rho \delta x \rVert_q \le \lVert 1 + \delta x \rVert_p$. Nhân với $\varepsilon$. Với $\varepsilon = 1$, cả hai vế liên tục theo $\varepsilon$, nên bất đẳng thức với $\varepsilon < 1$ chuyển qua giới hạn. Vậy chỉ cần xét $0 < \varepsilon < 1$.

*Bước 2.* Cho $1 < p < q \le 2$ và $0 < \varepsilon < 1$. Với $r > 0$ và $0 \le t < 1$, chuỗi nhị thức (@thm:binomial-series) cho
$$ \frac{(1 + t)^r + (1 - t)^r}{2} = \sum_{k \ge 0} \binom{r}{2k} t^{2k} , $$
vì các số hạng lẻ triệt tiêu nhau. Định lý được dẫn chỉ phát biểu cho $r$ hữu tỉ, và ta cần nó cho $r$ thực. Nếu $r$ là một số tự nhiên thì đó là định lý nhị thức. Trong trường hợp khác, chuỗi hội tụ với $\lvert x \rvert < 1$ theo @lem:ps-binomial-radius. Bước đầu tiên của chứng minh của định lý được dẫn đúng với $r$ thực, nên tổng $S(x)$ thỏa $(1 + x) S'(x) = r S(x)$ trên $(-1, 1)$. Theo @eq:elem-xr-derivative, $S(x) (1 + x)^{-r}$ có đạo hàm $0$, và giá trị của nó tại $0$ là $1$. Vậy $S(x) = (1 + x)^r$. Với $1 < r \le 2$ và $k \ge 1$,
$$ \binom{r}{2k} = \frac{r (r - 1)}{(2k)!} \prod_{j=2}^{2k-1} (r - j) = \frac{r (r - 1)}{(2k)!} \prod_{j=2}^{2k-1} (j - r) \ge 0 , $$
vì tích có $2k - 2$ thừa số, một số chẵn, và mỗi $j - r \ge 0$. Đặt $A = \sum_{k \ge 1} \binom{p}{2k} \varepsilon^{2k}$ và $B = \sum_{k \ge 1} \binom{q}{2k} (\rho^* \varepsilon)^{2k}$. Khi đó $A, B \ge 0$, $\lVert 1 + \varepsilon x \rVert_p^p = 1 + A$ và $\lVert 1 + \rho^* \varepsilon x \rVert_q^q = 1 + B$. Ta phải chỉ ra rằng $(1 + B)^{p/q} \le 1 + A$.

Với $0 < \theta \le 1$ và $s \ge 0$, ta có $(1 + s)^\theta \le 1 + \theta s$: hiệu $1 + \theta s - (1 + s)^\theta$ bằng $0$ tại $s = 0$ và có đạo hàm $\theta (1 - (1 + s)^{\theta - 1}) \ge 0$. Với $\theta = p/q$, chỉ cần chỉ ra rằng $\frac{p}{q} B \le A$, và ta so sánh các số hạng của hai chuỗi. Với $k = 1$, vì $\binom{r}{2} = r (r - 1)/2$,
$$ \frac{p}{q} \binom{q}{2} \rho^{*2} = \frac{p}{q} \cdot \frac{q (q - 1)}{2} \cdot \frac{p - 1}{q - 1} = \binom{p}{2} . $$
Với $k \ge 2$, thay công thức tích và $\rho^{*2k} = (p - 1)^k / (q - 1)^k$ vào, và giản ước $p (p - 1)/(2k)!$. Bất đẳng thức giữa hai số hạng trở thành
$$ \frac{\prod_{j=2}^{2k-1} (j - q)}{(q - 1)^{k-1}} \le \frac{\prod_{j=2}^{2k-1} (j - p)}{(p - 1)^{k-1}} , \quad \text{tức là} \quad \prod_{j=2}^{2k-1} \frac{j - q}{\sqrt{q - 1}} \le \prod_{j=2}^{2k-1} \frac{j - p}{\sqrt{p - 1}} , $$
vì có $2k - 2$ thừa số. Với $j \ge 2$, hàm $r \mapsto (j - r)/\sqrt{r - 1}$ không âm và không tăng trên $(1, 2]$: tử số của nó giảm và không âm, và mẫu số của nó tăng. Vì $p < q$, mỗi thừa số ở vế trái không vượt quá thừa số tương ứng ở vế phải, và mọi thừa số đều không âm. Lấy tổng theo $k$.

*Bước 3.* Cho $2 \le p < q$, và viết $T$ thay cho $T_{\rho^*}$ trên một bit. Các số mũ liên hợp $p' = p/(p - 1)$ và $q' = q/(q - 1)$ thỏa $1 < q' < p' \le 2$ và
$$ \frac{q' - 1}{p' - 1} = \frac{1/(q - 1)}{1/(p - 1)} = \frac{p - 1}{q - 1} = \rho^{*2} . $$
Vậy áp dụng Bước 1 và Bước 2 cho cặp $q' < p'$, ta được $\lVert T g \rVert_{p'} \le \lVert g \rVert_{q'}$ với mỗi $g = c + d x$. Cho $F = T f$ với $f = a + b x$, và cho $F \ne 0$. Đặt $g = \operatorname{sgn}(F) \lvert F \rvert^{q-1} / \lVert F \rVert_q^{q-1}$, một hàm trên một bit. Vì $(q - 1) q' = q$, ta có $\mathbb{E}[F g] = \lVert F \rVert_q$ và $\lVert g \rVert_{q'} = 1$. Trung bình của $(a + \rho^* b x)(c + d x)$ là $a c + \rho^* b d$, nên $\mathbb{E}[(T f) g] = \mathbb{E}[f \, T g]$. Theo bất đẳng thức Hölder (@thm:lsp-holder),
$$ \lVert F \rVert_q = \mathbb{E}[f \, T g] \le \lVert f \rVert_p \, \lVert T g \rVert_{p'} \le \lVert f \rVert_p \, \lVert g \rVert_{q'} = \lVert f \rVert_p . $$
Nếu $F = 0$ thì không có gì phải chứng minh.

*Bước 4.* Cho $1 < p < 2 < q$. Đặt $\rho_1 = \sqrt{p - 1}$, số $\rho^*$ của cặp $(p, 2)$, và $\rho_2 = 1/\sqrt{q - 1}$, số tương ứng của cặp $(2, q)$. Khi đó $\rho^* = \rho_2 \rho_1$, và $T_{\rho^*} f = T_{\rho_2} (T_{\rho_1} f)$ theo @prop:nstb-noise-operator. Áp dụng Bước 3 cho $(2, q)$, rồi Bước 1 và Bước 2 cho $(p, 2)$, ta được
$$ \lVert T_{\rho^*} f \rVert_q = \lVert T_{\rho_2} (T_{\rho_1} f) \rVert_q \le \lVert T_{\rho_1} f \rVert_2 \le \lVert f \rVert_p . $$
Ba trường hợp $q \le 2$, $p \ge 2$ và $p < 2 < q$ bao gồm mọi cặp, và phần 1 đã được chứng minh.

*Phần 2.* Với $r > 1$ và $t \to 0$, chuỗi của Bước 2 cho $\lVert 1 + t x \rVert_r^r = 1 + \frac{r (r - 1)}{2} t^2 + O(t^4)$, nên $\lVert 1 + t x \rVert_r = 1 + \frac{r - 1}{2} t^2 + O(t^4)$. Do đó
$$ \lVert 1 + \rho \varepsilon x \rVert_q - \lVert 1 + \varepsilon x \rVert_p = \frac{(q - 1) \rho^2 - (p - 1)}{2} \, \varepsilon^2 + O(\varepsilon^4) , $$
và hệ số của $\varepsilon^2$ dương khi $\rho > \rho^*$.
:::

@fig:hypc-two-point vẽ ba trường hợp với $p = 2$ và $q = 4$. Đường cong của $\rho^* = 1/\sqrt{3}$ bắt đầu nằm ngang ở độ cao $1$, vì các số hạng chứa $\varepsilon^2$ triệt tiêu nhau, như trong trường hợp $k = 1$ của Bước 2. Một $\rho$ lớn hơn không thỏa bất đẳng thức gần $\varepsilon = 0$, nơi $f$ gần một hằng số. Vậy các nhiễu loạn nhỏ của các hằng số quyết định miền chính xác của $\rho$.

::: figure fig:hypc-two-point {fig=d9-hypc-two-point width=0.85}
Tỉ số $\lVert 1 + \rho \varepsilon x \rVert_4 / \lVert 1 + \varepsilon x \rVert_2$ như một hàm của $\varepsilon \ge 0$, với $\rho = 0.5$, $\rho = 1/\sqrt{3}$ và $\rho = 0.7$. Bất đẳng thức hai điểm nói rằng tỉ số này không vượt quá $1$. Với $\rho = 1/\sqrt{3}$, độ chênh so với $1$ có cấp $\varepsilon^4$ gần $\varepsilon = 0$. Với $\rho = 0.7$, tỉ số lớn hơn $1$ khi $\varepsilon > 0$ gần $0$. Khi $\varepsilon$ lớn, mỗi tỉ số dần tới $\rho$.
:::

::: remark rem:hypc-endpoints (Các điểm mút)
Với $p = 1$, công thức cho $\rho^* = 0$, và không có $\rho > 0$ nào dùng được khi $q > 1$: với $0 \le \varepsilon \le 1$, $\lVert 1 + \varepsilon x \rVert_1 = 1$, trong khi $\lVert 1 + \rho \varepsilon x \rVert_q = 1 + \frac{q - 1}{2} \rho^2 \varepsilon^2 + O(\varepsilon^4) > 1$ với $\varepsilon$ nhỏ. Với $q = \infty$ và $\rho > 0$, $\lVert 1 + \rho \varepsilon x \rVert_\infty = 1 + \rho \varepsilon$, trong khi $\lVert 1 + \varepsilon x \rVert_p = 1 + O(\varepsilon^2)$, nên một lần nữa chỉ có $\rho = 0$ dùng được. Với $1 < p = q < \infty$, mọi $0 \le \rho \le 1$ đều dùng được, trên một số bit bất kỳ, theo @thm:hypc-main.
:::

::: check chk:hypc-two-point

1. Tính $\lVert 1 + x \rVert_2$ và $\lVert 1 + x/\sqrt{3} \rVert_4$, và kiểm tra các số của đoạn đầu tiên.
2. Tìm $\rho^*$ với $(p, q) = (\frac{3}{2}, 3)$, và hai thừa số $\rho_1$ và $\rho_2$ của Bước 4.
3. Chỉ ra rằng $\binom{r}{4} \ge 0$ với $1 < r \le 2$, từ công thức $\binom{r}{4} = r (r - 1)(r - 2)(r - 3)/24$.
:::
