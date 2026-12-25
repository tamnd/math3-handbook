---
title: "Dự đoán trạng thái cơ bản"
source: content/N12-spectral-theory/09-min-max/01-mmax-opening.md
source_hash: "d21235da"
translator: agent
reviewed_by: ""
---

Cho $A = -\frac{d^2}{dx^2} + x^4$ trên $L^2(\mathbb{R})$, tức là toán tử của @thm:essp-confining với $V = x^4$. Dạng của nó là $q(u) = \lVert u' \rVert^2 + \lVert x^2 u \rVert^2$ trên $Q(A) = \{ u \in H^1(\mathbb{R}) : x^2 u \in L^2 \}$, và phổ của nó là một dãy trị riêng. Theo phần 1 của @thm:qfrm-representation, trị riêng nhỏ nhất là
$$ \mu_1 = \inf \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in Q(A) , \ u \ne 0 \Big\} . $$
Vậy mọi hàm thử $u \ne 0$ trong $Q(A)$ cho cận trên $\mu_1 \le q(u) / \lVert u \rVert^2$, trong đó vế phải gọi là thương Rayleigh của $u$.

::: example ex:mmax-gaussian (Hàm thử Gauss)
*Dao động tử bậc bốn.* Cho $u_a(x) = e^{-a x^2/2}$ với $a > 0$. Tích phân từng phần cho $\int x^{2j + 2} e^{-a x^2} \, dx = \frac{2j + 1}{2a} \int x^{2j} e^{-a x^2} \, dx$, nên $\lVert x u_a \rVert^2 = \frac{1}{2a} \lVert u_a \rVert^2$ và $\lVert x^2 u_a \rVert^2 = \frac{3}{4a^2} \lVert u_a \rVert^2$. Vì $u_a' = -a x u_a$ nên
$$ E(a) = \frac{q(u_a)}{\lVert u_a \rVert^2} = \frac{a}{2} + \frac{3}{4a^2} . $$
$E'(a) = \frac12 - \frac{3}{2a^3}$ bằng $0$ tại $a = 3^{1/3}$, ở đó $E = \frac34 \cdot 3^{1/3} \approx 1.0817$. Giá trị đúng $\mu_1 = 1.0603620905$ của @sec:krel-computing thấp hơn $2$ phần trăm.

*Hiđrô.* Cho $H = -\Delta - 1/|x|$ trên $H^2(\mathbb{R}^3)$ (@ex:essp-hydrogen) và $u_a(x) = e^{-a |x|^2/2}$. Dùng tọa độ cực (@thm:cvar-polar), ta có $\lVert u_a \rVert^2 = (\pi/a)^{3/2}$, $\lVert \nabla u_a \rVert^2 = a^2 \lVert |x| u_a \rVert^2 = \frac{3a}{2} \lVert u_a \rVert^2$ và $\int |u_a|^2 / |x| \, dx = 4\pi \int_0^\infty r e^{-a r^2} \, dr = 2\pi / a$. Vậy
$$ \frac{\langle u_a, H u_a \rangle}{\lVert u_a \rVert^2} = \frac{3a}{2} - 2 \sqrt{\frac{a}{\pi}} , $$
biểu thức này nhỏ nhất tại $a = \frac{4}{9\pi}$, với giá trị $-\frac{2}{3\pi} \approx -0.2122$. Theo @eq:qfrm-bottom, $\inf \sigma(H) \le -0.2122$. Vì $\sigma_{ess}(H) = [0, \infty)$ nên đáy của phổ là một trị riêng. Nó bằng $-\frac14$, với hàm riêng $e^{-|x|/2}$ (Chương 10). Hàm Gauss có hình dạng sai tại $0$ và tại vô cực, nên nó lệch khỏi giá trị này $15$ phần trăm (@fig:mmax-opening).
:::

Còn lại ba câu hỏi. Có một quy tắc tương tự cho các trị riêng cao hơn hay không, khi chưa biết các hàm riêng ở dưới? Làm thế nào để có các cận dưới? Và khi phổ cốt yếu bắt đầu tại $0$, như với hiđrô, có bao nhiêu trị riêng nằm dưới nó? Nguyên lý min-max trả lời câu hỏi thứ nhất, bất đẳng thức Temple trả lời câu hỏi thứ hai, và bổ đề Glazman biến câu hỏi thứ ba thành việc tìm các hàm thử.

::: check chk:mmax-opening
1. Chứng minh rằng hàm thử lẻ $x e^{-ax^2/2}$ có thương Rayleigh $\frac{3a}{2} + \frac{15}{4a^2}$ đối với $-\frac{d^2}{dx^2} + x^4$, và tìm giá trị nhỏ nhất của nó.
2. Một hàm thử chỉ chặn được $\mu_1$. Không gian con có số chiều $2$ nào sẽ cho $\mu_2 \le 3.85$, và vì sao?
:::
