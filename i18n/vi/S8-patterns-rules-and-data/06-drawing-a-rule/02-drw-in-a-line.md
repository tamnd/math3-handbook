---
title: Các điểm nằm trên một đường thẳng
source: content/S8-patterns-rules-and-data/06-drawing-a-rule/02-drw-in-a-line.md
source_hash: "78851bc8"
translator: agent
reviewed_by: ""
---

Vì sao các điểm của $3n + 1$ nằm trên một đường thẳng? Hãy đi từ mỗi điểm tới điểm tiếp theo. @fig:drw-stairs cho thấy đường đi đó. Từ $(1, 4)$ tới $(2, 7)$, bạn đi sang ngang 1 và lên 3. Từ $(2, 7)$ tới $(3, 10)$, bạn lại đi sang ngang 1 và lên 3. Mọi bước của đường đi đều như nhau.

::: figure fig:drw-stairs {fig=s8-drw-stairs width=0.8}
Các điểm của $3n + 1$ với một cái cầu thang giữa chúng. Mỗi bậc đi sang ngang 1 và lên 3, nên mọi bậc đều như nhau, và các điểm nằm trên một đường thẳng.
:::

::: proposition prop:drw-stairs (Mỗi lần cùng một bậc)
Xét quy tắc “$\times d$, rồi $+ c$”. Đánh dấu các điểm của nó với các đầu vào 0, 1, 2, 3 và cứ thế. Từ mỗi điểm tới điểm tiếp theo, bạn đi sang ngang 1 và lên $d$. Vậy mọi bậc đều như nhau, và các điểm nằm trên một đường thẳng.
:::

::: proof (Vì sao lại như vậy)
Khi đầu vào tăng 1, đầu ra tăng $d$ (@prop:iro-goes-up). Vậy đường đi từ một điểm tới điểm tiếp theo là sang ngang 1 và lên $d$, với mọi điểm. Các bậc bằng nhau leo lên với cùng một độ nghiêng, nên đoạn thẳng từ một điểm tới điểm tiếp theo luôn hướng về cùng một phía. Các điểm nằm trên một đường thẳng.
:::

Số $d$ càng lớn thì các bậc càng cao, nên đường thẳng càng dốc. Số $c$ là đầu ra ứng với đầu vào 0. Nó cho biết đường thẳng gặp trục đi lên ở đâu.

::: example ex:drw-where-start (Đường thẳng bắt đầu ở đâu)
Với quy tắc $2n + 5$, đầu ra ứng với 0 là 5. Vậy đường thẳng gặp trục đi lên ở $(0, 5)$. Mỗi bậc đi sang ngang 1 và lên 2: các điểm tiếp theo là $(1, 7)$ và $(2, 9)$.
:::

Không phải quy tắc nào cũng cho một đường thẳng. Các số chính phương 1, 4, 9, 16 ở Chương 2 tăng 3, rồi 5, rồi 7. Các bậc của chúng ngày càng cao, nên các điểm của chúng cong lên, như @fig:drw-curve cho thấy.

::: figure fig:drw-curve {fig=s8-drw-curve width=0.8}
Các điểm của $3n + 1$ (chấm tròn) nằm trên một đường thẳng. Các điểm của các số chính phương (vòng tròn) leo lên 3, 5 và 7, và chúng cong lên.
:::

::: pitfall pit:drw-not-line (Một quy tắc không có dạng này)
Ben đánh dấu các điểm $(1, 1)$, $(2, 4)$, $(3, 9)$ và $(4, 16)$ rồi kẻ một đường thẳng qua hai điểm đầu. Các điểm còn lại không nằm trên đường thẳng đó. Hãy nhìn các bậc trước: nếu chúng không như nhau, thì các điểm không nằm trên một đường thẳng.
:::

::: check chk:drw-in-a-line
1. Đánh dấu các điểm của $2n + 1$ với các đầu vào từ 0 đến 4. Mỗi bậc cao bao nhiêu?
2. Đường thẳng của $4n + 3$ gặp trục đi lên ở đâu?
3. Một bảng có các đầu ra 2, 5, 9, 14 ứng với các đầu vào 1, 2, 3, 4. Các điểm của nó có nằm trên một đường thẳng không? Hãy giải thích.
:::
