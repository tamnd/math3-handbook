---
title: Bài tập
source: content/N4-ordinary-differential-equations/06-series-solutions/exercises.md
source_hash: "5c05289a"
translator: agent
reviewed_by: ""
---

::: exercise exr:frob-airy-recurrence {level=1}
1. Chứng tỏ rằng các hệ số của các chuỗi $y_1$ và $y_2$ của @eq:frob-airy-series là
$$ a_{3m} = \frac{1}{2 \cdot 3 \cdot 5 \cdot 6 \cdots (3m - 1)(3m)} , \qquad a_{3m+1} = \frac{1}{3 \cdot 4 \cdot 6 \cdot 7 \cdots (3m)(3m + 1)} , $$
và mọi hệ số khác bằng $0$.
2. Dùng tiêu chuẩn tỉ số để chứng tỏ rằng cả hai chuỗi hội tụ với mọi $t$.
3. Tính tổng riêng bậc $6$ của $\mathrm{Ai} = c_1 y_1 - c_2 y_2$ tại $t = 1$, và so sánh với $\mathrm{Ai}(1) = 0.135292$.
:::

::: exercise exr:frob-rodrigues-small {level=1}
1. Tính $P_2$ và $P_3$ từ công thức Rodrigues @eq:frob-rodrigues, và so sánh với danh sách trong @sec:frob-legendre.
2. Từ @eq:frob-rodrigues, chứng tỏ rằng $P_n(-t) = (-1)^n P_n(t)$, và hệ số dẫn đầu của $P_n$ là $\frac{(2n)!}{2^n (n!)^2}$.
:::

::: exercise exr:frob-indicial-three {level=1}
Tìm các điểm kỳ dị trong $\mathbb{R}$, chứng tỏ rằng chúng chính quy, và tìm các số mũ tại mỗi điểm.

1. Phương trình siêu bội $t(1 - t) y'' + \big( c - (a + b + 1) t \big) y' - ab \, y = 0$ với các hằng số thực $a$, $b$, $c$.
2. Phương trình Laguerre $t y'' + (1 - t) y' + \lambda y = 0$.
:::

::: exercise exr:frob-radius {level=1}
Không giải phương trình, hãy tìm một chặn dưới cho bán kính hội tụ của các nghiệm chuỗi tại điểm đã cho, từ @thm:frob-analytic.

1. $(4 - t^2) y'' + t y = 0$ tại $0$, và tại $1$.
2. $(1 + t^3) y'' + y = 0$ tại $0$.
3. $e^t y'' + y = 0$ tại $0$.
:::

::: exercise exr:frob-bessel-half {level=1}
1. Chứng minh công thức cho $J_{-1/2}$ trong @prop:frob-bessel-half.
2. Dùng @eq:frob-bessel-three-term để chứng tỏ $J_{3/2}(x) = \sqrt{\frac{2}{\pi x}} \big( \frac{\sin x}{x} - \cos x \big)$.
3. Chứng tỏ rằng các không điểm dương của $J_{3/2}$ là các nghiệm dương của $\tan x = x$.
:::

::: exercise exr:frob-bessel-recurrence {level=2}
1. Biểu diễn $J_0''$ qua $J_0$ và $J_1$, và $J_3$ qua $J_0$ và $J_1$.
2. Chứng tỏ rằng $\int x^3 J_0(x) \, dx = x^3 J_1(x) - 2x^2 J_2(x) + C$.
:::

::: exercise exr:frob-hermite-recurrence {level=2}
Cho $H_n(t) = (-1)^n e^{t^2} \frac{d^n}{dt^n} e^{-t^2}$ với $n \ge 0$.

1. Chứng tỏ rằng $H_{n+1} = 2t H_n - H_n'$, và suy ra $H_n$ là một đa thức bậc $n$ với hệ số dẫn đầu $2^n$.
2. Lấy đạo hàm $\frac{d}{dt} e^{-t^2} = -2t e^{-t^2}$ $n$ lần, và chứng tỏ rằng $H_{n+1} = 2t H_n - 2n H_{n-1}$ với $n \ge 1$. Suy ra $H_n' = 2n H_{n-1}$.
3. Chứng tỏ rằng $H_n$ giải phương trình Hermite @eq:frob-hermite với $\mu = n$, nên $H_n$ này là đa thức Hermite của @sec:frob-hermite-airy.
:::

