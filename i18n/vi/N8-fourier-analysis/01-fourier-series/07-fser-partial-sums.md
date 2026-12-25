---
title: "Tính duy nhất và sự hội tụ tuyệt đối"
source: content/N8-fourier-analysis/01-fourier-series/07-fser-partial-sums.md
source_hash: "0650120a"
translator: agent
reviewed_by: ""
---

## Tính duy nhất

::: theorem thm:fser-uniqueness (Tính duy nhất của các hệ số) {lean="none: Mathlib has uniqueness of coefficients in L2 by the Hilbert basis but not in L1"}
Cho $f \in L^1(\mathbb{T})$ với $\hat f(n) = 0$ với mọi $n \in \mathbb{Z}$. Khi đó $f = 0$ hầu khắp nơi. Vậy hai hàm của $L^1(\mathbb{T})$ có cùng các hệ số thì bằng nhau hầu khắp nơi.
:::

::: proof
*Bước 1: một hàm liên tục.* Cho $g$ liên tục trên $\mathbb{T}$ với $\hat g(n) = 0$ với mọi $n$. Khi đó $g \in L^2(\mathbb{T})$ và $\langle e_n, g \rangle = \hat g(n) = 0$ với mọi $n$. Theo @thm:hilb-trig-complete, hệ $(e_n)$ là đầy đủ, nên $\lVert g \rVert_2 = 0$. Một hàm liên tục với $\int |g|^2 = 0$ thì bằng $0$ tại mọi điểm.

*Bước 2: làm trơn.* Cho $0 < \delta < \pi$, và cho $h_\delta$ là hàm lều của Mục 1.6. Theo @thm:fser-convolution, $f * h_\delta$ liên tục, và các hệ số của nó là $\hat f(n) \hat h_\delta(n) = 0$. Theo bước 1, $f * h_\delta = 0$.

*Bước 3: giới hạn.* Vì $h_\delta \ge 0$ có trung bình $1$ và triệt tiêu khi $\delta \le |\varphi| \le \pi$,
$$ (f * h_\delta)(\theta) - f(\theta) = \frac{1}{2\pi} \int_{-\delta}^{\delta} \big( f(\theta - \varphi) - f(\theta) \big) h_\delta(\varphi) \, d\varphi $$
với hầu hết mọi $\theta$. Lấy giá trị tuyệt đối, lấy tích phân theo $\theta$, rồi đổi thứ tự tích phân theo định lý Tonelli:
$$ \lVert f * h_\delta - f \rVert_1 \le \frac{1}{2\pi} \int_{-\delta}^{\delta} \lVert f(\cdot - \varphi) - f \rVert_1 \, h_\delta(\varphi) \, d\varphi \le \sup_{|\varphi| \le \delta} \lVert f(\cdot - \varphi) - f \rVert_1 . $$
Theo @lem:fser-translation, vế phải dần tới $0$ khi $\delta \to 0$. Vì $f * h_\delta = 0$, vế trái bằng $\lVert f \rVert_1$ với mọi $\delta$. Vậy $\lVert f \rVert_1 = 0$.
:::

## Hội tụ tuyệt đối

::: theorem thm:fser-absolute-convergence (Các hệ số khả tổng) {lean="none: thư viện này chỉ có kết quả cho hàm liên tục, chưa có cho hàm khả tích"}
Cho $f \in L^1(\mathbb{T})$ với $\sum_{n \in \mathbb{Z}} |\hat f(n)| < \infty$. Khi đó $S_N f$ hội tụ đều trên $\mathbb{T}$ tới một hàm liên tục $g$, và $f = g$ hầu khắp nơi. Nếu $f$ liên tục thì $S_N f \to f$ đều.
:::

