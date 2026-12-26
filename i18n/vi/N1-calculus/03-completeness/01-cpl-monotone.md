---
title: Dãy đơn điệu
source: content/N1-calculus/03-completeness/01-cpl-monotone.md
source_hash: "81d09d02"
translator: agent
reviewed_by: ""
---

Một dãy chỉ đi theo một hướng thì không thể dao động. Nếu nó còn luôn nằm dưới một mức trần thì nó chỉ có thể tiến tới mức trần thấp nhất, tức là cận trên đúng của nó. Mục này biến hình ảnh đó thành một định lý.

::: definition def:monotone-sequence (Dãy đơn điệu)
Dãy $(a_n)$ là **tăng** nếu $a_n \le a_{n+1}$ với mọi $n$, và là **giảm** nếu $a_n \ge a_{n+1}$ với mọi $n$. Dãy là **đơn điệu** nếu nó tăng hoặc giảm. Với các bất đẳng thức ngặt, ta nói dãy tăng ngặt và dãy giảm ngặt.
:::

::: lean def:monotone-sequence
:::

Có sách gọi là “không giảm” khi ta nói tăng. Một dãy hằng vừa tăng vừa giảm. Dãy $1/n$ giảm ngặt, dãy $2n/(n + 1)$ tăng ngặt, còn dãy $(-1)^n$ không đơn điệu.

## Định lý hội tụ đơn điệu

::: theorem thm:monotone-convergence (Định lý hội tụ đơn điệu)
1. Một dãy tăng và bị chặn trên thì hội tụ, và giới hạn của nó là $\sup \{ a_n : n \ge 1 \}$.
2. Một dãy giảm và bị chặn dưới thì hội tụ, và giới hạn của nó là $\inf \{ a_n : n \ge 1 \}$.
:::

::: proof
1. Tập $A = \{ a_n : n \ge 1 \}$ khác rỗng và bị chặn trên, nên theo tiên đề đầy đủ (@def:reals-complete-field) nó có cận trên đúng $s$. Cho $\varepsilon > 0$. Số $s - \varepsilon$ không phải là cận trên của $A$, nên có một số hạng $a_N > s - \varepsilon$. Với $n \ge N$, dãy tăng và $s$ là một cận trên, nên
$$ s - \varepsilon < a_N \le a_n \le s . $$
Do đó $\lvert a_n - s \rvert < \varepsilon$ với mọi $n \ge N$, và $a_n \to s$.
2. Dãy $(-a_n)$ tăng và bị chặn trên bởi $-\inf A$. Theo phần 1, nó dần tới $\sup(-A) = -\inf A$, nên $a_n \to \inf A$ theo @thm:limit-algebra.
:::

::: lean thm:monotone-convergence
:::

Chứng minh này chính là @fig:cpl-monotone-bounded nói bằng lời. Chỉ số $N$ đến từ tính chất xấp xỉ của cận trên đúng (@prop:reals-sup-approx), và tính đơn điệu chuyển đánh giá từ $a_N$ sang mọi số hạng sau nó.

Định lý không còn đúng trong $\mathbb{Q}$. Các số thập phân cắt cụt $1, 1.4, 1.41, 1.414, \dots$ của $\sqrt{2}$ là số hữu tỉ, tăng và luôn nhỏ hơn 2, nhưng không có số hữu tỉ nào là giới hạn của chúng. Vậy định lý là một dạng của tính đầy đủ. @exr:cpl-mct-implies-complete chỉ ra rằng, khi có tính chất Archimedes, nó tương đương với tiên đề đầy đủ.

::: corollary cor:cpl-monotone-infinity (Dãy đơn điệu không bị chặn)
Một dãy tăng không bị chặn trên thì dần tới $\infty$. Vậy một dãy đơn điệu hội tụ khi và chỉ khi nó bị chặn.
:::

::: proof
Cho trước $M$. Vì $M$ không phải là cận trên nên có $a_N > M$, và khi đó $a_n \ge a_N > M$ với mọi $n \ge N$. Khẳng định thứ hai suy ra từ @prop:convergent-bounded và kết quả đối xứng của nó cho dãy giảm.
:::

::: lean cor:cpl-monotone-infinity
:::

## Dãy cho bởi hệ thức truy hồi

