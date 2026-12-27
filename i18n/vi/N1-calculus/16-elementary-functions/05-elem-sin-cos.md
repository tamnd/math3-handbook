---
title: Sin và côsin
source: content/N1-calculus/16-elementary-functions/05-elem-sin-cos.md
source_hash: "eacaef6e"
translator: agent
reviewed_by: ""
---

Ở phổ thông, $\sin x$ là tỉ số của hai cạnh trong một tam giác vuông có một góc $x$, và góc được đo bằng độ dài của một cung trên đường tròn đơn vị. Mỗi bước đều dùng hình học mà sách này chưa xây dựng: độ dài của một đường cong cần tích phân của Chương 10 áp dụng cho đường cong, và việc đó phải chờ đến N2. Vì vậy ta định nghĩa sin và côsin như đã định nghĩa $\exp$, bằng chuỗi, chứng minh các quy tắc của chúng từ chuỗi, và chỉ gặp đường tròn ở cuối, trong Mục 6.

::: definition def:sin (Hàm sin)
**Hàm sin** là hàm $\sin : \mathbb{R} \to \mathbb{R}$ với
$$ \sin x = \sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k + 1)!} = x - \frac{x^3}{6} + \frac{x^5}{120} - \frac{x^7}{5040} + \cdots . $$ {#eq:elem-sin-series}
:::

::: lean def:sin
:::

::: definition def:cos (Hàm côsin)
**Hàm côsin** là hàm $\cos : \mathbb{R} \to \mathbb{R}$ với
$$ \cos x = \sum_{k=0}^\infty \frac{(-1)^k x^{2k}}{(2k)!} = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \frac{x^6}{720} + \cdots . $$ {#eq:elem-cos-series}
:::

::: lean def:cos
:::

Cả hai chuỗi đều hội tụ tuyệt đối với mọi $x$: nếu không kể dấu, các số hạng của chúng là các số hạng của chuỗi của $\exp |x|$, nên @thm:comparison-test áp dụng được. Chuỗi của sin chỉ có lũy thừa bậc lẻ, nên $\sin(-x) = -\sin x$; chuỗi của côsin chỉ có lũy thừa bậc chẵn, nên $\cos(-x) = \cos x$. Tại 0, $\sin 0 = 0$ và $\cos 0 = 1$. Chuỗi của $\exp$ tách thành các số hạng bậc chẵn và các số hạng bậc lẻ, và khi đổi dấu xen kẽ, chúng trở thành chuỗi của $\cos$ và $\sin$. Với số phức, mà tập sách này không dùng, điều này trở thành công thức Euler $e^{ix} = \cos x + i \sin x$; phần ghi chú của chương nói thêm về nó.

## Đạo hàm

::: theorem thm:sin-cos-derivatives (Đạo hàm của sin và côsin)
$\sin$ và $\cos$ khả vi trên $\mathbb{R}$, và
$$ \sin' = \cos , \qquad \cos' = -\sin . $$
:::

::: proof
Cả hai đều là chuỗi lũy thừa có bán kính hội tụ vô hạn. Theo @thm:power-series-differentiable, ta có thể lấy đạo hàm từng số hạng. Đạo hàm của số hạng $(-1)^k x^{2k+1}/(2k + 1)!$ là $(-1)^k x^{2k}/(2k)!$, số hạng của chuỗi côsin. Đạo hàm của $(-1)^k x^{2k}/(2k)!$ bằng 0 khi $k = 0$, và với $k \ge 1$ nó bằng
$$ \frac{(-1)^k x^{2k-1}}{(2k - 1)!} = -\frac{(-1)^{k-1} x^{2(k-1)+1}}{(2(k - 1) + 1)!} , $$
tức là số đối của số hạng có chỉ số $k - 1$ của chuỗi sin.
:::

::: lean thm:sin-cos-derivatives
:::

Vậy $\sin'' = -\sin$ và $\cos'' = -\cos$. Cả hai hàm đều là nghiệm của phương trình $y'' + y = 0$. Chương 17 chứng minh rằng mọi nghiệm của phương trình này có dạng $a \cos + b \sin$, và $\sin$ và $\cos$ là các nghiệm với giá trị ban đầu $y(0) = 0, y'(0) = 1$ và $y(0) = 1, y'(0) = 0$.

Phương pháp của chứng minh tiếp theo rất đáng học. Để chứng minh hai biểu thức bằng nhau, hãy chứng minh rằng hiệu của chúng có đạo hàm bằng 0 và bằng 0 tại một điểm.

::: proposition prop:sin-sq-add-cos-sq (Hệ thức Pythagore cho sin và côsin)
Với mọi số thực $x$, $\sin^2 x + \cos^2 x = 1$. Nói riêng, $|\sin x| \le 1$ và $|\cos x| \le 1$.
:::

::: proof
Đặt $f = \sin^2 + \cos^2$. Theo @thm:sin-cos-derivatives và quy tắc tích, $f' = 2 \sin \cos + 2 \cos \cdot (-\sin) = 0$. Theo @prop:zero-derivative-constant, $f$ là hằng số, và $f(0) = 0 + 1 = 1$.
:::

::: lean prop:sin-sq-add-cos-sq
:::

Cận $|\sin x| \le 1$ không hề hiển nhiên khi nhìn vào chuỗi. Với $x = 10$, các số hạng tăng đến $10^9/9! = 2756$ rồi mới giảm, và chúng triệt tiêu lẫn nhau để còn lại $\sin 10 = -0.544$.

## Các công thức cộng

::: proposition prop:elem-addition (Công thức cộng)
Với mọi số thực $x$ và $y$,
$$ \sin(x + y) = \sin x \cos y + \cos x \sin y , \qquad \cos(x + y) = \cos x \cos y - \sin x \sin y . $$ {#eq:elem-addition}
:::

::: proof
Cố định $y$ và đặt
$$ f(x) = \sin(x + y) - \sin x \cos y - \cos x \sin y , \qquad g(x) = \cos(x + y) - \cos x \cos y + \sin x \sin y . $$
Theo @thm:sin-cos-derivatives và quy tắc dây chuyền, $f' = g$ và $g' = -f$. Vậy $(f^2 + g^2)' = 2 f g - 2 g f = 0$, và $f^2 + g^2$ là hằng số. Tại $x = 0$, $f(0) = \sin y - \sin y = 0$ và $g(0) = \cos y - \cos y = 0$. Vậy $f^2 + g^2 = 0$ tại mọi điểm, và $f = g = 0$.
:::

::: lean prop:elem-addition
:::

Với $y = x$, ta có các công thức nhân đôi $\sin 2x = 2 \sin x \cos x$ và $\cos 2x = \cos^2 x - \sin^2 x = 1 - 2 \sin^2 x$. Thay $y$ bằng $-y$, ta có $\cos(x - y) = \cos x \cos y + \sin x \sin y$. @exr:elem-addition-series yêu cầu một chứng minh thứ hai của @eq:elem-addition trực tiếp từ chuỗi, bằng tích Cauchy, như đã làm với $\exp$.

## Tính toán bằng chuỗi

Với $|x| \le 2$, các số hạng của cả hai chuỗi giảm theo giá trị tuyệt đối kể từ số hạng thứ hai, vì tỉ số của hai số hạng liên tiếp không vượt quá $x^2/6 \le \tfrac23$. Vậy @thm:alternating-series-test đặt giá trị của tổng giữa hai tổng riêng liên tiếp bất kỳ. Chẳng hạn, với $0 \le x \le 2$,
$$ 1 - \frac{x^2}{2} \le \cos x \le 1 - \frac{x^2}{2} + \frac{x^4}{24} , \qquad x - \frac{x^3}{6} \le \sin x \le x . $$ {#eq:elem-sin-cos-bounds}
Các cận này là công cụ của mục tiếp theo. Tại $x = 1$, chúng cho $0.5 \le \cos 1 \le 0.5417$; giá trị đúng là $\cos 1 = 0.540302$. Thêm số hạng thì được thêm chữ số: các tổng riêng của $\cos 1$ đến $x^6$ và đến $x^8$ là $0.5402778$ và $0.5403026$.

::: check chk:elem-sin-cos
1. Tìm đạo hàm của $\sin^2 x$ và của $\cos(x^2)$.
2. Dùng @eq:elem-sin-cos-bounds để chặn trên và chặn dưới $\sin \tfrac12$.
3. Chứng minh $\cos 2x = 2 \cos^2 x - 1$ từ @eq:elem-addition và @prop:sin-sq-add-cos-sq.
:::
