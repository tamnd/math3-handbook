---
title: Độ dài và khoảng cách
source: content/S23-vectors-and-complex-numbers/02-coordinates/03-length.md
source_hash: "f77016a4"
translator: agent
reviewed_by: ""
---

[[length>|Độ dài]] $\lVert \mathbf{v} \rVert$ của một vectơ là độ dài của mỗi mũi tên của nó (Chương 1). Với thành phần, định lý Pythagoras giúp ta tính độ dài này.

::: proposition prop:coord-length (Độ dài theo thành phần)
Cho $\mathbf{v} = (a, b)$. Khi đó
$$ \lVert \mathbf{v} \rVert = \sqrt{a^2 + b^2}. $$ {#eq:coord-length}
:::

::: proof
Vẽ mũi tên của $\mathbf{v}$ từ $O$ đến điểm $V = (a, b)$, và gọi $V_1 = (a, 0)$. Nếu $a$ và $b$ đều khác 0 thì $O V_1 V$ là một tam giác vuông tại $V_1$ (@fig:coord-length). Hai cạnh góc vuông của nó dài $|a|$ và $|b|$, còn cạnh huyền chính là mũi tên. Theo định lý Pythagoras, $\lVert \mathbf{v} \rVert^2 = |a|^2 + |b|^2 = a^2 + b^2$. Nếu $a = 0$ hoặc $b = 0$, mũi tên nằm trên một trục và độ dài của nó là $|b|$ hoặc $|a|$, và số đó vẫn bằng $\sqrt{a^2 + b^2}$.
:::

::: lean prop:coord-length
:::

::: figure fig:coord-length {fig=s23-coord-length width=0.55}
Vectơ $(4, 3)$ là cạnh huyền của một tam giác vuông có hai cạnh góc vuông bằng 4 và 3. Độ dài của nó là $\sqrt{4^2 + 3^2} = 5$.
:::

Các bình phương làm mất dấu của các thành phần: $\lVert (-4, 3) \rVert = \sqrt{16 + 9} = 5$ cũng vậy. Một dịch chuyển sang trái dài bằng dịch chuyển tương ứng sang phải.

::: corollary cor:coord-distance (Khoảng cách giữa hai điểm)
Khoảng cách giữa $A = (a_1, a_2)$ và $B = (b_1, b_2)$ là
$$ AB = \lVert \overrightarrow{AB} \rVert = \sqrt{(b_1 - a_1)^2 + (b_2 - a_2)^2}. $$ {#eq:coord-distance}
:::

::: proof
Khoảng cách $AB$ là độ dài của mũi tên từ $A$ đến $B$, và theo @thm:coord-arrow thì $\overrightarrow{AB} = (b_1 - a_1, b_2 - a_2)$. Áp dụng @prop:coord-length.
:::

::: lean cor:coord-distance
:::

::: example ex:coord-triangle-sides
Cho $A = (1, 1)$, $B = (5, 3)$ và $C = (0, 3)$. Khi đó $\overrightarrow{AB} = (4, 2)$, $\overrightarrow{AC} = (-1, 2)$ và $\overrightarrow{BC} = (-5, 0)$. Vậy
$$ AB = \sqrt{20}, \qquad AC = \sqrt{5}, \qquad BC = 5. $$
Vì $AB^2 + AC^2 = 20 + 5 = 25 = BC^2$ nên theo định lý Pythagoras đảo, góc tại $A$ là góc vuông. Chương 3 cho một phép thử góc vuông ngắn gọn hơn.
:::

## Vectơ đơn vị

Một vectơ có độ dài 1 là một [[unit-vector>|vectơ đơn vị]]. Các vectơ $\mathbf{e}_1$ và $\mathbf{e}_2$ là vectơ đơn vị, và còn nhiều vectơ đơn vị khác. Để có một vectơ đơn vị cùng hướng với một vectơ $\mathbf{v} \ne \mathbf{0}$, hãy chia $\mathbf{v}$ cho độ dài của nó:
$$ \frac{1}{\lVert \mathbf{v} \rVert}\,\mathbf{v}. $$ {#eq:coord-unit}
Theo @eq:length-of-multiple của Chương 1, độ dài của vectơ này là $\frac{1}{\lVert \mathbf{v} \rVert}\lVert \mathbf{v} \rVert = 1$, và nó cùng hướng với $\mathbf{v}$ vì số $1/\lVert \mathbf{v} \rVert$ dương. Bước này thường được gọi là [chuẩn hóa]{.idx} vectơ.

::: example ex:coord-unit
Cho $\mathbf{v} = (3, 4)$. Khi đó $\lVert \mathbf{v} \rVert = 5$, và vectơ đơn vị cùng hướng với $\mathbf{v}$ là $\left(\tfrac{3}{5}, \tfrac{4}{5}\right)$. Thử lại: $\tfrac{9}{25} + \tfrac{16}{25} = 1$. Một vectơ có độ dài 10 cùng hướng đó là $10\left(\tfrac{3}{5}, \tfrac{4}{5}\right) = (6, 8)$.
:::

Các mũi tên xuất phát từ $O$ của mọi vectơ đơn vị đều kết thúc trên đường tròn tâm $O$ bán kính 1, gọi là [đường tròn đơn vị]{.idx} (@fig:coord-unit).

::: figure fig:coord-unit {fig=s23-coord-unit width=0.55}
Các vectơ đơn vị kết thúc trên đường tròn đơn vị. Các vectơ $(4, 3)$ và $(-1, 2)$ co lại thành các vectơ đơn vị $(0.8, 0.6)$ và $(-1/\sqrt{5}, 2/\sqrt{5})$ cùng hướng với chúng.
:::

## Độ dài và hướng

Một vectơ đơn vị tạo với trục $x$ một góc $\theta$, đo ngược chiều kim đồng hồ, thì kết thúc tại điểm $(\cos\theta, \sin\theta)$ của đường tròn đơn vị. Vậy một vectơ có độ dài $r$ theo hướng đó là
$$ \mathbf{v} = r \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix} = \begin{bmatrix} r\cos\theta \\ r\sin\theta \end{bmatrix}. $$ {#eq:coord-polar}
Trong vật lý và trong hàng hải, người ta thường cho một vectơ bằng độ dài và hướng của nó, và @eq:coord-polar chuyển cách cho đó thành các thành phần.

::: example ex:coord-two-forces
Hai sợi dây kéo một cái cột. Sợi thứ nhất kéo với lực 10 N theo hướng hợp với trục $x$ một góc $30^\circ$ về phía trên, sợi thứ hai kéo với lực 8 N theo hướng $120^\circ$. Tìm hợp lực.

Theo @eq:coord-polar, các lực là
$$ \mathbf{F}_1 = 10\begin{bmatrix} \cos 30^\circ \\ \sin 30^\circ \end{bmatrix} \approx \begin{bmatrix} 8.66 \\ 5 \end{bmatrix}, \qquad \mathbf{F}_2 = 8\begin{bmatrix} \cos 120^\circ \\ \sin 120^\circ \end{bmatrix} \approx \begin{bmatrix} -4 \\ 6.93 \end{bmatrix}. $$
Hợp lực là $\mathbf{F}_1 + \mathbf{F}_2 \approx (4.66, 11.93)$, có độ lớn $\sqrt{4.66^2 + 11.93^2} \approx 12.8$ N. Hai hướng lệch nhau $90^\circ$, nên định lý Pythagoras cho cùng độ dài đó: $\sqrt{10^2 + 8^2} = \sqrt{164} \approx 12.8$. @fig:coord-angle vẽ các lực.
:::

::: figure fig:coord-angle {fig=s23-coord-angle width=0.55}
Các lực trong @ex:coord-two-forces. Mỗi lực có các thành phần $r\cos\theta$ và $r\sin\theta$. Hợp lực là đường chéo của hình chữ nhật dựng trên hai lực.
:::

Để đi ngược lại, từ thành phần sang độ dài và hướng, hãy dùng @eq:coord-length để tìm $r$, rồi tìm $\theta$ từ $\cos\theta = a/r$ và $\sin\theta = b/r$. Chương 8 nghiên cứu kỹ góc này, vì nó đóng vai trò chính đối với số phức.

::: pitfall pit:coord-length-sum (Độ dài không phải là tổng các thành phần)
$\lVert (3, 4) \rVert$ bằng 5, không phải $3 + 4 = 7$. Cũng vậy, $\sqrt{a^2 + b^2}$ không bằng $a + b$: hãy thử với $a = 3$ và $b = 4$. Và một thành phần âm được tính qua bình phương của nó: $\lVert (-6, 8) \rVert = \sqrt{36 + 64} = 10$, không phải $\sqrt{-36 + 64}$.
:::

::: check chk:coord-length
1. Tìm $\lVert (-5, 12) \rVert$ và khoảng cách giữa $(2, 7)$ và $(-1, 3)$.
2. Tìm vectơ đơn vị cùng hướng với $(1, -1)$.
3. Viết theo thành phần vectơ có độ dài 6 theo hướng $60^\circ$.
:::
