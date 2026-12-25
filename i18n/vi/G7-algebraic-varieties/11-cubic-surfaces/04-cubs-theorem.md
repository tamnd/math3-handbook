---
title: "Định lý"
source: content/G7-algebraic-varieties/11-cubic-surfaces/04-cubs-theorem.md
source_hash: "79774697"
translator: agent
reviewed_by: ""
---

## Ba và ba lần tám

Bây giờ con số $27$ chỉ là một phép đếm ngắn. Ta chỉ cần nhìn vào một mặt phẳng (@fig:cubs-count).

::: theorem thm:cubs-27 (27 đường thẳng) {lean="none: Mathlib has no lines on smooth cubic surfaces with their count; the Lean files only check the configuration of the 27 lines"}
Mọi mặt bậc ba trơn trong $\mathbb{P}^3$ trên một trường đóng đại số chứa đúng $27$ đường thẳng. Điều này đúng trong mọi đặc số.
:::

::: proof
Cho $S$ là một mặt bậc ba trơn. Theo @thm:grsm-lines-surfaces nó chứa một đường thẳng. Theo @thm:cubs-five-planes đường thẳng này nằm trong một mặt phẳng tiếp xúc tại ba điểm $H$. Gọi $l_1, l_2, l_3$ là ba đường thẳng trong $S \cap H$.

Cho $m$ là một đường thẳng khác của $S$. Theo phần 2 của @prop:cubs-plane-sections, $m \not\subset H$. Vậy $m$ cắt $H$ tại một điểm $p$. Điểm này thuộc $S \cap H$, nên nó nằm trên một trong các đường thẳng $l_1, l_2, l_3$. Nó không nằm trên hai đường trong số đó. Nếu không thì hai đường này và $m$ là ba đường thẳng của $S$ đi qua $p$. Theo @prop:cubs-three-lines chúng nằm trong một mặt phẳng, và mặt phẳng này là $H$. Nhưng $m \not\subset H$.

Vậy mỗi đường thẳng của $S$ ở ngoài $H$ cắt đúng một trong ba đường $l_1$, $l_2$, $l_3$. Theo @thm:cubs-five-planes đường thẳng $l_i$ cắt đúng mười đường khác. Hai đường trong số đó nằm trong $H$, còn $8$ đường kia thì không. Do đó số tất cả các đường thẳng là
$$ 3 + 8 + 8 + 8 = 27 . $$ {#eq:cubs-count}
:::

::: figure fig:cubs-count {fig=g7-cubs-count width=0.72}
Phép đếm trong chứng minh của @thm:cubs-27. Hình tam giác là một mặt phẳng tiếp xúc tại ba điểm với ba đường thẳng của nó. Mỗi đường thẳng khác của mặt cắt đúng một cạnh, và mỗi cạnh cắt tám đường trong số đó.
:::

Chứng minh không tìm ra phương trình của các đường thẳng, nhưng nó cho một cách để tính chúng. Từ một đường thẳng, các không điểm của một dạng bậc $5$ cho mười đường khác, và ba bước như vậy cho tất cả. Các đường thẳng này là **hai mươi bảy đường thẳng trên một mặt bậc ba**.

Mặt phải trơn. Mặt $xyz = w^3$ có ba đường thẳng (@ex:grsm-three-lines), và mặt Cayley trong @sec:cubs-real có chín đường. Một mặt nón trên một đường bậc ba chứa vô hạn đường thẳng. Trường phải đóng đại số: trên $\mathbb{R}$ mặt Fermat có ba đường thẳng.

::: corollary cor:cubs-skew (Các đường thẳng chéo nhau) {lean="none: the Lean files state the configuration of the 27 lines, but its identification with the lines of a smooth cubic surface needs the 27 lines theorem, which is not there"}
Cho $l$ là một đường thẳng trên một mặt bậc ba trơn $S$. Có đúng $16$ đường thẳng của $S$ không cắt $l$. Nói riêng, $S$ chứa hai đường thẳng chéo nhau.
:::

::: proof
Có $27$ đường thẳng. Một đường là $l$, và mười đường khác cắt $l$. Vậy $27 - 1 - 10 = 16$ đường còn lại không cắt nó.
:::

::: example ex:cubs-fermat-ten (Đếm trên mặt Fermat)
Đường thẳng $x + y = z + w = 0$ cắt đường thẳng $x + \omega y = z + \omega'w = 0$ khi và chỉ khi $\omega = 1$ hoặc $\omega' = 1$. Điều này cho $4$ đường thẳng của cùng cách ghép. Bây giờ xét đường thẳng $x + \omega z = y + \omega'w = 0$. Một điểm chung $[s : -s : t : -t]$ thỏa mãn $s = -\omega t$ và $s = -\omega't$. Vậy hai đường thẳng cắt nhau khi và chỉ khi $\omega = \omega'$, và điều này cho $3$ đường thẳng. Tương tự, cách ghép thứ ba cho $3$ đường thẳng. Tổng là $4 + 3 + 3 = 10$, đúng như định lý nói.
:::

::: check chk:cubs-theorem
1. Chứng minh dùng tính trơn của $S$ ở đâu?
2. Cho $k = \mathbb{C}$, và cho $F$ có các hệ số thực. Chứng minh rằng số các đường thẳng thực của $S$ là số lẻ.
3. Trong $27$ đường thẳng, cho hai đường $l_1$ và $l_2$ cắt nhau. Có bao nhiêu đường không cắt đường nào trong hai đường này?
:::
