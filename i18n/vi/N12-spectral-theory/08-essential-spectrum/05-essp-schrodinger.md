---
title: "Các toán tử Schrödinger với thế giảm dần"
source: content/N12-spectral-theory/08-essential-spectrum/05-essp-schrodinger.md
source_hash: "adc2188a"
translator: agent
reviewed_by: ""
---

Ta viết $V \in L^2(\mathbb{R}^n) + L^\infty_\varepsilon(\mathbb{R}^n)$ nếu với mọi $\varepsilon > 0$ có một cách tách $V = V_1 + V_2$ với $V_1 \in L^2(\mathbb{R}^n)$ và $\lVert V_2 \rVert_\infty \le \varepsilon$. Một hàm bị chặn $V$ với $V(x) \to 0$ khi $|x| \to \infty$ thuộc loại này: lấy $V_1 = V \chi_{|x| < R}$ với $R$ lớn. Cho $\hat g_\gamma(\xi) = (4\pi^2 |\xi|^2 + \gamma^2)^{-1}$ với $\gamma > 0$. Với $n \le 3$, hàm này thuộc $L^2(\mathbb{R}^n)$, và phép đổi biến $\xi = \gamma \eta$ cho $\lVert \hat g_\gamma \rVert_2 = \gamma^{n/2 - 2} \lVert \hat g_1 \rVert_2$.

::: lemma lem:essp-local-compact (Các thế giảm dần là compact tương đối)
Cho $n \le 3$ và $V \in L^2(\mathbb{R}^n) + L^\infty_\varepsilon(\mathbb{R}^n)$. Khi đó $D(H_0) \subset D(M_V)$, cận tương đối của $M_V$ đối với $H_0$ là $0$, và $M_V$ compact tương đối đối với $H_0$.
:::

