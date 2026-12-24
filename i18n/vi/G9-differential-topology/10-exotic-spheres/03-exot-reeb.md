---
title: "Một hàm có hai điểm tới hạn"
source: content/G9-differential-topology/10-exotic-spheres/03-exot-reeb.md
source_hash: "9f5c2567"
translator: agent
reviewed_by: ""
---

Đa tạp $M_{h,j}$ với $h + j = 1$ là một mặt cầu đồng luân có số chiều $7$. Vậy @thm:hcob-poincare nói rằng nó đồng phôi với $S^7$. Chứng minh đó cần toàn bộ sức mạnh của chương trước. Chứng minh của Milnor ngắn hơn và cho thấy nhiều hơn: ông viết ra một hàm.

## Hàm này

Trên $S^7 \subset \mathbb{H}^2$, một hàm Morse tốt là phần thực của một tọa độ, $(a, b) \mapsto \operatorname{Re}(b)$. Trong các tọa độ của @ex:exot-hopf, nó là $\operatorname{Re}(v)/\sqrt{1 + |u|^2}$. Ta dùng cùng một công thức trên mọi $M_{h,j}$ với $h + j = 1$:
$$ f(u, v) = \frac{\operatorname{Re}(v)}{\sqrt{1 + |u|^2}} . $$ {#eq:exot-function}
Công thức này có nghĩa trong bản đồ thứ nhất. Câu hỏi là $f$ có mở rộng được lên thớ trên $u' = 0$ hay không, và ở đó nó như thế nào. Trong các tọa độ $(u', v')$, ta khó thấy câu trả lời, vì $\operatorname{Re}(v)$ phụ thuộc vào $u'$, $v'$ và các lũy thừa của $u'$. Bước đúng là thay $u'$ bằng
$$ u'' = u'(v')^{-1} . $$ {#eq:exot-second-coordinate}
Ánh xạ $(u', v') \mapsto (u'', v')$ là một vi phôi của $\mathbb{H} \times S^3$, và ánh xạ ngược của nó là $(u'', v') \mapsto (u''v', v')$. Vậy $(u'', v')$ là các tọa độ trên nửa thứ hai.

::: theorem thm:exot-topological-sphere (Các phân thớ của Milnor là các mặt cầu tôpô) {lean="none: Mathlib không có định lý mặt cầu Reeb và không có các phân thớ trên mặt cầu 4 chiều"}
Cho $h + j = \pm 1$. Khi đó $M_{h,j}$ có một hàm Morse với đúng hai điểm tới hạn, và $M_{h,j}$ đồng phôi với $S^7$.
:::

::: proof
Theo @exr:exot-mirror-bundle, các đa tạp $M_{h,j}$ và $M_{-h,-j}$ vi phôi với nhau. Vậy ta có thể cho $h + j = 1$.

*Bản đồ thứ hai.* Cho $u \neq 0$. Theo @eq:exot-gluing, $v' = u^hvu^{1-h}/|u|$, nên $(v')^{-1} = |u|\, u^{h-1}v^{-1}u^{-h}$. Với $u' = u/|u|^2$, ta được
$$ u'' = \frac{u}{|u|^2} \cdot |u| \, u^{h-1}v^{-1}u^{-h} = \frac{u^h v^{-1} u^{-h}}{|u|} . $$ {#eq:exot-overlap}
Ở đây $h + j = 1$ là cần thiết: lũy thừa ở bên trái là $h$ và lũy thừa ở bên phải là $-h$, nên đây là một phép liên hợp. Phần thực không thay đổi qua một phép liên hợp, và $\operatorname{Re}(v^{-1}) = \operatorname{Re}(\bar{v}) = \operatorname{Re}(v)$. Vậy
$$ \operatorname{Re}(u'') = \frac{\operatorname{Re}(v)}{|u|} , \qquad |u''| = \frac{1}{|u|} , \qquad \frac{\operatorname{Re}(u'')}{\sqrt{1 + |u''|^2}} = \frac{\operatorname{Re}(v)}{\sqrt{|u|^2 + 1}} = f . $$ {#eq:exot-function-second}
Vế trái của phương trình cuối cùng trơn với mọi $(u'', v')$. Vậy $f$ là một hàm trơn trên $M_{h,j}$.

*Không có điểm tới hạn trong bản đồ thứ hai.* Cố định $v'$ và phần ảo của $u''$, và cho phần thực $t$ của $u''$ chạy. Với $c^2 = 1 + |\operatorname{Im} u''|^2$, ta có
$$ \frac{\partial}{\partial t} \, \frac{t}{\sqrt{c^2 + t^2}} = \frac{c^2}{(c^2 + t^2)^{3/2}} > 0 . $$ {#eq:exot-no-critical}
Vậy $df \neq 0$ tại mỗi điểm của bản đồ này.

*Các điểm tới hạn trong bản đồ thứ nhất.* Cố định $u$. Khi đó $f$ là một bội dương của $\operatorname{Re}(v)$ trên $S^3$. Các điểm tới hạn duy nhất của nó là $v = 1$ và $v = -1$. Với $v = \pm 1$ cố định, hàm $\pm (1 + |u|^2)^{-1/2}$ chỉ có điểm tới hạn $u = 0$. Vậy $df = 0$ đúng tại $(0, 1)$ và $(0, -1)$.

*Chúng không suy biến.* Ở gần $(0, 1)$, đặt $v = \sqrt{1 - |w|^2} + w$ với một quaternion thuần ảo nhỏ $w$. Khi đó $(u, w) \in \mathbb{R}^4 \times \mathbb{R}^3$ là các tọa độ, và
$$ f = \sqrt{\frac{1 - |w|^2}{1 + |u|^2}} = 1 - \tfrac12 |w|^2 - \tfrac12 |u|^2 + \text{các số hạng cấp ít nhất là } 4 . $$ {#eq:exot-hessian}
Vậy $(0, 1)$ không suy biến và có chỉ số $7$. Tương tự, $f = -1 + \frac12|w|^2 + \frac12|u|^2 + \dots$ ở gần $(0, -1)$, và chỉ số là $0$.

Bây giờ @thm:mrse-reeb nói rằng $M_{h,j}$ đồng phôi với $S^7$.
:::

@fig:exot-levels cho thấy hai công thức của $f$. Trong bản đồ thứ nhất, các mức khép lại quanh hai điểm tới hạn. Trong bản đồ thứ hai, $f$ không có điểm tới hạn, và nó bằng $0$ trên toàn bộ thớ $u'' = 0$.

::: figure fig:exot-levels {fig=g9-exot-levels width=1.0}
Các mức $0, \pm 0.2, \pm 0.4, \pm 0.6, \pm 0.8$ của $f$ trong cả hai bản đồ. (a) Trong bản đồ thứ nhất, $f$ chỉ phụ thuộc vào $|u|$ và $\operatorname{Re}(v)$. Hai điểm tới hạn nằm tại $u = 0$ và $v = \pm 1$. (b) Trong bản đồ thứ hai, $f$ chỉ phụ thuộc vào phần thực và vào chuẩn của phần ảo của $u''$, và nó tăng về bên phải ở mọi nơi.
:::

## Điều mà hàm này không thấy

Hãy nhìn lại @eq:exot-function. Các số $h$ và $j$ không xuất hiện trong đó, và chúng cũng không xuất hiện trong @eq:exot-function-second. Chúng ẩn trong phép dán hai bản đồ. Vậy với mọi $k$ lẻ, hàm $f$ có cùng các mức, cùng các điểm tới hạn và cùng các dạng Hesse.

::: example ex:exot-two-discs (Sự khác biệt nằm ở đâu)
Hãy cắt $M_{h,j}$ dọc theo mức $f = 0$. Theo @thm:mrse-regular-interval và bổ đề Morse, cả hai mảnh $f \leq 0$ và $f \geq 0$ đều vi phôi với $D^7$. Bản thân mức này là một mặt cầu 6 chiều. Vậy $M_{h,j}$ gồm hai đĩa chuẩn tắc và một vi phôi dán $\varphi_{h}$ của $S^6$. Với $h = 0$ và $h = 1$, ta được $S^7$. Với các giá trị khác của $h$, ánh xạ $\varphi_h$ chứa toàn bộ thông tin. Nếu $M_{h,j}$ là một mặt cầu lạ thì $\varphi_h$ không mở rộng được thành một vi phôi của $D^7$. Trong @prop:exot-twisted, ta chứng minh điều này và điều ngược lại.
:::

Vậy mọi $M_{h,j}$ với $h + j = 1$ đều đồng phôi với nhau. Điều còn thiếu là một con số thấy được $k$.

::: check chk:exot-reeb
1. Cho $h + j = 1$ và $u = 2$, $v = \mathbf{i}$. Hãy tính $u'$, $v'$, $u''$ và cả hai công thức của $f$.
2. Tại sao ta không thể dùng công thức @eq:exot-function khi $h + j = 2$? Điều gì hỏng trong bản đồ thứ hai?
3. Mức nào của $f$ chứa toàn bộ tập $\operatorname{Re}(v) = 0$ của bản đồ thứ nhất?
:::
