---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/solutions.md
source_hash: "44784e50"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:taub-opening
1. Trung bình của $\psi(\frac xn)$ là $\sum_{n \le x} \frac1n \, q \big( \frac xn \big)$ với $q(y) = \psi(y)/y \to c$ và $q$ bị chặn. Với $\varepsilon$ cho trước, ta có $|q(y) - c| \le \varepsilon$ khi $y \ge Y$. Các số hạng với $n > \frac xY$ có tổng các trọng bị chặn, nên trung bình là $c \ln x + r(x)$ với $|r(x)| \le \varepsilon \ln x + O(1)$. Theo @eq:taub-factorial-mean, trung bình này cũng là $\ln x + O(1)$. Do đó $c = 1$.
2. Với $y = e^u$ và $t = e^x$, trung bình là $\int_{-\infty}^{x} e^{-(x - u)} h(u) \, du$. Vậy $k(v) = e^{-v}$ với $v \ge 0$ và $k(v) = 0$ với $v < 0$.
3. Không có $C$ nào. Với $n$ lẻ ta có $n a_n = -n$, và các số này không có cận dưới.
:::

::: answer chk:taub-tauber
1. Nhiều nhất là $0.01 + 0.01 = 0.02$.
2. Các trung bình Abel tiến tới $\frac12$. Trung bình $\frac1n \sum_{k=1}^{n} k (-1)^k$ bằng $\frac12$ với $n$ chẵn và bằng $-\frac{n + 1}{2n}$ với $n$ lẻ. Trung bình này không tiến tới 0, nên chuỗi không hội tụ.
3. Hai hàm $-x$ và $\lfloor x \rfloor$ giảm chậm. Hàm $-x^2$ thì không, vì hàm này giảm hơn $2x\delta$ trên $[x, x + \delta]$. Hàm $-\lfloor x \rfloor$ cũng không, vì hàm này giảm 1 tại mỗi số nguyên.
:::

::: answer chk:taub-karamata
1. Ta có $D(x) = \frac{1}{1 - x} + \frac{1}{1 + x}$, nên $(1 - x) D(x) \to 1 = A$. Các số hạng là $2, 0, 2, 0, \dots$, và $\frac1N \sum_{n \le N} d_n \to 1$.
2. Ta có $p(0) \le g(0) = 0$, và $P(1) \ge g(1) = 1$.
3. Định lý không áp dụng được. Ta có $n a_n = (-1)^n \sqrt n$, và các số này không bị chặn dưới. Chuỗi hội tụ, vì các số hạng đan dấu và có giá trị tuyệt đối giảm về 0.
:::

::: answer chk:taub-division
1. Giá trị là $\frac12$, tức là giá trị ở chính giữa phần tuyến tính.
2. Với $0 \le A < 1$. Theo @ex:taub-zero, biến đổi bằng 0 tại $\xi = \pm 1$, và không có không điểm nào với $|\xi| < 1$.
3. Ở ngoài đoạn này, $\hat V$ không bằng 1, và $1 - \hat w = \hat k / \hat k(\xi_0)$ không còn đúng. Ở đó ta dùng $\hat G = 0$ để thấy rằng $\hat E = 0$.
:::

::: answer chk:taub-wiener
1. Với $k(x) = e^{-|x|}$ ta có $\hat k(0) = 2$, nên $c = 3$. Biến đổi không có không điểm. Trung bình trên $[x, x + 1]$ có một nhân với tích phân bằng 1, nên giới hạn của trung bình này là 3.
2. Câu trả lời là “không”: một hàm liên tục đều luôn giảm chậm.
3. Phần thứ nhất, vì biến đổi của $\mathbf{1}_{[0, 1]}$ bằng 0 tại $\xi = 1$.
:::

::: answer chk:taub-littlewood
1. Với $k(v) = e^{-v}$ khi $v \ge 0$, ta có $\hat k(\xi) = \int_0^\infty e^{-v (1 + 2\pi i \xi)} \, dv = \frac{1}{1 + 2\pi i \xi}$.
2. Theo @prop:taub-abel-kernel và @thm:taub-pitt, $h(x) \to 2$, vì $\hat k(0) = 1$.
3. Ta có $(k * h)(x) = \operatorname{Re} \big( \hat k(1) e^{2\pi i x} \big)$. Hàm này dao động giữa $\pm 0.000325$, còn $h$ dao động giữa $\pm 1$. Một bảng các trung bình Abel với ba chữ số thập phân sẽ chỉ cho thấy các số không.
:::

::: answer chk:taub-prime
1. Giới hạn là $2 (u - 2) - (u - a - 2) - (u - b - 2) = a + b$.
2. Khi và chỉ khi $\frac ab$ vô tỉ. Biến đổi tại $\xi \ne 0$ bằng 0 khi và chỉ khi $e^{-2\pi i a \xi} = e^{-2\pi i b \xi} = 1$, tức là khi $a\xi$ và $b\xi$ là các số nguyên. Nếu $\frac ab = \frac mn$ với các số nguyên $m, n \ge 1$ thì $\xi = \frac ma = \frac nb$ là một điểm như vậy.
3. Ta có $\pi(2x) \frac{\ln x}{x} = \frac{\pi(2x) \ln 2x}{2x} \cdot 2 \cdot \frac{\ln x}{\ln 2x} \to 2$. Ta trừ đi $\pi(x) \frac{\ln x}{x} \to 1$.
:::

::: answer chk:taub-ikehara
1. Ta có $F(s) = \sum_m m^{-2s} = \zeta(2s)$. Hàm này liên tục với $\operatorname{Re} s \ge 1$, nên $c = 0$. Hệ quả nói rằng số các số chính phương không vượt quá $x$ chia cho $x$ tiến tới 0. Kết quả này đúng, vì có $\lfloor \sqrt x \rfloor$ số như vậy.
2. Trong giới hạn $\sigma \to 0+$ ở vế trái. Các hàm dưới dấu tích phân chứa $h$ đều $\ge 0$ và tăng, nên định lý hội tụ đơn điệu áp dụng được, dù ta chưa biết $F_\lambda * h$ hữu hạn. Bước 2 lại dùng $F_1 \ge 0$.
3. Hàm $S(t)$ là tổng ứng với $a_n = 1$, nên $f(s) = \frac{\zeta(s)}{s}$. Khi đó $f(s) - \frac{1}{s - 1} = \frac1s \big( \zeta(s) - \frac{1}{s - 1} - 1 \big)$, và hàm này liên tục với $\operatorname{Re} s \ge 1$ theo @thm:gz-zeta-continuation.
:::

::: answer chk:taub-remainder
1. Với $n = 6$: $\mu(3) \ln 2 + \mu(2) \ln 3 = -\ln 6$, và $-\mu(6) \ln 6 = -\ln 6$. Với $n = 12$: các ước có $\Lambda(\frac nd) \ne 0$ là $d = 6, 3, 4$, và $\mu(6) \ln 2 + \mu(3) \ln 2 + \mu(4) \ln 3 = 0$. Với $n = 8$: $(\mu(4) + \mu(2) + \mu(1)) \ln 2 = 0$.
2. Gọi $E(x)$ và $U(x)$ lần lượt là số các số như vậy có một số chẵn thừa số nguyên tố và có một số lẻ thừa số nguyên tố. Khi đó $E + U = Q$ và $E - U = M$. Vậy $E = \frac12 (Q + M) = \frac12 \big( \frac{6}{\pi^2} + o(1) \big) x$.
3. Hàm $R(y) = \psi(y) - \lfloor y \rfloor$ có giá trị tuyệt đối không vượt quá $\varepsilon y + 1$ với $y \ge Y$. Vậy các số hạng với $d \le \frac xY$ có tổng không vượt quá $\varepsilon x (1 + \ln x) + \frac xY$. Ta chia cho $x \ln x$ và thấy rằng giới hạn trên của $|M(x)|/x$ không vượt quá $\varepsilon$.
:::

