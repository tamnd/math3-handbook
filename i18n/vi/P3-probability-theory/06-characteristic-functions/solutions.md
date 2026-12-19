---
title: Lời giải
source: content/P3-probability-theory/06-characteristic-functions/solutions.md
source_hash: "73627bc5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chf-why
1. $\mathbb{E}[e^{itX}] = \frac12 (1 + e^{it})$. Tại $t = \pi$ nó bằng $\frac12 (1 - 1) = 0$, và tại $t = 2\pi$ nó bằng $\frac12 (1 + 1) = 1$.
2. $\mathbb{E}[Z] = \frac{1}{2\pi} \int_0^{2\pi} (\cos u + i \sin u) \, du = 0$, và $\mathbb{E}\lvert Z \rvert = 1$, vì $\lvert e^{iU} \rvert = 1$. Vậy bất đẳng thức của @lem:chf-modulus có thể là ngặt.
3. $\lvert e^{itX} \rvert = 1$, nên phần thực và phần ảo là các biến ngẫu nhiên bị chặn, do đó khả tích. Biến thực $e^{tX}$ không bị chặn, và kỳ vọng của nó có thể vô hạn, như với phân phối Cauchy.
:::

::: answer chk:chf-definition
1. Theo phần 4 của @prop:chf-basic, $X + 1$ có $e^{it} e^{2(e^{it} - 1)}$ và $3X$ có $e^{2(e^{3it} - 1)}$.
2. Cả hai đều có. $\cos t = \frac12 e^{it} + \frac12 e^{-it}$ là hàm đặc trưng của một dấu cân đối $\pm 1$. Và $\cos^2 t = \frac14 e^{-2it} + \frac12 + \frac14 e^{2it}$ là hàm đặc trưng của phân phối có các khối lượng $\frac14$, $\frac12$, $\frac14$ tại $-2$, $0$, $2$, tức là phân phối của tổng hai dấu cân đối độc lập.
3. Theo phần 4 của @prop:chf-basic, $\varphi_{2X - 1}(t) = e^{-it} e^{-2t^2}$. Tại $t = \pi$ nó bằng $-e^{-2\pi^2}$.
:::

::: answer chk:chf-inversion
1. Dấu cân đối, với các khối lượng $\frac12$ tại $-1$ và tại $1$: hàm đặc trưng của nó là $\cos t$, và theo @thm:chf-uniqueness không phân phối nào khác có hàm đặc trưng này.
2. Không. $\lvert \varphi(t) \rvert = e^{\lambda(\cos t - 1)}$ có chu kỳ $2\pi$ và bằng $1$ tại mỗi bội của $2\pi$, nên tích phân của nó trên $\mathbb{R}$ là vô hạn. Tại $a = 0$, @prop:chf-atoms cho $\lim \frac{1}{2T} \int_{-T}^{T} \varphi = e^{-\lambda}$, khối lượng tại $0$: mỗi số hạng $e^{itk}$ với $k \ne 0$ có trung bình trên $[-T, T]$ dần tới $0$.
3. Không. @prop:chf-density cho một điều kiện đủ để có mật độ, không phải một điều kiện cần.
:::

