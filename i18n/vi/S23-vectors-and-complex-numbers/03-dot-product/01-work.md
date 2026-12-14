---
title: Công và tích vô hướng
source: content/S23-vectors-and-complex-numbers/03-dot-product/01-work.md
source_hash: "b3efef6a"
translator: agent
reviewed_by: ""
---

Trong vật lý, một lực không đổi $\mathbf{F}$ làm một vật dời đi theo vectơ $\mathbf{d}$ thì sinh công. Khi lực hướng theo chiều dời, công bằng độ lớn của lực nhân với quãng đường, $\lVert \mathbf{F} \rVert \, \lVert \mathbf{d} \rVert$. Một lực kéo 50 N trên quãng đường 20 m sinh công 1000 J (jun). Khi lực hợp với chiều dời một góc, chỉ phần của lực dọc theo chiều dời được tính (@fig:dot-work).

::: figure fig:dot-work {fig=s23-dot-work width=0.95}
Công của một lực qua ba bước. (a) Lực $\mathbf{F}$ hướng theo chiều dời $\mathbf{d}$. (b) Lực hợp với chiều dời một góc. (c) Tách $\mathbf{F}$ thành một phần dọc theo $\mathbf{d}$ và một phần vuông góc với nó; chỉ phần thứ nhất sinh công.
:::

Đặt trục $x$ dọc theo chiều dời, sao cho $\mathbf{d} = (d_1, 0)$ với $d_1 > 0$, và cho $\mathbf{F} = (F_1, F_2)$. Phần của lực dọc theo chiều dời là $F_1\mathbf{e}_1$, còn phần $F_2\mathbf{e}_2$ vuông góc với chiều dời. Vậy công bằng $F_1 d_1$. Vì $d_2 = 0$, ta cũng có thể viết công là $F_1 d_1 + F_2 d_2$. Tổng các tích của các thành phần này chính là phép nhân mới.

::: definition def:dot-coordinates (Tích vô hướng theo thành phần)
Cho $\mathbf{u} = (u_1, u_2)$ và $\mathbf{v} = (v_1, v_2)$. Tích vô hướng của $\mathbf{u}$ và $\mathbf{v}$ là số
$$ \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2. $$ {#eq:dot-coordinates}
:::

::: lean def:dot-coordinates
:::

[[dot-product>|Tích vô hướng]] nhân các thành phần thứ nhất với nhau, nhân các thành phần thứ hai với nhau, rồi cộng hai kết quả. Kết quả của nó là một số, không phải một vectơ. Chính vì thế nó được gọi là [tích vô hướng]{.idx}. Ta đọc $\mathbf{u} \cdot \mathbf{v}$ là “u nhân vô hướng v”. Ở Mục 3, ta chứng minh rằng tích vô hướng cho công của một độ dời theo hướng bất kỳ, chứ không chỉ dọc theo trục $x$.

::: example ex:dot-compute
$$ \begin{bmatrix} 3 \\ -1 \end{bmatrix} \cdot \begin{bmatrix} 2 \\ 5 \end{bmatrix} = 3 \cdot 2 + (-1) \cdot 5 = 1, \qquad \begin{bmatrix} 1 \\ 2 \end{bmatrix} \cdot \begin{bmatrix} -2 \\ 1 \end{bmatrix} = -2 + 2 = 0. $$
Ngoài ra $\mathbf{e}_1 \cdot \mathbf{e}_1 = 1$, $\mathbf{e}_2 \cdot \mathbf{e}_2 = 1$ và $\mathbf{e}_1 \cdot \mathbf{e}_2 = 0$.
:::

::: example ex:dot-sled
Em bé ở đầu chương kéo với lực 50 N dọc theo sợi dây hợp với mặt đất một góc $30^\circ$, và xe trượt đi được 20 m. Với trục $x$ dọc theo mặt đất,
$$ \mathbf{F} = 50\begin{bmatrix} \cos 30^\circ \\ \sin 30^\circ \end{bmatrix} \approx \begin{bmatrix} 43.3 \\ 25 \end{bmatrix}, \qquad \mathbf{d} = \begin{bmatrix} 20 \\ 0 \end{bmatrix}. $$
Công bằng $\mathbf{F} \cdot \mathbf{d} \approx 43.3 \cdot 20 + 25 \cdot 0 = 866$ J. Phần 25 N hướng lên không sinh công. Nếu kéo dọc theo mặt đất với cùng lực 50 N thì công là 1000 J.
:::

## Tích vô hướng của một vectơ với chính nó

Mối liên hệ đầu tiên giữa tích vô hướng và độ dài có thể thấy ngay.

::: proposition prop:dot-self (Tích vô hướng của một vectơ với chính nó)
Với mọi vectơ $\mathbf{v}$,
$$ \mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{v} \rVert^2. $$ {#eq:dot-self}
:::

::: proof
Với $\mathbf{v} = (v_1, v_2)$, ta có $\mathbf{v} \cdot \mathbf{v} = v_1^2 + v_2^2$, và theo @eq:coord-length đây chính là $\lVert \mathbf{v} \rVert^2$.
:::

::: lean prop:dot-self
:::

Vậy $\lVert \mathbf{v} \rVert = \sqrt{\mathbf{v} \cdot \mathbf{v}}$. Trong A1 Đại số tuyến tính, đây là định nghĩa của độ dài, cho các vectơ có số thành phần bất kỳ.

::: pitfall pit:dot-is-a-number (Tích vô hướng là một số)
$(1, 2) \cdot (3, 4)$ bằng $3 + 8 = 11$, một số. Nó không phải là vectơ $(3, 8)$. Vì kết quả là một số, một số biểu thức trở nên vô nghĩa. Trong $\mathbf{u} \cdot \mathbf{v} \cdot \mathbf{w}$, dấu chấm thứ nhất cho một số, và không thể nhân vô hướng một số với vectơ $\mathbf{w}$. Biểu thức $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ thì có nghĩa: đó là vectơ $\mathbf{w}$ nhân với số $\mathbf{u} \cdot \mathbf{v}$. Trước khi tính, hãy hỏi với từng phần: đây là một số hay một vectơ?
:::

Cũng câu hỏi đó giúp bắt được một lỗi thứ hai. Độ dài của một vectơ được viết bằng hai vạch kép, $\lVert \mathbf{v} \rVert$. Tích vô hướng là một số, nên độ lớn của nó được viết bằng hai vạch đơn của giá trị tuyệt đối: $|\mathbf{u} \cdot \mathbf{v}|$.

::: check chk:dot-work
1. Tính $(4, -3) \cdot (2, 6)$ và $(-1, -5) \cdot (-2, 3)$.
2. $(\mathbf{u} \cdot \mathbf{v})(\mathbf{v} \cdot \mathbf{w})$ là một số, một vectơ, hay vô nghĩa? Còn $\mathbf{u} + \mathbf{v} \cdot \mathbf{w}$ thì sao?
3. Một lực $(6, 8)$ N làm một vật dời đi $(3, 0)$ m. Tính công.
:::
