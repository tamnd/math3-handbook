---
title: "Những điểm chuyển động"
source: content/S24-precalculus/06-parametric-curves/01-pmc-motion.md
source_hash: "6a5dcd2b"
translator: agent
reviewed_by: ""
---

Một con tàu trên hải đồ, một quả bóng trên không và một miếng phản quang trên bánh xe là những điểm chuyển động. Tại mỗi thời điểm, điểm đó có hai tọa độ, và mỗi tọa độ là một số thay đổi theo thời gian. Vậy chuyển động được mô tả bởi hai hàm số của thời gian, một cho $x$ và một cho $y$. Đây là ý tưởng của cả chương.

## Định nghĩa

::: definition def:pmc-curve (Đường cong tham số)
Cho $I$ là một khoảng, và cho $f$ và $g$ là các hàm số xác định trên $I$. **Đường cong tham số** cho bởi
$$ x = f(t), \qquad y = g(t), \qquad t \in I, $$
gán cho mỗi số $t$ thuộc $I$ điểm $P(t) = \big(f(t), g(t)\big)$. Biến $t$ là tham số, và hai phương trình là các phương trình tham số của đường cong. Tập hợp tất cả các điểm $P(t)$ là quỹ đạo của đường cong.
:::

Ta thường coi $t$ là thời gian, và $P(t)$ là vị trí của một điểm chuyển động tại thời điểm $t$. Khi đó quỹ đạo là vết mà điểm để lại phía sau, như trên bức ảnh chụp miếng phản quang. Khi $t$ tăng, điểm chuyển động dọc theo quỹ đạo theo một hướng xác định, mà ta đánh dấu bằng các mũi tên.

Bạn đã gặp ví dụ đầu tiên trong S23. Đường thẳng đi qua điểm $A$ với vectơ chỉ phương $\mathbf{d}$ là tập hợp các điểm $\mathbf{r} = \mathbf{a} + t\mathbf{d}$, theo @def:line-vector-equation. Với $A = (1, 3)$ và $\mathbf{d} = (2, -1)$, các phương trình tham số là
$$ x = 1 + 2t, \qquad y = 3 - t. $$
Tại $t = 0$ điểm ở $A$, và mỗi đơn vị thời gian dời nó đi một vectơ $(2, -1)$.

Ví dụ thứ hai là đường tròn đơn vị. Theo @prop:uci-point, điểm ứng với góc $t$ trên đường tròn đơn vị là $(\cos t, \sin t)$. Vậy
$$ x = \cos t, \qquad y = \sin t, \qquad 0 \le t < 2\pi $$
chạy một vòng quanh đường tròn đơn vị, ngược chiều kim đồng hồ, bắt đầu từ $(1, 0)$. Ở đây $t$ vừa là thời gian vừa là góc, đo bằng radian. Đường tròn bán kính $r$ tâm gốc tọa độ là $x = r\cos t$, $y = r\sin t$.

Kéo giãn đường tròn ta được một đường elip. Điểm $x = 3\cos t$, $y = 2\sin t$ thỏa mãn
$$ \frac{x^2}{9} + \frac{y^2}{4} = \cos^2 t + \sin^2 t = 1, $$
nên nó nằm trên đường elip có các bán trục 3 và 2 của @sec:con-ellipse. @fig:pmc-circle-ellipse so sánh hai đường cong. Mỗi điểm của đường elip nằm ngay phía trên hoặc phía dưới một điểm của đường tròn bán kính 3, ở độ cao bằng hai phần ba độ cao của điểm đó.

::: figure fig:pmc-circle-ellipse {fig=s24-pmc-circle-ellipse width=0.9}
(a) Đường tròn đơn vị $x = \cos t$, $y = \sin t$, với các điểm ứng với $t = 0, \frac{\pi}{6}, \frac{2\pi}{6}, \dots$; mũi tên chỉ hướng. (b) Đường elip $x = 3\cos t$, $y = 2\sin t$. Mỗi điểm của nó nằm trên một đoạn thẳng đứng nét đứt nối tới điểm $(3\cos t, 3\sin t)$ của đường tròn nét đứt bán kính 3.
:::

Mọi đồ thị cũng là một đường cong tham số. Đồ thị của $y = h(x)$ là đường cong $x = t$, $y = h(t)$: điểm chuyển động sang phải với tốc độ đều, và độ cao của nó cho bởi $h$. Vậy các đường cong tham số bao gồm mọi đồ thị của các chương trước, và nhiều đường khác nữa.

## Vẽ từ một bảng

