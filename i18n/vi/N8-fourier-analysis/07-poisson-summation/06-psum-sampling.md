---
title: "Định lý lấy mẫu"
source: content/N8-fourier-analysis/07-poisson-summation/06-psum-sampling.md
source_hash: "83cba95f"
translator: agent
reviewed_by: ""
---

Một micrô tạo ra một hàm của thời gian, và một máy tính lưu một danh sách các số. Khi nào danh sách xác định được hàm? Con người không nghe được tần số nào trên khoảng $20000$ héc. Như vậy là đủ: một hàm có các tần số bị chặn được xác định bởi các giá trị của nó tại các điểm đủ gần nhau.

## Các hàm có băng tần giới hạn

Trong mục này $f \in L^2(\mathbb{R})$, và $\hat f$ là biến đổi $\mathcal{F} f$ của nó (@def:plch-transform-l2). Theo @thm:plch-plancherel $\lVert \hat f \rVert_2 = \lVert f \rVert_2$, và $\hat f$ trùng với tích phân khi $f \in L^1 \cap L^2$.

::: definition def:psum-band-limited (Hàm có băng tần giới hạn)
Cho $W > 0$. Một hàm $f \in L^2(\mathbb{R})$ là **hàm có băng tần giới hạn** trong $[-\frac W2, \frac W2]$ nếu $\hat f(\xi) = 0$ với hầu hết mọi $\xi$ có $|\xi| > \frac W2$. Tốc độ gọi là **tốc độ Nyquist** của $f$ là số $W \ge 0$ nhỏ nhất có tính chất này.
:::

::: lean def:psum-band-limited
:::

Tốc độ Nyquist bằng hai lần tần số cao nhất trong $f$, và nó đếm số mẫu trên một đơn vị thời gian. Ta dùng cùng từ này cho một tổng hữu hạn các sóng $\cos 2\pi\nu x$ và $\sin 2\pi\nu x$. Một tổng như vậy không nằm trong $L^2(\mathbb{R})$, nhưng có thể đọc ra các tần số của nó, và tốc độ Nyquist của nó bằng hai lần tần số lớn nhất.

