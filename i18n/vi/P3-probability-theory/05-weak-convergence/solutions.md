---
title: Lời giải
source: content/P3-probability-theory/05-weak-convergence/solutions.md
source_hash: "904f8bf2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wconv-histograms
1. Có. Hàm phân phối chuẩn $\Phi$ liên tục tại $0$, nên $\mathbb{P}(X_n \le 0) \to \Phi(0) = \frac12$. Ngoài ra $\mathbb{P}(X_n < 0) = \mathbb{P}(X_n \le 0) - \mathbb{P}(X_n = 0)$, và nguyên tử tại $0$ có khối lượng bằng số hạng nhị thức ở giữa, khoảng $0.7979/\sqrt{n}$. Vậy $\mathbb{P}(X_n < 0) \to \frac12$ cũng đúng.
2. $\mu_n \Rightarrow \delta_0$, vì $\int f \, d\mu_n$ là trung bình của $f$ trên $[0, 1/n]$ và dần tới $f(0)$ với $f$ liên tục. Ở đây $\mu_n(\{0\}) = 0$ với mọi $n$, trong khi $\delta_0(\{0\}) = 1$.
3. Sự hội tụ $F_n(x_i) \to F(x_i)$ chỉ được biết tại các điểm của $D$. Tại một điểm gián đoạn của $F$ nó có thể không đúng, như $\delta_{1/n}$ cho thấy tại $0$.
:::

::: answer chk:wconv-portmanteau
1. $F = \{0\}$. Mỗi $\mu_s$ có hàm mật độ, nên $\mu_s(\{0\}) = 0$, trong khi $\delta_0(\{0\}) = 1$.
2. Phân phối Poisson gán một khối lượng dương cho mỗi số nguyên $k \ge 0$ và không gán gì ở chỗ khác. Vậy $(a, b]$ là một tập liên tục khi và chỉ khi cả $a$ lẫn $b$ đều không phải là một số nguyên $k \ge 0$.
3. Các hàm $f_k$ của @eq:wconv-fk giảm về $\mathbf{1}_F$ chỉ khi $F$ đóng. Với một điểm $x$ của $\overline{F} \setminus F$, ta có $d(x, F) = 0$ và $f_k(x) = 1$ với mọi $k$, nên giới hạn là $\mathbf{1}_{\overline{F}}$.
:::

::: answer chk:wconv-mapping
1. Có. Hàm $h(x) = 1/x$, với giá trị bất kỳ tại $0$, liên tục ngoài $D_h = \{0\}$, và $\mathbb{P}(Z = 0) = 0$. Vậy $1/X_n \Rightarrow 1/Z$.
2. Không. Hàm $\lfloor x \rfloor$ không liên tục tại các số nguyên, và $X$ đặt toàn bộ khối lượng của nó lên $0$ và $1$. Kết luận có thể sai: với $X_n = X - 1/n$, ta có $\lfloor X_n \rfloor = X - 1$ với mọi $n$, và dãy này không hội tụ theo phân phối tới $\lfloor X \rfloor = X$.
3. Hàm $h(x) = \max(x, 0)$ liên tục trên $\mathbb{R}$, nên @thm:wconv-mapping áp dụng được với $D_h = \emptyset$.
:::

::: answer chk:wconv-helly
1. $F_n(x) = (x + n)/(2n)$ với $|x| \le n$, nên $F_n(x) \to \frac12$ với mọi $x$, và $G = \frac12$. Khi đó $G(\infty) - G(-\infty) = 0$: toàn bộ khối lượng thoát ra, mỗi phía một nửa.
2. Theo các $n$ chẵn, $\mu_n = \delta_n$ và $F_n(x) \to 0$ với mọi $x$. Theo các $n$ lẻ, $\mu_n = \delta_{-n}$ và $F_n(x) \to 1$. Cả hai giới hạn đều khuyết, với toàn bộ khối lượng mất về bên phải và về bên trái.
3. Trong Bước 3, cho cận dưới: một điểm $y < x$ với $G(y) > G(x) - \varepsilon$ tồn tại vì $G$ liên tục bên trái tại $x$. Cận trên chỉ dùng tính liên tục bên phải, tính chất này đúng ở mọi nơi.
:::

