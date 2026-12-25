---
title: "Lời giải"
source: content/N8-fourier-analysis/08-tempered-distributions/solutions.md
source_hash: "cb6a16d7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tdis-examples
1. Theo @eq:tdis-one nó là $\varphi(0) = e^{-\pi}$.
2. $\cos 2\pi x = \frac12(e^{2\pi i x} + e^{-2\pi i x})$, nên phiếm hàm là $\varphi \mapsto \frac12(\varphi(1) + \varphi(-1))$.
3. Theo phép nghịch đảo, $\hat \varphi$ có thể là bất kỳ hàm nào trong $\mathcal{S}(\mathbb{R})$, chẳng hạn một hàm dương bằng $e^{-x/2}$ khi $x \ge 0$. Khi đó tích phân phân kỳ.
:::

::: answer chk:tdis-definition
1. $|\varphi'(2)| \le \sup |\varphi'| \le q_1(\varphi)$, nên $C = N = 1$.
2. Có. Hàm $\frac{\log|x|}{1 + x^2}$ khả tích, nên phần 1 của @prop:tdis-examples áp dụng được với $m = 1$.
3. $e^{-x}$ thì không, vì không đa thức nào chặn nó khi $x \to -\infty$. $e^{ix^3}$ thì có, vì mỗi đạo hàm là một đa thức nhân với $e^{ix^3}$.
:::

::: answer chk:tdis-operations
1. $(x^2 \delta'')(\varphi) = (x^2 \varphi)''(0) = 2\varphi(0)$, nên $x^2 \delta'' = 2\delta$.
2. Ở đây $B = tI$ và $|\det B| = t^n$, nên $\delta(t \, \cdot)(\varphi) = t^{-n} \varphi(0)$.
3. Với $T = 1$ nó là hằng số $\int \varphi$. Với $T = x$ nó là $\int (x - y) \varphi(y) \, dy = x \int \varphi - \int y \varphi(y) \, dy$.
:::

::: answer chk:tdis-fourier
1. $e^{-2\pi i \xi} - e^{2\pi i \xi} = -2i \sin 2\pi \xi$.
2. $\hat x = \frac{i}{2\pi} \delta'$, và sóng tịnh tiến nó đi $1$. Biến đổi là $\frac{i}{2\pi} \delta_1'$.
3. $f = \frac12(1 + \operatorname{sgn})$ hầu khắp nơi, nên $\hat f = \frac12 \delta + \frac{1}{2\pi i} \operatorname{pv} \frac1\xi$.
:::

::: answer chk:tdis-milestone
1. $\hat{\hat T}(\varphi) = T(\hat{\hat \varphi}) = T(\tilde \varphi) = -T(\varphi)$.
2. Bước 1. Nếu $\varphi \ne 0$ có giá compact, thì $\hat \varphi$ không có, nên $T(\hat \varphi)$ không có nghĩa.
3. $T = 1 + \delta$ có $\hat T = \delta + 1$.
:::

::: answer chk:tdis-comb
1. $e^{-\pi i \xi} \delta_{\mathbb{Z}} = \sum_k (-1)^k \delta_k$.
2. $c_n(\delta_{\mathbb{Z}}) = 1$, nên $c_n(T) = 2\pi i n$.
3. Không. Theo phần 1 của @prop:tdis-periodic, các hệ số sẽ phải có độ tăng đa thức.
:::

::: answer chk:tdis-sobolev
1. Biến đổi là $\frac{2}{1 + 4\pi^2 \xi^2}$. Bình phương của nó giảm như $|\xi|^{-4}$, nên điều kiện là $2s - 4 < -1$, tức là $s < \frac32$.
2. Không. Biến đổi của nó là $\delta$, vốn không phải là một hàm.
3. Trong $H^{s-2}(\mathbb{R}^n)$, vì $\widehat{\Delta T} = -4\pi^2 |\xi|^2 \hat T$ và $|\xi|^4 (1 + |\xi|^2)^{s - 2} \le (1 + |\xi|^2)^s$.
:::

