---
title: Các hệ phẳng có ảnh hưởng cùng một dấu
source: content/C23-mathematical-biology/02-competing-species/03-lvco-planar-monotone.md
source_hash: "e5407636"
translator: agent
reviewed_by: ""
---

Trong @thm:lvco-two-competitors, mọi nghiệm đều dần tới một điểm cân bằng, và không nghiệm nào quay vòng quanh một điểm cân bằng khác. Lý do là một dấu. Khi loài thứ nhất tăng, loài thứ hai tăng ít hơn, và điều ngược lại cũng đúng. Riêng dấu này có đủ để cấm các chu trình trong mặt phẳng không?

## Hệ cạnh tranh và hệ hợp tác

::: definition def:lvco-competitive-system (Hệ cạnh tranh và hệ hợp tác) {lean="none: một định nghĩa, không có mệnh đề nào để kiểm tra"}
Cho $W \subseteq \mathbb{R}^2$ là tập mở, và cho $\mathbf{F} = (f, g) \colon W \to \mathbb{R}^2$ thuộc lớp $C^1$. Hệ $x' = f(x, y)$, $y' = g(x, y)$ là một **hệ cạnh tranh** nếu
$$ \frac{\partial f}{\partial y} \le 0 \quad \text{và} \quad \frac{\partial g}{\partial x} \le 0 \qquad \text{tại mọi điểm của } W , $$
và là một **hệ hợp tác** nếu cả hai đạo hàm đều $\ge 0$ tại mọi điểm của $W$.
:::

Hai loài cạnh tranh @eq:lvco-competition tạo thành một hệ cạnh tranh trên góc phần tư mở. Hai loài giúp đỡ nhau, như một loài cây và loài thụ phấn cho nó, cho một hệ hợp tác. Một vật săn mồi và con mồi của nó không cho hệ nào trong hai hệ ấy, vì con mồi giúp vật săn mồi còn vật săn mồi gây hại cho con mồi.

::: theorem thm:lvco-planar-monotone (Các nghiệm đơn điệu từ một thời điểm trở đi) {lean="none: Mathlib có các nghiệm của phương trình vi phân, nhưng chưa có định lý so sánh cho các hệ tuyến tính có dấu"}
Cho hệ của @def:lvco-competitive-system là hệ cạnh tranh hay hệ hợp tác, và cho $(x(t), y(t))$ là một nghiệm trong $W$ tồn tại với mọi $t \ge 0$. Khi đó có một $T \ge 0$ sao cho $x$ đơn điệu trên $[T, \infty)$ và $y$ đơn điệu trên $[T, \infty)$.
:::

Chứng minh theo dõi vận tốc $\mathbf{v}(t) = (x'(t), y'(t))$. Dấu của hai tọa độ của nó cho biết $x$ và $y$ đi theo hướng nào. Gọi $Q_1, Q_2, Q_3, Q_4$ là bốn góc phần tư đóng của mặt phẳng của $\mathbf{v}$, đánh số ngược chiều kim đồng hồ bắt đầu từ $Q_1 = \{ v_1 \ge 0, v_2 \ge 0 \}$.

::: proof
Bước 1. Vận tốc là nghiệm của một hệ tuyến tính. Nghiệm thuộc lớp $C^2$, vì $\mathbf{F}$ thuộc lớp $C^1$, và theo quy tắc dây chuyền $\mathbf{v}' = J(t) \mathbf{v}$, trong đó $J(t) = D\mathbf{F}(x(t), y(t))$ liên tục theo $t$.

Bước 2. Trong trường hợp hợp tác, $Q_1$ và $Q_3$ nhốt vận tốc. Cho $J_{12}, J_{21} \ge 0$, cho $t_0 \ge 0$ với $\mathbf{v}(t_0) \in Q_1$, và cố định $t_1 > t_0$. Với $\varepsilon > 0$, gọi $\mathbf{u}$ là nghiệm của
$$ \mathbf{u}' = J(t) \mathbf{u} + \varepsilon (1, 1) , \qquad \mathbf{u}(t_0) = \mathbf{v}(t_0) + \varepsilon (1, 1) . $$
Cả hai tọa độ của $\mathbf{u}$ đều dương trên $[t_0, t_1]$. Nếu không, gọi $s$ là thời điểm đầu tiên mà tại đó một trong hai tọa độ, chẳng hạn $u_1$, bằng $0$. Khi đó $u_1 > 0$ trên $[t_0, s)$, nên $u_1'(s) \le 0$. Nhưng $u_2(s) \ge 0$, nên $u_1'(s) = J_{12}(s) u_2(s) + \varepsilon \ge \varepsilon > 0$, điều này sai. Lập luận tương tự đúng với $u_2$. Bây giờ $\mathbf{w} = \mathbf{u} - \mathbf{v}$ là nghiệm của $\mathbf{w}' = J \mathbf{w} + \varepsilon(1, 1)$ với $\lvert \mathbf{w}(t_0) \rvert = \sqrt2 \varepsilon$. Gọi $L$ là một cận của chuẩn của $J$ trên $[t_0, t_1]$. Theo bất đẳng thức Grönwall, $\lvert \mathbf{w}(t) \rvert \le \sqrt2 \varepsilon (1 + t_1 - t_0) e^{L(t_1 - t_0)}$ trên đoạn ấy. Cho $\varepsilon \to 0$: khi đó $\mathbf{v}(t) \in Q_1$ với $t \in [t_0, t_1]$, và $t_1$ được chọn tùy ý. Với $Q_3$, áp dụng điều này cho $-\mathbf{v}$, cũng là nghiệm của cùng hệ tuyến tính ấy.