::: answer chk:taub-link-prime-numbers
1. Với $x = e^t$, tích phân là $\int_1^\infty \frac{\psi(x) - x}{x^2} \, dx$. Sự hội tụ của tích phân này kéo theo $\psi(x) \sim x$, vì $\psi$ không giảm.
2. Bước “không có không điểm”. Công thức sẽ cho $\hat K \big( \frac{\tau}{2\pi} \big) = 0$, và ta không dùng được định lý Wiener cho $K$.
:::

## Bài tập

::: solution exr:taub-cosine
1. Đặt $f(x) = \sum_{n \ge 1} \frac{\cos n\theta}{n} x^n$. Ta lấy đạo hàm từng số hạng ở bên trong khoảng hội tụ:
$$ f'(x) = \operatorname{Re} \sum_{n=1}^{\infty} e^{i n \theta} x^{n-1} = \operatorname{Re} \frac{e^{i\theta}}{1 - x e^{i\theta}} = \frac{\cos \theta - x}{1 - 2x \cos \theta + x^2} . $$
Đây là đạo hàm của $-\frac12 \ln (1 - 2x \cos \theta + x^2)$, và cả hai hàm bằng 0 tại $x = 0$.
2. Khi $x \to 1-$, hàm này tiến tới $-\frac12 \ln (2 - 2 \cos \theta) = -\frac12 \ln \big( 4 \sin^2 \frac\theta2 \big) = -\ln \big( 2 \sin \frac\theta2 \big)$, vì $0 < \frac\theta2 < \pi$. Vì $n |a_n| \le 1$, @cor:taub-littlewood cho sự hội tụ tới giá trị này. Định lý thứ nhất của Tauber cần $n a_n = \cos n\theta \to 0$, và điều kiện này sai: nếu $\cos n\theta$ gần 0 thì $\cos 2n\theta = 2 \cos^2 n\theta - 1$ gần $-1$.
3. Với $\theta = 0$, hàm là $-\ln (1 - x)$ và tiến tới vô cùng. Chuỗi là chuỗi điều hòa, và phân kỳ. Giả thiết về giới hạn của $f$ không đúng.
:::

::: solution exr:taub-shift
1. Cận vẫn như cũ. Với $\varepsilon$ cho trước, ta lấy cùng $\delta$, và lấy $X - a$ thay cho $X$.
2. Nếu $\delta_1, X_1$ và $\delta_2, X_2$ ứng với $\frac\varepsilon2$ cho hai hàm thì $\delta = \min(\delta_1, \delta_2)$ và $X = \max(X_1, X_2)$ ứng với $\varepsilon$ cho tổng. Tổng của hai cận là một cận của tổng hai hàm.
3. Đặt $h(x) = 1 - (x - \lfloor x \rfloor)$, như trong @fig:taub-slowly. Hàm $-h$ giảm 1 tại mỗi số nguyên, và không $\delta$ nào dùng được với $\varepsilon < 1$. Hàm hằng $-1$ bị chặn và giảm chậm, và tích của hàm này với $h$ là $-h$. Vậy tích không nhất thiết giảm chậm. Đối với hai hàm cũng $\ge 0$, tích giảm chậm: với $0 \le h_1, h_2 \le M$, ta có $h_1(y) h_2(y) - h_1(x) h_2(x) = (h_1(y) - h_1(x)) h_2(y) + h_1(x) (h_2(y) - h_2(x)) \ge -2M\varepsilon$.
:::

::: solution exr:taub-trapezoid-kernel
1. Với $x \ne 0$, tích phân là số thực, vì thừa số thứ nhất là hàm chẵn. Lấy tích phân từng phần,
$$ 2 \int_0^\lambda \Big( 1 - \frac\xi\lambda \Big) \cos 2\pi x \xi \, d\xi = \frac{2}{\lambda} \int_0^\lambda \frac{\sin 2\pi x \xi}{2\pi x} \, d\xi = \frac{1 - \cos 2\pi \lambda x}{2 \pi^2 \lambda x^2} = \frac{\sin^2 \pi \lambda x}{\pi^2 \lambda x^2} = F_\lambda(x) . $$
Với $x = 0$, tích phân là diện tích $\lambda = F_\lambda(0)$ của tam giác.
2. Theo phần 1, $F_\lambda(x) = \frac{1 - \cos 2\pi\lambda x}{2\pi^2 \lambda x^2}$. Vậy
$$ V_r(x) = \frac{2 (1 - \cos 4\pi r x)}{4 \pi^2 r x^2} - \frac{1 - \cos 2\pi r x}{2\pi^2 r x^2} = \frac{\cos 2\pi r x - \cos 4 \pi r x}{2\pi^2 r x^2} . $$
Hơn nữa, $V_r(0) = 2 \cdot 2r - r = 3r$. Với $rx = \frac12$, tử số là $-1 - 1 = -2$, nên $V_r \big( \frac{1}{2r} \big) = -\frac{4r}{\pi^2} < 0$.
3. Giả sử $v \ge 0$ hầu khắp nơi. Khi đó $\int v = \hat v(0) = 1$, và $\operatorname{Re} \hat v(r) = \int v(x) \cos 2\pi r x \, dx = 1$. Vậy $\int v(x) (1 - \cos 2\pi r x) \, dx = 0$. Hàm dưới dấu tích phân $\ge 0$, và $1 - \cos 2\pi r x$ chỉ bằng 0 trên một tập đếm được. Vậy $v = 0$ hầu khắp nơi, và kết quả này mâu thuẫn với $\int v = 1$.
:::

::: solution exr:taub-alternating
1. Ta có $f(x) = \frac{1}{1 + x}$ và $f(1 - \frac1N) = \frac{N}{2N - 1}$. Tổng riêng $s_N$ bằng 1 với $N$ chẵn và bằng 0 với $N$ lẻ. Vậy hiệu là $\frac{N - 1}{2N - 1}$ hoặc $-\frac{N}{2N - 1}$, và luân phiên đến gần $\frac12$ và gần $-\frac12$.
2. Chuỗi lũy thừa hội tụ với $0 \le x < 1$ và $f(x) \to \frac12$. Vậy các giả thiết về trung bình đúng. Hai điều kiện $n a_n \to 0$ và $n a_n \ge -C$ đều sai, vì $n a_n = -n$ với $n$ lẻ.
3. Hàm $f'(x) = -\frac{1}{(1 + x)^2}$ bị chặn, nên $(1 - x) f'(x) \to 0$. Ở đây, bước 1 của chứng minh có kết luận đúng, dù giả thiết của bước này sai. Bước 2 không còn đúng: không có hằng số $C$ nào để mọi số $n a_n + C$ đều $\ge 0$, và định lý Karamata không áp dụng được. Kết luận của định lý này cũng sai, vì $\frac1n \sum_{k \le n} k a_k$ gần $\pm \frac12$.
:::

