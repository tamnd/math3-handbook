---
title: "Lời giải"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/solutions.md
source_hash: "95bcb29d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:trid-opening
1. Ta có $\frac{\pi}{0.4} - \frac12 \sqrt{10\pi} + \frac14 = 7.853982 - 2.802496 + 0.25 = 5.301486$.
2. Vết này là vết của hình vuông cạnh $\pi$ tại thời điểm $s = t\pi^2/a^2$. Thay $s$ vào @eq:trid-square-trace: $\frac{a^2}{4\pi t} - \frac{a}{2\sqrt{\pi t}} + \frac14$. Diện tích là $a^2$, độ dài của biên là $4a$, và hằng số là $\frac14$ với mọi $a$.
:::

::: answer chk:trid-schatten
1. Ta có $\sum_k k^{-p/2} < \infty$ đúng khi $p > 2$.
2. Ta có $\lVert A \rVert = s_1(A)$, và $s_1(A)^p \le \sum_n s_n(A)^p$.
:::

::: answer chk:trid-trace
1. Ta có $\operatorname{tr} A = 0 + 0 = 0$. Nhưng $A^* A$ có các trị riêng $1$ và $0$, nên $\lVert A \rVert_{\mathcal{S}_1} = 1$.
2. Ta có $T_k g = \langle \bar e, g \rangle e$ với $e(x) = e^x$, một toán tử hạng một, nên $\operatorname{tr} T_k = \int_0^1 e^{2x} \, dx = \frac{e^2 - 1}{2}$.
:::

::: answer chk:trid-kss
1. Ta có $\lVert \mathbf{1}_{[0, 1]} \rVert_2 \lVert \mathbf{1}_{[-1, 1]} \rVert_2 = \sqrt 2$. Vì $\check g(z) = \int_{-1}^1 e^{2\pi i z\xi} \, d\xi = \frac{\sin 2\pi z}{\pi z}$ nên nhân là $\mathbf{1}_{[0, 1]}(x) \frac{\sin 2\pi(x - y)}{\pi(x - y)}$.
2. Ta có $(-\Delta + 1)^{-1} = T_g$ với $g(\xi) = (4\pi^2 |\xi|^2 + 1)^{-1}$, hàm này thuộc $L^p(\mathbb{R}^3)$ khi $2p > 3$. Vậy định lý áp dụng được với mọi $p \ge 2$.
:::

::: answer chk:trid-birman-schwinger
1. Với $x = x'/\lambda$ và $y = y'/\lambda$, hàm dưới dấu tích phân được nhân với $\lambda^4 \cdot \lambda^2$ và độ đo được nhân với $\lambda^{-6}$. Số trạng thái liên kết cũng không đổi: phép co giãn $u \mapsto \lambda^{3/2} u(\lambda x)$ là unita và biến $-\Delta + V$ thành $\lambda^{-2}$ nhân với $-\Delta + \lambda^2 V(\lambda x)$, sai khác một tương đương unita.
2. Cận @eq:trid-bs-bound cho $N(0, H) \le \lVert V \rVert_R^2 / (16\pi^2) < 1$, nên $N(0, H) = 0$.
:::

::: answer chk:trid-heat-trace
1. Các số hạng $e^{-t\pi^2 k^2/L^2}$ giảm theo $k$, nên tổng của chúng trên $k \ge 1$ không quá $\int_0^\infty e^{-t\pi^2 x^2/L^2} \, dx = \frac{L}{2\sqrt{\pi t}} = \frac{L}{\sqrt{4\pi t}}$.
2. Theo đẳng thức Parseval, $p_U(x) = \sum_j |\langle k(x, \cdot), e_j \rangle|^2 = \sum_j |T e_j(x)|^2$, và chứng minh của @prop:trid-heat-upper chặn mọi tổng riêng bởi $(4\pi t)^{-n/2}$.
:::

::: answer chk:trid-weyl
1. Vì $N(\lambda_k) < k \le N(\lambda_k + \varepsilon)$ với mọi $\varepsilon > 0$ nên nó nói rằng $\lambda_k \sim 4\pi^2 \big( k/(\omega_n |U|) \big)^{2/n}$.
2. Trong hai bất đẳng thức $\int P_1(e^{-x}) e^{-x} \, d\nu_t \le \nu_t([0, 1]) \le \int P_2(e^{-x}) e^{-x} \, d\nu_t$, có được khi lấy tích phân các bất đẳng thức theo từng điểm đối với $\nu_t$.
:::

