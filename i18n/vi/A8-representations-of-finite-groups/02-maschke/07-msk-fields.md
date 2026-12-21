---
title: "Khi trường có ảnh hưởng"
source: content/A8-representations-of-finite-groups/02-maschke/07-msk-fields.md
source_hash: "baf8aa15"
translator: agent
reviewed_by: ""
---

Định lý Maschke đúng trên mọi trường có đặc số không chia hết $|G|$. Nhưng các mảnh bất khả quy phụ thuộc vào trường, và trên $\mathbb{F}_p$ với $p \mid |G|$ thì định lý không còn đúng.

Phép quay $r$ một góc $120^\circ$ cho một biểu diễn của $C_3$ trên $\mathbb{R}^2$. Đa thức đặc trưng $x^2 + x + 1$ của nó không có nghiệm thực, nên $r$ không có đường thẳng riêng thực nào, và $\mathbb{R}^2$ bất khả quy trên $\mathbb{R}$. Trên $\mathbb{C}$, các nghiệm $\omega$ và $\omega^2$ cho hai đường thẳng bất biến, được sinh bởi $(1, -i)$ và $(1, i)$, như @fig:msk-real-complex cho thấy. Đa thức $x^2 + x + 1$ cũng bất khả quy trên $\mathbb{Q}$, nên ma trận nguyên $\begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ cho một biểu diễn bất khả quy bậc $2$ của $C_3$ trên $\mathbb{Q}$. Theo định lý phần dư Trung Hoa, $\mathbb{Q}[C_3] \cong \mathbb{Q}[x]/(x^3 - 1) \cong \mathbb{Q} \times \mathbb{Q}(\omega)$, và mặt phẳng này là nhân tử $\mathbb{Q}(\omega)$.

::: figure fig:msk-real-complex {fig=a8-msk-real-complex width=0.95}
Bên trái: phép quay một góc $120^\circ$ làm dịch chuyển mọi đường thẳng của $\mathbb{R}^2$. Bên phải: trên $\mathbb{C}$ nó có các trị riêng $\omega$ và $\omega^2$ trên đường tròn đơn vị, với các vectơ riêng $(1, -i)$ và $(1, i)$.
:::

Bây giờ lấy mặt phẳng của tam giác, với các ma trận nguyên của $S_3$, trên các trường có đặc số khác nhau. @fig:msk-fields liệt kê các câu trả lời.

- Đặc số $0$: $k[S_3] \cong k \times k \times M_2(k)$ với $k = \mathbb{Q}, \mathbb{R}, \mathbb{C}$ (A6, @prop:artw-cs3), và mặt phẳng bất khả quy trên mỗi trường đó.
- $\mathbb{F}_5$ và $\mathbb{F}_7$: $p \nmid 6$, nên $k[S_3]$ nửa đơn. Duyệt qua mọi đường thẳng cho thấy mặt phẳng không có đường thẳng bất biến nào.
- $\mathbb{F}_2$: $2 \mid 6$, nên $\mathbb{F}_2[S_3]$ không nửa đơn theo @prop:msk-converse. Biểu diễn dấu trùng với biểu diễn tầm thường, vì $-1 = 1$. Mặt phẳng không có đường thẳng bất biến nào.
- $\mathbb{F}_3$: vectơ $v_1 - v_2$ được $r$ giữ cố định, vì $r(v_1 - v_2) = v_2 - v_3 = v_1 + 2v_2 = v_1 - v_2$. Mỗi phép phản xạ gửi nó tới vectơ đối của nó, nên đường thẳng của nó là biểu diễn dấu. Đó là đường thẳng bất biến duy nhất, nên nó không có phần bù bất biến. Trên $\mathbb{F}_3$, mặt phẳng này không phải là $V_0$: trong $V_0$, đường thẳng bất biến là đường thẳng của $(1, 1, 1)$, và nó là tầm thường.

::: figure fig:msk-fields {fig=a8-msk-fields width=0.95}
Mặt phẳng của $S_3$ trên một trường đặc số $p$. Với $p = 0, 5, 7$, đại số $k[S_3]$ nửa đơn và mặt phẳng bất khả quy. Với $p = 2$, biểu diễn dấu trùng với biểu diễn tầm thường; với $p = 3$, mặt phẳng có một đường thẳng bất biến không có phần bù.
:::

Còn lại hai câu hỏi. Trên $\mathbb{R}$, một biểu diễn bất khả quy có thể có $\operatorname{End}_G$ bằng $\mathbb{R}$, $\mathbb{C}$ hoặc đại số quaternion; Chương 10 phân biệt chúng bằng một phép thử trên các đặc trưng. Khi $p$ chia hết $|G|$, các biểu diễn trên $\mathbb{F}_p$ không nhất thiết tách được, và Chương 11 có cái nhìn đầu tiên về chúng.

::: check chk:msk-fields
1. Phép quay một góc $90^\circ$ có bất khả quy trên $\mathbb{R}$ không? Trên $\mathbb{C}$ thì sao?
2. Trên $\mathbb{F}_3$, $s_3$ giữ cố định những vectơ nào của mặt phẳng?
3. Trên $\mathbb{F}_3$, biểu diễn dấu của $S_3$ có khác biểu diễn tầm thường không?
:::
