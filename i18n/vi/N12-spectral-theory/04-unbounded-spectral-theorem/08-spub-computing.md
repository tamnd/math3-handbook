---
title: "Tính f(A)"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/08-spub-computing.md
source_hash: "ed82f261"
translator: agent
reviewed_by: ""
---

Theo @prop:spub-laplacian, $f(-\frac{d^2}{dx^2}) = \mathcal{F}^{-1} M_{f(4\pi^2 \xi^2)} \mathcal{F}$ trên đường thẳng. Máy tính thay đường thẳng bằng một hộp tuần hoàn $[-\frac L2, \frac L2)$ và thay phép biến đổi bằng phép biến đổi rời rạc trên $N$ điểm. Toán tử hộp $A_L$, tức là toán tử tuần hoàn của @ex:spub-periodic trên một khoảng có độ dài $L$, có giải thức compact, các vectơ riêng trực chuẩn $L^{-1/2} e^{2\pi i k x/L}$ và các trị riêng $4\pi^2 k^2/L^2$. Vậy $f(A_L)$ nhân hệ số Fourier thứ $k$ với $f(4\pi^2 \xi_k^2)$, trong đó $\xi_k = k/L$.

## Hộp tuần hoàn

Lấy mẫu $u$ tại $x_j = -\frac L2 + j h$, $h = L/N$, $j = 0, \dots, N-1$, với $N$ là một lũy thừa của hai. Một đa thức lượng giác với các tần số $k/L$, $-\frac N2 \le k < \frac N2$, được xác định bởi các mẫu của nó, và phép biến đổi Fourier nhanh tính chính xác các hệ số của nó trong $O(N \log N)$ phép toán.

::: algorithm alg:spub-fft-calculus (f(A) trên một hộp tuần hoàn)
1. đầu vào: một hàm $f$ trên $[0, \infty)$, độ dài $L$, và các mẫu $u_j = u(x_j)$ với $j = 0, \dots, N-1$
2. tính $c_k = \sum_j u_j e^{-2\pi i j k/N}$ bằng phép biến đổi Fourier nhanh
3. nhân $c_k$ với $f(4\pi^2 \xi_k^2)$, trong đó $\xi_k = k/L$ với $k < \frac N2$ và $\xi_k = (k - N)/L$ trong trường hợp còn lại
4. trả về $v_j = \frac1N \sum_k c_k e^{2\pi i j k/N}$
:::

```go file=examples/N12/functionalcalculus/functionalcalculus.go region=periodic
for k := range c {
    xi := Frequency(k, n, l)
    c[k] *= complex(f(4*math.Pi*math.Pi*xi*xi), 0) // the multiplier f(4 pi^2 xi^2)
}
```

Chỉ số $k \ge \frac N2$ đại diện cho tần số âm $k - N$, vì $e^{2\pi i j k/N} = e^{2\pi i j (k - N)/N}$ trên lưới. Dùng $k/L$ với mọi $k$ sẽ coi một hàm biến thiên chậm như một hàm biến thiên nhanh.

