---
title: Sự triệt tiêu
source: content/C1-numerical-analysis/01-floating-point/04-flp-cancellation.md
source_hash: "a1616cb7"
translator: agent
reviewed_by: ""
---

Với $0 < x < 1$, hàm $f(x) = (1 - \cos x)/x^2$ nằm giữa $1/2 - x^2/24$ và $1/2$. Trong độ chính xác kép, tại $x = 1.2 \cdot 10^{-8}$, giá trị đúng $\cos x = 1 - 7.2 \cdot 10^{-17}$ được làm tròn thành $1 - 2^{-53}$, và $2^{-53}/x^2$ cho $0.77098821\ldots$, không có chữ số nào đúng. Tại $x = 10^{-8}$, đáp số là $0$. Mọi phép toán đều có sai số tương đối không quá $u$; thiệt hại đến từ một phép trừ.

## Trừ các số mang sai số

Cho $\hat{x} = x(1 + \delta_1)$ và $\hat{y} = y(1 + \delta_2)$ là các giá trị xấp xỉ của các số thực $x \ne y$, với $\lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le \varepsilon$. Chúng có thể đến từ phép làm tròn hoặc từ các phép tính trước đó. Ngay cả khi hiệu $\hat{x} - \hat{y}$ được tính chính xác, như @lem:flp-sterbenz bảo đảm khi $\hat{x}$ và $\hat{y}$ gần nhau, nó vẫn có sai số tương đối
$$ \frac{\lvert (\hat{x} - \hat{y}) - (x - y) \rvert}{\lvert x - y \rvert} = \frac{\lvert x \delta_1 - y \delta_2 \rvert}{\lvert x - y \rvert} \le \varepsilon \, \frac{\lvert x \rvert + \lvert y \rvert}{\lvert x - y \rvert} . $$ {#eq:flp-cancel}
Thừa số $(\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ lớn khi $x$ và $y$ gần nhau. Phép trừ không tạo ra sai số, nhưng nó giữ lại các sai số tuyệt đối của $\hat{x}$ và $\hat{y}$ trong khi kết quả trở nên nhỏ.

::: definition def:flp-cancellation (Triệt tiêu nghiêm trọng)
Phép trừ hai số xấp xỉ $\hat{x}$ và $\hat{y}$ cùng dấu với $\lvert x - y \rvert \ll \lvert x \rvert + \lvert y \rvert$ là một **triệt tiêu nghiêm trọng** khi các sai số của $\hat{x}$ và $\hat{y}$ lớn so với $x - y$. Khi đó các chữ số đầu của $\hat{x}$ và $\hat{y}$ trùng nhau và triệt tiêu nhau, và các chữ số còn lại phần lớn là các sai số cũ.
:::

::: lean def:flp-cancellation
:::

Trong ví dụ, $\operatorname{fl}(\cos x)$ có sai số $3.9 \cdot 10^{-17}$ và $1 - \cos x \approx 7.2 \cdot 10^{-17}$, nên @eq:flp-cancel cho phép một sai số tương đối gần 1.

Một phản ví dụ: nếu $x$ và $y$ là các số chính xác của $F$ thì $\varepsilon = 0$, và theo @lem:flp-sterbenz, hiệu của chúng là chính xác khi chúng sai khác nhau không quá một thừa số 2. Sự triệt tiêu vô hại này không làm mất gì. Nhưng $1.000001 - 1$ sai ở khoảng chữ số thứ mười, vì đầu vào $1.000001$ đã bị làm tròn khi nó được đọc.

## Viết lại công thức

Sự triệt tiêu là một tính chất của một công thức, không phải của hàm. Đẳng thức $1 - \cos x = 2 \sin^2(x/2)$ cho
$$ \frac{1 - \cos x}{x^2} = \frac{2 \sin^2 (x/2)}{x^2} , $$ {#eq:flp-cos-stable}
với chỉ các tích và thương ở vế phải. @fig:flp-cancellation so sánh hai công thức.

::: figure fig:flp-cancellation {fig=c1-flp-cancellation width=0.9}
Giá trị tính được của $(1 - \cos x)/x^2$ (các chấm) và của $2 \sin^2(x/2)/x^2$ (màu nhấn) trong độ chính xác kép, với 400 giá trị của $x$ từ $10^{-8.3}$ đến $10^{-0.5}$ trên một thang theo lũy thừa của mười. Công thức thứ hai có sai số tương đối dưới $8u$ ở mọi nơi. Công thức thứ nhất mất khoảng một nửa số chữ số của nó tại $x = 10^{-4}$, cho $0.77$ tại $x = 1.2 \cdot 10^{-8}$, và cho $0$ dưới khoảng $10^{-8}$, nơi $\cos x$ được làm tròn thành $1$.
:::

Có ba cách viết lại quen thuộc nữa. Với $x$ lớn, $\sqrt{x + 1} - \sqrt{x} = 1/(\sqrt{x + 1} + \sqrt{x})$. Với $x$ nhỏ, Go tính $e^{x} - 1$ bằng `math.Expm1(x)` và $\log(1 + x)$ bằng `math.Log1p(x)`, với độ chính xác tương đối đầy đủ. Không công thức nào viết theo $1 + x$ làm được điều này, vì các chữ số của $x$ rơi mất trong $1 + x$ đã bị mất trước khi $\log$ được gọi.

## Công thức nghiệm của phương trình bậc hai

Các nghiệm của $ax^2 + bx + c$ với $b^2 > 4ac$ là $(-b \pm \sqrt{b^2 - 4ac})/(2a)$. Khi $b^2 \gg 4\lvert ac \rvert$, một trong hai dấu trừ hai số gần bằng nhau: căn bậc hai có sai số gần $u \lvert b \rvert$, và nghiệm nhỏ vào khoảng $\lvert c/b \rvert$, nên sai số tương đối của nó có thể vào khoảng $u b^2 / \lvert ac \rvert$.

Với $x^2 + 10^{8} x + 1$, nghiệm nhỏ là $-1.0000000000000001 \cdot 10^{-8}$ đến 17 chữ số. Công thức ở trường cho $-7.450580596923828 \cdot 10^{-9}$, sai 25 phần trăm. Cách chữa dùng dấu của $b$:
$$ q = -\frac{b + \operatorname{sign}(b) \sqrt{b^2 - 4ac}}{2} $$ {#eq:flp-q}
cộng hai số cùng dấu, và các nghiệm là $x_1 = q/a$ và $x_2 = c/q$, vì $x_1 x_2 = c/a$.

```go file=examples/C1/floating/cancel.go region=quadratic
d := math.Sqrt(b*b - 4*a*c)
q := -(b + math.Copysign(d, b)) / 2 // b and sign(b) d have one sign
if q == 0 {                         // b = 0 and c = 0: a double root 0
    return 0, 0
}
return q / a, c / q // x1 x2 = c/a gives the second root
```

::: proposition prop:flp-quadratic-stable (Công thức nghiệm ổn định)
Cho $a$, $b \ne 0$ và $c$ là các số của $F$ với $b^2 > 4ac$, và cho biệt thức tính được là $d(1 + \epsilon)$ với $d = b^2 - 4ac$ và $\lvert \epsilon \rvert \le \epsilon_d < 1$. Theo mô hình chuẩn, các nghiệm tính được bằng @eq:flp-q thỏa mãn
$$ \hat{x}_i = x_i (1 + \rho_i) , \qquad \lvert \rho_i \rvert \le \frac{\epsilon_d}{2} + 3u + O(u^2 + \epsilon_d^2) , \quad i = 1, 2 . $$
:::

::: proof
Căn bậc hai tính được là $\sqrt{d (1 + \epsilon)} \, (1 + \delta_1) = \sqrt{d} \, (1 + \eta)$ với $\lvert \eta \rvert \le \epsilon_d/2 + u + O(u^2 + \epsilon_d^2)$, vì $\sqrt{1 + \epsilon} = 1 + \epsilon/2 + O(\epsilon^2)$. Các số $b$ và $\operatorname{sign}(b) \sqrt{d}$ cùng dấu, nên tổng trong @eq:flp-q có độ lớn $\lvert b \rvert + \sqrt{d}$, và tổng tính được là
$$ \bigl( \lvert b \rvert + \sqrt{d} (1 + \eta) \bigr)(1 + \delta_2) = \bigl( \lvert b \rvert + \sqrt{d} \bigr) \Bigl( 1 + \frac{\sqrt{d}}{\lvert b \rvert + \sqrt{d}} \, \eta \Bigr) (1 + \delta_2) $$
sai khác một dấu. Phân số không quá 1. Phép chia cho 2 là chính xác, nên $\hat{q} = q(1 + \rho)$ với $\lvert \rho \rvert \le \epsilon_d/2 + 2u + O(u^2 + \epsilon_d^2)$. Khi đó $\hat{x}_1 = (q/a)(1 + \rho)(1 + \delta_3)$ và $\hat{x}_2 = (c/q)(1 + \delta_4)/(1 + \rho)$, và cả hai sai số tương đối đều không quá $\epsilon_d/2 + 3u$ đến bậc nhất.
:::

::: lean prop:flp-quadratic-stable
:::

Khi $ac \le 0$, biệt thức cộng hai số hạng không âm và $\epsilon_d \le 2u + u^2$. Khi $0 < 4ac \le b^2/2$, @eq:flp-cancel cho $\epsilon_d \le 4u$ đến bậc nhất. Vậy các nghiệm có sai số tương đối không quá khoảng $5u$. Chỉ khi $b^2 \approx 4ac$ thì biệt thức mới bị triệt tiêu; khi đó các nghiệm ở gần một nghiệm kép, nơi mọi phương pháp đều mất chữ số (@sec:flp-conditioning). @fig:flp-quadratic cho thấy cả hai công thức với $x^2 + bx + 1$.

::: figure fig:flp-quadratic {fig=c1-flp-quadratic width=0.9}
Sai số tương đối của nghiệm nhỏ của $x^2 + bx + 1$ trong độ chính xác kép, với $b$ từ $10$ đến $10^{9}$, cả hai trục theo lũy thừa của mười. Công thức ở trường (các chấm) có sai số tăng như $b^2 u$ (đường nét đứt) và đạt 1 gần $b = 10^{8}$. Công thức ổn định @eq:flp-q (màu nhấn) ở dưới $2u$. Các sai số dưới $10^{-17}$ được vẽ tại $10^{-17}$.
:::

Ví dụ Go in ra nghiệm nhỏ theo công thức ở trường và theo công thức ổn định với $b = 10^{8}$:

```text
-7.450580596923828e-09 -1e-08
```

## Phương sai

Sự triệt tiêu cũng ẩn trong những công thức trông vô hại. Phương sai mẫu của $x_1, \dots, x_n$ với trung bình $m$ là
$$ s^2 = \frac{1}{n - 1} \sum_{i = 1}^{n} (x_i - m)^2 = \frac{1}{n - 1} \Bigl( \sum_{i = 1}^{n} x_i^2 - n m^2 \Bigr) . $$ {#eq:flp-variance}
Dạng thứ hai chỉ cần một lượt qua dữ liệu, nhưng nó trừ hai số lớn:

```go file=examples/C1/floating/cancel.go region=variance-one-pass
s, q := 0.0, 0.0 // the sums of x_i and of x_i^2
for _, xi := range x {
    s += xi
    q += float64(xi * xi)
}
n := float64(len(x))
m := s / n
return (q - float64(n*m*m)) / (n - 1) // two large numbers, nearly equal
```

Dạng hai lượt trừ trung bình trước, rồi cộng bình phương của các hiệu nhỏ với sai số nhỏ.

```go file=examples/C1/floating/cancel.go region=variance-two-pass
n := float64(len(x))
m := SumRecursive(x) / n
q := 0.0
for _, xi := range x {
    d := xi - m // small numbers, computed with a small error
    q += float64(d * d)
}
return q / (n - 1)
```

Với dữ liệu $c + 4$, $c + 7$, $c + 13$, $c + 16$, phương sai bằng $30$. Chương trình Go in ra giá trị một lượt và giá trị hai lượt với $c = 10^{8}$ và $c = 10^{9}$:

```text
29.333333333333332 30
-170.66666666666666 30
```

Với $c = 10^{9}$, tổng các bình phương ở gần $4 \cdot 10^{18}$, nơi khoảng cách là $512$, lớn hơn hiệu $90$ lẽ ra phải còn lại. Công thức một lượt là một thuật toán tồi cho một bài toán tốt.

::: pitfall pit:flp-hidden-cancel
Đừng chỉ tìm dấu trừ. Một tổng các số hạng khác dấu cũng triệt tiêu, như trong chuỗi $e^{-x} = \sum_k (-x)^k / k!$ với $x = 20$. Các số hạng của nó lên tới $4.3 \cdot 10^{7}$, nên tổng mang sai số gần $10^{-8}$, trong khi $e^{-20} \approx 2.1 \cdot 10^{-9}$. Thay vào đó, hãy tính $1/e^{20}$.
:::

::: check chk:flp-cancellation
1. Viết lại $\sqrt{x^2 + 1} - x$ với $x > 0$ lớn sao cho nó không bị triệt tiêu.
2. Tìm thừa số $(\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ của @eq:flp-cancel với $x = 1$ và $y = \cos 10^{-4}$.
3. Với dấu nào của $b$ thì công thức ở trường làm mất nghiệm $(-b + \sqrt{b^2 - 4ac})/(2a)$?
:::