::: proof
*Bước 1: giải thức làm trơn.* Cho $f \in L^2$ và $u = (H_0 + \gamma^2)^{-1} f$, nên $\hat u = \hat g_\gamma \hat f$. Theo bất đẳng thức Cauchy-Schwarz và định lý Plancherel, $\lVert \hat u \rVert_1 \le \lVert \hat g_\gamma \rVert_2 \lVert f \rVert$. Theo @thm:plch-plancherel, $u$ là biến đổi ngược của $\hat u$, và $\mathcal{F}^{-1} g(x) = (\mathcal{F} g)(-x)$. Vì $\hat u \in L^1 \cap L^2$, phần 2 của @thm:plch-plancherel cho $u(x) = \int \hat u(\xi) e^{2\pi i x \xi} \, d\xi$ với hầu khắp $x$. Vậy $u$ có một phiên bản liên tục với $\lVert u \rVert_\infty \le \lVert \hat g_\gamma \rVert_2 \lVert f \rVert$, và với $h \in \mathbb{R}^n$
$$ \sup_x |u(x + h) - u(x)| \le \int |e^{2\pi i h \xi} - 1| \, \hat g_\gamma |\hat f| \, d\xi \le \omega(h) \lVert f \rVert , \qquad \omega(h) = \lVert (e^{2\pi i h \xi} - 1) \hat g_\gamma \rVert_2 . $$ {#eq:essp-smoothing}
Theo định lý hội tụ bị trội, $\omega(h) \to 0$ khi $h \to 0$.

*Bước 2: cận tương đối.* Lấy $\varepsilon = 1$ trong cách tách. Với $u \in D(H_0)$, Bước 1 cho $\lVert V u \rVert \le \lVert V_1 \rVert_2 \lVert u \rVert_\infty + \lVert u \rVert \le \lVert V_1 \rVert_2 \gamma^{n/2 - 2} \lVert \hat g_1 \rVert_2 (\lVert H_0 u \rVert + \gamma^2 \lVert u \rVert) + \lVert u \rVert$. Vậy $D(H_0) \subset D(M_V)$, và hệ số của $\lVert H_0 u \rVert$ dần tới $0$ khi $\gamma \to \infty$, vì $n/2 - 2 < 0$.

*Bước 3: $V \in L^2$.* Cho $\gamma = 1$ và $\mathcal{F} = \{ V u : u = (H_0 + 1)^{-1} f, \ \lVert f \rVert \le 1 \}$. Ta kiểm tra ba điều kiện của @thm:lsp-kolmogorov-riesz với $p = 2$. Theo Bước 1, $\lVert V u \rVert \le \lVert V \rVert_2 \lVert \hat g_1 \rVert_2$, và $\int_{|x| > R} |V u|^2 \le \lVert \hat g_1 \rVert_2^2 \int_{|x| > R} |V|^2 \to 0$ đều theo $f$. Với $\tau_h w(x) = w(x + h)$,
$$ \tau_h (V u) - V u = (\tau_h V)(\tau_h u - u) + (\tau_h V - V) u , \qquad \lVert \tau_h (V u) - V u \rVert \le \lVert V \rVert_2 \, \omega(h) + \lVert \tau_h V - V \rVert_2 \lVert \hat g_1 \rVert_2 . $$
Theo định lý Plancherel, $\lVert \tau_h V - V \rVert_2 = \lVert (e^{2\pi i h \xi} - 1) \hat V \rVert_2$, đại lượng này dần tới $0$ theo định lý hội tụ bị trội. Vậy $\mathcal{F}$ hoàn toàn bị chặn, và $V (H_0 + 1)^{-1}$ compact.

*Bước 4: trường hợp tổng quát.* Cho $\varepsilon > 0$ và $V = V_1 + V_2$ như ở trên. Theo Bước 3, ảnh của quả cầu đơn vị qua $V_1 (H_0 + 1)^{-1}$ được phủ bởi hữu hạn quả cầu bán kính $\varepsilon$. Vì $\lVert V_2 (H_0 + 1)^{-1} \rVert \le \varepsilon$, các quả cầu có cùng tâm và bán kính $2\varepsilon$ phủ ảnh qua $V (H_0 + 1)^{-1}$. Vậy $V (H_0 + 1)^{-1}$ compact, và $V (H_0 - i)^{-1} = V (H_0 + 1)^{-1} \cdot (H_0 + 1)(H_0 - i)^{-1}$ cũng vậy.
:::

::: theorem thm:essp-schrodinger (Phổ cốt yếu của các thế giảm dần)
Cho $n \le 3$ và cho $V \in L^2(\mathbb{R}^n) + L^\infty_\varepsilon(\mathbb{R}^n)$ là hàm thực. Khi đó $H = -\Delta + V$ tự liên hợp trên $H^2(\mathbb{R}^n)$ và bị chặn dưới, và $\sigma_{ess}(H) = [0, \infty)$. Phổ của $H$ trong $(-\infty, 0)$ gồm các trị riêng có bội hữu hạn, và chúng chỉ có thể tụ lại tại $0$.
:::

::: proof
Theo bổ đề, $M_V$ đối xứng với cận tương đối $0$, nên $H$ tự liên hợp trên $D(H_0) = H^2(\mathbb{R}^n)$ và bị chặn dưới theo @thm:krel-kato-rellich. Với $n = 3$, đây là @thm:krel-kato. Theo bổ đề và phần 2 của @thm:essp-weyl, $\sigma_{ess}(H) = \sigma_{ess}(H_0) = [0, \infty)$ (@ex:essp-parts). Vậy mọi điểm của $\sigma(H) \cap (-\infty, 0)$ thuộc $\sigma_d(H)$. Theo phần 3 của @prop:essp-characterization, một điểm giới hạn của các trị riêng này nằm trong $[0, \infty)$, và nó nằm trong $(-\infty, 0]$ vì là giới hạn của các số âm. Vì $H$ bị chặn dưới, mỗi khoảng $(-\infty, -\delta]$ với $\delta > 0$ chỉ chứa hữu hạn trị riêng này.
:::

Các giếng sech² của @sec:essp-opening bị chặn và thuộc $L^2(\mathbb{R})$, nên phổ của chúng là $[0, \infty)$ cùng với các trị riêng âm có bội hữu hạn, chỉ có thể tụ lại tại $0$. Với $-n(n + 1) \operatorname{sech}^2 x$ có đúng $n$ trị riêng như thế (@exr:essp-sech-family).

::: example ex:essp-hydrogen (Nguyên tử hiđrô)
Cho $V(x) = -1/|x|$ trong $\mathbb{R}^3$. Với $R > 0$, cho $V_1 = V \chi_{|x| < R}$ và $V_2 = V \chi_{|x| \ge R}$. Khi đó $\lVert V_1 \rVert_2^2 = 4\pi R$ theo tọa độ cực và $\lVert V_2 \rVert_\infty = 1/R$. Vậy $V \in L^2 + L^\infty_\varepsilon$, và $\sigma_{ess}(-\Delta - 1/|x|) = [0, \infty)$. Chương 10 tìm ra các trị riêng âm $-\frac{1}{4k^2}$ với $k \ge 1$, có bội $k^2$. Chúng tụ lại tại $0$, như định lý cho phép (@fig:essp-coulomb).
:::

::: figure fig:essp-coulomb {fig=n12-essp-coulomb width=0.95}
(a) Thế $-1/r$ theo $r = |x|$, với các mức $-\frac{1}{4k^2}$ với $k = 1, \ldots, 8$, dồn lại ngay dưới $0$. (b) Cũng các mức đó, vẽ thành các chấm trên trục năng lượng, bên cạnh phổ cốt yếu $[0, \infty)$, nét đậm. Bội $k^2$ tăng khi các mức tiến gần $0$.
:::

Với một nguyên tử có $N$ electron và điện tích hạt nhân $Z$, toán tử là $H = \sum_j (-\Delta_j - Z/|x_j|) + \sum_{i < j} 1/|x_i - x_j|$ trong $L^2(\mathbb{R}^{3N})$. Các thế này không giảm theo mọi hướng của $\mathbb{R}^{3N}$: số hạng $Z/|x_1|$ vẫn lớn khi chỉ có các electron khác đi ra xa. Định lý của Hunziker, van Winter và Zhislin phát biểu rằng $\sigma_{ess}(H) = [\Sigma, \infty)$, trong đó $\Sigma$ là năng lượng thấp nhất của ion có $N - 1$ electron. Quyển C14 trình bày định lý này.

::: check chk:essp-schrodinger
1. $V(x) = (1 + |x|)^{-1/4}$ có thuộc $L^2(\mathbb{R}^3) + L^\infty_\varepsilon(\mathbb{R}^3)$ không? Nó có thuộc $L^2(\mathbb{R}^3)$ không?
2. Cho $V = c \chi_{[-1, 1]}$ trên $\mathbb{R}$ với $c > 0$. Vì sao $\sigma(H) = [0, \infty)$?
:::
