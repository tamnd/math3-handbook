---
title: "Thuật toán nhanh"
source: content/C6-signal-processing/07-wavelets/04-wvlt-fast.md
source_hash: "206bf99a"
translator: agent
reviewed_by: ""
---

Cho $\varphi$ và $\psi$ như trong @thm:wvlt-mallat-meyer, với các bộ lọc $h$ và $g$. Với $f \in L^2(\mathbb{R})$, cho
$$ a_j[k] = \langle \varphi_{j, k}, f \rangle , \qquad d_j[k] = \langle \psi_{j, k}, f \rangle . $$ {#eq:wvlt-coefficients}
Các số $a_j$ mô tả $f$ ở tỉ lệ $j$, và $d_j$ là các chi tiết dẫn đến tỉ lệ $j + 1$. Để tính chúng, sau tỉ lệ đầu tiên ta không cần tích phân nào nữa, và ta không bao giờ cần đến chính các hàm $\varphi$ và $\psi$.

::: theorem thm:wvlt-fast (Biến đổi sóng con nhanh) {lean="none: the fast wavelet transform needs the scaling functions and wavelets of a multiresolution analysis, which Mathlib does not have"}
Với mọi $j$, $k$, $n \in \mathbb{Z}$,
$$ a_j[k] = \sum_n \overline{h[n]} \, a_{j + 1}[2k + n] , \qquad d_j[k] = \sum_n \overline{g[n]} \, a_{j + 1}[2k + n] , $$ {#eq:wvlt-down}
$$ a_{j + 1}[n] = \sum_k h[n - 2k] \, a_j[k] + \sum_k g[n - 2k] \, d_j[k] . $$ {#eq:wvlt-up}
:::

::: proof
Công thức thứ nhất của @eq:wvlt-two-scale, ở tỉ lệ $j$, là $\varphi_{j, k} = \sum_n h[n] \, \varphi_{j + 1, 2k + n}$. Tích trong với $f$ cho tổng thứ nhất trong @eq:wvlt-down, và $\psi_{j, k}$ cho tổng thứ hai theo cùng cách. Theo @lem:wvlt-unitary, ánh xạ từ $(a_j, d_j)$ đến vế phải của @eq:wvlt-up là unita. Nghịch đảo của nó là toán tử liên hợp của nó, tức là ánh xạ @eq:wvlt-down. Vậy nó đưa $(a_j, d_j)$ trở lại $a_{j + 1}$.
:::

Với Haar, đây là @eq:wvlt-haar-step và @eq:wvlt-haar-back. Quá trình lặp lại @eq:wvlt-down trên các trung bình là **biến đổi sóng con nhanh**. Theo cách nói của @def:smpl-resampling, @eq:wvlt-down là một bộ lọc có các hệ số $\overline{h[-n]}$, tiếp theo là phép giảm mẫu, trong đó cứ hai giá trị thì bỏ đi một. Chiều ngược lại là phép tăng mẫu, trong đó ta chèn thêm các số không, tiếp theo là các bộ lọc $h$ và $g$ (@fig:wvlt-tree).

::: figure fig:wvlt-tree {fig=c6-wvlt-tree width=0.95}
Ba bước của phép biến đổi. Mỗi hộp là một bộ lọc, ở đây là $\bar h[n] = \overline{h[-n]}$ hoặc $\bar g[n] = \overline{g[-n]}$, và mỗi vòng tròn có $\downarrow 2$ giữ lại một trong hai giá trị liên tiếp. Các chi tiết rời khỏi cây ngay, còn các trung bình đi tiếp. Một bản ghi gồm $N$ mẫu cho $\frac N2 + \frac N4 + \frac N8$ chi tiết và $\frac N8$ trung bình.
:::

*Chi phí.* Cho các bộ lọc có $L$ hệ số, và cho một bản ghi có $N$ mẫu. Một bước tính $N$ số, gồm $\frac N2$ trung bình và $\frac N2$ chi tiết, mỗi số cần ít hơn $2L$ phép tính. Bước tiếp theo bắt đầu từ $\frac N2$ số. Tổng cộng ta cần ít hơn
$$ 2LN \Big( 1 + \frac12 + \frac14 + \dots \Big) = 4LN $$ {#eq:wvlt-cost}
phép tính. Biến đổi Fourier nhanh cần khoảng $5 N \log_2 N$. Với $L = 4$ và $N = 2^{20}$, đó là $100N$ so với $16N$.

*Hai đầu của một bản ghi.* Một bản ghi $x[0], \dots, x[N - 1]$ với $N$ chẵn không có giá trị nào ở bên phải đầu cuối của nó. Cách đơn giản nhất là kéo dài nó với chu kỳ $N$. Khi đó @eq:wvlt-down cho các dãy có chu kỳ $\frac N2$, và @eq:wvlt-pair đúng cho các biến đổi rời rạc tại các điểm $\omega = \frac{2\pi k}{N}$. Vậy một bước là một ma trận trực giao cỡ $N$, và năng lượng được giữ nguyên. Cái giá là một bước nhảy giả nếu $x[0]$ và $x[N - 1]$ khác nhau. Kéo dài bằng phép phản xạ thì không có bước nhảy như vậy, nhưng cách đó cần các bộ lọc đối xứng của @sec:wvlt-lifting.

::: algorithm alg:wvlt-fast (Biến đổi sóng con nhanh của một bản ghi)
1. đầu vào: một bản ghi thực $x$ có độ dài $N$, một bộ lọc thực $h[0], \dots, h[L - 1]$, và số bước $s$ sao cho $2^s$ chia hết $N$
2. đặt $a = x$, và $g[n] = (-1)^n h[1 - n]$ với $2 - L \le n \le 1$
3. với $i = 1, \dots, s$: cho $M$ là độ dài của $a$; với $0 \le k < \frac M2$ đặt $a'[k] = \sum_n h[n] \, a[(2k + n) \bmod M]$ và $d_i[k] = \sum_n g[n] \, a[(2k + n) \bmod M]$; thay $a$ bằng $a'$
4. đầu ra: $a, d_s, \dots, d_1$
5. chiều ngược lại: với $i = s, \dots, 1$, bắt đầu từ bản ghi có độ dài $M$ gồm toàn số không, với độ dài này gấp đôi độ dài của $a$, cộng $h[n] \, a[k] + g[n] \, d_i[k]$ vào vị trí $(2k + n) \bmod M$ với mọi $k$, $n$, và gọi kết quả là $a$
:::

```go file=examples/C6/wavelet/wavelet.go region=step

// Step sends a record of even length M to its averages and its details.
func Step(x, h []float64) (a, d []float64) {
    M, L := len(x), len(h)
    a, d = make([]float64, M/2), make([]float64, M/2)
    for k := range a {
        for n, c := range h {
            a[k] += c * x[(2*k+n)%M]
            // g[1-n] = -(-1)^n h[n], read at the place 2k + 1 - n
            d[k] += sign(n+1) * c * x[(2*k+1-n+L*M)%M]
        }
    }
    return a, d
}

// Back undoes Step.
func Back(a, d, h []float64) []float64 {
    M, L := 2*len(a), len(h)
    x := make([]float64, M)
    for k := range a {
        for n, c := range h {
            x[(2*k+n)%M] += c * a[k]
            x[(2*k+1-n+L*M)%M] += sign(n+1) * c * d[k]
        }
    }
    return x
}

```

::: example ex:wvlt-four-taps (Một bước với bốn hệ số, và ngược lại)
Lấy bộ lọc bốn hệ số của Daubechies, được dựng trong @sec:wvlt-daubechies:
$$ h = \tfrac{1}{4\sqrt2} \big( 1 + \sqrt3, \ 3 + \sqrt3, \ 3 - \sqrt3, \ 1 - \sqrt3 \big) = (0.482963, \ 0.836516, \ 0.224144, \ -0.129410) . $$ {#eq:wvlt-four}
Khi đó $(g[-2], g[-1], g[0], g[1]) = (h[3], -h[2], h[1], -h[0])$. Với tín hiệu khối $x = (3, 5, 4, 8, 13, 11, 7, 5)$ có chu kỳ $8$,
$$ a[0] = 3 h[0] + 5 h[1] + 4 h[2] + 8 h[3] = 5.4928 . $$
Một bước cho
$$ a = (5.4928, \ 10.1143, \ 16.4022, \ 7.5887) , \qquad d = (-1.9319, \ -2.0266, \ 3.2513, \ -0.7071) . $$
Các năng lượng là $459.09$ và $18.91$, với tổng $478$. Chiều ngược lại cho $x[2] = h[2] a[0] + h[0] a[1] + g[0] d[1] + g[-2] d[2] = 1.2312 + 4.8849 - 1.6953 - 0.4208 = 4.0000$. Trên đoạn dốc $(0, 1, \dots, 7)$, các chi tiết là $(-2.83, 0, 0, 0)$. Bộ lọc chỉ thấy bước nhảy giả ở đầu cuối, vì $g$ trực giao với các đường thẳng. Với Haar, cả bốn chi tiết của đoạn dốc đều là $-0.71$.
:::

*Điểm bắt đầu.* Thuật toán cần $a_J$ ở tỉ lệ mịn nhất. Trong thực tế ta có các mẫu $f(2^{-J} k)$. Nếu $\int \varphi = 1$ và $f$ liên tục thì $\varphi_{J, k}$ ngắn và
$$ a_J[k] = 2^{-J/2} \int_{\mathbb{R}} \overline{\varphi(y)} \, f\big( 2^{-J} (y + k) \big) \, dy \approx 2^{-J/2} f(2^{-J} k) . $$ {#eq:wvlt-start}
Vậy các mẫu, sai khác một thừa số, thay cho $a_J$.

## Dàn bộ lọc

Thuật toán có nghĩa với các dãy, không cần đến hàm nào. Một cặp bộ lọc kèm phép giảm mẫu, cùng với một cặp cho chiều ngược lại, là một **dàn bộ lọc**. Khi nào nó trả lại chính xác mọi tín hiệu? Cho các bộ lọc phân tích là $\tilde h$, $\tilde g$ và các bộ lọc tổng hợp là $h$, $g$, tất cả đều hữu hạn, và đặt
$$ \begin{aligned} a[k] &= \sum_n \overline{\tilde h[n - 2k]} \, x[n] , \qquad d[k] = \sum_n \overline{\tilde g[n - 2k]} \, x[n] , \\ y[n] &= \sum_k h[n - 2k] \, a[k] + \sum_k g[n - 2k] \, d[k] . \end{aligned} $$ {#eq:wvlt-bank}
Cho $m_0$, $m_1$, $\tilde m_0$, $\tilde m_1$ là các biến đổi của $h$, $g$, $\tilde h$, $\tilde g$, chia cho $\sqrt2$.

::: proposition prop:wvlt-perfect-reconstruction (Tái tạo hoàn hảo) {lean="none: the conditions for perfect reconstruction need the filter bank with up and down sampling as maps of l^2 and their responses on the circle, which the Lean files do not develop"}
Dàn @eq:wvlt-bank cho $y = x$ với mọi $x \in \ell^2(\mathbb{Z})$ khi và chỉ khi, với mọi $\omega$,
$$ \begin{aligned} m_0(\omega) \, \overline{\tilde m_0(\omega)} + m_1(\omega) \, \overline{\tilde m_1(\omega)} &= 1 , \\ m_0(\omega) \, \overline{\tilde m_0(\omega + \pi)} + m_1(\omega) \, \overline{\tilde m_1(\omega + \pi)} &= 0 . \end{aligned} $$ {#eq:wvlt-perfect}
:::

::: proof
Trước phép giảm mẫu, nhánh thứ nhất có biến đổi $u(\omega) = \sqrt2 \, \overline{\tilde m_0(\omega)} \, \hat x(\omega)$. Việc giữ các giá trị ở các vị trí chẵn cho $\hat a(2\omega) = \frac12 \big( u(\omega) + u(\omega + \pi) \big)$, và với $d$ cũng vậy. Chiều ngược lại cho $\hat y(\omega) = \sqrt2 \, m_0(\omega) \hat a(2\omega) + \sqrt2 \, m_1(\omega) \hat d(2\omega)$. Gộp lại,
$$ \hat y(\omega) = A(\omega) \, \hat x(\omega) + B(\omega) \, \hat x(\omega + \pi) , $$ {#eq:wvlt-alias}
trong đó $A$ và $B$ là vế trái của hai phương trình @eq:wvlt-perfect. Nếu $A = 1$ và $B = 0$ thì $y = x$. Đảo lại, cho $y = x$ với mọi $x$. Xung đơn vị tại $0$ cho $A + B = 1$. Xung tại $1$ có $\hat x(\omega + \pi) = -\hat x(\omega)$, nên nó cho $A - B = 1$. Do đó $A = 1$ và $B = 0$.
:::

Điều kiện thứ nhất nói rằng không tần số nào bị thay đổi. Trong điều kiện thứ hai, $\hat x(\omega + \pi)$ là phần của tín hiệu mà phép giảm mẫu gập về một tần số sai. Mỗi nhánh có một sai số như vậy, và các sai số của hai nhánh phải triệt tiêu nhau. Với $\tilde h = h$ và $\tilde g = g$, hai điều kiện nói rằng các cột của $M(\omega)$ là trực chuẩn. Vậy một bộ lọc gương liên hợp luôn cho tái tạo hoàn hảo, dù có hàm tỉ lệ hay không.

::: check chk:wvlt-fast
1. Một bản ghi có $1024$ mẫu và bộ lọc có $8$ hệ số. Tìm một cận cho số phép tính của một phép biến đổi đầy đủ.
2. Một bước đưa $x = \delta$ đến $(a, d)$. Tìm $a$ và $d$ với bộ lọc @eq:wvlt-four, không dùng chu kỳ.
3. Phân tích: giữ các mẫu chẵn làm $a$ và các mẫu lẻ làm $d$. Đó là những bộ lọc nào, và chiều ngược lại là gì?
:::