::: solution exr:taub-power-weight
1. Với $t = e^{-v}$ rồi $y = (m + 1) v$,
$$ \int_0^1 t^m w(t) \, dt = \frac{1}{\Gamma(\alpha)} \int_0^\infty e^{-(m+1) v} v^{\alpha - 1} \, dv = \frac{1}{\Gamma(\alpha)} \cdot \frac{\Gamma(\alpha)}{(m + 1)^\alpha} = (m + 1)^{-\alpha} . $$
Với $q(t) = t^m$ và $y = x^{m+1}$,
$$ (1 - x)^\alpha \sum_{n=0}^{\infty} d_n x^{n (m+1)} = \Big( \frac{1 - x}{1 - x^{m+1}} \Big)^\alpha (1 - y)^\alpha D(y) \to \frac{A}{(m + 1)^\alpha} \qquad (x \to 1-) . $$
Cả hai vế của khẳng định đều tuyến tính theo $q$.
2. Lấy $g$, $G_+$, $G_-$ như trong chứng minh của @thm:taub-karamata, với $0 < \eta \le \frac14$, và chọn $p$ và $P$ như ở đó. Khi đó $p \le g \le P$ và $P - p \le (G_+ - G_-) + 4\eta$. Hàm $G_+ - G_-$ không vượt quá $e$, và bằng 0 ở ngoài $[\frac1e - \eta, \frac1e + \eta]$. Trên $[\frac1e - \frac14, \frac1e + \frac14]$, trọng $w$ bị chặn, và $\int_0^1 w \, dt = 1$ theo phần 1. Vậy $\int_0^1 (P - p) w \, dt = O(\eta)$, với một hằng số phụ thuộc vào $\alpha$. Như trong bước 2 của chứng minh đó, các giới hạn của $(1 - e^{-1/N})^\alpha \sum_{n \le N} d_n$ nằm giữa $A \int p w$ và $A \int P w$. Vậy dãy này tiến tới
$$ A \int_0^1 g w \, dt = \frac{A}{\Gamma(\alpha)} \int_{1/e}^{1} \Big( \ln \frac1t \Big)^{\alpha - 1} \frac{dt}{t} = \frac{A}{\Gamma(\alpha)} \int_0^1 v^{\alpha - 1} \, dv = \frac{A}{\alpha \Gamma(\alpha)} = \frac{A}{\Gamma(1 + \alpha)} . $$
Cuối cùng, $N^\alpha (1 - e^{-1/N})^\alpha \to 1$.
3. Ở đây $d_n = n + 1$, $\alpha = 2$ và $A = 1$. Tổng là $\frac{(N + 1)(N + 2)}{2}$, và chia cho $N^2$ thì tiến tới $\frac12 = \frac{1}{\Gamma(3)}$.
:::

::: solution exr:taub-cesaro
1. Với $n$ lớn ta có $m > n$, và trung bình là
$$ \frac{(m + 1) \sigma_m - (n + 1) \sigma_n}{m - n} = \sigma_m + \frac{n + 1}{m - n} (\sigma_m - \sigma_n) . $$
Ở đây $\frac{n + 1}{m - n} \to \frac{1}{\lambda - 1}$ bị chặn, và $\sigma_m - \sigma_n \to 0$. Vậy giới hạn là $s$.
2. Với $n < k \le m$ ta có $s_k - s_n = \sum_{j=n+1}^{k} a_j \ge -C \, \frac{k - n}{n} \ge -C (\lambda - 1)$. Lấy trung bình theo $k$, ta được $s_n \le (\text{trung bình}) + C (\lambda - 1)$. Vậy giới hạn trên của $s_n$ không vượt quá $s + C (\lambda - 1)$.
3. Đặt $l = \lfloor n / \lambda \rfloor$. Trung bình của $s_k$ theo $l < k \le n$ tiến tới $s$ như trong phần 1, vì $\frac{l + 1}{n - l} \to \frac{1}{\lambda - 1}$. Với các $k$ này ta có $s_n - s_k \ge -C \, \frac{n - k}{k + 1} \ge -C \, \frac{n - l}{l + 1}$. Vì $l + 1 > \frac n\lambda$ và $n - l < n - \frac n\lambda + 1$, số này ít nhất là $-C \big( \lambda - 1 + \frac\lambda n \big)$. Vậy giới hạn dưới của $s_n$ ít nhất là $s - C (\lambda - 1)$. Cả hai cận đúng với mỗi $\lambda > 1$, nên $s_n \to s$.
:::

::: solution exr:taub-fourier
1. Theo @thm:bv-jordan, hàm $f$ bị chặn và có các giới hạn một phía. Cố định $\theta$, đặt $a_0 = \hat f(0)$ và $a_n = \hat f(n) e^{in\theta} + \hat f(-n) e^{-in\theta}$ với $n \ge 1$. Các tổng riêng của $\sum a_n$ là $S_N(\theta)$, và các trung bình cộng $\sigma_N$ là các trung bình Fejér. Theo phần 3 của @thm:fejr-fejer, các trung bình này tiến tới $s = \frac12 (f(\theta+) + f(\theta-))$. Theo @prop:fser-bounded-variation, $n |a_n| \le \frac{2V}{\pi}$. Ta áp dụng @exr:taub-cesaro với $C = \frac{2V}{\pi}$ cho các phần thực và cho các phần ảo.
2. Bây giờ $\sigma_N \to f$ đều, theo phần 1 của @thm:fejr-fejer. Gọi $\varepsilon_n$ là cận trên đúng của $|\sigma_N(\theta) - f(\theta)|$ theo mọi $\theta$ và mọi $N \ge n$. Trong lời giải của @exr:taub-cesaro, trung bình theo $n < k \le m$ khác $s$ một lượng không vượt quá $\varepsilon_n + 2 \varepsilon_n \frac{n + 1}{m - n}$, và hằng số $C$ không phụ thuộc vào $\theta$. Điều tương tự đúng cho trung bình theo $l < k \le n$, với $\varepsilon_l$. Vậy với mỗi $\lambda > 1$ có $n_0$ sao cho phần thực và phần ảo của $S_n(\theta) - f(\theta)$ có giá trị tuyệt đối không vượt quá $2C (\lambda - 1)$ với mọi $n \ge n_0$ và mọi $\theta$, nếu $C > 0$. Với $C = 0$, hàm này là hằng số. Đó là sự hội tụ đều.
:::

