---
title: Thành phần
source: content/S23-vectors-and-complex-numbers/02-coordinates/01-components.md
source_hash: "8baec5dd"
translator: agent
reviewed_by: ""
---

Đặt một hệ tọa độ lên mặt phẳng: một gốc tọa độ $O$, một trục $x$ và một trục $y$ vuông góc với nhau, và cùng một đơn vị độ dài trên hai trục. Lúc này có hai vectơ đóng vai trò đặc biệt. Gọi $\mathbf{e}_1$ là vectơ dời mỗi điểm một đơn vị theo hướng của trục $x$. Gọi $\mathbf{e}_2$ là vectơ dời mỗi điểm một đơn vị theo hướng của trục $y$. Cả hai đều có độ dài 1, và chúng không cùng phương.

Theo @thm:two-directions của Chương 1, mỗi vectơ $\mathbf{v}$ của mặt phẳng biểu diễn được thành tổ hợp của $\mathbf{e}_1$ và $\mathbf{e}_2$ theo đúng một cách:
$$ \mathbf{v} = a\,\mathbf{e}_1 + b\,\mathbf{e}_2. $$ {#eq:coord-split}
Vậy hai số $a$ và $b$ xác định vectơ, và vectơ xác định hai số đó.

::: definition def:coord-components (Thành phần)
Cho $\mathbf{v} = a\,\mathbf{e}_1 + b\,\mathbf{e}_2$. Các số $a$ và $b$ là các **thành phần** của $\mathbf{v}$: $a$ là thành phần thứ nhất và $b$ là thành phần thứ hai. Ta viết
$$ \mathbf{v} = \begin{bmatrix} a \\ b \end{bmatrix}. $$
:::

::: lean def:coord-components
:::

Một vectơ viết theo cách này là một cột gồm hai số. Trong một dòng chữ, cột chiếm quá nhiều chỗ, nên ta cũng viết $\mathbf{v} = (a, b)$. Hai cách viết chỉ cùng một vectơ. Dạng cột là dạng mà A1 Đại số tuyến tính dùng, và là dạng thích hợp cho các phép tính dài.

Để đọc các thành phần của một mũi tên trên lưới, bạn đếm số bước. Đi từ điểm đầu của mũi tên đến điểm cuối của nó: thành phần thứ nhất là số bước sang phải, thành phần thứ hai là số bước lên trên. Một bước sang trái hoặc xuống dưới được tính là $-1$. Trong @fig:coord-components, vectơ $\mathbf{v}$ đi 4 bước sang phải và 3 bước lên trên, nên $\mathbf{v} = 4\mathbf{e}_1 + 3\mathbf{e}_2 = (4, 3)$.

::: figure fig:coord-components {fig=s23-coord-components width=0.9}
Thành phần qua ba bước. (a) Vectơ $\mathbf{v}$ và hai vectơ đơn vị $\mathbf{e}_1$ và $\mathbf{e}_2$. (b) Bốn bản sao của $\mathbf{e}_1$ nối đuôi nhau tạo thành $4\mathbf{e}_1$. (c) Tiếp theo, ba bản sao của $\mathbf{e}_2$ tạo thành $3\mathbf{e}_2$, và $4\mathbf{e}_1 + 3\mathbf{e}_2 = \mathbf{v}$.
:::

Nói riêng, $\mathbf{e}_1 = (1, 0)$, $\mathbf{e}_2 = (0, 1)$ và [[zero-vector>|vectơ không]] là $\mathbf{0} = (0, 0)$.

::: remark rem:coord-ij
Nhiều sách giáo khoa và sách vật lý viết $\mathbf{i}$ và $\mathbf{j}$ thay cho $\mathbf{e}_1$ và $\mathbf{e}_2$. Cuốn sách này dành chữ $i$ cho số có bình phương bằng $-1$, từ Chương 6 trở đi. Các tên $\mathbf{e}_1$ và $\mathbf{e}_2$ cũng dễ mở rộng: trong không gian có thêm vectơ thứ ba $\mathbf{e}_3$, và trong A1 Đại số tuyến tính có bao nhiêu vectơ như vậy tùy theo ta cần.
:::

## Hai vectơ bằng nhau

Vì cách tách @eq:coord-split là duy nhất, mỗi vectơ chỉ có một cặp thành phần. Từ đó ta có một phép thử hai vectơ bằng nhau mà không cần hình vẽ.

::: proposition prop:coord-equal (Hai vectơ bằng nhau có các thành phần bằng nhau)
Cho $\mathbf{u} = (u_1, u_2)$ và $\mathbf{v} = (v_1, v_2)$. Khi đó $\mathbf{u} = \mathbf{v}$ khi và chỉ khi $u_1 = v_1$ và $u_2 = v_2$.
:::

::: proof
Nếu các thành phần bằng nhau thì $\mathbf{u} = u_1\mathbf{e}_1 + u_2\mathbf{e}_2 = v_1\mathbf{e}_1 + v_2\mathbf{e}_2 = \mathbf{v}$. Nếu $\mathbf{u} = \mathbf{v}$ thì $u_1\mathbf{e}_1 + u_2\mathbf{e}_2$ và $v_1\mathbf{e}_1 + v_2\mathbf{e}_2$ là hai cách tách của cùng một vectơ. Theo tính duy nhất trong @thm:two-directions, $u_1 = v_1$ và $u_2 = v_2$.
:::

::: lean prop:coord-equal
:::

Vậy một phương trình vectơ trong mặt phẳng tương đương với hai phương trình giữa các số. Đây là lý do vectơ giúp ta tiết kiệm công sức: một dòng vectơ chứa hai dòng số.

## Tổng và bội theo thành phần

Robot ở đầu chương cộng các lệnh theo từng số. Mệnh đề sau nói rằng cách làm này luôn đúng.

::: proposition prop:coord-rules (Quy tắc tính theo thành phần)
Cho $\mathbf{u} = (u_1, u_2)$ và $\mathbf{v} = (v_1, v_2)$, và cho $t$ là một số. Khi đó
$$ \begin{bmatrix} u_1 \\ u_2 \end{bmatrix} + \begin{bmatrix} v_1 \\ v_2 \end{bmatrix} = \begin{bmatrix} u_1 + v_1 \\ u_2 + v_2 \end{bmatrix}, \qquad t\begin{bmatrix} v_1 \\ v_2 \end{bmatrix} = \begin{bmatrix} t v_1 \\ t v_2 \end{bmatrix}. $$ {#eq:coord-rules}
:::

::: proof
Ta dùng các quy tắc của phép cộng và của bội từ Chương 1 (@thm:addition-rules và @prop:multiple-rules). Các quy tắc này cho phép đổi thứ tự các số hạng và gom chúng lại:
$$ \mathbf{u} + \mathbf{v} = (u_1\mathbf{e}_1 + u_2\mathbf{e}_2) + (v_1\mathbf{e}_1 + v_2\mathbf{e}_2) = (u_1 + v_1)\mathbf{e}_1 + (u_2 + v_2)\mathbf{e}_2. $$
Vậy các thành phần của $\mathbf{u} + \mathbf{v}$ là $u_1 + v_1$ và $u_2 + v_2$. Tương tự, $t\mathbf{v} = t(v_1\mathbf{e}_1 + v_2\mathbf{e}_2) = (t v_1)\mathbf{e}_1 + (t v_2)\mathbf{e}_2$.
:::

::: lean prop:coord-rules
:::

@fig:coord-sum minh họa quy tắc thứ nhất trên lưới. Số bước sang phải của $\mathbf{u}$ và của $\mathbf{v}$ cộng lại bằng số bước sang phải của $\mathbf{u} + \mathbf{v}$, và số bước lên trên cũng cộng theo cách đó.

::: figure fig:coord-sum {fig=s23-coord-sum width=0.6}
Tổng $(4, 1) + (1, 3) = (5, 4)$ trên lưới. Số bước sang phải cộng lại, $4 + 1 = 5$, và số bước lên trên cộng lại, $1 + 3 = 4$.
:::

Từ hai quy tắc này ta có vectơ đối và hiệu: $-\mathbf{v} = (-1)\mathbf{v} = (-v_1, -v_2)$ và $\mathbf{u} - \mathbf{v} = (u_1 - v_1, u_2 - v_2)$.

::: example ex:coord-combination
Cho $\mathbf{u} = (2, -1)$ và $\mathbf{v} = (-3, 4)$. Khi đó
$$ 2\mathbf{u} - 3\mathbf{v} = \begin{bmatrix} 4 \\ -2 \end{bmatrix} - \begin{bmatrix} -9 \\ 12 \end{bmatrix} = \begin{bmatrix} 13 \\ -14 \end{bmatrix}. $$
Hãy viết các vectơ thành cột và giữ các dấu trong ngoặc. Phần lớn lỗi trong những phép cộng như thế này là lỗi về dấu.
:::

## Biểu diễn một vectơ qua hai vectơ khác

Ở Chương 1, @thm:two-directions nói rằng hai vectơ không cùng phương có thể biểu diễn mọi vectơ của mặt phẳng. Định lý đó không chỉ cách tìm các hệ số. Với thành phần, ta tìm chúng bằng cách giải hai phương trình.

::: example ex:coord-decompose
Biểu diễn $\mathbf{w} = (7, 0)$ thành tổ hợp của $\mathbf{u} = (1, 2)$ và $\mathbf{v} = (3, -1)$.

Ta tìm các số $a$ và $b$ sao cho $a\mathbf{u} + b\mathbf{v} = \mathbf{w}$. Theo @prop:coord-rules và @prop:coord-equal, phương trình vectơ này là cặp phương trình
$$ a + 3b = 7, \qquad 2a - b = 0. $$
Phương trình thứ hai cho $b = 2a$. Khi đó phương trình thứ nhất cho $a + 6a = 7$, nên $a = 1$ và $b = 2$. Thử lại: $(1, 2) + 2(3, -1) = (1 + 6, 2 - 2) = (7, 0)$. @fig:coord-decompose vẽ kết quả thành một đường đi trên lưới.
:::

::: figure fig:coord-decompose {fig=s23-coord-decompose width=0.6}
Vectơ $\mathbf{w} = (7, 0)$ viết thành $\mathbf{u} + 2\mathbf{v}$, với $\mathbf{u} = (1, 2)$ và $\mathbf{v} = (3, -1)$: một mũi tên của $\mathbf{u}$, rồi hai mũi tên của $\mathbf{v}$, nối đuôi nhau.
:::

Cặp phương trình trong @ex:coord-decompose là một [[linear-system>|hệ hai phương trình tuyến tính]]. Trong A1 Đại số tuyến tính, cùng câu hỏi này, với nhiều vectơ hơn và nhiều thành phần hơn, dẫn đến phương pháp khử.

::: pitfall pit:coord-order (Thứ tự các thành phần)
Vectơ $(4, 3)$ không phải là vectơ $(3, 4)$. Thành phần thứ nhất luôn đi với $\mathbf{e}_1$, dọc theo trục $x$, và thành phần thứ hai đi với $\mathbf{e}_2$. Hãy đọc các bước của một mũi tên theo thứ tự này: trước hết là sang phải hay sang trái, sau đó là lên trên hay xuống dưới.
:::

::: check chk:coord-components
1. Đọc các thành phần của mũi tên đi từ điểm lưới $(1, 5)$ đến điểm lưới $(4, 2)$.
2. Cho $\mathbf{u} = (3, -2)$ và $\mathbf{v} = (-1, 5)$. Tính $\mathbf{u} + 2\mathbf{v}$ và $3\mathbf{u} - \mathbf{v}$.
3. Tìm $x$ và $y$ sao cho $(x + 1, 4) = (3, 2y)$.
:::
