---
title: "Hai chiều"
source: content/N9-partial-differential-equations/06-wave-equation/06-pwv-poisson.md
source_hash: "ba642576"
translator: agent
reviewed_by: ""
---

## Phương pháp hạ chiều

Một hàm trên $\mathbb{R}^2$ cũng là một hàm trên $\mathbb{R}^3$ không phụ thuộc vào biến thứ ba. Điều đó cũng đúng với các nghiệm của phương trình sóng. Hadamard gọi việc chuyển từ một công thức trong $n + 1$ chiều sang một công thức trong $n$ chiều là **phương pháp hạ chiều** [@hadamard1923]. Ta áp dụng nó cho công thức Kirchhoff. Khi đó mặt cầu $\partial B(x, t)$ trong $\mathbb{R}^3$ nằm phía trên hình tròn $B(x, t)$ trong $\mathbb{R}^2$, như trong @fig:pwv-descent, và một tích phân trên mặt cầu trở thành một tích phân trên hình tròn.

::: theorem thm:pwv-poisson (Công thức Poisson trong hai chiều) {lean="none: needs Kirchhoff's formula and the method of descent, which Mathlib does not have"}
Cho $g \in C^3(\mathbb{R}^2)$ và $h \in C^2(\mathbb{R}^2)$. Có đúng một hàm $u$ lớp $C^2$ trên $\mathbb{R}^2 \times [0, \infty)$ với $u_{tt} = \Delta u$, $u(x, 0) = g(x)$ và $u_t(x, 0) = h(x)$. Khi $t > 0$, hàm đó là
$$ u(x, t) = \frac{1}{2\pi} \frac{\partial}{\partial t} \int_{B(x, t)} \frac{g(y)}{\sqrt{t^2 - |y - x|^2}} \, dy + \frac{1}{2\pi} \int_{B(x, t)} \frac{h(y)}{\sqrt{t^2 - |y - x|^2}} \, dy . $$ {#eq:pwv-poisson}
Một dạng khác, không có đạo hàm theo $t$, là
$$ u(x, t) = \frac{1}{2\pi t} \int_{B(x, t)} \frac{g(y) + \nabla g(y) \cdot (y - x) + t \, h(y)}{\sqrt{t^2 - |y - x|^2}} \, dy . $$ {#eq:pwv-poisson-disc}
:::

Đây là **công thức Poisson cho phương trình sóng**.

::: proof
*Sự tồn tại.* Với $w$ trên $\mathbb{R}^2$, đặt $\bar w(x_1, x_2, x_3) = w(x_1, x_2)$. Khi đó $\bar g \in C^3(\mathbb{R}^3)$ và $\bar h \in C^2(\mathbb{R}^3)$. Cho $\bar u$ là nghiệm của @thm:pwv-kirchhoff ứng với các dữ kiện này. Dữ kiện không thay đổi qua một phép tịnh tiến theo $x_3$, nên theo @eq:pwv-kirchhoff, $\bar u$ cũng không phụ thuộc vào $x_3$. Do đó $u(x_1, x_2, t) = \bar u(x_1, x_2, 0, t)$ thuộc lớp $C^2$, có đúng dữ kiện, và $u_{tt} = \bar u_{tt} = \Delta \bar u = u_{x_1x_1} + u_{x_2x_2}$.

*Tính duy nhất.* Nếu $u$ là một nghiệm lớp $C^2$ thì $\bar u$ là một nghiệm lớp $C^2$ trên $\mathbb{R}^3 \times [0, \infty)$ với dữ kiện $\bar g$ và $\bar h$. Chỉ có một nghiệm như vậy.

*Công thức.* Cho $x \in \mathbb{R}^2$, $w \in C(\mathbb{R}^2)$ và $\gamma(y) = \sqrt{t^2 - |y - x|^2}$ với $y \in B(x, t)$. Mặt cầu $\partial B\big( (x, 0), t \big)$ trong $\mathbb{R}^3$ gồm hai đồ thị $y_3 = \pm\gamma(y)$ và một đường tròn, có diện tích $0$. Gradient của $\gamma$ là $-\frac{y - x}{\gamma}$, nên phần tử diện tích của đồ thị là
$$ \sqrt{1 + |\nabla \gamma|^2} \, dy = \sqrt{1 + \frac{|y - x|^2}{\gamma^2}} \, dy = \frac{t}{\gamma(y)} \, dy . $$
Hàm $\bar w$ có cùng giá trị trên cả hai đồ thị. Vì vậy
$$ t \, M_{\bar w}\big( (x, 0), t \big) = \frac{t}{4\pi t^2} \cdot 2 \int_{B(x, t)} w(y) \, \frac{t}{\gamma(y)} \, dy = \frac{1}{2\pi} \int_{B(x, t)} \frac{w(y)}{\sqrt{t^2 - |y - x|^2}} \, dy . $$ {#eq:pwv-disc-mean}
Với $w = g$ và $w = h$ trong @eq:pwv-kirchhoff, đây chính là @eq:pwv-poisson. Để có dạng kia, áp dụng cùng các bước cho @eq:pwv-kirchhoff-surface. Trên mặt cầu, hàm $\nabla \bar g(y) \cdot (y - x)$ không chứa $y_3$, vì $\partial \bar g / \partial y_3 = 0$.
:::

::: figure fig:pwv-descent {fig=n9-pwv-descent width=0.75}
Hình tròn $B(x, t)$ trong mặt phẳng và nửa trên của mặt cầu phía trên nó. Mảnh nhỏ của mặt cầu phía trên $dy$ có diện tích $\frac{t}{\gamma} \, dy$, trong đó $\gamma = \sqrt{t^2 - |y - x|^2}$ là độ cao của mảnh đó. Trọng số lớn khi ở gần mép hình tròn.
:::

## Nguyên lý Huygens

Hai công thức khác nhau ở một điểm. Trong $\mathbb{R}^3$, tích phân lấy trên một mặt cầu, còn trong $\mathbb{R}^2$, tích phân lấy trên cả hình tròn. **Nguyên lý Huygens** là khẳng định rằng $u(x, t)$ chỉ phụ thuộc vào các giá trị của $g$, $\nabla g$ và $h$ tại những điểm cách $x$ đúng một khoảng $ct$.

::: proposition prop:pwv-huygens (Nguyên lý Huygens và tốc độ hữu hạn) {lean="none: needs Kirchhoff's and Poisson's formulas for the wave equation, which Mathlib does not have"}
Cho $c = 1$, và cho $u$ là nghiệm lớp $C^2$ ứng với dữ kiện $g$ lớp $C^3$ và $h$ lớp $C^2$.

1. Trong $\mathbb{R}^3$, cho $t > 0$. Nếu $g$ và $h$ bằng $0$ trên một tập mở chứa mặt cầu $\partial B(x, t)$ thì $u(x, t) = 0$. Đặc biệt, nếu $g$ và $h$ bằng $0$ bên ngoài $B(0, a)$ thì $u(x, t) = 0$ khi $t \ge |x| + a$ và khi $0 \le t \le |x| - a$.
2. Trong $\mathbb{R}^2$, cho $g = 0$, và cho $h \ge 0$ bằng $0$ bên ngoài $B(0, a)$ nhưng không triệt tiêu khắp nơi. Đặt $I = \int_{\mathbb{R}^2} h \, dy$. Khi đó với mọi $x$ và mọi $t > |x| + a$
$$ 0 < \frac{I}{2\pi t} \le u(x, t) \le \frac{I}{2\pi \sqrt{t^2 - (|x| + a)^2}} . $$ {#eq:pwv-tail}
Vậy nguyên lý Huygens đúng trong $\mathbb{R}^3$ và sai trong $\mathbb{R}^2$.
3. Trong cả hai số chiều, cho $t > 0$. Nếu $g$ và $h$ bằng $0$ trong $B(x, t)$ thì $u(x, t) = 0$. Vậy không tín hiệu nào nhanh hơn $1$.
:::

::: proof
*Phần 1.* Trên mặt cầu, $g$, $\nabla g$ và $h$ bằng $0$, và @eq:pwv-kirchhoff-surface cho $u(x, t) = 0$. Với khẳng định thứ hai, cho $y \in \partial B(x, t)$. Nếu $t > |x| + a$ thì $|y| \ge t - |x| > a$. Nếu $0 < t < |x| - a$ thì $|y| \ge |x| - t > a$. Trong cả hai trường hợp, mặt cầu nằm trong tập mở $|y| > a$. Các dấu bằng suy ra từ tính liên tục của $u$.

*Phần 2.* Khi $t > |x| + a$, hình tròn $B(x, t)$ chứa $B(0, a)$. Với $|y| < a$ ta có $0 \le |y - x| \le |x| + a$, nên trọng số $\frac{1}{\sqrt{t^2 - |y - x|^2}}$ nằm giữa $\frac1t$ và $\frac{1}{\sqrt{t^2 - (|x| + a)^2}}$. Nhân với $h \ge 0$ rồi lấy tích phân. Ta có $I > 0$, vì $h$ liên tục, $\ge 0$ và không đồng nhất bằng $0$. Đường tròn $\partial B(x, t)$ không đi qua điểm nào có $h \ne 0$, nhưng $u(x, t) \ne 0$.

*Phần 3.* Do tính liên tục, $g$, $\nabla g$ và $h$ bằng $0$ trên hình cầu đóng. Vậy các tích phân trong @eq:pwv-kirchhoff-surface và @eq:pwv-poisson-disc bằng $0$.
:::

::: example ex:pwv-flat-sound (Cùng âm thanh đó trong mặt phẳng)
Cho $g = 0$, và cho $h = 1$ trên hình tròn đơn vị và $h = 0$ ở những chỗ khác. Như trong @ex:pwv-sound, @eq:pwv-poisson là giới hạn của các nghiệm ứng với các hàm trơn $h_k$. Ở khoảng cách $5$, không nghe thấy gì cho đến thời điểm $4$. Sau đó
$$ u(x, t) = \frac{1}{2\pi} \int_{B(0, 1) \cap B(x, t)} \frac{dy}{\sqrt{t^2 - |y - x|^2}} , \qquad |x| = 5 . $$
Tính tích phân bằng số cho $u = 0.1736$ tại $t = 5$, $0.1828$ tại $t = 6$, $0.0580$ tại $t = 10$ và $0.0258$ tại $t = 20$. Tích phân $I$ bằng $\pi$, nên với $t$ lớn, giá trị xấp xỉ $\frac{1}{2t}$. Nó không bao giờ trở lại bằng $0$. @fig:pwv-sound so sánh hai âm thanh.
:::

::: figure fig:pwv-sound {fig=n9-pwv-sound width=0.85}
Các nghiệm tại khoảng cách $5$ từ tâm với $g = 0$ và $h = 1$ trên hình cầu đơn vị của $\mathbb{R}^3$ (@ex:pwv-sound) và trên hình tròn đơn vị của $\mathbb{R}^2$ (@ex:pwv-flat-sound). Trong $\mathbb{R}^3$, nghiệm bằng $0$ khi $t \le 4$ và khi $t \ge 6$.
:::

Có một hình ảnh đằng sau cái đuôi này. Hình tròn trong $\mathbb{R}^2$ ứng với một hình trụ vô hạn trong $\mathbb{R}^3$. Âm thanh từ những phần ở xa của hình trụ đến muộn hơn, và luôn có một phần mà âm thanh từ đó đang đến vào lúc này.

Trên đường thẳng, công thức d'Alembert chứa tích phân của $h$ trên cả khoảng. Vậy nguyên lý cũng sai khi $n = 1$, nhưng nó đúng với các nghiệm có $h = 0$. Với $n \ge 3$ lẻ, nguyên lý đúng, và với $n$ chẵn, nó sai [@evans2010, Section 2.4.1]. @exr:pwv-five xét trường hợp $n = 5$. Với tốc độ $c$, hãy thay $t$ bằng $ct$ và $h$ bằng $\frac hc$ trong mọi công thức, như trong @eq:pwv-scale.

::: check chk:pwv-poisson
1. Dùng @eq:pwv-poisson với $g = 0$, $h = 1$, và kiểm tra rằng $u = t$.
2. Dữ kiện trong $\mathbb{R}^3$ bằng $0$ bên ngoài hình cầu $B(0, 2)$. Trong những khoảng thời gian nào có thể có $u(x, t) \ne 0$ tại một điểm với $|x| = 7$?
3. Một màng phẳng lớn bị gõ một lần gần tâm của nó. Vận tốc của màng ở đó là $h \ge 0$. Sau một thời gian, tâm có trở về trạng thái nghỉ không? @prop:pwv-huygens nói gì?
:::