::: solution exr:taub-closure-l2
1. Gọi $T$ là bao đóng của tập các tổ hợp tuyến tính. Theo @thm:hilb-decomposition, $T = L^2(\mathbb{R})$ khi và chỉ khi 0 là hàm $g \in L^2(\mathbb{R})$ duy nhất trực giao với mọi tịnh tiến. Biến đổi của $k(\cdot - y)$ là $e^{-2\pi i y \xi} \hat k(\xi)$. Theo @thm:plch-plancherel, tích trong của $g$ và $k(\cdot - y)$ là
$$ \int_{\mathbb{R}} \hat g(\xi) \, \overline{\hat k(\xi)} \, e^{2\pi i y \xi} \, d\xi . $$
Hàm $H = \hat g \, \overline{\hat k}$ thuộc $L^1(\mathbb{R})$, và tích phân này là $\hat H(-y)$. Vậy $g$ trực giao với mọi tịnh tiến khi và chỉ khi $\hat H = 0$, tức là khi và chỉ khi $H = 0$ hầu khắp nơi (@cor:ftr-injective). Nếu $\hat k \ne 0$ hầu khắp nơi thì $\hat g = 0$ hầu khắp nơi và $g = 0$. Nếu $\hat k = 0$ trên một tập có độ đo dương, lấy một tập con $B$ của tập này có độ đo dương và hữu hạn, và lấy $g$ là hàm có $\hat g = \mathbf{1}_B$. Hàm này trực giao với mọi tịnh tiến, và khác 0.
2. Theo @ex:taub-zero, biến đổi chỉ bằng 0 tại các số nguyên $\xi \ne 0$, và các số này tạo thành một tập có độ đo 0. Vậy các tổ hợp trù mật trong $L^2(\mathbb{R})$. Theo @thm:taub-closure, chúng không trù mật trong $L^1(\mathbb{R})$.
:::

::: solution exr:taub-pi-psi
Một số nguyên tố $p \le x$ đóng góp $\ln p$ vào $\psi(x)$ với mỗi lũy thừa $p^j \le x$, và chỉ đóng góp vào $\vartheta(x)$ với $j = 1$. Một lũy thừa với $j \ge 2$ chỉ tồn tại khi $p \le \sqrt x$. Đóng góp của một số nguyên tố như vậy vào hiệu nhỏ hơn $\lfloor \frac{\ln x}{\ln p} \rfloor \ln p \le \ln x$, và có nhiều nhất $\sqrt x$ số nguyên tố như vậy. Từ đó $0 \le \psi(x) - \vartheta(x) \le \sqrt x \ln x$. Chia cho $x$, hiệu này tiến tới 0. Vậy hai khẳng định đầu tương đương.

Đối với $\vartheta$ và $\pi$, với $0 < \alpha < 1$ và $x > 1$ ta có
$$ \alpha \Big( \frac{\pi(x) \ln x}{x} - \frac{\ln x}{x^{1 - \alpha}} \Big) \le \frac{\vartheta(x)}{x} \le \frac{\pi(x) \ln x}{x} . $$
Bất đẳng thức bên phải đúng vì mỗi $\ln p$ không vượt quá $\ln x$. Để có bất đẳng thức bên trái, ta chỉ giữ lại các số nguyên tố $p > x^\alpha$. Có ít nhất $\pi(x) - x^\alpha$ số như vậy, và với mỗi số ta có $\ln p > \alpha \ln x$. Nếu $\pi(x) \ln x/x \to 1$ thì giới hạn trên của $\vartheta(x)/x$ không vượt quá 1, và giới hạn dưới ít nhất là $\alpha$ với mỗi $\alpha < 1$. Nếu $\vartheta(x)/x \to 1$ thì giới hạn dưới của $\pi(x) \ln x/x$ ít nhất là 1, và giới hạn trên không vượt quá $\frac1\alpha$ với mỗi $\alpha < 1$.
:::

::: solution exr:taub-nth-prime
1. Với $x = p_n$, định lý nói rằng $\frac{n \ln p_n}{p_n} \to 1$. Ta lấy lôgarit: $\ln n + \ln \ln p_n - \ln p_n \to 0$. Ta chia cho $\ln p_n \to \infty$ và dùng $\frac{\ln \ln p_n}{\ln p_n} \to 0$. Kết quả là $\frac{\ln n}{\ln p_n} \to 1$. Vậy
$$ \frac{p_n}{n \ln n} = \frac{p_n}{n \ln p_n} \cdot \frac{\ln p_n}{\ln n} \to 1 . $$
2. Với $x \ge 2$, đặt $n = \pi(x)$, nên $p_n \le x < p_{n+1}$. Theo giả thiết, $\frac{p_n}{n \ln n} \to 1$ và $\frac{p_{n+1}}{n \ln n} \to 1$, vì $\frac{(n + 1) \ln (n + 1)}{n \ln n} \to 1$. Vậy $\frac{x}{n \ln n} \to 1$ khi $x \to \infty$. Lấy lôgarit, ta được $\ln x - \ln n - \ln \ln n \to 0$ và $\frac{\ln x}{\ln n} \to 1$. Do đó $\frac{\pi(x) \ln x}{x} = \frac{n \ln n}{x} \cdot \frac{\ln x}{\ln n} \to 1$.
3. Các thương là $1.175$, $1.146$ và $1.137$. Các thương này không gần 1, và giảm chậm chạp. Thừa số $\frac{\ln p_n}{\ln n}$ bằng $1 + \frac{\ln \ln n}{\ln n}$ cộng với các số hạng nhỏ hơn, và chỉ tiến tới 1 một cách chậm chạp. Giá trị xấp xỉ $n (\ln n + \ln \ln n - 1)$ tốt hơn: với $n = 10000$, số nguyên tố chia cho giá trị này là $1.004$.
:::

::: solution exr:taub-phi
1. Với $\operatorname{Re} s > 1$, hai chuỗi $\zeta(s + 1) = \sum m^{-1-s}$ và $\sum \varphi(n) n^{-1-s}$ hội tụ tuyệt đối, vì $\varphi(n) \le n$. Tích của chúng là
$$ \sum_{N=1}^{\infty} N^{-1-s} \sum_{n \mid N} \varphi(n) = \sum_{N=1}^{\infty} N \cdot N^{-1-s} = \zeta(s) . $$
Theo @thm:gz-euler-product, $\zeta(s + 1) \ne 0$, và ta được phép chia.
2. Với $\operatorname{Re} s \ge 1$, hàm $\frac{1}{\zeta(s + 1)}$ chỉnh hình, vì $\operatorname{Re}(s + 1) \ge 2$. Theo @thm:gz-zeta-continuation, $\frac{\zeta(s)}{\zeta(s + 1)} - \frac{c}{s - 1}$ với $c = \frac{1}{\zeta(2)} = \frac{6}{\pi^2}$ thác triển được thành một hàm chỉnh hình ở gần mỗi điểm có $\operatorname{Re} s \ge 1$. Các số $\frac{\varphi(n)}{n}$ đều $\ge 0$, nên @cor:taub-ikehara-dirichlet cho khẳng định. Với $x = 10^4$, trung bình là $0.607938$, và $\frac{6}{\pi^2} = 0.607927$.
3. Đặt $B(t) = \sum_{n \le t} \frac{\varphi(n)}{n} = c t + r(t)$ với $\frac{r(t)}{t} \to 0$. Vì $n = x - \int_n^x dt$,
$$ \sum_{n \le x} \varphi(n) = \sum_{n \le x} n \, \frac{\varphi(n)}{n} = x B(x) - \int_0^x B(t) \, dt = c x^2 - \frac{c x^2}{2} + x r(x) - \int_0^x r(t) \, dt . $$
Hai số hạng cuối chia cho $x^2$ tiến tới 0. Vậy giới hạn là $\frac c2 = \frac{3}{\pi^2}$.
:::

