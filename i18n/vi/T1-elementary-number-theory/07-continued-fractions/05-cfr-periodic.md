---
title: Số vô tỉ bậc hai
source: content/T1-elementary-number-theory/07-continued-fractions/05-cfr-periodic.md
source_hash: "1ec4ad4b"
translator: agent
reviewed_by: ""
---

Các khai triển của $\varphi$ và $\sqrt 2$ lặp lại. Mục này chứng tỏ rằng các khai triển lặp lại chính là khai triển của các nghiệm của phương trình bậc hai.

::: definition def:cfr-quadratic-irrational (Số vô tỉ bậc hai)
Một **số vô tỉ bậc hai** là một số thực vô tỉ $x$ với $A x^2 + B x + C = 0$ cho các số nguyên $A$, $B$, $C$ nào đó, không đồng thời bằng 0. Một cách tương đương, $x = (P + \sqrt d)/Q$ với các số nguyên $P$ và $Q \neq 0$ và một số nguyên $d > 0$ không chính phương. Số liên hợp của nó là $x' = (P - \sqrt d)/Q$.
:::

::: lean def:cfr-quadratic-irrational
:::

Hai dạng trùng nhau theo công thức nghiệm của phương trình bậc hai. Tổng, tích và thương của các số $r + s\sqrt d$ với $r$ và $s$ hữu tỉ có cùng dạng đó, và phép liên hợp bảo toàn các phép toán này. Vậy $(ax + b)/(cx + e)$ là một số vô tỉ bậc hai với mỗi số vô tỉ bậc hai $x$ và các số nguyên có $ae - bc \neq 0$.

Một khai triển là một **liên phân số tuần hoàn** nếu có $m \geq 0$ và $k \geq 1$ với $a_{n+k} = a_n$ với mọi $n \geq m$. Ta viết $[a_0; \dots, a_{m-1}, \overline{a_m, \dots, a_{m+k-1}}]$, và số $k$ nhỏ nhất như vậy là độ dài chu kỳ. Khai triển là tuần hoàn thuần túy nếu $m = 0$. Chẳng hạn $\sqrt 2 = [1; \overline{2}]$ và $\varphi = [\overline{1}]$.

::: proposition prop:cfr-euler-periodic (Khai triển tuần hoàn là bậc hai)
Nếu khai triển của $x$ tuần hoàn, thì $x$ là một số vô tỉ bậc hai.
:::

