---
title: Căn bậc hai và căn bậc n
source: content/N1-calculus/01-real-numbers/05-real-roots.md
source_hash: "06012406"
translator: agent
reviewed_by: ""
---

Ở phổ thông, $\sqrt{2}$ là số có bình phương bằng 2, và máy tính hiện ra $1.4142135\dots$. Cả hai đều không cho bạn biết một số như vậy tồn tại. Trong $\mathbb{Q}$, nó không tồn tại. Bây giờ ta chứng minh rằng trong $\mathbb{R}$ nó tồn tại, và mỗi số dương có đúng một căn bậc $n$ dương. Chứng minh lấy lại tập hợp của @sec:rationals-not-enough, nay xem như một tập số thực, và chỉ ra rằng cận trên đúng của nó chính là căn.

## Chứng minh bằng cận trên đúng

Ta cần một sự kiện đại số. Với các số $0 \le a < b$ và một số nguyên $n \ge 1$,
$$ b^n - a^n = (b - a)\bigl(b^{n-1} + b^{n-2}a + \dots + a^{n-1}\bigr) , $$
và mỗi số hạng trong $n$ số hạng của thừa số thứ hai đều không vượt quá $b^{n-1}$. Vậy
$$ 0 < b^n - a^n \le n\, b^{n-1} (b - a) . $$ {#eq:reals-power-difference}
Nói cách khác: trên $[0, b]$, lũy thừa $t^n$ tăng thêm không quá $n b^{n-1}$ lần lượng tăng của $t$. Bất đẳng thức bên trái nói rằng $t \mapsto t^n$ tăng ngặt trên các số $t \ge 0$.

::: theorem thm:reals-nth-root (Sự tồn tại của căn bậc n)
Cho $x > 0$ là một số thực và $n \ge 1$ là một số nguyên. Có đúng một số thực $y > 0$ với $y^n = x$.
:::

::: proof
Tính duy nhất suy ra từ @eq:reals-power-difference: nếu $0 < y_1 < y_2$ thì $y_1^n < y_2^n$, nên có nhiều nhất một số dương $y$ với $y^n = x$.

Để chứng minh sự tồn tại, đặt $A = \{ t > 0 : t^n < x \}$. Tập $A$ khác rỗng: số $t = x / (1 + x)$ thỏa $0 < t < 1$ và $t < x$, nên $t^n \le t < x$. Tập $A$ bị chặn trên bởi $1 + x$: nếu $t \ge 1 + x$ thì $t > 1$, nên $t^n \ge t > x$ và $t \notin A$. Theo tính đầy đủ, $A$ có cận trên đúng $y$, và $y \ge x/(1+x) > 0$. Ta chứng minh rằng cả $y^n < x$ lẫn $y^n > x$ đều sai.

Giả sử $y^n < x$. Chọn $h$ với $0 < h < 1$ và
$$ h < \frac{x - y^n}{n (y + 1)^{n-1}} . $$
Theo @eq:reals-power-difference với $a = y$ và $b = y + h$,
$$ (y + h)^n - y^n \le n (y + h)^{n-1} h \le n (y + 1)^{n-1} h < x - y^n . $$
Vậy $(y + h)^n < x$ và $y + h \in A$. Điều này mâu thuẫn với việc $y$ là một cận trên của $A$.

Giả sử $y^n > x$. Đặt
$$ k = \frac{y^n - x}{n y^{n-1}} . $$
Khi đó $0 < k < y$, vì $y^n - x < y^n \le n y^n$. Với mỗi $t \ge y - k$ mà $t < y$, @eq:reals-power-difference với $a = t$ và $b = y$ cho
$$ y^n - t^n \le n y^{n-1} (y - t) \le n y^{n-1} k = y^n - x , $$
nên $t^n \ge x$ và $t \notin A$. Mỗi $t \ge y$ cũng thỏa $t^n \ge y^n > x$. Vậy không phần tử nào của $A$ lớn hơn hoặc bằng $y - k$, và $y - k$ là một cận trên của $A$ nhỏ hơn $y$. Điều này mâu thuẫn với việc $y$ là cận trên nhỏ nhất.

Vậy $y^n = x$.
:::

::: lean thm:reals-nth-root
:::

Ta viết căn này là $\sqrt[n]{x}$ hoặc $x^{1/n}$, và viết $\sqrt{x}$ khi $n = 2$. Ta cũng đặt $\sqrt[n]{0} = 0$. Với $x = 2$ và $n = 2$, định lý cho một số thực $\sqrt{2}$, và F1, Chương 3 chỉ ra rằng nó không phải số hữu tỉ. Vậy $\mathbb{R}$ thực sự lớn hơn $\mathbb{Q}$, và các số thuộc $\mathbb{R} \setminus \mathbb{Q}$ là các số vô tỉ.

Chứng minh này lặp lại lập luận của @prop:reals-rationals-gap ở một điểm. Ở đó, các số gần lỗ hổng được dùng để chỉ ra rằng không số hữu tỉ nào là cận trên nhỏ nhất. Ở đây, cùng các đánh giá đó chỉ ra rằng cận trên đúng, nay đã tồn tại, không thể nằm ở phía nào của căn. Vậy nó chính là căn. @fig:reals-root-bisection (a) vẽ tập $A$ trong chứng minh.

::: figure fig:reals-root-bisection {fig=n1-root-bisection width=1}
Hai con đường đến căn bậc hai của 2. (a) Tập $A = \{t > 0 : t^2 < 2\}$ là phần của trục mà trên đó parabol $y = t^2$ nằm dưới đường thẳng $y = 2$; cận trên đúng của nó là $\sqrt{2}$. (b) Phương pháp chia đôi trên $[1, 2]$: mỗi bước chia đôi khoảng và giữ lại nửa chứa $\sqrt{2}$. Hình vẽ bảy khoảng đầu tiên, từ trên xuống.
:::

## Phương pháp chia đôi

Chứng minh không cho ta chữ số nào. Phương pháp chia đôi cho bao nhiêu chữ số tùy ý, bằng số học hữu tỉ chính xác. Bắt đầu với một khoảng $[a, b]$ với $a^2 < 2 \le b^2$, chẳng hạn $[1, 2]$. Xét trung điểm $m$. Nếu $m^2 < 2$ thì căn nằm trong $[m, b]$; nếu không, nó nằm trong $[a, m]$. Giữ lại nửa chứa căn và lặp lại.

::: algorithm alg:reals-bisection-sqrt (Phương pháp chia đôi tìm căn bậc hai)
1. cho $x > 0$ và $a < b$ với $a^2 < x \le b^2$
2. lặp lại $n$ lần
3. | đặt $m = (a + b)/2$
4. | nếu $m^2 < x$ thì đặt $a = m$, ngược lại đặt $b = m$
5. trả về $[a, b]$
:::

Các bước giữ nguyên điều kiện $a^2 < x \le b^2$, nên căn $\sqrt{x}$ luôn nằm trong $[a, b]$, theo phần duy nhất của @thm:reals-nth-root. Sau $k$ bước, khoảng có độ dài $(b - a)/2^k$. Với $\sqrt{2}$ bắt đầu từ $[1, 2]$, các bước đầu tiên là:

| $k$ | $a_k$ | $b_k$ | $b_k - a_k$ |
| --- | --- | --- | --- |
| 0 | $1$ | $2$ | $1$ |
| 1 | $1$ | $3/2 = 1.5$ | $1/2$ |
| 2 | $5/4 = 1.25$ | $3/2$ | $1/4$ |
| 3 | $11/8 = 1.375$ | $3/2$ | $1/8$ |
| 4 | $11/8$ | $23/16 = 1.4375$ | $1/16$ |
| 5 | $45/32 = 1.40625$ | $23/16$ | $1/32$ |
| 6 | $45/32$ | $91/64 = 1.421875$ | $1/64$ |
| 7 | $181/128 = 1.4140625$ | $91/64$ | $1/128$ |

Sau bảy bước, ta biết rằng $1.4140 < \sqrt{2} < 1.4219$. Mỗi bước cho thêm một chữ số nhị phân, nên một chữ số thập phân tốn khoảng $\log_2 10 \approx 3.3$ bước. Vì $2^{-107} < 10^{-32}$, 107 bước cho $\sqrt{2}$ chính xác đến 30 chữ số thập phân, còn dư. Hàm Go `SqrtBisect` trong phần ví dụ chạy @alg:reals-bisection-sqrt với các số hữu tỉ chính xác của `math/big`, nên không có sai số làm tròn nào xen vào. Bài kiểm thử của nó kiểm tra bảng trên, và kiểm tra rằng khoảng thứ 110 cho $\sqrt{2} = 1.414213562373095048801688724210$ đến 30 chữ số.

```go file=examples/N1/bisection/sqrt.go region=bisect
lo, hi := new(big.Rat).Set(a), new(big.Rat).Set(b)
out := [][2]*big.Rat{{lo, hi}}
for k := 0; k < n; k++ {
    m := new(big.Rat).Add(lo, hi)
    m.Quo(m, two) // the midpoint
    sq := new(big.Rat).Mul(m, m)
    if sq.Cmp(x) < 0 {
        lo = m // m*m < x: the root lies to the right of m
    } else {
        hi = m // m*m >= x: the root is m or lies to its left
    }
    out = append(out, [2]*big.Rat{lo, hi})
}
return out
```

Các phân số lớn dần: đầu mút thứ 110 có mẫu số khoảng 34 chữ số. Số học chính xác trả giá cho sự trung thực của nó bằng kích thước. Chương 6 chạy phương pháp chia đôi bằng số dấu phẩy động cho một hàm liên tục bất kỳ, và Chương 13 so sánh nó với các phương pháp nhanh hơn.

Phương pháp chia đôi cũng chứng minh định lý lần thứ hai, một khi ta biết rằng các khoảng lồng nhau có độ dài co về 0 gặp nhau tại một điểm. Đó là chủ đề của mục tiếp theo.

::: check chk:real-roots
1. Vì sao tập $A$ trong chứng minh chứa số $x/(1+x)$?
2. Chạy hai bước của @alg:reals-bisection-sqrt với $x = 3$, bắt đầu từ $[1, 2]$.
3. Cần bao nhiêu bước chia đôi bắt đầu từ $[1, 2]$ để có $\sqrt{2}$ với sai số không quá $10^{-6}$?
:::
