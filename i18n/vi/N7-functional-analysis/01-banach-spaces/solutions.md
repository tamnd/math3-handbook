---
title: Lời giải
source: content/N7-functional-analysis/01-banach-spaces/solutions.md
source_hash: "f19cbac9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsp-examples
1. $\lVert x \rVert_1 = \sum_{k \ge 1} 2^{-k} = 1$, $\lVert x \rVert_2 = \big( \sum_{k \ge 1} 4^{-k} \big)^{1/2} = 1/\sqrt3$ và $\lVert x \rVert_\infty = \frac12$.
2. $x_k = 1/k$: $\sum k^{-2}$ hội tụ và $\sum k^{-1}$ phân kỳ.
3. $\lVert f \rVert_\infty = f(0) = 1$, và $\lVert f \rVert_1$ là diện tích của một tam giác có đáy $1/n$ và chiều cao $1$, nên nó bằng $1/(2n)$. Khi $n \to \infty$, $f \to 0$ theo $\lVert \cdot \rVert_1$ nhưng không theo $\lVert \cdot \rVert_\infty$. Hai chuẩn cho các giới hạn khác nhau.
:::

::: answer chk:bsp-complete
1. $\lVert u_k \rVert_\infty = 1/k!$ và $\sum 1/k! = e$, nên chuỗi hội tụ tuyệt đối. Chặn phần đuôi của @thm:nsp-absolute-series cho $\lVert e^x - s_n \rVert_\infty \le \sum_{k > n} 1/k! \le 2/(n + 1)!$, vì mỗi số hạng không vượt quá một nửa số hạng đứng trước nó.
2. Không. Các dãy $(1, \frac12, \dots, \frac1N, 0, \ldots)$ tạo thành một dãy Cauchy theo $\lVert \cdot \rVert_2$, vì $\sum_{k > n} 1/k^2 < 1/n$. Giới hạn $(1/k)$ của chúng trong $\ell^2$ không thuộc $c_{00}$, và cũng không thuộc $\ell^1$. Bổ sung đầy đủ là $\ell^2$, vì $c_{00}$ trù mật trong không gian Banach $\ell^2$: với $x \in \ell^2$ các phần đuôi $\sum_{k > n} |x_k|^2$ dần tới $0$.
3. Với $K$ cố định, tổng theo $k \le K$ là hữu hạn, nên ta qua giới hạn $L \to \infty$ được theo từng số hạng, với các giới hạn $y_k - s^N_k$. Khi đó chặn đúng với mỗi $K$, và $K \to \infty$ là một giới hạn tăng. Theo thứ tự ngược lại, ta sẽ cần sự hội tụ trong $\ell^p$, chính là điều ta muốn chứng minh.
:::

::: answer chk:bsp-finite-dim
1. $a = 1$ và $b = \sqrt n$. Chặn $\lVert x \rVert_2 \le \lVert x \rVert_1$ là đẳng thức với $x = e_1$. Bất đẳng thức Cauchy-Schwarz cho $\lVert x \rVert_1 \le \sqrt n \, \lVert x \rVert_2$, với đẳng thức khi $x = (1, \dots, 1)$.
2. $\lVert (1, 1) - t (2, 1) \rVert_1 = |1 - 2t| + |1 - t|$. Hàm này tuyến tính giữa các điểm gãy $t = \frac12$ và $t = 1$, với các giá trị $\frac12$ và $1$. Vậy khoảng cách bằng $\frac12$, đạt tại điểm $(1, \frac12)$.
3. Chứng minh viết $c_{00}$ thành hợp của các bao tuyến tính của $e_1, \dots, e_n$. Trong $\ell^2$ các bao tuyến tính này không phủ toàn bộ không gian: $(1/k)$ không nằm trong bao nào. Vậy các vectơ đơn vị không phải là một cơ sở Hamel của $\ell^2$, và định lý Baire không cho mâu thuẫn nào.
:::