Định lý hội tụ đơn điệu là công cụ quen thuộc cho hệ thức truy hồi $a_{n+1} = f(a_n)$. Cách làm gồm ba bước: chứng minh dãy bị chặn bằng quy nạp, chứng minh dãy đơn điệu bằng quy nạp, rồi tìm giới hạn từ phương trình $L = f(L)$.

::: example ex:cpl-sqrt-recursion (Một căn lồng nhau)
Cho $a_1 = 1$ và $a_{n+1} = \sqrt{2 + a_n}$. Các số hạng là $1, 1.7321, 1.9319, 1.9829, 1.9957, \dots$.

1. Bị chặn. Nếu $0 < a_n < 2$ thì $2 < 2 + a_n < 4$, nên $0 < a_{n+1} < 2$. Theo quy nạp, $0 < a_n < 2$ với mọi $n$.
2. Đơn điệu. $a_{n+1}^2 - a_n^2 = 2 + a_n - a_n^2 = (2 - a_n)(1 + a_n) > 0$, nên $a_{n+1} > a_n$.
3. Giới hạn. Theo @thm:monotone-convergence, dãy có giới hạn $L$, và $1 \le L \le 2$ theo @prop:limit-preserves-le. Dãy dịch chỉ số $(a_{n+1})$ có cùng giới hạn, nên áp dụng các quy tắc tính giới hạn cho $a_{n+1}^2 = 2 + a_n$ ta được $L^2 = 2 + L$. Phương trình này có các nghiệm $2$ và $-1$, do đó $L = 2$.
:::

::: pitfall pit:cpl-limit-first (Chứng minh giới hạn tồn tại trước)
Phương trình $L = f(L)$ chỉ cho biết giới hạn phải bằng bao nhiêu nếu nó tồn tại. Với $a_1 = 1$ và $a_{n+1} = 2 a_n$, phương trình $L = 2L$ cho $L = 0$, nhưng $a_n = 2^{n-1} \to \infty$. Bước 3 chỉ đúng sau khi đã làm bước 1 và bước 2.
:::

## Phép lặp Heron