::: answer chk:trid-li-yau
1. Trong $F \le \lVert e_\xi \rVert_{L^2(U)}^2 = |U|$, đó là chiều cao $m$ của bồn tắm. Cơ sở gồm các hàm riêng tồn tại vì $|U| < \infty$ (@prop:trid-heat-upper).
2. Cận này là $\frac12 \cdot 4\pi^2 \cdot \frac{1}{\pi} \cdot \frac{1}{\pi^2} = \frac{2}{\pi} \approx 0.64$, nhỏ hơn $2$ nhiều.
:::

::: answer chk:trid-computing
1. Trên cửa sổ này, ba hàm của mô hình có các cỡ $\frac{1}{4\pi t}$, $\frac{1}{8\sqrt{\pi t}}$ và $1$. Sai số của vết đến từ việc cắt bỏ các trị riêng và từ các số hạng bậc $\sqrt t$. Nó là một phần nhỏ hơn của một số hạng lớn hơn, nên nó làm lệch hệ số của $\frac{1}{4\pi t}$ ít nhất và làm lệch hằng số nhiều nhất.
2. Theo tính xen kẽ, $j_{1,2} > j_{0,2}$ và $j_{3,1} > j_{2,1}$, nên các không điểm nhỏ hơn $5.2$ là $j_{0,1} < j_{1,1} < j_{2,1}$. Với các bội $1, 2, 2$, $j_{2,1}^2 = 26.37$ là $\lambda_4 = \lambda_5$.
:::

## Bài tập

::: solution exr:trid-diagonal
Ta có $A^* A e_k = |a_k|^2 e_k$, nên $|A| e_k = |a_k| e_k$. Các giá trị kỳ dị là các trị riêng khác không của $|A|$ xếp theo thứ tự giảm kể cả bội, tức là các $|a_k|$ khác không xếp theo thứ tự giảm, và công thức của $\lVert A \rVert_{\mathcal{S}_p}$ suy ra từ đó. Với $p_0 \le p < q$, đặt $S = \lVert A \rVert_{\mathcal{S}_p}$. Khi đó $s_n(A)/S \le 1$, nên $\sum_n (s_n(A)/S)^q \le \sum_n (s_n(A)/S)^p = 1$, và $\lVert A \rVert_{\mathcal{S}_q} \le S$. Ngoài ra $s_1^p \le \sum_n s_n^p \le s_1^{p - p_0} \sum_n s_n^{p_0}$, nên $s_1 \le \lVert A \rVert_{\mathcal{S}_p} \le s_1^{1 - p_0/p} \lVert A \rVert_{\mathcal{S}_{p_0}}^{p_0/p}$, và vế phải dần tới $s_1 = \lVert A \rVert$.
:::

::: solution exr:trid-no-schatten
Các toán tử chéo có các phần tử $1/\log(k + 1)$ với $k \le N$ có hạng hữu hạn và hội tụ theo chuẩn tới $A$, vì các phần tử dần tới $0$. Vậy $A$ compact. Theo @exr:trid-diagonal, $s_k(A) = 1/\log(k + 1)$. Với $p < \infty$, $(\log(k + 1))^p \le k + 1$ khi $k$ lớn, nên $\sum_k (\log(k + 1))^{-p} \ge \sum_k \frac{1}{k + 1} - C = \infty$.
:::

::: solution exr:trid-projection
Cho $f_1, \ldots, f_n$ là một cơ sở trực chuẩn của ảnh của $P$. Với một cơ sở trực chuẩn $(e_j)$, $\langle e_j, P e_j \rangle = \lVert P e_j \rVert^2 = \sum_i |\langle f_i, e_j \rangle|^2$, và theo đẳng thức Parseval, $\sum_j \sum_i |\langle f_i, e_j \rangle|^2 = \sum_i \lVert f_i \rVert^2 = n$. Vì $P^* P = P$ có trị riêng $1$ với bội $n$, và ngoài ra chỉ có $0$, nên $s_1 = \cdots = s_n = 1$ và $\lVert P \rVert_{\mathcal{S}_p} = n^{1/p}$.
:::