::: answer chk:bsp-quotient
1. $\inf_t \big( |2 - t| + |t| \big) = 2$, đạt tại mọi $t \in [0, 2]$. Vậy chuẩn bằng $2$.
2. Với $L = \lim x_n$, $|x_n - L| \le 2 \lVert x \rVert_\infty$, nên $\lVert P \rVert \le 2$. Với $x = (-1, 1, 1, \ldots)$, $L = 1$ và $P x = (-2, 0, 0, \ldots)$ có chuẩn $2 = 2 \lVert x \rVert_\infty$.
3. Nếu $M$ không đóng, lấy $x$ thuộc bao đóng của $M$ nhưng không thuộc $M$. Khi đó $\lVert [x] \rVert = 0$ nhưng $[x] \ne 0$, nên chuẩn thương chỉ là một nửa chuẩn. Một ví dụ là $c_{00}$ trong $c_0$.
:::

::: answer chk:bsp-convexity
1. $\lVert (\frac34, \frac14) \rVert_4 = ((81 + 1)/256)^{1/4} = (41/128)^{1/4} \approx 0.752$. Trong $\ell^1$ điểm này có chuẩn $1$, như mọi điểm của đoạn thẳng từ $x$ đến $y$.
2. Trong $\ell^2$, $\delta = 1 - \sqrt{1 - \frac1{16}} = 1 - \sqrt{15/16} \approx 0.0318$. Trong $\ell^4$, $\delta = 1 - (1 - (\frac14)^4)^{1/4} = 1 - (255/256)^{1/4} \approx 0.00098$.
3. Bước 1 cần $\frac12 (c_m + c_n) \in C$, và bước 3 cần $\frac12 (c + c') \in C$.
:::

::: answer chk:bsp-bases
1. $f(0) = 1$ và $f(1) - f(0) = 0$. Ở mức $0$, $a_{0,0} = f(\frac12) - \frac12 (f(0) + f(1)) = -1$. Với $j \ge 1$, $f$ tuyến tính trên mỗi khoảng của một hàm lều, nên $a_{j,k} = 0$. Vậy $f = 1 - h_{0,0}$.
2. Các dãy có mọi số 1 nằm trong $n$ vị trí đầu tạo thành một tập hữu hạn gồm $2^n$ phần tử. Tập đang xét là hợp của các tập này theo $n$, nên nó đếm được. Chứng minh của @prop:bsp-ellinfty-nonseparable dùng mọi dãy gồm các số 0 và 1, và các dãy này tạo thành một tập không đếm được.
3. Có. Đặt $s_n = e_1 + \dots + e_n$. Với $x \in c_0$, đặt $a_n = x_n - x_{n+1}$. Số hạng thứ $k$ của $\sum_{n \le N} a_n s_n$ là $x_k - x_{N+1}$ với $k \le N$ và $0$ với $k > N$. Vậy khoảng cách từ nó tới $x$ không vượt quá $\sup_{k > N} |x_k|$, đại lượng này dần tới $0$. Nếu $\sum a_n s_n = 0$, thì số hạng thứ $k$ cho $\sum_{n \ge k} a_n = 0$ với mỗi $k$, nên mỗi $a_k = 0$.
:::

::: answer chk:bsp-isomorphism
1. $L = 1$, nên $T x = (1, 1, \frac12, \frac13, \ldots)$.
2. $(1, 0, 0, \ldots)$ là trung điểm của $(1, 1, 0, \ldots)$ và $(1, -1, 0, \ldots)$, hai điểm khác nhau của hình cầu đơn vị của $c$.
3. Gọi $T \colon X \to Y$ là một đẳng cấu với $X$ đầy đủ. Nếu $(y_n)$ là một dãy Cauchy trong $Y$, thì $(T^{-1} y_n)$ là một dãy Cauchy trong $X$, vì $\lVert T^{-1} y_n - T^{-1} y_m \rVert \le \lVert T^{-1} \rVert \, \lVert y_n - y_m \rVert$. Nó hội tụ tới một $x$ nào đó, và $y_n \to T x$ vì $T$ liên tục. Vậy $Y$ đầy đủ.
:::

## Bài tập

::: solution exr:bsp-harmonic
Theo tổng Euler $\sum 1/k^2 = \pi^2/6$, $\lVert x \rVert_2 = \pi/\sqrt6 \approx 1.283$. Số hạng lớn nhất là $x_1$, nên $\lVert x \rVert_\infty = 1$. Chuỗi điều hòa $\sum 1/k$ phân kỳ, nên $x \notin \ell^1$. Vì $\sum k^{-p}$ hội tụ khi và chỉ khi $p > 1$, $x \in \ell^p$ với $1 < p \le \infty$.
:::

::: solution exr:bsp-pnorm-limit
Với $m = \lVert x \rVert_\infty$, thuật toán trả về $\lVert x \rVert_p = m \, s^{1/p}$, và $1 \le s \le n$ cho $m \le \lVert x \rVert_p \le n^{1/p} m$. Vì $n^{1/p} \to 1$, $\lVert x \rVert_p \to m$. Với $(3, 4)$ các giá trị là $7$, $5$ và $337^{1/4} \approx 4.285$, và chúng dần tới $4$.
:::

::: solution exr:bsp-faber-parabola
$f(0) = 0$ và $f(1) - f(0) = 0$. Ở mức $0$, $a_{0,0} = f(\frac12) = \frac14$. Ở mức $1$, $a_{1,0} = f(\frac14) - \frac12 (f(0) + f(\frac12)) = \frac3{16} - \frac18 = \frac1{16}$, và $a_{1,1} = \frac1{16}$ cũng vậy. Vì $f = x - x^2$, các hệ số tuyến tính theo $f$, và $x$ không có hệ số lều nào, @ex:bsp-faber-square cho $a_{j,k} = 4^{-j-1}$ với mọi $j$ và $k$.
:::

::: solution exr:bsp-quotient-axis
Với chuẩn max, $\inf_t \max(|1 - t|, 2) = 2$, đạt tại mỗi $t \in [-1, 3]$. Với $\lVert \cdot \rVert_1$, $\inf_t (|1 - t| + 2) = 2$, chỉ đạt tại $t = 1$. Trong cả hai trường hợp $\lVert [x] \rVert = |x_2|$, và $[x] \mapsto x_2$ là một đẳng cấu đẳng cự từ $\mathbb{R}^2 / M$ lên $\mathbb{R}$.
:::

::: solution exr:bsp-l1-dense-l2
Với $x \in \ell^1$, $\sum |x_k|^2 \le \big( \sup_k |x_k| \big) \sum |x_k| \le \lVert x \rVert_1^2$. Vậy $\ell^1 \subseteq \ell^2$ với $\lVert x \rVert_2 \le \lVert x \rVert_1$. Không gian con $c_{00} \subseteq \ell^1$ trù mật trong $\ell^2$, vì các phần đuôi của một $x \in \ell^2$ dần tới $0$. Dãy $(1/k)$ thuộc $\ell^2$ nhưng không thuộc $\ell^1$, nên $\ell^1$ không đóng trong $\ell^2$.

Nếu hai chuẩn tương đương trên $\ell^1$, chúng sẽ có cùng các dãy Cauchy và cùng các giới hạn. Khi đó $\ell^1$ với $\lVert \cdot \rVert_2$ sẽ đầy đủ, nên đóng trong $\ell^2$, điều này sai. Với $x = e_1 + \dots + e_n$, $\lVert x \rVert_1 / \lVert x \rVert_2 = \sqrt n$.
:::

::: solution exr:bsp-c1-norm
1. $N$ là tổng của hai nửa chuẩn, nên nó thỏa bất đẳng thức tam giác và $N(\lambda f) = |\lambda| N(f)$. Theo định lý giá trị trung bình, $|f(x) - f(0)| \le \lVert f' \rVert_\infty$, nên $\lVert f \rVert_\infty \le N(f)$. Vậy $N(f) = 0$ kéo theo $f = 0$, và $\lVert f \rVert_{C^1} \le 2 N(f)$. Ngoài ra $N(f) \le \lVert f \rVert_{C^1}$, vì $|f(0)| \le \lVert f \rVert_\infty$.
2. Ánh xạ $\Phi f = (f(0), f')$ tuyến tính và bảo toàn chuẩn theo định nghĩa của $N$. Vậy nó là đơn ánh. Với $(a, g)$, hàm $f(x) = a + \int_0^x g(t) \, dt$ thuộc $C^1[0, 1]$ và $\Phi f = (a, g)$, theo định lý cơ bản của giải tích. Vậy $\Phi$ là một đẳng cấu đẳng cự. Một dãy Cauchy trong $\mathbb{R} \times C[0, 1]$ là một dãy Cauchy ở mỗi thành phần, nên không gian này đầy đủ. Khi đó $C^1[0, 1]$ đầy đủ đối với $N$, và do đó đối với chuẩn tương đương $\lVert \cdot \rVert_{C^1}$.
:::

::: solution exr:bsp-basis-c
Cho $x \in c$ với $L = \lim x_n$. Tổng riêng $L \mathbf{1} + \sum_{n \le N} (x_n - L) e_n$ sai khác với $x$ một lượng $(0, \dots, 0, x_{N+1} - L, x_{N+2} - L, \ldots)$, có chuẩn $\sup_{n > N} |x_n - L|$ dần tới $0$. Vậy các hệ số là $L$, $x_1 - L$, $x_2 - L$, và cứ thế tiếp tục.

Về tính duy nhất, giả sử $a \mathbf{1} + \sum b_n e_n = 0$, với chuỗi hội tụ theo chuẩn. Khi đó $\sum b_n e_n = -a \mathbf{1}$. Các tổng riêng nằm trong $c_0$, một tập đóng, nên $-a \mathbf{1} \in c_0$ và $a = 0$. Khi đó số hạng thứ $k$ cho $b_k = 0$.
:::

::: solution exr:bsp-c-c0-norms
1. $T_a$ tuyến tính, và $T_a x \in c_0$ vì $x_n - L \to 0$. Từ $|a L| \le a \lVert x \rVert_\infty$ và $|x_n - L| \le 2 \lVert x \rVert_\infty$ ta được $\lVert T_a \rVert \le \max(a, 2)$. Dãy $x = (-1, 1, 1, \ldots)$ có chuẩn $1$ và $L = 1$, và $T_a x = (a, -2, 0, 0, \ldots)$ có chuẩn $\max(a, 2)$. Vậy $\lVert T_a \rVert = \max(a, 2)$. Với $y \in c_0$ cho $(R y)_n = y_{n+1} + y_1/a$. Khi đó $R y$ hội tụ tới $y_1/a$, và $T_a R y = (y_1, y_2, \ldots) = y$. Với $x \in c$, $T_a x$ có $y_1 = a L$ và $y_{n+1} = x_n - L$, nên $R T_a x = x$. Vậy $T_a$ là một song ánh với $T_a^{-1} = R$. Ngoài ra $\lVert R y \rVert_\infty \le (1 + 1/a) \lVert y \rVert_\infty$, và $y = (1, 1, 0, 0, \ldots)$ cho $(R y)_1 = 1 + 1/a$. Vậy $\lVert T_a^{-1} \rVert = 1 + 1/a$.
2. Tích là $\max(a, 2) (1 + 1/a)$. Với $a \le 2$ nó bằng $2 + 2/a \ge 3$, với đẳng thức tại $a = 2$. Với $a \ge 2$ nó bằng $a + 1 \ge 3$. Theo định nghĩa của $d$ như một cận dưới đúng, $d(c, c_0) \le 3$.
3. Với mỗi $x$, $\lVert x \rVert \le \lVert S^{-1} \rVert \, \lVert S x \rVert \le \lVert S^{-1} \rVert \, \lVert S \rVert \, \lVert x \rVert$. Nếu $\lVert S \rVert \, \lVert S^{-1} \rVert = 1$, cả hai đều là đẳng thức, nên $\lVert S x \rVert = \lVert S \rVert \, \lVert x \rVert$. Khi đó $S / \lVert S \rVert$ là một đẳng cấu đẳng cự từ $c$ lên $c_0$, điều mà @prop:bsp-c-c0 loại trừ.
:::

::: solution exr:bsp-dist-c0
Đặt $l = \limsup_n |x_n|$. Với $y \in c_0$, $|x_n - y_n| \ge |x_n| - |y_n|$ và $y_n \to 0$, nên $\lVert x - y \rVert_\infty \ge \limsup_n |x_n| = l$. Ngược lại, cho $\varepsilon > 0$ và lấy $N$ sao cho $|x_n| \le l + \varepsilon$ với $n > N$. Khi đó $y = (x_1, \dots, x_N, 0, \ldots) \in c_0$ và $\lVert x - y \rVert_\infty \le l + \varepsilon$. Vậy khoảng cách bằng $l$. Theo @def:bsp-quotient-norm, khoảng cách này là chuẩn của $[x]$.
:::

::: solution exr:bsp-quotient-open
Nếu $\lVert x \rVert < 1$, thì $\lVert \pi x \rVert \le \lVert x \rVert < 1$. Ngược lại, cho $\xi = [x]$ với $\lVert \xi \rVert < 1$. Vì $\lVert \xi \rVert$ là một cận dưới đúng, có một $m \in M$ với $\lVert x - m \rVert < 1$, và $\pi(x - m) = \xi$. Theo tính tuyến tính, $\pi$ ánh xạ hình cầu mở $B(x, r)$ lên hình cầu mở tâm $\pi x$ bán kính $r$. Vậy nếu $U$ mở và $x \in U$, với $B(x, r) \subseteq U$, thì $\pi(U)$ chứa hình cầu tâm $\pi x$ bán kính $r$, và $\pi(U)$ mở.
:::

::: solution exr:bsp-completion-proof
1. Nếu $(x_n)$ là một dãy Cauchy, thì $|\lVert x_n \rVert - \lVert x_m \rVert| \le \lVert x_n - x_m \rVert$, nên $\lim \lVert x_n \rVert$ tồn tại. Nếu $\lVert x_n - x'_n \rVert \to 0$, các giới hạn bằng nhau. Các tổng $(x_n + y_n)$ và các bội $(\lambda x_n)$ của các dãy Cauchy là các dãy Cauchy, và $\lVert (x_n + y_n) - (x'_n + y'_n) \rVert \le \lVert x_n - x'_n \rVert + \lVert y_n - y'_n \rVert$. Vậy các dãy tương đương cho các tổng tương đương, và tương tự cho các bội tương đương.
2. Các quy tắc của không gian vectơ đúng theo từng số hạng, với lớp của $(0, 0, \ldots)$ là phần tử không. Bất đẳng thức tam giác và $\lVert \lambda x_n \rVert = |\lambda| \, \lVert x_n \rVert$ vẫn đúng khi qua giới hạn. Nếu $\lim \lVert x_n \rVert = 0$, thì $(x_n)$ tương đương với $0$. Mêtric của chuẩn này là $\lim \lVert x_n - y_n \rVert$, chính là mêtric $\widehat{d}$ của @thm:cmpl-completion-exists. Vậy $\widehat{X}$ đầy đủ, và $\iota(X)$ trù mật trong nó. Ánh xạ $\iota$, gửi $x$ tới lớp của $(x, x, \ldots)$, tuyến tính và bảo toàn chuẩn.
3. Đặt $z = \lim \iota x_n$ và $w = \lim \iota y_n$ trong $\widehat{X}$. Ánh xạ $\varphi$ là một phép đẳng cự, nên nó liên tục, và $\varphi \circ \iota = j$ với $j$ tuyến tính. Vậy $\varphi(z + w) = \lim \varphi(\iota(x_n + y_n)) = \lim (j x_n + j y_n) = \varphi(z) + \varphi(w)$. Tương tự, $\varphi(\lambda z) = \lambda \varphi(z)$.
:::

::: solution exr:bsp-quotient-proof
Cho $\xi_k \in X/M$ với $\sum \lVert \xi_k \rVert < \infty$. Vì $\lVert \xi_k \rVert$ là cận dưới đúng của chuẩn của các phần tử thuộc $\xi_k$, có một $x_k \in \xi_k$ với $\lVert x_k \rVert < \lVert \xi_k \rVert + 2^{-k}$. Khi đó $\sum \lVert x_k \rVert \le \sum \lVert \xi_k \rVert + 1 < \infty$. Vì $X$ đầy đủ, @thm:nsp-absolute-series cho một tổng $x = \sum x_k$ trong $X$. Mà $\pi$ tuyến tính với $\lVert \pi \rVert \le 1$, nên
$$ \Big\lVert \sum_{k \le n} \xi_k - \pi x \Big\rVert = \Big\lVert \pi \Big( \sum_{k \le n} x_k - x \Big) \Big\rVert \le \Big\lVert \sum_{k \le n} x_k - x \Big\rVert \to 0 . $$
Vậy mỗi chuỗi hội tụ tuyệt đối trong $X/M$ đều hội tụ, và $X/M$ đầy đủ theo @thm:nsp-absolute-series.
:::

::: solution exr:bsp-faber-rates
1. Gọi $t$ là trung điểm của $[l, r]$, với $t - l = r - t = 2^{-j-1}$. Khi đó $a_{j,k} = \frac12 (f(t) - f(l)) + \frac12 (f(t) - f(r))$, nên $|a_{j,k}| \le L 2^{-j-1}$. Trên một ô $[u, v]$ có độ rộng $w = 2^{-n}$,
$$ L_n f(x) - f(x) = \frac{(v - x)(f(u) - f(x)) + (x - u)(f(v) - f(x))}{w} , $$
nên $|L_n f(x) - f(x)| \le 2 L (x - u)(v - x)/w \le L w / 2 = L 2^{-n-1}$.
2. Đặt $g = L_n f - f$ trên một ô $[u, v]$, và cố định $x \in (u, v)$. Hàm $\phi(t) = g(t) - c \, (t - u)(v - t)$ với $c = g(x)/((x - u)(v - x))$ triệt tiêu tại $u$, $x$ và $v$. Áp dụng định lý Rolle hai lần, $\phi''(\xi) = -f''(\xi) + 2c = 0$ với một $\xi$ nào đó. Vậy $g(x) = \frac12 f''(\xi)(x - u)(v - x)$, và $|g(x)| \le \lVert f'' \rVert_\infty w^2/8 = \lVert f'' \rVert_\infty 4^{-n}/8$. Với $f = x^2$, $f'' = 2$ và chặn bằng $4^{-n-1}$, chính là sai số của @ex:bsp-faber-square.
:::

::: solution exr:bsp-l1-nearest
Khoảng cách từ $(1, 0)$ tới $(t, t)$ là $|1 - t| + |t| \ge |(1 - t) + t| = 1$, với đẳng thức khi và chỉ khi $0 \le t \le 1$. Vậy mọi điểm của đoạn thẳng từ $(0, 0)$ tới $(1, 1)$ đều là điểm gần nhất. Hình cầu bán kính $1$ tâm $(1, 0)$ là một hình vuông, và một cạnh của nó nằm trên đường thẳng. Mặt phẳng với $\lVert \cdot \rVert_1$ không lồi chặt (@prop:bsp-not-strictly-convex), nên định lý không áp dụng được. Với $\lVert \cdot \rVert_2$ điểm gần nhất là hình chiếu trực giao $(\frac12, \frac12)$, ở khoảng cách $1/\sqrt2$. Với $\lVert \cdot \rVert_\infty$, $\max(|1 - t|, |t|)$ nhỏ nhất chỉ tại $t = \frac12$, với giá trị $\frac12$. Vậy, với điểm và đường thẳng này, điểm gần nhất duy nhất không đòi hỏi tính lồi đều.
:::

::: solution exr:bsp-banach-1922
1. $F(0) = F(0 + 0) = 2 F(0)$, nên $F(0) = 0$ và $F(-x) = -F(x)$. Theo quy nạp, $F(n x) = n F(x)$ với các số nguyên $n \ge 0$. Với $q \ge 1$, $F(x) = F(q \cdot x/q) = q F(x/q)$. Vậy $F(\frac{p}{q} x) = \frac{p}{q} F(x)$ với mọi số nguyên $p$ và $q \ge 1$.
2. Nếu $\lVert x \rVert \le 1/n$, thì $\lVert n x \rVert \le 1$, và $\lVert F(x) \rVert = \lVert F(n x) \rVert / n \le B/n$. Vậy $F(x_k) \to 0$ khi $x_k \to 0$. Khi đó $\lVert F(y) - F(x) \rVert = \lVert F(y - x) \rVert \to 0$ khi $y \to x$, nên $F$ liên tục.
3. Với $\lambda$ thực, lấy các số hữu tỉ $r_n \to \lambda$. Khi đó $r_n x \to \lambda x$, và theo phần 1 cùng tính liên tục của $F$, $F(\lambda x) = \lim F(r_n x) = \lim r_n F(x) = \lambda F(x)$. Vậy $F$ tuyến tính. Một ánh xạ cộng tính bị chặn trên hình cầu đơn vị là liên tục theo phần 2, nên nó tuyến tính, và một ánh xạ tuyến tính liên tục thì bị chặn (@thm:nsp-bounded-continuous).
:::

::: solution exr:bsp-clarkson-1936
1. Nếu $X$ không lồi đều, thì có một $\varepsilon > 0$ và các $x_n$, $y_n$ trong hình cầu đơn vị với $\lVert x_n - y_n \rVert \ge \varepsilon$ và $\lVert \frac12 (x_n + y_n) \rVert > 1 - \frac1n$. Hình cầu đơn vị compact (@cor:nsp-finite-dim), nên với một dãy con, $x_n \to x$ và $y_n \to y$. Khi đó $\lVert x - y \rVert \ge \varepsilon$ và $1 = \lVert \frac12 (x + y) \rVert \le \frac12 (\lVert x \rVert + \lVert y \rVert) \le 1$. Vậy $\lVert x \rVert = \lVert y \rVert = 1$ với $x \ne y$, trái với tính lồi chặt.
2. Theo @exr:bsp-l1-dense-l2, $\lVert x \rVert_2 \le \lVert x \rVert_1$, nên $\lVert x \rVert_1 \le N(x) \le 2 \lVert x \rVert_1$. Là tổng của hai chuẩn, $N$ là một chuẩn. Giả sử $N(x) = N(y) = N(\frac12 (x + y)) = 1$. Khi đó mỗi bất đẳng thức trong hai bất đẳng thức tam giác đều là đẳng thức, đặc biệt $\lVert x + y \rVert_2 = \lVert x \rVert_2 + \lVert y \rVert_2$. Bình phương lên ta được $\langle x, y \rangle = \lVert x \rVert_2 \lVert y \rVert_2$, nên $y = \lambda x$ với $\lambda > 0$ theo bất đẳng thức Cauchy-Schwarz. Khi đó $N(y) = \lambda N(x)$ cho $\lambda = 1$ và $x = y$.
3. $\lVert x \rVert_1 = \lVert y \rVert_1 = 1$ và $\lVert x \rVert_2 = \lVert y \rVert_2 = n^{-1/2}$. Đặt $a = 1 + n^{-1/2}$, $u = x/a$ và $v = y/a$, nên $N(u) = N(v) = 1$. Khi đó $N(u - v) \ge \lVert u - v \rVert_1 = 2/a \ge 1$. Vectơ $\frac12 (x + y)$ có $2n$ số hạng $\frac1{2n}$, nên $N(\frac12 (u + v)) = (1 + (2n)^{-1/2})/(1 + n^{-1/2}) \to 1$. Vậy không có $\delta > 0$ nào dùng được cho $\varepsilon = 1$.
:::

::: solution exr:bsp-compute
Với $x^2$, `Faber` cho $a_0 = 0$, $a_1 = 1$ và $a_{j,k} = -4^{-j-1}$ ở mọi mức, như trong @ex:bsp-faber-square. Với $e^x$ nó cho $a_0 = 1$, $a_1 = e - 1 \approx 1.71828$, $a_{0,0} \approx -0.21042$, và $a_{1,0} \approx -0.04034$, $a_{1,1} \approx -0.06650$. Ở mức $j$ hệ số gần bằng $-e^t 4^{-j}/8$, với $t$ là trung điểm của hàm lều.

`SupError` trên lưới gồm $2^{22} + 1$ điểm cho các sai số sau.

| $n$ | $e^x$ | tỉ số | $x^2$ |
|---|---|---|---|
| 1 | $6.6617 \cdot 10^{-2}$ | | $6.2500 \cdot 10^{-2}$ |
| 2 | $1.8774 \cdot 10^{-2}$ | $3.548$ | $1.5625 \cdot 10^{-2}$ |
| 4 | $1.2866 \cdot 10^{-3}$ | $3.878$ | $9.7656 \cdot 10^{-4}$ |
| 6 | $8.2310 \cdot 10^{-5}$ | $3.969$ | $6.1035 \cdot 10^{-5}$ |
| 8 | $5.1746 \cdot 10^{-6}$ | $3.992$ | $3.8147 \cdot 10^{-6}$ |
| 10 | $3.2389 \cdot 10^{-7}$ | $3.998$ | $2.3842 \cdot 10^{-7}$ |
| 12 | $2.0250 \cdot 10^{-8}$ | $3.9995$ | $1.4901 \cdot 10^{-8}$ |

Tỉ số là sai số ở mức $n - 1$ chia cho sai số ở mức $n$. Với $x^2$ nó đúng bằng $4$, với các sai số $4^{-n-1}$. Với $e^x$ nó tăng dần tới $4$. Phần 2 của @exr:bsp-faber-rates chặn sai số bởi $e \cdot 4^{-n}/8$, và tại $n = 12$ sai số bằng chặn này tới bốn chữ số. Độ chênh lớn nhất nằm ở ô cuối cùng, nơi $e^x$ lớn nhất.
:::

::: solution exr:bsp-lean
Trong Mathlib, `lp E p` là không gian các hàm `f` với `f i` thuộc `E i` mà chuẩn của chúng có lũy thừa bậc $p$ khả tổng. Thể hiện `lp.completeSpace` làm cho nó đầy đủ khi mỗi `E i` đầy đủ và $1 \le p$.

```lean
import Mathlib.Analysis.Normed.Lp.lpSpace

open scoped ENNReal

example (p : ℝ≥0∞) [Fact (1 ≤ p)] :
    CompleteSpace (lp (fun _ : ℕ => ℝ) p) :=
  inferInstance
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