::: proof
Các số hạng $\hat f(n) e^{i n \theta}$ bị chặn bởi $|\hat f(n)|$, với tổng hữu hạn. Theo tiêu chuẩn M (@thm:weierstrass-m-test), áp dụng cho phần thực và phần ảo, $S_N f$ hội tụ đều tới một hàm $g$. Hàm này liên tục theo @thm:nsp-uniform-limit. Với $m$ cố định, $S_N f(\theta) e^{-i m \theta} \to g(\theta) e^{-i m \theta}$ đều, nên theo @thm:uniform-limit-integral và @eq:fser-orthogonality
$$ \hat g(m) = \lim_{N \to \infty} \frac{1}{2\pi} \int_{-\pi}^{\pi} S_N f(\theta) e^{-i m \theta} \, d\theta = \hat f(m) . $$
Theo @thm:fser-uniqueness, $f = g$ hầu khắp nơi. Nếu $f$ liên tục thì $f - g$ liên tục và bằng $0$ hầu khắp nơi, nên $f = g$ tại mọi điểm.
:::

::: corollary cor:fser-c2-convergence (Sự hội tụ cho một hàm trơn) {lean="none: a rate of uniform convergence of partial sums; Mathlib has no such bound"}
Cho $f \in C^1(\mathbb{T})$ với $f'$ thuộc lớp $C^1$ từng khúc. Khi đó với $N \ge 1$
$$ \sup_{\theta} |f(\theta) - S_N f(\theta)| \le \frac{2 \lVert f'' \rVert_1}{N} . $$
:::

::: proof
Theo @prop:fser-decay với $k = 2$, $|\hat f(n)| \le \lVert f'' \rVert_1 / n^2$ với $n \ne 0$, nên các hệ số khả tổng và $f = \sum \hat f(n) e_n$ đều. Vậy $|f - S_N f| \le \sum_{|n| > N} |\hat f(n)| \le 2 \lVert f'' \rVert_1 \sum_{n > N} n^{-2}$. Vì $n^{-2} < \int_{n-1}^{n} x^{-2} \, dx$, tổng cuối nhỏ hơn $\int_N^\infty x^{-2} \, dx = 1/N$.
:::

## Sóng tam giác

