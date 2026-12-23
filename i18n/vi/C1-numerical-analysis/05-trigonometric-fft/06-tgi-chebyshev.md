---
title: Tính hệ số Chebyshev bằng FFT
source: content/C1-numerical-analysis/05-trigonometric-fft/06-tgi-chebyshev.md
source_hash: "eb459137"
translator: agent
reviewed_by: ""
---

Chương 4 tính các hệ số $c_0, \dots, c_n$ của đa thức nội suy Chebyshev bằng tổng @eq:bap-coeff-sum, với chi phí $O(n^{2})$ phép toán. Với $n = 10^{4}$, một bậc thường gặp ở các hàm có chi tiết nhỏ, đó là $10^{8}$ côsin và tích. Phép thế $x = \cos \theta$ biến bài toán thành phép nội suy lượng giác của chương này, và khi đó FFT làm phần việc này với $O(n \log n)$.

## Từ khoảng đến đường tròn

Cho $f$ liên tục trên $[-1, 1]$ và đặt $F(\theta) = f(\cos \theta)$. Khi đó $F$ tuần hoàn chu kỳ $2\pi$ và là hàm chẵn, $F(-\theta) = F(\theta)$. Các điểm Chebyshev $x_j = \cos(j\pi/n)$ của @def:itp-chebyshev-points là ảnh của các góc cách đều $\theta_j = j\pi/n$, như @fig:tgi-chebyshev cho thấy.

::: figure fig:tgi-chebyshev {fig=c1-tgi-chebyshev width=0.85}
Ánh xạ $x = \cos \theta$. 9 góc $\theta_j = j\pi/8$, cách đều trên nửa trên của đường tròn đơn vị, chiếu xuống các điểm Chebyshev $x_j = \cos \theta_j$ trên $[-1, 1]$ (màu nhấn). Khoảng cách giữa các điểm là $1 - \cos \frac{\pi}{8} = 0.076$ ở hai đầu và $0.38$ ở giữa.
:::

Mở rộng các góc ra cả đường tròn: $\theta_j = j\pi/n$ với $j = 0, \dots, 2n - 1$, đó là $N = 2n$ điểm cách đều của @eq:tgi-points. Các mẫu $g_j = F(\theta_j)$ thỏa mãn $g_{2n - j} = g_j$, vì $\cos(2\pi - \theta) = \cos \theta$. Vậy $n + 1$ giá trị của $f$ tại các điểm Chebyshev cho $2n$ mẫu của $F$ trên đường tròn. Đa thức nội suy lượng giác của các mẫu này chỉ có các côsin, và $\cos k\theta = T_k(\cos \theta)$. Vậy nó là một đa thức bậc $n$ theo $x = \cos \theta$, và nó nhận các giá trị $f(x_j)$. Theo tính duy nhất trong Chương 3, nó là đa thức nội suy Chebyshev. Nói cách khác, phép nội suy Chebyshev trên $[-1, 1]$ là phép nội suy lượng giác của $F$ trên đường tròn, và hiện tượng Runge không thể xảy ra vì cùng lý do mà các điểm cách đều dùng tốt cho các hàm tuần hoàn.

## Biến đổi côsin

Biến đổi của một dãy chẵn là một tổng các côsin.

::: definition def:tgi-dct (Biến đổi côsin rời rạc)
**Biến đổi côsin rời rạc** của các số thực $y_0, \dots, y_n$ là danh sách
$$ Y_k = \sum_{j = 0}^{n}{}'' \, y_j \cos \frac{jk\pi}{n}, \qquad k = 0, \dots, n , $$
trong đó dấu phẩy kép chia đôi các số hạng $j = 0$ và $j = n$.
:::

::: lean def:tgi-dct
:::

Các biến đổi côsin khác đặt các mẫu tại các trung điểm $(j + \frac{1}{2})\pi/n$; định dạng ảnh JPEG dùng một trong các biến đổi đó.

::: proposition prop:tgi-chebyshev-dct (Hệ số Chebyshev bằng một FFT)
Cho $g_j = f(\cos(j\pi/n))$ với $j = 0, \dots, n$, mở rộng bởi $g_{2n - j} = g_j$ đến $j = 0, \dots, 2n - 1$, và cho $G$ là biến đổi không chuẩn hóa độ dài $2n$ của $g$. Khi đó $G_k = 2 Y_k$ là số thực, trong đó $Y$ là biến đổi côsin rời rạc của $g_0, \dots, g_n$. Các hệ số của @eq:bap-coeff-sum là $c_k = G_k/n$ với $0 < k < n$, và $c_0 = G_0/(2n)$, $c_n = G_n/(2n)$.
:::

