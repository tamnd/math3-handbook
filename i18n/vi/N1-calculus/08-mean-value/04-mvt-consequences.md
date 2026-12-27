---
title: Đạo hàm cho ta biết gì về hàm số
source: content/N1-calculus/08-mean-value/04-mvt-consequences.md
source_hash: "e8040b57"
translator: agent
reviewed_by: ""
---

Định lý giá trị trung bình biến các sự kiện về $f'$ thành các sự kiện về $f$. Nếu ta biết một cận hoặc dấu của $f'$ trên một khoảng, thì @eq:mvt-mean-value cho cùng cận hoặc cùng dấu đó cho mỗi dây cung, và do đó cho các hiệu $f(y) - f(x)$.

::: proposition prop:zero-derivative-constant (Đạo hàm bằng 0)
Cho $f$ liên tục trên một khoảng $I$ và khả vi với $f'(x) = 0$ tại mỗi điểm trong $x$ của $I$. Khi đó $f$ là hàm hằng trên $I$.
:::

::: proof
Cho $x < y$ là hai điểm của $I$. Mọi điểm nằm giữa $x$ và $y$ đều là điểm trong của $I$. Theo @thm:mean-value, có một $c \in (x, y)$ với $f(y) - f(x) = f'(c)(y - x) = 0$. Vậy $f(x) = f(y)$ với mọi $x, y \in I$.
:::

::: lean prop:zero-derivative-constant
:::

::: corollary cor:mvt-same-derivative (Đạo hàm bằng nhau)
Nếu $f$ và $g$ khả vi trên một khoảng $I$ với $f' = g'$, thì $f - g$ là hàm hằng trên $I$.
:::

::: proof
Áp dụng @prop:zero-derivative-constant cho $f - g$, hàm có đạo hàm $f' - g' = 0$.
:::

::: lean cor:mvt-same-derivative
:::

Vậy một hàm trên một khoảng được xác định bởi đạo hàm của nó và một giá trị. Nếu $f'(x) = 3x^2$ trên $\mathbb{R}$ và $f(1) = 2$, thì $f - x^3$ là hàm hằng, và hằng số đó là $f(1) - 1 = 1$. Vậy $f(x) = x^3 + 1$. Chương 11 dùng điều này để tính tích phân.

::: pitfall pit:mvt-interval-needed
Khoảng trong @prop:zero-derivative-constant không thể thay bằng một tập bất kỳ. Hàm $f(x) = x/|x|$ trên $\mathbb{R} \setminus \{0\}$ có đạo hàm bằng 0 tại mọi điểm, nhưng $f(-1) = -1$ và $f(1) = 1$. Miền xác định của nó gồm hai khoảng, và $f$ là hằng trên mỗi khoảng.
:::

Dấu của $f'$ cho biết chiều biến thiên của $f$. Ta nói $f$ tăng trên $I$ khi $x < y$ kéo theo $f(x) \le f(y)$ với mọi $x, y \in I$, và giảm khi $x < y$ kéo theo $f(x) \ge f(y)$. Các dạng ngặt là các dạng của @def:strictly-monotone.

::: proposition prop:derivative-sign-monotone (Dấu của đạo hàm)
Cho $f$ liên tục trên một khoảng $I$ và khả vi tại mỗi điểm trong của $I$.

1. Nếu $f' \ge 0$ tại các điểm trong, thì $f$ tăng trên $I$; nếu $f' > 0$ tại đó, thì $f$ tăng ngặt trên $I$.
2. Nếu $f' \le 0$ tại các điểm trong, thì $f$ giảm trên $I$; nếu $f' < 0$ tại đó, thì $f$ giảm ngặt trên $I$.
3. Nếu $f$ tăng trên $I$, thì $f'(x) \ge 0$ tại mỗi điểm trong $x$.
:::

::: proof
Cho $x < y$ thuộc $I$. Theo @thm:mean-value, $f(y) - f(x) = f'(c)(y - x)$ với một $c \in (x, y)$ nào đó, là một điểm trong. Nếu $f'(c) \ge 0$ thì hiệu này $\ge 0$, và nếu $f'(c) > 0$ thì nó $> 0$. Điều này chứng minh 1, và 2 được chứng minh tương tự với các dấu đổi ngược. Với 3, nếu $f$ tăng thì thương $\big(f(x + h) - f(x)\big)/h$ là $\ge 0$ với $h > 0$ và với $h < 0$, vì tử số cùng dấu với $h$. Khi đó giới hạn $f'(x)$ của nó cũng $\ge 0$.
:::

