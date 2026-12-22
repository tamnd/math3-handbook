---
title: Các số trong máy tính
source: content/C1-numerical-analysis/01-floating-point/01-flp-numbers.md
source_hash: "02ad87de"
translator: agent
reviewed_by: ""
---

Trong Go, sau `a, b := 0.1, 0.2`, dòng `fmt.Println(a+b == 0.3, a+b)` in ra `false 0.30000000000000004`. Khai triển nhị phân $0.000110011001100\ldots$ của $0.1$ không dừng, nên máy tính lưu một số gần nó. Các giá trị được lưu là
$$ \begin{aligned} \operatorname{fl}(0.1) &= 0.1000000000000000055511151231257827021181583404541015625 , \\ \operatorname{fl}(0.2) &= 0.200000000000000011102230246251565404236316680908203125 , \end{aligned} $$
cả hai đều hơi lớn quá. Tổng của chúng nằm giữa hai số được lưu, và máy tính giữ số trên, $0.3000000000000000444\ldots$, trong khi số $0.3$ được lưu là số dưới, $0.2999999999999999888\ldots$. Mục này mô tả các số được lưu, và mục sau chứng minh chúng có thể cách các số thực mà chúng thay thế bao xa.

## Hệ dấu phẩy động

N1 đã mô tả các số của `float64` (@def:num-float). Các định dạng khác chỉ khác nhau ở bốn tham số, nên ta định nghĩa tất cả chúng cùng một lúc.