::: exercise exr:frob-irregular {level=2}
Xét lại phương trình $t^2 y'' + (3t - 1) y' + y = 0$ của @ex:frob-singular-kinds, có một điểm kỳ dị không chính quy tại $0$.

1. Chứng tỏ rằng $y_1(t) = t^{-1} e^{-1/t}$ là một nghiệm trên $(0, \infty)$, và $y_1(t)/t^r \to 0$ khi $t \to 0^+$ với mọi $r$ thực.
2. Tìm một nghiệm thứ hai $y_2$ bằng @prop:lvar-reduction với $t_0 = 1$, dưới dạng một tích phân.
3. Chứng tỏ rằng $y_2(t)$ dần tới một giới hạn khác không khi $t \to 0^+$.
:::

::: exercise exr:frob-legendre-second {level=2}
Với $\lambda = 2$, tức là $n = 1$, phương trình Legendre có nghiệm $P_1 = t$. Tìm nghiệm chuỗi chẵn với $a_0 = 1$ từ @eq:frob-legendre-recurrence, tính tổng của nó ở dạng đóng, và so sánh với $Q_1$ của @ex:lvar-legendre-q.
:::

::: exercise exr:frob-analytic-direct {level=2}
Cho $A$ là một ma trận hằng $n \times n$.

1. Chứng tỏ rằng @eq:frob-system-recurrence cho $\mathbf{x}_k = A^k \mathbf{x}_0 / k!$.
2. Trong chứng minh của @thm:frob-analytic, chứng tỏ rằng $M = \lVert A \rVert$ dùng được với mọi $r > 0$. Cho $r \to \infty$ trong chặn $\lVert \mathbf{x}(t) \rVert \le C(|t|)$, và suy ra $\lVert e^{tA} \mathbf{x}_0 \rVert \le e^{\lVert A \rVert |t|} \lVert \mathbf{x}_0 \rVert$.
:::

::: exercise exr:frob-j0-compute {level=2 compute=true}
1. Tính $J_0(x)$ với $x = 1, 5, 10, 20$ bằng cách cộng @eq:frob-bessel-series trong dấu phẩy động, và bằng `BesselJ` hoặc phiên bản riêng của bạn cho @alg:frob-bessel. Chuỗi mất bao nhiêu chữ số tại $x = 20$?
2. Tìm ba không điểm dương đầu tiên của $J_0$ bằng phương pháp chia đôi tới $10$ chữ số, và so sánh chúng với bảng trong @sec:frob-bessel-zeros và với xấp xỉ $(k - \frac14)\pi$.
:::

::: exercise exr:frob-lean {level=2 lean=true}
Chứng minh trong Lean rằng $P_2(t) = \frac12 (3t^2 - 1)$ giải phương trình Legendre $(1 - t^2) y'' - 2t y' + 6 y = 0$ với mọi $t$ thực, với các đạo hàm được viết bằng `deriv`.
:::

::: lean exr:frob-lean
:::

::: exercise exr:frob-legendre-norm {level=3}
Cho $u = (t^2 - 1)^n$ với $n \ge 1$.

1. Chứng tỏ rằng $u^{(k)}(\pm 1) = 0$ với $0 \le k < n$.
2. Tích phân từng phần $n$ lần và chứng tỏ rằng $\int_{-1}^1 \big( u^{(n)} \big)^2 \, dt = (2n)! \int_{-1}^1 (1 - t^2)^n \, dt$.
3. Đặt $I_n = \int_{-1}^1 (1 - t^2)^n \, dt$. Chứng tỏ rằng $I_n = \frac{2n}{2n + 1} I_{n-1}$, và suy ra $I_n = \frac{2^{2n+1} (n!)^2}{(2n + 1)!}$ và @eq:frob-legendre-norm đúng.
:::

::: exercise exr:frob-generating {level=3}
Cho $x > 0$.

1. Lấy đạo hàm @eq:frob-generating theo $z$, và suy ra hệ thức đầu của @eq:frob-bessel-three-term với $\nu$ nguyên.
2. Đặt $z = e^{i\theta}$ trong @eq:frob-generating, và chứng minh tích phân Bessel
$$ J_n(x) = \frac{1}{\pi} \int_0^{\pi} \cos(n\theta - x \sin\theta) \, d\theta , \qquad n \ge 0 . $$
Biện minh cho việc đổi thứ tự tổng và tích phân bằng chặn $|J_n(x)| \le \frac{(x/2)^n}{n!} e^{x^2/4}$.
3. Suy ra $|J_n(x)| \le 1$ với mọi $n$ và $x$.
:::

