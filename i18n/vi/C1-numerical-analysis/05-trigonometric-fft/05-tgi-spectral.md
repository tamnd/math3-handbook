---
title: Đạo hàm phổ
source: content/C1-numerical-analysis/05-trigonometric-fft/05-tgi-spectral.md
source_hash: "c9183d6b"
translator: agent
reviewed_by: ""
---

Một vệ tinh báo vị trí của nó tại $N$ thời điểm cách đều trong một vòng quỹ đạo, và ta muốn có vận tốc của nó tại cùng các thời điểm đó. Sai phân trung tâm $(f_{j + 1} - f_{j - 1})/(2h)$ với $h = 2\pi/N$ có sai số cỡ $h^{2}$. Với 64 mẫu của $e^{\sin x}$, nó vẫn sai ở chữ số thứ ba. Đa thức nội suy lượng giác gợi ý một cách khác: lấy đạo hàm đa thức nội suy và tính giá trị của đạo hàm tại các điểm.

## Đạo hàm của đa thức nội suy

Cho $N = 2n$ chẵn. Lấy đạo hàm từng số hạng của @eq:tgi-interpolant cho
$$ p'(x) = \sum_{k = -n + 1}^{n - 1} ik \, \tilde{c}_k \, e^{ikx} - n \tilde{c}_n \sin nx . $$
Tại các điểm, $\sin nx_j = \sin \pi j = 0$, nên số hạng cao nhất mất đi. Việc tính các giá trị $p'(x_j)$ từ các mẫu theo cách này được gọi là **đạo hàm phổ**, và kết quả là đạo hàm phổ của các mẫu.