::: proof
Khai triển là vô hạn, nên $x$ vô tỉ. Đặt $y = x_m = [\overline{a_m, \dots, a_{m+k-1}}]$. Khi đó $y = [a_m; \dots, a_{m+k-1}, y]$. Theo @thm:cfr-recurrence, $y = (y P + P')/(y Q + Q')$ với các số nguyên $P, P', Q, Q'$ và $Q > 0$. Vậy $Q y^2 + (Q' - P) y - P' = 0$, và $y$ là một số vô tỉ bậc hai. Lại theo @thm:cfr-recurrence, $x = (y p_{m-1} + p_{m-2})/(y q_{m-1} + q_{m-2})$, và định thức của các hệ số này là $\pm 1$. Vậy $x$ cũng là một số vô tỉ bậc hai.
:::

## Định lý Lagrange

Chiều ngược lại khó hơn. Chứng minh của nó chạy khai triển chỉ với các số nguyên. Nhân tử và mẫu của $(P + \sqrt D)/Q$ với $|Q|$ cho dạng $x = (P_0 + \sqrt d)/Q_0$ với $Q_0 \mid d - P_0^2$, trong đó $d = D Q^2$.

::: proposition prop:cfr-sqrt-algorithm (Khai triển với các số nguyên)
Cho $x = (P_0 + \sqrt d)/Q_0$ với các số nguyên, $d > 0$ không chính phương, $Q_0 \neq 0$ và $Q_0 \mid d - P_0^2$. Định nghĩa
$$
a_k = \left\lfloor \frac{P_k + \sqrt d}{Q_k} \right\rfloor, \qquad P_{k+1} = a_k Q_k - P_k, \qquad Q_{k+1} = \frac{d - P_{k+1}^2}{Q_k} .
$$
Khi đó $P_k$ và $Q_k$ là các số nguyên với $Q_k \neq 0$ và $Q_k \mid d - P_k^2$, và $x_k = (P_k + \sqrt d)/Q_k$ là các thương đầy đủ của $x$. Nếu $Q_k > 0$, thì $a_k = \lfloor (P_k + \lfloor \sqrt d \rfloor)/Q_k \rfloor$.
:::

::: proof
Giả sử khẳng định đúng với $k$. Khi đó $P_{k+1} \equiv -P_k \pmod{Q_k}$, nên $d - P_{k+1}^2 \equiv d - P_k^2 \equiv 0 \pmod{Q_k}$, và $Q_{k+1}$ là số nguyên. Nó khác 0, vì $d$ không chính phương. Nó chia hết $d - P_{k+1}^2 = Q_k Q_{k+1}$. Tiếp theo,
$$
\frac{1}{x_k - a_k} = \frac{Q_k}{\sqrt d - P_{k+1}} = \frac{Q_k (\sqrt d + P_{k+1})}{d - P_{k+1}^2} = \frac{P_{k+1} + \sqrt d}{Q_{k+1}} .
$$
Với khẳng định cuối, đặt $r = \lfloor \sqrt d \rfloor$, nên $r < \sqrt d < r + 1$. Một số nguyên $j$ với $(P_k + r)/Q_k < j \leq (P_k + \sqrt d)/Q_k$ sẽ cho một số nguyên $j Q_k$ nằm ngặt giữa $P_k + r$ và $P_k + r + 1$.
:::

::: theorem thm:cfr-lagrange-periodic (Định lý Lagrange)
Khai triển của mọi số vô tỉ bậc hai đều tuần hoàn.
:::

::: proof
Viết $x = (P_0 + \sqrt d)/Q_0$ như trong @prop:cfr-sqrt-algorithm. Lấy liên hợp $x = [a_0; \dots, a_{k-1}, x_k]$ cho $x' = (x_k' p_{k-1} + p_{k-2})/(x_k' q_{k-1} + q_{k-2})$. Giải ra $x_k'$,
$$
x_k' = -\frac{q_{k-2}}{q_{k-1}} \cdot \frac{x' - p_{k-2}/q_{k-2}}{x' - p_{k-1}/q_{k-1}} .
$$
Khi $k \to \infty$, cả hai phân số hội tụ đều tiến đến $x \neq x'$, nên phân số cuối tiến đến 1. Vậy $x_k' < 0$ với mọi $k$ đủ lớn. Với các $k$ đó, ta có $x_k > 1 > 0 > x_k'$. Khi đó $x_k - x_k' = 2\sqrt d/Q_k > 0$ cho $Q_k > 0$. Ngoài ra $x_k x_k' = (P_k^2 - d)/Q_k^2 < 0$ cho $|P_k| < \sqrt d$. Và $Q_k \leq Q_k Q_{k+1} = d - P_{k+1}^2 \leq d$. Vậy các cặp $(P_k, Q_k)$ với $k$ lớn chỉ nhận hữu hạn giá trị, và có một cặp lặp lại: $(P_j, Q_j) = (P_{j+l}, Q_{j+l})$ với $l \geq 1$. Khi đó $x_j = x_{j+l}$, và vì mỗi thương đầy đủ xác định mọi thương đầy đủ sau nó, $a_{n+l} = a_n$ với mọi $n \geq j$.
:::

Euler chứng tỏ vào năm 1737 rằng các khai triển tuần hoàn là nghiệm của phương trình bậc hai [@euler1744], và Lagrange chứng minh chiều ngược lại vào năm 1770 [@lagrange1770a].

## Khai triển tuần hoàn thuần túy

Những số vô tỉ bậc hai nào có khai triển tuần hoàn thuần túy? Gọi $x$ là rút gọn nếu $x > 1$ và $-1 < x' < 0$. Galois trả lời câu hỏi này trong bài báo đầu tiên của ông, năm 1829 [@galois1829].

::: proposition prop:cfr-galois (Định lý Galois)
Một số vô tỉ bậc hai $x$ có khai triển tuần hoàn thuần túy khi và chỉ khi nó rút gọn. Khi đó, nếu $x = [\overline{a_0; a_1, \dots, a_{k-1}}]$, thì số $-1/x'$ có chu kỳ đảo ngược $[\overline{a_{k-1}; \dots, a_1, a_0}]$.
:::

Chứng minh là @exr:cfr-galois. @fig:cfr-reduced cho thấy các số rút gọn tạo thành một dải trong mặt phẳng $(x, x')$.

::: figure fig:cfr-reduced {fig=t1-cfr-reduced width=0.95}
Các số vô tỉ bậc hai $x$ tại các điểm $(x, x')$. Các số tuần hoàn thuần túy, như $\varphi$, $1 + \sqrt 2$ và $2 + \sqrt 7$, nằm trong dải tô bóng $x > 1$, $-1 < x' < 0$. Các số $\sqrt 2$, $\sqrt 7$, $2 + \sqrt 3$ và $\sqrt{13}/2$ nằm bên ngoài, và khai triển của chúng chỉ tuần hoàn từ $a_1$ trở đi.
:::

## Căn bậc hai của $d$

Cho $d > 0$ không chính phương và đặt $a_0 = \lfloor \sqrt d \rfloor$. Số $a_0 + \sqrt d$ là rút gọn, vì số liên hợp $a_0 - \sqrt d$ của nó nằm trong $(-1, 0)$. Theo định lý Galois, nó tuần hoàn thuần túy, và thương riêng đầu tiên của nó là $2a_0$. Trừ đi $a_0$ ta được
$$
\sqrt d = [a_0; \overline{a_1, a_2, \dots, a_{k-1}, 2a_0}] .
$$
Ở đây $-1/(a_0 - \sqrt d) = 1/(\sqrt d - a_0) = x_1 = [\overline{a_1; \dots, a_{k-1}, 2a_0}]$, và theo định lý Galois, nó bằng $[\overline{a_{k-1}; \dots, a_1, 2a_0}]$. So sánh hai khai triển, $(a_1, \dots, a_{k-1})$ đọc ngược cũng như đọc xuôi. Hệ thức truy hồi của @prop:cfr-sqrt-algorithm bắt đầu với $P_0 = 0$ và $Q_0 = 1$, và chu kỳ kết thúc tại $k \geq 1$ đầu tiên có $Q_k = 1$, khi đó $a_k = 2a_0$. Hàm Go `Sqrt` chỉ dùng các số nguyên:

```go file=examples/T1/contfrac/contfrac.go region=sqrt
// Sqrt returns a_0 and one period of the expansion of the square root of d,
// for d > 0 not a square, by the recurrence m' = d_k a_k - m,
// d' = (d - m'^2)/d_k, a' = floor((a_0 + m')/d'), in integers only. The
// period ends at the first partial quotient 2 a_0.
func Sqrt(d int64) (int64, []int64) {
    a0 := int64(math.Sqrt(float64(d)))
    for a0*a0 > d {
        a0--
    }
    for (a0+1)*(a0+1) <= d {
        a0++
    }
    if a0*a0 == d {
        return a0, nil
    }
    var period []int64
    m, dk, a := int64(0), int64(1), a0
    for a != 2*a0 {
        m = dk*a - m
        dk = (d - m*m) / dk
        a = (a0 + m) / dk
        period = append(period, a)
    }
    return a0, period
}
```

Hàm này cho $\sqrt 3 = [1; \overline{1, 2}]$, $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$, $\sqrt{13} = [3; \overline{1, 1, 1, 1, 6}]$, $\sqrt{19} = [4; \overline{2, 1, 3, 1, 2, 8}]$ và $\sqrt{61} = [7; \overline{1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14}]$. @fig:cfr-sqrt-periods cho thấy độ dài các chu kỳ. Các phép kiểm thử kiểm tra với $d \leq 1000$ rằng mỗi chu kỳ là một xâu đối xứng trước $2a_0$, và phân số hội tụ $p_{k-1}/q_{k-1}$ ở cuối chu kỳ đầu tiên thỏa mãn $p_{k-1}^2 - d q_{k-1}^2 = (-1)^k$. Chương 8 chứng minh điều này và dùng nó để giải phương trình Pell.

::: figure fig:cfr-sqrt-periods {fig=t1-cfr-sqrt-periods width=0.95}
Độ dài $k$ của chu kỳ của $\sqrt d$ với các số không chính phương $d \leq 200$. Độ dài lẻ có màu cam, độ dài chẵn có màu xanh. Chu kỳ dài nhất là 22, tại $d = 166$; chu kỳ với $d = 61$ có độ dài 11.
:::

::: check chk:cfr-periodic
1. Tìm giá trị của $[\overline{2; 1}]$ dưới dạng $(P + \sqrt d)/Q$.
2. Chạy hệ thức truy hồi của @prop:cfr-sqrt-algorithm với $\sqrt{14}$.
3. $(1 + \sqrt{13})/2$ có rút gọn không? Định lý Galois nói gì về khai triển của nó?
:::
