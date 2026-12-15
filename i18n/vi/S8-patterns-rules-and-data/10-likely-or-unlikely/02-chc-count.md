---
title: Đếm các cách
source: content/S8-patterns-rules-and-data/10-likely-or-unlikely/02-chc-count.md
source_hash: "7121c264"
translator: agent
reviewed_by: ""
---

Một con xúc xắc có thể rơi theo 6 cách, và mỗi mặt có khả năng như mọi mặt khác. Ta nói rằng 6 cách này có khả năng như nhau. Xúc xắc ra 6 theo 1 trong 6 cách, nên khả năng thắng của Kim là 1 trên 6. Xúc xắc ra 1, 2, 3, 4 hoặc 5 theo 5 trong 6 cách, nên khả năng của Ben là 5 trên 6.

::: proposition prop:chc-count (Đếm các cách)
Khi tất cả các cách đều có khả năng như nhau, khả năng của một việc là số cách mà việc đó xảy ra, trên số tất cả các cách.
:::

::: proof (Vì sao lại như vậy)
Nếu bạn gieo xúc xắc nhiều lần, mỗi mặt xuất hiện gần như thường xuyên như mọi mặt khác. Vậy mỗi mặt xuất hiện khoảng 1 lần trong 6 lần gieo. Kim thắng với 1 mặt, nên bạn ấy thắng khoảng 1 lần trong 6 lần gieo. Ben thắng với 5 mặt, nên bạn ấy thắng khoảng 5 lần trong 6 lần gieo.
:::

Ta có thể viết một khả năng bằng một phân số: 1 trên 6 là $\frac{1}{6}$, và 5 trên 6 là $\frac{5}{6}$. Không thể là 0 cách, nên khả năng của nó là 0. Chắc chắn là tất cả các cách, nên khả năng của nó là 1. Trên đường khả năng ở @fig:chc-line, B nằm ở $\frac{1}{6}$ và D nằm ở $\frac{5}{6}$.

Một trò chơi là công bằng khi mỗi người chơi có khả năng thắng như nhau. Trò chơi của Kim không công bằng. Một trò chơi công bằng với một con xúc xắc: Kim thắng khi ra 1, 2 hoặc 3, và Ben thắng khi ra 4, 5 hoặc 6. Mỗi bạn có khả năng 3 trên 6, tức là $\frac{1}{2}$.

Một vòng quay có các phần bằng nhau cũng như vậy. Mỗi phần là một cách. @fig:chc-spinners cho thấy ba vòng quay.

::: figure fig:chc-spinners {fig=s8-chc-spinners width=0.9}
Ba vòng quay có các phần bằng nhau. (a) Khả năng ra màu xanh lam là 1 trên 2. (b) Nó là 1 trên 4. (c) Nó là 2 trên 6, tức là $\frac{1}{3}$.
:::

::: example ex:chc-even (Một số chẵn)
Khả năng xúc xắc ra một số chẵn là bao nhiêu? Các mặt chẵn là 2, 4 và 6: 3 cách trong 6 cách. Vậy khả năng là 3 trên 6, tức là $\frac{3}{6} = \frac{1}{2}$, một khả năng ngang bằng.
:::

::: pitfall pit:chc-unequal (Các phần không bằng nhau)
Vòng quay ở @fig:chc-unequal có 3 phần, và một phần màu xanh lam. Ben nói rằng khả năng ra màu xanh lam là 1 trên 3. Nhưng các phần không có khả năng như nhau: phần màu xanh lam là một nửa hình tròn. Khả năng ra màu xanh lam là 1 trên 2. Chỉ đếm các cách khi chúng có khả năng như nhau.
:::

::: figure fig:chc-unequal {fig=s8-chc-unequal width=0.45}
Một vòng quay có các phần không bằng nhau. Màu xanh lam là một nửa hình tròn, còn màu đỏ và màu cam mỗi màu là một phần tư.
:::

::: check chk:chc-count
1. Khả năng xúc xắc ra một số lớn hơn 4 là bao nhiêu?
2. Một vòng quay có 5 phần bằng nhau: 2 phần màu đỏ và 3 phần màu xanh lam. Khả năng ra màu đỏ là bao nhiêu?
3. Lan thắng nếu xúc xắc ra 1 hoặc 2. Tom thắng nếu nó ra 5 hoặc 6. Không ai thắng khi ra 3 hoặc 4. Trò chơi có công bằng không?
:::