::: solution exr:taub-zero-constant
1. Đặt $h(t) = e^{-t} S(t)$ với $t \ge 0$ và $h(t) = 0$ với $t < 0$, và đặt $\kappa = \frac{\lambda}{2\pi}$. Trong bước 1 của chứng minh @thm:taub-wiener-ikehara, với $c = 0$ và nhân $F_\kappa$, chỉ có mặt các giá trị của $f(1 + \sigma + 2\pi i \xi)$ với $|\xi| \le \kappa$, tức là $|\tau| \le \lambda$. Vậy $(F_\kappa * h)(x) = J_\kappa(x) \to 0$ khi $x \to \infty$. Vì $S$ không giảm, $h(t) \ge e^{-1} h(x)$ với $x \le t \le x + 1$. Như trong bước 2 của chứng minh đó,
$$ h(x) \le \frac{e}{b} \, (F_\kappa * h) \big( x + \tfrac12 \big) , \qquad b = \int_{-1/2}^{1/2} F_\kappa(y) \, dy > 0 , $$
và vế phải tiến tới 0.
2. Chuỗi $F(s) = \sum a_n n^{-s}$ hội tụ đều với $\operatorname{Re} s \ge 1$, vì $|a_n n^{-s}| \le \frac{a_n}{n}$. Vậy $F$ liên tục ở đó. Với $S(t) = \sum_{n \le e^t} a_n$ ta có $f(s) = \frac{F(s)}{s}$, và hàm này liên tục đều với $1 \le \operatorname{Re} s \le 2$, $|\operatorname{Im} s| \le 1$. Phần 1 cho $e^{-t} S(t) \to 0$. Chứng minh trực tiếp: với $x \ge Y \ge 1$,
$$ \frac1x \sum_{n \le x} a_n \le \frac1x \sum_{n \le Y} a_n + \sum_{n > Y} \frac{a_n}{n} . $$
Tổng cuối nhỏ khi $Y$ lớn, và sau đó số hạng thứ nhất nhỏ khi $x$ lớn.
:::

::: solution exr:taub-stieltjes
1. Với $q(t) = t^m$ ta có $x^\alpha \int_0^\infty e^{-xt} q(e^{-xt}) \, dU(t) = x^\alpha \omega((m + 1) x) \to A (m + 1)^{-\alpha}$. Với trọng $w$ của @exr:taub-power-weight, giới hạn là $A \int_0^1 q w \, d\tau$ với mỗi đa thức $q$, trong đó $\tau$ là biến trong $(0, 1)$. Lấy $p \le g \le P$ là các đa thức của lời giải đó, và đặt $x = \frac1T$. Với $0 \le t \le T$ ta có $e^{-xt} \ge \frac1e$ và
$$ e^{-xt} p(e^{-xt}) \le 1 \le e^{-xt} P(e^{-xt}) . $$
Với $t > T$ ta có $p(e^{-xt}) \le 0 \le P(e^{-xt})$, và theo tính liên tục, các bất đẳng thức này cũng đúng tại $t = T$. Vì $U$ không giảm, ta lấy tích phân các bất đẳng thức này trên $[0, T]$ và trên $[T, R]$, cho $R \to \infty$, và được
$$ \int_0^\infty e^{-xt} p(e^{-xt}) \, dU(t) \le U(T) - U(0) = U(T) \le \int_0^\infty e^{-xt} P(e^{-xt}) \, dU(t) . $$
Ta nhân với $x^\alpha = T^{-\alpha}$. Hai vế ngoài tiến tới $A \int p w$ và $A \int P w$, và cả hai số này khác $A \int g w = \frac{A}{\Gamma(1 + \alpha)}$ một lượng $O(\eta)$.
2. Cho $\lambda > 1$. Vì $u$ không giảm, $(\lambda - 1) T u(T) \le U(\lambda T) - U(T)$ và $(1 - \frac1\lambda) T u(T) \ge U(T) - U(\frac T\lambda)$. Ta chia cho $T^\alpha$ và dùng phần 1. Giới hạn trên của $T^{1 - \alpha} u(T)$ không vượt quá $B \, \frac{\lambda^\alpha - 1}{\lambda - 1}$, và giới hạn dưới ít nhất là $B \, \frac{1 - \lambda^{-\alpha}}{1 - \lambda^{-1}}$. Khi $\lambda \to 1$, cả hai số tiến tới $\alpha B = \frac{A}{\Gamma(\alpha)}$.
3. Hai bất đẳng thức ở đầu phần 2 cần tính đơn điệu này. Đặt $u(t) = 2$ với $2j \le t < 2j + 1$, $j = 0, 1, 2, \dots$, và $u(t) = 0$ trong các trường hợp khác. Khi đó $|U(T) - T| \le 1$, và $x \omega(x) = x^2 \int_0^\infty U(t) e^{-xt} \, dt \to 1$, nên $\alpha = 1$ và $A = 1$. Nhưng $u(T)$ không có giới hạn.
:::

