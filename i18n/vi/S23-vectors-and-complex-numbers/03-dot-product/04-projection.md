---
title: Hình chiếu
source: content/S23-vectors-and-complex-numbers/03-dot-product/04-projection.md
source_hash: "0d49c636"
translator: agent
reviewed_by: ""
---

Buổi trưa, mặt trời lên cao, và một cây gậy cắm nghiêng trên mặt đất phẳng đổ bóng thẳng xuống ngay bên dưới nó. Cái bóng là phần của cây gậy dọc theo mặt đất. Tương tự như vậy, mỗi vectơ $\mathbf{u}$ có một phần dọc theo một vectơ $\mathbf{v}$ cho trước: hạ đường vuông góc từ điểm cuối của $\mathbf{u}$ xuống đường thẳng chứa $\mathbf{v}$ (@fig:dot-projection).

::: figure fig:dot-projection {fig=s23-dot-projection width=0.95}
Hình chiếu qua ba bước. (a) Các vectơ $\mathbf{u} = (2, 4)$ và $\mathbf{v} = (3, 1)$ vẽ từ $O$. (b) Hạ đường vuông góc từ điểm cuối của $\mathbf{u}$ xuống đường thẳng chứa $\mathbf{v}$. (c) Hình chiếu $\mathbf{p} = (3, 1)$ nằm dọc theo $\mathbf{v}$, và $\mathbf{u} - \mathbf{p} = (-1, 3)$ vuông góc với $\mathbf{v}$.
:::

Ta tìm phần $\mathbf{p}$ của $\mathbf{u}$ dọc theo $\mathbf{v}$. Nó phải là một bội $\mathbf{p} = t\mathbf{v}$, và phần còn lại $\mathbf{u} - \mathbf{p}$ phải vuông góc với $\mathbf{v}$. Vậy $(\mathbf{u} - t\mathbf{v}) \cdot \mathbf{v} = 0$, tức là $\mathbf{u} \cdot \mathbf{v} - t\,\mathbf{v} \cdot \mathbf{v} = 0$. Từ đây ta tìm được $t$.

::: definition def:dot-projection (Hình chiếu)
Cho $\mathbf{v} \ne \mathbf{0}$. Ta gọi **hình chiếu** của $\mathbf{u}$ lên $\mathbf{v}$ là vectơ
$$ \operatorname{proj}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\,\mathbf{v}. $$ {#eq:dot-projection}
:::

::: lean def:dot-projection
:::

Phân số là một số, một tích vô hướng chia cho một tích vô hướng, và nó nhân với vectơ $\mathbf{v}$. Vậy hình chiếu là một vectơ dọc theo $\mathbf{v}$.

::: theorem thm:dot-projection (Tách một vectơ theo một hướng)
Cho $\mathbf{v} \ne \mathbf{0}$ và $\mathbf{u}$ là một vectơ. Khi đó $\mathbf{p} = \operatorname{proj}_{\mathbf{v}} \mathbf{u}$ là một bội của $\mathbf{v}$, và $\mathbf{u} - \mathbf{p}$ vuông góc với $\mathbf{v}$. Đó là vectơ duy nhất có tính chất này: nếu $\mathbf{u} = t\mathbf{v} + \mathbf{q}$ với $\mathbf{q} \cdot \mathbf{v} = 0$ thì $t\mathbf{v} = \mathbf{p}$.
:::

::: proof
Theo @eq:dot-projection, vectơ $\mathbf{p}$ là một bội của $\mathbf{v}$. Theo các quy tắc của @prop:dot-rules,
$$ (\mathbf{u} - \mathbf{p}) \cdot \mathbf{v} = \mathbf{u} \cdot \mathbf{v} - \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\,(\mathbf{v} \cdot \mathbf{v}) = 0. $$
Với khẳng định thứ hai, nhân vô hướng hai vế của $\mathbf{u} = t\mathbf{v} + \mathbf{q}$ với $\mathbf{v}$: $\mathbf{u} \cdot \mathbf{v} = t\,\mathbf{v} \cdot \mathbf{v} + 0$. Vậy $t = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}$, và $t\mathbf{v} = \mathbf{p}$.
:::