::: solution exr:trid-interval-trace
Với $s = \pi t/L^2$, $\sum_{k \ge 1} e^{-t\pi^2 k^2/L^2} = \frac12 (\vartheta(s) - 1)$ với $\vartheta(s) = \sum_{m \in \mathbb{Z}} e^{-\pi m^2 s}$. Theo @thm:psum-theta, $\vartheta(s) = s^{-1/2} \vartheta(1/s)$, và $s^{-1/2} = L/\sqrt{\pi t}$, $\pi/s = L^2/t$. Vậy vết là $\frac{L}{2\sqrt{\pi t}} (1 + 2\sum_{j \ge 1} e^{-j^2 L^2/t}) - \frac12$, và đó là công thức cần chứng minh. Với $L = \pi$, viết vết dưới dạng $\frac12 \sqrt{\pi/t} - \frac12 + \varepsilon(t)$ với $0 < \varepsilon(t) \le 2\sqrt{\pi/t} \, e^{-\pi^2/t}$ khi $t \le 1$. Hình vuông cạnh $\pi$ có vết $\big( \frac12 \sqrt{\pi/t} - \frac12 + \varepsilon \big)^2 = \frac{\pi}{4t} - \frac12 \sqrt{\pi/t} + \frac14 + O(t^{-1} e^{-\pi^2/t})$.
:::

::: solution exr:trid-triangle
Đặt $S_N = (\sum_{n \le N} s_n^p)^{1/p}$ và $B_N = \sum_{n \le N} c_n \langle y_n, \cdot \rangle x_n$ với $c_n = s_n^{p-1}/S_N^{p-1}$. Khi đó $C B_N = \sum_{n \le N} c_n s_n \langle y_n, \cdot \rangle y_n$, nên $\operatorname{tr}(C B_N) = \sum_{n \le N} s_n^p / S_N^{p-1} = S_N$. Các giá trị kỳ dị của $B_N$ là các $c_n$, và vì $(p - 1) q = p$ nên $\sum_{n \le N} c_n^q = \sum_{n \le N} s_n^p / S_N^p = 1$. Vậy cận trên đúng ít nhất bằng $S_N$ với mọi $N$, do đó ít nhất bằng $\lVert C \rVert_{\mathcal{S}_p}$, và không quá $\lVert C \rVert_{\mathcal{S}_p}$ theo @prop:trid-trace-holder. Với $C$ và $D$ compact và $B$ có hạng hữu hạn, $\operatorname{tr}((C + D)B) = \operatorname{tr}(CB) + \operatorname{tr}(DB)$, và lấy cận trên đúng ta được $\lVert C + D \rVert_{\mathcal{S}_p} \le \lVert C \rVert_{\mathcal{S}_p} + \lVert D \rVert_{\mathcal{S}_p}$.
:::

::: solution exr:trid-trace-holder
Viết $s_n = s_n(A)$. *Một cận.* Với $D$ compact và $M \ge 1$, đặt $\sigma_k = \sum_{m \le k} \langle x_m, D y_m \rangle$ và $\tau_k = \sum_{m \le k} s_m(D)$, nên $|\sigma_k| \le \tau_k$ theo @eq:trid-ky-fan-sup. Phép lấy tổng từng phần và $s_m - s_{m+1} \ge 0$ cho
$$ \Big| \sum_{m \le M} s_m \langle x_m, D y_m \rangle \Big| = \Big| \sum_{m < M} (s_m - s_{m+1}) \sigma_m + s_M \sigma_M \Big| \le \sum_{m < M} (s_m - s_{m+1}) \tau_m + s_M \tau_M = \sum_{m \le M} s_m s_m(D) . $$

