---
title: Định lý giá trị trung bình
source: content/N1-calculus/08-mean-value/03-mvt-mean-value.md
source_hash: "11094fd3"
translator: agent
reviewed_by: ""
---

Hãy làm nghiêng hình vẽ của định lý Rolle sao cho hai đầu mút ở hai độ cao khác nhau. Tiếp tuyến nằm ngang trở thành một tiếp tuyến song song với dây cung. Đó là định lý giá trị trung bình, và chứng minh của nó làm thẳng lại chỗ nghiêng.

::: theorem thm:mean-value (Định lý giá trị trung bình)
Cho $f$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$, với $a < b$. Khi đó có một $c \in (a, b)$ sao cho
$$ f'(c) = \frac{f(b) - f(a)}{b - a} . $$ {#eq:mvt-mean-value}
:::

::: proof
Gọi $m = \big(f(b) - f(a)\big)/(b - a)$ là hệ số góc của dây cung, và $\ell(x) = f(a) + m(x - a)$ là đường thẳng đi qua $(a, f(a))$ và $(b, f(b))$. Hàm $g = f - \ell$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$, với $g'(x) = f'(x) - m$. Ngoài ra $g(a) = 0$ và $g(b) = f(b) - f(a) - m(b - a) = 0$. Theo @thm:rolle, có một $c \in (a, b)$ với $g'(c) = 0$, tức là $f'(c) = m$.
:::

::: lean thm:mean-value
:::

**Định lý giá trị trung bình** là tên gọi của @thm:mean-value. Theo ngôn ngữ chuyển động, gọi $f(t)$ là vị trí của một chiếc ô tô tại thời điểm $t$. Khi đó vế phải của @eq:mvt-mean-value là tốc độ trung bình trên $[a, b]$, và $f'(c)$ là tốc độ tại thời điểm $c$. Định lý cho ta thời điểm ở phần mở đầu, lúc tốc độ bằng tốc độ trung bình. Hai dạng khác của @eq:mvt-mean-value rất hay dùng. Dạng thứ nhất là
$$ f(b) - f(a) = f'(c)\,(b - a) . $$
Dạng thứ hai đặt $b = a + h$ và viết $c = a + \theta h$ với $0 < \theta < 1$:
$$ f(a + h) = f(a) + f'(a + \theta h)\, h . $$
Hãy so sánh dạng này với xấp xỉ tuyến tính của @prop:linear-approximation. Ở đó hệ số góc là $f'(a)$ và có thêm một số hạng sai số. Ở đây không có số hạng sai số, nhưng hệ số góc được lấy tại một điểm chưa biết nằm giữa $a$ và $a + h$. Dạng này cũng đúng với $h < 0$, khi áp dụng định lý trên $[a + h, a]$.

::: example ex:mvt-root-101 (Ước lượng một căn)
Cho $f(x) = \sqrt x$ trên $[100, 101]$. Định lý giá trị trung bình cho một $c \in (100, 101)$ với
$$ \sqrt{101} - 10 = \frac{1}{2\sqrt c} . $$
Vì $10 < \sqrt c < \sqrt{101} < 11$, vế phải nằm giữa $\tfrac1{22}$ và $\tfrac1{20}$. Vậy $10.045 < \sqrt{101} < 10.05$. Thật ra $\sqrt{101} = 10.0498\ldots$. Định lý cho một cận chứ không chỉ một giá trị ước lượng, vì ta biết khoảng chứa $c$.
:::

Cauchy chứng minh một dạng của định lý với hai hàm. Cho một điểm chuyển động trong mặt phẳng, với vị trí $\big(g(t), f(t)\big)$ tại thời điểm $t$. Dây cung từ điểm đầu đến điểm cuối có phương $\big(g(b) - g(a), f(b) - f(a)\big)$, và vận tốc tại thời điểm $t$ là $\big(g'(t), f'(t)\big)$. Định lý nói rằng tại một thời điểm nào đó, vận tốc song song với dây cung, như trong @fig:mvt-cauchy-mvt.

::: theorem thm:cauchy-mean-value (Định lý giá trị trung bình Cauchy)
Cho $f$ và $g$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$, với $a < b$. Khi đó có một $c \in (a, b)$ sao cho
$$ \big(f(b) - f(a)\big)\, g'(c) = \big(g(b) - g(a)\big)\, f'(c) . $$
Nếu thêm điều kiện $g'(x) \ne 0$ với mọi $x \in (a, b)$, thì $g(b) \ne g(a)$, và
$$ \frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)} . $$ {#eq:mvt-cauchy}
:::

::: proof
Đặt $h(x) = \big(f(b) - f(a)\big) g(x) - \big(g(b) - g(a)\big) f(x)$. Hàm này liên tục trên $[a, b]$ và khả vi trên $(a, b)$. Khai triển các tích, ta được
$$ h(a) = f(b) g(a) - f(a) g(b) = h(b) . $$
Theo @thm:rolle, có một $c \in (a, b)$ với $h'(c) = 0$, và đó là khẳng định thứ nhất. Nếu $g' \ne 0$ trên $(a, b)$, thì $g(b) \ne g(a)$, vì nếu không, @thm:rolle áp dụng cho $g$ sẽ cho một nghiệm của $g'$. Vậy ta có thể chia cho $g'(c)$ và cho $g(b) - g(a)$, và được @eq:mvt-cauchy.
:::

::: lean thm:cauchy-mean-value
:::

::: figure fig:mvt-cauchy-mvt {fig=n1-cauchy-mvt width=0.75}
Đường cong $t \mapsto \big(g(t), f(t)\big) = (3t - t^2, t)$ với $0 \le t \le 2.5$, từ $(0, 0)$ đến $(1.25, 2.5)$, và dây cung của nó. Tại thời điểm $t = 1.25$, vận tốc $\big(g'(t), f'(t)\big) = (0.5, 1)$ song song với dây cung, và tiếp tuyến tại đó được vẽ bằng màu. Đường cong quay ngược lại tại $t = 1.5$, nên nó không phải đồ thị của một hàm theo $g$.
:::

Với $g(x) = x$, định lý này chính là định lý giá trị trung bình. Ta không thể chứng minh nó bằng cách áp dụng định lý giá trị trung bình cho $f$ và cho $g$ một cách riêng rẽ: cách đó cho hai điểm $c_1$ và $c_2$, nói chung khác nhau, và @exr:mvt-cauchy-practice đưa ra một ví dụ. Dạng Cauchy là công cụ cho quy tắc L'Hôpital trong @sec:mvt-lhopital.

::: check chk:mvt-mean-value
1. Tìm mọi điểm $c$ mà định lý giá trị trung bình cho với $x^3$ trên $[0, 3]$.
2. Dùng định lý giá trị trung bình để chứng minh $\sqrt{1 + x} < 1 + \tfrac x2$ với $x > 0$.
3. Một chiếc ô tô đi được 100 kilômét trong 70 phút. Chứng minh rằng tại một thời điểm nào đó, tốc độ của nó lớn hơn 85 kilômét mỗi giờ.
:::