::: answer chk:wconv-prokhorov
1. Có với $\lambda \le 5$: theo bất đẳng thức Markov, $\mathbb{P}(N > a) \le \lambda / a \le 5/a$ với một biến Poisson $N$ có kỳ vọng $\lambda$. Không với mọi $\lambda$: theo bất đẳng thức Chebyshev, với $\lambda > a$, $\mathbb{P}(N \le a) \le \mathbb{P}(|N - \lambda| \ge \lambda - a) \le \lambda / (\lambda - a)^2$, và đại lượng này dần tới $0$ khi $\lambda \to \infty$. Vậy không có khoảng $[-a, a]$ nào chứa phần lớn khối lượng của mọi phân phối.
2. Theo bất đẳng thức Chebyshev, $\mathbb{P}(|X_n| > a) \le \mathbb{E}[X_n^2]/a^2 \le C/a^2$ với $C = \sup_n \mathbb{E}[X_n^2]$, và đại lượng này dần tới $0$ khi $a \to \infty$, đều theo $n$.
3. Dạng tập đóng của định lý portmanteau được dùng trong không gian compact $Q$, nên tập $\iota(F \cap K_m)$ phải đóng trong $Q$. Ảnh của một tập compact là compact, do đó đóng. Ảnh $\iota(F \cap S_0)$ chỉ đóng trong $\iota(S_0)$, mà tập này không nhất thiết đóng trong $Q$.
:::

::: answer chk:wconv-skorokhod
1. $F_n^{-1}(u) = 1/n$ và $F^{-1}(u) = 0$ với mọi $u \in (0, 1)$. Vậy $X_n$ là hằng số $1/n$ và $X$ là hằng số $0$, và $X_n \to X$ ở mọi nơi.
2. $F_n^{-1}(u) = \lceil nu \rceil / n$, điểm $k/n$ nhỏ nhất với $k/n \ge u$. Vậy $0 \le F_n^{-1}(u) - u < 1/n$ với mọi $u$.
3. Không. Cho $X_n = n$ với xác suất $1/n$ và $X_n = 0$ trong trường hợp còn lại, như trong @ex:wconv-mean-abs. Khi đó $\mathbb{E}|X_n| = 1$ với mọi $n$ và $X_n \Rightarrow 0$, nhưng $\mathbb{E}[X_n] = 1$ không dần tới $0$. Một cận cho các mômen bậc nhất không cho tính khả tích đều.
:::

::: answer chk:wconv-slutsky
1. $X_n Y_n + Y_n \Rightarrow Z + 1$, phân phối chuẩn $N(1, 1)$, theo @thm:wconv-slutsky với $Y_n \to 1$.
2. Khoảng cách Kolmogorov bằng $1$, đạt tại mọi $x \in [0, 0.3)$. Khoảng cách Lévy bằng $0.3$, như đã tính sau @def:wconv-levy-distance.
3. Phân phối $\delta_c$ tập trung tại một điểm, và hội tụ theo phân phối tới một hằng số kéo theo hội tụ theo xác suất theo @thm:pexp-modes, phần 6. Với dạng (4) của @thm:wconv-portmanteau: $\liminf_n \mathbb{P}(|Y_n - c| < \varepsilon) \ge \delta_c((c - \varepsilon, c + \varepsilon)) = 1$.
:::

## Bài tập