::: answer chk:tdis-fundamental
1. Tích phân là $\hat E_1(0) = 1$.
2. Có, vì $\int_0^1 r^{-2} r^3 \, dr$ hữu hạn.
3. $P(\xi) = 4\pi^2 \xi^2 - a^2$ có các không điểm đơn tại $\pm \frac{a}{2\pi}$. Gần chúng, $1/P$ cư xử như một bội của $\frac{1}{\xi \mp a/(2\pi)}$, một hàm không khả tích. Một giá trị chính tại mỗi không điểm cho một nghiệm.
:::

## Lời giải

::: solution exr:tdis-delta-pairs
Theo @prop:tdis-delta-transform, biến đổi thứ nhất là $\frac12(e^{-2\pi i a \xi} + e^{2\pi i a \xi}) = \cos 2\pi a \xi$, và biến đổi thứ hai là $-2i \sin 2\pi a \xi$. Theo @prop:tdis-rules, biến đổi thứ ba là $2\pi i \xi \, e^{-2\pi i a \xi}$.
:::

::: solution exr:tdis-square
$(x - 1)^2 = x^2 - 2x + 1$ có biến đổi $-\frac{1}{4\pi^2} \delta'' - \frac{i}{\pi} \delta' + \delta$. Hàm Gauss $\varphi$ là biến đổi của chính nó, với $\varphi(0) = 1$, $\varphi'(0) = 0$ và $\varphi''(0) = -2\pi$. Vậy biến đổi cho $\frac{1}{2\pi} + 1 = 1.159155$. Tính trực tiếp, $\int (x - 1)^2 e^{-\pi x^2} \, dx = \frac{1}{2\pi} - 0 + 1$.
:::

::: solution exr:tdis-sign
Tích phân từng phần cho $\int_0^\infty x \varphi' = -\int_0^\infty \varphi$ và $\int_{-\infty}^0 (-x) \varphi' = \int_{-\infty}^0 \varphi$. Vậy $|x|'(\varphi) = -\int |x| \varphi' = \int_0^\infty \varphi - \int_{-\infty}^0 \varphi = \operatorname{sgn}(\varphi)$. Cùng với @eq:tdis-sign-derivative, $|x|'' = \operatorname{sgn}' = 2\delta$. Biến đổi của phương trình này là $(2\pi i \xi)^2 U = 2$, và ta chia cho $-4\pi^2$.
:::

::: solution exr:tdis-not-tempered
1. Hàm $\sin(e^x)$ bị chặn, nên nó ôn hòa, và đạo hàm của nó cũng vậy. Trên $C_c^\infty(\mathbb{R})$ đạo hàm này là hàm $e^x \cos(e^x)$.
2. Theo @eq:tdis-weight, $k^5 |\varphi(k)| \le C_4 \, k^5 (1 + k^2)^{-4} q_8(\varphi)$, và tổng theo $k$ hội tụ. Với phân bố thứ hai, lấy $\psi \in C_c^\infty(\mathbb{R})$ có giá trong $(-\frac12, \frac12)$ và $\psi(0) = 1$. Các hàm $\varphi_k(x) = e^{-k/2} \psi(x - k)$ dần tới $0$ trong $\mathcal{S}(\mathbb{R})$, như trong Mục 8.2. Giá trị tại $\varphi_k$ là $e^k e^{-k/2} = e^{k/2}$, và nó dần tới $\infty$.
:::

::: solution exr:tdis-cos
Vì $\cos 2\pi a x = \frac12(e^{2\pi i a x} + e^{-2\pi i a x})$, biến đổi thứ nhất là $\frac12(\delta_a + \delta_{-a})$. Tiếp theo, $\cos^2 2\pi a x = \frac12 + \frac12 \cos 4\pi a x$ cho $\frac12 \delta + \frac14(\delta_{2a} + \delta_{-2a})$. Theo phần 2 của @prop:tdis-rules, biến đổi thứ ba là $\frac{1}{2\pi i} \big( \operatorname{pv} \frac{1}{\xi - a} + \operatorname{pv} \frac{1}{\xi + a} \big)$, trong đó các số hạng là các bản tịnh tiến của $\operatorname{pv} \frac1\xi$ đi $a$ và $-a$.
:::

