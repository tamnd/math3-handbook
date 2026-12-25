---
title: "Tính toán"
source: content/N13-harmonic-analysis/03-hilbert-transform/09-hht-computing.md
source_hash: "57a51797"
translator: agent
reviewed_by: ""
---

## Biến đổi trên một lưới

Một chương trình biết $f$ tại hữu hạn điểm. Phương pháp đơn giản nhất nhân biến đổi Fourier rời rạc với $-i \operatorname{sgn}$.

::: algorithm alg:hht-fft (Biến đổi Hilbert bằng biến đổi Fourier rời rạc)
Đầu vào: một chu kỳ $L$, một số chẵn $n$, và các giá trị $f_j = f(-\frac L2 + j \frac Ln)$ với $0 \le j < n$.

1. Tính biến đổi Fourier rời rạc $c_k$ của các giá trị.
2. Đặt $c_0 = c_{n/2} = 0$. Nhân $c_k$ với $-i$ khi $0 < k < \frac n2$ và với $i$ khi $\frac n2 < k < n$.
3. Biến đổi ngược cho các giá trị xấp xỉ của $Hf(-\frac L2 + j \frac Ln)$.
:::

```go file=examples/N13/hilbert/hilbert.go region=fft
FFT(c, false)
c[0], c[n/2] = 0, 0
for k := 1; k < n/2; k++ {
    c[k] *= -1i
    c[n-k] *= 1i
}
FFT(c, true)
```