Hộp cách đường thẳng bao xa? Cho $\Pi g(x) = \sum_m g(x + m L)$ là sự tuần hoàn hóa của $g \in \mathcal{S}(\mathbb{R})$. Lấy tích phân từng số hạng, hệ số Fourier thứ $k$ của $\Pi g$ là $L^{-1/2} \hat g(k/L)$. Vậy nếu $f$ bị chặn và liên tục và $f(A) g \in \mathcal{S}(\mathbb{R})$, như với toán tử nhiệt, thì $\Pi f(A) g$ và $f(A_L) \Pi g$ có cùng các hệ số $L^{-1/2} f(4\pi^2 k^2/L^2) \hat g(k/L)$, và
$$ f(A_L) \, \Pi g = \Pi \, f(A) g . $$ {#eq:spub-periodization}
Với toán tử nhiệt và $u = e^{-\pi x^2}$, điều này nói rằng hộp tính $\sum_m u(t, x + mL)$, với nghiệm đúng $u(t, x) = (1 + 4\pi t)^{-1/2} e^{-\pi x^2/(1 + 4\pi t)}$, mà biến đổi $e^{-\pi (1 + 4\pi t) \xi^2}$ của nó là $\hat u$ nhân với nhân tử $e^{-4\pi^2 t \xi^2}$ của @eq:spub-laplacian-calculus. Sai số lớn nhất ở mép $x = -\frac L2$, nơi ảnh thêm vào $u(t, \frac L2) = (1 + 4\pi t)^{-1/2} e^{-\pi L^2 / (4 (1 + 4\pi t))}$. Việc lấy mẫu thêm một sai số thứ hai, từ các tần số $|\xi| \ge \frac{N}{2L}$ mà lưới không thể giữ, có cỡ $\hat u(\frac{N}{2L}) = e^{-\pi N^2/(4L^2)}$. Với $N = 512$ và $L \le 40$ nó nhỏ hơn $10^{-55}$. Tại $t = 1$ sai số do ảnh vào khoảng $8 \times 10^{-4}$ với $L = 10$ và $2 \times 10^{-11}$ với $L = 20$, còn với $L = 40$ chỉ còn lại sai số làm tròn (@fig:spub-computing). Các phép thử kiểm tra rằng sai số nhỏ hơn $10^{-10}$ với $L = 40$, $N = 512$ và $t \le 1$.

::: figure fig:spub-computing {fig=n12-spub-computing width=0.95}
Sai số của $e^{t\Delta} u$ với $u = e^{-\pi x^2}$, tính bằng @alg:spub-fft-calculus với $N = 512$ điểm, so với nghiệm đúng, trên thang $\log_{10}$. (a) Sai số lớn nhất trên lưới với $0 \le t \le 1$ trên các hộp có độ dài $L = 10$, $20$ và $40$, với sai số do ảnh của @eq:spub-periodization vẽ nét đứt. (b) Sai số trên hộp có độ dài $L = 10$ tại $t = 1$: nó đến từ các mép, nơi các ảnh đi vào.
:::

## Độ đo phổ trên lưới

Cùng phép biến đổi đó cho độ đo phổ của một hàm trên lưới đối với $A_L$. Với $\hat u_k = h c_k$, một xấp xỉ của $\hat u(\xi_k)$ sai khác một pha, độ đo có các nguyên tử $4\pi^2 \xi_k^2$ với các trọng số $|\hat u_k|^2 / L$. Theo đẳng thức Parseval cho phép biến đổi rời rạc, $\sum_k |c_k|^2 = N \sum_j |u_j|^2$, nên các trọng số có tổng là $h \sum_j |u_j|^2$, quy tắc hình thang cho $\lVert u \rVert^2$. Khi $L \to \infty$, các tổng $\sum_k \varphi(4\pi^2 \xi_k^2) |\hat u(\xi_k)|^2 / L$ là các tổng Riemann với bước $1/L$ cho $\int \varphi(4\pi^2 \xi^2) |\hat u(\xi)|^2 \, d\xi = \int \varphi \, d\mu_u$. Với $u = e^{-\pi x^2}$ giới hạn có mật độ @eq:spub-gaussian-density, và với một hàm trơn giảm nhanh, các tổng Riemann hội tụ nhanh hơn mọi lũy thừa của $1/L$. Các phép thử kiểm tra các mômen $(2\pi)^{k - 1/2} \Gamma(k + \frac12)$ với $k \le 4$ tới sai số tương đối $10^{-8}$ với $L = 40$ và $N = 512$.

## Toán tử Dirichlet trên một khoảng

Trên $(0, a)$ với điều kiện Dirichlet, các hàm riêng là $\sin(k\pi x/a)$, theo @ex:spub-dirichlet-interval và một phép đổi tỉ lệ. Trên lưới $x_j = j a/m$, $j = 1, \dots, m-1$, các vectơ $s_k = (\sin(\pi j k/m))_j$, $k = 1, \dots, m-1$, trực giao với nhau. Mở rộng một hàm trên lưới $u$ thành một dãy lẻ có độ dài $2m$. Mở rộng lẻ của $s_k$ là $(e^{\pi i j k/m} - e^{-\pi i j k/m})/2i$, có biến đổi rời rạc nằm ở các chỉ số $k$ và $2m - k$. Vậy nhân biến đổi tại $k$ và $2m - k$ với $f((k\pi/a)^2)$ sẽ nhân thành phần theo $s_k$ của $u$ với giá trị của $f$ tại trị riêng của $\sin(k\pi x/a)$.

::: algorithm alg:spub-sine-calculus (f(A) cho toán tử Dirichlet)
1. đầu vào: một hàm $f$ trên $[0, \infty)$, độ dài $a$, và các mẫu $u_j = u(j a/m)$ với $j = 1, \dots, m-1$, với $m$ là một lũy thừa của hai
2. đặt $v_0 = v_m = 0$, $v_j = u_j$ và $v_{2m - j} = -u_j$ với $1 \le j < m$
3. tính biến đổi $V_k$ của $v$, có độ dài $2m$
4. nhân $V_k$ với $f((k\pi/a)^2)$ khi $k \le m$ và với $f(((2m - k)\pi/a)^2)$ khi $k > m$
5. trả về các phần tử $1, \dots, m-1$ của biến đổi ngược, chia cho $2m$
:::

```go file=examples/N12/functionalcalculus/functionalcalculus.go region=sine
// odd extension of length 2m: v_0 = v_m = 0, v_j = u_j, v_{2m-j} = -u_j
v := make([]complex128, 2*m)
for j := 1; j < m; j++ {
    v[j] = complex(u[j-1], 0)
    v[2*m-j] = complex(-u[j-1], 0)
}
if err := FFT(v, false); err != nil {
    return nil, err
}
// V_k = -2i sum_j u_j sin(pi j k / m), and V_{2m-k} = -V_k
for k := range v {
    kk := k
    if k > m {
        kk = 2*m - k
    }
    lam := float64(kk) * math.Pi / a
    v[k] *= complex(f(lam*lam), 0)
}
if err := FFT(v, true); err != nil {
    return nil, err
}
```

Kết quả là chính xác với các tổng của $\sin(k\pi x/a)$ với $k < m$, và các phép thử kiểm tra điều này cho toán tử nhiệt trên $(0, \pi)$ tới $10^{-13}$. Với $u$ tổng quát, nó tính dòng nhiệt của hàm nội suy sin, và các số hạng sau $k = m$ cũng bị tắt dần bởi $e^{-k^2 t}$ trong nghiệm đúng.

::: pitfall
Hộp có giải thức compact còn đường thẳng thì không: với $A_L$, độ đo phổ của $u$ là một tổng các nguyên tử, trong khi $-\frac{d^2}{dx^2}$ trên đường thẳng không có trị riêng nào (@prop:spub-laplacian). Các nguyên tử chỉ xấp xỉ $\mu_u$ trong các tích phân của hàm liên tục; mỗi trọng số dần tới $0$ khi $L \to \infty$, và $\mu_u(\{\lambda\}) = 0$ với mọi $\lambda$.
:::

::: check chk:spub-computing
1. @alg:spub-fft-calculus trả về gì với $u_j = \cos(6\pi x_j/L)$, $N \ge 8$, và $f(\lambda) = e^{-t\lambda}$?
2. Vì sao tần số $(k - N)/L$ xuất hiện ở bước 3, và điều gì sai với $u_j = \cos(2\pi x_j/L)$ nếu dùng $k/L$ với mọi $k$?
:::