::: exercise exr:frob-bessel-y0 {level=3}
1. Thế $y_2 = J_0(x) \ln x + \sum_{k \ge 1} b_k x^k$ vào phương trình Bessel cấp $0$. Chứng tỏ rằng $b_k = 0$ với $k$ lẻ, $b_2 = \frac14$ và $b_4 = -\frac{3}{128}$, và
$$ b_{2m} = \frac{(-1)^{m+1} H_m}{4^m (m!)^2} , \qquad H_m = 1 + \frac12 + \cdots + \frac1m . $$
2. Chứng tỏ rằng $Y_0 = \frac{2}{\pi} \big( y_2 + (\gamma - \ln 2) J_0 \big)$, với $Y_0$ như trong @eq:frob-y0.
:::

::: exercise exr:frob-hermite-orthogonal {level=3}
1. Viết phương trình Hermite với $\mu = n$ dưới dạng $\big( e^{-t^2} H_n' \big)' + 2n e^{-t^2} H_n = 0$, và chứng tỏ rằng $\int_{-\infty}^{\infty} H_m H_n e^{-t^2} \, dt = 0$ với $m \ne n$.
2. Dùng công thức của @exr:frob-hermite-recurrence và tích phân từng phần để chứng tỏ rằng $\int_{-\infty}^{\infty} H_n^2 e^{-t^2} \, dt = 2^n n! \sqrt{\pi}$.
:::

::: exercise exr:frob-frobenius-paper {level=4 source=frobenius1873}
[@frobenius1873] xem $r$ là một biến. Với một nghiệm kép, ông lấy đạo hàm $Y(t, r)$ theo $r$, như ở cuối @sec:frob-method. Với các nghiệm sai khác một số nguyên dương $N$, trước hết ông nhân với một thừa số triệt tiêu tại nghiệm nhỏ hơn, nhờ đó khử các mẫu số $F(r + k)$.

1. Với phương trình Bessel cấp $0$, chứng tỏ rằng hệ thức truy hồi với $a_0 = 1$ cho $a_{2m}(r) = (-1)^m \prod_{j=1}^m (r + 2j)^{-2}$ và $a_k(r) = 0$ với $k$ lẻ. Tính $a_{2m}'(0)$, và so sánh với các $b_{2m}$ của @exr:frob-bessel-y0.
2. Với phương trình $t^2 y'' - t y = 0$ của @ex:frob-log-needed, cho $a_k(r)$ đến từ @eq:frob-frobenius-recurrence với $a_0 = 1$, và đặt $Z(t, r) = r \, Y(t, r)$. Chứng tỏ rằng $t^2 Z_{tt} - t Z = r^2 (r - 1) t^r$, rằng $Z(t, 0) = y_1(t)$, và rằng $\frac{\partial Z}{\partial r}(t, 0) = y_1(t) \ln t + 1 - t - \frac54 t^2 + \cdots$. Kiểm tra rằng nghiệm này có $c = 1$ như trong ví dụ.
:::

::: exercise exr:frob-watson-paper {level=4 source=watson1922}
Bessel gặp các hàm $J_n$ trong bài toán Kepler về chuyển động của hành tinh [@watson1922, Section 17.2]. Một hành tinh trên một elip với tâm sai $0 < e < 1$ có dị thường tâm sai $E$ và dị thường trung bình $M$, đại lượng sau tăng tỉ lệ với thời gian, và chúng liên hệ với nhau qua phương trình Kepler $M = E - e \sin E$.

1. Chứng tỏ rằng $E$ là một hàm tăng của $M$, với $E(M + 2\pi) = E(M) + 2\pi$, $E(-M) = -E(M)$, $E(0) = 0$ và $E(\pi) = \pi$.
2. Hàm $E - M = e \sin E$ là hàm lẻ và có chu kỳ $2\pi$ theo $M$. Dùng tích phân từng phần và tích phân Bessel của @exr:frob-generating để chứng tỏ rằng các hệ số Fourier sin của nó là $\frac{2}{n} J_n(ne)$, nên
$$ E = M + \sum_{n \ge 1} \frac{2}{n} J_n(ne) \sin(nM) . $$
3. Kiểm tra điều này bằng số với $e = \frac12$ và $M = 1$, khi đó $E = 1.49870$.
:::
