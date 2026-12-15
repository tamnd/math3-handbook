---
title: Trượt các điểm và các hình
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/04-pog-move.md
source_hash: "f5ef128e"
translator: agent
reviewed_by: ""
---

Điểm của Kim ở $(2, 1)$. Bạn ấy trượt nó 3 ô sang phải và 2 ô lên trên. Nó dừng ở $(5, 3)$. Tọa độ thứ nhất tăng 3, và tọa độ thứ hai tăng 2.

::: proposition prop:pog-slide (Trượt một điểm)
Khi bạn trượt một điểm $a$ ô sang phải và $b$ ô lên trên, hãy cộng $a$ vào tọa độ thứ nhất và cộng $b$ vào tọa độ thứ hai của nó. Để trượt nó sang trái hoặc xuống dưới, hãy trừ thay cho cộng.
:::

::: proof (Vì sao lại như vậy)
Mỗi ô sang phải là thêm một bước theo chiều ngang, nên tọa độ thứ nhất tăng 1 cho mỗi ô: tất cả tăng $a$. Trượt sang phải không làm thay đổi độ cao. Tương tự, trượt lên trên cộng $b$ vào tọa độ thứ hai và không làm thay đổi tọa độ thứ nhất.
:::

Để trượt một hình, hãy trượt mỗi đỉnh của nó theo cùng một cách, rồi nối các đỉnh mới theo cùng thứ tự. @fig:pog-move cho thấy một hình tam giác được trượt 4 ô sang phải và 1 ô lên trên.

::: figure fig:pog-move {fig=s8-pog-move width=0.9}
Hình tam giác có các đỉnh $(1, 1)$, $(3, 1)$ và $(1, 4)$ trượt 4 sang phải và 1 lên trên. Các đỉnh mới của nó là $(5, 2)$, $(7, 2)$ và $(5, 5)$. Mỗi đỉnh di chuyển theo cùng một mũi tên.
:::

::: example ex:pog-slide-triangle (Trượt một hình tam giác)
Ở @fig:pog-move, đỉnh $(1, 1)$ đi tới $(1 + 4, 1 + 1) = (5, 2)$. Đỉnh $(3, 1)$ đi tới $(7, 2)$, và đỉnh $(1, 4)$ đi tới $(5, 5)$. Hình tam giác mới có cùng kích thước và hình dạng với hình cũ: trượt không làm một hình bị kéo giãn hay bị xoay.
:::

::: example ex:pog-slide-back (Trượt sang trái và xuống dưới)
Trượt điểm $(6, 5)$ 2 ô sang trái và 3 ô xuống dưới. Làm phép trừ: $(6 - 2, 5 - 3) = (4, 2)$.
:::

::: pitfall pit:pog-both-first (Cả hai số đều cộng vào tọa độ thứ nhất)
Để trượt $(2, 1)$ 3 sang phải và 2 lên trên, Ben cộng cả hai số vào tọa độ thứ nhất và được $(7, 1)$. Trượt lên trên làm thay đổi tọa độ thứ hai. Câu trả lời đúng là $(5, 3)$.
:::

::: check chk:pog-move
1. Trượt $(3, 4)$ 5 ô sang phải và 1 ô lên trên.
2. Trượt $(8, 6)$ 3 ô sang trái và 6 ô xuống dưới. Nó dừng ở đâu?
3. Một phép trượt đưa $(1, 2)$ tới $(4, 7)$. Cùng phép trượt đó đưa $(2, 2)$ tới đâu?
:::
