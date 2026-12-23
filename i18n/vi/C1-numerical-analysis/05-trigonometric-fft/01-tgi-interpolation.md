---
title: Nội suy dữ liệu tuần hoàn
source: content/C1-numerical-analysis/05-trigonometric-fft/01-tgi-interpolation.md
source_hash: "17b20b8d"
translator: agent
reviewed_by: ""
---

Một trạm thời tiết ghi nhiệt độ mỗi 3 giờ, nên nó có $N = 8$ giá trị mỗi ngày. Dữ liệu lặp lại, gần đúng, từ ngày này sang ngày khác. Để ước lượng nhiệt độ lúc 10:00, hay thời điểm có nhiệt độ cao nhất trong ngày, ta muốn có một hàm tuần hoàn trơn đi qua 8 giá trị đó. Đổi thang của ngày thành $[0, 2\pi)$, và đặt
$$ x_j = \frac{2\pi j}{N}, \qquad f_j = f(x_j), \qquad j = 0, \dots, N - 1 . $$ {#eq:tgi-points}
Ta tìm đa thức nội suy trong các tổ hợp của các sóng $e^{ikx} = \cos kx + i \sin kx$.

## Những sóng nào

Đặt $\omega = \omega_N = e^{2\pi i/N}$, như trong A2. Tại các điểm, $e^{ikx_j} = \omega^{jk}$. Vì $\omega^{N} = 1$, các sóng $e^{ikx}$ và $e^{i(k + N)x}$ có cùng giá trị tại cả $N$ điểm. Vậy các điểm chỉ thấy $N$ sóng khác nhau, và $N$ hệ số là đúng số cần có. Ta lấy $N$ sóng có tần số thấp nhất, tức là các sóng với $\lvert k \rvert \le N/2$. Với $N$ lẻ, đây đúng là $N$ sóng. Với $N$ chẵn thì thừa một sóng: $e^{iNx/2}$ và $e^{-iNx/2}$ trùng nhau tại các điểm, vì cả hai bằng $(-1)^{j}$ ở đó. Ta giữ trung bình của chúng, $\cos(Nx/2)$.

Các hệ số đến từ các mẫu. Hệ số Fourier chính xác @eq:cip-fourier-coefficient là $c_k = \frac{1}{2\pi} \int_0^{2\pi} f(x) e^{-ikx} \, dx$. Công thức hình thang với $N$ điểm, với một hàm tuần hoàn thì cho mỗi điểm cùng trọng số $2\pi/N$, thay nó bằng
$$ \tilde{c}_k = \frac{1}{N} \sum_{j = 0}^{N - 1} f_j \, \omega^{-jk} = \frac{F_k}{N}, \qquad F_k = \sum_{j = 0}^{N - 1} f_j \, \omega^{-jk} . $$ {#eq:tgi-coefficients}
Vectơ $(F_0, \dots, F_{N - 1})$ là [[discrete-fourier-transform|biến đổi Fourier rời rạc]] của $f$ không có thừa số $1/\sqrt{N}$ của @def:cip-dft: $F_k = \sqrt{N} X_k$. Phần lớn các chương trình, trong đó có gói Go của chúng ta, dùng dạng không chuẩn hóa này. Ta gọi $\tilde{c}_k$ là các hệ số Fourier rời rạc. Chúng tuần hoàn theo $k$, $\tilde{c}_{k + N} = \tilde{c}_k$, nên $\tilde{c}_{-k} = \tilde{c}_{N - k}$.

::: proposition prop:tgi-inverse (Biến đổi ngược)
Với mỗi vectơ $f \in \mathbb{C}^{N}$,
$$ f_j = \sum_{k = 0}^{N - 1} \tilde{c}_k \, \omega^{jk} = \frac{1}{N} \sum_{k = 0}^{N - 1} F_k \, \omega^{jk}, \qquad j = 0, \dots, N - 1 . $$ {#eq:tgi-inverse}
Biến đổi ngược cũng là một biến đổi thuận: $f = \frac{1}{N} \overline{G}$, trong đó $G$ là biến đổi của vectơ $\overline{F}$.
:::

::: proof
Theo @prop:cip-dft-unitary, ma trận $U$ với các phần tử $\omega^{jk}/\sqrt{N}$ là unita, và $F = \sqrt{N} \, U^{*} f$. Vậy $f = U U^{*} f = \frac{1}{\sqrt{N}} U F$, đó là @eq:tgi-inverse. Với khẳng định thứ hai, $G_j = \sum_k \overline{F_k} \, \omega^{-jk}$, nên $\overline{G_j} = \sum_k F_k \, \omega^{jk} = N f_j$.
:::

::: lean prop:tgi-inverse
:::

Vậy một chương trình cho biến đổi thuận cũng tính được biến đổi ngược, với hai phép lấy liên hợp và một phép chia cho $N$.

## Đa thức nội suy

::: definition def:tgi-interpolant (Đa thức nội suy lượng giác)
Cho $f_0, \dots, f_{N - 1}$ là các mẫu tại các điểm @eq:tgi-points. Với $N = 2n + 1$ lẻ, **đa thức nội suy lượng giác** là
$$ p(x) = \sum_{k = -n}^{n} \tilde{c}_k \, e^{ikx} . $$
Với $N = 2n$ chẵn, nó là
$$ p(x) = \sum_{k = -n + 1}^{n - 1} \tilde{c}_k \, e^{ikx} + \tilde{c}_n \cos nx . $$ {#eq:tgi-interpolant}
Trong cả hai trường hợp, $\tilde{c}_k$ cho bởi @eq:tgi-coefficients.
:::

::: lean def:tgi-interpolant
:::

Ta viết $\mathcal{T}_N$ cho không gian sinh bởi các sóng của định nghĩa: $e^{ikx}$ với $\lvert k \rvert \le n$ khi $N$ lẻ, và $e^{ikx}$ với $\lvert k \rvert < n$ cùng với $\cos nx$ khi $N$ chẵn. Trong cả hai trường hợp, nó có số chiều $N$.

::: theorem thm:tgi-interpolant (Nội suy lượng giác)
Đa thức nội suy lượng giác $p$ thỏa mãn $p(x_j) = f_j$ với $j = 0, \dots, N - 1$, và nó là hàm duy nhất trong $\mathcal{T}_N$ có các giá trị này. Nếu mọi $f_j$ đều thực thì $p(x)$ thực với mọi $x$ thực.
:::

::: proof
Tại $x_j$ ta có $e^{ikx_j} = \omega^{jk}$, và với $N$ chẵn còn có $\cos nx_j = (-1)^{j} = \omega^{jn}$. Mỗi chỉ số $k$ trong tổng của định nghĩa đồng dư theo mod $N$ với đúng một chỉ số trong $\{0, \dots, N - 1\}$, và cả $\omega^{jk}$ lẫn $\tilde{c}_k$ chỉ phụ thuộc vào $k$ mod $N$. Vậy $p(x_j) = \sum_{k = 0}^{N - 1} \tilde{c}_k \, \omega^{jk} = f_j$ theo @prop:tgi-inverse.

Ánh xạ gửi một hàm của $\mathcal{T}_N$ đến $N$ giá trị của nó tại các điểm là tuyến tính, từ một không gian có số chiều $N$ vào $\mathbb{C}^{N}$. Ta đã chỉ ra rằng nó là toàn ánh, nên nó cũng là đơn ánh, và đa thức nội suy trong $\mathcal{T}_N$ là duy nhất.

Với $f_j$ thực, $\overline{\tilde{c}_k} = \frac{1}{N} \sum_j f_j \, \omega^{jk} = \tilde{c}_{-k}$. Vậy các số hạng ứng với $k$ và $-k$ là liên hợp của nhau và tổng của chúng là thực, số hạng $k = 0$ là thực, và với $N$ chẵn, hệ số $\tilde{c}_n = \frac{1}{N} \sum_j (-1)^{j} f_j$ là thực.
:::

::: lean thm:tgi-interpolant
:::

Với dữ liệu thực, cặp số hạng $k$ và $-k$ là $2 \operatorname{Re}(\tilde{c}_k e^{ikx}) = a_k \cos kx + b_k \sin kx$ với $a_k = 2 \operatorname{Re} \tilde{c}_k$ và $b_k = -2 \operatorname{Im} \tilde{c}_k$. Vậy $p$ là một tổng các côsin và sin, trong đó côsin cao nhất bị chia đôi, theo nghĩa hệ số của nó là $\tilde{c}_n$ chứ không phải $2\tilde{c}_n$.

::: example ex:tgi-four (Bốn mẫu)
Lấy $N = 4$ và $f = (1, 2, 3, 4)$. Ở đây $\omega = i$, và @eq:tgi-coefficients cho $F = (10, -2 + 2i, -2, -2 - 2i)$, nên $\tilde{c}_0 = \frac{5}{2}$, $\tilde{c}_1 = -\frac{1}{2} + \frac{1}{2} i$, $\tilde{c}_2 = -\frac{1}{2}$ và $\tilde{c}_{-1} = \tilde{c}_3 = -\frac{1}{2} - \frac{1}{2} i$. Khi đó
$$ p(x) = \frac{5}{2} - \cos x - \sin x - \frac{1}{2} \cos 2x . $$
Tại $x = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}$, nó nhận các giá trị $1, 2, 3, 4$.
:::

Hàm Go `DFT` tính @eq:tgi-coefficients bằng tổng trực tiếp, với một bảng $N$ lũy thừa $\omega^{-m}$:

```go file=examples/C1/fourier/fourier.go region=dft
n := len(f)
w := make([]complex128, n) // w[m] = exp(-2 pi i m/N)
for m := range w {
    w[m] = cmplx.Rect(1, -2*math.Pi*float64(m)/float64(n))
}
F := make([]complex128, n)
for k := 0; k < n; k++ {
    var s complex128
    for j := 0; j < n; j++ {
        s += f[j] * w[j*k%n]
    }
    F[k] = s
}
return F
```

Trong @fig:tgi-opening, các mẫu của $e^{\sin 2x}$ được biến đổi theo cách này, rồi $p$ được tính giá trị trên một lưới mịn. Đa thức nội suy này khác đa thức nội suy của Chương 3 trên cùng các điểm: nó tuần hoàn, và sai số của nó giảm nhanh khi $N$ tăng. @sec:tgi-aliasing giải thích vì sao.

Một phản ví dụ cho thấy vì sao số hạng cao nhất phải là một côsin. Với $N = 2n$ chẵn, thay $\cos nx$ bằng $\sin nx$. Tại các điểm, $\sin nx_j = \sin \pi j = 0$, nên không gian mới có một hàm triệt tiêu tại mọi điểm, và phép nội suy không còn duy nhất. Nếu ta thay $\cos nx$ bằng $e^{inx}$ thì phép nội suy lại duy nhất, nhưng đa thức nội suy của dữ liệu thực không thực: với $f = (1, -1, 1, -1)$, nó là $e^{2ix}$ chứ không phải $\cos 2x$.

::: pitfall pit:tgi-index-order
Một chương trình FFT trả về $F_0, \dots, F_{N - 1}$, và phần tử có chỉ số $k > N/2$ thuộc về tần số $k - N$. Nếu bạn lấy tổng $\sum_{k = 0}^{N - 1} \tilde{c}_k e^{ikx}$ với các chỉ số như khi lưu, kết quả vẫn nhận các giá trị $f_j$ tại các điểm, nhưng giữa các điểm nó dao động mạnh với các tần số đến $N - 1$. Đổi chỉ số $k$ thành $k - N$ khi $k > N/2$, và chia đôi côsin tại $k = N/2$.
:::

::: check chk:tgi-interpolation
1. Tìm đa thức nội suy của các mẫu $(3, 0, 0)$ với $N = 3$.
2. Với $N$ chẵn, chứng minh rằng $\tilde{c}_{N/2}$ là trung bình đan dấu $\frac{1}{N} \sum_j (-1)^{j} f_j$.
3. Số chiều của $\mathcal{T}_6$ là bao nhiêu, và những sóng nào sinh ra nó?
:::
