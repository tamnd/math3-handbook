---
title: Định lý giá trị trung gian
source: content/N1-calculus/06-intervals/01-int-ivt.md
source_hash: "20bc27bd"
translator: agent
reviewed_by: ""
---

Lấy $f(x) = x^3 - x - 1$ trên $[1, 2]$. Khi đó $f(1) = -1$ và $f(2) = 5$. Tại trung điểm, $f(1.5) = 0.875 > 0$, nên $f$ đổi dấu trên $[1, 1.5]$. Tại trung điểm tiếp theo, $f(1.25) = -0.296875 < 0$, nên $f$ đổi dấu trên $[1.25, 1.5]$. Mỗi bước chia đôi khoảng và giữ lại một lần đổi dấu bên trong nó. Các khoảng co lại về một điểm $c$, và câu hỏi là $f(c)$ có bằng $0$ hay không.

Trên tập số hữu tỉ, câu trả lời có thể là không. Đa thức $g(x) = x^2 - 2$ liên tục trên $\mathbb{Q}$, với $g(1) = -1 < 0 < 2 = g(2)$, và các khoảng chia đôi của $g$ chính là các khoảng trong bảng ở Chương 1. Chúng co lại về $\sqrt 2$, số này không thuộc $\mathbb{Q}$, và không có số hữu tỉ $x$ nào cho $g(x) = 0$. Vì vậy định lý dưới đây cần tính đầy đủ của $\mathbb{R}$, thông qua tính chất khoảng lồng nhau.

::: theorem thm:intermediate-value (Định lý giá trị trung gian)
Cho $f$ liên tục trên $[a, b]$, và cho $y$ là một số nằm giữa $f(a)$ và $f(b)$. Khi đó có một $c \in [a, b]$ với $f(c) = y$.
:::

::: proof
Nếu $y = f(a)$ hoặc $y = f(b)$, lấy $c = a$ hoặc $c = b$. Trong trường hợp còn lại, $y$ nằm ngặt giữa $f(a)$ và $f(b)$. Hàm $g(x) = f(x) - y$ liên tục theo @thm:continuity-algebra, và một nghiệm của $g$ là một điểm có $f(c) = y$. Nếu $g(a) > 0$, thay $g$ bởi $-g$. Vậy ta có thể giả sử $g(a) < 0 < g(b)$.

Đặt $a_0 = a$ và $b_0 = b$. Khi đã có $[a_k, b_k]$ với $g(a_k) < 0 \le g(b_k)$, đặt $m = (a_k + b_k)/2$. Nếu $g(m) < 0$, đặt $[a_{k+1}, b_{k+1}] = [m, b_k]$; trong trường hợp còn lại, đặt $[a_{k+1}, b_{k+1}] = [a_k, m]$. Trong cả hai trường hợp, $g(a_{k+1}) < 0 \le g(b_{k+1})$, khoảng mới nằm trong khoảng cũ, và $b_k - a_k = (b - a)/2^k$.

Các khoảng này lồng nhau, và vì $2^k > k$ nên độ dài của chúng trở nên nhỏ hơn mọi $\varepsilon > 0$ theo @cor:reals-one-over-n. Theo @prop:reals-nested-intervals, chúng có đúng một điểm chung $c$, và $c \in [a, b]$.

Giả sử $g(c) < 0$. Theo @prop:cont-sign, có một $\delta > 0$ sao cho $g(x) < 0$ với mọi $x \in [a, b]$ thỏa mãn $|x - c| < \delta$. Lấy $k$ với $(b - a)/2^k < \delta$. Vì $c \in [a_k, b_k]$ nên $|b_k - c| < \delta$, do đó $g(b_k) < 0$, điều này sai. Giả sử $g(c) > 0$. Lập luận tương tự với $a_k$ cho $g(a_k) > 0$, điều này cũng sai. Vậy $g(c) = 0$.
:::

::: lean thm:intermediate-value
:::

Chứng minh này là một phép dựng: mỗi bước tính một giá trị của $g$ và giữ lại nửa khoảng có đổi dấu. @fig:int-bisection vẽ các bước cho $x^3 - x - 1$, và bảng dưới đây liệt kê chúng, với $m_k$ là trung điểm của $[a_k, b_k]$.

::: figure fig:int-bisection {fig=n1-ivt-bisection width=1}
Chia đôi cho $f(x) = x^3 - x - 1$ trên $[1, 2]$. (a) Đồ thị gần nghiệm, với ba trung điểm đầu tiên $1.5$, $1.25$ và $1.375$ và dấu của $f$ tại mỗi điểm. (b) Các khoảng $[a_k, b_k]$ với $k = 0$ đến 6. Mỗi khoảng là một nửa của khoảng ở trên nó, và đường nét đứt tại nghiệm $1.3247\dots$ cắt tất cả các khoảng.
:::