::: definition def:flp-system (Hệ dấu phẩy động)
Cho $\beta \ge 2$ và $p \ge 1$ là các số nguyên, và cho $e_{\min} < e_{\max}$ là các số nguyên. Hệ dấu phẩy động $F(\beta, p, e_{\min}, e_{\max})$ là tập các số thực
$$ x = \pm (d_0 . d_1 d_2 \ldots d_{p - 1})_\beta \cdot \beta^{e} = \pm \Bigl( d_0 + \frac{d_1}{\beta} + \dots + \frac{d_{p - 1}}{\beta^{p - 1}} \Bigr) \beta^{e} , $$ {#eq:flp-system}
với các chữ số $d_i \in \{0, 1, \dots, \beta - 1\}$ và một số mũ $e_{\min} \le e \le e_{\max}$. Số đó là chuẩn nếu $d_0 \ne 0$. Nó là dưới chuẩn nếu $d_0 = 0$ và $e = e_{\min}$. Số $0$ thuộc hệ. Số nguyên $\beta$ là cơ số và $p$ là độ chính xác.
:::

::: lean def:flp-system
:::

Một số chuẩn $x$ có $\beta^{e} \le \lvert x \rvert < \beta^{e + 1}$. Viết $x = \pm M \beta^{e - p + 1}$ với số nguyên $M = (d_0 d_1 \ldots d_{p - 1})_\beta$; khi đó $\beta^{p - 1} \le M < \beta^{p}$ nếu $x$ là số chuẩn và $0 < M < \beta^{p - 1}$ nếu nó là số dưới chuẩn. Trong cơ số 2, chữ số đầu của một số chuẩn là 1 và không được lưu.

::: example ex:flp-toy (Một hệ đồ chơi)
Lấy $F(2, 3, -1, 2)$, hệ của @fig:flp-opening. Các số chuẩn dương $(1.d_1 d_2)_2 \cdot 2^{e}$ là $1/2, 5/8, 3/4, 7/8$ với $e = -1$, rồi $1, 5/4, 3/2, 7/4$, rồi $2, 5/2, 3, 7/2$, và $4, 5, 6, 7$ với $e = 2$. Các số dưới chuẩn $(0.d_1 d_2)_2 \cdot 2^{-1}$ là $1/8, 1/4, 3/8$.
:::

::: example ex:flp-ieee (Độ chính xác đơn và độ chính xác kép IEEE)
Chuẩn IEEE 754 [@ieee2019] cố định các định dạng mà hầu như mọi máy tính đều dùng. Cả hai đều có cơ số 2.

| Định dạng | $p$ | $e_{\min}$ | $e_{\max}$ | số lớn nhất | số chuẩn nhỏ nhất | số dưới chuẩn nhỏ nhất |
| --- | --- | --- | --- | --- | --- | --- |
| đơn, `float32` | 24 | $-126$ | $127$ | $3.40 \cdot 10^{38}$ | $1.18 \cdot 10^{-38}$ | $1.40 \cdot 10^{-45}$ |
| kép, `float64` | 53 | $-1022$ | $1023$ | $1.80 \cdot 10^{308}$ | $2.23 \cdot 10^{-308}$ | $4.94 \cdot 10^{-324}$ |

Định dạng thứ hai là **độ chính xác kép** IEEE, còn gọi là binary64, được lưu trong 64 bit: một bit cho dấu, 11 bit cho số mũ và 52 bit cho $d_1, \dots, d_{52}$. Nó là kiểu `float64` của Go và của N1, và là định dạng của cuốn sách này trừ khi một mục nói khác. Số chuẩn nhỏ nhất của nó là $2^{-1022}$ và số dưới chuẩn nhỏ nhất của nó là $2^{-1074}$.
:::

Một phản ví dụ: $0.1$ không thuộc hệ nào có cơ số 2. Mỗi phần tử của một hệ như vậy là $M \cdot 2^{k}$ với các số nguyên $M$ và $k$, trong khi $1/10$ có thừa số $5$ ở mẫu số. Trong cơ số 10, như trong một số máy tính bỏ túi, $0.1$ là một số dấu phẩy động, nhưng $1/3$ thì không.

## Khoảng cách giữa các số

Trong mỗi khoảng $[\beta^{e}, \beta^{e + 1})$, các số của hệ cách đều nhau với khoảng cách $\beta^{e - p + 1}$, và khoảng cách được nhân với $\beta$ từ một khoảng sang khoảng kế tiếp.

::: definition def:flp-ulp (Đơn vị ở vị trí cuối)
Cho $x$ là một số thực với $\lvert x \rvert \ge \beta^{e_{\min}}$, và cho $e$ là số nguyên với $\beta^{e} \le \lvert x \rvert < \beta^{e + 1}$. **Đơn vị ở vị trí cuối** của $x$ là $\operatorname{ulp}(x) = \beta^{e - p + 1}$. Với $\lvert x \rvert < \beta^{e_{\min}}$, nó là $\operatorname{ulp}(x) = \beta^{e_{\min} - p + 1}$.
:::

::: lean def:flp-ulp
:::

Vậy $\operatorname{ulp}(x)$ là khoảng cách giữa hai số của hệ nằm cạnh $x$. Trong độ chính xác kép, $\operatorname{ulp}(1) = 2^{-52}$ và $\operatorname{ulp}(10^{16}) = 2$; trên $2^{53}$, khoảng cách vượt quá 1, và $2^{53} + 1$ không được lưu. Với một số chuẩn $x$, $\beta^{-p} \lvert x \rvert < \operatorname{ulp}(x) \le \beta^{1 - p} \lvert x \rvert$: khoảng cách tương đối gần $10^{-300}$ cũng như gần $10^{300}$, và đây là lý do của cái tên dấu phẩy động. @fig:flp-spacing cho thấy bậc thang của các khoảng cách.

::: figure fig:flp-spacing {fig=c1-flp-spacing width=0.95}
Khoảng cách $\operatorname{ulp}(x)$ của độ chính xác kép. (a) Với $x$ từ $1/4$ đến $16$, theo lũy thừa của 2: khoảng cách không đổi trên mỗi $[2^{e}, 2^{e + 1})$ và gấp đôi tại mỗi lũy thừa của 2. (b) Toàn bộ miền, theo lũy thừa của 10: trên $2^{-1022}$, khoảng cách vào khoảng $2.2 \cdot 10^{-16} x$; dưới đó khoảng cách là $2^{-1074}$ (màu nhấn).
:::

::: definition def:flp-unit-roundoff (Đơn vị làm tròn)
Epsilon máy của $F(\beta, p, e_{\min}, e_{\max})$ là $\varepsilon_{\mathrm{mach}} = \operatorname{ulp}(1) = \beta^{1 - p}$. **Đơn vị làm tròn** là
$$ u = \frac{1}{2} \beta^{1 - p} = \frac{\varepsilon_{\mathrm{mach}}}{2} . $$ {#eq:flp-u}
:::

::: lean def:flp-unit-roundoff
:::

Điều này khớp với [[machine-epsilon|epsilon máy]] của A2 (@def:nla-machine-epsilon). Trong độ chính xác kép $u = 2^{-53} \approx 1.11 \cdot 10^{-16}$, và trong độ chính xác đơn $u = 2^{-24} \approx 5.96 \cdot 10^{-8}$. Một định dạng giữ khoảng $-\log_{10} u$ chữ số thập phân: 16 chữ số trong độ chính xác kép và 7 chữ số trong độ chính xác đơn. Trong Go, `math.Nextafter(x, y)` là số kế tiếp sau `x` theo hướng `y`, và nó cho khoảng cách:

```go file=examples/C1/floating/floating.go region=ulp
x = math.Abs(x)
if math.IsInf(x, 0) || math.IsNaN(x) {
    return math.NaN()
}
if x == math.MaxFloat64 { // no larger number: use the gap below
    return x - math.Nextafter(x, 0)
}
return math.Nextafter(x, math.Inf(1)) - x
```

Các lời gọi `Ulp(1)`, `Ulp(1e16)` và `Ulp(0)` in ra

```text
2.220446049250313e-16 2 5e-324
```

và giá trị cuối là $2^{-1074}$, số dưới chuẩn nhỏ nhất.

## Số dưới chuẩn, tràn số và các giá trị đặc biệt

Một **số dưới chuẩn** là một phần tử khác không của @eq:flp-system với $d_0 = 0$ và $e = e_{\min}$. Các số dưới chuẩn lấp khoảng trống giữa $0$ và $\beta^{e_{\min}}$ với khoảng cách $\beta^{e_{\min} - p + 1}$; trong độ chính xác kép, chúng là $k \cdot 2^{-1074}$ với $k = 1, \dots, 2^{52} - 1$. Nhờ chúng, $x - y = 0$ chỉ xảy ra khi $x = y$ (@exr:flp-exact). Chúng có ít chữ số có nghĩa hơn, nên trong miền của chúng chỉ có cận sai số tuyệt đối $2^{-1075}$ là đúng.

Chuẩn này cũng có các giá trị đặc biệt [@overton2001, Chapters 4 and 7]. Một kết quả lớn hơn số lớn nhất bị tràn thành $\pm\infty$, và $1/0 = +\infty$. Một kết quả không xác định, như $0/0$ hay $\sqrt{-1}$, cho NaN, “không phải một số”. Số $0$ có dấu, nên $1/(-0) = -\infty$. Một NaN không bằng gì cả, kể cả chính nó, nên `x != x` đúng khi và chỉ khi `x` là NaN. Một phép tính dài có thể tiếp tục sau một ngoại lệ và kiểm tra kết quả của nó ở cuối.

::: pitfall pit:flp-go-constants
Trong Go, một biểu thức hằng được tính chính xác và chỉ được làm tròn khi nó được lưu. Vì vậy `fmt.Println(0.1+0.2 == 0.3)` in ra `true`, dù phép kiểm tra với các biến cho `false`. Hãy kiểm tra mã dấu phẩy động bằng các biến.
:::

::: pitfall pit:flp-decimal-print
Một số được in ra là một chuỗi thập phân, không phải số được lưu. Go in ra chuỗi ngắn nhất mà khi đọc lại cho cùng số đó, nên `0.1` được in ra là `0.1`. Đừng kết luận từ các chữ số được in ra rằng một số là chính xác.
:::

::: check chk:flp-numbers
1. Liệt kê các số dương của $F(2, 2, -1, 1)$, cả số chuẩn và số dưới chuẩn.
2. Tìm $\operatorname{ulp}(x)$ trong độ chính xác kép với $x = 3$, $x = 1000$ và $x = 2^{-1030}$.
3. Số nguyên dương nhỏ nhất mà độ chính xác đơn không lưu được là số nào?
:::