::: solution exr:tdis-pv
Định lý Fubini cho $m_{\varepsilon, R}(\xi) = \int_{\varepsilon \le |x| \le R} \frac{e^{-2\pi i x \xi}}{x} \, dx$. Phần chẵn triệt tiêu, và với $u = 2\pi x |\xi|$
$$ m_{\varepsilon, R}(\xi) = -2i \operatorname{sgn}(\xi) \int_{2\pi \varepsilon |\xi|}^{2\pi R |\xi|} \frac{\sin u}{u} \, du . $$
Theo tích phân Dirichlet, đại lượng này dần tới $-2i \operatorname{sgn}(\xi) \cdot \frac\pi2$ khi $\varepsilon \to 0$ và $R \to \infty$. Các tích phân $\int_0^t \frac{\sin u}{u} \, du$ bị chặn theo $t$, nên các $m_{\varepsilon, R}$ bị chặn bởi một hằng số. Theo định lý hội tụ bị trội, $\operatorname{pv} \frac1x(\hat \varphi) = -\pi i \int \operatorname{sgn}(\xi) \varphi(\xi) \, d\xi$.
:::

::: solution exr:tdis-delta-h
Biến đổi của $\delta^{(m)}$ là $(2\pi i \xi)^m$. Tích phân của $(1 + \xi^2)^s \xi^{2m}$ hữu hạn khi và chỉ khi $2s + 2m < -1$, tức là $s < -m - \frac12$. Biến đổi của $\operatorname{pv} \frac1x$ có giá trị tuyệt đối $\pi$ với $\xi \ne 0$, nên điều kiện là $s < -\frac12$, như với $\delta$. Nếu $\operatorname{sgn}$ nằm trong $H^s(\mathbb{R})$, thì $\frac{1}{\pi i} \operatorname{pv} \frac1\xi$ sẽ là một hàm $g$ bình phương khả tích trên $[-1, 1]$. Các hàm thử có giá tránh $0$ chứng tỏ rằng $g(\xi) = \frac{1}{\pi i \xi}$ hầu khắp nơi, và hàm này không bình phương khả tích gần $0$.
:::

::: solution exr:tdis-division
1. Cho $\chi \in C_c^\infty(\mathbb{R})$ với $\chi(0) = 1$, và cho $\varphi \in \mathcal{S}(\mathbb{R})$. Hàm $\rho = \varphi - \varphi(0) \chi$ triệt tiêu tại $0$, nên $\rho = x\theta$ với $\theta(x) = \int_0^1 \rho'(tx) \, dt$. Khi đó $\theta$ trơn, và với $|x| \ge 1$ nó là $\rho(x)/x$, nên $\theta \in \mathcal{S}(\mathbb{R})$. Do đó $T(\rho) = (xT)(\theta) = 0$, và $T(\varphi) = \varphi(0) \, T(\chi)$.
2. Vì $x \operatorname{pv} \frac1x = 1$, phần 1 cho $T = \operatorname{pv} \frac1x + c \, \delta$. Giá trị chính là lẻ và $\delta$ là chẵn, nên chỉ $c = 0$ cho một $T$ lẻ.
3. Gọi $U$ là biến đổi của $\operatorname{sgn}$. Khi đó $2\pi i \xi \, U = 2$, nên $\pi i U$ là một nghiệm của phần 2. Nó lẻ, vì $\operatorname{sgn}$ lẻ. Vậy $\pi i U = \operatorname{pv} \frac1\xi$.
:::