::: solution exr:wconv-uniform-grid
1. $F_n(x) = \lfloor nx \rfloor / n$ với $0 \le x \le 1$, với $F_n(x) = 0$ khi $x < 0$ và $F_n(x) = 1$ khi $x > 1$. Vì $nx - 1 < \lfloor nx \rfloor \le nx$, ta được $x - 1/n < F_n(x) \le x$.
2. Hàm phân phối của $U$ liên tục, và $F_n(x) \to F(x)$ với mọi $x$, nên $X_n \Rightarrow U$ theo @prop:wconv-cdf. Nhưng $\mathbb{P}(X_n \in \mathbb{Q}) = 1$ và $\mathbb{P}(U \in \mathbb{Q}) = 0$. Không có mâu thuẫn nào: bao đóng của $\mathbb{Q}$ là $\mathbb{R}$ và phần trong của nó rỗng, nên $\partial \mathbb{Q} = \mathbb{R}$ có khối lượng $1$, và $\mathbb{Q}$ không phải là một tập liên tục của phân phối đều.
:::

::: solution exr:wconv-dirac
Cho $\delta_{x_n} \Rightarrow \delta_x$, và cho $\varepsilon > 0$. Hàm $f(y) = \max(0, 1 - d(y, x)/\varepsilon)$ bị chặn và liên tục, với $f(x) = 1$ và $f(y) = 0$ khi $d(y, x) \ge \varepsilon$. Khi đó $f(x_n) = \int f \, d\delta_{x_n} \to \int f \, d\delta_x = 1$. Vậy $f(x_n) > 0$ với mọi $n$ đủ lớn, nghĩa là $d(x_n, x) < \varepsilon$. Do đó $x_n \to x$.
:::

::: solution exr:wconv-normal-tight
Viết một phân phối của họ dưới dạng phân phối của $m + sZ$ với $Z$ chuẩn tắc. Với $a > M$,
$$ \mathbb{P}(|m + sZ| > a) \le \mathbb{P}(s |Z| > a - M) \le \mathbb{P}\big(|Z| > (a - M)/s_0\big) . $$
Vì $\mathbb{P}(|Z| > 2.5758) = 0.01$, khoảng $[-a, a]$ với $a = M + 2.5758 \, s_0$ chứa ít nhất $0.99$ khối lượng của mỗi phân phối. Họ $N(0, s^2)$, $s > 0$, không chặt: với mỗi $a$, $N(0, s^2)([-a, a]) = 2\Phi(a/s) - 1 \to 0$ khi $s \to \infty$.
:::

::: solution exr:wconv-closed-open
1. Cho $V$ phân phối đều trên $(0, 1)$. Khi đó $\mu_n$ là phân phối của $V/n$, và $\mathbb{E}[f(V/n)] \to f(0)$ với $f \in C_b(\mathbb{R})$ theo định lý hội tụ bị chặn (@thm:mct-dominated).
2. $F = \{0\}$ là tập đóng, với $\mu_n(F) = 0 < 1 = \delta_0(F)$. $G = (0, 1)$ là tập mở, với $\mu_n(G) = 1 > 0 = \delta_0(G)$ với mọi $n$.
3. Các biên là $\{-1, 1\}$, $\{0, 1\}$, $\{0, 2\}$ và $\{1/2\}$. Vậy $(-1, 1)$ và $\{1/2\}$ là các tập liên tục của $\delta_0$, còn $[0, 1]$ và $(0, 2)$ thì không. Với $(-1, 1)$ và $\{1/2\}$ các khối lượng hội tụ, tới $1$ và tới $0$. Với $[0, 1]$ chúng cũng hội tụ, $1 \to 1$, dù tập này không phải là tập liên tục. Với $(0, 2)$ chúng không hội tụ: $\mu_n((0, 2)) = 1$ và $\delta_0((0, 2)) = 0$.
:::

