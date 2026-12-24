---
title: "Một phép xoắn"
source: content/G17-geometric-group-theory/10-mapping-class-groups/01-mcgs-opening.md
source_hash: "8f1150db"
translator: agent
reviewed_by: ""
---

Cho $S^1 = \mathbb{R}/\mathbb{Z}$, và cho $A = S^1 \times [0, 1]$ là hình vành khăn. Ta đặt nó vào mặt phẳng bởi $(\theta, t) \mapsto (t + 1)e^{2\pi i\theta}$, nên $t = 0$ là đường tròn trong. Ánh xạ
$$ T \colon A \to A, \qquad T(\theta, t) = (\theta + t,\ t) $$ {#eq:mcgs-model-twist}
là một phép đồng phôi. Nó cố định mỗi điểm có $t = 0$, và cả mỗi điểm có $t = 1$, vì $\theta + 1 = \theta$ trong $S^1$. Đoạn $\{ \theta \} \times [0, 1]$ biến thành một đường xoắn ốc. Từ đường tròn trong đi ra ngoài thì góc tăng, nên đường xoắn ốc rẽ trái. Nếu bạn đi từ ngoài vào, bạn cũng rẽ trái: góc giảm khi bạn đi về phía tâm.

::: example ex:mcgs-winding (Không gì gỡ được phép xoắn)
Giả sử có một họ liên tục các ánh xạ $f_s \colon A \to A$ dẫn từ $f_0 = \mathrm{id}$ đến $f_1 = T$, và mỗi $f_s$ cố định mọi điểm biên. Hãy theo dõi đoạn $\{ 0 \} \times [0, 1]$. Ảnh của nó dưới $f_s$ là một đường từ $(0, 0)$ đến $(0, 1)$. Dọc theo đường này, góc tăng một số nguyên $n_s$. Số này phụ thuộc liên tục vào $s$, nên nó không đổi. Nhưng $n_0 = 0$ và $n_1 = 1$, mâu thuẫn.

Nếu các điểm của đường tròn ngoài được phép di chuyển, thì họ $f_s(\theta, t) = (\theta + st, t)$ gỡ được phép xoắn.
:::

Tương tự, $T^k$ có số nguyên $k$. Trong Mục 10.3, ta chứng tỏ rằng số nguyên này quyết định mọi thứ trên hình vành khăn. Một mặt đóng không có biên để giữ cố định. Ở đó, ta nhận ra một phép xoắn qua tác động của nó lên các đường cong, nên trước hết ta so sánh các đường cong.

::: check chk:mcgs-opening
1. Ánh xạ $T^{-1}$ làm gì với một đoạn đi vào từ đường tròn ngoài?
2. Số nguyên nào ứng với ánh xạ $(\theta, t) \mapsto (\theta + 3t^2, t)$?
:::
