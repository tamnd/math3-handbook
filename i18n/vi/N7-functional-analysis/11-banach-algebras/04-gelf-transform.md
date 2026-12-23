---
title: "Biến đổi Gelfand"
source: content/N7-functional-analysis/11-banach-algebras/04-gelf-transform.md
source_hash: "6543d687"
translator: agent
reviewed_by: ""
---

Giờ đây mỗi phần tử của $A$ trở thành một hàm liên tục trên không gian compact $\Delta(A)$. Trong mục này $A$ lại là một đại số Banach giao hoán có đơn vị.

::: definition def:gelf-transform (Biến đổi Gelfand)
Với $a \in A$, hàm $\hat{a} \colon \Delta(A) \to \mathbb{C}$, $\hat{a}(\varphi) = \varphi(a)$, được gọi là **biến đổi Gelfand** của phần tử này.
:::

::: lean def:gelf-transform
:::

Với $A = C(K)$, ta đồng nhất $\Delta(A)$ với $K$ theo @prop:gelf-ck-characters. Khi đó $\hat{f}(\delta_s) = f(s)$, nên biến đổi của $f$ chính là $f$.

::: theorem thm:gelf-transform (Các tính chất của biến đổi Gelfand)
1. Mỗi $\hat{a}$ liên tục trên $\Delta(A)$, và $a \mapsto \hat{a}$ là một đồng cấu đại số từ $A$ vào $C(\Delta(A))$, với $\hat{1} = 1$.
2. Miền giá trị của $\hat{a}$ là $\sigma(a)$.
3. $\lVert \hat{a} \rVert_\infty = r(a) \le \lVert a \rVert$.
4. $a$ khả nghịch khi và chỉ khi $\hat{a}$ không có không điểm.
:::

::: proof
Với phần 1, $\hat{a}$ liên tục theo định nghĩa của tôpô yếu-sao. Ánh xạ $a \mapsto \hat{a}$ tuyến tính, $\widehat{a b}(\varphi) = \varphi(a) \varphi(b) = \hat{a}(\varphi) \hat{b}(\varphi)$, và $\hat{1}(\varphi) = \varphi(1) = 1$.

Với phần 2, $\hat{a}(\varphi) = \varphi(a) \in \sigma(a)$ theo @lem:gelf-character-norm. Cho $z \in \sigma(a)$. Khi đó $z - a$ không khả nghịch, và phần 2 của @prop:gelf-maximal cho một đặc trưng với $\varphi(z - a) = 0$, tức là $\hat{a}(\varphi) = z$.

Phần 3 suy ra từ phần 2 và @prop:gelf-radius, còn phần 4 là phần 2 với $z = 0$.
:::

::: lean thm:gelf-transform
:::

Vậy biến đổi này chuyển câu hỏi “$a$ có khả nghịch không?” thành câu hỏi “$\hat{a}$ có triệt tiêu không?”. Biến đổi không nhất thiết là đơn ánh. Chuẩn của $\hat{a}$ có thể nhỏ hơn $\lVert a \rVert$. Bây giờ ta tính biến đổi cho các đại số của Mục 11.2.

## Đại số của đường tròn

::: proposition prop:gelf-l1-characters (Các đặc trưng của $\ell^1(\mathbb{Z})$)
Với $w \in \mathbb{T}$, ánh xạ $\varphi_w(x) = \sum_{n \in \mathbb{Z}} x_n w^n$ là một đặc trưng của $\ell^1(\mathbb{Z})$. Mỗi đặc trưng đều có dạng này, và $w \mapsto \varphi_w$ là một đồng phôi từ $\mathbb{T}$ lên $\Delta(\ell^1(\mathbb{Z}))$.
:::

::: proof
Với $|w| = 1$, chuỗi hội tụ tuyệt đối, và $\varphi_w(x * y) = \varphi_w(x) \varphi_w(y)$ theo cách nhóm số hạng của Mục 11.1, với $w$ thay cho $e^{i t}$. Vậy $\varphi_w$ là một đặc trưng. Cho $\varphi$ là một đặc trưng, và $w = \varphi(e_1)$. Khi đó $|w| \le \lVert e_1 \rVert_1 = 1$ theo @lem:gelf-character-norm. Ngoài ra $e_1 * e_{-1} = e_0$, nên $\varphi(e_{-1}) = 1/w$, và $|1/w| \le 1$. Do đó $|w| = 1$, và $\varphi(e_n) = w^n$ với mỗi $n \in \mathbb{Z}$. Mỗi $x \in \ell^1(\mathbb{Z})$ là tổng $\sum_n x_n e_n$, hội tụ trong $\ell^1(\mathbb{Z})$, và $\varphi$ liên tục. Vậy $\varphi(x) = \sum_n x_n w^n = \varphi_w(x)$.

