---
title: Chuỗi Wiener
source: content/P4-stochastic-processes/10-brownian-construction/06-bmc-wiener-series.md
source_hash: "c68b2547"
translator: agent
reviewed_by: ""
---

Trước hết hãy cố định điểm cuối. Với một chuyển động Brown $B$ trên $[0, 1]$, biến $\xi_0 = B_1$ có phân phối chuẩn, và $B_t - t B_1$ bắt đầu và kết thúc tại $0$. Một quỹ đạo như vậy là một sợi dây có hai đầu cố định, và ta khai triển nó theo các hàm sin $\sin(k \pi t)$. Bây giờ ta đi theo chiều ngược lại. Ta bắt đầu từ các hệ số chuẩn độc lập và chứng minh rằng tổng là một chuyển động Brown.

::: theorem thm:bmc-wiener-series (Chuỗi Wiener) {lean="none: sự hội tụ đều của chuỗi ngẫu nhiên cần một cận theo phương pháp chaining, mà Lean chưa có"}
Cho $\xi_0, \xi_1, \xi_2, \ldots$ là các biến $N(0, 1)$ độc lập. Hầu chắc chắn chuỗi
$$ B_t = \xi_0 t + \sqrt2 \sum_{k=1}^{\infty} \xi_k \, \frac{\sin(k \pi t)}{k \pi} $$ {#eq:bmc-wiener-series}
hội tụ đều theo $t \in [0, 1]$. Tổng của nó, với $B_t = 0$ với mọi $t$ khi chuỗi không hội tụ đều, là một chuyển động Brown trên $[0, 1]$ có mọi quỹ đạo liên tục.
:::

Tổng @eq:bmc-wiener-series là **chuỗi Wiener**. Các hệ số của nó có cỡ $1/k$, và $\sum 1/k = \infty$. Vậy tiêu chuẩn M không áp dụng được, và chứng minh phải dùng việc các số hạng là ngẫu nhiên và triệt tiêu lẫn nhau.

::: lemma lem:bmc-sine-complete (Các hàm sin nhận ra mọi hàm liên tục) {lean="none: chứng minh cần tính đầy đủ của hệ hàm sin, suy từ cơ sở Fourier trên AddCircle bằng thác triển lẻ, mà Lean chưa có"}
Cho $f$ liên tục trên $[0, 1]$ với $f(0) = f(1) = 0$. Nếu $\int_0^1 f(t) \sin(k \pi t) \, dt = 0$ với mọi $k \ge 1$, thì $f = 0$.
:::

::: proof
Mở rộng $f$ thành một hàm lẻ trên $[-1, 1]$ rồi thành một hàm trên $\mathbb{R}$ tuần hoàn chu kỳ $2$. Hàm thu được liên tục, vì $f(0) = f(1) = 0$. Theo giả thiết, nó trực giao trên $[-1, 1]$ với mỗi $\sin(k \pi t)$, và nó trực giao với hằng số và với mỗi $\cos(k \pi t)$ vì nó là hàm lẻ. Vậy $\int_{-1}^1 f p \, dt = 0$ với mỗi đa thức lượng giác $p$ chu kỳ $2$. Theo @cor:sw-trigonometric với $\theta = \pi t$, có các đa thức thực $p_n$ như vậy với $p_n \to f$ đều. Do đó $\int_{-1}^1 f^2 \, dt = \lim_n \int_{-1}^1 f p_n \, dt = 0$, và $f = 0$.
:::

::: lemma lem:bmc-sine-covariance (Hiệp phương sai dưới dạng một chuỗi sin)
Với $s, t \in [0, 1]$,
$$ st + 2 \sum_{k=1}^\infty \frac{\sin(k \pi s) \sin(k \pi t)}{k^2 \pi^2} = \min(s, t) . $$ {#eq:bmc-sine-covariance}
:::

::: proof
Cố định $s$ và cho $g(t) = \min(s, t) - st$. Hàm này liên tục với $g(0) = g(1) = 0$, có hệ số góc $1 - s$ trên $[0, s]$ và hệ số góc $-s$ trên $[s, 1]$. Tích phân từng phần trên cả hai đoạn. Các số hạng tại $s$ sinh ra từ $g$ triệt tiêu nhau, và
$$ \int_0^1 g(t) \sin(k \pi t) \, dt = \frac{1}{k \pi} \int_0^1 g'(t) \cos(k \pi t) \, dt = \frac{(1 - s) \sin(k \pi s) + s \sin(k \pi s)}{k^2 \pi^2} = \frac{\sin(k \pi s)}{k^2 \pi^2} . $$
Chuỗi $h(t) = 2 \sum_k \sin(k \pi s) \sin(k \pi t) / (k \pi)^2$ hội tụ đều theo tiêu chuẩn M, nên $h$ liên tục, với $h(0) = h(1) = 0$. Ta có thể tích phân nó từng số hạng. Vì $\int_0^1 \sin(j \pi t) \sin(k \pi t) \, dt$ bằng $\frac12$ khi $j = k$ và bằng $0$ trong các trường hợp khác, $h$ có cùng các tích phân với các hàm sin như $g$. Theo @lem:bmc-sine-complete, $g = h$.
:::

::: lean lem:bmc-sine-covariance
:::

::: proof (Chứng minh của @thm:bmc-wiener-series)
*Bước 1: các khối.* Với $m$ thỏa $2^n \le m < 2^{n+1}$, cho
$$ P_{n,m}(t) = \sqrt2 \sum_{k = 2^n}^{m} \xi_k \, \frac{\sin(k \pi t)}{k \pi} , \qquad \lVert P_{n,m} \rVert = \sup_{0 \le t \le 1} \lvert P_{n,m}(t) \rvert . $$
Mỗi tổng riêng của chuỗi trong @eq:bmc-wiener-series là tổng của các khối đầy đủ $P_{n, 2^{n+1} - 1}$ và của một $P_{n,m}$. Vậy chỉ cần chứng minh rằng hầu chắc chắn
$$ \sum_{n=0}^\infty \; \max_{2^n \le m < 2^{n+1}} \lVert P_{n,m} \rVert < \infty . $$ {#eq:bmc-blocks}
Khi đó các tổng riêng tạo thành một dãy Cauchy đều, và giới hạn liên tục.

*Bước 2: cực đại trên một lưới.* Cho $G_n = \{j 4^{-n} : 0 \le j \le 4^n\}$. Biến $P_{n,m}(t)$ có phân phối chuẩn với kỳ vọng $0$ và phương sai
$$ 2 \sum_{k=2^n}^m \frac{\sin^2(k \pi t)}{k^2 \pi^2} \le 2 \cdot 2^n \cdot \frac{1}{4^n \pi^2} \le \frac{2^{-n}}{4} . $$
Vậy $P_{n,m}(t) = \sigma Z$ với một biến chuẩn tắc $Z$ và $\sigma \le 2^{-n/2}/2$. Với $x \ge 1$, cận đuôi Gauss (@prop:brown-gaussian-tail) cho $\mathbb{P}(\lvert Z \rvert \ge x) \le e^{-x^2/2}$. Với mức $2^{-n/4}$ ta có $x \ge 2 \cdot 2^{n/4}$, nên $\mathbb{P}(\lvert P_{n,m}(t) \rvert \ge 2^{-n/4}) \le e^{-2 \cdot 2^{n/2}}$. Có $2^n$ giá trị của $m$ và $4^n + 1$ điểm lưới, nên
$$ \mathbb{P}\Big( \max_m \max_{t \in G_n} \lvert P_{n,m}(t) \rvert \ge 2^{-n/4} \Big) \le 2^n (4^n + 1) \, e^{-2 \cdot 2^{n/2}} . $$ {#eq:bmc-block-tail}
Các số này có tổng hữu hạn. Theo bổ đề Borel-Cantelli thứ nhất (@thm:borel-cantelli-first), hầu chắc chắn cực đại trong @eq:bmc-block-tail nhỏ hơn $2^{-n/4}$ với mọi $n$ đủ lớn.

*Bước 3: giữa các điểm lưới.* Đạo hàm của $P_{n,m}$ là $\sqrt2 \sum_k \xi_k \cos(k \pi t)$. Vậy $\lvert P_{n,m}' \rvert \le R_n = \sqrt2 \sum_{k = 2^n}^{2^{n+1} - 1} \lvert \xi_k \rvert$ với mọi $m$ và $t$. Mỗi $t$ có một điểm lưới cách nó không quá $4^{-n}$, do đó
$$ \max_m \lVert P_{n,m} \rVert \le \max_m \max_{t \in G_n} \lvert P_{n,m}(t) \rvert + 4^{-n} R_n . $$
Vì $\mathbb{E} \lvert \xi_k \rvert \le 1$, ta có $\mathbb{E}[4^{-n} R_n] \le \sqrt2 \cdot 2^{-n}$. Vậy $\sum_n 4^{-n} R_n$ có kỳ vọng hữu hạn, và nó hữu hạn hầu chắc chắn. Cùng với Bước 2, điều này chứng minh @eq:bmc-blocks.

*Bước 4: phân phối.* Tập nơi các tổng riêng $S_n$ của chuỗi hội tụ đều là một biến cố. Lý do là cận trên đúng theo $t$ của một hàm liên tục bằng cận trên đúng theo các $t$ hữu tỉ. Vậy $B_t$ là một biến ngẫu nhiên. Cho $t_1, \ldots, t_l \in [0, 1]$ và $a_1, \ldots, a_l \in \mathbb{R}$. Biến $\sum_i a_i S_n(t_i)$ có phân phối chuẩn hoặc là hằng số, với kỳ vọng $0$, và phương sai của nó dần tới $v = \sum_{i,j} a_i a_j \min(t_i, t_j)$ theo @lem:bmc-sine-covariance. Vậy hàm đặc trưng của nó tại $u$ dần tới $e^{-v u^2/2}$. Bản thân biến này hội tụ hầu chắc chắn tới $\sum_i a_i B_{t_i}$, nên biến đó có phân phối $N(0, v)$. Theo @prop:lind-gaussian-linear, vectơ $(B_{t_1}, \ldots, B_{t_l})$ là vectơ Gauss, và hiệp phương sai của nó là $\min(t_i, t_j)$.
:::

Chứng minh không dùng định lý nào về sự tồn tại của chuyển động Brown. Vậy đây là một cách dựng thứ ba, trên $[0, 1]$. Các bản sao độc lập, đặt nối tiếp nhau, cho chuyển động trên $[0, \infty)$, như trong P3.

Bước 2 là một bất đẳng thức cực đại cho các khối. Phương sai của một khối có cỡ $2^{-n}$, và đuôi Gauss đủ nhỏ để trả giá cho mọi điểm lưới và mọi tổng riêng cùng một lúc. @fig:bmc-wiener-series vẽ ba tổng riêng.

::: figure fig:bmc-wiener-series {fig=p4-bmc-wiener-series width=1.0 panels=3}
Các tổng riêng của chuỗi Wiener cho một dãy mô phỏng $\xi_0, \xi_1, \ldots$, với hạt giống numpy $6$, với các hàm sin đến (a) $k = 4$, (b) $k = 16$ và (c) $k = 256$. Quỹ đạo màu xám trong (a) và (b) là tổng của (c). Các số hạng đầu xác định hình dạng lớn, còn các số hạng sau thêm chi tiết.
:::

::: algorithm alg:bmc-wiener (Các tổng riêng bằng biến đổi sin nhanh) {lean="none: thư viện này chưa phát biểu biến đổi Fourier rời rạc của thuật toán"}
Các tổng tại các thời điểm $j/m$ là các phần ảo của một biến đổi Fourier rời rạc độ dài $2m$, vì $\sin(k \pi j / m) = \operatorname{Im} e^{2 \pi i j k / (2m)}$. Với một số hạng có $k \ge 2m$, dùng $k - 2m$, vì hai hàm sin trùng nhau tại mọi thời điểm này. Vậy $n$ số hạng tại $m$ thời điểm cần cỡ $n + m \log m$ phép toán chứ không phải $n m$. Hàm `fourier` của gói là phép biến đổi đệ quy thông thường.

```go file=examples/P4/brownian/brownian.go region=wiener
// WienerPath returns the partial sum of Wiener's series with the coefficients
// xi[0], ..., xi[n] at the times t = j/m, where n = len(xi)-1 and m is a power
// of 2. At these times the sines of k and k + 2m agree, so one Fourier
// transform of length 2m gives all the sums.
func WienerPath(xi []float64, m int) []float64 {
    a := make([]complex128, 2*m)
    for k := 1; k < len(xi); k++ {
        a[k%(2*m)] += complex(math.Sqrt2*xi[k]/(float64(k)*math.Pi), 0)
    }
    a = fourier(a)
    b := make([]float64, m+1)
    for j := range b {
        b[j] = xi[0]*float64(j)/float64(m) + imag(a[j])
    }
    return b
}
```
:::

::: example ex:bmc-half-variance (Phần phương sai còn thiếu)
Tổng riêng với $n$ hàm sin có phương sai $t^2 + 2 \sum_{k \le n} \sin^2(k \pi t)/(k \pi)^2$ tại thời điểm $t$. Tại $t = \frac12$ chỉ các $k$ lẻ được tính, và phương sai là $\frac14 + 2 \sum_{k \le n, \, k \text{ lẻ}} \frac{1}{k^2 \pi^2}$. Giới hạn là $\operatorname{Var} B_{1/2} = \frac12$. Với $n = 1$, $4$, $16$ và $256$, các giá trị là $0.4526$, $0.4752$, $0.4937$ và $0.4996$. Với $n$ lớn, phần còn thiếu xấp xỉ $1 / (n \pi^2)$. Trên $10^5$ quỹ đạo với $16$ hàm sin, với hạt giống $3$, chương trình cho $0.4961$.
:::

Có thể đọc ra các hệ số từ quỹ đạo. Nếu $B$ đã cho, thì $\xi_0 = B_1$ và $\xi_k = \sqrt2 \, k \pi \int_0^1 (B_t - t B_1) \sin(k \pi t) \, dt$, và @exr:bmc-coefficients chỉ ra rằng đây là các biến $N(0, 1)$ độc lập. Vậy hầu chắc chắn mỗi chuyển động Brown trên $[0, 1]$ là tổng của chuỗi Wiener của chính nó. Chương 9 của tập này tìm ra các hàm sin như các hàm riêng của hiệp phương sai $\min(s, t) - st$ của cầu Brown.

@fig:bmc-three-constructions so sánh ba cách dựng. Trong mỗi cách, một giai đoạn hữu hạn là một đường cong ngẫu nhiên với hữu hạn biến chuẩn.

::: figure fig:bmc-three-constructions {fig=p4-bmc-three-constructions width=1.0 panels=3}
Ba cách dựng, mỗi cách ở một giai đoạn thô và một giai đoạn mịn, với các hạt giống numpy $11$, $12$ và $13$. (a) Các trung điểm của Lévy ở các mức $3$ và $12$. (b) Các giá trị của một quỹ đạo tại các thời điểm nhị phân của các mức $3$ và $12$, mà Mục 10.4 mở rộng ra mọi thời điểm. (c) Chuỗi Wiener với $8$ và với $4096$ hàm sin.
:::

Chương trình kiểm tra ba cách dựng trên $10^5$ quỹ đạo cho mỗi cách, với hạt giống $1$. Ta chia trung bình bình phương của bước trên khoảng thời gian $\frac1{16}$ cho $\frac1{16}$. Kết quả là $0.9998$ với bước ngẫu nhiên trên lưới, $1.0002$ với các trung điểm của Lévy và $0.9963$ với chuỗi có $1023$ hàm sin. Giá trị cuối hơi thấp, vì thiếu các hàm sin sau $k = 1023$.

::: check chk:bmc-wiener-series
1. Vì sao tiêu chuẩn M không chứng minh được sự hội tụ đều trong @thm:bmc-wiener-series?
2. Hãy viết phương sai của tổng riêng với $n$ hàm sin tại $t = 1$. Số hạng nào cho nó?
3. Đặt $s = t = \frac12$ trong @eq:bmc-sine-covariance. Bạn nhận được tổng nào trên các số lẻ?
:::
