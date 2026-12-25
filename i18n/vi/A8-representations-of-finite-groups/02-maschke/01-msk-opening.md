---
title: "Một phép trượt không tách được"
source: content/A8-representations-of-finite-groups/02-maschke/01-msk-opening.md
source_hash: "162ad18f"
translator: agent
reviewed_by: ""
---

Một biểu diễn con $W$ của $V$ có một phần bù bất biến khi $V = W \oplus U$ với một biểu diễn con $U$ nào đó.

## Phép đổi chỗ trên các số thực

Cho $C_2 = \{1, s\}$ tác động lên $\mathbb{R}^2$ bởi $s(x, y) = (y, x)$. Đường thẳng $W$ của $(1, 1)$ là một biểu diễn con. Để tìm một phần bù, hãy bắt đầu từ một phép chiếu bất kỳ lên $W$, chẳng hạn $\pi(x, y) = (x, x)$. Ảnh của nó là $W$, và $\pi$ là ánh xạ đồng nhất trên $W$, nhưng hạt nhân của nó là trục $y$, và $s$ đưa trục này thành trục $x$. Vậy $\pi$ không phải là một ánh xạ đan xen: $s\pi \neq \pi s$. Bây giờ hãy lấy trung bình của $\pi$ trên nhóm:
$$ \bar{\pi} = \tfrac{1}{2}\left(\pi + s\pi s^{-1}\right), \qquad s\pi s^{-1}(x, y) = s\pi(y, x) = (y, y), \qquad \bar{\pi}(x, y) = \left(\tfrac{x + y}{2}, \tfrac{x + y}{2}\right) . $$
Ánh xạ $\bar{\pi}$ có ba tính chất. Ảnh của nó là $W$. Nó là ánh xạ đồng nhất trên $W$, vì cả $\pi$ và $s\pi s^{-1}$ đều như vậy. Và nó giao hoán với $s$, vì $s\bar{\pi}s^{-1} = \tfrac{1}{2}(s\pi s^{-1} + \pi) = \bar{\pi}$. Vậy $\bar{\pi}$ là một phép chiếu lên $W$ và là một ánh xạ đan xen, và hạt nhân của nó, tức đường thẳng $U$ của $(1, -1)$, là một biểu diễn con theo @prop:rgal-kernel-image. Do đó $\mathbb{R}^2 = W \oplus U$.

## Phép trượt trên trường có hai phần tử

Cho $C_2 = \{1, g\}$ tác động lên $\mathbb{F}_2^2$ bởi phép trượt $g \mapsto A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, và gọi $W$ là đường thẳng của $e_1$. Mọi phép chiếu lên $W$ đều có dạng $\pi(x, y) = (x + cy, 0)$ với một $c \in \mathbb{F}_2$ nào đó. Vì $A^{-1} = A$,
$$ A\pi A^{-1}(x, y) = A\pi(x + y, y) = (x + y + cy, 0), \qquad \pi + A\pi A^{-1} = \begin{pmatrix} 2 & 1 + 2c \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} . $$
Tổng này giao hoán với $A$, nhưng trên $W$ nó bằng $2 = 0$ nhân ánh xạ đồng nhất, nên nó triệt tiêu $W$ thay vì giữ nguyên không gian đó. Trên $\mathbb{R}$, ta đã chia tổng cho $2 = |C_2|$. Trong $\mathbb{F}_2$, ta không thể chia cho $2$. Đây không phải là thất bại của phương pháp: theo @sec:rgal-small, không tồn tại phần bù bất biến nào của $W$. Tổng các liên hợp của một phép chiếu bằng $|G|$ nhân ánh xạ đồng nhất trên $W$, và cả chương xoay quanh câu hỏi $|G|$ có khả nghịch trong $k$ hay không.

## Các biểu diễn hoàn toàn khả quy

::: definition def:msk-completely-reducible (Biểu diễn hoàn toàn khả quy)
Một biểu diễn $V$ của $G$ trên $k$ là **hoàn toàn khả quy** khi nó là một tổng trực tiếp $V = V_1 \oplus \dots \oplus V_m$ của các biểu diễn con bất khả quy. Biểu diễn không chính là tổng rỗng.
:::

::: lean def:msk-completely-reducible
:::

Theo @thm:rgal-modules, một biểu diễn là một $k[G]$-môđun, và $V$ hoàn toàn khả quy đúng khi môđun này nửa đơn. Vậy A6, @thm:ssm-equivalent, áp dụng được: $V$ hoàn toàn khả quy đúng khi mọi biểu diễn con của $V$ đều có một phần bù bất biến. Phép đổi chỗ là hoàn toàn khả quy, vì $\mathbb{R}^2 = W \oplus U$. Phép trượt trên $\mathbb{F}_2$ thì không, vì biểu diễn con bất khả quy duy nhất của nó là $W$, và $W \neq \mathbb{F}_2^2$. Một biểu diễn con và một biểu diễn thương của một biểu diễn hoàn toàn khả quy cũng hoàn toàn khả quy, theo A6, @prop:ssm-sub-quotient.

## Phép trượt như một môđun trên vành đa thức

Nhóm $C_2$ là nhóm cyclic, nên một biểu diễn của $C_2$ là một ma trận $A$ với $A^2 = I$. A4 nghiên cứu một ma trận thông qua môđun $V_A$ trên $k[x]$, với $f \cdot v = f(A)v$ (A4, @def:canf-module-of-operator). Đa thức $x^2 - 1$ triệt tiêu $V_A$, và $k[C_2] \cong k[x]/(x^2 - 1)$.

- Với phép đổi chỗ trên $\mathbb{R}$, $x^2 - 1 = (x - 1)(x + 1)$ có hai nghiệm phân biệt, và $V_s \cong \mathbb{R}[x]/(x - 1) \oplus \mathbb{R}[x]/(x + 1)$. Đây là các đường thẳng $W$ và $U$.
- Với phép trượt trên $\mathbb{F}_2$, $x^2 - 1 = (x + 1)^2$. Vectơ $e_2$ sinh ra $V_A$, vì $(A + I)e_2 = e_1$, nên $V_A \cong \mathbb{F}_2[x]/((x + 1)^2)$. Đây là một ước sơ cấp theo dạng của A4, @thm:snf-elementary. Môđun này không phân tích được, nhưng nó không đơn.

Vậy với các nhóm cyclic, định lý cấu trúc của A4, Chương 9, đã thấy được sự khác biệt. Với một nhóm không cyclic, một biểu diễn không phải là một ma trận duy nhất, và khi $G$ không abel thì $k[G]$ thậm chí không giao hoán. Định lý Maschke thay thế vai trò đó: nó không mô tả mọi môđun, nhưng nó nói rằng mọi môđun đều nửa đơn khi đặc số không chia hết $|G|$.

::: check chk:msk-opening
1. Với phép đổi chỗ, hãy lấy trung bình của phép chiếu $\pi(x, y) = (y, y)$ lên $W$. Bạn có được cùng $\bar{\pi}$ không?
2. Trên $\mathbb{F}_3$, phép trượt $A$ có cấp $3$. Tổng $\pi + A\pi A^{-1} + A^2\pi A^{-2}$ là ánh xạ đồng nhất trên $W$, hay bằng $0$?
3. Biểu diễn $g \mapsto -1$ của $C_2$ trên $\mathbb{R}$ có hoàn toàn khả quy không?
:::
