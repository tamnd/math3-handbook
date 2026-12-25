---
title: "Biến đổi Hilbert"
source: content/N8-fourier-analysis/06-plancherel/06-plch-hilbert.md
source_hash: "0dc55212"
translator: agent
reviewed_by: ""
---

Trên đường tròn, hàm liên hợp của $f$ nhân hệ số $\hat f(n)$ với $-i \operatorname{sgn}(n)$, nên hàm liên hợp của $\cos n\theta$ là $\sin n\theta$. Định lý Plancherel cho cùng phép toán đó trên đường thẳng.

::: definition def:plch-hilbert (Biến đổi Hilbert)
Với $f \in L^2(\mathbb{R})$, **biến đổi Hilbert** của $f$ là
$$ H f = \mathcal{F}^{-1} \big( m \, \mathcal{F} f \big) , \qquad m(\xi) = -i \operatorname{sgn}(\xi) . $$
:::

::: lean def:plch-hilbert
:::

::: theorem thm:plch-hilbert-unitary (Biến đổi Hilbert trên $L^2$) {lean="none: Mathlib has no Hilbert transform"}
Biến đổi Hilbert là một toán tử unita của $L^2(\mathbb{R})$, với $H^2 = -I$ và $\langle H f, g \rangle = -\langle f, H g \rangle$. Nếu $f$ thực, thì $H f$ thực.
:::

::: proof
Phép nhân với $m$ tuyến tính trên $L^2(\mathbb{R})$ và giữ nguyên chuẩn, vì $|m| = 1$ hầu khắp nơi. Vì $m^2 = -1$ hầu khắp nơi, nó là nghịch đảo của chính nó sai khác dấu, nên nó toàn ánh. Vậy $H$ là hợp thành của ba toán tử unita, và $H^2 = \mathcal{F}^{-1} m^2 \mathcal{F} = -I$. Theo định lý Plancherel và $\overline{m} = -m$,
$$ \langle H f, g \rangle = \int \overline{m \, \mathcal{F} f} \, \mathcal{F} g = -\int \overline{\mathcal{F} f} \, m \, \mathcal{F} g = -\langle f, H g \rangle . $$
Cho $f$ thực và $u = H f$. Theo quy tắc lấy liên hợp @eq:plch-rules, $\mathcal{F} f(-\xi) = \overline{\mathcal{F} f(\xi)}$, và $m(-\xi) = \overline{m(\xi)}$. Do đó $\mathcal{F} \overline{u}(\xi) = \overline{m(-\xi) \mathcal{F} f(-\xi)} = m(\xi) \mathcal{F} f(\xi) = \mathcal{F} u(\xi)$, nên $\overline{u} = u$.
:::

Chẳng hạn, cho $P(x) = \frac{1}{\pi (1 + x^2)}$. Theo phần 4 của @ex:ftr-four, $\hat P(\xi) = e^{-2\pi |\xi|}$. Hàm $m \hat P$ khả tích, và
$$ H P(x) = -i \int_0^\infty e^{-2\pi \xi (1 - i x)} \, d\xi + i \int_0^\infty e^{-2\pi \xi (1 + i x)} \, d\xi = \frac{-i}{2\pi} \Big( \frac{1}{1 - ix} - \frac{1}{1 + ix} \Big) = \frac{x}{\pi (1 + x^2)} . $$
Ở đây $P + i H P = \frac{i}{\pi (x + i)}$, một hàm chỉnh hình trong nửa mặt phẳng trên.

## Giá trị chính

Các phép cắt nhân $\frac{1}{\pi y}$ cho một công thức cho $H f$ theo biến $x$.

::: proposition prop:plch-principal-value (Biến đổi Hilbert như một giá trị chính) {lean="none: Mathlib has no Hilbert transform and no principal value integrals"}
Với $f \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$ và $0 < \varepsilon < 1$, đặt
$$ H_\varepsilon f(x) = \frac{1}{\pi} \int_{\varepsilon < |y| < 1/\varepsilon} \frac{f(x - y)}{y} \, dy . $$
Khi đó $\lVert H_\varepsilon f - H f \rVert_2 \to 0$ khi $\varepsilon \to 0$. Nếu $f$ hơn nữa khả vi liên tục với giá compact, thì giới hạn $\lim_{\varepsilon \to 0} H_\varepsilon f(x)$ tồn tại với mọi $x$, và nó bằng $H f(x)$ với hầu hết mọi $x$.
:::

