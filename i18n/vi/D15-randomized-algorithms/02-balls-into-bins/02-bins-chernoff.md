---
title: "Cận Chernoff cho các đồng xu"
source: content/D15-randomized-algorithms/02-balls-into-bins/02-bins-chernoff.md
source_hash: "de5a7e39"
translator: agent
reviewed_by: ""
---

Tải của một hộp là một tổng của các đồng xu. Viên bi $t$ ở trong hộp $j$ hoặc không, với các xác suất $\frac{1}{n}$ và $1 - \frac{1}{n}$. Với $n$ viên bi, tải trung bình là $1$, và chúng ta cần xác suất để tải bằng $10$ hoặc hơn. Xác suất này phải nhỏ hơn $\frac{1}{n}$ nhiều, vì cận hợp trên $n$ hộp nhân nó với $n$. Bất đẳng thức Chebyshev chỉ cho $\operatorname{Var}(X_j)/81 \le \frac{1}{81}$, một số không phụ thuộc $n$. Phương pháp Chernoff cho một cận giảm nhanh hơn mọi lũy thừa của ngưỡng.

Trong mục này, $N$ là số đồng xu, và $X_1, \dots, X_N$ là các biến ngẫu nhiên độc lập nhận giá trị trong $\{0, 1\}$. Ta viết $p_i = \mathbb{P}(X_i = 1)$, $X = X_1 + \dots + X_N$ và $\mu = \mathbb{E}X = p_1 + \dots + p_N$. Các $p_i$ có thể khác nhau. Khi tất cả chúng bằng $p$, tổng $X$ có phân phối $\operatorname{Bin}(N, p)$. Phần thứ nhất của @thm:chernoff-bound (P1, Chương 10) nói rằng $\mathbb{P}(X \ge a) \le e^{-ta} \, \mathbb{E}[e^{tX}]$ với mỗi $t \ge 0$. Với các tổng của các đồng xu, [[moment-generating-function|hàm sinh mômen]] có một cận đơn giản, và $t$ tốt nhất cho **cận Chernoff dạng nhân**. Nó chặn xác suất để $X$ vượt trung bình của nó một thừa số $1 + \delta$.

::: theorem thm:bins-chernoff (Cận Chernoff dạng nhân) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $N \ge 1$, và cho $X_1, \dots, X_N$ là các biến ngẫu nhiên độc lập nhận giá trị trong $\{0, 1\}$. Đặt $X = X_1 + \dots + X_N$ và $\mu = \mathbb{E}X$. Cho $\mu_H$ là một số với $\mu_H \ge \mu$ và $\mu_H > 0$. Khi đó với mỗi $\delta > 0$