Để vẽ một đường cong tham số mà không dùng máy tính, hãy lập một bảng gồm $t$, $x$ và $y$, chấm các điểm, rồi nối chúng theo thứ tự của $t$.

::: example ex:pmc-table (Một đường cong tự cắt)
Vẽ $x = t^2$, $y = t^3 - 3t$ với $-2 \le t \le 2$. Bảng giá trị là
$$ \begin{array}{c|ccccc} t & -2 & -1 & 0 & 1 & 2 \\ \hline x & 4 & 1 & 0 & 1 & 4 \\ y & -2 & 2 & 0 & -2 & 2 \end{array} $$
Điểm bắt đầu ở $(4, -2)$, đi lên và sang trái qua $(1, 2)$ tới gốc tọa độ, rồi đi xuống qua $(1, -2)$, và lại đi lên tới $(4, 2)$. @fig:pmc-plot cho thấy kết quả. Thay $t$ bởi $-t$ thì $x$ giữ nguyên còn $y$ đổi dấu, nên quỹ đạo đối xứng qua trục $x$.

Quỹ đạo tự cắt trên trục $x$. Ở đó $y = t^3 - 3t = t(t^2 - 3) = 0$, nên $t = 0$ hoặc $t = \pm\sqrt{3}$. Cả $t = -\sqrt{3}$ và $t = \sqrt{3}$ đều cho điểm $(3, 0)$: điểm chuyển động đi qua đó hai lần, tại hai thời điểm khác nhau.
:::

::: figure fig:pmc-plot {fig=s24-pmc-plot width=0.5}
Đường cong $x = t^2$, $y = t^3 - 3t$ với các điểm của bảng. Các mũi tên chỉ hướng khi $t$ tăng. Điểm $(3, 0)$ được đi qua hai lần, tại $t = -\sqrt{3}$ và tại $t = \sqrt{3}$.
:::

Đường cong của @ex:pmc-table không phải là đồ thị của một hàm số theo $x$: phía trên $x = 1$ nó có hai điểm, $(1, 2)$ và $(1, -2)$. Phương trình tham số vẽ những đường cong như vậy không chút khó khăn, vì chúng không bao giờ đòi $y$ là một hàm số của $x$.

Để tìm khi nào đường cong đi qua một điểm cho trước, hãy giải cả hai phương trình. Với điểm $(1, 2)$, phương trình $t^2 = 1$ cho $t = 1$ hoặc $t = -1$. Chỉ $t = -1$ cũng cho $y = 2$, nên điểm đó được đi qua một lần, tại $t = -1$.

## Một quỹ đạo, nhiều đường cong

Những đường cong tham số khác nhau có thể có cùng một quỹ đạo. Các đường cong
$$ x = \cos t,\ y = \sin t \qquad\text{và}\qquad x = \cos 2t,\ y = \sin 2t \qquad (0 \le t < 2\pi) $$
đều có quỹ đạo là đường tròn đơn vị. Đường thứ nhất đi quanh nó một lần, còn đường thứ hai nhanh gấp đôi, nên nó đi quanh hai lần. Đường cong $x = \cos t$, $y = -\sin t$ đi quanh một lần theo chiều ngược lại, cùng chiều kim đồng hồ. Còn $x = \cos t$, $y = \sin t$ với $0 \le t \le \pi$ chỉ phủ nửa trên.

::: pitfall pit:pmc-path (Một đường cong không chỉ là quỹ đạo của nó)
Quỹ đạo là tập hợp các điểm, và nó quên mất thời gian. Hai đường cong có cùng quỹ đạo có thể bắt đầu ở những điểm khác nhau, đi theo những hướng khác nhau, chuyển động với tốc độ khác nhau, hoặc đi quanh nhiều lần. Khi một câu hỏi hỏi điểm ở đâu tại một thời điểm cho trước, hoặc nó chuyển động nhanh thế nào, riêng quỹ đạo không thể trả lời. Hãy giữ lại các phương trình tham số.
:::

::: check chk:pmc-motion
1. Vẽ $x = t - 1$, $y = t^2$ với $t = -2, -1, 0, 1, 2$. Đó là đường cong nào?
2. Điểm của @ex:pmc-table ở đâu tại $t = 3$?
3. Với $t$ nào thì điểm của @ex:pmc-table đi qua $(4, -2)$?
4. Viết phương trình tham số cho đường tròn bán kính 2 tâm gốc tọa độ, chạy một vòng cùng chiều kim đồng hồ từ $(2, 0)$.
:::