::: solution exr:wconv-discontinuity-set
1. Cho $x \in D_h$. Có $\varepsilon > 0$ và các điểm $y_j \to x$ với $d'(h(y_j), h(x)) \ge \varepsilon$. Lấy $k$ với $1/k \le \varepsilon$. Với mỗi $\delta > 0$, các điểm $y = y_j$ với một $j$ lớn và $z = x$ cho thấy $x \in A_k$. Ngược lại, cho $h$ liên tục tại $x$ và $k \ge 1$. Chọn $\delta$ sao cho $d'(h(y), h(x)) < 1/(2k)$ khi $d(y, x) < \delta$. Khi đó $d'(h(y), h(z)) < 1/k$ với mọi $y, z$ trong hình cầu bán kính $\delta$ tâm $x$, nên $x \notin A_k$.
2. Cho $x \notin A_k$. Có $\delta > 0$ sao cho $d'(h(y), h(z)) < 1/k$ với mọi $y, z$ có $d(x, y) < \delta$ và $d(x, z) < \delta$. Cho $d(x', x) < \delta/2$. Hình cầu bán kính $\delta/2$ tâm $x'$ nằm trong hình cầu bán kính $\delta$ tâm $x$, nên $x' \notin A_k$. Phần bù của $A_k$ là tập mở. Vậy $D_h$ là một hợp đếm được của các tập đóng, và nó là một tập Borel. Lập luận này không dùng tính đo được nào của $h$.
:::

::: solution exr:wconv-shrinking-family
1. Với $Z$ chuẩn tắc, $N(0, 1/n)([-a, a])^c$ có khối lượng $\mathbb{P}(|Z| > a\sqrt{n}) \le \mathbb{P}(|Z| > a)$, đại lượng này dần tới $0$ khi $a \to \infty$, đều theo $n$.
2. Cho $\mu_j = N(0, 1/n_j)$ là một dãy của họ hội tụ yếu tới một phân phối $\nu$. Nếu $n_j \to \infty$, thì $\nu = \delta_0$, như trong @ex:wconv-shrinking-normal. Trong trường hợp ngược lại, một giá trị $m$ nào đó xuất hiện làm $n_j$ với vô hạn chỉ số $j$, và theo các $j$ đó phân phối là $N(0, 1/m)$, nên $\nu = N(0, 1/m)$ theo tính duy nhất của giới hạn. Vậy các giới hạn là các phân phối của họ và $\delta_0$. Phân phối $\delta_0$ không thuộc họ, vì mỗi phân phối của họ có hàm mật độ và $\delta_0(\{0\}) = 1$.
3. Họ này chặt, nên nó compact tương đối theo @thm:wconv-prokhorov. Nó không đóng, vì $\delta_0$ là một giới hạn của các phân phối của họ và không thuộc họ.
:::

::: solution exr:wconv-wald
1. Theo luật yếu (@thm:weak-law), $\hat p_n \to p$ theo xác suất. Hàm $g(t) = \sqrt{t(1-t)}$ liên tục tại $p$: cho $\varepsilon > 0$, chọn $\delta > 0$ với $|g(t) - g(p)| < \varepsilon$ khi $|t - p| < \delta$. Khi đó $\mathbb{P}(|g(\hat p_n) - g(p)| \ge \varepsilon) \le \mathbb{P}(|\hat p_n - p| \ge \delta) \to 0$.
2. Theo @thm:de-moivre-laplace, $X_n = \sqrt{n} \, (\hat p_n - p) \Rightarrow \sqrt{p(1-p)} \, Z$. Với $Y_n = \sqrt{\hat p_n (1 - \hat p_n)} \to c = \sqrt{p(1-p)} \ne 0$ theo xác suất, @thm:wconv-slutsky cho $X_n / Y_n \Rightarrow \sqrt{p(1-p)} \, Z / c = Z$. Giá trị của thương trên $\{Y_n = 0\}$ không quan trọng, vì đường thẳng $\{y = 0\}$ có khối lượng $0$ dưới phân phối của $(X, c)$.
3. Theo định lý giới hạn trung tâm, $Y_n \Rightarrow N(0, \frac14)$. Đặt $Y_n' = -Y_n$. Vì $N(0, \frac14)$ đối xứng, $Y_n' \Rightarrow N(0, \frac14)$ cũng đúng. Nhưng $Y_n / Y_n' = -1$ tại mọi nơi $Y_n \ne 0$, và $\mathbb{P}(Y_n = 0) \to 0$, nên $Y_n / Y_n' \Rightarrow \delta_{-1}$. @thm:wconv-slutsky cần mẫu số dần tới một hằng số theo xác suất. Ở đây nó dần theo phân phối tới một phân phối không phải là khối lượng điểm, và phân phối đồng thời của cặp không được xác định bởi hai giới hạn.
:::