::: lean thm:dot-projection
:::

::: example ex:dot-projection
Cho $\mathbf{u} = (2, 4)$ và $\mathbf{v} = (3, 1)$, như trong @fig:dot-projection. Khi đó $\mathbf{u} \cdot \mathbf{v} = 10$ và $\mathbf{v} \cdot \mathbf{v} = 10$, nên $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = \mathbf{v} = (3, 1)$. Phần còn lại là $\mathbf{u} - \mathbf{p} = (-1, 3)$, và quả thật $(-1, 3) \cdot (3, 1) = 0$.
:::

## Tích vô hướng nhìn như một hình chiếu

Khi $\mathbf{v}$ là một [[unit-vector>|vectơ đơn vị]], $\mathbf{v} \cdot \mathbf{v} = 1$ và công thức ngắn hơn: $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = (\mathbf{u} \cdot \mathbf{v})\,\mathbf{v}$. Khi đó số $\mathbf{u} \cdot \mathbf{v}$ là độ dài có dấu của bóng của $\mathbf{u}$ trên đường thẳng chứa $\mathbf{v}$. Số này dương khi bóng cùng hướng với $\mathbf{v}$ và âm khi bóng ngược hướng (@fig:dot-projection-obtuse).

Với một vectơ $\mathbf{v}$ có độ dài bất kỳ, cách đọc đó cho ta
$$ \mathbf{u} \cdot \mathbf{v} = \left(\lVert \mathbf{u} \rVert \cos\theta\right) \lVert \mathbf{v} \rVert. $$
Biểu thức trong ngoặc là độ dài có dấu của hình chiếu của $\mathbf{u}$ lên $\mathbf{v}$. Vậy tích vô hướng là độ dài có dấu này nhân với độ dài của $\mathbf{v}$. Đây là hình ảnh nên ghi nhớ: tích vô hướng đo xem một vectơ đi được bao xa dọc theo vectơ kia.

::: figure fig:dot-projection-obtuse {fig=s23-dot-projection-obtuse width=0.6}
Khi góc là góc tù, hình chiếu ngược hướng với $\mathbf{v}$. Ở đây $\mathbf{u} = (-3, 2)$, $\mathbf{v} = (3, 1)$, $\mathbf{u} \cdot \mathbf{v} = -7$, và $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = -0.7\,\mathbf{v} = (-2.1, -0.7)$.
:::

Điều này cũng giải thích @fig:dot-no-cancel. Mọi vectơ có cùng hình chiếu lên $\mathbf{u}$ đều có cùng tích vô hướng với $\mathbf{u}$. Các mũi tên của chúng vẽ từ $O$ có điểm cuối trên cùng một đường thẳng vuông góc với $\mathbf{u}$.

::: example ex:dot-ramp
Một chiếc hộp có trọng lượng 50 N đặt trên một mặt dốc nghiêng $30^\circ$. Trọng lực kéo hộp xuống dọc theo mặt dốc mạnh bao nhiêu, và hộp ép lên mặt dốc mạnh bao nhiêu?

Lấy $\mathbf{e}_1$ dọc theo mặt đất và $\mathbf{e}_2$ hướng lên trên. Trọng lực là $\mathbf{g} = (0, -50)$, và vectơ đơn vị hướng lên dọc theo mặt dốc là $\mathbf{s} = (\cos 30^\circ, \sin 30^\circ)$. Khi đó $\mathbf{g} \cdot \mathbf{s} = -50 \sin 30^\circ = -25$, nên
$$ \operatorname{proj}_{\mathbf{s}} \mathbf{g} = -25\,\mathbf{s}. $$
Trọng lực kéo hộp xuống dọc theo mặt dốc với lực 25 N. Phần còn lại, $\mathbf{g} + 25\,\mathbf{s}$, vuông góc với mặt dốc. Theo định lý Pythagoras, độ lớn của nó là $\sqrt{50^2 - 25^2} \approx 43.3$ N, và hộp ép lên mặt dốc với lực này (@fig:dot-ramp).
:::

