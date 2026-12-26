---
title: "Phép biến đổi Fourier"
source: content/N8-fourier-analysis/08-tempered-distributions/04-tdis-fourier.md
source_hash: "100b56af"
translator: agent
reviewed_by: ""
---

Phép biến đổi là thêm một phép toán được chuyển sang hàm thử. Theo @thm:ftr-schwartz-invariant, ánh xạ $\varphi \mapsto \hat \varphi$ đưa $\mathcal{S}(\mathbb{R}^n)$ vào chính nó và liên tục. Tức là với mỗi $N$ có $C$ và $M$ với
$$ q_N(\hat \varphi) \le C \, q_M(\varphi) \qquad \text{với mọi } \varphi \in \mathcal{S}(\mathbb{R}^n) . $$ {#eq:tdis-hat-bound}

::: definition def:tdis-fourier (Phép biến đổi Fourier trên các phân bố ôn hòa)
Cho $T \in \mathcal{S}'(\mathbb{R}^n)$. Ta gọi **biến đổi Fourier của phân bố ôn hòa** $T$ là phân bố ôn hòa $\hat T$ với
$$ \hat T(\varphi) = T(\hat \varphi) \qquad \text{với mọi } \varphi \in \mathcal{S}(\mathbb{R}^n) . $$ {#eq:tdis-fourier}
:::

::: lean def:tdis-fourier
:::

Theo @eq:tdis-hat-bound, $|\hat T(\varphi)| \le C' q_N(\hat \varphi) \le C C' q_M(\varphi)$, nên $\hat T$ ôn hòa. Định nghĩa mới không được làm thay đổi các biến đổi cũ.

::: proposition prop:tdis-agreement (Sự trùng khớp với các phép biến đổi trên $L^1$ và $L^2$) {lean="none: thư viện này có sự phù hợp trên `L²`, nhưng chưa có trên `L¹`"}
1. Cho $f \in L^1(\mathbb{R}^n)$. Biến đổi của phân bố ôn hòa $f$ là hàm $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$.
2. Cho $f \in L^2(\mathbb{R}^n)$. Biến đổi của phân bố ôn hòa $f$ là hàm $\mathcal{F} f$ của @def:plch-transform-l2.
:::

::: proof
Phần 1 là công thức nhân (@thm:ftr-multiplication): $T_f(\hat \varphi) = \int f \hat \varphi = \int \hat f \varphi$. Với phần 2, lấy $f_k \in \mathcal{S}(\mathbb{R}^n)$ với $f_k \to f$ trong $L^2$ (@prop:ftr-schwartz-dense). Khi đó $\int f_k \hat \varphi = \int \hat f_k \varphi$ theo phần 1. Theo định lý Plancherel, $\hat f_k \to \mathcal{F} f$ trong $L^2$. Theo bất đẳng thức Cauchy-Schwarz, cả hai vế hội tụ, và $\int f \hat \varphi = \int (\mathcal{F} f) \varphi$.
:::

Theo phần 1 của @prop:tdis-examples, phân bố xác định hàm hầu khắp nơi. Vậy ba phép biến đổi trùng nhau ở bất cứ đâu mà hai trong số chúng xác định, và ta viết $\hat f$ cho tất cả. Chương 6 để lại trường hợp $f \in L^p(\mathbb{R}^n)$ với $p > 2$ cho chương này. Một $f$ như vậy là một phân bố ôn hòa, nên $\hat f$ tồn tại. Nó không nhất thiết là một hàm, như $f = 1$ trong $L^\infty$ cho thấy.

## Các quy tắc

::: proposition prop:tdis-rules (Các quy tắc) {lean="none: thư viện này chỉ có quy tắc cho một đạo hàm, chưa có các quy tắc cho phép tịnh tiến và tích chập"}
Cho $T \in \mathcal{S}'(\mathbb{R}^n)$, cho $\beta$ là một đa chỉ số, $h, \eta \in \mathbb{R}^n$ và $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Khi đó

1. $\widehat{\partial^\beta T} = (2\pi i \xi)^\beta \, \hat T$, và $\widehat{x^\beta T} = \big( \frac{i}{2\pi} \big)^{|\beta|} \partial^\beta \hat T$;
2. biến đổi của $T(\cdot - h)$ là $e^{-2\pi i h \cdot \xi} \, \hat T$, và biến đổi của $e^{2\pi i x \cdot \eta} \, T$ là $\hat T(\cdot - \eta)$;
3. $\widehat{T * \varphi} = \hat \varphi \, \hat T$.
:::

::: proof
Phần 1. Theo @prop:ftr-derivative, $\partial_j \hat \varphi$ là biến đổi của $-2\pi i x_j \varphi$. Vậy
$$ \widehat{\partial_j T}(\varphi) = -T(\partial_j \hat \varphi) = T\big( \widehat{2\pi i x_j \varphi} \big) = \hat T(2\pi i \xi_j \, \varphi) = (2\pi i \xi_j \hat T)(\varphi) . $$
Ngoài ra $2\pi i \xi_j \hat \varphi$ là biến đổi của $\partial_j \varphi$, nên $\widehat{x_j T}(\varphi) = T(\xi_j \hat \varphi) = \frac{1}{2\pi i} \hat T(\partial_j \varphi) = -\frac{1}{2\pi i} (\partial_j \hat T)(\varphi)$, và $-\frac{1}{2\pi i} = \frac{i}{2\pi}$. Lặp lại cho mỗi thừa số của $\beta$. Phần 2 suy ra theo cùng cách đó từ các quy tắc của @prop:ftr-rules cho $\varphi$.

Phần 3. Cho $\psi \in \mathcal{S}(\mathbb{R}^n)$. Theo @prop:plch-product, biến đổi của $\hat \varphi \psi$ là $\hat{\hat \varphi} * \hat \psi$, và $\hat{\hat \varphi} = \tilde \varphi$ theo phép nghịch đảo. Vậy phần 2 của @prop:tdis-convolution-smooth cho $\widehat{T * \varphi}(\psi) = T(\tilde \varphi * \hat \psi) = T(\widehat{\hat \varphi \psi}) = \hat T(\hat \varphi \psi) = (\hat \varphi \hat T)(\psi)$.
:::

## Các delta, các sóng và các đa thức

::: proposition prop:tdis-delta-transform (Các delta, các sóng và các đa thức) {lean="none: thư viện này chỉ có biến đổi của delta tại `0`, chưa có biến đổi của các sóng và đa thức"}
Cho $a \in \mathbb{R}^n$ và cho $\beta$ là một đa chỉ số.

1. $\hat \delta_a = e^{-2\pi i a \cdot \xi}$. Nói riêng $\hat \delta = 1$, và $\widehat{\partial^\beta \delta} = (2\pi i \xi)^\beta$.
2. Biến đổi của $e^{2\pi i a \cdot x}$ là $\delta_a$. Nói riêng $\hat 1 = \delta$.
3. Biến đổi của $x^\beta$ là $\big( \frac{i}{2\pi} \big)^{|\beta|} \, \partial^\beta \delta$. Trên $\mathbb{R}$, $\hat x = \frac{i}{2\pi} \delta'$ và $\widehat{x^2} = -\frac{1}{4\pi^2} \, \delta''$.
:::

::: proof
Với phần 1, $\hat \delta_a(\varphi) = \hat \varphi(a) = \int e^{-2\pi i a \cdot x} \varphi(x) \, dx$. Với phần 2, phép nghịch đảo cho $\int e^{2\pi i a \cdot x} \hat \varphi(x) \, dx = \varphi(a)$. Phần còn lại suy ra từ @prop:tdis-rules, áp dụng cho $\delta$ và cho $1$.
:::

Ta kiểm tra dấu trong phần 3 trên hàm Gauss $\varphi(x) = e^{-\pi x^2}$, với $\hat \varphi = \varphi$ và $\varphi''(0) = -2\pi$. Vế trái cho $\int x^2 e^{-\pi x^2} \, dx = \frac{1}{2\pi} = 0.159155$. Vế phải cho $-\frac{1}{4\pi^2} \varphi''(0) = \frac{1}{2\pi}$.

Một chương trình có thể làm những phép kiểm tra như vậy, vì cả hai vế đều là số.

::: algorithm alg:tdis-pairing (Ghép cặp với một hàm thử)
1. đầu vào: một hàm $g$ hoặc không có gì, các điểm $a_i$ với các hệ số $c_i$, một hàm thử $\varphi$, một nửa bề rộng $A$ và một số bước $M$
2. đặt $s = \sum_i c_i \, \varphi(a_i)$
3. nếu có hàm $g$, cộng vào $s$ công thức hình thang với $M$ bước cho $\int_{-A}^{A} g \varphi \, dx$
4. trả về $s$, giá trị của $g + \sum_i c_i \delta_{a_i}$ tại $\varphi$
:::

```go file=examples/N8/tempered/tempered.go region=pairing
for _, d := range deltas {
    s += d.C * phi(d.At)
}
if g == nil {
    return s
}
h := 2 * a / float64(m)
for j := 0; j <= m; j++ {
    w := h
    if j == 0 || j == m {
        w = h / 2
    }
    x := -a + float64(j)*h
    s += complex(w, 0) * g(x) * phi(x)
}
return s
```

Cho $T = 1 + 2 \cos 2\pi x = 1 + e^{2\pi i x} + e^{-2\pi i x}$. Theo phần 2, $\hat T = \delta_0 + \delta_1 + \delta_{-1}$. Với $\varphi(x) = e^{-\pi(x - 1/2)^2}$ ta có $\hat T(\varphi) = 2 e^{-\pi/4} + e^{-9\pi/4} = 0.912728$. Với $A = 6$ và $M = 240$, thuật toán cho $T(\hat \varphi)$, trong đó $\hat \varphi(x) = e^{-\pi i x} e^{-\pi x^2}$, và hai giá trị trùng nhau với sai số không quá $10^{-14}$.

## Hàm dấu và giá trị chính

::: proposition prop:tdis-principal-value (Hàm dấu và giá trị chính) {lean="none: Mathlib has no principal value distribution"}
Trên $\mathbb{R}$,
$$ \widehat{\operatorname{sgn}} = \frac{1}{\pi i} \operatorname{pv} \frac{1}{\xi} , \qquad \widehat{\operatorname{pv} \tfrac1x} = -\pi i \operatorname{sgn}(\xi) . $$ {#eq:tdis-sign}
:::

::: proof
Với $\varepsilon > 0$ đặt $f_\varepsilon(x) = e^{-\varepsilon |x|} \operatorname{sgn}(x)$. Khi đó $f_\varepsilon \to \operatorname{sgn}$ trong $\mathcal{S}'(\mathbb{R})$ khi $\varepsilon \to 0$, theo định lý hội tụ bị trội. Vậy $\hat f_\varepsilon(\varphi) = f_\varepsilon(\hat \varphi) \to \operatorname{sgn}(\hat \varphi) = \widehat{\operatorname{sgn}}(\varphi)$. Vì $f_\varepsilon \in L^1$,
$$ \hat f_\varepsilon(\xi) = \int_0^\infty e^{-\varepsilon x} \big( e^{-2\pi i x \xi} - e^{2\pi i x \xi} \big) \, dx = \frac{1}{\varepsilon + 2\pi i \xi} - \frac{1}{\varepsilon - 2\pi i \xi} = \frac{-4\pi i \xi}{\varepsilon^2 + 4\pi^2 \xi^2} , $$
và đây là một hàm lẻ. Do đó
$$ \hat f_\varepsilon(\varphi) = -4\pi i \int_0^\infty \frac{\xi^2}{\varepsilon^2 + 4\pi^2 \xi^2} \cdot \frac{\varphi(\xi) - \varphi(-\xi)}{\xi} \, d\xi . $$
Thừa số thứ nhất không vượt quá $\frac{1}{4\pi^2}$ và dần tới số này, và thừa số thứ hai khả tích theo chứng minh của @prop:tdis-examples. Vậy giới hạn là $-\frac{i}{\pi} \int_0^\infty \frac{\varphi(\xi) - \varphi(-\xi)}{\xi} \, d\xi$, và $-\frac{i}{\pi} = \frac{1}{\pi i}$.

Với công thức thứ hai, $\hat{\hat \varphi}(x) = \varphi(-x)$, nên công thức thứ nhất tại $\hat \varphi$ cho $\frac{1}{\pi i} \operatorname{pv} \frac{1}{\xi} (\hat \varphi) = \operatorname{sgn}(\hat{\hat \varphi}) = -\operatorname{sgn}(\varphi)$. Nhân với $\pi i$.
:::

Lấy $\varphi(x) = x e^{-\pi x^2}$ với $\hat \varphi(\xi) = -i \xi e^{-\pi \xi^2}$. Khi đó $\operatorname{sgn}(\hat \varphi) = -i \int |\xi| e^{-\pi \xi^2} \, d\xi = -\frac{i}{\pi}$. Vế phải cũng là $\frac{1}{\pi i} \int e^{-\pi x^2} \, dx = -\frac{i}{\pi}$. Công thức cũng khớp với $\operatorname{sgn}' = 2\delta$: theo @prop:tdis-rules và @eq:tdis-products, biến đổi của $\operatorname{sgn}'$ là $2\pi i \xi \cdot \frac{1}{\pi i} \operatorname{pv} \frac1\xi = 2$.

@fig:tdis-sign vẽ hàm dấu và biến đổi của nó.

::: figure fig:tdis-sign {fig=n8-tdis-sign width=0.95}
Trái: hàm dấu (nét liền) và hàm tắt dần $e^{-|x|/2} \operatorname{sgn}(x)$ (nét đứt). Phải: các biến đổi chia cho $-i$. Đường nét liền là $\frac{1}{\pi \xi}$, và đường nét đứt là $\frac{4\pi \xi}{\varepsilon^2 + 4\pi^2 \xi^2}$ với $\varepsilon = \frac12$, một hàm lẻ và bị chặn gần $0$.
:::

Điều này giải thích nhân tử của Chương 6. Với $\varphi \in \mathcal{S}(\mathbb{R})$, các hàm $H_\varepsilon \varphi$ của @prop:plch-principal-value dần tới $H \varphi$ trong $L^2$. Chúng dần tới $\frac1\pi \operatorname{pv} \frac1x * \varphi$ tại mọi điểm. Vậy $H \varphi$ là tích chập này hầu khắp nơi. Phần 3 của @prop:tdis-rules cho biến đổi của nó là $\frac1\pi (-\pi i) \operatorname{sgn}(\xi) \, \hat \varphi = -i \operatorname{sgn}(\xi) \, \hat \varphi$, như trong @def:plch-hilbert.

::: check chk:tdis-fourier
1. Tìm biến đổi của $\delta_1 - \delta_{-1}$ trên $\mathbb{R}$.
2. Tìm biến đổi của $x e^{2\pi i x}$ trên $\mathbb{R}$.
3. Cho $f(x) = 1$ với $x > 0$ và $f(x) = 0$ với $x \le 0$. Viết $f$ theo $1$ và $\operatorname{sgn}$, và tìm $\hat f$.
:::
