---
title: "Tích chập và hàm làm trơn"
source: content/N6-measure/08-lp-spaces/06-lsp-convolution.md
source_hash: "20d1a586"
translator: agent
reviewed_by: ""
---

Chương 7 đã định nghĩa tích chập $(f * g)(x) = \int f(x - y) \, g(y) \, dy$ của hai hàm khả tích trên $\mathbb{R}^n$ (@def:fub-convolution). Cùng công thức đó định nghĩa $f * g$ với $f \in L^1$ và $g \in L^p$, tại mỗi $x$ mà tích phân hội tụ tuyệt đối. Theo @prop:lint-translation, phép đổi biến $y \mapsto x - y$ cho $(f * g)(x) = \int f(y) \, g(x - y) \, dy$. Vậy $f * g$ là một trung bình của các tịnh tiến của $g$, với các trọng số $f(y)$.

## Bất đẳng thức Young

::: proposition prop:lsp-young-convolution (Bất đẳng thức Young cho tích chập)
Cho $1 \le p \le \infty$, $f \in L^1(\mathbb{R}^n)$ và $g \in L^p(\mathbb{R}^n)$. Khi đó $(f * g)(x)$ hội tụ tuyệt đối với hầu hết mọi $x$, và
$$ \lVert f * g \rVert_p \le \lVert f \rVert_1 \, \lVert g \rVert_p . $$ {#eq:lsp-young-convolution}
:::

::: proof
Với $p = \infty$, $\int |f(y)| \, |g(x - y)| \, dy \le \lVert f \rVert_1 \lVert g \rVert_\infty$ tại mọi $x$. Cho $p < \infty$, với $q$ là số mũ liên hợp của $p$, và cho $F(x) = \int |f(y)| \, |g(x - y)| \, dy$. Với $p > 1$, viết $|f| \, |g(x - \cdot)| = |f|^{1/q} \cdot |f|^{1/p} |g(x - \cdot)|$. Bất đẳng thức Hölder cho
$$ F(x)^p \le \lVert f \rVert_1^{p/q} \int |f(y)| \, |g(x - y)|^p \, dy , $$
và với $p = 1$, khi $\frac{p}{q} = 0$, đây là một đẳng thức. Lấy tích phân theo $x$, và đổi thứ tự bằng định lý Tonelli, với các phiên bản Borel của $f$ và $g$ như trong @prop:fub-convolution-l1:
$$ \int F^p \le \lVert f \rVert_1^{p/q} \int |f(y)| \Big( \int |g(x - y)|^p \, dx \Big) dy = \lVert f \rVert_1^{p/q + 1} \lVert g \rVert_p^p = \lVert f \rVert_1^p \, \lVert g \rVert_p^p . $$
Vậy $F < \infty$ hầu khắp nơi, và $|f * g| \le F$ cho @eq:lsp-young-convolution.
:::

## Hàm làm trơn

Tích chập với một cái bướu hẹp có tổng khối lượng $1$ thay mỗi giá trị của $g$ bằng một trung bình của các giá trị lân cận. Điều này làm trơn $g$ và thay đổi nó rất ít.

::: definition def:lsp-mollifier (Hàm làm trơn)
Một **hàm làm trơn** trên $\mathbb{R}^n$ là một hàm $\varphi \ge 0$ có đạo hàm mọi cấp, bằng $0$ khi $|x| \ge 1$ và có $\int \varphi = 1$. Với $\varepsilon > 0$ nó cho $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(x / \varepsilon)$.
:::

Hàm $\varphi_\varepsilon$ bằng $0$ khi $|x| \ge \varepsilon$, và $\int \varphi_\varepsilon = 1$ theo @prop:lint-translation. Ví dụ chuẩn là $\varphi(x) = c \, e^{-1/(1 - |x|^2)}$ khi $|x| < 1$ và $\varphi(x) = 0$ trong các trường hợp khác. Giống như $e^{-1/t}$ tại $t = 0$, nó có đạo hàm mọi cấp. Trên $\mathbb{R}$ hằng số là $c \approx 2.2523$.

Lấy $g = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$. Khi đó $(g * \varphi_\varepsilon)(x) = \int_{x - 1}^{x} \varphi_\varepsilon(y) \, dy$, hàm này tăng từ $0$ lên $1$ trên $[-\varepsilon, \varepsilon]$ và giảm trở lại trên $[1 - \varepsilon, 1 + \varepsilon]$. @fig:lsp-mollifier vẽ nó với ba giá trị $\varepsilon$.

::: figure fig:lsp-mollifier {fig=n6-lsp-mollifier width=0.95}
Trái: các hàm làm trơn $\varphi_\varepsilon$ trên $\mathbb{R}$ với $\varepsilon = \frac12, \frac14, \frac18$, mỗi hàm có diện tích $1$. Phải: $\mathbf{1}_{[0, 1]}$ (nét đứt) và các bản làm trơn $\mathbf{1}_{[0, 1]} * \varphi_\varepsilon$ của nó với cùng các $\varepsilon$. Mỗi bản làm trơn chỉ khác $\mathbf{1}_{[0, 1]}$ trong phạm vi $\varepsilon$ quanh hai bước nhảy.
:::

Với $\varepsilon \le \frac12$ sai số $L^1$ là $2 \varepsilon \int |y| \varphi(y) \, dy \approx 0.669 \, \varepsilon$ (@exr:lsp-mollify-error). @alg:lsp-mollify tìm nó trên một lưới.

::: algorithm alg:lsp-mollify (Làm trơn một hàm bậc thang)
1. cho $\varepsilon$ và bước lưới $h = \frac1N$
2. liệt kê các điểm $y_j = j h$ với $|y_j| < \varepsilon$, và các trọng số $w_j = \varphi(y_j / \varepsilon)$, chia cho tổng của chúng
3. với mỗi trung điểm $x_i$ của lưới trên $[-1, 2]$
4. | đặt $u_i = \sum_j w_j \, g(x_i - y_j)$ với $g = \mathbf{1}_{[0, 1]}$
5. trả về $E = h \sum_i |u_i - g(x_i)|$, sai số $L^1$
:::

Các bước 2 đến 5 là các dòng sau của gói Go `lp`.

```go file=examples/N6/lp/lp.go region=mollify
var ys, ws []float64
total := 0.0
for j := -n; j <= n; j++ {
    y := float64(j) * h
    if w := Bump(y / eps); w > 0 {
        ys, ws = append(ys, y), append(ws, w)
        total += w
    }
}
errL1 := 0.0
for i := 0; i < 3*n; i++ {
    x := -1 + (float64(i)+0.5)*h
    u := 0.0
    for j, y := range ys {
        u += ws[j] / total * f(x-y)
    }
    errL1 += math.Abs(u-f(x)) * h
}
```

Với $N = 4096$ nó trả về khoảng $0.334$, $0.167$, $0.084$ và $0.042$ cho $\varepsilon = \frac12, \frac14, \frac18, \frac1{16}$. Sai số giảm một nửa cùng với $\varepsilon$, và các bài kiểm thử của gói so sánh nó với $0.669 \, \varepsilon$.

::: proposition prop:lsp-mollify (Làm trơn)
Cho $\varphi$ là một hàm làm trơn, $1 \le p < \infty$ và $g \in L^p(\mathbb{R}^n)$. Khi đó $g * \varphi_\varepsilon$ xác định và liên tục trên toàn bộ $\mathbb{R}^n$, và $\lVert g * \varphi_\varepsilon - g \rVert_p \to 0$ khi $\varepsilon \to 0$.
:::

::: proof
Cho $q$ là số mũ liên hợp của $p$. Theo bất đẳng thức Hölder, $\int |g(x - y)| \varphi_\varepsilon(y) \, dy \le \lVert g \rVert_p \lVert \varphi_\varepsilon \rVert_q$, một số hữu hạn. Vậy $g * \varphi_\varepsilon(x)$ xác định tại mọi $x$, và theo cùng cách
$$ |g * \varphi_\varepsilon(x + z) - g * \varphi_\varepsilon(x)| \le \int |g(x + z - y) - g(x - y)| \, \varphi_\varepsilon(y) \, dy \le \lVert \tau_z g - g \rVert_p \lVert \varphi_\varepsilon \rVert_q , $$
đại lượng này dần về $0$ khi $z \to 0$ theo @prop:lsp-translation.

Với khẳng định thứ hai, $g * \varphi_\varepsilon(x) - g(x) = \int \big( g(x - y) - g(x) \big) \varphi_\varepsilon(y) \, dy$, vì $\int \varphi_\varepsilon = 1$. Độ đo $\varphi_\varepsilon(y) \, dy$ là một độ đo xác suất, và $t \mapsto |t|^p$ lồi. Vậy bất đẳng thức Jensen cho, với hầu hết mọi $x$,
$$ |g * \varphi_\varepsilon(x) - g(x)|^p \le \int |g(x - y) - g(x)|^p \, \varphi_\varepsilon(y) \, dy . $$
Lấy tích phân theo $x$ và dùng định lý Tonelli:
$$ \lVert g * \varphi_\varepsilon - g \rVert_p^p \le \int \lVert \tau_{-y} g - g \rVert_p^p \, \varphi_\varepsilon(y) \, dy \le \sup_{|y| \le \varepsilon} \lVert \tau_{-y} g - g \rVert_p^p , $$ {#eq:lsp-mollify-bound}
đại lượng này dần về $0$ khi $\varepsilon \to 0$ theo @prop:lsp-translation.
:::

Thực ra $g * \varphi_\varepsilon$ có đạo hàm mọi cấp: lấy đạo hàm $\int g(y) \varphi_\varepsilon(x - y) \, dy$ dưới dấu tích phân (@thm:mct-parameter-derivative). Gần một điểm $x_0$, hàm bao là $|g|$ trên hình cầu $|y - x_0| \le \varepsilon + 1$ nhân với một cận của đạo hàm của $\varphi_\varepsilon$, và $|g|$ khả tích trên một hình cầu theo @prop:lsp-inclusions. Nếu $g$ bằng $0$ bên ngoài một tập bị chặn, thì $g * \varphi_\varepsilon$ cũng vậy. Cùng với @thm:lsp-dense điều này chỉ ra rằng các hàm có giá compact và có đạo hàm mọi cấp trù mật trong $L^p(\mathbb{R}^n)$ với $p < \infty$.

::: check chk:lsp-convolution
1. Cho $f = \mathbf{1}_{[0, 1]}$ và $g = \mathbf{1}_{[0, 2]}$. Kiểm tra @eq:lsp-young-convolution với $p = \infty$ và với $p = 1$.
2. Với $\varepsilon < \frac12$, $\mathbf{1}_{[0, 1]} * \varphi_\varepsilon$ bằng $1$ ở đâu?
3. Vì sao $g * \varphi_\varepsilon(x)$ xác định tại mọi $x$, chứ không chỉ hầu khắp nơi?
:::