::: figure fig:dot-ramp {fig=s23-dot-ramp width=0.6}
Trọng lực $\mathbf{g}$ tác dụng lên một chiếc hộp trên mặt dốc nghiêng $30^\circ$, được tách thành hình chiếu $-25\,\mathbf{s}$ dọc theo mặt dốc và một phần vuông góc với mặt dốc.
:::

## Điểm gần nhất trên một đường thẳng

Phần còn lại $\mathbf{u} - \operatorname{proj}_{\mathbf{v}} \mathbf{u}$ cho khoảng cách từ một điểm đến một đường thẳng đi qua gốc tọa độ. Chương 4 mở rộng điều này cho mọi đường thẳng.

::: example ex:dot-closest
Tìm điểm trên đường thẳng qua $O$ theo hướng $\mathbf{v} = (2, 1)$ gần $P = (1, 5)$ nhất, và khoảng cách từ $P$ đến đường thẳng đó.

Đặt $\mathbf{u} = \overrightarrow{OP} = (1, 5)$. Khi đó $\mathbf{u} \cdot \mathbf{v} = 7$ và $\mathbf{v} \cdot \mathbf{v} = 5$, nên hình chiếu là $\tfrac{7}{5}(2, 1) = (2.8, 1.4)$. Đây là chân $F$ của đường vuông góc hạ từ $P$ (@fig:dot-closest). Phần còn lại là $\overrightarrow{FP} = (1, 5) - (2.8, 1.4) = (-1.8, 3.6)$, và khoảng cách là $\sqrt{1.8^2 + 3.6^2} = \sqrt{16.2} \approx 4.02$.

Với mỗi điểm $X$ khác của đường thẳng, $\overrightarrow{XP} = \overrightarrow{XF} + \overrightarrow{FP}$, và hai phần này vuông góc với nhau. Theo @eq:dot-square-sum, $XP^2 = XF^2 + FP^2 > FP^2$. Vậy $F$ là điểm gần nhất.
:::

::: figure fig:dot-closest {fig=s23-dot-closest width=0.55}
Chân $F$ của đường vuông góc hạ từ $P = (1, 5)$ xuống đường thẳng qua $O$ theo hướng $(2, 1)$. Vectơ $\overrightarrow{OF}$ là hình chiếu của $\overrightarrow{OP}$, và $F$ là điểm của đường thẳng gần $P$ nhất.
:::

::: pitfall pit:dot-projection-divide (Chia cho bình phương độ dài)
Công thức hình chiếu chia cho $\mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{v} \rVert^2$, không phải cho $\lVert \mathbf{v} \rVert$. Dạng ngắn $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{v}$ chỉ đúng khi $\mathbf{v}$ là vectơ đơn vị. Hãy thử công thức của bạn với $\mathbf{u} = \mathbf{v}$: hình chiếu của $\mathbf{v}$ lên chính nó phải là $\mathbf{v}$, và $\frac{\mathbf{v} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\mathbf{v} = \mathbf{v}$ qua được phép thử này.
:::

::: check chk:dot-projection
1. Tìm $\operatorname{proj}_{\mathbf{v}} \mathbf{u}$ với $\mathbf{u} = (4, 2)$ và $\mathbf{v} = (1, 1)$.
2. Tìm $\operatorname{proj}_{\mathbf{e}_1} (5, -3)$ và $\operatorname{proj}_{\mathbf{e}_2} (5, -3)$.
3. Nếu $\mathbf{u} \cdot \mathbf{v} < 0$ thì $\operatorname{proj}_{\mathbf{v}} \mathbf{u}$ hướng về phía nào?
:::