Ánh xạ $w \mapsto \varphi_w$ là đơn ánh, vì $\varphi_w(e_1) = w$. Nó liên tục đối với tôpô yếu-sao, vì mỗi $w \mapsto \varphi_w(x)$ là một giới hạn đều của các đa thức theo $w$ và $1/w$ trên $\mathbb{T}$. Một song ánh liên tục từ không gian compact $\mathbb{T}$ lên không gian Hausdorff $\Delta(\ell^1(\mathbb{Z}))$ là một đồng phôi (@thm:tcpt-homeomorphism).
:::

::: lean prop:gelf-l1-characters
:::

@fig:gelf-circle vẽ một đặc trưng như một điểm $w$ của đường tròn. Các giá trị $\varphi(e_n) = w^n$ xác định mọi giá trị khác.

::: figure fig:gelf-circle {fig=n7-gelf-circle width=0.5}
Một đặc trưng $\varphi$ của $\ell^1(\mathbb{Z})$ là điểm $w = \varphi(e_1)$ của đường tròn đơn vị. Các lũy thừa $w^n = \varphi(e_n)$ với $n = 1, \dots, 5$ đi vòng quanh đường tròn, và $w^{-1} = \varphi(e_{-1})$ là ảnh đối xứng của $w$.
:::

Với $w = e^{i t}$, biến đổi của $x$ là $\hat{x}(\varphi_{e^{i t}}) = \sum_n x_n e^{i n t}$. Vậy biến đổi Gelfand của $\ell^1(\mathbb{Z})$ là chuỗi Fourier, và $\Delta(\ell^1(\mathbb{Z}))$ là đường tròn mà chuỗi sống trên đó. Theo phần 2 của @thm:gelf-transform, phổ của $x$ là miền giá trị của chuỗi Fourier của nó. @fig:gelf-transform minh họa một ví dụ.

::: figure fig:gelf-transform {fig=n7-gelf-transform width=0.95}
Bên trái: phần tử $x = e_1 + \frac12 e_{-2}$ của $\ell^1(\mathbb{Z})$. Bên phải: miền giá trị của biến đổi $e^{i t} + \frac12 e^{-2 i t}$ của nó trong mặt phẳng phức, chính là $\sigma(x)$. Đường cong quấn quanh $0$, nhưng không đi qua $0$, nên $x$ khả nghịch.
:::

Phổ trong hình là đường cong, không phải miền bên trong nó. Vì $|e^{i t} + \frac12 e^{-2 i t}| = |e^{3 i t} + \frac12| \ge \frac12$, biến đổi không có không điểm.

## Bổ đề Wiener

::: theorem thm:gelf-wiener (Bổ đề Wiener)
Cho $f(t) = \sum_n c_n e^{i n t}$ với $\sum_n |c_n| < \infty$, và giả sử $f(t) \ne 0$ với mỗi $t \in \mathbb{R}$. Khi đó $1/f(t) = \sum_n d_n e^{i n t}$ với $\sum_n |d_n| < \infty$.
:::

::: proof
Cho $x = (c_n) \in \ell^1(\mathbb{Z})$. Theo @prop:gelf-l1-characters, mỗi đặc trưng là $\varphi_{e^{i t}}$ với một $t$ nào đó, và $\hat{x}(\varphi_{e^{i t}}) = f(t) \ne 0$. Theo phần 4 của @thm:gelf-transform, $x$ có một nghịch đảo $y = (d_n)$ trong $\ell^1(\mathbb{Z})$. Đặt $g(t) = \sum_n d_n e^{i n t}$. Theo @eq:gelf-product, $f g$ là chuỗi của $x * y = e_0$, nên $f g = 1$ và $g = 1/f$.
:::