Chương trình tính hàm liên hợp tuần hoàn của các mẫu. Nhân của nó trên một chu kỳ $L$ là $\frac1L \cot \frac{\pi y}{L}$ thay cho $\frac{1}{\pi y}$ (@exr:hht-cotangent). Có hai sai số. Khoảng cách $\frac Ln$ giữa các điểm cho một sai số giảm nhanh với $f$ trơn. Chu kỳ cho một sai số mà một lưới mịn hơn không làm mất đi. Vì $\cot z = \frac1z - \frac z3 + \cdots$,
$$ \frac1L \cot \frac{\pi y}{L} - \frac{1}{\pi y} \approx - \frac{\pi y}{3 L^2} , \qquad \text{sai số} \approx - \frac{\pi}{3 L^2} \int (x - y) f(y) \, dy $$ {#eq:hht-period-error}
nếu $f$ tập trung gần $0$ và $|x|$ nhỏ hơn $L$ nhiều. Gần $\pm \frac L2$ hàm tuần hoàn phải chuyển từ phần đuôi $\frac{1}{\pi x} \int f$ sang số đối của nó. Vậy ở đó sai số vào khoảng $\frac{2}{\pi L} \int f$. Nó chỉ giảm như $\frac1L$, vì $Hf$ chỉ giảm như $\frac1x$.

::: example ex:hht-fft (Sai số với một hàm)
Với $f(x) = \frac{1}{1 + x^2}$ ta so sánh với $\frac{x}{1 + x^2}$. Khoảng cách giữa các điểm là $\frac{L}{n} = 0.0244$ ở mọi hàng.

| $L$ | $n$ | sai số lớn nhất với $\lvert x \rvert \le 10$ | $\frac{\pi^2}{3 L^2} \cdot 10$ | sai số lớn nhất trên lưới | $\frac2L$ |
|---|---|---|---|---|---|
| $100$ | $4096$ | $0.00327$ | $0.00329$ | $0.020$ | $0.020$ |
| $200$ | $8192$ | $0.00082$ | $0.00082$ | $0.010$ | $0.010$ |
| $400$ | $16384$ | $0.00020$ | $0.00021$ | $0.005$ | $0.005$ |

Các ước lượng giải thích cả hai cột sai số.
:::

## Các tập mức

Chứng minh của @thm:hht-stein-weiss cho thấy tập $\{ |H 1_E| > \alpha \}$ nằm ở đâu, với một hợp hữu hạn $E$ các khoảng. Hàm $H 1_E = \frac1\pi \log |R|$ đơn điệu giữa hai đầu mút kề nhau, vì $R$ đơn điệu ở đó và không có không điểm. Tại mỗi $a_i$ nó tiến tới $-\infty$ và tại mỗi $b_i$ nó tiến tới $\infty$. Vậy quanh mỗi đầu mút có một khoảng của tập, và phương pháp chia đôi tìm ra hai đầu của khoảng đó.

::: algorithm alg:hht-level-set (Tập mức với một hợp các khoảng)
Đầu vào: $a_1 < b_1 < a_2 < \dots < b_n$ và $\alpha > 0$. Đặt $D = |E| \coth \frac{\pi \alpha}{2}$.

1. Gọi $p_1 < \dots < p_{2n}$ là các đầu mút, $p_0 = a_1 - D$ và $p_{2n+1} = b_n + D$.
2. Với mỗi $j$ đặt $\lambda = -\alpha$ nếu $p_j$ là một $a_i$ nào đó, và $\lambda = \alpha$ nếu $p_j$ là một $b_i$ nào đó.
3. Tìm bằng phương pháp chia đôi các nghiệm của $H 1_E = \lambda$ trong $(p_{j-1}, p_j)$ và trong $(p_j, p_{j+1})$. Chúng là hai đầu của khoảng quanh $p_j$.
:::

```go file=examples/N13/hilbert/hilbert.go region=levelset
pts := []float64{}
for _, i := range e {
    pts = append(pts, i.A, i.B)
}
far := e.Length() / math.Tanh(math.Pi*alpha/2)
set := make(Union, len(pts))
for j, p := range pts {
    level := alpha // at a right end point
    if j%2 == 0 {
        level = -alpha // at a left end point
    }
    left, right := pts[0]-far, pts[len(pts)-1]+far
    if j > 0 {
        left = pts[j-1]
    }
    if j < len(pts)-1 {
        right = pts[j+1]
    }
    set[j] = Interval{e.root(p, left, level), e.root(p, right, level)}
}
```

Các cận ở phía ngoài là đúng: với $x \ge b_n + D$ mỗi hiệu $x - b_i$ ít nhất là $D$. Theo bất đẳng thức $1 + t \le e^t$ ta có $R(x) \le \exp \big( \sum \frac{b_i - a_i}{x - b_i} \big) \le \exp \big( \tanh \frac{\pi \alpha}{2} \big) \le e^{\pi \alpha / 2} < e^{\pi \alpha}$. Ở bên trái ảnh gương cho kết quả tương tự.

::: example ex:hht-level-set (Ba khoảng)
Với $E = [0, 0.25] \cup [0.5, 0.75] \cup [2, 2.5]$, có độ đo $1$, và $\alpha = \frac12$ chương trình tìm được các khoảng
$$ \begin{aligned} &(-0.1387, 0.0734), \ (0.2306, 0.2709), \ (0.4636, 0.5322), \\ &(0.7028, 0.8167), \ (1.9126, 2.0666), \ (2.3945, 2.6749) . \end{aligned} $$
Tổng độ dài của chúng là $0.86907$, như với một khoảng. Với hai mươi hợp ngẫu nhiên gồm không quá bảy khoảng và $\alpha = 0.1, 0.5, 1, 2$, độ đo khớp với @eq:hht-stein-weiss tới $10^{-9}$. Các phần ở trong và ở ngoài $E$ khớp với @ex:hht-law.
:::

::: check chk:hht-computing
1. Hàm $f$ có tích phân $0$ và tập trung gần $0$. Sai số ở rìa của chu kỳ thay đổi thế nào?
2. Trong @alg:hht-level-set phương pháp chia đôi dừng khi khoảng có độ dài cỡ sai số làm tròn. Những đầu mút nào của $E$ là nguy hiểm khi $\alpha$ lớn?
:::