::: answer chk:chf-moments
1. Phân phối Poisson có hàm sinh mômen hữu hạn, nên mọi mômen của nó đều hữu hạn. Với $\varphi(t) = e^{\lambda(e^{it} - 1)}$, $\varphi'(t) = i\lambda e^{it} \varphi(t)$, nên $\varphi'(0) = i\lambda$ và $\mathbb{E} X = \lambda$. Khi đó $\varphi''(t) = i\lambda \big( i e^{it} \varphi(t) + e^{it} \varphi'(t) \big)$, nên $\varphi''(0) = i\lambda(i + i\lambda) = -\lambda(1 + \lambda)$, và $\mathbb{E} X^2 = \lambda + \lambda^2$.
2. Tại $x = 0.1$: $x^2/2 = 0.005$ và $2x = 0.2$, nên cận thứ nhất nhỏ hơn. Tại $x = 8$: $x^2/2 = 32$ và $2x = 16$, nên cận thứ hai nhỏ hơn.
3. Không. Với phương sai hữu hạn, @thm:chf-moments cho $\varphi(t) = 1 + imt - \frac12 \mathbb{E}[X^2] t^2 + o(t^2)$. So sánh với $1 - t^4$ cho $m = 0$ và $\mathbb{E} X^2 = 0$. Khi đó $X = 0$ hầu chắc chắn và $\varphi = 1$, không phải là $1 - t^4$.
:::

::: answer chk:chf-levy
1. $\varphi_n(t) = \sin(nt)/(nt)$ với $t \ne 0$, dần tới $0$, và $\varphi_n(0) = 1$. Giới hạn không liên tục tại $0$. Nếu $X_n$ hội tụ theo phân phối tới một $X$ nào đó, thì phần 1 của @thm:chf-levy-continuity sẽ cho giới hạn này bằng $\varphi_X$, một hàm liên tục. Vậy $X_n$ không hội tụ theo phân phối.
2. $\varphi_n(t) = e^{it/n} \to 1$ với mỗi $t$. Giới hạn liên tục: nó là hàm đặc trưng của khối lượng điểm tại $0$, và $X_n \Rightarrow 0$.
3. Các tập $\{ \lvert x \rvert > a \}$ giảm về tập rỗng khi $a \to \infty$, nên độ đo của chúng dần tới $0$ theo tính liên tục từ trên của độ đo.
:::

::: answer chk:chf-mgf
1. $k! \le k^k$, nên $e^{k^2/2}/k! \ge e^{k^2/2 - k \log k}$, và $k^2/2 - k \log k \to \infty$.
2. Chứng minh cần $p = s/\lvert t \rvert > 1$. Một cận cho chính $\mathbb{E}[e^{tZ_n}]$, với $p = 1$, không cho tính khả tích đều.
3. $h = 1$. Với $t$ thực và $\lvert t \rvert < 1$, $\frac{1}{1 - it} = \sum_k (it)^k$, và các số hạng không dần tới $0$ khi $\lvert t \rvert \ge 1$. Vậy bán kính bằng $1 = h$.
:::

::: answer chk:chf-clt
1. Trong định nghĩa, $Y_k = (X_k - m)/\sigma$. Nếu $\sigma = 0$, thì $X_k = m$ hầu chắc chắn và $S_n - nm = 0$, nên thương không xác định.
2. $\varphi(t) = \cos t$, nên $\varphi_n(t) = \cos(t/\sqrt{n})^n$. Với $n > t^2$, viết $\cos(t/\sqrt{n}) = 1 + c_n/n$ với $c_n = n(\cos(t/\sqrt{n}) - 1) = -t^2/2 + O(1/n)$. Theo @lem:clt-exp-limit, $\varphi_n(t) \to e^{-t^2/2}$.
3. Giá trị dự đoán là $e^{-1/2} \big(1 - e^{-1/2000}\big) \approx e^{-1/2}/2000 = 0.00030$. Bảng cho $0.60653 - 0.60623 = 0.00030$.
:::

::: answer chk:chf-vectors
1. Không. $\varphi_{(X, X)}(s, t) = \mathbb{E} e^{i(s + t)X} = e^{-(s + t)^2/2}$, trong khi $\varphi_X(s) \varphi_X(t) = e^{-(s^2 + t^2)/2}$. Chúng khác nhau khi $st \ne 0$. Điều này phù hợp với phần 2 của @prop:chf-vector-uniqueness, vì $X$ và $X$ không độc lập.
2. Với $t = (1, 1)$, hình chiếu là $(1 + (-1)^n) Z$, bằng $2Z$ với $n$ chẵn và bằng $0$ với $n$ lẻ. Các phân phối $N(0, 4)$ và khối lượng điểm tại $0$ khác nhau, nên các hình chiếu không hội tụ theo phân phối, và theo @thm:chf-cramer-wold, các vectơ cũng vậy.
3. Nó là hỗn hợp của @prop:chf-polya với $\nu = \frac12 \delta_1 + \frac12 \delta_3$, nên nó là một hàm đặc trưng. Tại $t = 2$ nó bằng $\frac12 \cdot 0 + \frac12 \cdot \frac13 = \frac16$. Hàm $\cos t$ là hàm đặc trưng của một dấu cân đối, nên nó xác định dương theo chứng minh của @prop:chf-bochner.
:::

## Bài tập

::: solution exr:chf-die
1. $\varphi_X(t) = \frac16 \sum_{k=1}^{6} e^{ikt} = \frac{e^{it} (e^{6it} - 1)}{6 (e^{it} - 1)}$, một tổng cấp số nhân.
2. $\varphi_X(\pi) = \frac16 \sum_{k=1}^{6} (-1)^k = 0$. $\varphi_X(2\pi) = 1$, vì $X$ nhận giá trị nguyên và $e^{2\pi i k} = 1$ với mỗi số nguyên $k$.
3. $X$ bị chặn, nên $\mathbb{E} \lvert X \rvert < \infty$. $\varphi_X'(0) = \frac16 \sum_{k=1}^{6} ik = \frac{21}{6} i$, nên $\mathbb{E} X = 3.5$.
:::

::: solution exr:chf-poisson-sum
1. Theo @prop:chf-sum, $\varphi_{X+Y}(t) = e^{\lambda(e^{it} - 1)} e^{\kappa(e^{it} - 1)} = e^{(\lambda + \kappa)(e^{it} - 1)}$. Đây là hàm đặc trưng của phân phối Poisson với kỳ vọng $\lambda + \kappa$, nên theo @thm:chf-uniqueness, $X + Y$ có phân phối này.
2. Theo phần 2 của @prop:chf-basic, $\varphi_{-Y}(t) = e^{\kappa(e^{-it} - 1)}$, nên $\varphi_{X - Y}(t) = e^{\lambda(e^{it} - 1) + \kappa(e^{-it} - 1)}$. Nếu $\kappa > 0$, thì $X - Y$ không có phân phối Poisson, vì $\mathbb{P}(X - Y = -1) \ge \mathbb{P}(X = 0) \mathbb{P}(Y = 1) > 0$.
:::

::: solution exr:chf-conjugate
1. $X$ và $-X'$ độc lập, nên theo @prop:chf-sum và phần 2 của @prop:chf-basic, $\varphi_{X - X'}(t) = \varphi(t) \overline{\varphi(t)} = \lvert \varphi(t) \rvert^2$.
2. $\lvert 1 - p + p e^{it} \rvert^2 = (1 - p)^2 + p^2 + 2p(1 - p) \cos t = 1 - 2p(1 - p)(1 - \cos t)$. Tính trực tiếp, $X - X'$ nhận các giá trị $1$ và $-1$, mỗi giá trị với xác suất $p(1 - p)$, và giá trị $0$ với xác suất $p^2 + (1 - p)^2$. Hàm đặc trưng $p^2 + (1 - p)^2 + 2p(1 - p) \cos t$ của nó là như nhau.
:::