Bước 3. Trong trường hợp cạnh tranh, $Q_2$ và $Q_4$ nhốt vận tốc. Cho $J_{12}, J_{21} \le 0$. Khi đó $\tilde{\mathbf{v}} = (v_1, -v_2)$ là nghiệm của $\tilde{\mathbf{v}}' = \tilde J \tilde{\mathbf{v}}$ với $\tilde J = \begin{pmatrix} J_{11} & -J_{12} \\ -J_{21} & J_{22} \end{pmatrix}$, có các phần tử ngoài đường chéo $\ge 0$. Ánh xạ $(v_1, v_2) \mapsto (v_1, -v_2)$ đổi chỗ $Q_1$ với $Q_4$ và $Q_2$ với $Q_3$, nên Bước 2 cho $\tilde{\mathbf{v}}$ chính là khẳng định cần chứng minh.

Bước 4. Kết thúc. Xét trường hợp hợp tác. Nếu $\mathbf{v}(t_0) \in Q_1 \cup Q_3$ với một $t_0$ nào đó, thì theo Bước 2 vận tốc ở lại trong góc phần tư ấy, và cả hai tọa độ đều đơn điệu trên $[t_0, \infty)$. Nếu không, $v_1 v_2 < 0$ với mọi $t \ge 0$. Vận tốc liên tục và không bao giờ gặp một trục, nên nó ở lại trong $Q_2$ mở hoặc trong $Q_4$ mở, và một lần nữa $x$ và $y$ đơn điệu. Trường hợp cạnh tranh cũng như vậy, với $Q_2 \cup Q_4$ thay cho $Q_1 \cup Q_3$.
:::

Trong một hệ cạnh tranh, vận tốc có thể đi từ $Q_1$ hay $Q_3$ vào $Q_2$ hay $Q_4$, nhưng không bao giờ đi ngược lại. Vậy, tóm lại, một trong hai đạo hàm $x'$ và $y'$ đổi dấu nhiều nhất một lần, còn đạo hàm kia không bao giờ đổi dấu (@fig:lvco-velocity).

::: corollary cor:lvco-planar-convergence (Sự hội tụ và không có chu trình) {lean="none: phụ thuộc vào định lý ở trên, định lý này chưa có trong Mathlib"}
Cho hệ của @def:lvco-competitive-system là hệ cạnh tranh hay hệ hợp tác.

1. Cho một nghiệm tồn tại với mọi $t \ge 0$, và cho nó bị chặn. Khi đó nó có một giới hạn $\mathbf{p}$ khi $t \to \infty$. Nếu $\mathbf{F}$ mở rộng được thành một hàm liên tục trên $W \cup \{\mathbf{p}\}$, thì $\mathbf{F}(\mathbf{p}) = \mathbf{0}$.
2. Hệ không có quỹ đạo tuần hoàn nào trong $W$ ngoài các điểm cân bằng.
:::

::: proof
1. Theo @thm:lvco-planar-monotone, mỗi tọa độ đơn điệu và bị chặn trên một khoảng $[T, \infty)$ nào đó, nên nó có giới hạn. Đặt $\mathbf{F}(\mathbf{p}) = (c_1, c_2)$ với hàm mở rộng liên tục, và giả sử $c_1 > 0$. Với $t \ge T'$ đủ lớn ta có $x'(t) = f(x(t), y(t)) \ge c_1/2$, nên $x(t) \ge x(T') + c_1 (t - T')/2 \to \infty$, điều này sai. Các trường hợp $c_1 < 0$ và $c_2 \ne 0$ cũng như vậy.
2. Cho $(x, y)$ là một nghiệm có chu kỳ $\tau > 0$. Theo @thm:lvco-planar-monotone, $x$ đơn điệu trên một khoảng $[T, \infty)$ nào đó. Một hàm đơn điệu có chu kỳ thì là hằng, nên $x$ là hằng, và $y$ cũng vậy. Khi đó quỹ đạo là một điểm, một điểm cân bằng.
:::

