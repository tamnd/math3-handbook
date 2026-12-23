---
title: "Lối ra của mã hóa âm thanh"
source: content/C6-signal-processing/06-time-frequency/07-tfrq-mdct.md
source_hash: "ed3f759d"
translator: agent
reviewed_by: ""
---

Một bộ mã hóa âm thanh muốn có số hệ số bằng số mẫu, các khối chồng lên nhau một cách trơn, và phép dựng lại chính xác. Định lý của Balian và Low cấm điều này với các hàm mũ. Nó không nói gì về các côsin, và với các côsin thì làm được.

Ta làm việc với các dãy trên $\mathbb{Z}$. Cho $N \ge 1$. Các khối có độ dài $2N$ và bước dịch $N$, nên mỗi mẫu nằm trong hai khối. Cho cửa sổ $w[0], \dots, w[2N - 1]$ là thực với
$$ w[2N - 1 - n] = w[n] , \qquad w[n]^2 + w[n + N]^2 = 1 \quad (0 \le n < N) . $$ {#eq:tfrq-pb}
Điều kiện thứ nhất là một tính đối xứng. Điều kiện thứ hai là điều kiện cộng chồng với $v = w$. *Cửa sổ sin* $w[n] = \sin \frac{\pi (n + 1/2)}{2N}$ thỏa mãn cả hai (@exr:tfrq-sine-window). Các vectơ là
$$ \varphi_{m, k}[mN + n] = w[n] \, c_k[n] , \qquad c_k[n] = \sqrt{\frac2N} \, \cos \Big( \frac\pi N \Big( n + \frac12 + \frac N2 \Big) \Big( k + \frac12 \Big) \Big) , $$ {#eq:tfrq-mdct}
với $0 \le n < 2N$, và bằng $0$ tại mọi vị trí khác. Ở đây $m \in \mathbb{Z}$ là số thứ tự của khối và $0 \le k < N$. Một khối gồm $2N$ mẫu chỉ có $N$ tần số.

::: theorem thm:tfrq-mdct (Các côsin nhân với cửa sổ) {lean="none: the orthonormal basis of windowed cosines needs the Princen-Bradley condition and the time domain aliasing cancellation, which has no short proof from Mathlib"}
Nếu $w$ thỏa mãn @eq:tfrq-pb, các vectơ $\varphi_{m, k}$, $m \in \mathbb{Z}$, $0 \le k < N$, là một cơ sở trực chuẩn của $\ell^2(\mathbb{Z})$.
:::

::: proof
Ta chứng tỏ rằng mỗi khối trả lại các mẫu của nó cộng với một ảnh gương, và các ảnh gương của những khối kề nhau triệt tiêu nhau.

*Bước 1: hạt nhân.* Với một số nguyên $r$ không phải là bội của $2N$, tổng $\sum_{k=0}^{N-1} \cos \frac{\pi r (k + 1/2)}{N}$ là $\frac{\sin \pi r}{2 \sin(\pi r/2N)} = 0$. Với $r = 0$ và $r = 4N$ nó là $N$, và với $r = 2N$ nó là $-N$. Tích của hai côsin bằng một nửa tổng của hai côsin, nên với $r = n - n'$ và $r = n + n' + 1 + N$ ta được
$$ \sum_{k=0}^{N-1} c_k[n] \, c_k[n'] = \delta_{n', n} - \delta_{n', N - 1 - n} + \delta_{n', 3N - 1 - n} , \qquad 0 \le n, n' < 2N . $$ {#eq:tfrq-mdct-kernel}
Ở đây $\delta_{a, b}$ là $1$ khi $a = b$ và là $0$ trong trường hợp còn lại. Số hạng thứ hai cần $n < N$ và số hạng thứ ba cần $n \ge N$, nên nhiều nhất một trong hai khác $0$. Với $N$ lẻ, số hạng đó có thể gặp số hạng thứ nhất tại $n' = n$, và khi đó hai giá trị cộng với nhau.

*Bước 2: một khối.* Cho $x$ có hữu hạn giá trị khác không, và cho $z_m = \sum_k \langle \varphi_{m, k}, x \rangle \, \varphi_{m, k}$. Với $0 \le j < N$, từ @eq:tfrq-mdct-kernel ta được, trong nửa đầu của khối $m$ và trong nửa sau của khối $m - 1$,
$$ \begin{aligned} z_m[mN + j] &= w[j]^2 \, x[mN + j] - w[j] \, w[N - 1 - j] \, x[mN + N - 1 - j] , \\ z_{m-1}[mN + j] &= w[N + j]^2 \, x[mN + j] + w[N + j] \, w[2N - 1 - j] \, x[mN + N - 1 - j] . \end{aligned} $$ {#eq:tfrq-mirror}

*Bước 3: triệt tiêu.* Theo tính đối xứng của $w$, $w[N + j] = w[N - 1 - j]$ và $w[2N - 1 - j] = w[j]$. Vậy hai số hạng gương triệt tiêu nhau trong tổng. Theo điều kiện thứ hai trong @eq:tfrq-pb phần còn lại là $x[mN + j]$. Các khối khác bằng $0$ tại vị trí này, nên
$$ x = \sum_{m, k} \langle \varphi_{m, k}, x \rangle \, \varphi_{m, k} , \qquad \lVert x \rVert^2 = \sum_{m, k} |\langle \varphi_{m, k}, x \rangle|^2 . $$ {#eq:tfrq-mdct-parseval}
Công thức thứ hai là tích trong của công thức thứ nhất với $x$. Các dãy hữu hạn trù mật trong $\ell^2(\mathbb{Z})$, nên công thức thứ hai đúng với mọi $x \in \ell^2(\mathbb{Z})$, và các vectơ là một khung chặt với $A = 1$.

*Bước 4: các chuẩn.* Với $\cos^2 \alpha = \frac12 (1 + \cos 2\alpha)$,
$$ \lVert \varphi_{m, k} \rVert^2 = \frac1N \sum_{n=0}^{2N-1} w[n]^2 + \frac1N \sum_{n=0}^{2N-1} w[n]^2 \cos \Big( \frac{2\pi}{N} \Big( n + \frac12 + \frac N2 \Big) \Big( k + \frac12 \Big) \Big) . $$
Tổng thứ nhất là $N$ theo @eq:tfrq-pb. Các góc tại $n$ và tại $2N - 1 - n$ cộng lại bằng $6\pi (k + \frac12) = 6\pi k + 3\pi$, nên các côsin của chúng đối nhau, và tổng thứ hai là $0$. Vậy mọi chuẩn đều bằng $1$. Bây giờ @eq:tfrq-mdct-parseval với $x = \varphi_{m, k}$ trở thành $1 = 1 + \sum |\langle \varphi_{m', k'}, \varphi_{m, k} \rangle|^2$, trong đó tổng lấy theo mọi cặp khác. Vậy các vectơ là trực chuẩn, và theo @eq:tfrq-mdct-parseval chúng đầy đủ.
:::

Ánh xạ từ $x$ đến các số $y_m[k] = \langle \varphi_{m, k}, x \rangle$ là **biến đổi côsin rời rạc cải biên**. @fig:tfrq-mdct cho thấy ba trong số các vectơ này.

::: figure fig:tfrq-mdct {fig=c6-tfrq-mdct width=0.9}
Các vectơ $\varphi_{0, 2}$, $\varphi_{1, 3}$ và $\varphi_{2, 1}$ của cửa sổ sin với $N = 16$, từ ba khối kề nhau (từ trên xuống dưới). Các đường mảnh là các cửa sổ. Các vectơ chồng lên nhau, nhưng từng đôi trực giao.
:::

::: algorithm alg:tfrq-mdct (Biến đổi côsin có chồng lấn)
1. đầu vào: một bản ghi $x$ có độ dài $MN$, được nối dài bằng các số không, và một cửa sổ $w$ có độ dài $2N$ với @eq:tfrq-pb
2. với mỗi khối $m = -1, \dots, M - 1$ và mỗi $k = 0, \dots, N - 1$
3. đặt $y_m[k] = \sum_{n=0}^{2N-1} w[n] \, c_k[n] \, x[mN + n]$
4. đường về: đặt $x = 0$, và với mỗi khối cộng $w[n] \sum_k y_m[k] \, c_k[n]$ vào $x[mN + n]$ với $0 \le n < 2N$
:::

```go file=examples/C6/timefreq/timefreq.go region=mdct
M := len(x) / N
y := make([][]float64, M+1)
for m := range y {
    y[m] = make([]float64, N)
    for n := range 2 * N {
        p := (m-1)*N + n
        if p < 0 || p >= len(x) {
            continue
        }
        for k := range N {
            y[m][k] += w[n] * cosine(N, n, k) * x[p]
        }
    }
}
return y
```

Ở dạng này chương trình cần $2N^2$ phép nhân cho mỗi khối. Một biến đổi côsin nhanh giảm số này xuống một bội của $N \log_2 N$.

::: example ex:tfrq-mdct (Tín hiệu khối viết theo các côsin)
Cho $x = (3, 5, 4, 8, 13, 11, 7, 5)$ và $N = 4$, với cửa sổ sin. Nửa đầu của $w$ là $0.1951, 0.5556, 0.8315, 0.9808$. Có ba khối, vì nửa đầu và nửa cuối đều cần một khối ghép cặp:

| $m$ | $y_m[0], \ y_m[1], \ y_m[2], \ y_m[3]$ | năng lượng |
| --- | --- | --- |
| $-1$ | $-7.072, \ -3.130, \ 0.617, \ 0.889$ | $60.98$ |
| $0$ | $-20.038, \ -0.519, \ 3.074, \ -0.295$ | $411.33$ |
| $1$ | $-0.890, \ 1.528, \ -0.156, \ -1.594$ | $5.69$ |

Các năng lượng cộng lại bằng $478 = \lVert x \rVert^2$. Hệ số lớn nhất chứa $84.0$ phần trăm của nó, và hai hệ số lớn nhất chứa $94.5$ phần trăm. Theo @eq:tfrq-mirror, khối $0$ trả lại các mẫu $x[0], \dots, x[3]$ trộn với ảnh gương của chúng, và khối $-1$ loại bỏ ảnh gương này.

Cửa sổ hộp $w = \frac{1}{\sqrt2}$ cũng thỏa mãn @eq:tfrq-pb. Với nó, hai hệ số lớn nhất chỉ chứa $81.7$ phần trăm. Cửa sổ hộp cắt bản ghi ở hai đầu của mỗi khối, và các bước nhảy trải năng lượng ra nhiều tần số.
:::

Một bộ mã hóa giữ các hệ số lớn, làm tròn chúng, và bỏ các hệ số nhỏ. Theo đẳng thức Parseval, năng lượng của sai số bằng năng lượng của các thay đổi trong các hệ số. Cách dựng này cũng dùng được trên đường thẳng: các cửa sổ trơn và các côsin cho những cơ sở trực chuẩn của $L^2(\mathbb{R})$ có cửa sổ tốt cả theo thời gian lẫn theo tần số [@mallat2009, Chapter 8]. Điều này không trái với định lý của Balian và Low. Một côsin là tổng của hai hàm mũ, nên mỗi vectơ có hai hộp trong mặt phẳng, tại $\xi$ và tại $-\xi$.

::: check chk:tfrq-mdct
1. $w[n]$ có thể nhận những giá trị nào với $N = 1$?
2. Biến đổi cho bao nhiêu hệ số với một bản ghi gồm $M$ khối, mỗi khối $N$ mẫu?
3. Một bộ mã hóa bỏ mọi hệ số của @ex:tfrq-mdct trừ hai hệ số lớn nhất. Chuẩn của sai số của bản ghi là bao nhiêu?
:::