::: solution exr:wconv-delta-method
1. Viết $\hat\theta_n - \theta = n^{-1/2} \cdot \sqrt{n} \, (\hat\theta_n - \theta)$. Theo @thm:wconv-slutsky, với các hằng số $n^{-1/2} \to 0$, tích dần tới $0$ theo phân phối. Hội tụ theo phân phối tới một hằng số là hội tụ theo xác suất (@thm:pexp-modes, phần 6).
2. Đặt $r(t) = (g(t) - g(\theta))/(t - \theta) - g'(\theta)$ với $t \ne \theta$ và $r(\theta) = 0$. Khi đó $r$ liên tục tại $\theta$, theo định nghĩa của đạo hàm. Như trong phần 1 của @exr:wconv-wald, $r(\hat\theta_n) \to 0$ theo xác suất.
3. $\sqrt{n} \, (g(\hat\theta_n) - g(\theta)) = \big(g'(\theta) + r(\hat\theta_n)\big) \cdot \sqrt{n} \, (\hat\theta_n - \theta)$. Thừa số thứ nhất dần tới $g'(\theta)$ theo xác suất, và thừa số thứ hai dần tới $N(0, \sigma^2)$ theo phân phối. Theo @thm:wconv-slutsky, tích dần theo phân phối tới $g'(\theta) \, W$ với $W \sim N(0, \sigma^2)$, tức là $N(0, g'(\theta)^2 \sigma^2)$.
4. Phân phối mũ có kỳ vọng $\theta$ có phương sai $\theta^2$, nên $\sqrt{n} \, (\bar X_n - \theta) \Rightarrow N(0, \theta^2)$ theo @thm:clt. Với $g(t) = 1/t$ và $g'(\theta) = -1/\theta^2$, giới hạn là $N(0, \theta^2/\theta^4) = N(0, 1/\theta^2)$.
:::

::: solution exr:wconv-quantile-gap
Ở đây $F_n^{-1}(u) = \lceil nu \rceil / n$ và $F^{-1}(u) = u$. Trên mỗi khoảng $((k-1)/n, k/n]$, độ chênh là $k/n - u$, với tích phân $\int_0^{1/n} v \, dv = 1/(2n^2)$. Có $n$ khoảng, nên $\mathbb{E}|X_n - X| = 1/(2n)$. Ở phía bên kia, $F(x) - F_n(x) = x - \lfloor nx \rfloor / n$ trên $[0, 1]$ và bằng $0$ ở ngoài, và cùng phép tính cho $\int |F_n(x) - F(x)| \, dx = 1/(2n)$.
:::

::: solution exr:wconv-wasserstein
Đặt $R_1 = \{(x, u) \in \mathbb{R} \times (0, 1) : G(x) < u \le F(x)\}$. Theo quy tắc đổi chỗ, $u \le F(x)$ khi và chỉ khi $F^{-1}(u) \le x$, và $G(x) < u$ khi và chỉ khi $x < G^{-1}(u)$. Vậy
$$ R_1 = \{(x, u) : F^{-1}(u) \le x < G^{-1}(u)\} . $$
Tương tự, $R_2 = \{F(x) < u \le G(x)\} = \{G^{-1}(u) \le x < F^{-1}(u)\}$. Các tập $R_1$ và $R_2$ là các tập Borel rời nhau. Với $x$ cố định, lát cắt của $R_1 \cup R_2$ là một khoảng có độ dài $|F(x) - G(x)|$. Với $u$ cố định, nó là một khoảng có độ dài $|F^{-1}(u) - G^{-1}(u)|$. Theo định lý Tonelli (@thm:fub-tonelli), cả hai tích phân đều bằng diện tích của $R_1 \cup R_2$. Các kỳ vọng hữu hạn làm cho diện tích hữu hạn, nhưng đẳng thức vẫn đúng trong $[0, \infty]$ trong mọi trường hợp.
:::

