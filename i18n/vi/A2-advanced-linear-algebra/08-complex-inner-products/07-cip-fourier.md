---
title: Tổng Fourier và biến đổi Fourier rời rạc
source: content/A2-advanced-linear-algebra/08-complex-inner-products/07-cip-fourier.md
source_hash: "efcb386b"
translator: agent
reviewed_by: ""
---

Các hàm $e_k(x) = e^{ikx}$ trực chuẩn đối với @eq:cip-integral, theo @ex:cip-functions. Các tọa độ của một hàm dọc theo chúng là các hệ số Fourier của hàm đó. Khi ta lấy mẫu tại $N$ điểm, các $e_k$ trở thành cơ sở Fourier của $\mathbb{C}^N$ trong @fig:cip-opening, và các tọa độ trở thành biến đổi Fourier rời rạc.

## Hệ số Fourier và tổng Fourier

Cho $f$ là một hàm trên $[0, 2\pi]$ sao cho tích phân @eq:cip-integral có nghĩa. Các [[fourier-coefficient|hệ số Fourier]] của nó là các tích trong
$$ c_k = \langle e_k, f \rangle = \frac{1}{2\pi}\int_0^{2\pi} e^{-ikx}f(x)\,dx \qquad (k \in \mathbb{Z}) . $$ {#eq:cip-fourier-coefficient}
Liên hợp của $e_k$ là $e^{-ikx}$, nên dấu trừ ở số mũ đến từ vị trí thứ nhất. [Tổng Fourier]{.idx} bậc $N$ là
$$ S_Nf = \sum_{k=-N}^{N} c_k\,e_k . $$
Theo @eq:cip-projection, $S_Nf$ là phép chiếu trực giao của $f$ lên bao tuyến tính của $e_{-N}, \dots, e_N$. Vậy trong mọi đa thức lượng giác bậc không quá $N$, $S_Nf$ là đa thức gần $f$ nhất theo độ dài của @eq:cip-integral.

::: example ex:cip-sawtooth (Hàm răng cưa)
Cho $f(x) = (\pi - x)/2$ với $0 < x < 2\pi$. Xem như một hàm tuần hoàn, $f$ là một hàm răng cưa nhảy một bước $\pi$ tại mỗi bội của $2\pi$. Khi đó $c_0 = 0$, và với $k \neq 0$ tích phân từng phần cho
$$ c_k = -\frac{1}{4\pi}\int_0^{2\pi} x\,e^{-ikx}\,dx = -\frac{i}{2k} . $$
Các số hạng ứng với $k$ và $-k$ gộp lại thành một hàm sin: $c_ke^{ikx} + c_{-k}e^{-ikx} = -\frac{i}{2k}(e^{ikx} - e^{-ikx}) = \frac{\sin kx}{k}$. Vậy
$$ S_Nf(x) = \sin x + \frac{\sin 2x}{2} + \dots + \frac{\sin Nx}{N} . $$
:::

@fig:cip-fourier-sums vẽ $S_1f$, $S_3f$ và $S_{10}f$. Các tổng tiến gần $f$ hơn khi $N$ tăng, và giữa các bước nhảy chúng hội tụ về $f$. Gần mỗi bước nhảy các tổng vượt quá khoảng 9 phần trăm độ cao bước nhảy, với mọi $N$. Đây là [hiện tượng Gibbs]{.idx}. Vùng vượt quá hẹp dần, nên phần đóng góp của nó vào tích phân của $|f - S_Nf|^2$ tiến về 0.

::: figure fig:cip-fourier-sums {fig=a2-cip-fourier-sums width=0.95}
Các tổng Fourier $S_1f$, $S_3f$ và $S_{10}f$ (tô màu) của hàm răng cưa $f(x) = (\pi - x)/2$ (màu xám) trên $[0, 2\pi]$. Mỗi tổng là phép chiếu trực giao của $f$ lên các đa thức lượng giác có bậc tương ứng. Gần các bước nhảy tại $0$ và $2\pi$ các tổng vượt quá.
:::

Hàm răng cưa không liên tục, nhưng @eq:cip-integral vẫn có nghĩa với nó. Các chứng minh của @eq:cip-projection và @prop:cip-bessel không dùng quy tắc 3, nên chúng vẫn áp dụng được.

## Bất đẳng thức Bessel cho hệ số Fourier

Với mỗi $N$ danh sách $e_{-N}, \dots, e_N$ trực chuẩn, nên @prop:cip-bessel cho
$$ \sum_{k=-N}^{N} |c_k|^2 \le \lVert f \rVert^2 = \frac{1}{2\pi}\int_0^{2\pi} |f(x)|^2\,dx . $$
Cận này không phụ thuộc vào $N$, nên chuỗi $\sum_k |c_k|^2$ hội tụ, và $c_k \to 0$ khi $|k| \to \infty$.

Với hàm răng cưa, $|c_k|^2 = 1/(4k^2)$ và $\lVert f \rVert^2 = \frac{1}{2\pi}\int_0^{2\pi} \frac{(\pi - x)^2}{4}\,dx = \frac{\pi^2}{12}$. Trong @fig:cip-bessel-bars các tổng của các $|c_k|^2$ nằm dưới $\pi^2/12$ và tiến tới nó. Với mọi $f$ như vậy các tổng hội tụ về $\lVert f \rVert^2$. Đây là [định lý Parseval]{.idx}, và chứng minh của nó thuộc về giải tích. Với hàm răng cưa nó cho $2\sum_{k=1}^{\infty} \frac{1}{4k^2} = \frac{\pi^2}{12}$, tức là
$$ \sum_{k=1}^{\infty} \frac{1}{k^2} = \frac{\pi^2}{6} . $$

::: figure fig:cip-bessel-bars {fig=a2-cip-bessel-bars width=0.95}
Bất đẳng thức Bessel cho hàm răng cưa. Bên trái: các cột $|c_k|^2 = 1/(4k^2)$ với $-8 \le k \le 8$, vẽ cao gấp 10 lần. Bên phải: các tổng của các cột trên $|k| \le N$ với $N = 1, \dots, 20$ (chấm tô màu, cùng tỉ lệ) nằm dưới đường nét đứt tại $\lVert f \rVert^2 = \pi^2/12$, và tiến tới nó.
:::

## Cơ sở Fourier của $\mathbb{C}^N$

Máy tính lưu một tín hiệu dưới dạng $N$ mẫu $x = (x_0, \dots, x_{N-1})$ trong $\mathbb{C}^N$, đánh số từ 0. Cho $\omega = e^{2\pi i/N}$, một căn nguyên thủy bậc $N$ của đơn vị. Lấy mẫu $e_k$ tại $N$ điểm $2\pi j/N$ và chia cho $\sqrt N$. Ta được vectơ $f_k$ với các phần tử
$$ f_k(j) = \frac{\omega^{jk}}{\sqrt N} = \frac{e^{2\pi ijk/N}}{\sqrt N}, \qquad j = 0, \dots, N - 1 . $$
Vì $\omega^N = 1$, các vectơ $f_k$ và $f_{k+N}$ bằng nhau, nên có $N$ vectơ khác nhau $f_0, \dots, f_{N-1}$. @fig:cip-opening vẽ chúng với $N = 8$.

::: proposition prop:cip-dft-unitary (Cơ sở Fourier là trực chuẩn) {lean="none: Mathlib có biến đổi Fourier rời rạc trên ZMod N, nhưng không có ma trận unita của cơ sở Fourier của C mũ N"}
Với mỗi $N \ge 1$, các vectơ $f_0, \dots, f_{N-1}$ lập thành một cơ sở trực chuẩn của $\mathbb{C}^N$. Do đó ma trận $U$ cỡ $N \times N$ với các phần tử $U_{jk} = \omega^{jk}/\sqrt N$, có các cột là các $f_k$, là unita.
:::

::: proof
Theo @eq:cip-standard,
$$ \langle f_j, f_k \rangle = \frac1N\sum_{m=0}^{N-1} \overline{\omega^{mj}}\,\omega^{mk} = \frac1N\sum_{m=0}^{N-1} q^m, \qquad q = \omega^{k - j} , $$
vì $\overline{\omega} = \omega^{-1}$. Nếu $j = k$ thì $q = 1$ và tổng bằng $N$, nên $\langle f_k, f_k \rangle = 1$. Nếu $j \neq k$ thì $0 < |k - j| < N$, nên $q \neq 1$, trong khi $q^N = 1$. Tổng cấp số nhân là $(q^N - 1)/(q - 1) = 0$. Vậy danh sách là trực chuẩn. Một danh sách trực chuẩn gồm $N$ vectơ trong $\mathbb{C}^N$ là một cơ sở, và ma trận có các cột đó là unita theo phép kiểm tra 6 của @thm:cip-unitary-equivalent.
:::

## Biến đổi Fourier rời rạc

::: definition def:cip-dft (Biến đổi Fourier rời rạc)
**Biến đổi Fourier rời rạc** của $x$ trong $\mathbb{C}^N$ là vectơ $X = U^*x$ gồm các tọa độ của nó trong cơ sở Fourier:
$$ X_k = \langle f_k, x \rangle = \frac{1}{\sqrt N}\sum_{j=0}^{N-1} e^{-2\pi ijk/N}\,x_j, \qquad k = 0, \dots, N - 1 . $$
:::

::: lean def:cip-dft
:::

Tọa độ $X_k$ đo xem tín hiệu chứa bao nhiêu sóng $f_k$. Vì $U$ là unita, biến đổi ngược là $x = UX = \sum_k X_kf_k$, với dấu cộng ở số mũ. Theo @eq:cip-parseval biến đổi này giữ nguyên độ dài và tích trong: $\lVert X \rVert = \lVert x \rVert$ và $\langle X, Y \rangle = \langle x, y \rangle$.

::: example ex:cip-dft-four (Một biến đổi cấp 4)
Với $N = 4$, $\omega = i$ và $\sqrt N = 2$. Lấy $x = (1, 2, 3, 4)$. Các lũy thừa $e^{-2\pi ijk/4} = (-i)^{jk}$ cho
$$ X_0 = \tfrac12(1 + 2 + 3 + 4) = 5, \qquad X_1 = \tfrac12(1 - 2i - 3 + 4i) = -1 + i , $$
$$ X_2 = \tfrac12(1 - 2 + 3 - 4) = -1, \qquad X_3 = \tfrac12(1 + 2i - 3 - 4i) = -1 - i . $$
Để kiểm tra, $\lVert X \rVert^2 = 25 + 2 + 1 + 2 = 30 = 1 + 4 + 9 + 16 = \lVert x \rVert^2$.
:::

::: check chk:cip-dft-constant
Tìm biến đổi Fourier rời rạc của vectơ hằng $x = (1, 1, \dots, 1)$ của $\mathbb{C}^N$.
:::

Nhiều chương trình, trong đó có numpy, không đặt hệ số nào trong biến đổi và đặt $1/N$ trong biến đổi ngược. Biến đổi của chúng là $\sqrt N\,X$, và ma trận của nó không unita. Dạng của ta, với $1/\sqrt N$ ở cả hai phía, là cách chuẩn hóa duy nhất làm cho biến đổi là unita.

## Tính biến đổi

Công thức của @def:cip-dft tính mỗi $X_k$ như một tích trong có độ dài $N$.

::: algorithm alg:cip-dft (Biến đổi Fourier rời rạc)
1. đầu vào: một vectơ $x = (x_0, \dots, x_{N-1})$ của $\mathbb{C}^N$
2. với $m = 0, \dots, N - 1$:
3. | $w_m \leftarrow e^{-2\pi im/N}/\sqrt N$
4. với $k = 0, \dots, N - 1$:
5. | $X_k \leftarrow \sum_{j=0}^{N-1} w_{jk \bmod N}\,x_j$
6. trả về $X$
:::

Bước 5 dùng $\omega^{-jk} = \omega^{-(jk \bmod N)}$, nên $N$ căn ở bước 3 là tất cả các lũy thừa mà tổng cần đến. Hàm Go `DFT` làm theo các bước này.

```go file=examples/A2/fourier/fourier.go region=dft
n := len(x)
w := make([]complex128, n) // w[m] = exp(-2 pi i m/N)/sqrt N
for m := range w {
    w[m] = cmplx.Rect(1/math.Sqrt(float64(n)), -2*math.Pi*float64(m)/float64(n))
}
X := make([]complex128, n)
for k := 0; k < n; k++ {
    var sum complex128
    for j := 0; j < n; j++ {
        sum += w[j*k%n] * x[j] // conj(f_k(j)) x_j
    }
    X[k] = sum
}
return X
```

Phép thử kiểm tra $U^*U = I$ với $N \le 32$ và @ex:cip-dft-four. Hàm này tốn $N^2$ phép nhân phức, khoảng $2 \times 10^9$ cho một giây âm thanh ở 44100 mẫu mỗi giây. Biến đổi Fourier nhanh của Cooley và Tukey [@cooley1965] cần khoảng $N\log_2 N$ phép nhân khi $N$ là lũy thừa của 2. @exr:cip-fft suy ra nó.