Sóng tam giác liên tục và thuộc lớp $C^1$ từng khúc, và các hệ số $\pi/2$ và $-2/(\pi n^2)$ với $n$ lẻ của nó là khả tổng. Theo @thm:fser-absolute-convergence, chuỗi của nó hội tụ đều về nó:
$$ |\theta| = \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\cos k \theta}{k^2} \qquad (|\theta| \le \pi) . $$ {#eq:fser-triangle-sum}

::: corollary cor:fser-odd-squares (Tổng các nghịch đảo bình phương)
$$ \sum_{k \text{ odd}} \frac{1}{k^2} = \frac{\pi^2}{8} , \qquad \sum_{n = 1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Đặt $\theta = 0$ trong @eq:fser-triangle-sum: $0 = \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} k^{-2}$. Với tổng thứ hai, các số hạng chẵn là $\sum_m (2m)^{-2} = \frac14 \sum_n n^{-2}$. Vậy $\frac34 \sum_n n^{-2} = \pi^2/8$.
:::

::: lean cor:fser-odd-squares
:::

N7 đã tìm ra tổng thứ hai từ đẳng thức Parseval cho sóng răng cưa (@prop:hilb-basel). Ở đây nó đến từ sự hội tụ tại một điểm. Sai số của tổng riêng là
$$ |\theta| - S_N(\theta) = -\frac{4}{\pi} \sum_{k \text{ odd}, \, k > N} \frac{\cos k\theta}{k^2} , $$
và độ lớn của nó lớn nhất tại $\theta = 0$ và $\theta = \pm \pi$, nơi mọi cosin đều bằng $\pm 1$. Vậy sai số sup là $\frac{4}{\pi} \big( \frac{\pi^2}{8} - \sum_{k \text{ odd}, \, k \le N} k^{-2} \big)$. @fig:fser-triangle cho thấy các tổng và sai số của chúng.

::: figure fig:fser-triangle {fig=n8-fser-triangle width=0.95}
Trái: sóng tam giác $|\theta|$ (màu đen) và các tổng riêng $S_1$ (nét đứt), $S_5$ (nét chấm) và $S_{10}$ (nét liền) của nó. Phải: các sai số $|\theta| - S_N$ với cùng kiểu nét. Mỗi sai số có độ lớn lớn nhất tại $0$ và tại $\pm\pi$, với các sai số sup $0.2976$, $0.1052$ và $0.0635$. Vì các hệ số chẵn bằng $0$, nên $S_{10} = S_9$.
:::

::: algorithm alg:fser-partial-sum (Một tổng riêng tại một điểm)
1. đầu vào: các hệ số $c_n$ với $|n| \le N$, cấp $N$, một điểm $\theta$
2. $s \leftarrow c_0$
3. với $n = 1, \dots, N$:
4. | $s \leftarrow s + c_n e^{i n \theta} + c_{-n} e^{-i n \theta}$
5. trả về $s$
:::

```go file=examples/N8/fseries/fseries.go region=partialsum
s := c(0)
for n := 1; n <= N; n++ {
    s += c(n)*cmplx.Rect(1, float64(n)*theta) + c(-n)*cmplx.Rect(1, -float64(n)*theta)
}
```

## Chuỗi cosin

N3 đã chứng minh rằng $\sum \cos(k x)/k^2$ hội tụ đều trên $[0, 2\pi]$, và hứa sẽ cho tổng của nó (@ex:nsp-cosine-series). Tổng đó như sau.

::: proposition prop:fser-cosine-series (Một chuỗi cosin)
Với $0 \le x \le 2\pi$,
$$ \sum_{k = 1}^{\infty} \frac{\cos k x}{k^2} = \frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4} . $$ {#eq:fser-cosine-series}
:::

::: proof
Đặt $g(x) = \frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4}$ trên $[0, 2\pi]$. Khi đó $g(0) = g(2\pi) = \pi^2/6$, nên $g$ mở rộng thành một hàm liên tục trên $\mathbb{T}$. Nó thuộc lớp $C^1$ từng khúc, với $g'(x) = (x - \pi)/2$ trên $(0, 2\pi)$. Đây là $-1$ nhân với sóng răng cưa $(\pi - x)/2$ của A2, mà các hệ số là $-i/(2n)$ với $n \ne 0$ và $0$ với $n = 0$ (@ex:cip-sawtooth). Vậy $\widehat{g'}(n) = i/(2n)$, và theo @prop:fser-derivative
$$ \hat g(n) = \frac{\widehat{g'}(n)}{i n} = \frac{1}{2 n^2} \qquad (n \ne 0) . $$
Ngoài ra $2\pi \hat g(0) = \int_0^{2\pi} g = \frac{\pi^3}{3} - \pi^3 + \frac{2\pi^3}{3} = 0$. Các hệ số khả tổng và $g$ liên tục, nên theo @thm:fser-absolute-convergence, với mọi $x$,
$$ g(x) = \sum_{n \ne 0} \frac{e^{i n x}}{2 n^2} = \sum_{k = 1}^{\infty} \frac{\cos k x}{k^2} . $$
:::

::: lean prop:fser-cosine-series
:::

@fig:fser-cosine-series cho thấy dạng đóng cùng với dải của N3.

::: figure fig:fser-cosine-series {fig=n8-fser-cosine-series width=0.6}
Tổng $\frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4}$ của $\sum \cos(k x)/k^2$ trên $[0, 2\pi]$ (nét liền), trong dải có nửa bề rộng $t_2 = \pi^2/6 - \frac54 \approx 0.395$ của tiêu chuẩn M. Tổng riêng $s_2 = \cos x + \frac14 \cos 2x$ (nét đứt) nằm trong dải và chạm cạnh dưới của dải tại $0$ và $2\pi$, nơi mọi cosin đều bằng $1$.
:::

::: check chk:fser-partial-sums
1. Dùng @eq:fser-cosine-series để tìm $\sum_{k \ge 1} (-1)^{k+1} / k^2$.
2. Giải thích theo hai cách vì sao các hệ số của sóng vuông không khả tổng: từ giá trị của chúng, và từ bước nhảy.
3. Trong các hàm $\theta^2$ trên $[-\pi, \pi]$, $|\sin \theta|$ và sóng răng cưa, hàm nào có các hệ số khả tổng?
:::
