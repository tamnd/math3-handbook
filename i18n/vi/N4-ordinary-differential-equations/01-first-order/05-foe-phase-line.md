---
title: Phương trình ôtônôm và đường pha
source: content/N4-ordinary-differential-equations/01-first-order/05-foe-phase-line.md
source_hash: "e2266565"
translator: agent
reviewed_by: ""
---

Phương trình logistic $y' = ry(1 - y/K)$ có vế phải không phụ thuộc vào $t$. Với những phương trình như vậy, trường hướng như nhau trên mọi đường thẳng đứng, và một hình vẽ trên một đường thẳng mô tả mọi nghiệm. Mục này làm chính xác khẳng định đó.

::: definition def:foe-autonomous (Phương trình ôtônôm)
Một phương trình $y' = f(y)$, trong đó vế phải phụ thuộc vào $y$ và không phụ thuộc vào $t$, là một **phương trình ôtônôm**. Ta lấy $f$ thuộc lớp $C^1$ trên một khoảng mở $I$, để $f$ Lipschitz địa phương và @thm:picard-lindelof cho một nghiệm duy nhất đi qua mỗi điểm của $\mathbb{R} \times I$.
:::

::: lean def:foe-autonomous
:::

Nếu $y$ là một nghiệm của một phương trình ôtônôm thì mỗi phép dịch $t \mapsto y(t - s)$ cũng vậy, vì $\frac{d}{dt} y(t - s) = f(y(t - s))$. Vậy các nghiệm với $y(t_0) = y_0$ là các phép dịch của nghiệm với $y(0) = y_0$, và chỉ cần nghiên cứu thời điểm ban đầu $0$.

::: definition def:foe-equilibrium (Điểm cân bằng)
Một điểm $c \in I$ với $f(c) = 0$ là một **điểm cân bằng** của $y' = f(y)$. Khi đó hàm hằng $y = c$ là một nghiệm, một nghiệm cân bằng.
:::

::: lean def:foe-equilibrium
:::

## Hành vi của một nghiệm

::: theorem thm:foe-phase-line (Nghiệm của một phương trình ôtônôm)
Cho $f$ thuộc lớp $C^1$ trên một khoảng mở $I$, và cho $y$ là một nghiệm của $y' = f(y)$ với $y(0) = y_0$, trên khoảng tồn tại lớn nhất của nó.

1. Nếu $f(y_0) = 0$ thì $y$ là hằng số $y_0$.
2. Nếu $f(y_0) \ne 0$ thì $f(y(t))$ cùng dấu với $f(y_0)$ với mọi $t$, và $y$ đơn điệu ngặt.
3. Cho $a < y_0 < b$ là các điểm cân bằng với $f > 0$ trên $(a, b)$. Khi đó $y$ tồn tại với mọi $t \in \mathbb{R}$, nó tăng, và $y(t) \to b$ khi $t \to \infty$ và $y(t) \to a$ khi $t \to -\infty$. Điều tương tự đúng với $f < 0$ trên $(a, b)$, với vai trò của $a$ và $b$ đổi chỗ.
:::

::: proof
1. Hằng số $y_0$ là một nghiệm, và nghiệm là duy nhất.

2. Nếu $f(y(t_1)) = 0$ với một $t_1$ nào đó thì $y(t_1)$ là một điểm cân bằng, và theo tính duy nhất, $y$ là hằng số $y(t_1)$. Khi đó $f(y_0) = 0$, điều này sai. Vậy hàm liên tục $t \mapsto f(y(t))$ không có không điểm, và theo định lý giá trị trung gian, nó giữ một dấu. Vì $y' = f(y)$, hàm $y$ đơn điệu ngặt.