*Toán tử $AB$ thuộc lớp vết.* Cho $(u_n)$, $(v_n)$ là các họ trực chuẩn gồm $k$ vectơ và $C = \sum_{n \le k} \langle v_n, \cdot \rangle u_n$, nên $\lVert C \rVert \le 1$ và $s_m(BC) \le s_m(B)$. Khi đó $\sum_{n \le k} \langle v_n, AB u_n \rangle = \sum_m s_m \langle x_m, BC y_m \rangle$. Cận ở trên với $D = BC$ và bất đẳng thức Hölder cho các dãy cho $\sum_{n \le k} s_n(AB) \le \sum_m s_m s_m(B) \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$ theo @eq:trid-ky-fan-sup.

*Công thức.* Đặt $A_N = \sum_{n \le N} s_n \langle x_n, \cdot \rangle y_n$. Khi đó $A_N B = \sum_{n \le N} s_n \langle B^* x_n, \cdot \rangle y_n$ có vết $\sum_{n \le N} s_n \langle x_n, B y_n \rangle$. Các giá trị kỳ dị của $A - A_N$ là $s_{N+1}, s_{N+2}, \ldots$, nên bước trước cho $\lVert (A - A_N) B \rVert_{\mathcal{S}_1} \le (\sum_{n > N} s_n^p)^{1/p} \lVert B \rVert_{\mathcal{S}_q} \to 0$. Với $|\operatorname{tr} T| \le \lVert T \rVert_{\mathcal{S}_1}$, $\operatorname{tr}(AB) = \sum_n s_n \langle x_n, B y_n \rangle$, và cận ở trên với $D = B$ và $M \to \infty$ cho $|\operatorname{tr}(AB)| \le \sum_n s_n s_n(B) \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$.
:::

::: solution exr:trid-kss-torus
*Các vectơ.* Ta có $f g(D) e_k = g(k) f e_k$ và $|e_k| = 1$, nên $\sum_k \lVert f g(D) e_k \rVert^2 = \sum_k |g(k)|^2 \lVert f \rVert_2^2$.

*Nhân.* Đặt $G(z) = \sum_k g(k) e^{2\pi i k z}$, nên $G \in L^2(\mathbb{T})$ với $\lVert G \rVert_2 = \lVert g \rVert_{\ell^2}$ theo đẳng thức Parseval. Với $h \in L^2(\mathbb{T})$, $g(D) h = \sum_k g(k) \hat h(k) e_k = G * h$, nên $f g(D)$ có nhân $f(x) G(x - y)$. Tích phân của bình phương nhân là $\int |f(x)|^2 \int |G(x - y)|^2 \, dy \, dx = \lVert f \rVert_2^2 \lVert G \rVert_2^2$, vì $\mathbb{T}$ bất biến dưới phép tịnh tiến.
:::

::: solution exr:trid-bathtub-equality
Nếu đẳng thức xảy ra thì tích phân của hàm $(|\xi|^2 - R^2)(F - G) \ge 0$ bằng $0$. Vì vậy hàm này bằng không hầu khắp nơi, và $F = G$ hầu khắp nơi ngoài mặt cầu $|\xi| = R$, một tập có độ đo không. Bây giờ $\varphi_k \in L^1$ theo bất đẳng thức Cauchy-Schwarz, vì $|U| < \infty$, nên $\hat\varphi_k$ và $F$ liên tục. Một hàm liên tục bằng $|U| \mathbf{1}_{|\xi| \le R}$ hầu khắp nơi thì bằng $|U|$ trên hình cầu mở và bằng $0$ ngoài hình cầu đóng, điều này không thể xảy ra tại một điểm của mặt cầu. Vậy bất đẳng thức của bổ đề là ngặt với $F$, và @eq:trid-li-yau cũng vậy.
:::

::: solution exr:trid-volterra
Ta có $J^* g(x) = \int_x^1 g$, và $J J^*$ có nhân $\min(x, y)$ như trong @ex:trid-mercer. Nếu $J J^* u = \mu u$ với $\mu > 0$ thì $u = \mu^{-1} \int_0^1 \min(x, y) u(y) \, dy$ liên tục với $u(0) = 0$, tiếp đó $u' = \mu^{-1} \int_x^1 u$ với $u'(1) = 0$, và $u'' = -u/\mu$. Vậy $u = \sin(\omega x)$ với $\omega = \mu^{-1/2}$ và $\cos \omega = 0$, tức là $\omega = (k - \frac12)\pi$, và mỗi trị riêng đều đơn. Đảo lại, các hàm này là các hàm riêng. Các trị riêng khác không của $J^* J$ và $J J^*$ trùng nhau kể cả bội, nên $s_k(J) = \mu_k^{1/2} = \frac{2}{(2k - 1)\pi}$.
:::

