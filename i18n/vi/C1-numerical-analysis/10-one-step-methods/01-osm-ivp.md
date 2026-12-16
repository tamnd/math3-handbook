---
title: Bài toán giá trị ban đầu
source: content/C1-numerical-analysis/10-one-step-methods/01-osm-ivp.md
source_hash: "bcd56467"
translator: agent
reviewed_by: ""
---

N1 đã nghiên cứu [[initial-value-problem|bài toán giá trị ban đầu]] @eq:ode-ivp cho một hàm ẩn. Phần lớn các bài toán thực tế có nhiều ẩn: vị trí và vận tốc của các vật, kích thước của các quần thể, nồng độ trong một phản ứng. Vì vậy trong chương này ẩn là một hàm $y : [t_0, T] \to \mathbb{R}^{n}$, và bài toán là
$$ y'(t) = f(t, y(t)), \qquad y(t_0) = y_0 , $$ {#eq:osm-ivp}
với $f : [t_0, T] \times \mathbb{R}^{n} \to \mathbb{R}^{n}$ và $y_0 \in \mathbb{R}^{n}$. Ta viết biến là $t$, chỉ thời gian, ở chỗ N1 viết $x$.

## Sự tồn tại và sự tăng của hiệu

Cố định một [[norm|chuẩn]] $\lvert \cdot \rvert$ trên $\mathbb{R}^{n}$. Các chương trình dùng chuẩn max. Hàm $f$ thỏa một [[lipschitz-condition|điều kiện Lipschitz]] theo $y$ với hằng số $L$ nếu
$$ \lvert f(t, y) - f(t, z) \rvert \le L \, \lvert y - z \rvert \quad \text{với mọi } t \in [t_0, T] \text{ và } y, z \in \mathbb{R}^{n} . $$ {#eq:osm-lipschitz}
Nếu $f$ có các đạo hàm riêng liên tục theo $y$, và [[jacobian-matrix|ma trận Jacobi]] $\partial f / \partial y$ có chuẩn toán tử không vượt quá $L$ trên một tập lồi, thì @eq:osm-lipschitz đúng trên tập đó. Đây là bất đẳng thức giá trị trung bình của N2.

Các chứng minh của định lý Picard và Lindelöf (@thm:picard-lindelof) và của bất đẳng thức Grönwall (@thm:gronwall) chỉ dùng giá trị tuyệt đối qua bất đẳng thức tam giác, dưới dạng $\lvert \int g \rvert \le \int \lvert g \rvert$. Bất đẳng thức này đúng cho một hàm vectơ $g$ và mọi chuẩn: nó đúng cho các tổng Riemann theo bất đẳng thức tam giác, nên đúng cho tích phân. Vì vậy cả hai kết quả đúng trong $\mathbb{R}^{n}$ nguyên văn. Nếu $f$ liên tục và thỏa @eq:osm-lipschitz, thì @eq:osm-ivp có đúng một nghiệm trên $[t_0, T]$, và hai nghiệm $y$ và $z$ thỏa
$$ \lvert y(t) - z(t) \rvert \le e^{L (t - t_0)} \, \lvert y(t_0) - z(t_0) \rvert . $$ {#eq:osm-growth}
Một sai khác ở giá trị ban đầu có thể tăng theo thừa số $e^{L(t - t_0)}$, và sai số của một phương pháp số tăng theo cùng cách đó. Nếu điều kiện Lipschitz chỉ đúng trên một tập bị chặn, nghiệm tồn tại cho đến khi nó rời khỏi tập đó; các ví dụ của ta nằm trong các tập bị chặn.

## Phương trình cấp cao

Một phương trình cấp $m$ cho một ẩn $u$,
$$ u^{(m)} = g(t, u, u', \dots, u^{(m - 1)}) , $$
trở thành một hệ cấp một trong $\mathbb{R}^{m}$ với các ẩn $y_1 = u$, $y_2 = u'$, ..., $y_m = u^{(m - 1)}$:
$$ y_1' = y_2, \quad \dots, \quad y_{m - 1}' = y_m, \quad y_m' = g(t, y_1, \dots, y_m) . $$
Các giá trị ban đầu là $u(t_0), u'(t_0), \dots, u^{(m - 1)}(t_0)$. Theo cùng cách đó, một hệ phương trình cấp hai cho $d$ ẩn trở thành một hệ cấp một trong $\mathbb{R}^{2d}$. Vì vậy mọi phương pháp trong chương này được viết cho @eq:osm-ivp, và nó áp dụng cho tất cả các bài toán này.

Một hệ không ôtônôm cũng có thể được đưa về dạng [ôtônôm]{.idx}, nghĩa là vế phải không chứa $t$: thêm thành phần $y_{n + 1} = t$ với $y_{n + 1}' = 1$. Ta dùng điều này trong @sec:osm-runge-kutta.

## Các bài toán thử

Chương này dùng đi dùng lại một vài bài toán.

- *Suy giảm và tăng trưởng.* Phương trình vô hướng $y' = \lambda y$ có nghiệm $e^{\lambda t} y_0$. Trên phương trình này, mọi phương pháp của chương rút về $y_{n + 1} = R(h\lambda) \, y_n$ với một hàm $R$, và hàm này cho biết nhiều điều về phương pháp. Với $\lambda = 1$, đây là bài toán của @fig:osm-opening.
- *Con lắc.* Góc $u$ của một con lắc thỏa $u'' = -\sin u$ trong các đơn vị thích hợp. Dưới dạng hệ, $y_1' = y_2$, $y_2' = -\sin y_1$. Năng lượng $E = \frac{1}{2} y_2^{2} - \cos y_1$ không đổi dọc theo các nghiệm, vì $E' = y_2 y_2' + \sin y_1 \, y_1' = 0$.
- *Thú săn mồi và con mồi.* Các phương trình Lotka-Volterra $u' = u (2 - v)$, $v' = v (u - 1)$ mô tả số lượng $u$ con mồi và $v$ thú săn mồi. Các nghiệm của chúng là các đường cong đóng, và một phương pháp nên giữ chúng đóng.
- *Bài toán Kepler.* Một hành tinh tại $q \in \mathbb{R}^{2}$ quay quanh một mặt trời cố định thỏa $q'' = -q / \lvert q \rvert_2^{3}$. Đây là một hệ trong $\mathbb{R}^{4}$, với năng lượng $\frac{1}{2} \lvert q' \rvert_2^{2} - 1 / \lvert q \rvert_2$ và mômen động lượng $q_1 q_2' - q_2 q_1'$ không đổi. Xuất phát từ $q = (1 - e, 0)$ và $q' = (0, \sqrt{(1 + e)/(1 - e)})$, quỹ đạo là một elip với tâm sai $e$ và chu kỳ $2\pi$.

Con lắc cho thấy sự khác biệt đầu tiên giữa các phương pháp. Mỗi nghiệm chuyển động trên một đường mức đóng của $E$. @fig:osm-pendulum cho thấy phương pháp Euler và phương pháp Runge-Kutta cổ điển của @sec:osm-runge-kutta, cả hai với bước $0.1$. Nghiệm Runge-Kutta nằm trên đường cong của nó. Nghiệm Euler đi ra ngoài, năng lượng của nó tăng thêm $1.2$ sau 200 bước, và nó kết thúc trên một đường cong có biên độ dao động lớn hơn nhiều.

::: figure fig:osm-pendulum {fig=c1-osm-pendulum width=0.75}
Con lắc $y_1' = y_2$, $y_2' = -\sin y_1$ xuất phát từ $(1, 0)$ với $0 \le t \le 20$, với bước $h = 0.1$. Màu xám: các đường mức của năng lượng $E = \frac{1}{2} y_2^{2} - \cos y_1$. Màu nhấn: phương pháp Runge-Kutta cổ điển, năng lượng của nó thay đổi ít hơn $10^{-4}$. Màu đen: phương pháp Euler, nó xoắn ốc ra ngoài và thu thêm năng lượng $1.2$.
:::

Phương pháp Euler không sai ở đây. Sai số của nó tại một thời điểm cố định có cỡ $h$, như N1 đã chứng minh, và với bước nhỏ hơn, đường xoắn ốc chặt hơn. Nhưng sai số trên một khoảng thời gian dài thì lớn, và nó có một hướng: nó thêm năng lượng. @sec:osm-long-time trở lại vấn đề này.

::: check chk:osm-ivp
1. Viết $u''' + u u'' = 0$, $u(0) = 0$, $u'(0) = 0$, $u''(0) = 1$ thành một hệ cấp một cùng với giá trị ban đầu của nó.
2. Tìm một hằng số Lipschitz theo chuẩn max cho hệ của con lắc.
3. Hai nghiệm của một hệ với $L = 2$ khác nhau $10^{-8}$ tại $t = 0$. Hiệu của chúng tại $t = 5$ có thể lớn đến đâu?
:::