3. Theo phần 2, nghiệm không thể đạt tới $a$ hay $b$, nên nó ở trong $(a, b)$ và tăng. Cho $L$ là hằng số Lipschitz của $f$ trên $[a, b]$. Định nghĩa
$$ G(z) = \int_{y_0}^{z} \frac{ds}{f(s)} \qquad (a < z < b) . $$ {#eq:foe-time-map}
Theo quy tắc dây chuyền, $\frac{d}{dt} G(y(t)) = y'(t)/f(y(t)) = 1$, nên $G(y(t)) = t$ với mọi $t$ trong khoảng tồn tại. Bây giờ $0 < f(s) = f(s) - f(b) \le L (b - s)$ với $s < b$, nên
$$ G(z) \ge \int_{y_0}^{z} \frac{ds}{L (b - s)} = \frac{1}{L} \ln \frac{b - y_0}{b - z} \to \infty \quad (z \to b) . $$
Nghiệm tồn tại với mọi $t$. Để thấy điều này, đặt $g = f$ trên $[a, b]$ và $g = 0$ bên ngoài. Vì $f(a) = f(b) = 0$, hàm $g$ liên tục và Lipschitz với hằng số $L$ trên toàn $\mathbb{R}$, nên theo @thm:cmap-picard-lindelof, phương trình $y' = g(y)$ có một nghiệm với $y(0) = y_0$ trên mỗi khoảng $[-T, T]$. Theo phần 2 áp dụng cho $g$, nghiệm đó ở trong $(a, b)$, nơi $g = f$, nên nó là nghiệm của ta. Vì tăng và bị chặn, $y$ có một giới hạn $y_\infty \le b$ khi $t \to \infty$. Nếu $y_\infty < b$ thì $G(y(t)) \le G(y_\infty) < \infty$ với mọi $t$, mâu thuẫn với $G(y(t)) = t$. Vậy $y_\infty = b$. Giới hạn tại $-\infty$ là $a$ theo cùng lập luận với $f(s) - f(a) \le L(s - a)$.
:::

Phần 3 dùng điều kiện Lipschitz tại các điểm cân bằng. Không có nó, một nghiệm có thể đạt tới một điểm cân bằng trong thời gian hữu hạn, như @exr:foe-continuous-f chỉ ra với $y' = -2\sqrt{|y|}$.

Công thức $G(y(t)) = t$ là nghiệm của phương trình tách biến $dy/f(y) = dt$. Định lý chỉ dùng nó để đo thời gian, và ta không cần nghịch đảo $G$.

## Đường pha

Theo @thm:foe-phase-line, hành vi của mỗi nghiệm được xác định bởi các điểm cân bằng và dấu của $f$ giữa chúng. Ta vẽ điều này trên một đường thẳng. **Đường pha** của $y' = f(y)$ là khoảng $I$ với các điểm cân bằng được đánh dấu bằng các điểm, và với một mũi tên trên mỗi khoảng giữa các điểm cân bằng: hướng lên ở nơi $f > 0$ và hướng xuống ở nơi $f < 0$.

::: example ex:foe-phase-line (Một đa thức bậc ba)
Với $y' = y(1 - y)(y - 2)$, các điểm cân bằng là $0$, $1$ và $2$. Dấu của $f$ là $+$ trên $(-\infty, 0)$, $-$ trên $(0, 1)$, $+$ trên $(1, 2)$ và $-$ trên $(2, \infty)$. Vậy các nghiệm nằm giữa $0$ và $1$ giảm về $0$, và các nghiệm nằm giữa $1$ và $2$ tăng tới $2$; ngược thời gian, cả hai dần tới $1$. Một nghiệm nằm trên $2$ giảm về $2$, và một nghiệm nằm dưới $0$ tăng tới $0$; ngược thời gian, cả hai đi ra vô cực trong thời gian hữu hạn, như với $y' = -y^3$. @fig:foe-phase-line cho thấy đường pha ở bên trái các nghiệm.
:::

::: figure fig:foe-phase-line {fig=n4-foe-phase-line width=0.8}
Các nghiệm của $y' = y(1 - y)(y - 2)$ và đường pha của nó (bên trái). Các điểm cân bằng $0$ và $2$ hút, và điểm cân bằng $1$ đẩy. Trong mỗi dải giữa các điểm cân bằng, các nghiệm là các phép dịch của nhau.
:::

Một điểm cân bằng $c$ là một [điểm hút]{.idx} nếu các nghiệm ở gần, ở cả hai phía, dần tới $c$, và là một [điểm đẩy]{.idx} nếu chúng rời xa ở cả hai phía. Nó là [nửa ổn định]{.idx} nếu chúng dần tới $c$ ở một phía và rời xa ở phía kia. Các từ này là các phiên bản địa phương của khái niệm ổn định mà Chương 10 định nghĩa cho các hệ.

::: proposition prop:foe-sign-test (Tiêu chuẩn đạo hàm)
Cho $c$ là một điểm cân bằng của $y' = f(y)$. Nếu $f'(c) < 0$ thì $c$ là một điểm hút. Nếu $f'(c) > 0$ thì $c$ là một điểm đẩy.
:::

::: proof
Nếu $f'(c) < 0$ thì $f(y)/(y - c) \to f'(c) < 0$ khi $y \to c$, nên có $\delta > 0$ với $f > 0$ trên $(c - \delta, c)$ và $f < 0$ trên $(c, c + \delta)$. Theo phần 3 của @thm:foe-phase-line, các nghiệm bắt đầu trong hai khoảng này dần tới $c$. Trường hợp $f'(c) > 0$ tương tự, với các dấu đảo ngược và giới hạn tại $-\infty$.
:::

Khi $f'(c) = 0$, tiêu chuẩn không nói gì. Ba phương trình $y' = -y^3$, $y' = y^3$ và $y' = y^2$ có $f'(0) = 0$, và $0$ lần lượt là một điểm hút, một điểm đẩy và một điểm cân bằng nửa ổn định. Gần một điểm hút, một nghiệm của $y' = f(y)$ thỏa mãn $y - c \approx C e^{f'(c) t}$, nên số $-f'(c)$ là tốc độ tiến lại gần. Với $y' = -y^3$, sự tiến lại gần chậm hơn mọi hàm mũ: nghiệm $y = 1/\sqrt{2t + 1}$ có $y \to 0$ như $t^{-1/2}$.

::: pitfall pit:foe-equilibrium-in-time
Một nghiệm không đạt tới một điểm hút trong thời gian hữu hạn, và định lý chứng minh điều đó: nghiệm cân bằng là nghiệm duy nhất đi qua $c$. Đồ thị của các nghiệm số thường có vẻ đạt tới điểm cân bằng, vì khoảng cách nhỏ hơn bề rộng của nét vẽ. Khẳng định “nghiệm đạt tới $c$ tại $t = 3$” là sai mỗi khi $f$ Lipschitz gần $c$.
:::

## Đánh bắt

Cho $y$ là một quần thể cá tính theo đơn vị của sức chứa, tăng trưởng logistic với tốc độ $1$, và cho cá bị đánh bắt với tốc độ không đổi $h \ge 0$:
$$ y' = y (1 - y) - h . $$ {#eq:foe-harvest}
Các điểm cân bằng là nghiệm của $y^2 - y + h = 0$. Với $h < \tfrac14$ có hai điểm,
$$ y_\pm = \frac{1 \pm \sqrt{1 - 4h}}{2} , $$
và $f > 0$ giữa chúng. Vậy điểm lớn hơn $y_+$ là một điểm hút và điểm nhỏ hơn $y_-$ là một điểm đẩy. Một quần thể nằm trên $y_-$ tồn tại và dần tới $y_+$. Một quần thể nằm dưới $y_-$ giảm và đạt tới $0$ trong thời gian hữu hạn, nghĩa là nghề cá sụp đổ. Với $h = 0.16$, hai điểm cân bằng là $0.2$ và $0.8$. @fig:foe-harvest cho thấy trường hợp này và hai tốc độ lớn hơn.

::: figure fig:foe-harvest {fig=n4-foe-harvest width=1.0}
Các nghiệm của $y' = y(1 - y) - h$ với $h = 0.16$ (bên trái), $h = 0.25$ (ở giữa) và $h = 0.3$ (bên phải). Điểm hút và điểm đẩy nhập lại tại $y = \tfrac12$ khi $h = \tfrac14$ rồi biến mất, và mọi nghiệm đạt tới $0$.
:::

Với $h = \tfrac14$, hai điểm cân bằng gặp nhau tại $\tfrac12$, nơi $f'(\tfrac12) = 0$; điểm đó nửa ổn định. Với $h > \tfrac14$ không có điểm cân bằng nào, $f < 0$ ở mọi nơi, và mọi quần thể đều diệt vong. Lượng đánh bắt lớn nhất mà quần thể có thể chịu được mãi mãi là $h = \tfrac14$, giá trị lớn nhất của $y(1 - y)$; theo đơn vị của phương trình logistic $y' = ry(1 - y/K)$, nó là $rK/4$, [sản lượng bền vững tối đa]{.idx}. Một nghề cá vận hành ở tốc độ đó nằm ở ranh giới: chỉ cần mất một ít cá là quần thể xuống dưới điểm nửa ổn định, và nó sụp đổ. Sự thay đổi tại $h = \frac14$ là chủ đề của mục tiếp theo.

::: check chk:foe-phase-line
1. Vẽ đường pha của $y' = \sin y$ và phân loại các điểm cân bằng của nó.
2. Với $y' = y^2(1 - y)$, tiêu chuẩn đạo hàm không áp dụng được tại điểm cân bằng nào, và điểm đó thuộc loại gì?
3. Trong @eq:foe-harvest với $h = 0.16$ và $y(0) = 0.1$, quần thể có tồn tại được không?
:::