::: solution exr:taub-lambert
1. Hàm $\ell$ dương, liên tục và giảm, và $\ell(w) \to 0$ khi $w \to \infty$. Thật vậy, $\frac{1}{\ell(w)} = \frac{e^w - 1}{w} = \sum_{j \ge 0} \frac{w^j}{(j + 1)!}$ tăng. Vì $a_n \ge -\frac Cn$ và $\sum \frac1n \ell(nw) < \infty$, các số hạng âm của $L(w)$ có tổng hữu hạn. Chuỗi hội tụ, nên các số hạng dương cũng có tổng hữu hạn. Với $\ell(\frac nt) = -\int_n^\infty \ell'(\frac yt) \, \frac{dy}{t}$ và @thm:fub-fubini,
$$ L \Big( \frac1t \Big) = \sum_{n=1}^{\infty} a_n \, \ell \Big( \frac nt \Big) = - \int_0^\infty s(y) \, \ell' \Big( \frac yt \Big) \, \frac{dy}{t} . $$
Với $t = e^x$ và $y = e^u$, đây là $\int k(x - u) h(u) \, du$. Hơn nữa, $k \ge 0$, và $\int k \, dv = -\int_0^\infty \ell'(y) \, dy = \ell(0) = 1$.
2. Với $y = e^{-v}$ ta có $\hat k(\xi) = -\int_0^\infty \ell'(y) \, y^{z} \, dy$ với $z = 2\pi i \xi$. Trước hết cho $0 < \operatorname{Re} z < 1$. Lấy tích phân từng phần, rồi dùng $\frac{1}{e^y - 1} = \sum_{m \ge 1} e^{-my}$ và @thm:fub-fubini,
$$ -\int_0^\infty \ell'(y) \, y^z \, dy = z \int_0^\infty \frac{y^{z}}{e^y - 1} \, dy = z \sum_{m=1}^{\infty} \frac{\Gamma(1 + z)}{m^{1 + z}} = z \, \Gamma(1 + z) \, \zeta(1 + z) . $$
Bây giờ đặt $z = \sigma + 2\pi i \xi$ và cho $\sigma \to 0+$. Ở vế trái, $|\ell'(y) y^z| \le |\ell'(y)| (1 + y)$, và hàm này khả tích, nên định lý hội tụ bị trội áp dụng được. Ở vế phải ta dùng @thm:gz-zeta-continuation, với $\xi = 0$ thì ở dạng $z \zeta(1 + z) \to 1$. Từ đó ta có cả hai công thức. Với $\xi \ne 0$, các thừa số $z$, $\Gamma(1 + z)$ và $\zeta(1 + z)$ khác 0, theo @cor:gz-gamma-no-zeros và @thm:gz-no-zeros-line.
3. Với $E = e^{nw}$ ta có $\frac{1}{E - 1} - \frac{2}{E^2 - 1} = \frac{1}{E + 1}$. Ta nhân với $nw \, a_n$ và cộng theo $n$. Khi $w \to 0+$, $L(w) \to s$. Vậy có $w_0 \in (0, 1]$ sao cho $|L(w) - L(2w)| \le 1$ và $|L(w)| \le |s| + 1$ với $0 < w \le w_0$. Ngoài ra $w \sum_{n \ge 1} \frac{C}{e^{nw} + 1} \le \frac{Cw}{e^w - 1} \le C$. Vậy với $d_n = n a_n + C \ge 0$,
$$ w \sum_{n=1}^{\infty} \frac{d_n}{e^{nw} + 1} \le 1 + C \qquad (0 < w \le w_0) . $$
Đặt $w = \frac1t$. Với $n \le t$, mẫu số không vượt quá $e + 1$. Vậy $\sum_{n \le t} d_n \le (e + 1)(1 + C) \, t$ với $t \ge \frac{1}{w_0}$. Với $1 \le t \le \frac{1}{w_0}$, tổng này bị chặn.
4. Với $w > 0$ ta có $0 \le 1 - \ell(w) \le \frac w2$, vì $\ell(w) + \frac w2 = \frac w2 \cdot \frac{e^{w/2} + e^{-w/2}}{e^{w/2} - e^{-w/2}} \ge 1$. Hơn nữa, $n |a_n| \le d_n + C$. Với $t \ge \frac{1}{w_0}$,
$$ \Big| s(t) - L \Big( \frac1t \Big) \Big| \le \sum_{n \le t} \frac{d_n + C}{n} \cdot \frac{n}{2t} + \sum_{n > t} \frac{d_n + C}{n} \cdot \frac{n/t}{e^{n/t} - 1} . $$
Tổng thứ nhất là $\frac{1}{2t} \sum_{n \le t} (d_n + C) = O(1)$ theo phần 3. Trong tổng thứ hai, $\frac nt > 1$, nên $\frac{1}{e^{n/t} - 1} \le \frac{e + 1}{e - 1} \cdot \frac{1}{e^{n/t} + 1}$, và theo phần 3, tổng này không vượt quá $\frac{e + 1}{e - 1} (1 + 2C)$. Vậy hàm $s(t)$ bị chặn với $t \ge \frac{1}{w_0}$, vì $|L(\frac1t)| \le |s| + 1$. Với $t$ nhỏ hơn, hàm $s(t)$ chỉ có hữu hạn giá trị.

Vậy $h$ bị chặn, $h$ giảm chậm theo @eq:taub-slowly-sums, $(k * h)(x) \to s = s \, \hat k(0)$, và $\hat k$ không có không điểm. Theo @thm:taub-pitt, $h(u) \to s$.
:::

::: solution exr:taub-mobius-sum
1. Chuỗi kép $\sum_{n, m \ge 1} \mu(n) x^{nm}$ hội tụ tuyệt đối, vì $\sum_n \frac{x^n}{1 - x^n} \le \frac{x}{(1 - x)^2}$. Hệ số của $x^N$ là $\sum_{n \mid N} \mu(n)$, và số này bằng 1 với $N = 1$ và bằng 0 với $N > 1$, như ta đã thấy trong bước 2 của chứng minh @prop:taub-mobius.
2. Đặt $a_n = \frac{\mu(n)}{n}$. Với $x = e^{-w}$,
$$ L(w) = \sum_{n=1}^{\infty} \frac{\mu(n)}{n} \cdot \frac{nw}{e^{nw} - 1} = w \sum_{n=1}^{\infty} \mu(n) \, \frac{x^n}{1 - x^n} = w e^{-w} \to 0 \qquad (w \to 0+) . $$
Hơn nữa, $n a_n = \mu(n) \ge -1$. Vậy @exr:taub-lambert với $C = 1$ nói rằng $\sum a_n$ hội tụ và có tổng bằng 0.
3. Đặt $m(t) = \sum_{n \le t} \frac{\mu(n)}{n} \to 0$. Như trong @exr:taub-phi, $M(x) = \sum_{n \le x} n \, \frac{\mu(n)}{n} = x \, m(x) - \int_0^x m(t) \, dt$. Cả hai số hạng chia cho $x$ tiến tới 0. Chứng minh dùng việc $\zeta$ không có không điểm nào trên đường thẳng $\operatorname{Re} s = 1$, ở phần 2 của @exr:taub-lambert. Chứng minh không dùng định lý số nguyên tố. Ngay từ đầu các tổng này cũng đã nhỏ: $m(10^3) = 0.0044$ và $m(10^6) = 0.0002$.
:::

::: solution exr:taub-other-shifts
1. Với $v \ge \max(1, \theta)$, các hằng số trong $k(v) = 1 - e^{-v} (e^v - \lfloor e^v \rfloor)$ triệt tiêu nhau, và $|K_\theta(v)| \le (2 + e + e^\theta) e^{-v}$. Với $v$ nhỏ hơn, $K_\theta$ bị chặn, và bằng 0 với $v < 0$. Vậy $K_\theta \in L^1(\mathbb{R})$. Theo @lem:taub-ingham, $h * K_\theta$ tiến tới $2 (u - 2) - (u - 3) - (u - \theta - 2) = 1 + \theta$. Như trong @lem:taub-kernel-transform,
$$ \hat K_\theta(\xi) = \big( 2 - e^{-z} - e^{-\theta z} \big) \, \frac{\zeta(1 + z)}{1 + z} \quad (z = 2\pi i \xi \ne 0) , \qquad \hat K_\theta(0) = 1 + \theta . $$
Thừa số thứ nhất chỉ bằng 0 tại một điểm $\xi \ne 0$ nếu $\xi$ và $\theta \xi$ là các số nguyên, và khi đó $\theta$ hữu tỉ.
2. Tại $\xi = q$, cả $e^{-2\pi i q}$ lẫn $e^{-2\pi i \theta q} = e^{-2\pi i p}$ đều bằng 1, nên $\hat K_\theta(q) = 0$. Hàm $h_1(x) = \cos 2\pi q x$ bị chặn và liên tục đều, và $(K_\theta * h_1)(x) = \operatorname{Re} \big( \hat K_\theta(q) e^{2\pi i q x} \big) = 0$. Hàm $h_1$ không có giới hạn.
3. Đặt $k_a(v) = k(v) - k(v - a)$ với $a > 0$. Như trong phần 1, $k_a \in L^1(\mathbb{R})$, $(h * k_a)(u) \to (u - 2) - (u - a - 2) = a$, và
$$ \hat k_a(\xi) = \big( 1 - e^{-az} \big) \, \frac{\zeta(1 + z)}{1 + z} \quad (\xi \ne 0) , \qquad \hat k_a(0) = a . $$
Các không điểm của $\hat k_a$ là các điểm $\frac ma$ với $m \ne 0$ nguyên. Với $a = 1$ và $a = \sqrt2$, không có không điểm chung nào, vì $\frac{m}{\sqrt2}$ không phải là số nguyên. Vậy điều kiện 2 của @thm:taub-pitt đúng cho $\mathcal{K} = \{k_1, k_{\sqrt2}\}$ với $c = 1$, và $h(u) \to 1$.
:::

