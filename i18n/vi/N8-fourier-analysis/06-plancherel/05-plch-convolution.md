---
title: "Tích, tích chập và hàm tự tương quan"
source: content/N8-fourier-analysis/06-plancherel/05-plch-convolution.md
source_hash: "47016d1b"
translator: agent
reviewed_by: ""
---

Với các hàm khả tích, phép biến đổi biến tích chập thành tích. Trên $L^2$ các vai trò đảo lại: tích của hai hàm thuộc $L^2$ khả tích, và biến đổi của nó là tích chập của hai biến đổi.

Các quy tắc của @prop:ftr-rules cho phép tịnh tiến, phép điều biến và phép lấy liên hợp đúng trên $L^2(\mathbb{R}^n)$. Với $f \in L^2$ và $h, \eta \in \mathbb{R}^n$,
$$ \mathcal{F}\big(f(\cdot - h)\big)(\xi) = e^{-2\pi i h \cdot \xi} \mathcal{F} f(\xi) , \quad \mathcal{F}\big(e^{2\pi i x \cdot \eta} f\big)(\xi) = \mathcal{F} f(\xi - \eta) , \quad \mathcal{F} \overline{f}(\xi) = \overline{\mathcal{F} f(-\xi)} , $$ {#eq:plch-rules}
hầu khắp nơi. Thật vậy, theo phần 2 của @thm:plch-plancherel chúng đúng trên $L^1 \cap L^2$, tập này chứa tập trù mật $\mathcal{S}(\mathbb{R}^n)$. Mỗi vế là một hàm liên tục của $f$ với giá trị trong $L^2$, theo phần 1. Vậy mỗi quy tắc mở rộng được lên $L^2$.

::: proposition prop:plch-product (Biến đổi của một tích) {lean="none: Mathlib has no transform of a product of two L2 functions as a convolution"}
Cho $f, g \in L^2(\mathbb{R}^n)$. Khi đó $f g \in L^1(\mathbb{R}^n)$, tích phân
$$ (\mathcal{F} f * \mathcal{F} g)(\xi) = \int \mathcal{F} f(\zeta) \, \mathcal{F} g(\xi - \zeta) \, d\zeta $$
hội tụ tuyệt đối với mọi $\xi$, và $\widehat{f g}(\xi) = (\mathcal{F} f * \mathcal{F} g)(\xi)$ với mọi $\xi$.
:::

::: proof
Cả hai khẳng định về tính khả tích suy ra từ bất đẳng thức Cauchy-Schwarz. Cố định $\xi$, và cho $u = \overline{f}$ và $v(x) = g(x) e^{-2\pi i x \cdot \xi}$. Khi đó $\widehat{f g}(\xi) = \int \overline{u} \, v = \langle u, v \rangle$, bằng $\langle \mathcal{F} u, \mathcal{F} v \rangle$ theo @thm:plch-plancherel. Theo @eq:plch-rules, $\mathcal{F} u(\eta) = \overline{\mathcal{F} f(-\eta)}$ và $\mathcal{F} v(\eta) = \mathcal{F} g(\eta + \xi)$. Do đó
$$ \widehat{f g}(\xi) = \int \mathcal{F} f(-\eta) \, \mathcal{F} g(\eta + \xi) \, d\eta , $$
và phép đổi biến $\zeta = -\eta$ cho tích chập.
:::

## Hàm tự tương quan

Với $f \in L^2(\mathbb{R}^n)$, hàm tự tương quan của $f$ là
$$ A_f(x) = \int \overline{f(y)} \, f(y + x) \, dy = \langle f, f(\cdot + x) \rangle . $$ {#eq:plch-autocorrelation}
Nó đo xem $f$ giống phép tịnh tiến của chính nó đến mức nào. Theo bất đẳng thức Cauchy-Schwarz nó được xác định với mọi $x$, với $|A_f(x)| \le A_f(0) = \lVert f \rVert_2^2$. Nó liên tục, theo tính liên tục của phép tịnh tiến trong $L^2$ (@prop:lsp-translation).

::: proposition prop:plch-autocorrelation (Hàm tự tương quan và $|\hat f|^2$) {lean="none: Mathlib has no autocorrelation of a function"}
Cho $f \in L^2(\mathbb{R}^n)$. Khi đó $|\mathcal{F} f|^2 \in L^1(\mathbb{R}^n)$, và với mọi $x$
$$ A_f(x) = \int |\mathcal{F} f(\xi)|^2 \, e^{2\pi i x \cdot \xi} \, d\xi . $$ {#eq:plch-autocorrelation-transform}
Nếu hơn nữa $A_f \in L^1(\mathbb{R}^n)$, thì $\hat A_f = |\mathcal{F} f|^2$ hầu khắp nơi.
:::

::: proof
Khẳng định thứ nhất là phần 1 của @thm:plch-plancherel. Theo @eq:plch-rules với $h = -x$, biến đổi của $f(\cdot + x)$ là $e^{2\pi i x \cdot \xi} \mathcal{F} f$. Vậy định lý Plancherel cho $A_f(x) = \langle \mathcal{F} f, e^{2\pi i x \cdot \xi} \mathcal{F} f \rangle$, tức @eq:plch-autocorrelation-transform. Cho $\Phi = |\mathcal{F} f|^2$. Khi đó @eq:plch-autocorrelation-transform nói rằng $\hat \Phi(x) = A_f(-x)$. Nếu $A_f$ khả tích, phần 2 của phép nghịch đảo Fourier (@thm:ftr-inversion) cho $\Phi(\xi) = \int A_f(-x) e^{2\pi i x \cdot \xi} \, dx = \hat A_f(\xi)$ hầu khắp nơi.
:::

Tại $x = 0$, @eq:plch-autocorrelation-transform lại là $\lVert f \rVert_2^2 = \lVert \mathcal{F} f \rVert_2^2$. Đại lượng $|\mathcal{F} f(\xi)|^2$ là năng lượng của $f$ ở tần số $\xi$. Mệnh đề nói rằng hàm tự tương quan là biến đổi ngược của phổ năng lượng.

Cho $f(x) = e^{-x}$ với $x \ge 0$ và $f(x) = 0$ với $x < 0$. Khi đó $\hat f(\xi) = \frac{1}{1 + 2\pi i \xi}$, nên $|\hat f(\xi)|^2 = \frac{1}{1 + 4\pi^2 \xi^2}$. Với $x \ge 0$, $A_f(x) = \int_0^\infty e^{-y} e^{-y - x} \, dy = \frac12 e^{-x}$, và $A_f$ chẵn vì $f$ thực. Vậy $A_f(x) = \frac12 e^{-|x|}$ (@fig:plch-autocorrelation), có biến đổi đúng là $\frac{1}{1 + 4\pi^2 \xi^2}$ theo Mục 6.1.

::: figure fig:plch-autocorrelation {fig=n8-plch-autocorrelation width=0.95}
Bên trái: $f(x) = e^{-x}$ với $x \ge 0$. Ở giữa: hàm tự tương quan $A_f(x) = \frac12 e^{-|x|}$ của nó, với $A_f(0) = \lVert f \rVert_2^2 = \frac12$. Bên phải: $|\hat f(\xi)|^2 = \frac{1}{1 + 4\pi^2 \xi^2}$, có tổng diện tích $\frac12$.
:::

## Tích phân của $(\sin x / x)^4$

Hàm hộp $\chi$ thực và chẵn, nên $A_\chi(x) = \int \chi(y) \chi(y + x) \, dy$ là độ dài của $[-\frac12, \frac12] \cap [-\frac12 - x, \frac12 - x]$. Đó là hàm tam giác $\Lambda(x) = \max(1 - |x|, 0)$, một hàm khả tích. Theo @prop:plch-autocorrelation, $\hat \Lambda(\xi) = \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$, như @sec:ftr-table đã tìm bằng định lý tích chập (@thm:ftr-convolution). Định lý Plancherel cho $\Lambda$ và phép đổi biến $x = \pi \xi$ cho
$$ \int_{-\infty}^{\infty} \Big( \frac{\sin x}{x} \Big)^4 dx = \pi \int_{-\infty}^{\infty} \hat \Lambda(\xi)^2 \, d\xi = \pi \lVert \Lambda \rVert_2^2 = 2\pi \int_0^1 (1 - x)^2 \, dx = \frac{2\pi}{3} . $$ {#eq:plch-sinc-fourth}

Thuật toán dưới đây kiểm tra các đẳng thức như vậy bằng công thức hình thang.

::: algorithm alg:plch-check (Các chuẩn của một hàm và của biến đổi của nó)
1. đầu vào: một hàm $f$ nhỏ bên ngoài $[-A, A]$, một cửa sổ tần số $[-B, B]$, và các số bước $M$ và $K$
2. tính $N$, công thức hình thang với $M$ bước cho $\int_{-A}^{A} |f|^2$
3. với $\xi_j = -B + 2Bj/K$, $j = 0, \dots, K$, tính $T_j$, công thức hình thang với $M$ bước cho $\int_{-A}^{A} f(x) e^{-2\pi i x \xi_j} \, dx$
4. tính $\hat N$, công thức hình thang cho $\int_{-B}^{B} |\hat f|^2$ từ các giá trị $|T_j|^2$
5. trả về $\sqrt{N}$ và $\sqrt{\hat N}$
:::

Đoạn chương trình cho thấy các bước 3 đến 5, sau khi $N$ được tính theo cùng cách.

```go file=examples/N8/plancherel/plancherel.go region=check
g := 2 * b / float64(k)
for j := 0; j <= k; j++ {
    w := g
    if j == 0 || j == k {
        w = g / 2
    }
    v := cmplx.Abs(Transform(f, -b+float64(j)*g, a, m))
    nhat += w * v * v
}
nf, nhat = math.Sqrt(nf), math.Sqrt(nhat)
```

Với $\Lambda$ và $A = 1$, $M = 4000$, $B = 50$, $K = 10000$, $\pi \hat N$ là $2.094395$, so với $\frac{2\pi}{3} = 2.0943951$. Với $e^{-|x|}$ và $A = 30$, $M = 30000$, $B = 10$, $K = 2000$, $\hat N / 4$ là $0.25000$, đúng giá trị của $\int \frac{d\xi}{(1 + 4\pi^2 \xi^2)^2}$ từ Mục 6.1.

::: check chk:plch-convolution
1. Vì sao $f g$ khả tích với $f, g \in L^2(\mathbb{R}^n)$?
2. Tính hàm tự tương quan của $\mathbf{1}_{[0, 2]}$.
3. Với $f \in L^2$, chứng tỏ rằng $A_f(-x) = \overline{A_f(x)}$.
:::