$$ \mathbb{P}\bigl(X \ge (1 + \delta)\mu_H\bigr) \le \Bigl( \frac{e^\delta}{(1 + \delta)^{1 + \delta}} \Bigr)^{\mu_H} . $$ {#eq:bins-chernoff}

Nói riêng, nếu $\mu > 0$ thì cận này đúng với $\mu_H = \mu$.
:::

::: proof
Cố định $t > 0$. Với mỗi $i$,
$$ \mathbb{E}\bigl[e^{tX_i}\bigr] = 1 - p_i + p_i e^t = 1 + p_i (e^t - 1) \le \exp\bigl(p_i (e^t - 1)\bigr) , $$
vì $1 + x \le e^x$ với mọi số thực $x$. Các $X_i$ độc lập, nên hàm sinh mômen của $X$ là tích các hàm sinh mômen của các $X_i$ (@thm:mgf-sum-independent). Do đó
$$ \mathbb{E}\bigl[e^{tX}\bigr] = \prod_{i=1}^{N} \mathbb{E}\bigl[e^{tX_i}\bigr] \le \exp\bigl(\mu (e^t - 1)\bigr) \le \exp\bigl(\mu_H (e^t - 1)\bigr) . $$
Bước cuối dùng $\mu \le \mu_H$ và $e^t - 1 > 0$. Bây giờ áp dụng phần thứ nhất của @thm:chernoff-bound với $a = (1 + \delta)\mu_H$:
$$ \mathbb{P}\bigl(X \ge (1 + \delta)\mu_H\bigr) \le \exp\bigl(\mu_H (e^t - 1) - t (1 + \delta) \mu_H\bigr) . $$
Chọn $t = \ln(1 + \delta)$, một số dương. Khi đó $e^t - 1 = \delta$, và số mũ là $\mu_H \bigl(\delta - (1 + \delta)\ln(1 + \delta)\bigr)$. Đây là lôgarit của vế phải của @eq:bins-chernoff.
:::

Cách chọn $t$ này là tốt nhất: đạo hàm của số mũ theo $t$ là $\mu_H (e^t - 1 - \delta)$, và nó bằng không tại $t = \ln(1 + \delta)$. Viết $\varphi(\delta) = (1 + \delta)\ln(1 + \delta) - \delta$. Khi đó @eq:bins-chernoff trở thành $\mathbb{P}(X \ge (1 + \delta)\mu_H) \le e^{-\mu_H \varphi(\delta)}$, và $\varphi(\delta) > 0$ với $\delta > 0$, vì $\varphi(0) = 0$ và $\varphi'(\delta) = \ln(1 + \delta) > 0$. Có một giá trị thường gặp lại. Với $1 + \delta = e$ ta được $\varphi(e - 1) = 1$, nên

$$ \mathbb{P}(X \ge e \mu_H) \le e^{-\mu_H} . $$ {#eq:bins-chernoff-e}

Số $\mu_H$ có ích khi ta chỉ biết một cận trên của trung bình. Cho $N = 200$, và cho mỗi $p_i$ nhiều nhất là $\frac{1}{10}$, nên $\mu \le 20$. Với $\mu_H = 20$ và $\delta = 1$, @eq:bins-chernoff cho $\mathbb{P}(X \ge 40) \le (e/4)^{20} = 4.41 \cdot 10^{-4}$, dù các $p_i$ là bao nhiêu. Một cận dưới của $\mu$ không giúp được theo cách này cho đuôi trên.

Cận của @thm:bins-chernoff có số mũ tốt nhất mà chứng minh của nó cho được, nhưng dạng của nó khó dùng. Sau đây là ba dạng đơn giản hơn.

::: corollary cor:bins-chernoff-forms (Các dạng đơn giản của cận) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $X$ và $\mu$ như trong @thm:bins-chernoff, với $\mu > 0$.

1. Với $0 < \delta \le 1$, $\mathbb{P}\bigl(X \ge (1 + \delta)\mu\bigr) \le e^{-\delta^2 \mu/3}$.
2. Với mọi $R \ge 6\mu$, $\mathbb{P}(X \ge R) \le 2^{-R}$.
3. Với $0 < \delta < 1$, $\mathbb{P}\bigl(X \le (1 - \delta)\mu\bigr) \le \Bigl( \dfrac{e^{-\delta}}{(1 - \delta)^{1 - \delta}} \Bigr)^{\mu} \le e^{-\delta^2 \mu/2}$.
:::

::: proof
Phần 1. Theo @thm:bins-chernoff, chỉ cần chứng minh $\varphi(\delta) \ge \delta^2/3$ với $0 \le \delta \le 1$. Đặt $f(\delta) = \delta^2/3 - \varphi(\delta)$. Khi đó $f(0) = 0$ và $f'(\delta) = \frac{2\delta}{3} - \ln(1 + \delta)$. Hơn nữa, $f''(\delta) = \frac{2}{3} - \frac{1}{1 + \delta}$ âm với $\delta < \frac{1}{2}$ và dương với $\delta > \frac{1}{2}$. Vậy $f'$ giảm trên $[0, \frac{1}{2}]$ và tăng trên $[\frac{1}{2}, 1]$, và giá trị lớn nhất của nó trên $[0, 1]$ đạt tại một đầu mút. Cả hai giá trị tại hai đầu mút nhiều nhất là $0$: $f'(0) = 0$ và $f'(1) = \frac{2}{3} - \ln 2 < 0$. Vậy $f' \le 0$ trên $[0, 1]$, và $f(\delta) \le f(0) = 0$.

Phần 2. Đặt $1 + \delta = R/\mu$, nên $1 + \delta \ge 6$. Vì $e^\delta \le e^{1 + \delta}$, @thm:bins-chernoff cho
$$ \begin{aligned} \mathbb{P}(X \ge R) &\le \Bigl( \frac{e^{1 + \delta}}{(1 + \delta)^{1 + \delta}} \Bigr)^{\mu} = \Bigl( \frac{e}{1 + \delta} \Bigr)^{(1 + \delta)\mu} \\ &\le \Bigl( \frac{e}{6} \Bigr)^{R} \le 2^{-R} , \end{aligned} $$
trong đó bước cuối dùng $e < 3$.

Phần 3. Cố định $t > 0$. Biến $e^{-tX}$ dương, nên bất đẳng thức Markov (@thm:markov-inequality) cho
$$ \begin{aligned} \mathbb{P}\bigl(X \le (1 - \delta)\mu\bigr) &= \mathbb{P}\bigl(e^{-tX} \ge e^{-t(1 - \delta)\mu}\bigr) \\ &\le e^{t(1 - \delta)\mu} \, \mathbb{E}\bigl[e^{-tX}\bigr] . \end{aligned} $$
Như trong chứng minh của @thm:bins-chernoff với $-t$ thay cho $t$, $\mathbb{E}[e^{-tX}] \le \exp(\mu(e^{-t} - 1))$. Chọn $t = -\ln(1 - \delta) > 0$, nên $e^{-t} - 1 = -\delta$. Số mũ của cận là $\mu\bigl(-\delta - (1 - \delta)\ln(1 - \delta)\bigr)$, và điều này cho cận thứ nhất. Để có cận thứ hai, hãy khai triển $\ln(1 - \delta) = -\sum_{k \ge 1} \delta^k/k$:
$$ \begin{aligned} (1 - \delta)\ln(1 - \delta) &= -\sum_{k \ge 1} \frac{\delta^k}{k} + \sum_{k \ge 1} \frac{\delta^{k+1}}{k} \\ &= -\delta + \sum_{k \ge 2} \frac{\delta^k}{k(k-1)} \ge -\delta + \frac{\delta^2}{2} . \end{aligned} $$
Vậy $-\delta - (1 - \delta)\ln(1 - \delta) \le -\delta^2/2$.
:::

::: example ex:bins-chernoff-coins (Một trăm đồng xu cân đối)
Tung $N = 100$ đồng xu cân đối, nên $\mu = 50$. Xác suất để có ít nhất $75$ mặt ngửa là bao nhiêu? Ở đây $(1 + \delta)\mu = 75$ cho $\delta = \frac{1}{2}$. Bảng dưới đây so sánh đuôi chính xác với @thm:bins-chernoff, với phần 1 của @cor:bins-chernoff-forms, và với bất đẳng thức Hoeffding (@thm:hoeffding), vốn cho $e^{-2s^2/N}$ đối với $X - \mu \ge s$. Cột thứ hai làm như vậy cho $60$ mặt ngửa, với $\delta = \frac{1}{5}$.

| Cận | $75$ mặt ngửa | $60$ mặt ngửa |
| --- | --- | --- |
| $\mathbb{P}(X \ge a)$ chính xác | $2.81814 \cdot 10^{-7}$ | $0.028444$ |
| @thm:bins-chernoff | $0.00447216$ | $0.390904$ |
| $e^{-\delta^2\mu/3}$ | $0.0155039$ | $0.513417$ |
| $e^{-2s^2/N}$ | $3.72665 \cdot 10^{-6}$ | $0.135335$ |

Với các đồng xu cân đối, cận Hoeffding là tốt nhất trong ba cận, như @fig:bins-chernoff cho thấy. Cận dạng nhân thắng khi $\mu$ nhỏ so với $N$. Tải của một hộp là một trường hợp như vậy: $N = n$ viên bi và $\mu = 1$. Cận Hoeffding cho tải $1 + s$ là $e^{-2s^2/n}$, một số gần $1$ khi $s$ gần $\ln n$. Cận của @thm:bins-chernoff với $\mu = 1$ và $a = 1 + \delta$ là $e^{\delta}/a^{a} \le (e/a)^a$, và số này nhỏ hơn $n^{-2}$ với $a$ gần $3\ln n/\ln \ln n$. @sec:bins-max-load làm chi tiết việc này.
:::

::: figure fig:bins-chernoff {fig=d15-bins-chernoff width=0.85}
Các đuôi của số mặt ngửa $X$ trong $100$ đồng xu cân đối, với $a = 51, \dots, 100$, trên thang lôgarit. Các đường cong là $\mathbb{P}(X \ge a)$ chính xác (nét liền), cận của @thm:bins-chernoff (nét đứt), dạng $e^{-\delta^2\mu/3}$ của @cor:bins-chernoff-forms (nét chấm) và cận Hoeffding (nét gạch chấm). Đường thẳng đứng đánh dấu $a = 75$. Mọi cận đều nằm phía trên đuôi chính xác.
:::

::: pitfall pit:bins-chernoff-half (Hằng số một phần hai trong số mũ)
Dạng $e^{-\delta^2\mu/2}$ chỉ là một cận cho đuôi dưới. Với đuôi trên, phương pháp cho $e^{-\mu\varphi(\delta)}$, và $\varphi(\delta) < \delta^2/2$ với mọi $\delta > 0$ (@exr:bins-chernoff-half). Với $\delta = 1$ và $\mu = 10$, @eq:bins-chernoff là $0.0210$, còn $e^{-\delta^2\mu/2} = e^{-5} = 0.00674$. Phía trên trung bình, hãy dùng hằng số $\frac{1}{3}$ của phần 1.
:::

::: check chk:bins-chernoff

1. Cho $X \sim \operatorname{Bin}(N, p)$ với $Np = 5$. Hãy chặn $\mathbb{P}(X \ge 10)$ bằng phần 1 của @cor:bins-chernoff-forms.
2. Bước nào trong chứng minh của @thm:bins-chernoff dùng việc các $X_i$ độc lập?
3. Bạn chỉ biết rằng $\mu \le \mu_H$. Bạn có thể chặn $\mathbb{P}(X \le (1 - \delta)\mu_H)$ bằng phần 3 không?
:::