::: lean thm:gelf-wiener
:::

Chứng minh không hề ước lượng một hệ số nào của $1/f$. Toàn bộ công việc nằm ở định lý Gelfand-Mazur, ở bổ đề Zorn, và ở việc mô tả các đặc trưng.

## Tính các hệ số

Bổ đề cho $\sum_n |d_n| < \infty$, và chính điều này làm cho các hệ số của $1/f$ tính được. Lấy mẫu $1/f$ tại $N$ điểm $t_j = 2 \pi j / N$, và đặt
$$ \tilde{d}_n = \frac{1}{N} \sum_{j = 0}^{N - 1} \frac{e^{-i n t_j}}{f(t_j)} = \sum_{m \in \mathbb{Z}} d_{n + m N} . $$
Với đẳng thức thứ hai, viết $1/f(t_j) = \sum_k d_k e^{i k t_j}$, một chuỗi hội tụ tuyệt đối, và dùng sự kiện $\frac{1}{N} \sum_j e^{i (k - n) t_j}$ bằng $1$ nếu $N$ chia hết $k - n$ và bằng $0$ trong trường hợp ngược lại. Vậy với $|n| < N/2$, sai số $|\tilde{d}_n - d_n|$ nhiều nhất là $\sum_{|k| > N/2} |d_k|$, và nó dần tới $0$ khi $N \to \infty$.

::: algorithm alg:gelf-inverse (Các hệ số của $1/f$)
1. cho hữu hạn các hệ số khác không $c_n$ của $f$, và một lũy thừa của hai $N$
2. với $j = 0, \dots, N - 1$, tính $f(t_j)$; nếu có $|f(t_j)| < 10^{-12}$, báo rằng $f$ có một không điểm
3. áp dụng biến đổi Fourier nhanh cho các giá trị $1/f(t_j)$, và chia cho $N$
4. trả về $\tilde{d}_n$ với $-N/2 < n \le N/2$
:::

```go file=examples/N7/gelfand/gelfand.go region=inverse
a := make([]complex128, n)
for j := range n {
    t := 2 * math.Pi * float64(j) / float64(n)
    f := complex(0, 0)
    for k, c := range x.C {
        f += complex(c, 0) * cmplx.Exp(complex(0, float64(x.Lo+k)*t))
    }
    if cmplx.Abs(f) < 1e-12 {
        return nil, ErrZero
    }
    a[j] = 1 / f
}
fft(a)
c := make([]complex128, n)
for m := -n/2 + 1; m <= n/2; m++ {
    c[m+n/2-1] = a[(m+n)%n] / complex(float64(n), 0)
}
return c, nil
```

Tích của hai dãy hữu hạn lấy từ @eq:gelf-product, và nó dùng để kiểm tra kết quả.

::: algorithm alg:gelf-convolution (Tích của hai dãy hữu hạn)
1. cho $x_n$ với $p \le n < p + k$ và $y_m$ với $q \le m < q + l$
2. đặt $z_n = 0$ với $p + q \le n < p + q + k + l - 1$
3. với mỗi cặp $(n, m)$, cộng $x_n y_m$ vào $z_{n + m}$
4. trả về $z$
:::

```go file=examples/N7/gelfand/gelfand.go region=convolution
z := Seq{Lo: x.Lo + y.Lo, C: make([]float64, len(x.C)+len(y.C)-1)}
for i, a := range x.C {
    for j, b := range y.C {
        z.C[i+j] += a * b
    }
}
return z
```

Với $f = 2 + \cos t$ và $N = 64$, các giá trị $\tilde{d}_n$ khớp với @eq:gelf-two-plus-cos tới sai số $10^{-12}$.

## Đĩa

Trên đại số con $\ell^1(\mathbb{N})$ có nhiều đặc trưng hơn, vì $e_1$ không có nghịch đảo ở đó.

