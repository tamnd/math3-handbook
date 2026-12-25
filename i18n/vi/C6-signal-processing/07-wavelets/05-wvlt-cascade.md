---
title: "Từ bộ lọc đến hàm"
source: content/C6-signal-processing/07-wavelets/05-wvlt-cascade.md
source_hash: "241c86c6"
translator: agent
reviewed_by: ""
---

Cho đến nay hàm tỉ lệ có trước và cho ra bộ lọc. Để dựng các sóng con mới, ta đi theo chiều ngược lại. Cho trước một bộ lọc $h$. Ta tìm một $\varphi$ thỏa mãn @eq:wvlt-refinement. Nếu dùng @eq:wvlt-refinement-hat lặp đi lặp lại, ta được
$$ \hat\varphi(\xi) = m_0\Big( \frac{2\pi\xi}{2} \Big) \, m_0\Big( \frac{2\pi\xi}{4} \Big) \cdots m_0\Big( \frac{2\pi\xi}{2^n} \Big) \, \hat\varphi\Big( \frac{\xi}{2^n} \Big) . $$ {#eq:wvlt-iterate}
Khi $n \to \infty$, thừa số cuối tiến đến $\hat\varphi(0)$. Vậy bộ lọc xác định $\hat\varphi$, sai khác hằng số này, như một tích vô hạn.

::: theorem thm:wvlt-cohen (Từ bộ lọc đến hàm tỉ lệ) {lean="none: Cohen's condition needs the infinite product of the filter response and its convergence in L^2 of the line, which Mathlib does not have"}
Cho $h[n]$ bằng $0$ trừ khi $N_1 \le n \le N_2$, cho $\sum_n h[n] = \sqrt2$, và cho $h$ là một bộ lọc gương liên hợp. Giả sử $m_0(\omega) \ne 0$ khi $|\omega| \le \frac\pi2$. Khi đó tích
$$ \Phi(\xi) = \prod_{j=1}^\infty m_0\Big( \frac{2\pi\xi}{2^j} \Big) $$ {#eq:wvlt-product}
hội tụ với mọi $\xi$, và nó là biến đổi của một hàm $\varphi \in L^2(\mathbb{R})$ bằng $0$ ở ngoài $[N_1, N_2]$. Hàm $\varphi$ này là hàm tỉ lệ của một giải tích đa phân giải, với bộ lọc $h$.
:::

::: proof
*Bước 1: tích hội tụ.* Hàm $m_0$ là một đa thức lượng giác với $m_0(0) = 1$, nên $|m_0(\omega) - 1| \le C|\omega|$. Do đó $\sum_j |m_0(2\pi\xi/2^j) - 1|$ hội tụ đều với $\xi$ trong một tập bị chặn. Vậy $\Phi$ liên tục, và $\Phi(\xi) = 0$ chỉ khi một trong các thừa số bằng $0$. Theo @eq:wvlt-cmf, $|m_0| \le 1$, nên $|\Phi| \le 1$.

*Bước 2: các tích hữu hạn.* Cho $\Phi_n(\xi) = \prod_{j=1}^n m_0(2\pi\xi/2^j)$ khi $|\xi| \le 2^{n - 1}$, và $\Phi_n(\xi) = 0$ ở những chỗ khác. Ta chứng tỏ bằng quy nạp rằng
$$ \int_{\mathbb{R}} |\Phi_n(\xi)|^2 \, e^{-2\pi i k\xi} \, d\xi = \begin{cases} 1 & k = 0 , \\ 0 & k \ne 0 , \end{cases} \qquad k \in \mathbb{Z} . $$ {#eq:wvlt-finite-products}
Với $n = 0$, hàm $\Phi_0$ là hàm chỉ thị của $[-\frac12, \frac12]$, và khẳng định là hiển nhiên. Cho $n \ge 1$. Các thừa số với $j < n$ và hàm mũ có chu kỳ $2^{n - 1}$ theo $\xi$. Khi $\xi$ tăng thêm $2^{n - 1}$, đối số của thừa số cuối tăng thêm $\pi$. Ta cắt khoảng có độ dài $2^n$ thành hai khoảng có độ dài $2^{n - 1}$ rồi cộng lại. Theo @eq:wvlt-cmf, các thừa số cuối có tổng $1$, và còn lại tích phân ứng với $n - 1$.

*Bước 3: giới hạn.* Theo Bước 1, $\Phi_n(\xi) \to \Phi(\xi)$ với mọi $\xi$. Bổ đề Fatou và @eq:wvlt-finite-products với $k = 0$ cho $\int |\Phi|^2 \le 1$. Vậy $\Phi$ là biến đổi của một hàm $\varphi \in L^2(\mathbb{R})$. Bây giờ ta dùng giả thiết về các không điểm. Với $|\eta| \le \frac12$, mọi điểm $2\pi\eta/2^j$ nằm trong $[-\frac\pi2, \frac\pi2]$, nên $\Phi(\eta) \ne 0$. Do tính liên tục, có một $c > 0$ với $|\Phi(\eta)| \ge c$ khi $|\eta| \le \frac12$. Với $|\xi| \le 2^{n - 1}$ ta có $\Phi(\xi) = \Phi_n(\xi) \, \Phi(2^{-n} \xi)$, và vì thế
$$ |\Phi_n(\xi)| \le \frac1c \, |\Phi(\xi)| \qquad \text{với mọi } \xi \text{ và } n . $$ {#eq:wvlt-domination}
Vậy $\frac{1}{c^2} |\Phi|^2$ là một cận khả tích cho mọi $|\Phi_n|^2$. Theo định lý hội tụ bị trội, @eq:wvlt-finite-products cũng đúng với $\Phi$. Theo định lý Plancherel, $\langle \varphi, \varphi(\cdot - k) \rangle$ là $1$ khi $k = 0$ và $0$ khi $k \ne 0$, nên các bản dời của $\varphi$ là trực chuẩn.

*Bước 4: giá.* Tích $\prod_{j=1}^n m_0(2\pi\xi/2^j)$, khi không bị cắt, là một tổng hữu hạn $\sum_q w_q \, e^{-2\pi i q\xi}$. Ở đây $q$ chạy trên các tổng $\sum_{j=1}^n n_j 2^{-j}$ với các số nguyên $N_1 \le n_j \le N_2$. Vậy $q$ nằm giữa $(1 - 2^{-n}) N_1$ và $(1 - 2^{-n}) N_2$. Cho $u$ là một hàm trơn có giá compact và bằng $0$ trên một lân cận của $[N_1, N_2]$. Tích này có độ lớn không quá $1$ và tiến đến $\Phi$, và $\hat u$ khả tích. Theo @thm:ftr-inversion và định lý hội tụ bị trội,
$$ \int_{\mathbb{R}} \varphi(x) \, u(x) \, dx = \int_{\mathbb{R}} \Phi(\xi) \, \hat u(-\xi) \, d\xi = \lim_{n \to \infty} \sum_q w_q \, u(q) = 0 , $$ {#eq:wvlt-support}
vì với $n$ lớn, mọi điểm $q$ nằm trong lân cận mà ở đó $u = 0$. Vậy $\varphi = 0$ hầu khắp nơi ở ngoài $[N_1, N_2]$.

*Bước 5: kết thúc.* Từ @eq:wvlt-product, $\Phi(\xi) = m_0(\pi\xi) \, \Phi(\frac\xi2)$. Đây là phương trình tinh chỉnh cho $\varphi$. Một hàm trong $L^2$ có giá bị chặn thì thuộc $L^1$, và $\hat\varphi(0) = \Phi(0) = 1$. Vậy phần 3 của @prop:wvlt-refinement cho giải tích đa phân giải.
:::

Khi đó sóng con $\psi$ của @eq:wvlt-psi là một tổng hữu hạn các hàm $\varphi(2x - n)$, nên nó cũng có giá bị chặn. Vài con số trong một chiếc máy tính cho ta một cơ sở trực chuẩn của $L^2(\mathbb{R})$.

Không thể bỏ giả thiết về các không điểm của $m_0$.

::: example ex:wvlt-stretched (Một bộ lọc thất bại)
Cho $h[0] = h[3] = \frac{1}{\sqrt2}$, và mọi hệ số khác bằng $0$. Khi đó $m_0(\omega) = \frac12 (1 + e^{-3i\omega})$, và
$$ |m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = \cos^2 \tfrac{3\omega}{2} + \sin^2 \tfrac{3\omega}{2} = 1 . $$
Vậy $h$ là một bộ lọc gương liên hợp có tổng $\sqrt2$, và khi dùng làm dàn bộ lọc nó hoạt động hoàn hảo. $m_0$ của nó là hàm của Haar tại điểm $3\omega$. Vậy tích là $\Phi(\xi) = \hat{\mathbf{1}}_{[0, 1)}(3\xi)$ và
$$ \varphi = \tfrac13 \, \mathbf{1}_{[0, 3)} . $$ {#eq:wvlt-stretched}
Ở đây $\lVert \varphi \rVert^2 = \frac13$, và các bản dời chồng lên nhau: $\langle \varphi, \varphi(\cdot - 1) \rangle = \frac29$ và $\langle \varphi, \varphi(\cdot - 2) \rangle = \frac19$. Chúng không trực giao. Định lý không áp dụng được, vì $m_0(\frac\pi3) = 0$ (@fig:wvlt-cohen).
:::

::: figure fig:wvlt-cohen {fig=c6-wvlt-cohen width=0.95}
Bên trái: $|m_0|^2$ trên $[-\pi, \pi]$ với bộ lọc $\frac{1}{\sqrt2}(1, 0, 0, 1)$ (nét liền) và với Haar (nét đứt). Đường nét liền có các không điểm tại $\pm\frac\pi3$, bên trong đoạn được đánh dấu $[-\frac\pi2, \frac\pi2]$. Bên phải: hàm $\varphi = \frac13 \mathbf{1}_{[0, 3)}$ của bộ lọc thứ nhất và bản dời đầu tiên của nó. Chúng chồng lên nhau trên một khoảng có độ dài $2$.
:::

Điều kiện trên $[-\frac\pi2, \frac\pi2]$ là đủ, và Cohen tìm được một điều kiện vừa cần vừa đủ. Lấy một bộ lọc gương liên hợp hữu hạn có tổng $\sqrt2$. Các bản dời của $\varphi$ là trực chuẩn khi và chỉ khi có một tập compact $K$ với ba tính chất. Nó chứa một lân cận của $0$, các bản dời của nó theo $2\pi\mathbb{Z}$ phủ $\mathbb{R}$ và chỉ chồng lên nhau trên một tập có độ đo không, và $m_0(2^{-j} \omega) \ne 0$ với mọi $\omega \in K$ và $j \ge 1$. Ta phát biểu điều này không kèm chứng minh [@cohen1990; @daubechies1992, Chapter 6]. Trong định lý, $K = [-\pi, \pi]$.

## Vẽ hàm

Các hàm của chương này không có công thức, nhưng ta tính được giá trị của chúng tại mọi điểm $k 2^{-n}$. Phương trình tinh chỉnh cho các giá trị trên lưới có bước $2^{-s - 1}$ từ các giá trị trên lưới có bước $2^{-s}$. Đây là **thuật toán tầng**.

::: algorithm alg:wvlt-cascade (Thuật toán tầng)
1. đầu vào: một bộ lọc thực $h[0], \dots, h[L - 1]$ có tổng $\sqrt2$, một danh sách $v$ ứng với các số nguyên, và số bước $n$
2. với $s = 0, \dots, n - 1$, thay $v$ bằng danh sách $v'[k] = \sqrt2 \sum_{l=0}^{L-1} h[l] \, v[k - 2^s l]$, trong đó $v$ bằng $0$ ở ngoài phạm vi của nó
3. đầu ra: $v[k]$, đại diện cho giá trị tại $k 2^{-n}$
:::

```go file=examples/C6/wavelet/wavelet.go region=cascade

// Cascade replaces the list v, which belongs to the integers, by the list
// that belongs to the points k/2^n.
func Cascade(h, v []float64, n int) []float64 {
    for s := range n {
        w := make([]float64, len(v)+(len(h)-1)<<s)
        for l, c := range h {
            for k, y := range v {
                w[k+l<<s] += math.Sqrt2 * c * y
            }
        }
        v = w
    }
    return v
}

```

Có hai cách bắt đầu. Nếu $v[k] = \varphi(k)$ và $\varphi$ liên tục thì mọi giá trị đều chính xác, vì bước 2 là @eq:wvlt-refinement tại các điểm $k 2^{-s-1}$. Nếu $v = (1)$ thì ta bắt đầu từ hàm hộp $\mathbf{1}_{[0, 1)}$, và sau $n$ bước ta có một hàm bậc thang với các bậc có độ dài $2^{-n}$. Khi đó biến đổi của danh sách là $2^n \prod_{s=0}^{n-1} m_0(2^s \omega)$. Theo @eq:wvlt-synthesis-hat, chiều ngược lại @eq:wvlt-up từ $a_0 = \delta$ và $d_0 = d_1 = \dots = 0$ cho một $a_n$ có biến đổi $2^{n/2} \prod_{s=0}^{n-1} m_0(2^s \omega)$, nên $v = 2^{n/2} a_n$. Bây giờ cho $h$ như trong @thm:wvlt-cohen, để các bản dời của $\varphi$ là trực chuẩn. Khi đó chính $\varphi$ có các hệ số $a_0$ và $d_j$ này. Vậy sau $n$ bước
$$ v[k] = 2^{n/2} \langle \varphi_{n, k}, \varphi \rangle = \int_{\mathbb{R}} \varphi(y) \, \varphi\big( 2^{-n} (k + y) \big) \, dy . $$ {#eq:wvlt-cascade-value}
Vì $\int \varphi = 1$, đây là một trung bình của các giá trị của $\varphi$ gần $k 2^{-n}$. Nếu $\varphi$ còn liên tục thì các bậc thang hội tụ đều đến nó, vì $\varphi$ có giá bị chặn nên liên tục đều. Với bộ lọc bị kéo giãn của @ex:wvlt-stretched, các bản dời không trực chuẩn, và các bậc thang không hội tụ đến $\varphi$ theo cách này.

::: example ex:wvlt-cascade-four (Thuật toán tầng với bốn hệ số)
Với bộ lọc @eq:wvlt-four, $\varphi$ sống trên $[0, 3]$. Nếu nó liên tục thì $\varphi(0) = \varphi(3) = 0$, và @eq:wvlt-refinement tại $x = 1$ và $x = 2$ trở thành
$$ \varphi(1) = \sqrt2 \, \big( h[0] \varphi(2) + h[1] \varphi(1) \big) , \qquad \varphi(2) = \sqrt2 \, \big( h[2] \varphi(2) + h[3] \varphi(1) \big) . $$
Cả hai phương trình nói rằng $\varphi(2) = (\sqrt3 - 2) \, \varphi(1)$. Theo @eq:wvlt-orthonormal và $\hat\varphi(0) = 1$, ta có $\hat\varphi(k) = 0$ với các số nguyên $k \ne 0$, nên theo @prop:psum-periodization-coefficients hàm $\sum_k \varphi(x - k)$ là hằng, với tích phân $1$ trên một chu kỳ. Vậy $\varphi(1) + \varphi(2) = 1$, và
$$ \varphi(1) = \frac{1 + \sqrt3}{2} = 1.3660 , \qquad \varphi(2) = \frac{1 - \sqrt3}{2} = -0.3660 . $$ {#eq:wvlt-integers}
Một bước cho $\varphi(\frac12) = 0.9330$, $\varphi(\frac32) = 0$ và $\varphi(\frac52) = 0.0670$. Từ các giá trị này, thuật toán tầng là chính xác. Từ $v = (1)$, sai số lớn nhất là $0.193$ sau $6$ bước và $0.0205$ sau $12$ bước. @fig:wvlt-cascade cho thấy sáu bước đầu.
:::

::: figure fig:wvlt-cascade {fig=c6-wvlt-cascade width=0.95}
Sáu bước của thuật toán tầng với bộ lọc @eq:wvlt-four, bắt đầu từ hàm hộp $\mathbf{1}_{[0, 1)}$. Mỗi bước giảm một nửa độ dài của các bậc, và tích phân vẫn là $1$. Đường mảnh là $\varphi$, tính từ các giá trị của nó tại các số nguyên.
:::

::: check chk:wvlt-cascade
1. Tính tích @eq:wvlt-product cho Haar từ phương trình tinh chỉnh của hàm hộp.
2. $\varphi$ và $\psi$ sống trên khoảng nào với một bộ lọc có $h[n] = 0$ trừ khi $0 \le n \le 5$?
3. Thuật toán tầng từ $v = (1)$ cho gì sau một bước với bộ lọc của @ex:wvlt-stretched?
:::