::: solution exr:trid-rectangle
Các trị riêng là $(j\pi/a)^2 + (k\pi/b)^2$, nên vết là $Z_a(t) Z_b(t)$ với vết $Z_L(t) = \frac{L}{\sqrt{4\pi t}} - \frac12 + \varepsilon_L(t)$ của khoảng từ @exr:trid-interval-trace, trong đó $0 < \varepsilon_L(t) \le C t^{-1/2} e^{-L^2/t}$ khi $t \le 1$. Nhân ra ta được $\frac{ab}{4\pi t} - \frac{a + b}{4\sqrt{\pi t}} + \frac14$ cộng với các số hạng không quá $C' t^{-1} e^{-m^2/t}$ với $m = \min(a, b)$, tức là $O(t^{-1/2} e^{-c/t})$ với mọi $c < m^2$. Vết xác định các hệ số của $t^{-1}$ và $t^{-1/2}$, do đó xác định $ab$ và $a + b$, và $a$, $b$ là các nghiệm của $x^2 - (a + b)x + ab$.
:::

::: solution exr:trid-images
Tịnh tiến $x + r$ một đoạn $2r$ làm hàm sin được nhân với thừa số $(-1)^k$, và hàm sin là lẻ đối với mỗi không điểm của nó; từ đó có các tính đối xứng và chu kỳ $4r$. Cố định $y \in I$ và gọi chuỗi đã cho là $h(x)$; chuỗi hội tụ đều, nên $h$ liên tục, và nó triệt tiêu tại $\pm r$. Thế $x \mapsto x - 4rj$ trong các số hạng loại thứ nhất và $x \mapsto 2r - 4rj - x$ trong các số hạng loại thứ hai. Vì $K_t$ chẵn, $\varphi_k$ có chu kỳ $4r$ và $\varphi_k(2r - x) = -\varphi_k(x)$, các số hạng trở thành các tích phân của $K_t(x - y) \varphi_k(x)$ trên các khoảng $I + 4rj$ và $(r, 3r) + 4rj$, các khoảng này lát kín $\mathbb{R}$:
$$ \int_I h(x) \varphi_k(x) \, dx = \int_{\mathbb{R}} K_t(x - y) \varphi_k(x) \, dx = e^{-t\lambda_k} \varphi_k(y) , $$
theo công thức đã cho với $a = k\pi/(2r)$. Vậy $h$ và $p_I(t, \cdot, y)$ có cùng các hệ số trong cơ sở trực chuẩn $(\varphi_k)$ của $L^2(I)$, và cả hai liên tục, nên chúng trùng nhau. Tại $x = y = 0$, các số hạng là $K_t(2rm)$ với dấu $(-1)^m$, và đó là công thức của @lem:trid-interval-kernel.
:::

