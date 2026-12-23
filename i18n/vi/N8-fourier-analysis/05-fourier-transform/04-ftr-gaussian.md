---
title: "Hàm Gauss"
source: content/N8-fourier-analysis/05-fourier-transform/04-ftr-gaussian.md
source_hash: "713ce88b"
translator: agent
reviewed_by: ""
---

Hàm Gauss $e^{-\pi x^2}$ có tích phân $1$: thế $x = t / \sqrt{\pi}$ vào @thm:gaussian-integral. Trong $\mathbb{R}^n$, $\int e^{-\pi |x|^2} \, dx = 1$ theo @prop:cvar-gaussian, và với một ma trận đối xứng xác định dương $A$, $\int e^{-x \cdot Ax} \, dx = \pi^{n/2} / \sqrt{\det A}$ theo @prop:gaussian-integral-rn. Định lý dưới đây nói nhiều hơn: hàm Gauss là biến đổi của chính nó. Ta đưa ra ba chứng minh, vì mỗi phương pháp đều trở lại về sau.

::: theorem thm:ftr-gaussian (Hàm Gauss là biến đổi của chính nó)
1. Hàm $e^{-\pi x^2}$ trên $\mathbb{R}$ có biến đổi $e^{-\pi \xi^2}$.
2. Cho $\delta > 0$. Hàm $e^{-\pi \delta |x|^2}$ trên $\mathbb{R}^n$ có biến đổi $\delta^{-n/2} e^{-\pi |\xi|^2 / \delta}$. Nói riêng, $e^{-\pi |x|^2}$ là biến đổi của chính nó.
:::

::: proof
Phần 1, bằng cách dời đường lấy tích phân. Cố định $\xi \in \mathbb{R}$. Hoàn thành bình phương, $-\pi x^2 - 2\pi i x \xi = -\pi (x + i\xi)^2 - \pi \xi^2$, nên
$$ \hat f(\xi) = e^{-\pi \xi^2} \int_{-\infty}^{\infty} e^{-\pi (x + i\xi)^2} \, dx . $$
Hàm $e^{-\pi z^2}$ là hàm nguyên, nên tích phân của nó quanh hình chữ nhật có các đỉnh $-R$, $R$, $R + i\xi$ và $-R + i\xi$ bằng $0$ theo định lý Cauchy (@fig:ftr-gaussian). Trên một cạnh đứng $z = \pm R + it$ với $t$ nằm giữa $0$ và $\xi$, $|e^{-\pi z^2}| = e^{-\pi (R^2 - t^2)} \le e^{-\pi (R^2 - \xi^2)}$. Cạnh đó có độ dài $|\xi|$, nên tích phân trên nó dần tới $0$ khi $R \to \infty$. Do đó tích phân trên đường thẳng $\operatorname{Im} z = \xi$ bằng tích phân trên đường thẳng thực, tức là $1$.

Phần 2. Hàm $e^{-\pi |x|^2}$ là tích của các $e^{-\pi x_j^2}$, và $e^{-2\pi i x \cdot \xi}$ là tích của các $e^{-2\pi i x_j \xi_j}$. Theo @thm:fub-fubini và phần 1, biến đổi là tích của các $e^{-\pi \xi_j^2}$, tức là $e^{-\pi |\xi|^2}$. Phần 3 của @prop:ftr-rules với $A = \sqrt{\delta} \, I$ cho biến đổi của $e^{-\pi \delta |x|^2} = e^{-\pi |\sqrt{\delta} x|^2}$.
:::

::: lean thm:ftr-gaussian
:::

::: figure fig:ftr-gaussian {fig=n8-ftr-gaussian width=0.6}
Hình chữ nhật của chứng minh thứ nhất, với $\xi > 0$. Tích phân của $e^{-\pi z^2}$ dọc theo đường thẳng $\operatorname{Im} z = \xi$ từ $-R + i\xi$ đến $R + i\xi$ bằng tích phân dọc theo $[-R, R]$, sai khác phần đóng góp của hai cạnh đứng, mà tích phân trên chúng dần tới $0$.
:::

Chứng minh thứ nhất là chứng minh của @prop:res-gaussian-fourier theo cách chuẩn hóa của tập này. Thật vậy, phép thế $x = \sqrt{\pi} \, t$ trong $\int e^{-x^2} e^{-i\eta x} \, dx = \sqrt{\pi} \, e^{-\eta^2/4}$ với $\eta = 2\sqrt{\pi} \, \xi$ chính là phần 1. N5 Mục 6.5 đã chứng minh mệnh đề đó như một sự kiện mà N8 dùng ngay từ đầu, và phần 1 là chỗ dùng đó.