Vào thế kỷ thứ nhất, Heron thành Alexandria tính căn bậc hai theo quy tắc sau [@heath1921]. Để tìm $\sqrt{c}$, ta bắt đầu từ một giá trị đoán $x > 0$. Nếu $x$ quá lớn thì $c/x$ quá nhỏ, và ngược lại, vì tích của chúng bằng $c$. Vậy ta lấy trung bình của hai số làm giá trị đoán tiếp theo:
$$ x_{n+1} = \frac{1}{2} \Bigl( x_n + \frac{c}{x_n} \Bigr) . $$ {#eq:cpl-heron}
Mỗi giá trị đoán là cạnh của một hình chữ nhật có diện tích $c$, và hình chữ nhật sau gần hình vuông hơn. @fig:cpl-heron-iteration vẽ cả hai hình ảnh với $c = 2$ và $x_1 = 2$.

::: figure fig:cpl-heron-iteration {fig=n1-heron-iteration width=1}
Phép lặp Heron tính $\sqrt{2}$ từ $x_1 = 2$. (a) Các số hạng $x_n$ (điểm tô đặc) giảm dần về $\sqrt{2}$ và các số $2/x_n$ (điểm rỗng) tăng dần về nó; từ $n = 3$ trở đi, hai điểm trùng nhau ở tỉ lệ này. (b) Các hình chữ nhật diện tích 2 có cạnh $x_n$ và $2/x_n$: $2 \times 1$, rồi $\tfrac32 \times \tfrac43$, rồi $\tfrac{17}{12} \times \tfrac{24}{17}$, đã gần là hình vuông.
:::

::: proposition prop:cpl-heron (Phép lặp Heron hội tụ)
Cho $c > 0$, $x_1 > 0$, và định nghĩa $x_{n+1}$ bởi @eq:cpl-heron. Khi đó $x_n \ge \sqrt{c}$ với $n \ge 2$, dãy giảm từ $n = 2$ trở đi, và $x_n \to \sqrt{c}$. Hơn nữa,
$$ x_{n+1} - \sqrt{c} = \frac{(x_n - \sqrt{c})^2}{2 x_n} . $$ {#eq:cpl-heron-error}
:::

::: proof
Theo quy nạp, mọi số hạng đều dương. Khai triển bình phương:
$$ x_{n+1}^2 - c = \frac{1}{4} \Bigl( x_n^2 + 2c + \frac{c^2}{x_n^2} \Bigr) - c = \frac{1}{4} \Bigl( x_n - \frac{c}{x_n} \Bigr)^2 \ge 0 . $$
Vậy $x_n^2 \ge c$ với $n \ge 2$. Khi đó $c/x_n \le x_n$, và trung bình $x_{n+1}$ của hai số này không vượt quá $x_n$. Từ $n = 2$ trở đi, dãy giảm và bị chặn dưới bởi 0, nên theo @thm:monotone-convergence nó có giới hạn $L$. Từ $x_n^2 \ge c$ ta được $L^2 \ge c$, nên $L > 0$. Áp dụng các quy tắc tính giới hạn cho $2 x_n x_{n+1} = x_n^2 + c$ ta được $2L^2 = L^2 + c$, nên $L^2 = c$ và $L = \sqrt{c}$. Với @eq:cpl-heron-error, ta có $2 x_n (x_{n+1} - \sqrt{c}) = x_n^2 + c - 2 x_n \sqrt{c} = (x_n - \sqrt{c})^2$.
:::

::: lean prop:cpl-heron
:::

Theo @eq:cpl-heron-error, sau mỗi bước sai số được bình phương, sai khác một hệ số $1/(2x_n) \approx 0.35$. Trong thực tế, số chữ số đúng tăng gấp đôi sau mỗi bước. Với $c = 2$ và $x_1 = 2$:

| $n$ | $x_n$ | $x_n$ dạng thập phân | $x_n^2 - 2$ |
| --- | --- | --- | --- |
| 1 | $2$ | $2$ | $2$ |
| 2 | $3/2$ | $1.5$ | $1/4$ |
| 3 | $17/12$ | $1.41667$ | $1/144$ |
| 4 | $577/408$ | $1.4142157$ | $1/166464$ |
| 5 | $665857/470832$ | $1.41421356237469$ | khoảng $4.5 \times 10^{-12}$ |

Từ $n = 2$ trở đi, mỗi $x_n = p/q$ thỏa $p^2 - 2q^2 = 1$, nên $x_n^2 - 2 = 1/q^2$. Mọi số hạng đều hữu tỉ, còn giới hạn thì không. Đây lại là lỗ hổng của Chương 1: phép lặp diễn ra trong $\mathbb{Q}$, và chỉ tính đầy đủ của $\mathbb{R}$ mới cho nó một giới hạn.

::: algorithm alg:cpl-heron (Phép lặp Heron)
1. cho $c > 0$, giá trị ban đầu $x > 0$ và số bước $n$
2. lặp lại $n$ lần
3. | gán $x = (x + c/x)/2$
4. trả về $x$
:::

Hàm Go dưới đây chạy @alg:cpl-heron trên các số hữu tỉ chính xác bằng `math/big` và giữ lại mọi số hạng. Với $c = 2$ và $x_1 = 2$, nó trả về các phân số trong bảng, và các phép kiểm thử kiểm tra $x_n^2 - 2 = 1/q^2$ cho từng phân số. Các phân số lớn lên rất nhanh: mẫu số của $x_n$ có số chữ số gần gấp đôi mẫu số của $x_{n-1}$, nên số học chính xác chỉ dùng được cho vài bước, sau đó số dấu phẩy động thay thế.

```go file=examples/N1/heron/heron.go region=heron
x := new(big.Rat).Set(x1)
out := []*big.Rat{x}
for k := 0; k < n; k++ {
    q := new(big.Rat).Quo(c, x) // c/x lies on the other side of the root
    next := new(big.Rat).Add(x, q)
    next.Quo(next, two) // the mean of x and c/x
    out = append(out, next)
    x = next
}
return out
```

::: check chk:cpl-monotone
1. Dãy $a_n = n/(n^2 + 1)$ có đơn điệu không? Chứng minh câu trả lời của bạn.
2. Tính ba số hạng đầu của phép lặp Heron với $c = 3$, bắt đầu từ $x_1 = 2$.
3. Cho $a_1 = 3$ và $a_{n+1} = (a_n + 4)/2$. Chứng minh $(a_n)$ hội tụ và tìm giới hạn của nó.
:::