::: solution exr:trid-bs-ball
Với một hàm riêng xuyên tâm $\psi$ có trị riêng $-\kappa^2 < 0$, hàm $u = r\psi$ thỏa mãn $u(0) = 0$, $-u'' = (g - \kappa^2) u$ khi $r < 1$ và $-u'' = -\kappa^2 u$ khi $r > 1$, với $u$ và $u'$ liên tục tại $1$. Ở đây $\kappa^2 < g$: vì $H \ge -g$ nên $\kappa^2 \le g$, và $\kappa^2 = g$ cho $u = r$ ở bên trong, nên $u'(1) = u(1)$, trong khi ở bên ngoài $u'(1) = -\kappa u(1)$. Vậy $u = \sin(kr)$ ở bên trong với $k = \sqrt{g - \kappa^2}$, $u = c e^{-\kappa r}$ ở bên ngoài, và $k \cot k = -\kappa < 0$. Nếu $g \le \pi^2/4$ thì $k < \pi/2$ và $k \cot k > 0$, nên không có nghiệm nào. Nếu $g > \pi^2/4$ thì hàm $k \cot k + \sqrt{g - k^2}$ dương tại $k = \pi/2$ và âm ở gần $\min(\pi, \sqrt g)$, nên nó có một không điểm ở giữa. Trạng thái cơ bản là xuyên tâm. Vì $V$ xuyên tâm nên mỗi không gian riêng của $H$ sinh bởi các hàm $\psi = r^{-1} u(r) Y_{\ell m}$. Với một $\psi$ như thế trong $H^1$, tọa độ cực cho $q(\psi) = \int_0^\infty \big( |u'|^2 + \ell(\ell + 1) |u|^2 / r^2 - g \mathbf{1}_{r < 1} |u|^2 \big) \, dr$, như trong @prop:schr-radial-reduction. Số hạng ly tâm không âm, nên hàm xuyên tâm $\psi_0 = r^{-1} u Y_{00}$ có $q(\psi_0) \le q(\psi)$ và $\lVert \psi_0 \rVert = \lVert \psi \rVert$. Vậy nếu $q(\psi) = -\kappa^2 \lVert \psi \rVert^2$ thì $q(\psi_0) \le -\kappa^2 \lVert \psi_0 \rVert^2$, và theo nguyên lý min-max, $H$ trên các hàm xuyên tâm có một trị riêng không quá $-\kappa^2$.
:::

::: solution exr:trid-karamata-monotone
Bất đẳng thức $1 + \sin \lambda \ge 0$ cho $N \ge 0$, và $N(0) = 0$. Tích phân từng phần cho $\int_0^\infty e^{-t\lambda} \, dN = t \int_0^\infty e^{-t\lambda} N(\lambda) \, d\lambda = \frac1t + t \operatorname{Im} \frac{1}{(t - i)^2} = \frac1t + \frac{2t^2}{(1 + t^2)^2}$. Vậy $t Z(t) = 1 + \frac{2t^3}{(1 + t^2)^2} \to 1$, trong khi $N(\lambda)/\lambda = 1 + \sin \lambda$ dao động. Giả thiết không được thỏa mãn là $N$ không giảm: $N'(\lambda) = 1 + \sin \lambda + \lambda \cos \lambda = 1 - (2m + 1)\pi < 0$ tại $\lambda = (2m + 1)\pi$.
:::

::: solution exr:trid-thin-domain
Ta có $|U| = \int 2 e^{-x^2} \, dx = 2\sqrt\pi$, và @thm:trid-weyl-law cho $N(\lambda) \sim \pi \cdot 2\sqrt\pi \cdot \lambda/(4\pi^2) = \lambda/(2\sqrt\pi)$. Khoảng cách theo phương thẳng đứng tới biên chặn trên $d$, nên $\{d < \rho\}$ chứa các điểm có $e^{-x^2} - \rho < |y| < e^{-x^2}$. Với $|x| \le \sqrt{\log(1/\rho)}$, tập này có độ dài $2\rho$ theo $y$, nên $|\{d < \rho\}| \ge 4\rho \sqrt{\log(1/\rho)}$, và không hằng số $M$ nào thỏa mãn.
:::

::: solution exr:trid-polygon
1. Mỗi góc vuông cho $\frac{\pi^2 - \pi^2/4}{24\pi \cdot \pi/2} = \frac1{16}$, và bốn góc cho $\frac14$, hằng số của @eq:trid-square-trace.
2. Các hàm riêng $\sin jx \sin ky - \sin kx \sin jy$ với $j > k \ge 1$ cho vết $\frac12 (S(t)^2 - S(2t))$ với $S(t) = \sum_{k \ge 1} e^{-tk^2}$. Theo @exr:trid-interval-trace, $S(t) = \frac12 \sqrt{\pi/t} - \frac12 + o(1)$, nên vết là
$$ \frac{\pi}{8t} - \frac{(2 + \sqrt 2)\sqrt\pi}{8\sqrt t} + \frac38 + o(1) . $$
Diện tích $\frac{\pi^2}{2}$ cho $\frac{\pi}{8t}$, và chu vi $(2 + \sqrt 2)\pi$ cho số hạng thứ hai. Các góc $\frac\pi2, \frac\pi4, \frac\pi4$ cho $\frac1{16} + 2 \cdot \frac{15}{96} = \frac38$.
3. Với $\alpha_1 + \alpha_2 + \alpha_3 = \pi$, hằng số là $\frac{1}{24\pi} \big( \pi^2 \sum_i \frac{1}{\alpha_i} - \pi \big)$. Vì $1/\alpha$ lồi nên $\sum_i 1/\alpha_i \ge 9/\pi$, dấu bằng chỉ xảy ra khi các góc bằng nhau, nên hằng số ít nhất bằng $\frac{9\pi - \pi}{24\pi} = \frac13$.
:::

