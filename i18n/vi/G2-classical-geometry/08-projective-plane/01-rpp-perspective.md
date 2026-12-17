---
title: Hình vẽ phối cảnh
source: content/G2-classical-geometry/08-projective-plane/01-rpp-perspective.md
source_hash: "6863db64"
translator: agent
reviewed_by: ""
---

Một họa sĩ nhìn một sàn nhà phẳng qua một ô cửa sổ. Mỗi điểm $X$ của sàn được vẽ tại điểm mà tia từ mắt đến $X$ cắt cửa sổ. Quy tắc này biến một đường thẳng $\ell$ của sàn thành một đường thẳng của cửa sổ. Các tia từ mắt đến các điểm của $\ell$ lấp đầy một mặt phẳng, và mặt phẳng này cắt cửa sổ theo một đường thẳng.

Hai đường thẳng song song $\ell$ và $m$ của sàn cho hai mặt phẳng qua mắt. Các mặt phẳng này gặp nhau theo một đường thẳng qua mắt, và đường thẳng này song song với $\ell$ và $m$. Nó nằm ngang, nên nó cắt cửa sổ ở độ cao của mắt. Điểm đó được vẽ, nhưng không điểm nào của sàn được biến thành nó. Nó là điểm tụ của lớp các đường thẳng song song với $\ell$. Các điểm tụ của mọi lớp đường song song nằm trên một đường thẳng của cửa sổ, đường chân trời, như trong @fig:rpp-opening.

## Điểm ở vô cực

Ta thêm các điểm tụ vào chính mặt phẳng. Nhắc lại từ @sec:hax-incidence rằng hai đường thẳng của một mặt phẳng song song khi chúng trùng nhau hoặc không có điểm chung. Trong một mặt phẳng afin, quan hệ này là một quan hệ tương đương, như chứng minh của @prop:hax-finite-affine-counts cho thấy.

::: definition def:rpp-point-at-infinity (Điểm ở vô cực)
Cho $A$ là một mặt phẳng afin. Một **điểm ở vô cực** của $A$ là một lớp các đường thẳng song song của $A$. **Đường thẳng ở vô cực** là tập mọi điểm ở vô cực. Mặt phẳng mở rộng $\bar{A}$ có các điểm là các điểm của $A$ và các điểm ở vô cực. Các đường thẳng của nó là đường thẳng ở vô cực và, với mỗi đường thẳng $\ell$ của $A$, tập $\bar{\ell}$ gồm các điểm của $\ell$ cùng với lớp của $\ell$.
:::

Vậy mỗi đường thẳng $\ell$ của $A$ nhận một điểm mới, phương của nó, và các đường thẳng song song nhận cùng một điểm mới. Hai đường thẳng $\bar{\ell}$ và $\bar{m}$ trước đây song song nay gặp nhau tại điểm chung ở vô cực của chúng. Hai đường thẳng đã gặp nhau tại một điểm của $A$ có các phương khác nhau, nên chúng vẫn gặp nhau tại đúng một điểm. Mỗi đường thẳng $\bar{\ell}$ gặp đường thẳng ở vô cực tại lớp của $\ell$. Trong $\bar{A}$, hai đường thẳng phân biệt bất kỳ gặp nhau tại đúng một điểm. Ta chứng minh điều này bằng các tiên đề trong @thm:rpp-affine-completion.

::: example ex:rpp-slope (Điểm ở vô cực của một đường thẳng)
Trong $\mathbb{R}^2$, một lớp đường thẳng song song được xác định bởi một hệ số góc $m$, hoặc bởi phương thẳng đứng. Các đường thẳng $y = 2x + 1$ và $y = 2x - 3$ có chung điểm ở vô cực với hệ số góc $2$. Đường thẳng ở vô cực của $\mathbb{R}^2$ có một điểm ứng với mỗi số thực $m$ và thêm một điểm cho các đường thẳng thẳng đứng.
:::

## Các đường thẳng qua gốc

Cửa sổ cho một mô hình của mặt phẳng mở rộng. Đặt mắt tại gốc $O$ của $\mathbb{R}^3$, và cho cửa sổ là mặt phẳng $z = 1$, như trong @fig:rpp-lines-through-origin. Mỗi điểm $(x, y)$ của $\mathbb{R}^2$ nằm tại điểm $(x, y, 1)$ của cửa sổ, và đường thẳng qua $O$ và $(x, y, 1)$ xác định nó. Một đường thẳng $ax + by + c = 0$ của cửa sổ nằm trong mặt phẳng $ax + by + cz = 0$ qua $O$.

::: figure fig:rpp-lines-through-origin {fig=g2-rpp-lines-through-origin width=0.6}
Các đường thẳng qua $O$ gặp mặt phẳng $z = 1$ ứng với các điểm của nó, chẳng hạn $P$ và $Q$. Mặt phẳng qua $O$, $P$ và $Q$ cắt $z = 1$ theo đường thẳng $PQ$. Đường thẳng nằm ngang qua $O$, vẽ nét đứt, không gặp $z = 1$ ở đâu cả. Nó đại diện cho một điểm ở vô cực.
:::

Các đường thẳng qua $O$ nằm trong mặt phẳng $z = 0$ không gặp cửa sổ ở đâu cả. Đường thẳng qua $O$ theo phương $(u, v, 0)$ nằm trong mỗi mặt phẳng $ax + by + cz = 0$ với $au + bv = 0$. Các mặt phẳng này, trừ $z = 0$, cắt cửa sổ theo các đường thẳng có phương $(u, v)$. Vậy đường thẳng nằm ngang qua $O$ theo phương $(u, v, 0)$ đóng vai trò điểm ở vô cực của các đường thẳng có phương này. Mặt phẳng $z = 0$ chứa mọi đường thẳng nằm ngang, và nó đóng vai trò đường thẳng ở vô cực.

Vậy mặt phẳng mở rộng của $\mathbb{R}^2$ là tập các đường thẳng qua $O$ trong $\mathbb{R}^3$, với các mặt phẳng qua $O$ làm các đường thẳng của nó. @sec:rpp-homogeneous dựng mô hình này trên mỗi trường.

::: check chk:rpp-perspective
1. Điểm ở vô cực nào nằm trên đường thẳng $3x - y = 7$ của $\mathbb{R}^2$? Những đường thẳng nào có dạng $y = mx + b$ đi qua nó?
2. Đường thẳng nào qua $O$ trong $\mathbb{R}^3$ ứng với điểm $(2, -1)$ của $\mathbb{R}^2$? Mặt phẳng nào qua $O$ ứng với đường thẳng $x + y = 1$?
3. Trong mô hình các đường thẳng qua $O$, điểm nào là điểm chung của các đường thẳng $x = 0$ và $x = 1$ của $\mathbb{R}^2$?
:::