::: solution exr:taub-littlewood-best
1. Vì $\varphi > 0$ và $\varphi(n) \to \infty$, cận dưới đúng theo $m \ge n$ đạt được và dương. Cận này không giảm theo $n$, và tiến tới vô cùng. Với $1 + \ln n$ cũng vậy, nên $\Phi$ có cùng các tính chất đó. Hàm $\omega$ nối các giá trị này bằng các đoạn thẳng. Các điểm $\ln n$ bắt đầu từ 0 và tiến tới vô cùng, nên $\omega$ xác định trên $[0, \infty)$ và có các tính chất đã nêu.
2. Với $n = 1$ ta có $s_1 = \cos G(0) = 1$ và $a_1 = 0$. Với $n \ge 2$, đặt $I_n = [\ln (n - 1), \ln n]$. Vì $|\cos \alpha - \cos \beta| \le |\alpha - \beta|$ và $\omega$ không giảm,
$$ |a_n| \le \int_{I_n} \omega(v) \, dv \le \omega(\ln n) \ln \frac{n}{n - 1} \le \frac{\omega(\ln n)}{n - 1} \le \frac{2 \, \omega(\ln n)}{n} . $$
Hơn nữa, $2 \omega(\ln n) = 2\Phi(n) \le \varphi(n)$. Các số $G(\ln n)$ tăng ra vô cùng. Các bước tăng không vượt quá $\frac{2\omega(\ln n)}{n} \le \frac{1 + \ln n}{n}$, và cận này tiến tới 0. Vậy hết lần này đến lần khác, $G(\ln n)$ đến gần tùy ý các số $2\pi j$ và các số $2\pi j + \pi$. Do đó hết lần này đến lần khác, $s_n$ đến gần $1$ và đến gần $-1$, nên không hội tụ.
3. Hàm $G$ có đạo hàm $\omega > 0$. Vậy $\int_x^y \cos G(u) \, du = \int_x^y \frac{1}{\omega(u)} \, \omega(u) \cos G(u) \, du$. Thừa số thứ nhất đơn điệu, và thừa số thứ hai là đạo hàm của $\sin G$. Theo @prop:bv-second-mean-value có $\xi \in [x, y]$ sao cho tích phân này bằng
$$ \frac{\sin G(\xi) - \sin G(x)}{\omega(x)} + \frac{\sin G(y) - \sin G(\xi)}{\omega(y)} . $$
Với $A = \sin G(x)$, $B = \sin G(\xi)$, $D = \sin G(y)$ và $0 < \frac{1}{\omega(y)} \le \frac{1}{\omega(x)}$, số này là $\frac{B - A}{\omega(x)} + \frac{D - B}{\omega(y)} = \big( \frac{1}{\omega(x)} - \frac{1}{\omega(y)} \big) B - \frac{A}{\omega(x)} + \frac{D}{\omega(y)}$. Giá trị tuyệt đối của số này không vượt quá $\frac{1}{\omega(x)} - \frac{1}{\omega(y)} + \frac{1}{\omega(x)} + \frac{1}{\omega(y)} = \frac{2}{\omega(x)}$.
4. Cho $T > 0$ và đặt $I(u) = \int_u^T \cos G(v) \, dv$, nên $|I(u)| \le \frac{2}{\omega(u)}$. Lấy tích phân từng phần,
$$ \int_0^T e^u \cos G(u) \, du = I(0) + \int_0^T e^u I(u) \, du , $$
và giá trị tuyệt đối không vượt quá $\frac{2}{\omega(0)} + \int_0^T \frac{2 e^u}{\omega(u)} \, du$. Chia cho $e^T$, cận này tiến tới 0 khi $T \to \infty$, vì $\frac{1}{\omega(u)} \to 0$. Với $t = e^T$ và $y = e^u$, ta được $\frac1t \int_1^t \cos G(\ln y) \, dy \to 0$.

Với $n \le y < n + 1$, hai số $\cos G(\ln y)$ và $s_n$ khác nhau một lượng không vượt quá $G(\ln (n + 1)) - G(\ln n)$, và lượng này tiến tới 0 theo phần 2. Vậy ta cũng có $\frac1n \sum_{j=1}^{n-1} s_j \to 0$, và các trung bình cộng $\sigma_n$ tiến tới 0. Theo @prop:fejr-cesaro-abel, một chuỗi khả tổng (C, 1) với tổng 0 cũng khả tổng Abel với tổng 0.
:::

::: solution exr:taub-least-value
1. Trên lưới, giá trị nhỏ nhất là $0.0017$, tại $\xi = 12$. Giá trị này lớn hơn 34 lần giá trị nhỏ nhất của hàm, vì cực tiểu này hẹp. Trên các lưới mịn hơn, ba cực tiểu sâu nhất là $4.996 \cdot 10^{-5}$ tại $\xi = 12.0122$, $8.988 \cdot 10^{-5}$ tại $\xi = 16.9827$ và $7.169 \cdot 10^{-4}$ tại $\xi = 4.9705$.
2. Vì $|e^{i\alpha} - e^{i\beta}| \le |\alpha - \beta|$, hiệu không vượt quá $2\pi \, |\xi - \xi'| \int_0^\infty v \, |K(v)| \, dv$. Tích phân này không vượt quá
$$ \int_0^{\sqrt2} 2v \, dv + \big( e + e^{\sqrt2} \big) \int_{\sqrt2}^\infty v e^{-v} \, dv = 2 + \big( e + e^{\sqrt2} \big) (1 + \sqrt2) \, e^{-\sqrt2} < 6.02 , $$
và $2\pi \cdot 6.02 < 38$.
3. Theo phần 2, $|\hat K| \ge m$ trên $[\xi, \xi + d]$ với $d = \frac{|\hat K(\xi)| - m}{38}$. Vậy chương trình đi từ $x$ đến $x + d$, và cứ lặp lại như thế. Các bước dài ở nơi $|\hat K|$ lớn, và ngắn ở gần một cực tiểu gần 0.

```go file=examples/N23/tauber/kernel.go region=above
for x := a; x < b; steps++ {
    next := x + (f(x)-m)/L
    if next <= x {
        return steps, false
    }
    x = next
}
return steps, true
```

Với $m = 4.99 \cdot 10^{-5}$, chương trình cần 76486 bước để đi từ 0 đến 20. Với $m = 5.01 \cdot 10^{-5}$, chương trình dừng ở gần $12.012$. Đoạn $[-20, 0]$ không cần phép tính mới, vì $K$ nhận giá trị thực, nên $|\hat K(-\xi)| = |\hat K(\xi)|$. Công thức với $\zeta$ và các phép cộng có các sai số làm tròn vào cỡ $10^{-13}$, nên đây là một phép tính cẩn thận chứ không phải là một chứng minh.

4. Giá trị nhỏ nhất là $6.529 \cdot 10^{-6}$, tại $\xi = 28.99495$. Ở đó $\sqrt2 \, \xi = 41.0050$, nên cả $\xi$ lẫn $\sqrt2 \, \xi$ đều gần các số nguyên.
:::