::: lean prop:derivative-sign-monotone
:::

@fig:mvt-monotone-sign minh họa mệnh đề cho một đa thức bậc ba.

::: figure fig:mvt-monotone-sign {fig=n1-monotone-sign width=0.8}
Phía trên là đồ thị của $f(x) = \tfrac13 x^3 - x^2 - 3x$. Phía dưới là đạo hàm của nó $f'(x) = x^2 - 2x - 3 = (x + 1)(x - 3)$, cùng với dấu của đạo hàm. Ở nơi $f' > 0$, trên $(-\infty, -1)$ và trên $(3, \infty)$, hàm $f$ đi lên; ở đó đồ thị của nó được vẽ bằng màu. Ở nơi $f' < 0$, trên $(-1, 3)$, hàm đi xuống.
:::

Chiều ngược lại của dạng ngặt không đúng: $x^3$ tăng ngặt, nhưng đạo hàm của nó bằng 0 tại 0. Một hàm tăng ngặt có $f' \ge 0$ theo phần 3, và không hơn. Đạo hàm dương tại một điểm duy nhất cũng không đủ: @exr:mvt-positive-at-point đưa ra một hàm có $f'(0) > 0$ nhưng không tăng trên bất kỳ khoảng nào quanh 0.

Mệnh đề giúp tìm các cực trị địa phương giữa các điểm tới hạn. Trong @fig:mvt-monotone-sign, $f$ đi lên trên $(-\infty, -1]$ và đi xuống trên $[-1, 3]$, nên nó đạt cực đại địa phương tại $-1$. Nó đi xuống trên $[-1, 3]$ và đi lên trên $[3, \infty)$, nên nó đạt cực tiểu địa phương tại 3. Đây là dấu hiệu đạo hàm cấp một: có cực đại địa phương tại nơi $f'$ đổi dấu từ $+$ sang $-$, và cực tiểu địa phương tại nơi nó đổi dấu từ $-$ sang $+$.

::: example ex:mvt-bernoulli (Bất đẳng thức Bernoulli)
Với mọi số nguyên $n \ge 1$ và mọi $x > -1$, ta có $(1 + x)^n \ge 1 + nx$. Đặt $g(x) = (1 + x)^n - 1 - nx$ trên $(-1, \infty)$. Khi đó $g'(x) = n\big((1 + x)^{n - 1} - 1\big)$. Biểu thức này $\le 0$ khi $-1 < x \le 0$ và $\ge 0$ khi $x \ge 0$. Vậy $g$ giảm trên $(-1, 0]$ và tăng trên $[0, \infty)$, và $g(x) \ge g(0) = 0$ với mọi $x > -1$.
:::

Một cận của $|f'|$ cho một cận của tốc độ thay đổi của $f$.

::: proposition prop:mvt-lipschitz (Cận của đạo hàm)
Cho $f$ liên tục trên một khoảng $I$ và khả vi tại các điểm trong của nó, với $|f'(x)| \le M$ tại các điểm đó. Khi đó $|f(x) - f(y)| \le M|x - y|$ với mọi $x, y \in I$.
:::

::: proof
Với $x \ne y$, @thm:mean-value cho một $c$ nằm giữa $x$ và $y$ với $|f(x) - f(y)| = |f'(c)|\,|x - y| \le M|x - y|$.
:::

::: lean prop:mvt-lipschitz
:::

Chẳng hạn, $|x^3 - y^3| \le 3|x - y|$ với $x, y \in [-1, 1]$, vì $|3t^2| \le 3$ trên đoạn đó. Một hàm có tính chất này với một $M$ nào đó được gọi là hàm Lipschitz. Theo @exr:cont-lipschitz, nó liên tục đều. Chương 13 dùng cận này để chứng minh rằng phương pháp Newton hội tụ.

::: check chk:mvt-consequences
1. Chứng minh rằng $x^3 + x$ tăng ngặt trên $\mathbb{R}$.
2. Tìm các khoảng trên đó $x^3 - 12x$ tăng và các khoảng trên đó nó giảm, và tìm các cực trị địa phương của nó.
3. Cho $f'(x) = 2x + 1$ trên $\mathbb{R}$ và $f(0) = 3$. Tìm $f$.
:::
