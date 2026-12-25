---
title: "Nhân Dirichlet"
source: content/N8-fourier-analysis/02-convergence-summability/02-fejr-dirichlet.md
source_hash: "10f25d0e"
translator: agent
reviewed_by: ""
---

::: definition def:fejr-dirichlet-kernel (Nhân Dirichlet)
Với $N \ge 0$, **nhân Dirichlet** là đa thức lượng giác
$$ D_N(t) = \sum_{n=-N}^{N} e^{int} = 1 + 2 \sum_{k=1}^{N} \cos kt . $$
:::

::: lean def:fejr-dirichlet-kernel
:::

Đó là nhân của @eq:baire-dirichlet-kernel trong N3, và Chương 1 đã viết $S_N f = D_N * f$.

::: proposition prop:fejr-dirichlet-formula (Các tổng riêng dưới dạng một tích chập) {lean="none: Mathlib has no Dirichlet kernel and no partial sums as a convolution"}
Cho $f$ khả tích trên đường tròn và $N \ge 0$.

1. $S_N f = D_N * f$, tức là $S_N f(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - t) D_N(t) \, dt$ với mọi $\theta$.
2. $D_N(t) = \dfrac{\sin \big( (N + \frac12) t \big)}{\sin \frac{t}{2}}$ với $t \notin 2\pi\mathbb{Z}$, và $D_N(2\pi k) = 2N + 1$.
3. $D_N$ là hàm thực và chẵn, và $\frac{1}{2\pi} \int_{-\pi}^{\pi} D_N(t) \, dt = 1$.
:::

::: proof
Phần 1 và 2 là công thức $S_N f = D_N * f$ của Chương 1 và @eq:baire-dirichlet-kernel.

Phần 3. Các số hạng ứng với $\pm n$ cộng lại thành $2 \cos nt$, có trung bình bằng $0$.
:::

@fig:fejr-dirichlet cho thấy $D_5$ và $D_{10}$, và @alg:fejr-kernels tính các nhân.

::: figure fig:fejr-dirichlet {fig=n8-fejr-dirichlet width=0.95}
Các nhân Dirichlet $D_5$ và $D_{10}$ trên $[-\pi, \pi]$, với các đỉnh $11$ và $21$ tại $0$ và đường bao $\pm 1/\sin \frac{t}{2}$ (nét đứt). Cả hai có trung bình $1$, và cả hai đều nhận giá trị âm.
:::

::: algorithm alg:fejr-kernels (Ba nhân theo dạng đóng của chúng)
1. đầu vào: $N$ hoặc $r$, và một điểm $t$
2. nếu $|\sin \frac{t}{2}| < 10^{-12}$, trả về $D_N(0) = 2N + 1$ và $F_N(0) = N + 1$
3. ngược lại, trả về $D_N(t) = \sin \big( (N + \frac12) t \big) / \sin \frac{t}{2}$ và $F_N(t) = \sin^2 \big( \frac{(N+1) t}{2} \big) / \big( (N + 1) \sin^2 \frac{t}{2} \big)$
4. với $0 \le r < 1$, trả về $P_r(t) = (1 - r^2) / (1 - 2r \cos t + r^2)$
:::

```go file=examples/N8/kernels/kernels.go region=kernels
func Dirichlet(n int, t float64) float64 {
    s := math.Sin(t / 2)
    if math.Abs(s) < 1e-12 {
        return float64(2*n + 1)
    }
    return math.Sin((float64(n)+0.5)*t) / s
}

func Fejer(n int, t float64) float64 {
    s := math.Sin(t / 2)
    if math.Abs(s) < 1e-12 {
        return float64(n + 1)
    }
    u := math.Sin(float64(n+1) * t / 2)
    return u * u / (float64(n+1) * s * s)
}

func Poisson(r, t float64) float64 {
    return (1 - r*r) / (1 - 2*r*math.Cos(t) + r*r)
}
```

Các phép kiểm thử kiểm tra $D_N(0) = 2N + 1$ và $F_N(0) = N + 1$, so các dạng đóng với các tổng cosin, và kiểm tra các trung bình bằng $1$.

## Các hằng số Lebesgue

Hằng số Lebesgue cấp $N$ là trung bình của $|D_N|$,
$$ L_N = \lVert D_N \rVert_1 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |D_N(t)| \, dt . $$
Theo phần 1, $|S_N f(\theta)| \le L_N \lVert f \rVert_\infty$, và N3 đã chỉ ra rằng $f \mapsto S_N f(0)$ có chuẩn $L_N$ trên $C(\mathbb{T})$ thực, do đó cũng trên $C(\mathbb{T})$ (@prop:baire-lebesgue-constants).

::: example ex:fejr-lebesgue-bounds (Độ lớn của $L_N$)
Với $N \ge 1$,
$$ \frac{4}{\pi^2} \log(N + 1) \le L_N \le 1 + \log \big( \pi (N + \tfrac12) \big) . $$ {#eq:fejr-lebesgue-bounds}
Bất đẳng thức bên trái là @eq:baire-lebesgue-constants. Với bất đẳng thức bên phải, $D_N$ là hàm chẵn và $\sin \frac{t}{2} \ge \frac{t}{\pi}$ trên $[0, \pi]$, do tính lõm. Vậy
$$ L_N = \frac{1}{\pi} \int_0^\pi \frac{|\sin (N + \frac12) t|}{\sin \frac{t}{2}} \, dt \le \int_0^\pi \frac{|\sin (N + \frac12) t|}{t} \, dt . $$
Đặt $a = 1/(N + \frac12)$. Trên $[0, a]$, hàm dưới dấu tích phân không vượt quá $N + \frac12$, nên phần này không vượt quá $1$. Trên $[a, \pi]$, nó không vượt quá $\frac1t$, có tích phân bằng $\log(\pi / a)$.
:::

@alg:omap-lebesgue của N7, được lặp lại trong gói, cho $L_{10} = 2.2234$ và $L_{100} = 3.1388$. Hiệu $L_N - \frac{4}{\pi^2} \log N$ gần $1.27$ tại $N = 100$ và $N = 1000$, nên $\frac{4}{\pi^2}$ là hằng số đúng (@fig:fejr-lebesgue).

::: figure fig:fejr-lebesgue {fig=n8-fejr-lebesgue width=0.95}
Các hằng số Lebesgue $L_N$ với $N = 1, \dots, 100$ (các chấm) so với $\frac{4}{\pi^2} \log N$ và $\frac{4}{\pi^2} \log N + 1.27$ (các đường cong).
:::

## Vì sao nhân Dirichlet thất bại

Mục 2.4 chỉ ra rằng ba tính chất buộc phải có hội tụ: trung bình bằng $1$, một cận chung cho các trung bình của $|K_N|$, và khối lượng rời khỏi mỗi tập $\delta \le |t| \le \pi$. Nhân Dirichlet chỉ có tính chất thứ nhất.

::: check chk:fejr-dirichlet
1. Viết $D_1(t) = 1 + 2 \cos t$ và tìm các không điểm của nó trong $[-\pi, \pi]$. So chúng với các không điểm $\frac{2\pi j}{2N + 1}$ của dạng đóng.
2. Cho $f(\theta) = e^{ik\theta}$. Tính $D_N * f$ từ định nghĩa của tích chập, và kiểm tra rằng nó bằng $f$ khi $|k| \le N$ và bằng $0$ khi $|k| > N$.
3. Vì sao $L_N \ge 1$ với mọi $N$?
:::
