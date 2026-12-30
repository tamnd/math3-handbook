---
title: "Cuối cùng, mặt phẳng Moulton"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/04-plax-moulton.md
source_hash: "52a82275"
translator: agent
reviewed_by: ""
---

G2 đã mô tả mặt phẳng Moulton và cho thấy một hình Desargues không khép kín trong đó. G2 chưa chứng minh rằng mặt phẳng này thỏa các tiên đề. Bây giờ ta làm điều này. Các điểm là các điểm của $\mathbb{R}^2$. Các đường thẳng là các đường thẳng đứng, các đường thẳng thông thường có hệ số góc $m \ge 0$, và với mỗi $m < 0$ và mỗi $a$, đường gãy
$$ y = m (x - a) \ \text{ với } y \ge 0, \qquad y = \tfrac{m}{2} (x - a) \ \text{ với } y \le 0 . $$ {#eq:plax-bent}
Ta gọi $m$ là hệ số góc của đường gãy. Nó là hệ số góc của nửa trên. Hai nửa gặp nhau tại điểm $(a, 0)$ của trục $x$.

Hai điểm ở cùng một phía của trục $x$ có một đường thẳng đi qua chúng như trong mặt phẳng thông thường. Trường hợp còn lại là một điểm ở phía trên trục và một điểm ở phía dưới, với điểm trên nằm bên trái. Đường thẳng phải gãy ở đâu đó giữa chúng, và ta không biết ở đâu. Một ánh xạ giải quyết mọi trường hợp cùng lúc.

::: theorem thm:plax-moulton (Mặt phẳng Moulton là một mặt phẳng) {lean="none: this library has not defined the plane of Moulton yet"}
1. Các điểm và các đường thẳng của mặt phẳng Moulton tạo thành một mặt phẳng afin.
2. Mặt phẳng mở rộng của nó là một mặt phẳng xạ ảnh. Trong mặt phẳng xạ ảnh này, định lý Desargues sai.
:::

::: proof
Kế hoạch: một ánh xạ $\varphi$ của $\mathbb{R}^2$ kéo giãn nửa mặt phẳng dưới theo hệ số $2$. Nó biến các đường gãy thành các đường thẳng thông thường. Vậy có thể xử lý các đường gãy như các đường thẳng thông thường.

Cho $\psi(y) = y$ với $y \ge 0$ và $\psi(y) = 2y$ với $y \le 0$. Đây là một song ánh tăng nghiêm ngặt của $\mathbb{R}$. Cho $\varphi(x, y) = (x, \psi(y))$. Một điểm $(x, y)$ nằm trên đường gãy @eq:plax-bent khi và chỉ khi $\psi(y) = m(x - a)$. Vậy $\varphi$ biến các đường gãy thành các đường thẳng thông thường có hệ số góc âm, với cùng $m$ và $a$, và nó là một song ánh giữa hai tập đường thẳng này.

*Hai điểm.* Cho $P = (x_1, y_1)$ và $Q = (x_2, y_2)$ là hai điểm khác nhau với $x_1 \le x_2$. Nếu $x_1 = x_2$, thì đường thẳng đứng là đường thẳng duy nhất qua cả hai, vì mỗi đường thẳng khác là đồ thị của một hàm số. Cho $x_1 < x_2$. Các đường thẳng có hệ số góc $m \ge 0$ là đồ thị của các hàm không giảm, và các đường gãy là đồ thị của các hàm giảm nghiêm ngặt. Nếu $y_1 \le y_2$, thì không đường gãy nào chứa cả hai điểm, và có đúng một đường thẳng thông thường với hệ số góc $m \ge 0$ chứa chúng. Nếu $y_1 > y_2$, thì chỉ có đường gãy mới có thể chứa cả hai điểm. Ta có $\psi(y_1) > \psi(y_2)$, nên có đúng một đường thẳng thông thường qua $\varphi(P)$ và $\varphi(Q)$, và hệ số góc của nó âm. Vậy có đúng một đường gãy chứa $P$ và $Q$.

*Các điểm trên đường thẳng.* Mỗi đường thẳng có hai điểm. Các điểm $(0, 0)$, $(1, 0)$ và $(0, 1)$ không cùng nằm trên một đường thẳng, vì đường thẳng qua hai điểm đầu là $y = 0$.

*Các đường thẳng song song.* Ta gán cho các đường thẳng đứng hệ số góc $\infty$. Qua một điểm cho trước có đúng một đường thẳng với mỗi hệ số góc. Với hệ số góc $m < 0$, ta thấy điều này nhờ $\varphi$. Ta chỉ ra rằng hai đường thẳng khác nhau có một điểm chung khi và chỉ khi hệ số góc của chúng khác nhau. Khi đó, với một điểm $P$ không nằm trên một đường thẳng $L$, đường thẳng qua $P$ có hệ số góc của $L$ là đường thẳng duy nhất qua $P$ không cắt $L$, và đây là tiên đề song song.

Hai đường thẳng khác nhau có cùng hệ số góc không cắt nhau. Với $m < 0$, điều này suy ra nhờ $\varphi$. Hai đường thẳng có hệ số góc khác nhau trong $[0, \infty)$ cắt nhau, và hai đường gãy có hệ số góc khác nhau cũng vậy, lại nhờ $\varphi$. Một đường thẳng đứng cắt mỗi đường thẳng không đứng, vì mỗi đường thẳng như vậy là đồ thị của một hàm số trên $\mathbb{R}$. Còn lại trường hợp một đường thẳng $y = f(x)$ có hệ số góc $m \ge 0$ và một đường gãy $y = g(x)$. Hàm $f - g$ liên tục và tăng nghiêm ngặt, nó tiến tới $-\infty$ khi $x \to -\infty$ và tới $\infty$ khi $x \to \infty$. Vậy nó có một nghiệm, và hai đường thẳng cắt nhau.

*Phần 2.* Mặt phẳng mở rộng là một mặt phẳng xạ ảnh theo @thm:rpp-affine-completion. @exr:plax-moulton-desargues cho hai tam giác phối cảnh từ một điểm. Lời giải của nó chỉ ra bằng các con số chính xác rằng ba điểm chung của các cạnh không cùng nằm trên một đường thẳng. Vậy định lý Desargues sai trong mặt phẳng này, như @thm:rpp-moulton phát biểu.
:::

Chứng minh này còn cho một công thức. Cho $x_1 < x_2$ và $y_1 > 0 > y_2$. Các điều kiện $y_1 = m(x_1 - a)$ và $2 y_2 = m(x_2 - a)$ cho
$$ a = \frac{y_1 x_2 - 2 y_2 x_1}{y_1 - 2 y_2} . $$ {#eq:plax-bend}
Đây là một trung bình có trọng số của $x_2$ và $x_1$ với các trọng số dương $y_1$ và $-2 y_2$. Vậy điểm gãy nằm giữa hai điểm, đúng như phải thế.

::: example ex:plax-moulton-lines (Ba đường gãy)
Các điểm $(-1, 0)$ và $(1, -1)$: điểm thứ nhất nằm trên trục, nên $a = -1$. Từ $-2 = m(1 + 1)$, ta được $m = -1$. Đường thẳng là $y = -(x + 1)$ với $y \ge 0$ và $y = -\frac12 (x + 1)$ với $y \le 0$.

Các điểm $(0, 2)$ và $(3, -1)$: @eq:plax-bend cho $a = \frac{2 \cdot 3 + 2 \cdot 0}{2 + 2} = \frac32$. Từ $2 = m(0 - \frac32)$, ta được $m = -\frac43$. Đường thẳng là $y = -\frac43 (x - \frac32)$ ở phía trên trục và $y = -\frac23 (x - \frac32)$ ở phía dưới. Tại $x = 3$, công thức này cho $-\frac23 \cdot \frac32 = -1$. Đường thẳng thông thường qua hai điểm cắt trục tại $x = 2$.

Các điểm $(0, 2)$ và $(2, 1)$ đều ở phía trên trục. Chúng nằm trên đường thẳng thông thường $y = 2 - \frac{x}{2}$ với $m = -\frac12$ và $a = 4$. Phía dưới trục, đường thẳng đi tiếp với hệ số góc $-\frac14$. @fig:plax-moulton cho thấy ba đường thẳng này.
:::

::: figure fig:plax-moulton {fig=g25-plax-moulton width=0.8}
Ba đường thẳng của mặt phẳng Moulton, mỗi đường đi qua hai điểm được đánh dấu. Phía dưới trục $x$, mỗi đường chỉ còn một nửa hệ số góc của nó. Hai chấm trắng là các điểm gãy, và đường thẳng thứ nhất gãy tại điểm được đánh dấu $(-1, 0)$ của nó. Đường nét đứt là đường thẳng thông thường qua $(0, 2)$ và $(3, -1)$, và nó cắt trục tại một điểm khác. Đường màu xám có hệ số góc dương và không gãy.
:::

Mỗi bước của chứng minh dùng thứ tự của $\mathbb{R}$: các hàm tăng, và một nghiệm của một hàm liên tục. Hơn nữa, mặt phẳng này không đến từ trường nào, vì định lý Desargues đúng trong $\mathbf{P}^2(F)$ với mỗi trường $F$ (@thm:rpp-desargues). Mặt phẳng này cho thấy định lý Desargues không suy ra được từ các tiên đề P1, P2 và P3. Thật ra còn có điều mạnh hơn nhiều. Trong mặt phẳng Moulton, một số hình Desargues khép kín và một số thì không. Mục tiếp theo dựng một mặt phẳng trong đó không hình nào khép kín.

::: check chk:plax-moulton
1. Tìm đường thẳng của mặt phẳng Moulton qua $(-1, 1)$ và $(1, -1)$.
2. Tìm đường thẳng qua $(0, 0)$ song song với đường thẳng qua $(0, 2)$ và $(3, -1)$.
3. Thay hệ số $\frac12$ trong @eq:plax-bent bằng $0$, để mỗi đường thẳng có hệ số góc âm nằm ngang ở phía dưới trục. Tiên đề nào sai?
:::