::: proof
Cho $k(y) = \frac{1}{\pi y}$ với $\varepsilon < |y| < \frac{1}{\varepsilon}$ và $k(y) = 0$ trong các trường hợp khác. Khi đó $k \in L^1$, và $H_\varepsilon f = k * f$ nằm trong $L^1 \cap L^2$ theo bất đẳng thức Young (@prop:lsp-young-convolution). Biến đổi của nó là $\hat k \hat f$ theo định lý tích chập (@thm:ftr-convolution), nên $\mathcal{F}(H_\varepsilon f) = \hat k \, \mathcal{F} f$ theo phần 2 của @thm:plch-plancherel. Vì $k$ lẻ,
$$ \hat k(\xi) = -\frac{2i}{\pi} \int_\varepsilon^{1/\varepsilon} \frac{\sin 2\pi y \xi}{y} \, dy = -\frac{2i}{\pi} \operatorname{sgn}(\xi) \int_{2\pi |\xi| \varepsilon}^{2\pi |\xi| / \varepsilon} \frac{\sin t}{t} \, dt . $$
Với $1 \le a < b$, tích phân từng phần cho $\big| \int_a^b \frac{\sin t}{t} dt \big| \le \frac1a + \frac1b + \big( \frac1a - \frac1b \big) \le 2$. Trên $[0, 1]$ hàm dưới dấu tích phân không quá $1$. Vậy tích phân trên một khoảng bất kỳ trong $(0, \infty)$ không quá $3$, và $|\hat k| \le \frac{6}{\pi} < 2$. Với $\xi \ne 0$, $\hat k(\xi) \to m(\xi)$ theo tích phân Dirichlet (@prop:res-dirichlet-integral). Theo định lý Plancherel,
$$ \lVert H_\varepsilon f - H f \rVert_2^2 = \int |\hat k(\xi) - m(\xi)|^2 \, |\mathcal{F} f(\xi)|^2 \, d\xi , $$
và nó dần tới $0$ theo sự hội tụ bị trội, với cận $9 |\mathcal{F} f|^2$.

Bây giờ cho $f$ khả vi liên tục với giá compact. Vì $\frac{1}{y}$ lẻ,
$$ \pi H_\varepsilon f(x) = \int_{\varepsilon < |y| < 1} \frac{f(x - y) - f(x)}{y} \, dy + \int_{1 \le |y| < 1/\varepsilon} \frac{f(x - y)}{y} \, dy . $$
Hàm dưới dấu tích phân thứ nhất bị chặn bởi $\sup |f'|$, và tích phân thứ hai không đổi khi $\frac{1}{\varepsilon}$ đủ lớn. Vậy $H_\varepsilon f(x)$ hội tụ với mọi $x$. Một dãy con hội tụ tới $H f$ hầu khắp nơi, theo @prop:lsp-modes và @prop:lsp-riesz-subsequence, nên hai giới hạn trùng nhau hầu khắp nơi.
:::