::: solution exr:wconv-semicontinuous
1. Cộng thêm một hằng số làm cả hai vế thay đổi cùng một lượng, nên ta có thể giả sử $f \ge 0$. Theo @prop:fub-tail-formula, $\int f \, d\mu_n = \int_0^\infty \mu_n(f > t) \, dt$. Mỗi tập $\{f > t\}$ là tập mở, nên $\liminf_n \mu_n(f > t) \ge \mu(f > t)$ theo dạng (4) của @thm:wconv-portmanteau. Theo bổ đề Fatou (@thm:mct-fatou) cho tích phân theo $t$,
$$ \liminf_n \int f \, d\mu_n \ge \int_0^\infty \liminf_n \mu_n(f > t) \, dt \ge \int_0^\infty \mu(f > t) \, dt = \int f \, d\mu . $$
2. Với một tập đóng $F$, hàm $-\mathbf{1}_F$ nửa liên tục dưới: $\{-\mathbf{1}_F > t\}$ là $S$, $S \setminus F$ hoặc $\emptyset$. Nó bị chặn dưới, và phần 1 cho $\liminf_n (-\mu_n(F)) \ge -\mu(F)$, chính là dạng (3). Hàm $|x|$ liên tục và không âm, nên phần 1 cho $\liminf_n \mathbb{E}|X_n| \ge \mathbb{E}|X|$, chính là @eq:wconv-fatou.
:::

::: solution exr:wconv-helly-compact
1. Ánh xạ $x \mapsto \arctan x$, với $\pm\infty \mapsto \pm\pi/2$, là một phép đẳng cự từ $\bar{\mathbb{R}}$ lên $[-\pi/2, \pi/2]$, nên $\bar{\mathbb{R}}$ là một không gian mêtric compact. Mỗi họ phân phối trên nó đều chặt với $K = \bar{\mathbb{R}}$, nên họ đó compact tương đối theo phần 1 của @thm:wconv-prokhorov.
2. Xem phân phối $\mu_n$ của $F_n$ như một phân phối trên $\bar{\mathbb{R}}$ không có khối lượng tại $\pm\infty$. Theo phần 1, một dãy con hội tụ yếu trên $\bar{\mathbb{R}}$ tới một phân phối $\nu$. Đặt $G(x) = \nu([-\infty, x])$ với $x \in \mathbb{R}$. Hàm này không giảm và liên tục bên phải, nên nó là một hàm phân phối khuyết. Nếu $G$ liên tục tại $x$, thì $\nu(\{x\}) = 0$, và $[-\infty, x]$ là một tập liên tục của $\nu$ với biên $\{x\}$. Theo dạng (5) của @thm:wconv-portmanteau, $F_{n_k}(x) = \mu_{n_k}([-\infty, x]) \to G(x)$. Độ đo của $G$ là $\nu$ trên $\mathbb{R}$, và khối lượng bị mất là $1 - \nu(\mathbb{R}) = \nu(\{-\infty, \infty\})$.
:::

::: solution exr:wconv-prokhorov-real
Cho $\mu_{n_k} \Rightarrow \mu$. Cố định $m$. Với $n_k \ge m$, ta có $(-m, m) \subseteq [-n_k, n_k]$, nên $\mu_{n_k}((-m, m)) \le 1 - \varepsilon$. Tập $(-m, m)$ là tập mở, nên theo dạng (4) của @thm:wconv-portmanteau,
$$ \mu((-m, m)) \le \liminf_k \mu_{n_k}((-m, m)) \le 1 - \varepsilon . $$
Cho $m \to \infty$. Khi đó $\mu(\mathbb{R}) \le 1 - \varepsilon < 1$, điều này không thể xảy ra với một phân phối. Vậy $\mathcal{F}$ chặt.
:::

