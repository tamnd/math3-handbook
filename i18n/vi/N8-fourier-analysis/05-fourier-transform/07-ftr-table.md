---
title: "Một bảng các biến đổi"
source: content/N8-fourier-analysis/05-fourier-transform/07-ftr-table.md
source_hash: "9096e914"
translator: agent
reviewed_by: ""
---

Mục 5.1 đã tính trực tiếp bốn biến đổi. Giờ đây định lý nghịch đảo kiểm tra chúng, biến một hàng thành một hàng khác, và thêm các hàng mới trên đường thẳng và trong $\mathbb{R}^n$.

## Nghịch đảo bốn ví dụ

Hàm Gauss là biến đổi của chính nó, nên @thm:ftr-inversion chỉ xác nhận rằng $(e^{-\pi \xi^2})^\vee = e^{-\pi x^2}$. Hàm $e^{-|x|}$ liên tục, và biến đổi $\frac{2}{1 + 4\pi^2 \xi^2}$ của nó khả tích. Phần 2 của @thm:ftr-inversion cho, với mọi $x$,
$$ e^{-|x|} = \int_{-\infty}^{\infty} \frac{2}{1 + 4\pi^2 \xi^2} \, e^{2\pi i x \xi} \, d\xi . $$ {#eq:ftr-exp-inverted}
Đặt $\xi = \frac{t}{2\pi}$ và $x = -2\pi s$. Kết quả là $\int \frac{1}{\pi(1 + t^2)} e^{-2\pi i s t} \, dt = e^{-2\pi |s|}$, hàng Cauchy của @ex:ftr-four. Mục 5.1 đã lấy hàng đó từ định lý thặng dư (@ex:res-cauchy-fourier); ở đây nó có được từ hàng của $e^{-|x|}$ mà không cần chu tuyến nào. Tổng quát, nếu $f$ và $\hat f$ khả tích thì biến đổi của $\hat f$ là $f(-x)$ hầu khắp nơi, nên mỗi hàng của bảng cho một hàng thứ hai.

Hàm hộp $\chi = \mathbf{1}_{[-1/2, 1/2]}$ thì khác. Biến đổi $\frac{\sin \pi \xi}{\pi \xi}$ của nó không khả tích, và cũng không thể khả tích: nếu không, theo phần 2 của @thm:ftr-inversion, $\chi$ sẽ bằng một hàm liên tục hầu khắp nơi. Tích phân nghịch đảo vẫn hội tụ dưới dạng một tích phân suy rộng. Ta cho $\chi$ giá trị $\frac12$ tại $\pm \frac12$.

::: proposition prop:ftr-dirichlet-integral (Nghịch đảo cho hàm hộp) {lean="none: an improper integral of the sinc function against a wave; Mathlib has no such limit"}
Với mọi $x$ thực,
$$ \lim_{R \to \infty} \int_{-R}^{R} \frac{\sin \pi \xi}{\pi \xi} \, e^{2\pi i x \xi} \, d\xi = \begin{cases} 1 , & |x| < \frac12 , \\ \frac12 , & |x| = \frac12 , \\ 0 , & |x| > \frac12 . \end{cases} $$
:::

::: proof
Phần ảo của hàm dưới dấu tích phân là hàm lẻ theo $\xi$, nên tích phân của nó trên $[-R, R]$ bằng $0$. Trong phần thực, $\sin \pi \xi \cos 2\pi x \xi = \frac12 \big( \sin \pi(1 + 2x)\xi + \sin \pi(1 - 2x)\xi \big)$. Với $a \ne 0$ thực, phép thế $u = \pi |a| \xi$ cho
$$ \int_{-R}^{R} \frac{\sin \pi a \xi}{\pi \xi} \, d\xi = \frac{2}{\pi} \operatorname{sgn}(a) \int_0^{\pi |a| R} \frac{\sin u}{u} \, du \longrightarrow \operatorname{sgn}(a) $$
theo @prop:res-dirichlet-integral, và tích phân bằng $0$ khi $a = 0$. Vậy giới hạn là $\frac12 \big( \operatorname{sgn}(1 + 2x) + \operatorname{sgn}(1 - 2x) \big)$, và nó nhận ba giá trị đã nêu.
:::

Vậy hàm hộp được khôi phục tại mọi điểm, với trung bình của hai giới hạn một phía tại mỗi bước nhảy. Đây là phiên bản trên đường thẳng của tiêu chuẩn Dirichlet và Jordan (@thm:fejr-jordan). Tích phân Dirichlet chỉ hội tụ có điều kiện. Chứng minh của nó trong N5 cần bổ đề Jordan (@thm:res-jordan-lemma) để bỏ thừa số $R$ khỏi cận trên nửa đường tròn lớn. Với $R = 100$, công thức hình thang của @alg:ftr-inverse trả về $0.9980$, $0.4995$ và $0.00068$ tại $x = 0$, $\frac12$ và $1$. Gần các bước nhảy, các tích phân bị cắt vọt quá, như trong hiện tượng Gibbs của @thm:fejr-gibbs.

## Hàm tam giác

Cho $\Lambda(x) = \max(1 - |x|, 0)$. Tích phân $(\chi * \chi)(x)$ là độ dài của $[-\frac12, \frac12] \cap [x - \frac12, x + \frac12]$, tức là $\Lambda(x)$. Theo @thm:ftr-convolution,
$$ \hat \Lambda(\xi) = \Big( \frac{\sin \pi \xi}{\pi \xi} \Big)^2 . $$
Biến đổi này khả tích, vì nó không vượt quá $\min(1, \frac{1}{\pi^2 \xi^2})$, và $\Lambda$ liên tục. Phần 2 của @thm:ftr-inversion tại $x = 0$ cho
$$ \int_{-\infty}^{\infty} \Big( \frac{\sin \pi \xi}{\pi \xi} \Big)^2 d\xi = \Lambda(0) = 1 . $$ {#eq:ftr-sinc-square}
@alg:ftr-inverse trên $[-1000, 1000]$ trả về $1 - 1.0 \cdot 10^{-4}$. Phần đuôi bị thiếu gần với $\frac{1}{1000 \pi^2} = 1.0 \cdot 10^{-4}$, vì $\sin^2$ có trung bình $\frac12$. Chương 6 đọc @eq:ftr-sinc-square thành $\lVert \hat \chi \rVert_2^2 = \lVert \chi \rVert_2^2$.

## Bảng các biến đổi

Thuật toán dưới đây chạy phép cầu phương của @alg:ftr-quadrature trên từng cặp và ghi lại sai số lớn nhất.

::: algorithm alg:ftr-table (Kiểm tra một bảng các biến đổi)
1. đầu vào: các cặp $(f, \hat f)$, mỗi cặp với một nửa độ rộng $A$ và số bước $M$
2. với mỗi cặp và mỗi $\xi = 0, 0.25, \dots, 2.25$, tính $T(\xi)$ bằng @alg:ftr-quadrature
3. trả về, với mỗi cặp, giá trị lớn nhất của $|T(\xi) - \hat f(\xi)|$
:::

```go file=examples/N8/ftrans/ftrans.go region=table
errs := make([]float64, len(Pairs))
for i, p := range Pairs {
    for k := 0; k < 10; k++ {
        xi := 0.25 * float64(k)
        e := cmplx.Abs(Transform(p.F, xi, p.A, p.M) - complex(p.Hat(xi), 0))
        errs[i] = math.Max(errs[i], e)
    }
}
return errs
```

| $f(x)$ | $\hat f(\xi)$ | $A$ | $M$ | sai số lớn nhất |
|:--|:--|--:|--:|--:|
| $\chi(x)$ | $\frac{\sin \pi \xi}{\pi \xi}$ | $1$ | $2000$ | $1.7 \cdot 10^{-6}$ |
| $e^{-\lvert x \rvert}$ | $\frac{2}{1 + 4\pi^2 \xi^2}$ | $40$ | $80000$ | $1.7 \cdot 10^{-7}$ |
| $e^{-\pi x^2}$ | $e^{-\pi \xi^2}$ | $40$ | $80000$ | dưới $10^{-14}$ |
| $\frac{1}{\pi(1 + x^2)}$ | $e^{-2\pi \lvert \xi \rvert}$ | $10^4$ | $2 \cdot 10^6$ | $6.4 \cdot 10^{-5}$ |
| $\Lambda(x)$ | $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$ | $1$ | $2000$ | $3.3 \cdot 10^{-7}$ |

Bước là $h = 0.001$ ở bốn hàng và $0.01$ ở hàng Cauchy. Các góc và bước nhảy của $\chi$, $e^{-|x|}$ và $\Lambda$ cho sai số cỡ $h^2$. Sai số ở hàng Cauchy là phần đuôi bị cắt $\frac{2}{\pi A} = 6.4 \cdot 10^{-5}$ tại $\xi = 0$. Hàm Gauss trơn và giảm nhanh, và sai số ở mức làm tròn; Chương 7 giải thích vì sao. Các tích phân Fourier của N5 Chương 6, gồm hàm Gauss, cặp Cauchy và tích phân Dirichlet, giờ là các hàng của cùng một bảng.

## Hai biến đổi trong $\mathbb{R}^n$

::: example ex:ftr-exp-rn (Hàm $e^{-|x|}$ trên $\mathbb{R}^n$)
Hàng Cauchy với $2\pi \xi = \beta \ge 0$ cho $e^{-\beta} = \int \frac{e^{-i\beta t}}{\pi(1 + t^2)} \, dt$. Viết $\frac{1}{1 + t^2} = \int_0^\infty e^{-u(1 + t^2)} \, du$. Theo @thm:fub-fubini và biến đổi của hàm Gauss $\int e^{-ut^2} e^{-i\beta t} \, dt = \sqrt{\pi / u} \, e^{-\beta^2/(4u)}$,
$$ e^{-\beta} = \frac{1}{\sqrt \pi} \int_0^\infty \frac{e^{-u}}{\sqrt u} \, e^{-\beta^2/(4u)} \, du . $$ {#eq:ftr-subordination}
Với $\beta = |x|$, công thức này viết $e^{-|x|}$ trên $\mathbb{R}^n$ thành một hỗn hợp dương của các hàm Gauss. Theo phần 2 của @thm:ftr-gaussian với $\delta = \frac{1}{4\pi u}$, biến đổi của $e^{-|x|^2/(4u)}$ là $(4\pi u)^{n/2} e^{-4\pi^2 u |\xi|^2}$. Định lý Tonelli (@thm:fub-tonelli) chứng tỏ rằng tích phân kép hội tụ tuyệt đối. Vậy định lý Fubini (@thm:fub-fubini) đưa phép biến đổi vào trong tích phân theo $u$, và tích phân Gamma cho
$$ \widehat{e^{-|x|}}(\xi) = \frac{2^n \pi^{(n-1)/2} \, \Gamma\big(\frac{n+1}{2}\big)}{(1 + 4\pi^2 |\xi|^2)^{(n+1)/2}} . $$ {#eq:ftr-exp-rn}
Với $n = 1$, đây là $\frac{2}{1 + 4\pi^2 \xi^2}$. Tại $\xi = 0$, nó bằng $2$, $2\pi$ và $8\pi$ với $n = 1, 2, 3$, là các tích phân của $e^{-|x|}$; với $n = 3$, tích phân đó là $4\pi \int_0^\infty r^2 e^{-r} \, dr = 8\pi$.
:::

Biến đổi thứ hai là của hình cầu đơn vị $B$. Nó cần các hàm Bessel $J_\nu(z) = \sum_{k \ge 0} \frac{(-1)^k (z/2)^{2k + \nu}}{k! \, \Gamma(k + \nu + 1)}$ với $\nu > -1$ và $z > 0$. Hàm chỉ thị của $B$ là xuyên tâm, nên biến đổi của nó xuyên tâm (@prop:ftr-radial). Với $\xi \ne 0$,
$$ \widehat{\mathbf{1}_B}(\xi) = |\xi|^{-n/2} J_{n/2}(2\pi |\xi|) . $$ {#eq:ftr-ball}
Ta phát biểu điều này mà không chứng minh. Stein và Weiss dẫn ra nó từ biến đổi của một hàm xuyên tâm tổng quát [@steinweiss1971, Chapter IV], và các sự kiện về $J_\nu$ dùng ở đây có trong [@watson1922] và [@olver2026, Chapter 10].

Có hai phép kiểm tra dễ. Với $n = 1$, $J_{1/2}(z) = \sqrt{2/(\pi z)} \sin z$, và @eq:ftr-ball cho $\frac{\sin 2\pi \xi}{\pi \xi}$, biến đổi của $\mathbf{1}_{[-1, 1]}$ theo phần 3 của @prop:ftr-rules. Khi $\xi \to 0$, số hạng đầu của chuỗi cho $\frac{\pi^{n/2}}{\Gamma(n/2 + 1)}$, thể tích của $B$.

Với hình tròn ($n = 2$), biến đổi tại $(\rho, 0)$ là $\int_{-1}^{1} 2\sqrt{1 - x^2} \cos(2\pi \rho x) \, dx$, bằng cách lấy tích phân dọc theo các dây cung $x_1 = x$ trước. Tích phân Poisson của $J_1$ [@olver2026, Section 10.9] biến nó thành $\frac{J_1(2\pi\rho)}{\rho}$, và gói Go kiểm tra sự phù hợp tại $25$ điểm. @fig:ftr-ball vẽ biến đổi này. Không điểm đầu tiên của nó là $\rho = \frac{j_{1,1}}{2\pi} = 0.6098$, với $j_{1,1} = 3.8317060$ là không điểm dương đầu tiên của $J_1$. Giá trị nhỏ nhất của nó là $-0.4156$, gần $\rho = 0.817$.

Dạng tiệm cận khi đối số lớn $J_\nu(z) \approx \sqrt{2/(\pi z)} \cos(z - \frac{\nu\pi}{2} - \frac{\pi}{4})$ [@olver2026, Section 10.17] cho đường bao $\frac{1}{\pi} |\xi|^{-(n+1)/2}$. Biến đổi của hình cầu không khả tích trong bất kỳ số chiều nào, như phần 2 của @thm:ftr-inversion đòi hỏi ở một hàm gián đoạn.

::: figure fig:ftr-ball {fig=n8-ftr-ball width=0.95}
(a) Biến đổi $\frac{J_1(2\pi\rho)}{\rho}$ của hình tròn đơn vị (nét liền), với giá trị $\pi$ tại $0$, các không điểm tại $0.6098$ và $1.1166$, và đường bao $\pm \frac{1}{\pi} \rho^{-3/2}$ (nét đứt). (b) Các biến đổi @eq:ftr-exp-rn của $e^{-|x|}$ chia cho giá trị của chúng tại $0$, $(1 + 4\pi^2 \rho^2)^{-(n+1)/2}$, với $n = 1$ (nét liền), $2$ (nét đứt) và $3$ (nét chấm).
:::

::: check chk:ftr-table
1. Dùng hàng Cauchy và phần 3 của @prop:ftr-rules để tìm biến đổi của $\frac{1}{a^2 + x^2}$ với $a > 0$.
2. Tính $\int_{-\infty}^{\infty} \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2 \cos \pi \xi \, d\xi$ từ hàm tam giác.
3. Tìm thể tích của hình cầu đơn vị trong $\mathbb{R}^3$ từ @eq:ftr-ball và chuỗi của $J_{3/2}$.
:::