Chứng minh thứ hai dùng chuỗi lũy thừa và các mômen $M_{2m} = \int x^{2m} e^{-\pi x^2} \, dx$. Tích phân từng phần, với $x e^{-\pi x^2} = -\frac{1}{2\pi} (e^{-\pi x^2})'$, cho $M_{2m} = \frac{2m - 1}{2\pi} M_{2m - 2}$, nên
$$ M_{2m} = \frac{(2m)!}{m! \, (4\pi)^m} , \qquad M_0 = 1 . $$
Khai triển $e^{-2\pi i x \xi}$ thành chuỗi lũy thừa của nó. Tổng của môđun các số hạng nhân với $e^{-\pi x^2}$ là $e^{2\pi |x \xi| - \pi x^2}$, một hàm khả tích, nên ta có thể lấy tích phân từng số hạng (@thm:mct-dominated). Các mômen lẻ bằng $0$, và
$$ \hat f(\xi) = \sum_{m \ge 0} \frac{(-1)^m (2\pi \xi)^{2m}}{(2m)!} M_{2m} = \sum_{m \ge 0} \frac{(-1)^m (4\pi^2 \xi^2)^m}{m! \, (4\pi)^m} = \sum_{m \ge 0} \frac{(-\pi \xi^2)^m}{m!} = e^{-\pi \xi^2} . $$

Chứng minh thứ ba ở lại trên đường thẳng thực. Hàm Gauss là nghiệm của $f' = -2\pi x f$, và @prop:ftr-derivative biến phương trình này thành chính phương trình đó cho $\hat f$, với $\hat f(0) = 1$ (@exr:ftr-gaussian-ode). Tính duy nhất nghiệm của phương trình tuyến tính cho $\hat f = f$.

Một ma trận đối xứng xác định dương $A$ có một căn bậc hai đối xứng xác định dương $B$, và $x \cdot Ax = |Bx|^2$. Khi đó phần 3 của @prop:ftr-rules cho biến đổi của $e^{-\pi x \cdot Ax}$:
$$ \int_{\mathbb{R}^n} e^{-\pi x \cdot Ax} \, e^{-2\pi i x \cdot \xi} \, dx = \frac{1}{\sqrt{\det A}} \, e^{-\pi \xi \cdot A^{-1} \xi} . $$ {#eq:ftr-gaussian-matrix}
Tại $\xi = 0$, đây là @prop:gaussian-integral-rn sau phép thế $x \mapsto x / \sqrt{\pi}$.

Máy tính không có giới hạn ở vô cực. Nó cắt đường thẳng còn một khoảng $[-A, A]$ và thay tích phân bằng một tổng.

::: algorithm alg:ftr-quadrature (Biến đổi bằng công thức hình thang)
1. đầu vào: $f$, một tần số $\xi$, một nửa độ rộng $A$ và số bước $M$
2. đặt $h = 2A / M$ và $x_j = -A + jh$ với $j = 0, \dots, M$
3. trả về $h \sum_{j=0}^{M} w_j f(x_j) e^{-2\pi i x_j \xi}$, với $w_0 = w_M = \frac12$ và các $w_j = 1$ còn lại
:::

```go file=examples/N8/ftrans/ftrans.go region=quadrature
h := 2 * A / float64(M)
var s complex128
for j := 0; j <= M; j++ {
    x := -A + float64(j)*h
    w := h
    if j == 0 || j == M {
        w = h / 2
    }
    s += complex(w*f(x), 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
}
return s
```

Với $e^{-\pi x^2}$, $A = 40$ và $h = 0.001$, thuật toán trả về $0.0432139$ tại $\xi = 1$, tức là $e^{-\pi}$ đúng tới mười hai chữ số thập phân. Phép cắt không mất gì, vì $e^{-\pi \cdot 1600}$ nhỏ hơn độ chính xác rất nhiều. Ở đây công thức hình thang cũng chính xác hơn hẳn sai số thông thường $O(h^2)$ của nó, vì hàm dưới dấu tích phân trơn và nhỏ ở hai đầu mút. Chương 7 giải thích điều này bằng công thức tổng Poisson. Với $e^{-|x|}$, góc tại $0$ đưa sai số trở lại $O(h^2)$ (@exr:ftr-trapezoid).

::: check chk:ftr-gaussian
1. Tìm biến đổi của $e^{-\pi (x - 1)^2 / 4}$ trên $\mathbb{R}$ từ phần 2 của @thm:ftr-gaussian và phần 1 của @prop:ftr-rules.
2. Tính $M_2$ và $M_4$, và đối chiếu chúng với công thức của $M_{2m}$.
3. Tìm biến đổi của $e^{-\pi (x_1^2 + 4 x_2^2)}$ trên $\mathbb{R}^2$ bằng @eq:ftr-gaussian-matrix.
:::