::: solution exr:wconv-levy-metric
1. Điều kiện của @eq:wconv-levy chỉ yếu đi khi $\varepsilon$ tăng, nên nó đúng với mọi $\varepsilon > L(F, G)$. Tính đối xứng đã được chứng minh sau @def:wconv-levy-distance. Nếu $L(F, G) = 0$, thì $G(x) \le F(x + \varepsilon) + \varepsilon$ với mọi $\varepsilon > 0$, và tính liên tục bên phải cho $G(x) \le F(x)$. Theo tính đối xứng, $F(x) \le G(x)$, nên $F = G$. Với bất đẳng thức tam giác, giả sử điều kiện đúng với $\varepsilon_1$ cho $(F, G)$ và với $\varepsilon_2$ cho $(G, H)$. Khi đó
$$ H(x) \le G(x + \varepsilon_2) + \varepsilon_2 \le F(x + \varepsilon_1 + \varepsilon_2) + \varepsilon_1 + \varepsilon_2 , $$
và tương tự $H(x) \ge F(x - \varepsilon_1 - \varepsilon_2) - \varepsilon_1 - \varepsilon_2$. Vậy $L(F, H) \le \varepsilon_1 + \varepsilon_2$, và cho $\varepsilon_1 \downarrow L(F, G)$ và $\varepsilon_2 \downarrow L(G, H)$ ta được $L(F, H) \le L(F, G) + L(G, H)$.
2. Các điểm liên tục của $F$ trù mật, nên các điểm $x_i$ tồn tại. Theo @prop:wconv-cdf, chọn $N$ sao cho $|F_n(x_i) - F(x_i)| < \varepsilon$ với mọi $i$ và mọi $n \ge N$. Cho $n \ge N$. Với $x_{i-1} \le x \le x_i$, ta có $x_i < x + \varepsilon$ và $x_{i-1} > x - \varepsilon$, nên
$$ F(x - \varepsilon) - \varepsilon \le F(x_{i-1}) - \varepsilon < F_n(x_{i-1}) \le F_n(x) \le F_n(x_i) < F(x_i) + \varepsilon \le F(x + \varepsilon) + \varepsilon . $$
Với $x < x_0$, $F_n(x) \le F_n(x_0) < F(x_0) + \varepsilon < 2\varepsilon$ và $F(x - \varepsilon) - \varepsilon < 0$. Với $x > x_k$, $F_n(x) \ge F_n(x_k) > F(x_k) - \varepsilon > 1 - 2\varepsilon$ và $F(x + \varepsilon) + \varepsilon > 1$. Trong mọi trường hợp, điều kiện của @eq:wconv-levy đúng với $2\varepsilon$, nên $L(F_n, F) \le 2\varepsilon$.
:::

::: solution exr:wconv-prokhorov-1956
Prokhorov làm việc với các phân phối trên một không gian mêtric khả li đầy đủ và đưa vào mêtric của @def:wconv-levy-prokhorov, mà với nó các phân phối này lại tạo thành một không gian mêtric khả li đầy đủ. Tiêu chuẩn của ông để một họ là compact tương đối chính là điều kiện của @def:wconv-tight: với mỗi $\varepsilon$, có một tập compact chứa toàn bộ khối lượng của mỗi phân phối, trừ đi nhiều nhất $\varepsilon$. Ông chứng minh cả hai chiều, như trong @thm:wconv-prokhorov. Chương này không chứng minh rằng mêtric đó làm cho không gian các phân phối đầy đủ và khả li (phần 3 của @prop:wconv-metric). Sau đó bài báo áp dụng tiêu chuẩn này cho các quá trình ngẫu nhiên trong các không gian $C[0, 1]$ và $D[0, 1]$, mà P4 sẽ trình bày cùng với định lý Donsker.
:::