| $k$ | $a_k$ | $b_k$ | $m_k$ | $f(m_k)$ |
| --- | --- | --- | --- | --- |
| 0 | $1$ | $2$ | $1.5$ | $0.875$ |
| 1 | $1$ | $1.5$ | $1.25$ | $-0.296875$ |
| 2 | $1.25$ | $1.5$ | $1.375$ | $0.224609\dots$ |
| 3 | $1.25$ | $1.375$ | $1.3125$ | $-0.051513\dots$ |
| 4 | $1.3125$ | $1.375$ | $1.34375$ | $0.082611\dots$ |
| 5 | $1.3125$ | $1.34375$ | $1.328125$ | $0.014575\dots$ |

Sau 6 bước, nghiệm nằm trong $[1.3125, 1.328125]$, một khoảng có độ dài $1/64$. Trung điểm $1.3203125$ của nó cách nghiệm không quá $1/128 < 0.008$. Quy tắc này đúng trong trường hợp tổng quát. Đó là **phương pháp chia đôi**, và ta viết nó thành một thuật toán cho máy tính.

::: algorithm alg:bisection (Chia đôi)
1. cho $f$ liên tục trên $[a, b]$ với $f(a) < 0 < f(b)$, và một dung sai $\tau > 0$
2. trong khi $b - a > \tau$
3. | đặt $m = (a + b)/2$
4. | nếu $f(m) < 0$ thì đặt $a = m$, ngược lại đặt $b = m$
5. trả về $[a, b]$ và trung điểm của nó
:::