::: proof
Ở đây $\omega_{2n}^{-jk} = e^{-ijk\pi/n}$. Trong tổng $G_k = \sum_{j = 0}^{2n - 1} g_j e^{-ijk\pi/n}$, ghép số hạng $j$ với số hạng $2n - j$ khi $1 \le j \le n - 1$. Vì $g_{2n - j} = g_j$ và $e^{-i(2n - j)k\pi/n} = e^{ijk\pi/n}$, mỗi cặp bằng $2 g_j \cos(jk\pi/n)$. Các số hạng không được ghép là $j = 0$, cho $g_0$, và $j = n$, cho $g_n \cos k\pi$. Vậy $G_k = 2 \sum''_{j} g_j \cos(jk\pi/n) = 2 Y_k$. So sánh với @eq:bap-coeff-sum, tức là $c_k = \frac{2}{n} Y_k$ với $c_0$ và $c_n$ bị chia đôi, ta được khẳng định.
:::

::: lean prop:tgi-chebyshev-dct
:::

Hàm Go dựng dãy chẵn, gọi FFT rồi đọc ra các phần thực:

```go file=examples/C1/fourier/fourier.go region=chebyshev-coeffs-fft
g := make([]complex128, 2*n) // g_j = f(cos(j pi/n)), an even sequence of period 2n
for j := 0; j <= n; j++ {
    g[j] = complex(f(math.Cos(float64(j)*math.Pi/float64(n))), 0)
}
for j := n + 1; j < 2*n; j++ {
    g[j] = g[2*n-j]
}
FFT(g)
a := make([]float64, n+1)
for k := 0; k <= n; k++ {
    a[k] = real(g[k]) / float64(n)
}
a[0] /= 2
a[n] /= 2
return a
```

Phép thử của gói kiểm tra nó theo hai cách. Với một đa thức bậc $n$, nó trả về các hệ số chính xác. Với $e^{x}$ và $n = 16$, các hệ số khớp với $2 I_k(1)$ của @sec:bap-series với sai lệch dưới $10^{-15}$.

## Chi phí

FFT độ dài $2n$ tốn $n \log_2 (2n)$ phép nhân, so với $(n + 1)^{2}$ cho tổng trực tiếp: với $n = 2^{14}$, khoảng $2.5 \cdot 10^{5}$ so với $2.7 \cdot 10^{8}$. FFT phức của một dãy chẵn thực làm phí công, và các biến đổi thực và biến đổi côsin chuyên dụng tiết kiệm được một thừa số khoảng 4; @exr:tgi-dct-half-length dựng một biến đổi như vậy. Chiều ngược lại, từ các $c_k$ đến các giá trị $f(x_j)$, là cùng tổng côsin đó với $j$ và $k$ đổi chỗ cho nhau.

Một phản ví dụ: các giá trị tại các điểm cách đều $x_j = -1 + 2j/n$ cho các mẫu của $F$ tại các góc $\arccos x_j$ không cách đều, và không FFT nào áp dụng được. Đa thức nội suy trên các điểm này cũng chính là đa thức mà Chương 3 đã chỉ ra là không ổn định.

::: pitfall pit:tgi-chebyshev-kind
Các điểm Chebyshev của Chương 3 gồm cả hai đầu mút $\pm 1$. Một số chương trình dùng thay vào đó các không điểm của $T_{n + 1}$, $\cos((2j + 1)\pi/(2n + 2))$, ứng với các góc tại các trung điểm. Các hệ số của chúng đến từ loại biến đổi côsin kia, không có các số hạng bị chia đôi. Trộn các điểm của loại này với công thức của loại kia cho các hệ số sai mà không có cảnh báo nào, nên hãy kiểm tra chương trình trên một đa thức có các hệ số đã biết.
:::

::: check chk:tgi-chebyshev
1. Với $n = 2$, viết dãy chẵn $g$ độ dài 4 cho $f(x) = x^2$ và tính biến đổi của nó.
2. Từ câu trả lời của bạn, dùng @prop:tgi-chebyshev-dct để tìm lại các hệ số của $x^2 = \frac{1}{2} T_0 + \frac{1}{2} T_2$.
3. Vì sao biến đổi $G$ của một dãy thực chẵn là số thực?
:::
