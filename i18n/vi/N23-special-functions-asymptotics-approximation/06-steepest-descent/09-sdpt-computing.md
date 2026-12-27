---
title: "Tính các tích phân dao động"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/09-sdpt-computing.md
source_hash: "f49b9b2e"
translator: agent
reviewed_by: ""
---

## Quy tắc hình thang trên một đường tốt

Một tích phân như $\int_0^\infty \cos \big( \frac{t^3}3 + xt \big) \, dt$ là khó đối với một quy tắc số: hàm dưới dấu tích phân không giảm, và các sóng của hàm này ngày càng ngắn. Trên một đường dốc nhất, hàm dưới dấu tích phân dương, sai khác những thừa số biến thiên chậm, và giảm nhanh. Hơn nữa, hàm này chỉnh hình. Theo @thm:eums-trapezoid-line, đây là trường hợp mà quy tắc hình thang có sai số nhỏ theo hàm mũ. Vậy kế hoạch rất ngắn: tìm đường, chọn một biến trên đường đó, và cộng các giá trị tại các bước đều nhau.

Đối với $\mathrm{Ai}(x)$ khi $x > 0$, có thể viết đường này bằng một công thức. Với $t = a + ib$, điều kiện $\operatorname{Im} (\frac{t^3}3 - xt) = 0$ là $b = 0$ hoặc $a^2 - \frac{b^2}3 = x$, một hypebol. Ta lấy nhánh phải của hypebol này dưới dạng
$$ t = \sqrt x \, \big( \cosh\theta + i \sqrt3 \sinh\theta \big) = 2 \sqrt x \cosh \Big( \theta + \frac{i\pi}3 \Big) , \qquad \theta \in \mathbb{R} . $$ {#eq:sdpt-airy-path}
Hai đầu của nhánh có các hướng $e^{\pm i\pi/3}$. Với $4\cosh^3 y - 3\cosh y = \cosh 3y$, số mũ trở thành $\frac{t^3}3 - xt = \zeta \cosh(3\theta + i\pi) = -\zeta \cosh 3\theta$. Thừa số $\frac{dt}{d\theta} = \sqrt x \, (\sinh\theta + i\sqrt3 \cosh\theta)$ có một phần lẻ không đóng góp gì. Vậy
$$ \mathrm{Ai}(x) = \frac{\sqrt{3x}}{2\pi} \int_{-\infty}^\infty e^{-\zeta \cosh 3\theta} \cosh\theta \, d\theta , \qquad \zeta = \tfrac23 x^{3/2} . $$ {#eq:sdpt-airy-cosh}
Hai vế đều chỉnh hình với $|\operatorname{Arg} x| < \frac\pi3$, nơi $\operatorname{Re} \zeta > 0$ (@lem:gmfn-parameter). Vậy @eq:sdpt-airy-cosh cũng đúng ở đó.

*Dải.* Đặt $F(\theta) = e^{-\zeta \cosh 3\theta} \cosh\theta$ và $\beta = |\operatorname{Arg} \zeta| < \frac\pi2$. Với $\theta = u + iv$ sao cho $\beta + 3|v| < \frac\pi2$, ta có $\cosh 3\theta = \cosh 3u \cos 3v + i \sinh 3u \sin 3v$ và
$$ \operatorname{Re} (\zeta \cosh 3\theta) \ge |\zeta| \cosh 3u \, \big( \cos\beta \cos 3v - \sin\beta \, |\sin 3v| \big) = |\zeta| \cosh 3u \cos(\beta + 3|v|) . $$
Vậy với mỗi $a < \frac13 (\frac\pi2 - \beta)$, hàm $F$ thỏa mãn các giả thiết của @thm:eums-trapezoid-line trong dải $|\operatorname{Im} \theta| < a$, với $M = \int_{-\infty}^\infty \cosh u \, e^{-|\zeta| \cosh 3u \cos(\beta + 3a)} \, du$. Với $x$ thực, mọi $a < \frac\pi6$ đều được phép. Vậy sai số của quy tắc với bước $h$ là $O(e^{-2\pi a/h})$.

Ta dùng các giá trị tại $\theta = 0, h, \dots, (N-1)h$. Vì $F$ là hàm chẵn,
$$ \mathrm{Ai}(x) \approx \frac{\sqrt{3x}}{\pi} \, h \, \Big( \frac{F(0)}2 + \sum_{k=1}^{N-1} F(kh) \Big) . $$ {#eq:sdpt-airy-rule}
Bước phải nhỏ vì sai số của quy tắc, và $Nh$ phải lớn đến mức $e^{-\zeta \cosh 3Nh}$ nhỏ so với $e^{-\zeta}$.

| $N$ | $h$ với $x = 1$ | Sai số tương đối | $h$ với $x = 5$ | Sai số tương đối |
| --- | --- | --- | --- | --- |
| $5$ | $0.25$ | $4.6 \cdot 10^{-6}$ | $0.15$ | $3.6 \cdot 10^{-7}$ |
| $10$ | $0.15$ | $9.7 \cdot 10^{-10}$ | $0.1$ | $2.2 \cdot 10^{-11}$ |
| $20$ | $0.08$ | $1.8 \cdot 10^{-18}$ | $0.05$ | $9.3 \cdot 10^{-26}$ |

Bảng này được tính với 40 chữ số. Với 16 chữ số của một số thông thường trong máy tính, sai số làm tròn lớn hơn các sai số ở hàng cuối. @fig:sdpt-nodes cho thấy các nút. Để so sánh, khai triển của $\mathrm{Ai}(5)$ trong @thm:sdpt-airy với hai số hạng hiệu chỉnh có sai số tương đối $7.8 \cdot 10^{-5}$, và tại một $x$ cố định, khai triển này không thể đạt độ chính xác tùy ý.

::: figure fig:sdpt-nodes {fig=n23-sdpt-nodes width=1}
Bên trái: đường @eq:sdpt-airy-path với $x = 5$ và 19 nút $\theta = kh$ với $|k| \le 9$ và $h = 0.1$. Bên phải: sai số tương đối của quy tắc cho $\mathrm{Ai}(5)$ và $\mathrm{Ai}(1)$ theo $\frac1h$, với mọi số hạng của tổng, trên thang lôgarit.
:::

## Tìm đường

Đối với các hàm khác, ta không biết công thức nào cho đường này. Khi đó một chương trình có thể tìm ra đường.

*Các điểm yên ngựa.* Giải $f'(z) = 0$ bằng phương pháp Newton từ nhiều điểm xuất phát. [[argument-principle|Nguyên lý acgumen]] cho biết có bao nhiêu không điểm trong một miền đã cho, nên ta có thể thấy có thiếu không điểm nào hay không.

*Đường dốc nhất.* Từ một điểm yên ngựa đơn $z_0$, đi một bước ngắn theo một hướng $\omega$ với $f''(z_0) \, \omega^2 < 0$. Sau đó đi từng bước theo hướng $-\overline{f'(z)}$, hướng mà $\operatorname{Re} f$ giảm nhanh nhất. Sau mỗi bước, trở về đường cong $\operatorname{Im} f = \operatorname{Im} f(z_0)$ bằng vài bước của phương pháp Newton. Chương trình sau đây làm việc này. Đối số `f` trả về các giá trị của $f$, $f'$ và $f''$.

```go file=examples/N23/steepest/path.go region=trace
// Trace follows the path of steepest descent of Re f from the simple saddle
// point z0 to the side of the direction dir. It returns z0 and n more points
// with the distance of about h. The function argument returns the value and
// the first two derivatives.
func Trace(f func(complex128) (w, d1, d2 complex128),
    z0, dir complex128, h float64, n int) []complex128 {
    w0, _, d2 := f(z0)
    u := cmplx.Sqrt(-1 / d2) // now d2 u^2 = -1
    if real(u*cmplx.Conj(dir)) < 0 {
        u = -u
    }
    z := z0 + u*complex(h/cmplx.Abs(u), 0)
    path := []complex128{z0}
    for {
        for i := 0; i < 3; i++ { // Newton steps back to Im f = Im w0
            w, d1, _ := f(z)
            z -= complex(0, imag(w-w0)) / d1
        }
        path = append(path, z)
        if len(path) > n {
            return path
        }
        _, d1, _ := f(z)
        z -= complex(h/cmplx.Abs(d1), 0) * cmplx.Conj(d1)
    }
}
```

*Kiểm tra đường.* Trước khi dùng một đường, ta phải biết rằng đường đó cho cùng một tích phân. Có ba điểm cần kiểm tra.

1. Giữa đường cũ và đường mới không có điểm kỳ dị nào của $f$ hoặc $g$, và khi dời đường, ta không đi qua vết cắt nào.
2. Đường mới kết thúc trong cùng các thung lũng như đường cũ. Nếu một đầu nằm ở vô cùng, hãy chỉ ra rằng các cung nối hai đường không đóng góp gì trong giới hạn, như trong chứng minh của @thm:sdpt-airy.
3. Điểm yên ngựa cao nhất trên đường mới là cần thiết. Nếu đường có thể đi qua bên dưới điểm này thì số hạng của điểm này không thuộc về tích phân.

Để kiểm tra bằng số, hãy tính tích phân trên hai đường khác nhau với một $x$ vừa phải, chẳng hạn trên một đường gấp khúc và trên đường mà chương trình tìm ra.

::: pitfall pit:sdpt-not-crossed (Một điểm yên ngựa không cho số hạng nào)
Đối với $\mathrm{Ai}(x)$ khi $x > 0$, số mũ có các điểm yên ngựa $\sqrt x$ và $-\sqrt x$, với các giá trị $-\zeta$ và $+\zeta$. Điểm thứ hai cao hơn. Nếu ta cộng một số hạng cho mỗi nghiệm của $f'(z) = 0$, ta sẽ được một hàm có cỡ $e^\zeta$, trong khi $\mathrm{Ai}(x)$ có cỡ $e^{-\zeta}$. Đường đi từ $\infty e^{-i\pi/3}$ đến $\infty e^{i\pi/3}$ không đi qua $-\sqrt x$, nên điểm này không cho số hạng nào. Một điểm yên ngựa chỉ được tính nếu đường mới đi qua điểm đó. Hai đường của $\mathrm{Bi}(x)$ thì có đi qua $-\sqrt x$, và ở đó số hạng của điểm này là số hạng chính.
:::

::: check chk:sdpt-computing
1. Theo bảng, @eq:sdpt-airy-rule cần bao nhiêu giá trị của $F$ để tính $\mathrm{Ai}(5)$ với sai số tương đối nhỏ hơn $10^{-10}$?
2. Vì sao với $h$ cố định, sai số không tiến tới 0 khi $N$ tăng?
3. Điều gì xảy ra trong @eq:sdpt-airy-cosh khi $\operatorname{Arg} x$ tiến tới $\frac\pi3$?
:::
