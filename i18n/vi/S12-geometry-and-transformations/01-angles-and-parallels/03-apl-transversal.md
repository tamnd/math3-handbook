---
title: "Một đường thẳng cắt hai đường thẳng"
source: content/S12-geometry-and-transformations/01-angles-and-parallels/03-apl-transversal.md
source_hash: "db8064be"
translator: agent
reviewed_by: ""
---

Đại lộ Dài trong @fig:apl-opening cắt hai phố. Nó tạo ra bốn góc tại mỗi giao lộ, tất cả là tám góc. Trước khi tìm số đo của chúng, ta đặt tên cho các cặp góc này. Các tên gọi chỉ cho biết vị trí của các góc.

## Cát tuyến và tám góc của nó

::: definition def:apl-transversal (Cát tuyến)
Một **cát tuyến** của hai đường thẳng là một đường thẳng cắt cả hai đường thẳng đó tại hai điểm khác nhau.
:::

Trong @fig:apl-eight, cát tuyến $t$ cắt đường thẳng $l$ tại $A$ và đường thẳng $m$ tại $B$. Ta đánh số bốn góc tại $A$ ngược chiều kim đồng hồ bắt đầu từ góc trên bên phải: $1$, $2$, $3$ và $4$. Ta đánh số bốn góc tại $B$ theo cùng cách đó: $5$, $6$, $7$ và $8$. Các góc $3$, $4$, $5$ và $6$ nằm giữa hai đường thẳng $l$ và $m$.

::: figure fig:apl-eight {fig=s12-apl-eight width=0.75}
Cát tuyến $t$ cắt $l$ tại $A$ và $m$ tại $B$ và tạo ra tám góc. Các đường thẳng $l$ và $m$ không song song: tên của các góc không cần hai đường thẳng song song.
:::

## Ba tên gọi cho các cặp góc

Mỗi tên gọi dưới đây dành cho một cặp góc có một góc tại $A$ và một góc tại $B$.

::: definition def:apl-corresponding (Góc đồng vị)
Hai góc tại hai giao điểm của một cát tuyến là hai **góc đồng vị** nếu chúng ở cùng một vị trí tại giao điểm của mình. Chúng nằm cùng phía đối với cát tuyến, và cùng phía đối với đường thẳng của mình.
:::

::: definition def:apl-alternate (Góc so le trong)
Hai góc tại hai giao điểm của một cát tuyến là hai **góc so le trong** nếu cả hai nằm giữa hai đường thẳng và chúng nằm ở hai phía khác nhau của cát tuyến.
:::

::: definition def:apl-co-interior (Góc trong cùng phía)
Hai góc tại hai giao điểm của một cát tuyến là hai **góc trong cùng phía** nếu cả hai nằm giữa hai đường thẳng và chúng nằm cùng phía đối với cát tuyến.
:::

Trong @fig:apl-eight, các cặp góc là:

- các góc đồng vị: $1$ và $5$, $2$ và $6$, $3$ và $7$, $4$ và $8$;
- các góc so le trong: $3$ và $5$, $4$ và $6$;
- các góc trong cùng phía: $3$ và $6$, $4$ và $5$.

Một số sách tiếng Anh gọi các góc so le trong là “alternate interior angles” và các góc trong cùng phía là “same-side interior angles”.

## Các hình chữ F, Z và C

Trong @fig:apl-shapes, cát tuyến và hai cạnh nằm dọc theo các đường thẳng tạo thành một chữ cái, và hai góc được đánh dấu nằm bên trong chữ đó.

- Các góc đồng vị nằm trong một chữ F. Hai cạnh đi cùng một hướng, và cả hai góc đều ở phía trên cạnh của mình.
- Các góc so le trong nằm trong một chữ Z. Hai cạnh đi theo hai hướng khác nhau, và các góc nằm ở hai góc của chữ Z.
- Các góc trong cùng phía nằm trong một chữ C. Hai cạnh đi cùng một hướng, và các góc nằm bên trong chữ C.

::: figure fig:apl-shapes {fig=s12-apl-shapes width=0.95}
(a) Các góc đồng vị trong một chữ F. (b) Các góc so le trong trong một chữ Z. (c) Các góc trong cùng phía trong một chữ C. Các chữ cái có thể bị xoay hoặc lật: một chữ Z có thể trông như một chữ S, và một chữ F có thể đứng lộn ngược.
:::

Một chữ cái giúp tìm ra một cặp góc, nhưng định nghĩa mới là điều quyết định. Khi bạn không chắc, hãy hỏi hai câu. Cả hai góc có nằm giữa hai đường thẳng không? Chúng có nằm cùng phía đối với cát tuyến không?

## Tên gọi không làm các góc bằng nhau

@fig:apl-not-parallel cho thấy hai lần một cát tuyến cắt hai đường thẳng. Ở (a), hai đường thẳng song song, và hai góc đồng vị đều bằng $60^\circ$. Ở (b), đường thẳng phía dưới được xoay đi một chút. Hai đường thẳng không còn song song, và các góc đồng vị là $60^\circ$ và $48^\circ$. Chúng vẫn là các góc đồng vị, nhưng chúng không bằng nhau.

::: figure fig:apl-not-parallel {fig=s12-apl-not-parallel width=0.85}
(a) Trên hai đường thẳng song song, các góc đồng vị bằng nhau. (b) Trên hai đường thẳng không song song, các góc đồng vị khác nhau.
:::

::: pitfall pit:apl-names-not-equal (Góc bằng nhau cần đường thẳng song song)
Một học sinh thấy một chữ Z trong hình và viết rằng hai góc bằng nhau. Chữ Z cho tên gọi là góc so le trong, nhưng nó không cho các góc bằng nhau. Các góc so le trong chỉ bằng nhau trên hai đường thẳng song song (@sec:apl-parallel-angles). Trước khi dùng các góc bằng nhau, hãy tìm các mũi tên đánh dấu đường thẳng song song, hoặc chữ “song song” trong câu hỏi.
:::

::: check chk:apl-transversal
1. Trong @fig:apl-eight, góc nào đồng vị với góc $6$? Góc nào so le trong với góc $4$?
2. Gọi tên cặp góc: góc $3$ và góc $6$; góc $5$ và góc $1$; góc $5$ và góc $7$.
3. Lan nói: “Góc $3$ và góc $5$ trong @fig:apl-eight là hai góc so le trong, nên chúng bằng nhau.” Lan nói đúng không?
:::