::: solution exr:trid-liyau1983
1. Ta có $C_n = 4\pi^2 \omega_n^{-2/n}$, và định luật Weyl cho $\lambda_N \sim 4\pi^2 (N/(\omega_n |U|))^{2/n} = C_n (N/|U|)^{2/n}$.
2. Các số hạng $\lambda - \lambda_k$ dương đúng khi $\lambda_k < \lambda$, nên $\sum_k (\lambda - \lambda_k)_+ = \max_N (N\lambda - \sum_{k \le N} \lambda_k)$. Theo @eq:trid-li-yau, số này không quá giá trị lớn nhất trên các số thực $N \ge 0$ của $N\lambda - \frac{n}{n + 2} C_n |U|^{-2/n} N^{1 + 2/n}$. Giá trị lớn nhất đạt được tại $N_* = |U| (\lambda/C_n)^{n/2}$ và bằng $\frac{2}{n + 2} N_* \lambda$, và $C_n^{-n/2} = \omega_n/(2\pi)^n$ cho cận Berezin.
3. Với mọi $\lambda > 0$, $\sum_{k \le N} \lambda_k \ge N\lambda - \sum_k (\lambda - \lambda_k)_+ \ge N\lambda - \frac{2}{n + 2} \omega_n |U| \lambda^{1 + n/2} / (2\pi)^n$. Chọn $\lambda = C_n (N/|U|)^{2/n}$, nên $\omega_n |U| \lambda^{n/2}/(2\pi)^n = N$. Vế phải là $\frac{n}{n + 2} N\lambda$, và đó là @eq:trid-li-yau.
:::

::: solution exr:trid-compute-disk
Trên $[0.002, 0.02]$, phép khớp cho $A = 3.141690$, $L = 6.287627$, $c = 0.170516$, như trong @sec:trid-computing. Trên $[0.0002, 0.002]$, nó cho $A = 1.19$, $L = -139$ và $c = -161$. Nguyên nhân là việc cắt bỏ các trị riêng: $\lambda_{2000} = 8161$, nên tại $t = 0.0002$ các trị riêng bị thiếu đóng góp khoảng $e^{-1.63}/(4t) \approx 240$ vào một vết cỡ $1220$. Cửa sổ phải có $t_0 \lambda_K$ lớn; với $t_0 = 0.0002$, điều này đòi hỏi $\lambda_K$ gần $8 \cdot 10^4$, tức là khoảng $2 \cdot 10^4$ trị riêng.
:::

::: solution exr:trid-lean-trace
```lean
import Mathlib

open LinearMap

theorem trace_nonneg_of_eigenvalues {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] [FiniteDimensional ℝ E] {n : ℕ}
    (hn : Module.finrank ℝ E = n) {T : E →ₗ[ℝ] E} (hT : T.IsSymmetric)
    (hpos : ∀ i, 0 ≤ hT.eigenvalues hn i) : 0 ≤ T.trace ℝ E := by
  rw [hT.trace_eq_sum_eigenvalues hn]
  simpa using Finset.sum_nonneg fun i (_ : i ∈ Finset.univ) => hpos i
```

Sau phép viết lại, mục tiêu là chứng minh rằng một tổng các trị riêng, được ép kiểu sang $\mathbb{R}$, là không âm, và `simpa` bỏ phép ép kiểu đó. Một phép chiếu trực giao $P$ là đối xứng với các trị riêng $0$ và $1$, nên định lý cho $\operatorname{tr} P \ge 0$. Công thức vết cho $\operatorname{tr} P = n$, số các trị riêng bằng $1$, như trong @exr:trid-projection.

Mã này đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
