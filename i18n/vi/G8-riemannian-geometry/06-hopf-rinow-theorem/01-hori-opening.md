---
title: "Hai điểm không có đường đi ngắn nhất"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/01-hori-opening.md
source_hash: "297af4dd"
translator: agent
reviewed_by: ""
---

Cho $M = \mathbb{R}^2 \setminus \{0\}$ với mêtric của mặt phẳng, và cho $p = (-1, 0)$ và $q = (1, 0)$. Với $h > 0$, hai đoạn thẳng từ $p$ đến $(0, h)$ và từ đó đến $q$ có tổng độ dài $2\sqrt{1 + h^2}$. Vậy $d(p, q) \le 2$. Một đường cong trong $\mathbb{R}^2$ từ $p$ đến $q$ có độ dài ít nhất là $2$, và dấu bằng chỉ xảy ra khi nó đi dọc theo đoạn thẳng. Đoạn thẳng này chứa $0$. Do đó $d(p, q) = 2$, và không đường cong nào trong $M$ có độ dài này.

Bạn có thể thấy lỗi này theo ba cách.

1. *Đường trắc địa.* Đường trắc địa $\gamma(t) = (-1 + t, 0)$ đi từ $p$ về phía $q$. Nó dừng lại tại thời điểm $1$.
2. *Khoảng cách.* Các điểm $(-\frac1k, 0)$ tạo thành một dãy Cauchy đối với $d$. Dãy này không có giới hạn trong $M$.
3. *Tập compact.* Tập $\{x \in M : |x| \le 1\}$ đóng trong $M$ và bị chặn. Nó không compact.

Trong cả ba trường hợp, điểm bị thiếu gây ra lỗi. Nhưng một đa tạp tổng quát không có không gian lớn hơn nào bao quanh nó, nên ta cần các điều kiện trên chính $M$. Mục 6.3 chứng minh rằng ba điều kiện này tương đương với nhau.

Các điều kiện này là đủ để có các đường đi ngắn nhất, nhưng chúng không phải là điều kiện cần. Trong một đĩa mở của mặt phẳng, đoạn thẳng là đường cong ngắn nhất giữa hai điểm bất kỳ. Nhưng đĩa này có cùng ba lỗi đó.

::: check chk:hori-opening
1. Giữa những cặp điểm nào của $M = \mathbb{R}^2 \setminus \{0\}$ không có đường cong ngắn nhất?
2. Bỏ gốc tọa độ khỏi $\mathbb{R}^3$, và cho $p = -q \ne 0$. Có đường cong ngắn nhất không? Khoảng cách $d(p, q)$ bằng bao nhiêu?
3. Bỏ đĩa đóng $|x| \le 1$ khỏi mặt phẳng. Có phải mỗi cặp điểm đều có một đường cong ngắn nhất không?
:::