Vậy $H f$ là tích chập của $f$ với $\frac{1}{\pi x}$, lấy như một [[cauchy-principal-value|giá trị chính]] tại $0$ và ở vô cực, như trong @def:res-principal-value. Với hàm hộp $\mathbf{1}_{[-1, 1]}$ và $x \ne \pm 1$, tập các $y$ với $x - 1 \le y \le x + 1$ và $\varepsilon < |y| < \frac{1}{\varepsilon}$ là một hoặc hai khoảng, và các tích phân của $\frac1y$ trên chúng cho
$$ H \mathbf{1}_{[-1, 1]}(x) = \frac{1}{\pi} \ln \Big| \frac{x + 1}{x - 1} \Big| . $$ {#eq:plch-hilbert-box}
Theo phần đầu của @prop:plch-principal-value điều này đúng hầu khắp nơi. @fig:plch-hilbert cho thấy các đỉnh lôgarit tại các bước nhảy.

::: figure fig:plch-hilbert {fig=n8-plch-hilbert width=0.85}
Hàm hộp $\mathbf{1}_{[-1, 1]}$ (nét đứt) và biến đổi Hilbert $\frac{1}{\pi} \ln \big| \frac{x + 1}{x - 1} \big|$ của nó. Biến đổi này lẻ, với các đỉnh lôgarit tại $\pm 1$. Nó nhận giá trị $\frac{\ln 3}{\pi} = 0.3497$ tại $2$ và tại $\frac12$, và nó giảm như $\frac{2}{\pi x}$. Tích phân của bình phương của nó là $2$, như với hàm hộp.
:::

Ví dụ cho thấy điều gì hỏng bên ngoài $L^2$. Hàm hộp bị chặn và khả tích, nhưng biến đổi Hilbert của nó không bị chặn gần $\pm 1$, và cũng không khả tích, vì nó cư xử như $\frac{2}{\pi |x|}$ ở vô cực. Với $1 < p < \infty$ không có chỗ hỏng nào như vậy. M. Riesz chứng minh năm 1928 rằng có một hằng số $C_p$ với $\lVert H f \rVert_p \le C_p \lVert f \rVert_p$ cho $f \in L^2 \cap L^p$, nên $H$ mở rộng thành một toán tử bị chặn của $L^p$. Điều tương tự đúng cho hàm liên hợp trên đường tròn [@riesz1928]. Ta phát biểu điều này mà không chứng minh.

## Tính biến đổi Hilbert

Trên $N$ mẫu của một chu kỳ, biến đổi Fourier rời rạc đóng vai trò của $\mathcal{F}$, và nhân tử trở thành $-i \operatorname{sgn}(k)$ cho các tần số $|k| < \frac{N}{2}$.

::: algorithm alg:plch-hilbert (Biến đổi Hilbert bằng biến đổi rời rạc)
1. đầu vào: các mẫu $f_j = f(x_j)$ tại $x_j = -\frac{L}{2} + \frac{jL}{N}$, $j = 0, \dots, N - 1$, với $N$ là một lũy thừa của $2$
2. tính biến đổi rời rạc $c_k = \sum_j f_j e^{-2\pi i jk/N}$ bằng biến đổi Fourier nhanh
3. đặt $c_0 = c_{N/2} = 0$; nhân $c_k$ với $-i$ cho $0 < k < \frac{N}{2}$ và với $i$ cho $\frac{N}{2} < k < N$
4. trả về các phần thực của $\frac{1}{N} \sum_k c_k e^{2\pi i jk/N}$
:::

```go file=examples/N8/plancherel/plancherel.go region=hilbert
c := make([]complex128, n)
for j := range f {
    c[j] = complex(f[j], 0)
}
FFT(c, false)
c[0], c[n/2] = 0, 0
for k := 1; k < n/2; k++ {
    c[k] *= -1i
    c[n-k] *= 1i
}
FFT(c, true)
for j := range out {
    out[j] = real(c[j]) / float64(n)
}
```

Để thử, lấy $f = \big( \frac{x}{1 + x^2} \big)' = \frac{1 - x^2}{(1 + x^2)^2}$. Toán tử $H$ giao hoán với $\frac{d}{dx}$, vì cả hai tác động bằng các nhân tử, và $H \frac{x}{1 + x^2} = \pi H^2 P = -\pi P$. Vậy $H f = \big( \frac{-1}{1 + x^2} \big)' = \frac{2x}{(1 + x^2)^2}$. Với $L = 400$ và $N = 16384$ thuật toán trả về $H f$ với sai số lớn nhất $6.5 \cdot 10^{-6}$. Trên các mẫu của $\cos 3\theta$ trên một chu kỳ nó trả về $\sin 3\theta$ với sai số không quá $5 \cdot 10^{-15}$.

::: check chk:plch-hilbert
1. $H$ áp dụng cho $H f$ cho gì, và $\lVert H f \rVert_2$ bằng gì?
2. Cho $f \in L^2(\mathbb{R})$ chẵn. Vì sao $H f$ lẻ?
3. Vì sao hàm hộp chứng tỏ rằng $H$ không đưa $L^\infty(\mathbb{R})$ vào chính nó?
:::
