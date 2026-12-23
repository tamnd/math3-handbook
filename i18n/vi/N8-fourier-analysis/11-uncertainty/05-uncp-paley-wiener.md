---
title: "Định lý Paley-Wiener"
source: content/N8-fourier-analysis/11-uncertainty/05-uncp-paley-wiener.md
source_hash: "e94e6e3b"
translator: agent
reviewed_by: ""
---

Theo @prop:uncp-compact-support giá compact ở một bên cho một hàm nguyên ở bên kia, với một cận cho độ tăng của nó. Paley và Wiener chứng minh phần đảo cho $L^2(\mathbb{R})$: độ tăng của hàm nguyên xác định giá.

::: definition def:uncp-exponential-type (Kiểu mũ)
Cho $\tau \ge 0$. Một **hàm nguyên kiểu mũ** $\tau$ là một hàm nguyên $F$ sao cho với mọi $\varepsilon > 0$ có một hằng số $K_\varepsilon$ với
$$ |F(z)| \le K_\varepsilon \, e^{(\tau + \varepsilon)|z|} \qquad (z \in \mathbb{C}) . $$ {#eq:uncp-type}
:::

::: lean def:uncp-exponential-type
:::

Vậy kiểu $\tau$ có nghĩa là kiểu nhiều nhất là $\tau$. Các hàm $e^{i\tau z}$, $\sin \tau z$ và $\cos \tau z$ có kiểu $\tau$, các đa thức có kiểu $0$, và $e^{z^2}$ không có kiểu nào.

::: theorem thm:uncp-paley-wiener (Định lý Paley-Wiener) {lean="none: Mathlib has no Paley-Wiener theorem"}
Cho $f \in L^2(\mathbb{R})$ và $M \ge 0$. Các điều sau tương đương.

1. $\hat f(\xi) = 0$ với hầu hết mọi $\xi$ có $|\xi| > M$.
2. Có một hàm nguyên $F$ kiểu mũ $2\pi M$ với $f(x) = F(x)$ với hầu hết mọi $x \in \mathbb{R}$.

Khi đó $|F(x + iy)| \le \sqrt{2M} \, \lVert f \rVert \, e^{2\pi M |y|}$ với mọi $x, y$ thực.
:::

Đây là **định lý Paley-Wiener**. Theo cách nói của Mục 7.6 (@def:psum-band-limited), các hàm có băng tần giới hạn trong $[-M, M]$, $M > 0$, là các hàm bình phương khả tích trên đường thẳng mở rộng được thành hàm kiểu $2\pi M$. Cận ở cuối mạnh hơn @eq:uncp-type: nó không có $\varepsilon$, và nó có $|y|$ thay cho $|z|$.

::: proof
Từ 1 đến 2 ta viết $F$ như một tích phân. Từ 2 đến 1 ta tính $\hat f$ bằng các tích phân dọc theo trục ảo, nơi $e^{-2\pi i x \xi}$ giảm.

Từ 1 đến 2. Hàm $\hat f$ nằm trong $L^2(\mathbb{R})$ và bằng $0$ ngoài $[-M, M]$, nên nó khả tích. Theo @eq:psum-band-inverse, $f$ trùng hầu khắp nơi với
$$ F(z) = \int_{-M}^{M} \hat f(\xi) \, e^{2\pi i z \xi} \, d\xi . $$ {#eq:uncp-pw-integral}
Theo @prop:uncp-compact-support, áp dụng cho $\hat f(-\xi)$, $F$ là hàm nguyên. Bất đẳng thức Cauchy-Schwarz cho cận $|F(x + iy)| \le e^{2\pi M |y|} \int_{-M}^M |\hat f| \le \sqrt{2M} \, \lVert f \rVert \, e^{2\pi M |y|}$, nên $F$ có kiểu $2\pi M$.

Từ 2 đến 1. Cho $\alpha > 2\pi M$, và cho $|F(z)| \le K e^{\alpha |z|}$. Ta chứng tỏ rằng $\hat f(\xi) = 0$ với hầu hết mọi $\xi > \frac{\alpha}{2\pi}$. Với $w \in \mathbb{C}$ định nghĩa
$$ \Phi(w) = \int_0^\infty F(x) \, e^{-wx} \, dx \ \ (\operatorname{Re} w > 0) , \qquad \Psi(w) = -i \int_0^\infty F(-is) \, e^{iws} \, ds \ \ (\operatorname{Im} w > \alpha) . $$ {#eq:uncp-pw-rays}
Tích phân thứ nhất hội tụ vì $F \in L^2(\mathbb{R})$, và tích phân thứ hai hội tụ vì $|F(-is) e^{iws}| \le K e^{(\alpha - \operatorname{Im} w) s}$. Cả hai hàm chỉnh hình: các tích phân trên $[0, n]$ chỉnh hình (@prop:cif-integral-holomorphic) và hội tụ đều địa phương (@thm:cif-weierstrass).

Cho $\operatorname{Re} w \ge \beta$ và $\operatorname{Im} w \ge \beta$ với $\beta > \alpha$. Tích phân của $F(z) e^{-wz}$ quanh phần tư hình tròn có các đỉnh $0$, $R$ và $-iR$ bằng $0$, theo định lý Cauchy. Trên cung của nó $z = R e^{-i\varphi}$, $0 \le \varphi \le \frac\pi2$, và
$$ \operatorname{Re}(wz) = R ( \operatorname{Re} w \cos\varphi + \operatorname{Im} w \sin\varphi ) \ge \beta R . $$
Vậy cung đóng góp nhiều nhất là $\frac{\pi R}{2} K e^{(\alpha - \beta) R} \to 0$. Hai bán kính cho $\Phi(w) = \Psi(w)$. Theo định lý đồng nhất, $\Phi = \Psi$ với $\operatorname{Re} w > 0$ và $\operatorname{Im} w > \alpha$. Theo cùng cách ấy, phần tư hình tròn có các đỉnh $0$, $-R$ và $-iR$ cho $\int_{-\infty}^0 F(x) \, e^{-wx} \, dx = -\Psi(w)$ với $\operatorname{Re} w < 0$ và $\operatorname{Im} w > \alpha$.

Cho $t > \alpha$ và $\varepsilon > 0$, và lấy $w = \varepsilon + it$ và $w = -\varepsilon + it$. Khi đó
$$ \int_{\mathbb{R}} f(x) \, e^{-\varepsilon |x|} e^{-itx} \, dx = \Psi(\varepsilon + it) - \Psi(-\varepsilon + it) = 2 \int_0^\infty F(-is) \, e^{-ts} \sin(\varepsilon s) \, ds . $$ {#eq:uncp-pw-jump}
Vì $|\sin \varepsilon s| \le \varepsilon s$, vế phải nhiều nhất là $2 \varepsilon K \int_0^\infty s \, e^{-(t - \alpha)s} \, ds = \frac{2 \varepsilon K}{(t - \alpha)^2}$. Vậy với $f_\varepsilon(x) = f(x) e^{-\varepsilon|x|}$ ta có $\hat f_\varepsilon(\xi) \to 0$ khi $\varepsilon \to 0$, với mỗi $\xi > \frac{\alpha}{2\pi}$. Mặt khác $f_\varepsilon \to f$ trong $L^2(\mathbb{R})$ theo sự hội tụ bị trội, nên $\hat f_\varepsilon \to \hat f$ trong $L^2(\mathbb{R})$. Sự hội tụ trong $L^2$ kéo theo sự hội tụ theo độ đo (@prop:lsp-modes), nên một dãy của chúng hội tụ hầu khắp nơi (@prop:lsp-riesz-subsequence), nên $\hat f = 0$ hầu khắp nơi trên $(\frac{\alpha}{2\pi}, \infty)$.

Do $\alpha > 2\pi M$ là tùy ý, $\hat f = 0$ hầu khắp nơi trên $(M, \infty)$. Cùng lập luận ấy cho $F(-z)$ xử lý $(-\infty, -M)$.
:::

Theo phép nghịch đảo định lý cũng đúng khi hai bên đổi chỗ cho nhau: $f \in L^2(\mathbb{R})$ bằng $0$ hầu khắp nơi ngoài $[-R, R]$ khi và chỉ khi $\hat f$ mở rộng được thành một hàm nguyên kiểu mũ $2\pi R$. Đây là phần đảo của @prop:uncp-compact-support cho $L^2(\mathbb{R})$.

::: example ex:uncp-sinc (Độ tăng của một hàm có băng tần giới hạn)
Hàm $f(x) = \frac{\sin \pi x}{\pi x}$ có biến đổi $\mathbf{1}_{[-1/2, 1/2]}$, nên $M = \frac12$ và kiểu là $\pi$. Trên trục ảo $F(iy) = \frac{\sinh \pi y}{\pi y}$, và
$$ \ln F(iy) = \pi y - \ln(2\pi y) + \ln(1 - e^{-2\pi y}) \qquad (y > 0) . $$
Hệ số góc dần đến $\pi = 2\pi M$. Hàm $\frac{\sin 2\pi x}{2\pi x}$ có $M = 1$ và hệ số góc $2\pi$ (@fig:uncp-paley-wiener).
:::

::: figure fig:uncp-paley-wiener {fig=n8-uncp-paley-wiener width=0.95}
Bên trái: $\frac{\sin \pi x}{\pi x}$ và $\frac{\sin 2\pi x}{2\pi x}$ (nét đứt), với các tần số cao nhất $M = \frac12$ và $M = 1$. Bên phải: $\ln F(iy)$ cho cả hai, với các đường chấm chấm có hệ số góc $2\pi M$ đi qua $0$. Tại $y = 2$ các giá trị là $3.752$ và $9.342$, nhỏ hơn $2\pi$ và $4\pi$.
:::

Có một dạng cho các phân bố, của Schwartz. Cho $R \ge 0$. Một phân bố ôn hòa $T$ trên $\mathbb{R}$ có giá (@sec:lcvx-distributions) nằm trong $[-R, R]$ khi và chỉ khi $\hat T$ mở rộng được thành một hàm nguyên $F$ với $|F(z)| \le K (1 + |z|)^N e^{2\pi R |\operatorname{Im} z|}$ với $K$ và $N$ nào đó. Ta không chứng minh nó; xem [@hormander1983, Theorem 7.3.1].

::: check chk:uncp-paley-wiener
1. Tìm kiểu nhỏ nhất của $\cos^2 \pi z$.
2. Cho $f(x) = e^{-\pi x^2}$. Vì sao nó không có giới hạn băng tần?
3. Hàm $\cos 2\pi x$ mở rộng được thành một hàm nguyên kiểu $2\pi$. Vì sao @thm:uncp-paley-wiener không áp dụng được cho nó?
:::
