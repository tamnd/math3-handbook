---
title: "Hàm theta"
source: content/N8-fourier-analysis/07-poisson-summation/04-psum-theta.md
source_hash: "bbbb8be1"
translator: agent
reviewed_by: ""
---

N5 dùng [[theta-function|hàm theta]] $\theta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t}$ (@def:gz-theta) để thác triển hàm zeta, và lấy quy luật biến đổi @prop:gz-theta của nó từ một bài tập. Trong tập này $\theta$ là một góc, nên ta viết cùng hàm đó bằng một dạng khác của chữ cái này:
$$ \vartheta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t} = 1 + 2 \sum_{n=1}^{\infty} e^{-\pi n^2 t} \qquad (t > 0) . $$ {#eq:psum-theta-def}

::: theorem thm:psum-theta (Quy luật biến đổi của hàm theta)
Với mọi $t > 0$,
$$ \vartheta\Big( \frac1t \Big) = \sqrt t \; \vartheta(t) . $$ {#eq:psum-theta}
:::

::: proof
Cho $f(x) = e^{-\pi x^2/t}$, một hàm Schwartz. Theo @thm:ftr-gaussian với $\delta = \frac1t$, $\hat f(\xi) = \sqrt t \, e^{-\pi t \xi^2}$. Công thức @eq:psum-poisson-zero nói rằng $\sum_n e^{-\pi n^2/t} = \sqrt t \, \sum_k e^{-\pi t k^2}$.
:::

::: lean thm:psum-theta
:::

Điều này chứng minh @prop:gz-theta. Chứng minh trong @exr:gz-theta-proof là lập luận này cho một hàm.

Khi $t \to \infty$, $\vartheta(t) \to 1$ nhanh theo cấp số mũ. Với $t$ nhỏ quy luật cho $\vartheta(t) = t^{-1/2} \vartheta(\frac1t)$, nên $\vartheta(t) - t^{-1/2}$ vào khoảng $2 t^{-1/2} e^{-\pi/t}$. Tại $t = 0.1$ hiệu này là $1.4 \cdot 10^{-13}$. @fig:psum-theta cho thấy cả hai đầu.

::: figure fig:psum-theta {fig=n8-psum-theta width=0.85}
Hàm theta $\vartheta(t)$ (nét liền) và $\vartheta(\frac1t) = \sqrt t \, \vartheta(t)$ (nét đứt) với $0 < t \le 4$. Chúng gặp nhau tại điểm bất động $t = 1$, ở độ cao $\vartheta(1) = 1.0864$. Với $t < \frac12$ đường nét liền gần $t^{-1/2}$, và với $t > 2$ nó gần $1$.
:::

Tại điểm bất động $t = 1$ quy luật không nói gì về giá trị, nhưng nó xác định độ dốc: $\vartheta'(1) = -\frac14 \vartheta(1)$ (@exr:psum-theta-hermite). Bản thân giá trị được biết dưới dạng đóng:
$$ \vartheta(1) = \frac{\pi^{1/4}}{\Gamma(3/4)} = 1.0864348\ldots $$ {#eq:psum-theta-one}
Ta phát biểu điều này mà không chứng minh. Nó suy ra từ công thức $\vartheta(1)^2 = \frac{2K}{\pi}$ của Jacobi, trong đó $K = \int_0^{\pi/2} (1 - \frac12 \sin^2 \varphi)^{-1/2} d\varphi$ là một tích phân eliptic có giá trị được biết qua hàm gamma [@jacobi1829; @olver2026, Chapters 19 and 20].

## Tính theta

Quy luật đưa mọi $t > 0$ về một số ít nhất bằng $1$. Ở đó các số hạng với $|n| \ge 4$ cộng thêm ít hơn $3 \cdot 10^{-22}$.

::: algorithm alg:psum-theta (Hàm theta bằng tổng nhanh hơn)
1. đầu vào: một số $t > 0$.
2. nếu $t < 1$, tính $\vartheta(\frac1t)$ bằng các bước dưới đây và trả về $t^{-1/2} \vartheta(\frac1t)$.
3. đặt $s = 0$, và với $n = 1, 2, \dots$ tính $a = e^{-\pi n^2 t}$. Dừng khi $a < 10^{-17}$; nếu không thì cộng $a$ vào $s$.
4. trả về: $1 + 2s$.
:::

```go file=examples/N8/poisson/poisson.go region=theta
if t < 1 {
    return Theta(1/t) / math.Sqrt(t)
}
s := 0.0
for n := 1.0; ; n++ {
    a := math.Exp(-math.Pi * n * n * t)
    if a < 1e-17 {
        return 1 + 2*s
    }
    s += a
}
```

Tại $t = 0.01$ chương trình tính $10 \, \vartheta(100)$. Ở đây $e^{-100\pi}$ nhỏ hơn $10^{-136}$, nên kết quả là $10.0000000$ từ số hạng $n = 0$. Chuỗi định nghĩa cần $|n| \le 26$, tức là $53$ số hạng, để có mười chữ số (@exr:psum-theta-compute).

## Hàm theta hai biến của Jacobi

Công thức @eq:psum-poisson tại một $x$ tổng quát cho nhiều hơn, và hàm Gauss cho phép các tham số phức. Với $x \in \mathbb{C}$ và $\operatorname{Re} z > 0$ cho
$$ \vartheta(x, z) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 z} e^{2\pi i n x} . $$ {#eq:psum-theta-two}
Vậy $\vartheta(0, t) = \vartheta(t)$, và ta cũng viết $\vartheta(z) = \vartheta(0, z)$ cho $z$ phức. Nhân nhiệt là $H_t(\theta) = \vartheta(\frac{\theta}{2\pi}, \frac t\pi)$. Với $|x| \le R$ và $\operatorname{Re} z \ge \sigma > 0$ các số hạng không quá $e^{-\pi\sigma n^2 + 2\pi R|n|}$, và các số này có tổng hữu hạn. Vậy $\vartheta(x, z)$ liên tục, và chỉnh hình theo mỗi biến. Căn bậc hai $\sqrt z$ là căn có phần thực dương, chỉnh hình trên $\operatorname{Re} z > 0$.

::: proposition prop:psum-theta-two (Phép biến đổi theo hai biến)
Cho $x \in \mathbb{C}$ và $\operatorname{Re} z > 0$. Khi đó
$$ \sum_{n \in \mathbb{Z}} e^{-\pi z (x + n)^2} = \frac{1}{\sqrt z} \sum_{k \in \mathbb{Z}} e^{-\pi k^2/z} e^{2\pi i k x} , $$ {#eq:psum-theta-shift}
tức là, $\vartheta(x, \frac1z) = \sqrt z \; e^{-\pi z x^2} \, \vartheta(izx, z)$. Nói riêng $\vartheta(\frac1z) = \sqrt z \, \vartheta(z)$.
:::

::: proof
Với $z > 0$ và $x$ thực đây là @eq:psum-poisson cho hàm $e^{-\pi z x^2}$, có biến đổi $z^{-1/2} e^{-\pi\xi^2/z}$.

Cố định một $x$ thực. Cả hai vế chỉnh hình theo $z$ trên nửa mặt phẳng $\operatorname{Re} z > 0$: ở đó $\operatorname{Re} \frac1z = \frac{\operatorname{Re} z}{|z|^2} > 0$, và cả hai chuỗi hội tụ đều trên các tập compact. Chúng trùng nhau trên nửa trục thực dương, nên theo định lý đồng nhất (@thm:cif-identity) chúng trùng nhau trên nửa mặt phẳng.

Bây giờ cố định $z$. Cả hai vế là các hàm nguyên của $x$, và chúng trùng nhau với $x$ thực. Theo định lý đồng nhất chúng trùng nhau với mọi $x \in \mathbb{C}$.

Vế phải của @eq:psum-theta-shift là $z^{-1/2} \vartheta(x, \frac1z)$. Ở vế trái, $(x + n)^2 = x^2 + 2nx + n^2$, và $-2\pi z n x = 2\pi i n (izx)$. Vậy vế trái là $e^{-\pi z x^2} \vartheta(izx, z)$.
:::

::: lean prop:psum-theta-two
:::

Với $x$ thực và $z = \frac{\pi}{t}$, @eq:psum-theta-shift lại là @eq:psum-heat. Hàm này có chu kỳ $1$ theo $x$. Phép tịnh tiến $iz$ cho $\vartheta(x + iz, z) = e^{\pi z - 2\pi i x} \vartheta(x, z)$, vì $-\pi n^2 z - 2\pi n z = -\pi (n + 1)^2 z + \pi z$. Jacobi dựng các hàm eliptic của N5 Chương 13 từ các hàm như vậy.

::: check chk:psum-theta
1. Tính $\vartheta(4)$ đến sáu chữ số thập phân, và suy ra $\vartheta(\frac14)$.
2. Hàm $f$ nào và $x$ nào trong @eq:psum-poisson cho $\sum_n (-1)^n e^{-\pi n^2 t} = t^{-1/2} \sum_k e^{-\pi (k + 1/2)^2/t}$?
3. Chứng tỏ rằng $\vartheta(z + 2i) = \vartheta(z)$ với $\operatorname{Re} z > 0$.
:::
