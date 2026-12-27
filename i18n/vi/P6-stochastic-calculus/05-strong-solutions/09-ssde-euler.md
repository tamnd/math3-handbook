---
title: Lược đồ Euler-Maruyama
source: content/P6-stochastic-calculus/05-strong-solutions/09-ssde-euler.md
source_hash: "9e83796b"
translator: agent
reviewed_by: ""
---

Lược đồ đơn giản nhất giữ cố định cả hai hệ số trên mỗi bước của một lưới, như phương pháp Euler. Trong mục này, $b$ và $\sigma$ không phụ thuộc vào $t$ và thỏa mãn @eq:ssde-lipschitz, và $\xi \in L^2$ là $\mathcal{F}_0$-đo được.

::: definition def:ssde-euler-maruyama (Lược đồ Euler-Maruyama)
Cho $h > 0$ và $t_k = k h$. **Lược đồ Euler-Maruyama** với bước $h$ là $X^h_0 = \xi$ và
$$ X^h_{t_{k + 1}} = X^h_{t_k} + b(X^h_{t_k}) \, h + \sigma(X^h_{t_k}) (B_{t_{k + 1}} - B_{t_k}) . $$ {#eq:ssde-em}
Giữa các điểm lưới, nó được nội suy bởi quá trình liên tục
$$ X^h_t = \xi + \int_0^t b(X^h_{\eta(s)}) \, ds + \int_0^t \sigma(X^h_{\eta(s)}) \, dB_s , \qquad \eta(s) = h \lfloor s/h \rfloor . $$ {#eq:ssde-em-continuous}
:::

Trên $[t_k, t_{k + 1}]$, cả hai hàm dưới dấu tích phân của @eq:ssde-em-continuous là hằng số, nên phép nội suy trùng với @eq:ssde-em tại các điểm lưới. Lược đồ chỉ cần các số gia của $B$ trên các bước, là các biến độc lập có phân phối $N(0, h I_m)$.

::: algorithm alg:ssde-euler (Lược đồ Euler-Maruyama trong d chiều)
Lát `dB[k]` chứa $m$ số gia của $B$ trên bước thứ $k$, và `out[k]` chứa giá trị tại $t_k$.

```go file=examples/P6/sde/sde.go region=euler
for k, w := range dB {
    x, y := out[k], make([]float64, d)
    drift, s := b(x), sigma(x)
    for i := range y {
        y[i] = x[i] + drift[i]*h // the drift frozen on the step
        for j := range w {
            y[i] += s[i][j] * w[j] // the noise frozen on the step
        }
    }
    out[k+1] = y
}
```
:::

::: theorem thm:ssde-euler (Bậc mạnh một phần hai)
Cho $b$ và $\sigma$ thỏa mãn @eq:ssde-lipschitz và không phụ thuộc vào $t$, cho $\xi \in L^2$, và cho $X$ là nghiệm xuất phát từ $\xi$. Với mỗi $T > 0$ có một hằng số $C$ sao cho với mọi $h \in (0, 1]$
$$ \mathbb{E} \sup_{t \le T} \lvert X_t - X^h_t \rvert^2 \le C h . $$ {#eq:ssde-strong-order}
:::

::: proof
Đặt $L = 2K^2 (T + 4)$, như trong chứng minh của @thm:ssde-existence.

*Bước 1: một cận cho lược đồ.* Hàm $g(t) = \mathbb{E} \sup_{u \le t} \lvert X^h_u \rvert^2$ hữu hạn; ta thấy điều này bằng quy nạp theo các bước. Các ước lượng trong Bước 1 của @thm:ssde-existence cùng với cận tăng trưởng cho $g(t) \le 3 \, \mathbb{E} \lvert \xi \rvert^2 + 3 L T + 3 L \int_0^t g(s) \, ds$, vì $\mathbb{E} \lvert X^h_{\eta(s)} \rvert^2 \le g(s)$. Theo @lem:ssde-gronwall, $g(T) \le C_1$ với $C_1 = (3 \, \mathbb{E} \lvert \xi \rvert^2 + 3 L T) e^{3 L T}$, và hằng số này không phụ thuộc vào $h$.

*Bước 2: lược đồ dịch chuyển ít trong một bước.* Với $s \le T$, $X^h_s - X^h_{\eta(s)} = b(X^h_{\eta(s)}) (s - \eta(s)) + \sigma(X^h_{\eta(s)}) (B_s - B_{\eta(s)})$. Số gia $B_s - B_{\eta(s)}$ độc lập với $\mathcal{F}_{\eta(s)}$ và có hiệp phương sai $(s - \eta(s)) I_m$, nên
$$ \mathbb{E} \lvert X^h_s - X^h_{\eta(s)} \rvert^2 \le 2 h^2 \, \mathbb{E} \lvert b(X^h_{\eta(s)}) \rvert^2 + 2 h \, \mathbb{E} \lvert \sigma(X^h_{\eta(s)}) \rvert^2 \le 8 K^2 (1 + C_1) h = C_2 h , $$
do $\lvert b(y) \rvert^2, \lvert \sigma(y) \rvert^2 \le 2K^2 (1 + \lvert y \rvert^2)$ và $h^2 \le h$.

*Bước 3: Grönwall.* Đặt $e(t) = \mathbb{E} \sup_{u \le t} \lvert X_u - X^h_u \rvert^2$, đại lượng này hữu hạn. Hiệu $X - X^h$ là tổng của các tích phân của $b(X_s) - b(X^h_{\eta(s)})$ và của $\sigma(X_s) - \sigma(X^h_{\eta(s)})$. Như trong @eq:ssde-contraction,
$$ e(t) \le L \int_0^t \mathbb{E} \lvert X_s - X^h_{\eta(s)} \rvert^2 \, ds \le 2L \int_0^t e(s) \, ds + 2 L T C_2 h , $$
do $\lvert X_s - X^h_{\eta(s)} \rvert^2 \le 2 \lvert X_s - X^h_s \rvert^2 + 2 \lvert X^h_s - X^h_{\eta(s)} \rvert^2$ và Bước 2. @lem:ssde-gronwall cho @eq:ssde-strong-order với $C = 2 L T C_2 e^{2 L T}$.
:::

Bậc $\frac12$ đến từ Bước 2: trong một bước, quỹ đạo dịch chuyển khoảng $\sqrt h$, độ lớn của một số gia Brown. Một lược đồ tốt hơn phải theo sát nhiễu bên trong một bước. Trong trường hợp một chiều, công thức Itô cho $\sigma(X_s) \approx \sigma(X_{t_k}) + \sigma'(X_{t_k}) \sigma(X_{t_k}) (B_s - B_{t_k})$. Tích phân của số hạng thứ hai theo $dB$ trên một bước là $\frac12 \sigma \sigma' ((\Delta B)^2 - h)$, vì $\int_{t_k}^{t_{k + 1}} (B_s - B_{t_k}) \, dB_s = \frac12 ((\Delta B)^2 - h)$ theo công thức Itô cho $x^2$. Thêm số hạng này vào, ta được lược đồ Milstein.

::: algorithm alg:ssde-milstein (Lược đồ Milstein)
Với một chuyển động Brown, $\sigma(x)$ là một vectơ của $\mathbb{R}^d$, và `dsig` là đạo hàm $(D\sigma)(x) \sigma(x)$ của $\sigma$ theo hướng $\sigma$.

```go file=examples/P6/sde/sde.go region=milstein
for k, w := range dB {
    x, y := out[k], make([]float64, d)
    drift, s, c := b(x), sigma(x), dsig(x)
    for i := range y {
        y[i] = x[i] + drift[i]*h + s[i]*w + 0.5*c[i]*(w*w-h)
    }
    out[k+1] = y
}
```
:::

Hai kết quả nữa được phát biểu mà không chứng minh, với $\xi$ có mômen hữu hạn ở mọi bậc. Nếu $b$ và $\sigma$ có các đạo hàm cấp một và cấp hai liên tục và bị chặn, thì lược đồ Milstein có bậc mạnh $1$: vế trái của @eq:ssde-strong-order ứng với nó không lớn hơn $C h^2$ [@milstein1974], [@kloedenplaten1992, Chapter 10]. Với các hệ số trơn và $f$ trơn có các đạo hàm tăng không nhanh hơn đa thức, lược đồ Euler-Maruyama có bậc yếu $1$: $\lvert \mathbb{E} f(X_T) - \mathbb{E} f(X^h_T) \rvert \le C h$ [@kloedenplaten1992, Chapter 14].

::: example ex:ssde-em-gbm (Sai số mạnh cho chuyển động Brown hình học)
Lấy @eq:ssde-gbm-equation với $\mu = 0.05$, $\sigma = 0.2$, $S_0 = 100$ và $T = 1$. Hàm `GBMErrors` trong `examples/P6/sde` ước lượng $(\mathbb{E} \lvert S_1 - S^h_1 \rvert^2)^{1/2}$ trên $4000$ quỹ đạo với hạt giống $5$. Với mỗi quỹ đạo, nó lấy các số gia trên lưới có bước $2^{-10}$ và cộng chúng lại trên các bước thô hơn, nên mọi lược đồ của một quỹ đạo đều dùng cùng một chuyển động Brown. `EulerGBMError` tính sai số chính xác của lược đồ Euler-Maruyama từ công thức tích của @exr:ssde-em-gbm-formula.

| $h$ | Euler, mẫu | Euler, chính xác | tỉ số | Milstein, mẫu |
| --- | --- | --- | --- | --- |
| $2^{-4}$ | $0.7643$ | $0.7610$ | | $0.07282$ |
| $2^{-5}$ | $0.5431$ | $0.5372$ | $1.407$ | $0.03645$ |
| $2^{-6}$ | $0.3763$ | $0.3795$ | $1.443$ | $0.01806$ |
| $2^{-7}$ | $0.2678$ | $0.2682$ | $1.405$ | $0.00904$ |
| $2^{-8}$ | $0.1898$ | $0.1896$ | $1.411$ | $0.00449$ |
| $2^{-9}$ | $0.1363$ | $0.1341$ | $1.393$ | $0.00225$ |
| $2^{-10}$ | $0.0954$ | $0.0948$ | $1.429$ | $0.00113$ |

Tỉ số của các sai số Euler liên tiếp luôn ở gần $\sqrt 2 = 1.414$, và độ dốc theo bình phương tối thiểu của $\log e$ theo $\log h$ là $0.499$. Các sai số của Milstein giảm một nửa mỗi khi $h$ giảm một nửa, với độ dốc $1.003$. Sai số chính xác gần với số hạng dẫn đầu $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2} = 3.033 \sqrt h$ của nó, và số hạng này cho $0.0948$ tại $h = 2^{-10}$. Tại bước này, lược đồ Milstein chính xác hơn $84$ lần, đổi lại chỉ phải tính thêm một số hạng ở mỗi bước (@fig:ssde-euler-error).
:::

::: figure fig:ssde-euler-error {fig=p6-ssde-euler-error width=0.85}
Các sai số mạnh của @ex:ssde-em-gbm theo bước $h$, cả hai trên thang lôgarit cơ số hai: Euler-Maruyama (chấm đặc) và Milstein (chấm rỗng), cùng với các đường thẳng có độ dốc $\frac12$ và $1$ (nét đứt). Các sai số tại $T = 1$ dùng $4000$ quỹ đạo.
:::

::: check chk:ssde-euler
1. Trong @ex:ssde-em-gbm, $h$ phải nhỏ cỡ nào để lược đồ Euler-Maruyama đạt sai số $0.01$?
2. Vì sao sai số của lược đồ là $0$ với $dX = b \, dt + \sigma \, dB$ khi $b$ và $\sigma$ là hằng số?
:::