::: solution exr:tdis-chirp
Cho $\varphi \in \mathcal{S}(\mathbb{R})$. Với $z > 0$, @thm:ftr-gaussian và công thức nhân cho
$$ \int e^{-\pi z x^2} \, \hat \varphi(x) \, dx = z^{-1/2} \int e^{-\pi \xi^2 / z} \, \varphi(\xi) \, d\xi . $$
Cả hai vế chỉnh hình khi $\operatorname{Re} z > 0$, bằng cách lấy đạo hàm dưới dấu tích phân. Vậy chúng trùng nhau ở đó, theo định lý đồng nhất (@thm:cif-identity). Cho $z = \varepsilon - i$ với $\varepsilon \to 0$. Cả hai hàm mũ có giá trị tuyệt đối không quá $1$, nên định lý hội tụ bị trội áp dụng được. Vì $1/z \to i$ và $z^{-1/2} \to e^{i\pi/4}$, giới hạn là $\int e^{i\pi x^2} \hat \varphi = e^{i\pi/4} \int e^{-i\pi \xi^2} \varphi$.
:::

::: hint exr:tdis-isomorphism
Lấy một hàm làm trơn chẵn $\rho_{1/j}$ và $f_j(x) = \chi(x/j) \, (T * \rho_{1/j})(x)$ với $\chi$ như trong @lem:tdis-dense. Khi đó $f_j(\varphi) = T\big( \rho_{1/j} * (\chi(\cdot/j) \varphi) \big)$ theo @prop:tdis-convolution-smooth. Định lý giá trị trung bình cho $q_N(\rho_{1/j} * \theta - \theta) \le \frac{C}{j} q_{N+1}(\theta)$. Với phần 2, hai ánh xạ liên tục yếu-sao trùng nhau trên các $f_j$ thì trùng nhau tại $T$.
:::

::: hint exr:tdis-l2-restriction
Nếu cận đúng, $T$ mở rộng thành một phiếm hàm liên tục trên $L^2(\mathbb{R}^n)$, vì $\mathcal{S}(\mathbb{R}^n)$ trù mật. Định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) cho $T(\varphi) = \langle y, \varphi \rangle$, nên hàm cần tìm là $\overline{y}$. Khi đó $|\hat T(\varphi)| \le C \lVert \hat \varphi \rVert_2 = C \lVert \varphi \rVert_2$ theo @thm:plch-schwartz. Biến đổi ngược thỏa mãn cùng cận đó, nên các hằng số nhỏ nhất của $T$ và $\hat T$ bằng nhau. Một phép đẳng cự tuyến tính từ $L^2(\mathbb{R}^n)$ lên chính nó là unita, theo đẳng thức phân cực.
:::

::: hint exr:tdis-comb
Nếu $\varphi \in C_c^\infty(\mathbb{R})$ triệt tiêu tại mọi số nguyên, thì $\varphi = (e^{2\pi i x} - 1) \theta$ với $\theta \in C_c^\infty(\mathbb{R})$, nên $T(\varphi) = 0$. Lấy $\chi \in C_c^\infty(\mathbb{R})$ có giá trong $(-1, 1)$ và $\chi(0) = 1$, và so sánh $\varphi$ với $\sum_k \varphi(k) \chi(\cdot - k)$. Điều này cho $T(\varphi) = T(\chi) \sum_k \varphi(k)$, và @lem:tdis-dense chuyển sang $\mathcal{S}(\mathbb{R})$. Trong phần 2, các quy tắc hoán đổi hai tính chất. Hàm Gauss là biến đổi của chính nó và có tổng dương trên $\mathbb{Z}$, nên $c = 1$.
:::

::: hint exr:tdis-sobolev-embedding
Với phần 1, đặt $h = |x - y|$. Theo bất đẳng thức Cauchy-Schwarz, $|f(x) - f(y)|^2 \le \lVert f \rVert_{H^s}^2 \int |\xi|^{-n - 2\sigma} \min(4, 4\pi^2 h^2 |\xi|^2) \, d\xi$. Tách tích phân tại $|\xi| = \frac1h$; mỗi phần là một hằng số nhân với $h^{2\sigma}$. Với phần 2, $\int_2^\infty \frac{dr}{r \log^2 r}$ hữu hạn còn $\int_2^\infty \frac{dr}{r \log r}$ thì không. Nếu $|T| \le M$, thì $\int \hat T(\xi) e^{-\pi \delta |\xi|^2} \, d\xi = \int T(x) \, \delta^{-n/2} e^{-\pi |x|^2/\delta} \, dx \le M$. Cho $\delta \to 0$ và dùng $\hat T \ge 0$.
:::