::: solution exr:chf-normal-series
1. Theo chuỗi của hàm mũ, $e^{-t^2/2} = \sum_{k=0}^{\infty} \frac{(-1)^k t^{2k}}{2^k k!}$ với mọi $t$ thực.
2. Phân phối chuẩn có hàm sinh mômen hữu hạn, nên mọi mômen của nó đều hữu hạn, và theo @thm:chf-moments, $\varphi^{(n)}(0) = i^n \mathbb{E} Z^n$. Theo @cor:ps-smooth, $\varphi^{(n)}(0)$ bằng $n!$ nhân với hệ số của $t^n$. Vậy $\varphi^{(2k+1)}(0) = 0$ và $\varphi^{(2k)}(0) = (2k)! (-1)^k / (2^k k!)$. Vì $i^{2k} = (-1)^k$, $\mathbb{E} Z^{2k} = (2k)!/(2^k k!)$, và $\mathbb{E} Z^{2k+1} = 0$. Với $k = 1, 2, 3$: $2/2 = 1$, $24/8 = 3$ và $720/48 = 15$.
:::

::: solution exr:chf-symmetric
1. Nếu $X$ và $-X$ có cùng phân phối, thì $\varphi_X(t) = \varphi_{-X}(t) = \overline{\varphi_X(t)}$, nên $\varphi_X(t)$ là số thực. Ngược lại, nếu $\varphi_X$ là hàm thực, thì $\varphi_{-X} = \overline{\varphi_X} = \varphi_X$, và @thm:chf-uniqueness cho cùng một phân phối. Khi đó $\varphi_X(t)$ bằng phần thực $\mathbb{E}[\cos tX]$ của nó.
2. Theo phần 1, phân phối phải gán cùng một khối lượng $q$ cho $-1$ và $1$, với $0 \le q \le \frac12$, và khối lượng $1 - 2q$ cho $0$. Hàm đặc trưng của nó là $1 - 2q + 2q \cos t$.
:::

