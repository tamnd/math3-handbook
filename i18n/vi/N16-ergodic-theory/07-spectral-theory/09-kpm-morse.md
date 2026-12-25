---
title: "Dãy Thue-Morse, bằng chứng minh và bằng tính toán"
source: content/N16-ergodic-theory/07-spectral-theory/09-kpm-morse.md
source_hash: "c36d6f08"
translator: agent
reviewed_by: ""
---

Cho $X_\zeta$ là hệ của phép thế Thue-Morse với phép dịch $T$ (@ex:uqe-thue-morse), và đặt $f(x) = (-1)^{x_0}$. Theo @eq:uqe-any-place mỗi từ có một tần suất trong dãy chẵn lẻ $s_0, s_1, \dots$, bằng độ đo của nó trong $X_\zeta$. Vậy các giới hạn @eq:kpm-correlation tồn tại, và $\gamma(n) = \hat\sigma(n)$ với $\sigma = \sigma_f$.

Ta tính $\gamma(2n)$ từ $s_{2k+2n}s_{2k} = s_{k+n}s_k = s_{2k+1+2n}s_{2k+1}$. Với $\gamma(2n+1)$ các tích tại các vị trí $2k$ và $2k + 1$ là $-s_{k+n}s_k$ và $-s_{k+n+1}s_k$. Vậy ta có
$$ \gamma(2n) = \gamma(n) , \qquad \gamma(2n + 1) = -\tfrac12 \big( \gamma(n) + \gamma(n + 1) \big) \qquad (n \ge 0) . $$ {#eq:kpm-morse-rules}
Với $n = 0$ quy tắc thứ hai nói rằng $3\gamma(1) = -1$.

::: algorithm alg:kpm-morse (Các tương quan của dãy Thue-Morse)
Đầu vào: một số $N \ge 1$. Đầu ra: các phân số $\gamma(0), \dots, \gamma(N)$.

1. Đặt $\gamma(0) = 1$ và $\gamma(1) = -\frac13$.
2. Với $i = 2, \dots, N$ đặt $k = \lfloor \frac i2 \rfloor$. Nếu $i$ chẵn, đặt $\gamma(i) = \gamma(k)$. Nếu $i$ lẻ, đặt $\gamma(i) = -\frac12(\gamma(k) + \gamma(k + 1))$.
:::

Với $i \ge 3$ lẻ ta có $k + 1 < i$, nên bước 2 dùng các giá trị đã biết. Với $n = 9, \dots, 17$ các giá trị là $\frac16, 0, -\frac16, \frac13, -\frac16, 0, \frac16, -\frac13, \frac1{12}$. Với $N = 16, 64, 256, 1024, 4096$ các trung bình của $\gamma(n)^2$ trên $0 \le n < N$ là $0.11806$, $0.04384$, $0.01685$, $0.00663$ và $0.00265$. Có vẻ chúng dần tới $0$. Các con số này không thể chứng minh điều đó, nhưng các quy tắc thì có thể.

::: theorem thm:kpm-morse (Độ đo phổ của dãy Thue-Morse)
Độ đo $\sigma$ không có nguyên tử, và nó kỳ dị đối với độ đo Lebesgue.
:::

::: proof
*Không có nguyên tử.* Đặt $S(N) = \sum_{n<N} \gamma(n)^2$ và $C(N) = \sum_{n<N} \gamma(n)\gamma(n + 1)$. Theo @eq:kpm-morse-rules ta có
$$ S(2N) = S(N) + \tfrac14 \sum_{n<N} \big( \gamma(n) + \gamma(n + 1) \big)^2 = \tfrac32 S(N) + \tfrac12 C(N) + \tfrac14 \big( \gamma(N)^2 - 1 \big) $$ {#eq:kpm-morse-sum}
và $C(2N) = \sum_{n<N} \gamma(2n + 1) (\gamma(n) + \gamma(n + 1)) = -\frac12 \sum_{n<N} (\gamma(n) + \gamma(n + 1))^2 \le 0$. Vì $\lvert \gamma(N) \rvert \le 1$, ta được $S(2N) \le \frac32 S(N)$ với mỗi $N$ chẵn. Vậy khi đi từ $N$ đến $2N$, trung bình $\frac1N S(N)$ được nhân với một thừa số không lớn hơn $\frac34$, và nó dần tới $0$ dọc theo các lũy thừa của $2$. Theo @thm:kpm-wiener không có nguyên tử nào.

*Hai quy tắc cho độ đo.* Đặt $D(x) = 2x$ trên $\mathbb{T}$. Các hệ số của $D_*\sigma$ là $\hat\sigma(2n) = \hat\sigma(n)$, nên $D_*\sigma = \sigma$ theo @thm:kpm-herglotz. Đặt $\tau_i(x) = \frac{x + i}{2}$ với $x \in [0, 1)$ và $i = 0, 1$, và đặt $\rho = \frac12 \big( (\tau_0)_*\sigma + (\tau_1)_*\sigma \big)$. Khi đó $\hat\rho(2n) = \hat\sigma(n)$ và $\hat\rho(2n + 1) = 0$. Độ đo $(1 - \cos 2\pi x)\rho$ có các hệ số $\hat\rho(k) - \frac12 ( \hat\rho(k - 1) + \hat\rho(k + 1) )$. Theo @eq:kpm-morse-rules đó là các số $\hat\sigma(k)$, nên
$$ \sigma = (1 - \cos 2\pi x) \cdot \tfrac12 \big( (\tau_0)_*\sigma + (\tau_1)_*\sigma \big) . $$ {#eq:kpm-morse-measure}

*Kỳ dị.* Viết $\sigma = \sigma_a + \sigma_s$ với $\sigma_a \ll m$ và $\sigma_s \perp m$ (@thm:radn-lebesgue-decomposition). Ánh xạ $D$ đưa các tập không của $m$ vào các tập không, nên $D_*\sigma_s \perp m$. Nó bảo toàn $m$, nên $D_*\sigma_a \ll m$, và theo tính duy nhất $D_*\sigma_a = \sigma_a$. Độ đo Lebesgue là ergodic đối với $D$ (@prop:mps-doubling), nên $\sigma_a = cm$ với một số $c \ge 0$, theo @lem:uqe-continuous. Vế phải của @eq:kpm-morse-measure cũng đưa các độ đo $\ll m$ tới các độ đo như vậy, và đưa các độ đo $\perp m$ tới các độ đo như vậy. Vậy $\sigma_a$ thỏa mãn cùng phương trình đó. Với $\sigma_a = cm$ phương trình nói rằng $cm = (1 - \cos 2\pi x)cm$. Do đó $c = 0$.
:::

Vậy $\sigma$ không phải là một tổng của các khối lượng điểm và cũng không có mật độ. Nó là độ đo của một hàm, và ta không khẳng định rằng nó là kiểu phổ tối đại. Các số $\gamma(n)$ không dần tới $0$ (@exr:kpm-morse-limit).

## Các độ đo từ dữ liệu

Làm thế nào để thấy được độ đo của một dãy cho trước? Với các số $s_0, \dots, s_{N-1}$, *chu kỳ đồ* là
$$ I_N(x) = \frac1N \Big\lvert \sum_{k<N} s_k e^{-2\pi i k x} \Big\rvert^2 . $$ {#eq:kpm-periodogram}

::: proposition prop:kpm-periodogram (Các chu kỳ đồ hội tụ)
Cho $(s_k)$ là một dãy số thực bị chặn mà các tương quan @eq:kpm-correlation tồn tại với mọi $n \ge 0$. Có đúng một độ đo $\sigma$ trên $\mathbb{T}$ với $\hat\sigma(n) = \gamma(n)$, và $\int \varphi I_N \, dm \to \int \varphi \, d\sigma$ với mỗi $\varphi \in C(\mathbb{T})$.
:::

::: proof
Với $n \ge 0$ các tích phân của $e_n I_N$ và $e_{-n}I_N$ là $\frac1N \sum_{k<N-n} s_{k+n}s_k$, và tổng này dần tới $\gamma(n)$. Theo @eq:kpm-square các hệ số của $I_N m$ là xác định dương, nên danh sách $\gamma(\lvert n \rvert)$ cũng vậy, và @thm:kpm-herglotz cho $\sigma$. Sự hội tụ đúng với các đa thức lượng giác, và theo @cor:sw-trigonometric nó đúng với mỗi $\varphi$, vì các khối lượng bị chặn.
:::

Với dãy Thue-Morse và $N = 2^n$, tổng trong @eq:kpm-periodogram là một tích của $n$ thừa số, vì $s_{k + 2^j} = -s_k$ với $k < 2^j$:
$$ \sum_{k<2^n} s_k e^{-2\pi i k x} = \prod_{j=0}^{n-1} \Big( 1 - e^{-2\pi i 2^j x} \Big) , \qquad I_{2^n}(x) = \prod_{j=0}^{n-1} 2 \sin^2(\pi 2^j x) . $$ {#eq:kpm-morse-product}
Tại $x = \frac13$ và tại $x = \frac23$ mật độ là $(\frac32)^n$, trong khi khối lượng của nó vẫn là $1$ (@fig:kpm-morse-density).

::: figure fig:kpm-morse-density {fig=n16-kpm-morse-density width=0.95}
Các mật độ $I_{2^n}$ của dãy Thue-Morse với $n = 3$, $6$ và $9$. Các thang đo của chiều cao khác nhau.
:::

::: algorithm alg:kpm-periodogram (Chu kỳ đồ)
Đầu vào: các số $s_0, \dots, s_{N-1}$ và một số $K \ge N$ là lũy thừa của hai. Đầu ra: $I_N(\frac jK)$ với $0 \le j < K$.

1. Đặt $s_k = 0$ với $N \le k < K$.
2. Tính $A_j = \sum_{k<K} s_k e^{-2\pi i jk/K}$ bằng cách chia đôi: với các tổng $E_j$ và $O_j$ có độ dài $\frac K2$ cho các vị trí chẵn và các vị trí lẻ, ta có $A_j = E_j + e^{-2\pi i j/K}O_j$ và $A_{j + K/2} = E_j - e^{-2\pi i j/K}O_j$.
3. Trả về $\frac1N \lvert A_j \rvert^2$.
:::

Đây là phép biến đổi Fourier nhanh. Nó có $\log_2 K$ mức với $K$ phép cộng ở mỗi mức. Hàm `Transform` là bước 2.

```go file=examples/N16/spectral/spectral.go region=transform
// Transform returns the sums of a[k] e^(-2 pi i j k / n) over k, for
// 0 <= j < n. The length n of a must be a power of 2.
func Transform(a []complex128) []complex128 {
    n := len(a)
    if n == 1 {
        return []complex128{a[0]}
    }
    even := make([]complex128, n/2)
    odd := make([]complex128, n/2)
    for k := range n / 2 {
        even[k], odd[k] = a[2*k], a[2*k+1]
    }
    e, o := Transform(even), Transform(odd)
    out := make([]complex128, n)
    for j := range n / 2 {
        w := cmplx.Rect(1, -2*math.Pi*float64(j)/float64(n)) * o[j]
        out[j], out[j+n/2] = e[j]+w, e[j]-w
    }
    return out
}
```

Trung bình của $K$ giá trị này là $\frac1N \sum s_k^2$. Bảng dưới đây cho kết quả với ba dãy của @fig:kpm-opening khi $K = 2N$. Số thứ nhất là giá trị lớn nhất. Số thứ hai là tỉ lệ của tổng nằm trong một phần trăm các giá trị lớn nhất, với số các giá trị được làm tròn xuống thành số nguyên. @fig:kpm-periodogram cho thấy các chu kỳ đồ với $N = 2^{10}$.

| $N$ | phép quay | đồng xu | tính chẵn lẻ |
| --- | --- | --- | --- |
| $2^6$ | $25.9$, $0.203$ | $4.77$, $0.037$ | $10.8$, $0.084$ |
| $2^{10}$ | $391$, $0.860$ | $5.78$, $0.052$ | $55.0$, $0.255$ |
| $2^{14}$ | $6273$, $0.980$ | $9.91$, $0.056$ | $279$, $0.451$ |

::: figure fig:kpm-periodogram {fig=n16-kpm-periodogram width=0.95}
Các chu kỳ đồ của ba dãy với $N = 1024$ tại các điểm $\frac{j}{2048}$ trong $[0, \frac12]$. Các thang đo của chiều cao khác nhau.
:::

Với phép quay, giá trị lớn nhất tăng như $N$, giống như với một khối lượng điểm. Với đồng xu nó tăng chậm, và tỉ lệ này vẫn nhỏ. Ở đây chu kỳ đồ hội tụ tới mật độ $1$ trong các tích phân của @prop:kpm-periodogram. Tại một điểm thì điều này có thể sai. Với các dấu độc lập có xác suất bằng nhau, $I_N(0)$ có trung bình $1$ và mômen bậc hai $3 - \frac2N$, nên nó không dần tới $1$ theo trung bình bình phương. Với dãy chẵn lẻ giá trị lớn nhất tăng chậm hơn $N$, và tỉ lệ này tăng. Điều này phù hợp với @thm:kpm-morse. Nhưng một bảng gồm hữu hạn số hạng không thể loại trừ một nguyên tử nhỏ hay một mật độ nhỏ.

## Các hệ của chương

Bảng dưới đây tập hợp những gì ta đã tìm được. Ở đây $\alpha$ là số vô tỉ.

| Hệ | $U$ unita | Trị riêng | Các độ đo $\sigma_f$ trên $L^2_0(\mu)$ | Nhân tử Kronecker |
| --- | --- | --- | --- | --- |
| phép quay theo $\alpha$ | có | $e^{2\pi i k\alpha}$ | các tổng của các khối lượng điểm | chính hệ đó |
| ánh xạ nhân đôi | không | $1$ | các mật độ | một điểm |
| phép dịch Bernoulli hai phía | có | $1$ | các mật độ, phổ Lebesgue đếm được | một điểm |
| ánh xạ con mèo | có | $1$ | các mật độ, phổ Lebesgue đếm được | một điểm |
| tích lệch của @ex:kpm-skew | có | $e^{2\pi i k\alpha}$ | các khối lượng điểm cộng với các mật độ | phép quay theo $\alpha$ |

::: check chk:kpm-morse
1. Tính $\gamma(18)$ và $\gamma(19)$.
2. Tính $I_4(x)$ của dãy chẵn lẻ tại $x = \frac12$ và tại $x = \frac13$.
3. Giá trị lớn nhất của một chu kỳ đồ với $N$ số hạng $\pm 1$ không lớn hơn $N$. Vì sao, và khi nào nó bằng $N$?
:::
