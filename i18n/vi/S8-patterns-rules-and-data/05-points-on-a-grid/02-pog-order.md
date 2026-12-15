---
title: Thứ tự là quan trọng
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/02-pog-order.md
source_hash: "13071f90"
translator: agent
reviewed_by: ""
---

Kim đánh dấu các điểm $(1, 4)$ và $(4, 1)$. Cả hai đều dùng các số 1 và 4, nhưng @fig:pog-swap cho thấy chúng cách xa nhau. Điểm thứ nhất ở sang ngang 1 và lên 4. Điểm thứ hai ở sang ngang 4 và lên 1.

::: figure fig:pog-swap {fig=s8-pog-swap width=0.8}
Các điểm $(1, 4)$ và $(4, 1)$ dùng cùng các số nhưng theo thứ tự khác nhau. Chúng là hai điểm khác nhau.
:::

::: proposition prop:pog-one-pair (Một điểm, một cặp số)
Mỗi điểm nơi các đường kẻ của lưới cắt nhau có đúng một cặp tọa độ. Hai cặp số chỉ cùng một điểm chỉ khi tọa độ thứ nhất của chúng bằng nhau và tọa độ thứ hai của chúng bằng nhau.
:::

::: proof (Vì sao lại như vậy)
Tọa độ thứ nhất cho biết điểm nằm trên đường kẻ đi lên nào. Tọa độ thứ hai cho biết điểm nằm trên đường kẻ nằm ngang nào. Một đường kẻ đi lên và một đường kẻ nằm ngang cắt nhau tại đúng một điểm. Vậy một cặp số cho một điểm. Nếu các tọa độ thứ nhất khác nhau, thì hai điểm nằm trên hai đường kẻ đi lên khác nhau, nên chúng là hai điểm khác nhau. Điều này cũng đúng với các tọa độ thứ hai.
:::

::: example ex:pog-same (Khi thứ tự không quan trọng)
Đổi chỗ hai số của $(3, 3)$, bạn lại được $(3, 3)$: cùng một điểm. Theo @prop:pog-one-pair, việc đổi chỗ cho cùng một điểm chỉ khi hai số bằng nhau.
:::

::: pitfall pit:pog-up-first (Đi lên trước)
Ben đánh dấu $(2, 5)$. Bạn ấy đi lên 2 rồi sang ngang 5, và rơi vào điểm $(5, 2)$. Hãy luôn đi sang ngang trước. Số thứ nhất là để đi sang ngang.
:::

Có những điểm nằm trên hai tia số. @fig:pog-edges cho thấy ba điểm như thế. Một điểm trên tia số ở dưới đã đi lên 0, nên tọa độ thứ hai của nó là 0, như $(4, 0)$. Một điểm trên tia số bên trái đã đi sang ngang 0, nên tọa độ thứ nhất của nó là 0, như $(0, 3)$. Gốc tọa độ là $(0, 0)$.

::: figure fig:pog-edges {fig=s8-pog-edges width=0.8}
Các điểm trên hai tia số: $(4, 0)$ trên tia số ở dưới, $(0, 3)$ trên tia số bên trái, và gốc tọa độ $(0, 0)$.
:::

::: check chk:pog-order
1. Đánh dấu $(2, 6)$ và $(6, 2)$. Theo chiều ngang, chúng cách nhau bao nhiêu ô?
2. Điểm $(5, 0)$ nằm trên tia số ở dưới hay trên tia số bên trái?
3. Lan nói: “$(3, 7)$ và $(7, 3)$ là cùng một điểm, vì chúng có cùng các số.” Bạn ấy nói đúng không? Hãy giải thích.
:::