::: proposition prop:tgi-spectral-derivative (Đạo hàm phổ)
Cho $N = 2n$ và $h = 2\pi/N$. Các giá trị $w_j = p'(x_j)$ của đạo hàm của đa thức nội suy lượng giác là
$$ w_j = \sum_{k = 0}^{N - 1} d_k \, \tilde{c}_k \, \omega^{jk}, \qquad d_k = \begin{cases} ik & 0 \le k < n , \\ 0 & k = n , \\ i(k - N) & n < k < N . \end{cases} $$ {#eq:tgi-spectral-transform}
Ở dạng ma trận, $w = D f$ với
$$ D_{jl} = \frac{1}{2} (-1)^{j - l} \cot \frac{(j - l) h}{2} \quad (j \ne l), \qquad D_{jj} = 0 . $$ {#eq:tgi-spectral-matrix}
:::

::: proof
Công thức thứ nhất là đạo hàm ở trên, với chỉ số $k < 0$ được lưu tại $k + N$ như trong @prop:tgi-inverse. Với ma trận, lấy các mẫu của vectơ đơn vị $e_l$. Theo tính tuyến tính, $p = \sum_l f_l S(x - x_l)$, trong đó $S$ là đa thức nội suy của $(1, 0, \dots, 0)$. Mọi hệ số của nó là $\tilde{c}_k = 1/N$, nên
$$ S(x) = \frac{1}{N} \Bigl( \sum_{k = -n + 1}^{n - 1} e^{ikx} + \cos nx \Bigr) = \frac{1}{N} \Bigl( \frac{\sin (n - \frac{1}{2}) x}{\sin \frac{x}{2}} + \cos nx \Bigr) = \frac{1}{N} \sin nx \cot \frac{x}{2} , $$
trong đó bước giữa lấy tổng một chuỗi hình học và bước cuối dùng $\sin (n - \frac{1}{2}) x = \sin nx \cos \frac{x}{2} - \cos nx \sin \frac{x}{2}$. Khi đó $D_{jl} = S'(x_j - x_l)$. Tại $x = mh$ với $m \ne 0$, $\sin nx = \sin \pi m = 0$ và $\cos nx = (-1)^{m}$, nên chỉ còn lại số hạng chứa $\frac{d}{dx} \sin nx$: $S'(mh) = \frac{1}{N} n (-1)^{m} \cot \frac{mh}{2} = \frac{1}{2} (-1)^{m} \cot \frac{mh}{2}$. Tại $m = 0$, $S$ là hàm chẵn, nên $S'(0) = 0$.
:::

::: lean prop:tgi-spectral-derivative
:::

Với $N = 4$, $h = \pi/2$, và @eq:tgi-spectral-matrix cho các hàng $D_{0,\cdot} = (0, \frac{1}{2}, 0, -\frac{1}{2})$ và các dịch vòng của nó. Vậy đạo hàm phổ là $(f_{j + 1} - f_{j - 1})/2$, trong khi sai phân trung tâm chia cho $2h = \pi$. Với $\sin x$, có các mẫu $(0, 1, 0, -1)$, công thức phổ cho $(1, 0, -1, 0)$, các giá trị chính xác của $\cos x$. Sai phân trung tâm cho $2/\pi$ lần các giá trị này.

Ma trận này đầy, và mỗi hàng dùng mọi mẫu. Áp dụng nó tốn $N^{2}$ phép toán, trong khi @eq:tgi-spectral-transform tốn hai FFT và $N$ tích. Hàm Go dùng phép biến đổi:

```go file=examples/C1/fourier/fourier.go region=spectral-derivative
n := len(v)
F := make([]complex128, n)
for j := range v {
    F[j] = complex(v[j], 0)
}
FFT(F)
for k := 0; k < n; k++ {
    switch {
    case k < n/2:
        F[k] *= complex(0, float64(k)) // multiply c_k by ik
    case k == n/2:
        F[k] = 0 // the halved top term cos(Nx/2) has derivative 0 at the points
    default:
        F[k] *= complex(0, float64(k-n)) // index k stands for k - N
    }
}
IFFT(F)
d := make([]float64, n)
for j := range d {
    d[j] = real(F[j])
}
return d
```

## Độ chính xác

Cùng lập luận đã cho @eq:tgi-alias-bound chặn sai số của đạo hàm bởi $2 \sum_{\lvert k \rvert \ge N/2} \lvert k \rvert \lvert c_k \rvert$. Nếu $f$ giải tích trong một dải, thừa số $\lvert k \rvert$ thêm vào không làm thay đổi tốc độ cấp số nhân. Ví dụ Go của gói in ra sai số lớn nhất của cả hai phương pháp với $f(x) = e^{\sin x}$:

```text
N    spectral  central
8    4.3e-03   3.4e-01
16   1.8e-07   9.4e-02
32   4.7e-15   2.6e-02
64   1.2e-14   6.5e-03
```

Gấp đôi $N$ thì sai số của sai phân trung tâm chia cho 4, như $h^{2}$ dự đoán. Sai số phổ gần như bình phương lên sau mỗi lần gấp đôi, cho đến khi nó đạt mức làm tròn tại $N = 32$. @fig:tgi-spectral cho thấy toàn bộ khoảng và thêm sai phân bậc 4, $(-f_{j + 2} + 8 f_{j + 1} - 8 f_{j - 1} + f_{j - 2})/(12h)$.

::: figure fig:tgi-spectral {fig=c1-tgi-spectral width=0.95}
Sai số lớn nhất của đạo hàm của $e^{\sin x}$ trên $N$ điểm, $N = 4, 6, \dots, 64$, trên các thang lũy thừa của mười. Các đường cong là sai phân trung tâm bậc 2 (màu đen), sai phân bậc 4 (nét đứt, các chấm rỗng) và đạo hàm phổ (màu nhấn). Các sai phân giảm theo các đường có hệ số góc $-2$ và $-4$. Sai số phổ giảm nhanh hơn và đạt $10^{-14}$ tại $N = 32$.
:::

## Nhiễu và làm trơn

Thừa số $ik$ trong @eq:tgi-spectral-transform làm cho các tần số cao lớn hơn. Nếu các mẫu mang nhiễu độ lớn $\varepsilon$ thì nhiễu trong đạo hàm tăng như $\varepsilon N$. Một phản ví dụ: thêm nhiễu ngẫu nhiên độ lớn $10^{-6}$ vào các mẫu của $e^{\sin x}$. Với $N = 256$, đạo hàm phổ khi đó có sai số $2.3 \cdot 10^{-4}$, tệ hơn với $N = 64$, khi sai số là $4.1 \cdot 10^{-5}$. Nhiều dữ liệu hơn lại cho kết quả tệ hơn.

Cách khắc phục là cắt các tần số cao trước khi lấy đạo hàm: đặt $\tilde{c}_k = 0$ với $\lvert k \rvert > K$. Các hệ số của $e^{\sin x}$ xuống dưới $10^{-15}$ gần $k = 16$, và với $K = 16$, sai số với $N = 256$ giảm xuống $9.8 \cdot 10^{-6}$. Việc chọn $K$ cân bằng giữa sai số của phép cắt và nhiễu bị khuếch đại.

::: pitfall pit:tgi-second-derivative
Với đạo hàm cấp một, hệ số $\tilde{c}_{N/2}$ được nhân với 0. Với đạo hàm cấp hai thì không được như vậy: $\frac{d^2}{dx^2} \cos nx = -n^{2} \cos nx$, và $\cos nx_j = (-1)^{j} \ne 0$. Vậy đạo hàm cấp hai nhân $\tilde{c}_k$ với $-k^{2}$ với mọi $k$, với $-n^{2}$ tại $k = n$. Áp dụng đạo hàm cấp một hai lần cho một ma trận khác, $D^{2}$, ma trận này làm mất tần số cao nhất.
:::

::: check chk:tgi-spectral
1. Dùng @eq:tgi-spectral-transform để tìm đạo hàm phổ của các mẫu của $\cos 2x$ trên $N = 8$ điểm.
2. Viết hàng thứ hai của $D$ với $N = 4$.
3. Với nhiễu độ lớn $10^{-8}$ và $N = 1024$, nhiễu trong đạo hàm phổ vào khoảng bao nhiêu?
:::