::: solution exr:wconv-skorokhod-1956
Skorokhod phát biểu rằng nếu các phân phối trên một không gian mêtric khả li đầy đủ hội tụ yếu, thì có các phần tử ngẫu nhiên trên khoảng đơn vị có các phân phối đó và hội tụ hầu chắc chắn, như trong @thm:wconv-skorokhod. Các quá trình của ông có quỹ đạo với các bước nhảy, chẳng hạn quỹ đạo của một quá trình Poisson. Hai quỹ đạo như vậy với một bước nhảy tại các thời điểm gần nhau $t$ và $t + h$ có khoảng cách đều bằng độ cao của bước nhảy, dù $h$ nhỏ đến đâu. Vậy với khoảng cách đều, các quỹ đạo trông giống nhau lại cách xa nhau, và không gian không khả li. Skorokhod cho phép một biến dạng nhỏ của trục thời gian trước khi so sánh các quỹ đạo, để hai bước nhảy có thể khớp với nhau. Điều này dẫn tới tôpô trên $D[0, 1]$ mang tên ông.
:::

::: solution exr:wconv-distance-compute
Phép thử Go `TestDistances` của `examples/P3/weakconv` in ra:

| $n$ | $10$ | $100$ | $1000$ | $10^4$ |
| --- | --- | --- | --- | --- |
| $K_n$, $p = 0.1$ | $0.23610$ | $0.08316$ | $0.02660$ | $0.00842$ |
| $L_n$, $p = 0.1$ | $0.16900$ | $0.05945$ | $0.01901$ | $0.00602$ |

Tại $n = 10^4$, các tích là $\sqrt{n} \, K_n = 0.8421$ và $\sqrt{n} \, L_n = 0.6020$. Với $p = 0.1$, $\rho = pq(p^2 + q^2) = 0.0738$ và $\sigma^3 = (0.09)^{3/2} = 0.027$, nên cận Berry-Esseen là $0.4748 \cdot 2.733 / \sqrt{n} = 1.298/\sqrt{n}$. Khoảng cách thực bằng khoảng $65\%$ của cận này.

Các tích với $p = 0.5$, $0.3$ và $0.1$ là $0.3989$, $0.4933$ và $0.8421$. Chúng tăng khi $p$ ra xa $\frac12$, vì các bước nhảy có độ lớn khoảng $\phi(0)/\sqrt{npq}$ lớn hơn và phân phối lệch hơn. Cả ba đều khớp trong phạm vi $0.0001$ với $\phi(0) (3 + q - p) / (6\sqrt{pq})$, trong đó $\phi(0) = 1/\sqrt{2\pi}$ là hàm mật độ chuẩn tắc tại $0$. Phần $\phi(0)/(2\sqrt{pq})$ là một nửa bước nhảy ở giữa, và phần $\phi(0)(q - p)/(6\sqrt{pq})$ đến từ độ bất đối xứng. Tỉ số $L_n / K_n$ gần $0.715$ trong cả ba trường hợp.
:::

::: solution exr:wconv-lean
Mệnh đề chính là bổ đề đó, nên một dòng là đủ để chứng minh:

```lean
open MeasureTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] [TopologicalSpace Ω] [OpensMeasurableSpace Ω]
    [HasOuterApproxClosed Ω] {μ : ProbabilityMeasure Ω} {μs : ℕ → ProbabilityMeasure Ω}
    (hμ : Tendsto μs atTop (𝓝 μ)) {F : Set Ω} (hF : IsClosed F) :
    limsup (fun n ↦ (μs n : Measure Ω) F) atTop ≤ (μ : Measure Ω) F :=
  ProbabilityMeasure.limsup_measure_closed_le_of_tendsto hμ hF
```

Dạng tập mở (4) là `ProbabilityMeasure.le_liminf_measure_open_of_tendsto hμ hG` cho một tập mở `G` với `hG : IsOpen G`. Mathlib chứng minh dạng tập đóng theo cùng cách như @thm:wconv-portmanteau: nó xấp xỉ $\mathbf{1}_F$ từ trên bằng các hàm liên tục bị chặn, và đó chính là điều mà lớp `HasOuterApproxClosed` cung cấp. Mọi không gian mêtric đều thuộc lớp này.
:::