::: solution exr:chf-gamma
1. Theo @prop:chf-table, mỗi số hạng có hàm đặc trưng $\lambda/(\lambda - it)$, và @prop:chf-sum cho lũy thừa bậc $r$.
2. $X$ có mômen cấp hai hữu hạn, vì nó là tổng của $r$ biến có mômen cấp hai hữu hạn. Các quy tắc lấy đạo hàm thông thường vẫn đúng với các hàm phức của một biến thực, khi áp dụng cho phần thực và phần ảo. Vậy $\varphi_X'(t) = ir\lambda^r (\lambda - it)^{-r-1}$ và $\varphi_X''(t) = i^2 r(r + 1) \lambda^r (\lambda - it)^{-r-2}$. Tại $t = 0$: $\varphi_X'(0) = ir/\lambda$ và $\varphi_X''(0) = -r(r + 1)/\lambda^2$. Theo @thm:chf-moments, $\mathbb{E} X = r/\lambda$ và $\mathbb{E} X^2 = r(r + 1)/\lambda^2$.
:::

::: solution exr:chf-cauchy-stable
1. Theo phần 4 của @prop:chf-basic, $a_k X_k$ có hàm đặc trưng $e^{-a_k \lvert t \rvert}$. Theo @prop:chf-sum, tổng có hàm đặc trưng $e^{-(a_1 + \cdots + a_n)\lvert t \rvert}$, chính là hàm đặc trưng của $(a_1 + \cdots + a_n) X_1$. Dùng @thm:chf-uniqueness.
2. Lấy $a_k = 1/n$, với tổng bằng $1$. Vậy trung bình của $n$ giá trị có cùng phân phối với một giá trị, với mọi $n$. Các trung bình chạy của @ex:slaw-cauchy-means sau $10\,000$ giá trị vẫn phân tán như sau một giá trị, và chúng không ổn định.
:::

::: solution exr:chf-lattice
Nếu $X \in a + \frac{2\pi}{t_0} \mathbb{Z}$ hầu chắc chắn, thì $t_0 X \in t_0 a + 2\pi \mathbb{Z}$, nên $e^{it_0 X} = e^{it_0 a}$ hầu chắc chắn và $\lvert \varphi_X(t_0) \rvert = 1$.

