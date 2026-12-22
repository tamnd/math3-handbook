---
title: Tích phân Monte Carlo
source: content/P1-probability/10-laws-of-large-numbers/05-lln-monte-carlo.md
source_hash: "ddcc92f4"
translator: agent
reviewed_by: ""
---

Làm sao tính $\int_0^2 e^{-x^2} \, dx$? Hàm này không có nguyên hàm sơ cấp. Các quy tắc số của giáo trình giải tích (N1, Chương 13) tính hàm tại một lưới điểm và hoạt động tốt trong một chiều. Bây giờ hãy lấy một tích phân trên một hình lập phương 10 chiều. Một lưới chỉ với 10 điểm trên mỗi cạnh đã có $10^{10}$ điểm, quá nhiều cho mọi máy tính. Các luật số lớn cho ta một phương pháp không quan tâm đến số chiều: tính hàm tại các điểm ngẫu nhiên và lấy trung bình.

## Phương pháp

Cho $U$ có phân phối đều trên $[a, b]$. Mật độ của nó là $\frac{1}{b-a}$ trên $[a, b]$, nên với một hàm $g$ khả tích trên $[a, b]$,
$$ \mathbb{E}\big[(b - a) \, g(U)\big] = \int_a^b (b - a) \, g(x) \, \frac{1}{b - a} \, dx = \int_a^b g(x) \, dx . $$
Vậy tích phân là kỳ vọng của biến ngẫu nhiên $Y = (b - a) \, g(U)$. Lấy các bản sao i.i.d. $U_1, \ldots, U_n$ và lấy trung bình của các giá trị $Y_i = (b-a) \, g(U_i)$. Theo luật mạnh (@thm:strong-law), trung bình hội tụ về tích phân hầu chắc chắn. Theo bất đẳng thức Hoeffding (@thm:hoeffding), nếu $m \le g \le M$ trên $[a, b]$ thì $Y_i$ nằm trong một khoảng có độ dài $(b - a)(M - m)$, và sai số không vượt quá
$$ \varepsilon_n = (b - a)(M - m) \sqrt{\frac{\ln(2/\delta)}{2n}} $$
với xác suất ít nhất $1 - \delta$. Đây là phương pháp **tích phân Monte Carlo**. Nicholas Metropolis và Stanisław Ulam đặt tên nó theo sòng bạc năm 1949, và nó được dùng lần đầu trên các máy tính điện tử đời đầu, cho các bài toán vật lý hạt nhân [@metropolis1949].

::: algorithm alg:monte-carlo (Tích phân Monte Carlo với khoảng sai số)
1. cho $g$ trên $[a, b]$ với $m \le g \le M$, một số lượng $n$ và một rủi ro $\delta$
2. đặt $\overline{y} = 0$
3. với $i = 1, 2, \ldots, n$
4. | lấy $u$ đều trong $[a, b]$, và đặt $y = (b - a) \, g(u)$
5. | đặt $\overline{y} = \overline{y} + (y - \overline{y}) / i$
6. đặt $\varepsilon = (b - a)(M - m) \sqrt{\ln(2/\delta) / (2n)}$
7. trả về ước lượng $\overline{y}$ và khoảng sai số $\varepsilon$
:::

::: lean alg:monte-carlo
:::

Bước 5 cập nhật trung bình của $i$ giá trị đầu tiên mà không cần một tổng lớn. Hàm Go `Mean` của `examples/P1/montecarlo` chạy vòng lặp này cho một biến ngẫu nhiên bị chặn bất kỳ, được cho dưới dạng một hàm `draw` trả về một mẫu. Nó cũng giữ tổng bình phương các độ lệch, để tính sai số chuẩn của Chương 11.

```go file=examples/P1/montecarlo/montecarlo.go region=mean
mean, m2 := 0.0, 0.0
for i := 1; i <= n; i++ {
    y := draw(rng)
    d := y - mean
    mean += d / float64(i) // the mean of the first i samples
    m2 += d * (y - mean)   // the sum of squared deviations from it
}
half := HoeffdingHalfWidth(lo, hi, n, delta)
```

Để tính tích phân, `draw` trả về $(b - a) \, g(U)$:

```go file=examples/P1/montecarlo/montecarlo.go region=integrate
w := b - a
draw := func(r *rand.Rand) float64 {
    return w * g(a+w*r.Float64()) // (b - a) g(U) with U uniform on [a, b]
}
return Mean(rng, n, draw, w*glo, w*ghi, delta)
```

Với $\int_0^2 e^{-x^2} \, dx$, với $0 \le g \le 1$, $10^5$ điểm và $\delta = 0.001$, chương trình cho $0.8853 \pm 0.0123$. Giá trị chính xác là $\frac{\sqrt\pi}{2} \operatorname{erf}(2) \approx 0.8821$, nằm trong khoảng.

## Ước lượng $\pi$