::: hint exr:tdis-liouville
Phương trình nói rằng $|\xi|^2 \hat T = 0$. Vậy $\hat T(\varphi) = 0$ với mỗi $\varphi \in C_c^\infty(\mathbb{R}^n)$ có giá tránh $0$, vì $\varphi / |\xi|^2$ là một hàm thử. Theo @prop:lcvx-point-support, một phân bố có giá $\{0\}$ là một tổng hữu hạn $\sum_\alpha c_\alpha \partial^\alpha \delta$. Biến đổi ngược lại bằng @prop:tdis-delta-transform. Một hàm bị chặn là ôn hòa, và một đa thức bị chặn là hằng.
:::

::: hint exr:tdis-schwartz-structure
1. Với $x \ge 0$, viết $(1 + x)^N \varphi^{(j)}(x)$ thành trừ tích phân của đạo hàm của nó trên $[x, \infty)$, và làm tương tự với $x \le 0$.
2. Ánh xạ $\varphi \mapsto \big( (1 + |x|)^N \varphi^{(j)} \big)_{j \le N + 1}$ là một đơn ánh từ $\mathcal{S}(\mathbb{R})$ vào tổng của $N + 2$ bản sao của $L^1(\mathbb{R})$. Trên ảnh của nó, $T$ là một phiếm hàm bị chặn. Mở rộng phiếm hàm này bằng định lý Hahn-Banach (@thm:hahn-complex), và dùng $(L^1)' = L^\infty$ (@thm:refl-l1-dual).
3. Một nguyên hàm của $g_j$ liên tục và có độ tăng đa thức. Lấy nguyên hàm $N + 2 - j$ lần của $g_j$, rồi cộng các kết quả.
:::

::: hint exr:tdis-bochner
Dùng $|e^{-iu} - 1 + iu| \le \frac{u^2}{2}$ khi $|x| \le 1$. Khi đó hàm dưới dấu tích phân không vượt quá $\frac{\xi^2}{2} |f(x)|$ ở đó, và không vượt quá $\frac{|f(x)|}{4\pi^2 x^2}$ khi $|x| > 1$. Định lý hội tụ bị trội cho tính liên tục. Với $f_R = f \, \mathbf{1}_{[-R, R]}$ ta có thể lấy đạo hàm hai lần dưới dấu tích phân, và $\ell$ có bậc không quá $1$ theo $\xi$. Vậy $E_R'' = \hat f_R$. Cho $R \to \infty$ trong $\mathcal{S}'(\mathbb{R})$. Với $f = 1$, $E'' = \delta$, và $E(\xi) = \frac12 |\xi|$ sai khác một đa thức bậc $1$.
:::

::: solution exr:tdis-delta-compute
Theo @eq:tdis-comb-series, giới hạn là $\sum_k b(k) = b(0) = 1$. Phép thử của gói chương trình tìm được các sai số $3.1 \cdot 10^{-3}$, $6.8 \cdot 10^{-4}$, $3.0 \cdot 10^{-5}$ và $4.0 \cdot 10^{-7}$. Phép ghép cặp là $\sum_{|k| \le N} \hat b(k)$, nên sai số là $\sum_{|k| > N} \hat b(k)$. Vì $b \in \mathcal{S}(\mathbb{R})$, $\hat b$ giảm nhanh hơn mọi lũy thừa của $\frac{1}{|k|}$, và phần đuôi này cũng vậy.
:::

::: solution exr:tdis-lean
Đây là $\hat \delta = 1$, phần 1 của @prop:tdis-delta-transform với $a = 0$. Hàm hằng $1$ xuất hiện dưới dạng độ đo mà nó xác định.

```lean
import Mathlib.Analysis.Distribution.TemperedDistribution

open MeasureTheory FourierTransform TemperedDistribution

example : 𝓕 (delta (0 : ℝ)) =
    (volume : Measure ℝ).toTemperedDistribution :=
  fourier_delta_zero
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