::: solution exr:taub-lean
Định lý thứ nhất là ước lượng cho một $N$. Tổng theo $n < N$ dùng bất đẳng thức Bernoulli, và phần còn lại được so sánh với một chuỗi hình học. Định lý thứ hai lấy $x = 1 - \frac1N$ và ba số, mỗi số nhỏ hơn $\frac\varepsilon3$.

```lean
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics
import Mathlib.Analysis.SpecificLimits.Normed

open Filter Finset Topology

theorem tauber_bound (a : ℕ → ℝ) (N : ℕ) (hN : 1 ≤ N) (S : ℝ)
    (hS : ∀ n, N ≤ n → (n : ℝ) * |a n| ≤ S)
    (hs : Summable fun n => a n * (1 - (N : ℝ)⁻¹) ^ n) :
    |∑ n ∈ range N, a n - ∑' n, a n * (1 - (N : ℝ)⁻¹) ^ n|
      ≤ (N : ℝ)⁻¹ * ∑ n ∈ range N, (n : ℝ) * |a n| + S := by
  have hN' : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have hpos : (0 : ℝ) < N := by linarith
  have hi : (0 : ℝ) < (N : ℝ)⁻¹ := inv_pos.mpr hpos
  have hi1 : (N : ℝ)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hN'
  have hx0 : 0 ≤ 1 - (N : ℝ)⁻¹ := by linarith
  have hx1 : 1 - (N : ℝ)⁻¹ < 1 := by linarith
  have head : |∑ n ∈ range N, a n * (1 - (1 - (N : ℝ)⁻¹) ^ n)|
      ≤ (N : ℝ)⁻¹ * ∑ n ∈ range N, (n : ℝ) * |a n| := by
    rw [mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun n _ => ?_)
    have hb := one_add_mul_le_pow (a := -(N : ℝ)⁻¹) (by linarith) n
    have hp : (1 - (N : ℝ)⁻¹) ^ n ≤ 1 := pow_le_one₀ hx0 hx1.le
    have hb' : 1 - (1 - (N : ℝ)⁻¹) ^ n ≤ n * (N : ℝ)⁻¹ := by
      rw [← sub_eq_add_neg] at hb
      linarith
    rw [abs_mul, abs_of_nonneg (by linarith : 0 ≤ 1 - (1 - (N : ℝ)⁻¹) ^ n)]
    calc |a n| * (1 - (1 - (N : ℝ)⁻¹) ^ n)
        ≤ |a n| * (n * (N : ℝ)⁻¹) :=
          mul_le_mul_of_nonneg_left hb' (abs_nonneg _)
      _ = (N : ℝ)⁻¹ * (n * |a n|) := by ring
  have tail : |∑' n, a (n + N) * (1 - (N : ℝ)⁻¹) ^ (n + N)| ≤ S := by
    have hg := (hasSum_geometric_of_lt_one hx0 hx1).mul_left (S * (N : ℝ)⁻¹)
    have he : S * (N : ℝ)⁻¹ * (1 - (1 - (N : ℝ)⁻¹))⁻¹ = S := by
      field_simp
      ring
    rw [he] at hg
    rw [← Real.norm_eq_abs]
    refine tsum_of_norm_bounded hg fun n => ?_
    have h1 : (N : ℝ) * |a (n + N)| ≤ S := by
      refine le_trans ?_ (hS (n + N) (Nat.le_add_left N n))
      have : (N : ℝ) ≤ ((n + N : ℕ) : ℝ) := by exact_mod_cast Nat.le_add_left N n
      exact mul_le_mul_of_nonneg_right this (abs_nonneg _)
    have h2 : |a (n + N)| ≤ S * (N : ℝ)⁻¹ := by
      rw [← div_eq_mul_inv, le_div_iff₀ hpos]
      linarith
    have h3 : (1 - (N : ℝ)⁻¹) ^ (n + N) ≤ (1 - (N : ℝ)⁻¹) ^ n :=
      pow_le_pow_of_le_one hx0 hx1.le (Nat.le_add_right n N)
    rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (pow_nonneg hx0 _)]
    exact mul_le_mul h2 h3 (pow_nonneg hx0 _) ((abs_nonneg _).trans h2)
  have split := hs.sum_add_tsum_nat_add N
  have heq : ∑ n ∈ range N, a n - ∑' n, a n * (1 - (N : ℝ)⁻¹) ^ n
      = ∑ n ∈ range N, a n * (1 - (1 - (N : ℝ)⁻¹) ^ n)
        - ∑' n, a (n + N) * (1 - (N : ℝ)⁻¹) ^ (n + N) := by
    rw [← split]
    simp only [mul_sub, mul_one, sum_sub_distrib]
    ring
  rw [heq]
  exact (abs_sub _ _).trans (add_le_add head tail)

theorem tauber_first (a : ℕ → ℝ) (s : ℝ)
    (hs : ∀ x : ℝ, 0 ≤ x → x < 1 → Summable fun n => a n * x ^ n)
    (hf : Tendsto (fun x : ℝ => ∑' n, a n * x ^ n) (𝓝[<] 1) (𝓝 s))
    (ha : Tendsto (fun n : ℕ => (n : ℝ) * a n) atTop (𝓝 0)) :
    Tendsto (fun N => ∑ n ∈ range N, a n) atTop (𝓝 s) := by
  have hb : Tendsto (fun n : ℕ => (n : ℝ) * |a n|) atTop (𝓝 0) := by
    have h := ha.abs
    simpa [abs_mul] using h
  have hx : Tendsto (fun N : ℕ => 1 - (N : ℝ)⁻¹) atTop (𝓝[<] 1) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · simpa using (tendsto_inv_atTop_nhds_zero_nat (𝕜 := ℝ)).const_sub 1
    · filter_upwards [eventually_ge_atTop 1] with N hN
      have : (0 : ℝ) < (N : ℝ)⁻¹ := by positivity
      simpa using this
  have hF := hf.comp hx
  have hc := hb.cesaro
  rw [Metric.tendsto_atTop] at hF hb hc ⊢
  intro ε hε
  obtain ⟨N₁, h₁⟩ := hF (ε / 3) (by linarith)
  obtain ⟨N₂, h₂⟩ := hb (ε / 3) (by linarith)
  obtain ⟨N₃, h₃⟩ := hc (ε / 3) (by linarith)
  refine ⟨max 1 (max N₁ (max N₂ N₃)), fun N hN => ?_⟩
  simp only [max_le_iff] at hN
  obtain ⟨hN0, hN1, hN2, hN3⟩ := hN
  have hN' : (1 : ℝ) ≤ N := by exact_mod_cast hN0
  have hi : (0 : ℝ) < (N : ℝ)⁻¹ := inv_pos.mpr (by linarith)
  have hi1 : (N : ℝ)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hN'
  have key := tauber_bound a N hN0 (ε / 3)
    (fun n hn => by
      have h := h₂ n (hN2.trans hn)
      rw [Real.dist_eq, sub_zero] at h
      exact (le_abs_self _).trans h.le)
    (hs _ (by linarith) (by linarith))
  have e1 := h₁ N hN1
  have e3 := h₃ N hN3
  rw [Real.dist_eq] at e1 e3 ⊢
  rw [sub_zero] at e3
  have e3' := (le_abs_self _).trans_lt e3
  simp only [Function.comp] at e1
  rw [abs_lt] at e1 ⊢
  rw [abs_le] at key
  constructor <;> linarith [key.1, key.2, e1.1, e1.2]
```
:::