Ngược lại, cho $\varphi_X(t_0) = e^{i\theta}$. Khi đó $\mathbb{E}[e^{i(t_0 X - \theta)}] = e^{-i\theta} \varphi_X(t_0) = 1$, và phần thực cho $\mathbb{E}[1 - \cos(t_0 X - \theta)] = 0$. Biến $1 - \cos(t_0 X - \theta)$ lớn hơn hoặc bằng $0$, nên nó bằng $0$ hầu chắc chắn. Khi đó $t_0 X - \theta \in 2\pi \mathbb{Z}$ hầu chắc chắn, và $X \in a + \frac{2\pi}{t_0} \mathbb{Z}$ với $a = \theta / t_0$.
:::

::: solution exr:chf-not-cf
$g'(t) = -4t^3 e^{-t^4}$ và $g''(t) = (16 t^6 - 12 t^2) e^{-t^4}$, nên $g''(0) = 0$. Nếu $g = \varphi_X$, thì theo @exr:chf-second-derivative, $\mathbb{E} X^2 = -g''(0) = 0$. Vậy $X = 0$ hầu chắc chắn và $\varphi_X = 1$. Nhưng $g(1) = e^{-1} \ne 1$.
:::

::: solution exr:chf-atoms-sum
1. Cho $X'$ là một bản sao độc lập của $X$. Theo @exr:chf-conjugate, $X - X'$ có hàm đặc trưng $\lvert \varphi \rvert^2$. Theo @prop:chf-atoms tại $a = 0$, giới hạn bằng $\mathbb{P}(X - X' = 0) = \mathbb{P}(X = X')$. Theo định lý Tonelli (@thm:fub-tonelli) áp dụng cho phân phối tích của $(X, X')$,
$$ \mathbb{P}(X = X') = \int \mu(\{x\}) \, d\mu(x) = \sum_a \mu(\{a\})^2 , $$
vì $\mu(\{x\}) = 0$ ngoài tập đếm được các nguyên tử.
2. Tổng các bình phương bằng $0$ khi và chỉ khi không có nguyên tử. Với phân phối Bernoulli, trung bình của $1 - 2p(1 - p)(1 - \cos t)$ trên $[-T, T]$ dần tới $1 - 2p(1 - p) = p^2 + (1 - p)^2$, tổng bình phương của hai khối lượng. Với phân phối chuẩn tắc, $\lvert \varphi \rvert^2 = e^{-t^2}$ có tích phân hữu hạn $\sqrt{\pi}$, nên giới hạn bằng $0$.
:::

::: solution exr:chf-levy-uniform
1. $\lvert \varphi_n(t) - \varphi_n(s) \rvert \le \mathbb{E} \lvert e^{i(t - s)X_n} - 1 \rvert$, trong đó $X_n$ có phân phối $\mu_n$. Trên $\{ \lvert X_n \rvert \le a \}$, bất đẳng thức $\lvert e^{iy} - 1 \rvert \le \lvert y \rvert$ (@prop:chf-taylor-bound với $n = 0$) cho cận $a \lvert t - s \rvert$. Ở những chỗ còn lại, hiệu không quá $2$.
2. Cho $\varepsilon > 0$. Dãy $\mu_n$ compact tương đối, nên nó chặt theo phần 2 của @thm:wconv-prokhorov. Chọn $a$ sao cho $\mu_n(\{ \lvert x \rvert > a \}) \le \varepsilon$ với mọi $n$ và $\mu(\{ \lvert x \rvert > a \}) \le \varepsilon$. Chọn một lưới hữu hạn $s_1, \ldots, s_N$ của $[-K, K]$ với bước $\varepsilon / a$. Với $t \in [-K, K]$ và điểm lưới gần nhất $s$ của nó, phần 1 cho $\varphi_n$ và cho $\varphi$ cho
$$ \lvert \varphi_n(t) - \varphi(t) \rvert \le 3\varepsilon + \lvert \varphi_n(s) - \varphi(s) \rvert + 3\varepsilon \le 6\varepsilon + \max_j \lvert \varphi_n(s_j) - \varphi(s_j) \rvert . $$
Giá trị lớn nhất trên lưới hữu hạn dần tới $0$ theo phần 1 của @thm:chf-levy-continuity. Vậy $\sup_{[-K, K]} \lvert \varphi_n - \varphi \rvert \le 7\varepsilon$ với $n$ đủ lớn.
:::

::: solution exr:chf-mgf-moments
1. Cố định $t_0$ và $y$ với $\lvert y \rvert < h$. Theo @prop:chf-taylor-bound với $x = yX$, $\big\lvert e^{iyX} - \sum_{k \le n} (iyX)^k / k! \big\rvert \le \lvert yX \rvert^{n+1}/(n + 1)!$. Nhân với $e^{it_0 X}$, có môđun $1$, và lấy kỳ vọng. Theo phần 1 của @thm:chf-moments, $\mathbb{E}[(iX)^k e^{it_0 X}] = \varphi_X^{(k)}(t_0)$, nên
$$ \Big\lvert \varphi_X(t_0 + y) - \sum_{k=0}^{n} \frac{\varphi_X^{(k)}(t_0)}{k!} y^k \Big\rvert \le \frac{\lvert y \rvert^{n+1} m_{n+1}}{(n + 1)!} \le C \Big( \frac{\lvert y \rvert}{h} \Big)^{n+1} \to 0 . $$
2. Các mômen của $Y$ thỏa một điều kiện cùng dạng. Với $k$ chẵn, $\mathbb{E} \lvert Y \rvert^k = \mathbb{E} X^k \le m_k$. Với $k$ lẻ, $\lvert y \rvert^k \le 1 + y^{k+1}$ cho $\mathbb{E} \lvert Y \rvert^k \le 1 + m_{k+1} \le 1 + C (k + 1)! \, h^{-k-1}$. Chia cho $k!$, đại lượng này không quá $C' (h/2)^{-k}$ với một $C'$ nào đó, vì $(k + 1) 2^{-k}$ bị chặn. Vậy phần 1 đúng cho $X$ và cho $Y$ với $h/2$ thay cho $h$. Cả hai đều có $\varphi^{(k)}(0) = i^k \mathbb{E} X^k$, nên $\varphi_X = \varphi_Y$ trên $(-h/2, h/2)$. Các bước của chứng minh @prop:chf-mgf-uniqueness mở rộng đẳng thức này ra $\mathbb{R}$, và @thm:chf-uniqueness hoàn tất chứng minh.
3. Với phân phối chuẩn tắc, $m_{2j} = (2j)!/(2^j j!)$ và $m_{2j+1} = \sqrt{2/\pi} \, 2^j j!$. Trong cả hai trường hợp $m_k \le k!$, nên $C = h = 1$ thỏa mãn. Với phân phối lôga chuẩn, $m_k = e^{k^2/2}$, và $e^{k^2/2} h^k / k! \to \infty$ với mọi $h > 0$, như trong @chk:chf-mgf. Vậy không tồn tại các hằng số $C$ và $h$.
:::

::: solution exr:chf-polya-general
1. Cả hai vế đều liên tục, chẵn và tuyến tính từng khúc trên $[0, \infty)$, với các điểm gãy tại các điểm $s_j$, và cả hai đều bằng $0$ trên $[s_m, \infty)$. Hàm $\sum_j c_j (s_j - t)_+$ có, trên $(s_{j-1}, s_j)$, hệ số góc $-\sum_{l \ge j} c_l$. Hệ số góc của $g$ ở đó cũng vậy, vì $g$ có hệ số góc $0$ sau $s_m$ và hệ số góc của nó tăng thêm $c_l$ tại mỗi $s_l$. Vậy hai hàm bằng nhau, và $c_j (s_j - t)_+ = c_j s_j (1 - t/s_j)_+$. Tại $t = 0$, $\sum_j c_j s_j = g(0) = 1$. Các số $c_j$ lớn hơn hoặc bằng $0$ vì $g$ lồi.
2. Nội suy tuyến tính một hàm lồi không tăng tại các điểm tăng dần cho các hệ số góc không giảm và không quá $0$. Nếu $g(m) > 0$, thì hệ số góc cuối cùng là âm: một hệ số góc $0$ trên một khoảng nào đó, theo tính lồi, sẽ giữ $g$ là hằng số dương sau khoảng đó, mâu thuẫn với $g(t) \to 0$. Vậy phần kéo dài đạt tới $0$, và lần đổi hệ số góc cuối cùng về $0$ là một lần tăng. Do đó $g_m$ như ở phần 1. Với $t \ge 0$ cố định và $m$ lớn, $t$ nằm giữa hai điểm lưới $k/m$ và $(k + 1)/m$ trong $[0, m]$, và $g_m(t)$ nằm giữa $g(k/m)$ và $g((k + 1)/m)$. Cả hai đều dần tới $g(t)$ theo tính liên tục.
3. Theo phần 1 và phần 3 của @prop:chf-polya, với $\nu = \sum_j c_j s_j \delta_{s_j}$, mỗi $g_m$ là một hàm đặc trưng. Chúng hội tụ tại mỗi điểm tới $g$, một hàm liên tục tại $0$. Theo @thm:chf-levy-continuity, $g$ là một hàm đặc trưng. Với $g(t) = e^{-t^a}$ trên $t > 0$, $g'(t) = -a t^{a-1} e^{-t^a} < 0$ và $g''(t) = a t^{a-2} e^{-t^a} (a t^a + 1 - a) \ge 0$ với $0 < a \le 1$. Vậy $g$ lồi và giảm, với giới hạn $0$.
:::

::: solution exr:chf-second-derivative
1. $\varphi(h) + \varphi(-h) = 2 \mathbb{E}[\cos hX]$, và điều này cho đẳng thức. Đặt $\psi(h) = \varphi(h) + \varphi(-h) - 2$, một hàm thực với $\psi(0) = 0$ và $\psi'(h) = \varphi'(h) - \varphi'(-h)$ gần $0$. Vì
$$ \frac{\psi'(h)}{2h} = \frac12 \Big( \frac{\varphi'(h) - \varphi'(0)}{h} + \frac{\varphi'(-h) - \varphi'(0)}{-h} \Big) \to \varphi''(0) , $$
quy tắc l'Hôpital cho $\psi(h)/h^2 \to \varphi''(0)$.
2. Các biến $2(1 - \cos hX)/h^2$ lớn hơn hoặc bằng $0$, và chúng dần tới $X^2$ khi $h \to 0$, vì $1 - \cos y = y^2/2 + o(y^2)$. Theo bổ đề Fatou dọc theo một dãy $h_n \to 0$, $\mathbb{E} X^2 \le \liminf \mathbb{E}[2(1 - \cos h_n X)/h_n^2] = -\varphi''(0)$. Vậy $\mathbb{E} X^2 < \infty$, và @thm:chf-moments cho $\varphi''(0) = -\mathbb{E} X^2$.
:::

::: solution exr:chf-levy-1925
Hướng dẫn đọc. Cuốn sách của Lévy cho một công thức nghịch đảo có dạng như @thm:chf-inversion, với một nửa khối lượng tại các đầu mút của khoảng. Định lý liên tục của ông trong cuốn sách này đòi hỏi các hàm đặc trưng hội tụ đều trên mỗi khoảng bị chặn, và kết luận rằng các phân phối hội tụ. Hãy kiểm tra cách diễn đạt chính xác trong văn bản. Dạng của @thm:chf-levy-continuity chỉ đòi hỏi hội tụ tại mỗi điểm và tính liên tục của giới hạn tại $0$. Dạng này mạnh hơn: một giới hạn đều của các hàm liên tục trên $[-K, K]$ là liên tục, nên điều kiện của ông kéo theo điều kiện ở đây. Theo @exr:chf-levy-uniform, khi đó dù sao sự hội tụ cũng đều trên các khoảng bị chặn. Lévy đã chứng minh dạng mạnh hơn trong các công trình sau này.
:::

::: solution exr:chf-cramer-wold-1936
Hướng dẫn đọc. Bài báo chứng minh rằng các phân phối của mọi hình chiếu $\langle t, X \rangle$ xác định một phân phối trên $\mathbb{R}^d$. Nó cũng chứng minh rằng sự hội tụ theo phân phối của mọi hình chiếu kéo theo sự hội tụ theo phân phối của các vectơ. Chứng minh đi qua đẳng thức $\varphi_X(t) = \varphi_{\langle t, X \rangle}(1)$, như ở bước từ 2 sang 3 của @thm:chf-cramer-wold, và một định lý liên tục cho các hàm đặc trưng trên $\mathbb{R}^d$. Chứng minh trong chương này thay định lý liên tục đó bằng tính chặt của các tọa độ và @thm:wconv-prokhorov, nên chỉ cần định lý duy nhất trong $\mathbb{R}^d$.
:::

::: solution exr:chf-three-uniforms
1. Mật độ $f_3$ của $U_1 + U_2 + U_3$ là $f_3(x) = \int_{x-1}^{x} f_2(y) \, dy$, trong đó $f_2$ là mật độ tam giác. Trên $[0, 1]$, $f_3(x) = \int_0^x y \, dy = x^2/2$. Trên $[1, 2]$, $f_3(x) = \int_{x-1}^{1} y \, dy + \int_1^x (2 - y) \, dy = -x^2 + 3x - \frac32$. Trên $[2, 3]$, $f_3(x) = \int_{x-1}^{2} (2 - y) \, dy = (3 - x)^2/2$.
2. Chương trình Go dùng $20\,000$ bước hình thang và $61$ điểm của $[-0.5, 3.5]$. Các sai lệch lớn nhất là $0.00842$ với $T = 5$, $0.00099$ với $T = 20$ và $0.00002$ với $T = 100$. Tại $x = 0.5$, $1$ và $1.5$, $T = 100$ cho $0.125$, $0.5$ và $0.75$, đúng các giá trị chính xác.
3. $\lvert (e^{it} - 1)/(it) \rvert \le 2/\lvert t \rvert$, nên $\lvert \varphi(t) \rvert \le 8/\lvert t \rvert^3$, và phần cắt bỏ gây sai số không quá $\frac{1}{2\pi} \cdot 2 \int_T^\infty 8 t^{-3} \, dt = \frac{4}{\pi T^2}$. Giá trị này là $0.0509$, $0.0032$ và $0.00013$ với ba giá trị của $T$, lớn hơn các sai lệch đo được. Với hai biến đều, các sai lệch là $0.10449$, $0.03320$ và $0.00633$. Mật độ của ba biến đều liên tục và có đạo hàm liên tục, và hàm đặc trưng của nó giảm như $1/t^3$ chứ không như $1/t^2$. Một mật độ trơn hơn cho hàm đặc trưng giảm nhanh hơn và phần cắt bỏ nhỏ hơn.
:::

::: solution exr:chf-lean
Hai phần là `charFun_zero`, bổ đề cho `μ.real Set.univ`, được bổ đề simp `probReal_univ` rút gọn thành $1$, và `norm_charFun_le_one`:

```lean
open MeasureTheory

example (μ : Measure ℝ) [IsProbabilityMeasure μ] (t : ℝ) :
    charFun μ 0 = 1 ∧ ‖charFun μ t‖ ≤ 1 :=
  ⟨by simp [charFun_zero], norm_charFun_le_one t⟩
```
:::