Vòng lặp giữ nguyên quy tắc $f(a) < 0 \le f(b)$, nên theo chứng minh của @thm:intermediate-value, khoảng cuối cùng chứa một nghiệm $c$ của $f$. Khi đó trung điểm $\tilde c$ của khoảng cuối cùng thỏa mãn $|\tilde c - c| \le \tau/2$. Sau $n$ bước, độ dài là $(b - a)/2^n$, nên vòng lặp dừng sau số $n$ nhỏ nhất thỏa mãn
$$ \frac{b - a}{2^n} \le \tau , \qquad\text{tức là}\qquad n \ge \log_2 \frac{b - a}{\tau} . $$ {#eq:int-bisection-steps}
Với $[1, 2]$ và $\tau = 10^{-6}$, ta được $n = 20$, vì $2^{20} = 1048576$. Mỗi bước tốn một lần tính giá trị của $f$, và mỗi bước thu thêm một chữ số nhị phân của nghiệm, nên khoảng 3.3 bước thu thêm một chữ số thập phân. Với $f(a) > 0 > f(b)$, chạy thuật toán cho $-f$.

Chương trình Go dưới đây là vòng lặp của @alg:bisection trên `float64`. Nó có thêm một quy tắc dừng: khi trung điểm không còn nằm ngặt giữa $a$ và $b$, hai đầu mút là hai số liền kề trong các số `float64`, và không thể chia đôi thêm nữa.

```go file=examples/N1/bisection/bisect_float.go region=findroot
lo, hi = a, b
for hi-lo > tol {
    m := lo + (hi-lo)/2
    if m <= lo || m >= hi {
        break // lo and hi are neighbours in float64
    }
    fm := f(m)
    steps++
    if fm == 0 {
        return m, m, steps, nil
    }
    if (fm < 0) == (fa < 0) {
        lo = m // f(m) has the sign of f(a): keep the right half
    } else {
        hi = m // f(m) has the sign of f(b): keep the left half
    }
}
return lo, hi, steps, nil
```

Với $f(x) = x^3 - x - 1$ trên $[1, 2]$ và `tol` $= 10^{-6}$, chương trình dừng sau 20 bước, như @eq:int-bisection-steps dự báo, với một khoảng quanh $1.3247180$. Với $x^2 - 2$ và một dung sai nhỏ hơn khoảng cách giữa các số `float64`, chương trình dừng sau 52 bước tại hai số liền kề, và một trong hai số là giá trị `float64` của $\sqrt 2$. Một điều cần lưu ý: gần nghiệm, giá trị tính được của $f(m)$ có sai số làm tròn, và dấu của nó có thể sai khi $|f(m)|$ nhỏ hơn các sai số này. Khi đó cận sai số đúng cho một nghiệm của hàm được tính trên máy, và nghiệm này nằm gần nghiệm của $f$. Chương 13 làm rõ điều này.

Định lý có một dạng không nhắc đến đầu mút. Ta gọi một tập $S \subseteq \mathbb{R}$ là lồi khi $x < z < y$ với $x, y \in S$ luôn kéo theo $z \in S$. Mỗi khoảng của @def:reals-interval đều lồi, kể cả các nửa đường thẳng, $\mathbb{R}$ và các điểm đơn $[a, a]$. Ngược lại, một tập lồi khác rỗng $S$ là một khoảng. Gọi $s$ là cận dưới đúng của nó, hoặc $-\infty$ nếu $S$ không bị chặn dưới, và $t$ là cận trên đúng của nó, hoặc $\infty$. Theo @prop:reals-sup-approx, mỗi $z$ với $s < z < t$ nằm giữa hai điểm của $S$, nên $z \in S$, và $S$ là khoảng có hai đầu mút $s$ và $t$.

::: corollary cor:int-image-interval (Ảnh của một khoảng qua hàm liên tục)
Cho $f$ liên tục trên một khoảng $I$. Khi đó ảnh $f(I) = \{f(x) : x \in I\}$ là một khoảng.
:::

::: proof
Cho $u < w < v$ với $u = f(x)$ và $v = f(y)$, trong đó $x, y \in I$. Khoảng đóng giữa $x$ và $y$ nằm trong $I$, và @thm:intermediate-value áp dụng trên khoảng đó cho một điểm $z$ với $f(z) = w$. Vậy $f(I)$ lồi, và một tập lồi khác rỗng là một khoảng.
:::

::: lean cor:int-image-interval
:::

Ảnh có thể là một khoảng khác loại với $I$. Với $x^2$ trên $(-1, 1)$, ảnh là $[0, 1)$, và @exr:int-images tìm thêm các trường hợp khác. Cả hai giả thiết của định lý đều cần thiết. Tính liên tục: hàm $H$ với $H(x) = -1$ khi $x < 0$ và $H(x) = 1$ khi $x \ge 0$ có $H(-1) < 0 < H(1)$ nhưng không có nghiệm. Miền là một khoảng: hàm $1/x$ trên $[-1, 0) \cup (0, 1]$ liên tục tại mỗi điểm của miền xác định, với $1/x = -1$ tại $-1$ và $1$ tại $1$, nhưng nó không bao giờ bằng 0. Ví dụ $x^2 - 2$ trên $\mathbb{Q}$ cho thấy miền xác định phải là một khoảng số thực.

::: example ex:int-roots (Định vị nghiệm)
1. Phương trình $x^5 - 3x + 1 = 0$. Các giá trị của $p(x) = x^5 - 3x + 1$ tại $-2, -1, 0, 1, 2$ là $-25, 3, 1, -1, 27$. Hàm đổi dấu trên $[-2, -1]$, trên $[0, 1]$ và trên $[1, 2]$, nên $p$ có ít nhất ba nghiệm thực.
2. Phương trình $x = 1/(1 + x^2)$ trên $[0, 1]$. Đặt $g(x) = x - 1/(1 + x^2)$. Khi đó $g(0) = -1$ và $g(1) = 1/2$, nên có một nghiệm trong $(0, 1)$. Vì $g(0.5) = -0.3$ và $g(0.75) = 0.11$, nghiệm nằm trong $(0.5, 0.75)$.
3. Với hàm $\cos$ của Chương 16: hàm $\cos x - x$ bằng $1$ tại $0$ và bằng $\cos 1 - 1 < 0$ tại $1$, nên phương trình $\cos x = x$ có một nghiệm trong $(0, 1)$.
:::

::: pitfall pit:int-same-sign
Định lý không nói gì khi $f(a)$ và $f(b)$ cùng dấu. Hàm $x^2 - \tfrac14$ dương tại $-1$ và tại $1$, nhưng có hai nghiệm $\pm\tfrac12$ ở giữa. Phương pháp chia đôi bắt đầu trên $[-1, 1]$ không có lần đổi dấu nào để giữ lại, nên không thể bắt đầu. Trước hết hãy tính $f$ tại nhiều điểm hơn.
:::

::: check chk:int-ivt
1. Chứng minh rằng $x^3 + 2x = 5$ có một nghiệm trong $[1, 2]$, và cho biết hai khoảng chia đôi đầu tiên.
2. Cần bao nhiêu bước chia đôi trên $[0, 4]$ để có một khoảng có độ dài không quá $10^{-3}$?
3. Hàm $f(x) = 1/x$ trên $[-1, 1] \setminus \{0\}$ có mâu thuẫn với định lý không? Giải thích.
:::