::: proposition prop:gelf-disc (Các đặc trưng của $\ell^1(\mathbb{N})$ và của đại số đĩa)
1. Với $w \in \overline{\mathbb{D}}$, ánh xạ $\varphi_w(x) = \sum_{n \ge 0} x_n w^n$ là một đặc trưng của $\ell^1(\mathbb{N})$. Mỗi đặc trưng đều có dạng này, và $w \mapsto \varphi_w$ là một đồng phôi từ $\overline{\mathbb{D}}$ lên $\Delta(\ell^1(\mathbb{N}))$.
2. Các đặc trưng của $\mathcal{A}(\mathbb{D})$ là các phép lấy giá trị $f \mapsto f(w)$ tại các điểm $w \in \overline{\mathbb{D}}$, và cùng ánh xạ đó là một đồng phôi từ $\overline{\mathbb{D}}$ lên $\Delta(\mathcal{A}(\mathbb{D}))$.
:::

::: proof
Với phần 1, chuỗi hội tụ tuyệt đối khi $|w| \le 1$, và $\varphi_w$ nhân tính như trong @prop:gelf-l1-characters. Cho $\varphi$ là một đặc trưng, và $w = \varphi(e_1)$. Khi đó $|w| \le 1$, $\varphi(e_n) = w^n$ với $n \ge 0$, và $\varphi = \varphi_w$ theo tính liên tục. Phần còn lại như trong @prop:gelf-l1-characters, với $\overline{\mathbb{D}}$ thay cho $\mathbb{T}$.

Với phần 2, phép lấy giá trị tại $w \in \overline{\mathbb{D}}$ là một đặc trưng. Cho $\varphi$ là một đặc trưng, và $w = \varphi(u)$ với hàm $u(z) = z$. Khi đó $|w| \le \lVert u \rVert_\infty = 1$, và $\varphi(p) = p(w)$ với mỗi đa thức $p$. Mỗi $f \in \mathcal{A}(\mathbb{D})$ là một giới hạn đều của các đa thức $p_k$, và $\varphi$ liên tục, nên $\varphi(f) = \lim p_k(w) = f(w)$. Ánh xạ là đơn ánh, vì giá trị tại $u$ là $w$. Nó liên tục theo @prop:wtop-dirac với $K = \overline{\mathbb{D}}$, vì phép thu hẹp lên $\mathcal{A}(\mathbb{D})$ bảo toàn sự hội tụ yếu-sao. Áp dụng @thm:tcpt-homeomorphism.
:::

::: lean prop:gelf-disc
:::

Vậy $e_1$ có phổ $\mathbb{T}$ trong $\ell^1(\mathbb{Z})$ và $\overline{\mathbb{D}}$ trong $\ell^1(\mathbb{N})$. Tổng quát, với $x \in \ell^1(\mathbb{N})$, biến đổi là chuỗi lũy thừa $\hat{x}(w) = \sum_n x_n w^n$ trên đĩa đóng. Miền giá trị của nó là phổ của $x$ trong $\ell^1(\mathbb{N})$. Trong $\ell^1(\mathbb{Z})$, chỉ các giá trị trên đường tròn được tính. @fig:gelf-disc minh họa một phần tử có phổ thay đổi theo cách này.

::: figure fig:gelf-disc {fig=n7-gelf-disc width=0.95}
Bên trái: các đường tròn bán kính $\frac14$, $\frac12$, $\frac34$ và $1$ trong đĩa đóng. Bên phải: ảnh của chúng qua biến đổi $\hat{x}(w) = w + 0.4 w^2$ của $x = e_1 + 0.4 e_2 \in \ell^1(\mathbb{N})$. Miền tô bóng là phổ của $x$ trong $\ell^1(\mathbb{N})$. Phổ của nó trong $\ell^1(\mathbb{Z})$ chỉ là đường cong ngoài cùng.
:::

Trong hình, $\hat{x}(0) = 0$, nên $x$ không khả nghịch trong $\ell^1(\mathbb{N})$. Trên đường tròn, $|w + 0.4 w^2| = |1 + 0.4 w| \ge 0.6$, nên $x$ khả nghịch trong $\ell^1(\mathbb{Z})$.

::: check chk:gelf-transform
1. Tìm $\sigma(x)$ trong $\ell^1(\mathbb{Z})$ với $x = e_1 + e_{-1}$.
2. Phần tử $e_0 + e_1 + e_2$ có khả nghịch trong $\ell^1(\mathbb{Z})$ không?
3. Cho $x \in \ell^1(\mathbb{N})$ với $x_n \ge 0$ với mỗi $n$. Chứng minh rằng $r(x) = \lVert x \rVert_1$.
:::