Một điểm $(U, V)$ có phân phối đều trong hình vuông đơn vị rơi vào phần tư hình tròn $x^2 + y^2 \le 1$ với xác suất $\frac\pi4$, diện tích của phần tư hình tròn. Vậy $Y = 4 \cdot \mathbf{1}\{U^2 + V^2 \le 1\}$ có kỳ vọng $\pi$, và các giá trị của nó nằm trong $[0, 4]$. Đây là một tích phân Monte Carlo hai chiều. @fig:lln-monte-carlo-pi cho thấy các điểm và các ước lượng.

```go file=examples/P1/montecarlo/montecarlo.go region=pi
draw := func(r *rand.Rand) float64 {
    x, y := r.Float64(), r.Float64()
    if x*x+y*y <= 1 {
        return 4
    }
    return 0
}
return Mean(rng, n, draw, 0, 4, delta)
```

::: figure fig:lln-monte-carlo-pi {fig=p1-monte-carlo-pi width=1}
Ước lượng $\pi$ bằng Monte Carlo. (a) 1000 điểm có phân phối đều trong hình vuông đơn vị. Các điểm nằm trong phần tư hình tròn có màu nhấn, và 4 lần tỉ lệ của chúng ước lượng $\pi$. (b) Ước lượng theo số điểm $n$, trên thang lôgarit, với khoảng Hoeffding cho $\delta = 0.05$ là một dải tô màu. Dải hẹp lại như $\frac{1}{\sqrt n}$ và trong lượt này luôn chứa $\pi$ (đường nằm ngang).
:::

Với một hạt giống cố định và $\delta = 0.05$, chương trình in ra các ước lượng sau. Cột cuối là sai số chuẩn, độ lệch chuẩn mẫu chia cho $\sqrt n$, mà Chương 11 giải thích.

| số điểm $n$ | ước lượng | sai số | Hoeffding $\pm \varepsilon_n$ | sai số chuẩn |
|---:|---:|---:|---:|---:|
| 100 | 3.44000 | 0.29841 | 0.54324 | 0.13949 |
| 1000 | 3.15600 | 0.01441 | 0.17179 | 0.05164 |
| 10000 | 3.13000 | $-0.01159$ | 0.05432 | 0.01650 |
| 100000 | 3.14016 | $-0.00143$ | 0.01718 | 0.00520 |
| 1000000 | 3.14061 | $-0.00098$ | 0.00543 | 0.00164 |
| 10000000 | 3.14126 | $-0.00033$ | 0.00172 | 0.00052 |

Mỗi lần $n$ tăng 100 lần, ta được thêm một chữ số đúng, vì sai số giảm như $\frac{1}{\sqrt n}$. Như vậy là chậm. Với một hàm trơn một biến, công thức hình thang với $n$ điểm có sai số cỡ $\frac{1}{n^2}$, tốt hơn nhiều. Nhưng tốc độ $\frac{1}{\sqrt n}$ của Monte Carlo là như nhau ở mọi số chiều, vì bất đẳng thức Hoeffding không nhìn thấy số chiều. Công thức hình thang trong $d$ chiều với $n$ điểm có sai số cỡ $n^{-2/d}$, tệ hơn $\frac{1}{\sqrt n}$ khi $d > 4$. Đó là lý do Monte Carlo là phương pháp được ưa chuộng cho các tích phân nhiều chiều, trong vật lý, tài chính và thống kê.

Để kiểm tra các khoảng sai số, các bài kiểm thử chạy 2000 lượt, mỗi lượt 1000 điểm. Khoảng Hoeffding với $\delta = 0.05$ chứa $\pi$ trong 1998 lượt. Bảo đảm là “ít nhất 95 phần trăm”, và độ phủ thật cao hơn, vì bất đẳng thức Hoeffding đúng cho mọi phân phối trên $[0, 4]$ và không chặt cho phân phối này. Chương 11 cho các khoảng ngắn hơn với độ phủ gần giá trị danh nghĩa, và Chương 13 giảm chính phương sai.

::: pitfall pit:lln-mc-unbounded (Khoảng sai số cần các cận)
Khoảng sai số Hoeffding cần các cận $m \le g \le M$. Với một hàm không bị chặn, chẳng hạn $g(x) = x^{-3/4}$ trên $(0, 1]$, luật mạnh vẫn cho sự hội tụ về $\int_0^1 g = 4$, nhưng không có khoảng sai số nào thuộc loại này. Ở đây $\int_0^1 g^2 = \infty$, nên $Y$ không có phương sai: các ước lượng thay đổi bởi những bước nhảy lớn hiếm hoi, và ngay cả sai số chuẩn cũng gây hiểu lầm.
:::

::: check chk:lln-monte-carlo
1. Hãy viết $\int_0^1 \sqrt{1 - x^2} \, dx$ dưới dạng một kỳ vọng, và cho khoảng sai số Hoeffding với $n = 10^4$ và $\delta = 0.05$.
2. Theo bất đẳng thức Hoeffding, @alg:monte-carlo cần bao nhiêu điểm để ước lượng $\pi$ chính xác đến $\pm 0.001$ với rủi ro $0.05$?
3. Vì sao khoảng sai số của Monte Carlo không phụ thuộc vào số chiều, trong khi sai số của một quy tắc lưới thì có?
:::
