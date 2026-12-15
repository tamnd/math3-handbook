---
title: Các hình trên lưới ô vuông
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/03-pog-shapes.md
source_hash: "1fb57b89"
translator: agent
reviewed_by: ""
---

Lan đánh dấu bốn điểm: $(1, 1)$, $(5, 1)$, $(5, 3)$ và $(1, 3)$. Bạn ấy nối chúng theo thứ tự này, rồi nối điểm cuối với điểm đầu. Bạn ấy được một hình chữ nhật, như @fig:pog-shapes (a) cho thấy.

::: figure fig:pog-shapes {fig=s8-pog-shapes width=1}
(a) Hình chữ nhật có các đỉnh $(1, 1)$, $(5, 1)$, $(5, 3)$ và $(1, 3)$. Cạnh đáy của nó dài $5 - 1 = 4$, và cạnh bên trái dài $3 - 1 = 2$. (b) Ba đỉnh của một hình vuông. Đỉnh thứ tư ở đâu?
:::

Cạnh đáy dài bao nhiêu? Hai đầu $(1, 1)$ và $(5, 1)$ của nó có cùng tọa độ thứ hai, nên cạnh đó chạy thẳng theo chiều ngang. Nó bắt đầu ở sang ngang 1 và kết thúc ở sang ngang 5, nên nó dài $5 - 1 = 4$ ô. Cạnh bên trái đi từ $(1, 1)$ lên tới $(1, 3)$, nên nó dài $3 - 1 = 2$ ô.

::: proposition prop:pog-length (Các cạnh nằm ngang và đi lên)
Hai điểm có cùng tọa độ thứ hai nằm trên một đường kẻ nằm ngang. Khoảng cách giữa chúng bằng tọa độ thứ nhất lớn hơn trừ đi tọa độ thứ nhất nhỏ hơn. Tương tự, hai điểm có cùng tọa độ thứ nhất nằm trên một đường kẻ đi lên, và khoảng cách giữa chúng là hiệu của hai tọa độ thứ hai.
:::

::: proof (Vì sao lại như vậy)
Hai điểm ở cùng một độ cao. Vì vậy bạn có thể đi từ điểm này tới điểm kia dọc theo một đường kẻ của lưới, mỗi lần một ô. Mỗi ô làm tọa độ thứ nhất tăng 1. Vậy số ô bằng hiệu của hai tọa độ thứ nhất.
:::

::: example ex:pog-area (Diện tích của hình chữ nhật)
Hình chữ nhật của Lan dài 4 ô và cao 2 ô. Diện tích của nó là $4 \times 2 = 8$ ô vuông, và chu vi của nó là $4 + 2 + 4 + 2 = 12$ đơn vị.
:::

::: example ex:pog-fourth (Đỉnh thứ tư)
Ở @fig:pog-shapes (b), một hình vuông có các đỉnh $(2, 1)$, $(4, 1)$ và $(4, 3)$. Cạnh đáy dài $4 - 2 = 2$. Vậy cạnh bên trái đi lên 2 từ $(2, 1)$, và đỉnh thứ tư là $(2, 3)$.
:::

::: pitfall pit:pog-count-points (Đếm các ô, không đếm các điểm)
Từ $(1, 1)$ tới $(5, 1)$, Ben đếm các điểm 1, 2, 3, 4, 5 và nói rằng cạnh đó dài 5. Có 5 điểm nhưng chỉ có 4 ô ở giữa chúng. Hãy đếm các ô, hoặc làm phép trừ: $5 - 1 = 4$.
:::

::: check chk:pog-shapes
1. Đánh dấu $(2, 2)$, $(7, 2)$, $(7, 5)$ và $(2, 5)$, rồi nối chúng theo thứ tự. Bạn được hình gì? Hãy tìm diện tích của nó.
2. Hai điểm $(3, 6)$ và $(3, 1)$ cách nhau bao xa?
3. Một hình chữ nhật có các đỉnh $(0, 0)$, $(6, 0)$ và $(6, 4)$. Hãy tìm đỉnh thứ tư của nó.
:::