::: example ex:lvco-velocity (Một lần đổi hướng của vận tốc)
Lấy hai loài cạnh tranh với $a = b = 0.5$ và $\rho = 1$, và điểm xuất phát $(0.1, 0.9)$. Tại điểm xuất phát, $x' = 0.1 \cdot (1 - 0.1 - 0.45) = 0.045$ và $y' = 0.9 \cdot (1 - 0.9 - 0.05) = 0.045$, nên vận tốc nằm trong $Q_1$ và cả hai loài đều tăng. Giới hạn là $E = (2/3, 2/3)$, nhỏ hơn $0.9$, nên $y'$ phải chuyển sang âm. Theo nhận xét sau chứng minh, nó chỉ đổi dấu một lần. Chương trình tìm thấy lần đổi dấu tại $t = 1.088$, khi $(x, y) = (0.1571, 0.9214)$ và $x' = 0.0601$. Tại $t = 10$ trạng thái là $(0.6233, 0.7055)$. Sau lần đổi dấu, $x$ tăng và $y$ giảm mãi mãi, và vận tốc ở lại trong $Q_4$.
:::

::: figure fig:lvco-velocity {fig=c23-lvco-velocity width=0.7}
Vận tốc $(x', y')$ của nghiệm trong @ex:lvco-velocity, vẽ trong mặt phẳng của vận tốc. Nó xuất phát trong $Q_1$ tại $(0.045, 0.045)$, cắt trục $v_2 = 0$ một lần để vào $Q_4$, và dần tới $\mathbf{0}$ mà không rời $Q_4$. Trong một hệ cạnh tranh, $Q_2$ và $Q_4$ nhốt vận tốc.
:::

::: pitfall pit:lvco-mixed-signs (Một vật săn mồi và con mồi của nó)
Định lý cần một dấu chung cho cả hai đạo hàm ngoài đường chéo. Hệ Lotka-Volterra $x' = x(1 - y)$, $y' = y(x - 1)$ của @def:phpl-lotka-volterra có $\partial x'/\partial y = -x < 0$ và $\partial y'/\partial x = y > 0$ trong góc phần tư mở. Các quỹ đạo của nó là những đường cong đóng quanh $(1, 1)$ (@thm:phpl-lotka-volterra), nên không tọa độ nào của một nghiệm khác hằng đơn điệu từ một thời điểm trở đi. Trường thuộc lớp $C^1$ trên một tập mở, nên chỉ có giả thiết về dấu là không thỏa.
:::

## Ba chiều

Chứng minh đã dùng mặt phẳng hai lần: một vận tốc có hai tọa độ thì có bốn góc phần tư, và hai trong số đó nhốt nó. Trong $\mathbb{R}^3$, một hệ cạnh tranh được định nghĩa theo cùng cách, với cả sáu đạo hàm ngoài đường chéo $\le 0$, nhưng kết luận không còn đúng. Ba loài cạnh tranh của @sec:lvco-may-leonard tạo thành một hệ cạnh tranh, và với $\alpha + \beta = 2$ chúng có các quỹ đạo đóng.

Hirsch nghiên cứu các hệ cạnh tranh và hệ hợp tác trong $n$ chiều. Phần tóm tắt bài báo của ông cho biết rằng trong không gian hai chiều, mọi quỹ đạo đều đơn điệu từ một thời điểm trở đi [@hirsch1982]. Nó cũng cho biết rằng trong không gian ba chiều, một tập giới hạn compact không chứa điểm cân bằng là một quỹ đạo đóng hoặc một hình trụ gồm các quỹ đạo đóng. Ta phát biểu kết quả này về ba chiều để định hướng cho bạn đọc và không chứng minh nó. Ta chỉ mới xem phần tóm tắt, nên ta không đưa ra các giả thiết chính xác của bài báo.

::: check chk:lvco-planar-monotone
1. Hệ $x' = x(2 - x + y)$, $y' = y(1 - y + x/2)$ là hệ cạnh tranh, hệ hợp tác hay không phải cả hai trên góc phần tư mở?
2. Một nghiệm của một hệ hợp tác có $x'(0) = 1$ và $y'(0) = 2$. Về sau $x$ có thể giảm không?
3. Giải thích vì sao phần 2 của @cor:lvco-planar-convergence cũng suy ra từ phần 1 cùng với việc một nghiệm tuần hoàn thì bị chặn.
:::