Một hàm có băng tần giới hạn thì trơn, sai khác một thay đổi trên một tập có độ đo không. Theo bất đẳng thức Cauchy-Schwarz $\int |\hat f| \le \sqrt W \, \lVert \hat f \rVert_2$, nên $\hat f$ khả tích. Theo @thm:plch-plancherel khi đó biến đổi ngược được cho bởi tích phân, và
$$ f(x) = \int_{-W/2}^{W/2} \hat f(\xi) \, e^{2\pi i x\xi} \, d\xi $$ {#eq:psum-band-inverse}
với hầu hết mọi $x$. Vế phải liên tục theo $x$, và ta luôn lấy $f$ là hàm liên tục này. Khi đó các giá trị của nó tại từng điểm có nghĩa, và
$$ |f(x)| \le \sqrt W \, \lVert f \rVert_2 \qquad (x \in \mathbb{R}) . $$ {#eq:psum-band-sup}
Ngoài hàm $0$ ra, không có hàm nào vừa có băng tần giới hạn vừa bằng không bên ngoài một khoảng bị chặn. Tích phân @eq:psum-band-inverse định nghĩa một hàm nguyên của $x \in \mathbb{C}$, không thể triệt tiêu trên một khoảng (@thm:cif-identity).

## Định lý

Viết
$$ \operatorname{sinc}(u) = \frac{\sin \pi u}{\pi u}, \qquad \operatorname{sinc}(0) = 1 . $$
Nó là $1$ tại $0$ và $0$ tại mọi số nguyên khác. Theo @ex:ftr-four và @thm:plch-plancherel, $\operatorname{sinc}$ có biến đổi $\mathbf{1}_{[-1/2, 1/2]}$ trong $L^2(\mathbb{R})$.

::: theorem thm:psum-sampling (Định lý lấy mẫu) {lean="none: Mathlib has no band-limited functions and no sampling theorem"}
Cho $f \in L^2(\mathbb{R})$ có băng tần giới hạn trong $[-\frac W2, \frac W2]$ và liên tục. Khi đó
$$ f(x) = \sum_{n \in \mathbb{Z}} f\Big( \frac nW \Big) \operatorname{sinc}(Wx - n) \qquad (x \in \mathbb{R}) . $$ {#eq:psum-sampling}
Chuỗi hội tụ tuyệt đối tại mọi $x$, và các tổng riêng của nó trên $|n| \le N$ hội tụ tới $f$ đều trên $\mathbb{R}$ và trong $L^2(\mathbb{R})$. Hơn nữa
$$ \sum_{n \in \mathbb{Z}} \Big| f\Big( \frac nW \Big) \Big|^2 = W \int_{-\infty}^{\infty} |f(x)|^2 \, dx . $$ {#eq:psum-sampling-energy}
:::

::: proof
Cho $B = [-\frac W2, \frac W2]$ và $e_n(\xi) = e^{-2\pi i n\xi/W}$ với $n \in \mathbb{Z}$. Theo @thm:hilb-trig-complete và một phép đổi thang, các hàm $W^{-1/2} e_n$ tạo thành một hệ trực chuẩn đầy đủ trong $L^2(B)$. Theo @eq:psum-band-inverse,
$$ \int_B \hat f(\xi) \, \overline{e_n(\xi)} \, d\xi = \int_B \hat f(\xi) e^{2\pi i n\xi/W} \, d\xi = f\Big( \frac nW \Big) . $$
Vậy chuỗi Fourier của $\hat f$ trên $B$ là
$$ \hat f = \frac1W \sum_{n \in \mathbb{Z}} f\Big( \frac nW \Big) e_n \quad \text{trong } L^2(B) , $$ {#eq:psum-band-series}
và đẳng thức Parseval (@thm:hilb-parseval) cho $\lVert \hat f \rVert_2^2 = \frac1W \sum_n |f(\frac nW)|^2$. Với $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ đây là @eq:psum-sampling-energy.

Biến đổi ngược của $\frac1W e_n \mathbf{1}_B$ là $\frac1W \int_B e^{2\pi i (x - n/W) \xi} \, d\xi = \operatorname{sinc}(Wx - n)$. Cho $f_N$ là tổng riêng của @eq:psum-sampling trên $|n| \le N$. Khi đó $\hat f_N$ là tổng riêng của @eq:psum-band-series trên $B$, và $0$ bên ngoài $B$. Vậy $f - f_N$ có băng tần giới hạn trong $B$ và liên tục, và $\lVert f - f_N \rVert_2 = \lVert \hat f - \hat f_N \rVert_2 \to 0$. Theo @eq:psum-band-sup, $\sup_x |f(x) - f_N(x)| \le \sqrt W \, \lVert f - f_N \rVert_2 \to 0$.

Để có sự hội tụ tuyệt đối, cố định $x$. Số $\operatorname{sinc}(Wx - n)$ là $\frac{1}{W}\int_B e^{2\pi i x\xi} e_n(\xi) \, d\xi$, một hệ số của một hàm có môđun $1$ trên $B$. Đẳng thức Parseval cho
$$ \sum_{n \in \mathbb{Z}} \operatorname{sinc}(Wx - n)^2 = 1 . $$ {#eq:psum-sinc-squares}
Với @eq:psum-sampling-energy và bất đẳng thức Cauchy-Schwarz, $\sum_n |f(\frac nW) \operatorname{sinc}(Wx - n)| < \infty$.
:::

Đẳng thức @eq:psum-sampling là **định lý lấy mẫu**. Nó nói rằng $W$ mẫu trên một đơn vị thời gian là đủ. Trong @fig:psum-sampling mỗi số hạng là một bản sao của $\operatorname{sinc}$, co giãn để khớp với một mẫu, và nó bằng $0$ tại mọi điểm lấy mẫu khác.

::: figure fig:psum-sampling {fig=n8-psum-sampling width=0.9}
Một hàm $f$ (nét liền) có băng tần giới hạn trong $[-\frac12, \frac12]$, nên $W = 1$, với các mẫu của nó tại các số nguyên. Các mẫu khác không duy nhất của nó là $f(-1) = 0.5$, $f(0) = 1$, $f(1) = -0.6$ và $f(2) = 0.8$. Nét đứt: các số hạng $f(n) \operatorname{sinc}(x - n)$ với $n = 0, 1, 2$.
:::

## Tính với hữu hạn mẫu

Trong thực hành tổng dừng ở $|n| \le N$. Theo @eq:psum-sinc-squares và bất đẳng thức Cauchy-Schwarz, sai số tại mọi $x$ thỏa mãn
$$ |f(x) - f_N(x)| \le \Big( \sum_{|n| > N} \Big| f\Big( \frac nW \Big) \Big|^2 \Big)^{1/2} . $$ {#eq:psum-truncation}

::: algorithm alg:psum-sampling (Dựng lại từ các mẫu)
1. đầu vào: $W$, các mẫu $a_n = f(\frac nW)$ với $|n| \le N$, và một điểm $x$.
2. tính $u = Wx$. Nếu $u$ là một số nguyên với $|u| \le N$, trả về $a_u$.
3. cộng các số $a_n \operatorname{sinc}(u - n)$ với $|n| \le N$.
4. trả về: tổng, với sai số không quá @eq:psum-truncation.
:::

```go file=examples/N8/poisson/poisson.go region=sampling
N := len(a) / 2
u := W * x
if u == math.Trunc(u) && math.Abs(u) <= float64(N) {
    return a[int(u)+N]
}
s := 0.0
for n := -N; n <= N; n++ {
    s += a[n+N] * Sinc(u-float64(n))
}
return s
```

::: example ex:psum-sampling
Cho $f(x) = \frac12 \operatorname{sinc}(\frac x2)^2$. Hàm tam giác $\Lambda$ và $\operatorname{sinc}^2$ là biến đổi của nhau, nên $\hat f(\xi) = \Lambda(2\xi)$. Hàm này bằng $0$ với $|\xi| > \frac12$, và $W = 1$. Các mẫu là $f(0) = \frac12$, $f(n) = \frac{2}{\pi^2 n^2}$ với $n$ lẻ, và $0$ với các $n$ chẵn khác. Tại $x = \frac12$ các số hạng $n = 0, 1, -1$ cho $0.318310 + 0.129006 - 0.043002 = 0.404314$, trong khi $f(\frac12) = \frac{4}{\pi^2} = 0.405285$. Sai số là $0.00097$, và cận @eq:psum-truncation là $0.0347$. Với $N = 9$ sai số là $1.1 \cdot 10^{-5}$.
:::

@fig:psum-truncation cho thấy sai số giảm chậm khi các mẫu giảm chậm. Nếu $W$ lớn hơn tốc độ Nyquist, khoảng trống trong phổ cho phép dùng một nhân giảm nhanh hơn $\operatorname{sinc}$ (@exr:psum-oversampling).

::: figure fig:psum-truncation {fig=n8-psum-truncation width=0.85}
Sai số lớn nhất $|f(x) - f_N(x)|$ trên một lưới có bước $0.05$ (các chấm) và cận @eq:psum-truncation (các đường) theo $N$, trên các thang lôgarit, với $W = 1$. Cặp trên: $f(x) = \operatorname{sinc}(x - \frac12)$, có các mẫu giảm như $\frac1n$. Cặp dưới: $f(x) = \frac12 \operatorname{sinc}(\frac x2)^2$, có các mẫu giảm như $\frac{1}{n^2}$. Các cận giảm như $N^{-1/2}$ và $N^{-3/2}$.
:::

## Lấy mẫu quá chậm

Khi $f$ không có băng tần giới hạn, hoặc $W$ quá nhỏ, công thức tổng Poisson cho biết các mẫu chứa gì.

::: corollary cor:psum-aliasing (Sự gập các tần số) {lean="none: Mathlib has Poisson summation for Schwartz functions but not under the decay hypotheses of the book"}
Cho $f$ thỏa mãn các giả thiết của @thm:psum-poisson, và cho $W > 0$. Khi đó với mọi $\xi$ thực
$$ \sum_{k \in \mathbb{Z}} \hat f(\xi + kW) = \frac1W \sum_{n \in \mathbb{Z}} f\Big( \frac nW \Big) e^{-2\pi i n\xi/W} . $$ {#eq:psum-folding}
Chuỗi lấy mẫu $Sf(x) = \sum_n f(\frac nW) \operatorname{sinc}(Wx - n)$ thỏa mãn
$$ |f(x) - Sf(x)| \le 2 \int_{|\xi| > W/2} |\hat f(\xi)| \, d\xi \qquad (x \in \mathbb{R}) . $$ {#eq:psum-aliasing-bound}
:::

::: proof
Cố định $\xi$ và cho $g(x) = \frac1W f(\frac xW) e^{-2\pi i \xi x/W}$. Theo @prop:ftr-rules, $\hat g(\eta) = \hat f(W\eta + \xi)$. Cả hai hàm thỏa mãn các cận có dạng @eq:psum-decay, nên @eq:psum-poisson-zero đúng cho $g$. Đây là @eq:psum-folding.

Cả hai chuỗi trong @eq:psum-folding hội tụ đều với $\xi \in B = [-\frac W2, \frac W2]$. Nhân với $e^{2\pi i x\xi}$ và lấy tích phân trên $B$. Vế phải cho $Sf(x)$, theo tích phân cho $\operatorname{sinc}$ trong chứng minh trước. Vế trái cho
$$ Sf(x) = \sum_{k \in \mathbb{Z}} \int_B \hat f(\xi + kW) e^{2\pi i x\xi} \, d\xi . $$
Theo @thm:ftr-inversion, $f(x) = \int \hat f(\eta) e^{2\pi i x\eta} \, d\eta$. Cắt đường thẳng thành các khoảng $B + kW$ và đặt $\eta = \xi + kW$:
$$ f(x) - Sf(x) = \sum_{k \ne 0} \int_B \hat f(\xi + kW) \big( e^{2\pi i k W x} - 1 \big) e^{2\pi i x\xi} \, d\xi . $$
Số hạng $k = 0$ đã mất, và thừa số trong ngoặc có môđun không quá $2$.
:::

Các mẫu với tốc độ $W$ không thể phân biệt tần số $\xi$ với $\xi + kW$. Chúng chỉ xác định tổng của $\hat f$ trên mọi tần số này, và chuỗi $Sf$ đặt cả tổng vào tần số nằm trong $[-\frac W2, \frac W2]$. Các tần số cao bị gập lại vào băng tần và hiện ra như các tần số thấp. @fig:psum-aliasing cho thấy hai hàm sin.

::: figure fig:psum-aliasing {fig=n8-psum-aliasing width=0.9}
Các sóng $\sin 2\pi x$ (nét liền) và $\sin 10\pi x$ (nét đứt), với các tần số $1$ và $5$, được lấy mẫu $W = 4$ lần trên một đơn vị. Vì $5 = 1 + W$, hai sóng trùng nhau tại mọi điểm lấy mẫu $\frac n4$.
:::

Không thể hạ tốc độ Nyquist xuống. Nếu $W' < W$, chọn $\varepsilon > 0$ với $W' + 2\varepsilon < W$ và một hàm $g \ne 0$ có băng tần giới hạn trong $[-\varepsilon, \varepsilon]$. Khi đó $f(x) = g(x) \sin(\pi W' x)$ có băng tần giới hạn trong $[-\frac W2, \frac W2]$. Mọi mẫu $f(\frac{n}{W'})$ của nó bằng $0$, và $f \ne 0$.

Biên của băng tần cần được xử lý cẩn thận. Sóng $\sin(\pi W x)$ có tần số $\frac W2$, và mọi mẫu của nó tại các điểm $\frac nW$ bằng $0$. Điều này không mâu thuẫn với @thm:psum-sampling, vì một hàm sin không nằm trong $L^2(\mathbb{R})$. Với các tổng của các sóng, tốc độ phải lớn hơn hẳn hai lần tần số cao nhất (@exr:psum-sine-own).

::: check chk:psum-sampling
1. Một tín hiệu không có tần số nào trên $3400$ héc. @thm:psum-sampling đòi hỏi bao nhiêu mẫu mỗi giây?
2. Một sóng có tần số $7$ được lấy mẫu $10$ lần mỗi giây. Tần số nào trong $[-5, 5]$ có cùng các mẫu?
3. Cho $f(x) = \operatorname{sinc}(x)^2$. Tìm tốc độ Nyquist của nó, và dùng @eq:psum-sampling-energy để tính $\int \operatorname{sinc}(x)^4 \, dx$.
:::
