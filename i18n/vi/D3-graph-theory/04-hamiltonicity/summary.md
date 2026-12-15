---
title: Tóm tắt
source: content/D3-graph-theory/04-hamiltonicity/summary.md
source_hash: "3bb4bf5e"
translator: agent
reviewed_by: ""
---

- Một đường đi Hamilton đi qua mọi đỉnh. Một đồ thị có đường đi Hamilton nếu nó có một đường đi như thế, và là đồ thị Hamilton nếu nó có một chu trình Hamilton. Một đồ thị $G$ có đường đi Hamilton khi và chỉ khi $G \vee K_1$ là đồ thị Hamilton.
- Bổ đề bắt chéo khép lại một đường đi Hamilton có hai đầu mút với tổng bậc ít nhất $n$. Nó cho định lý Ore và bao đóng: $G$ là đồ thị Hamilton khi và chỉ khi $\operatorname{cl}(G)$ là đồ thị Hamilton.
- Điều kiện Chvátal trên các bậc đã sắp xếp, $d_i \le i \implies d_{n-i} \ge n - i$ với $i < n/2$, làm cho bao đóng đầy đủ. Các điều kiện của Pósa, Ore và Dirac là các trường hợp đặc biệt.
- Nếu $\kappa(G) \ge \alpha(G)$, thì $G$ là đồ thị Hamilton, nhờ một chu trình dài nhất và một quạt. Nếu $\kappa(G) \ge \alpha(G) - 1$, thì $G$ có đường đi Hamilton.
- Một đồ thị Hamilton là 1-bền. Đồ thị Petersen $4/3$-bền và không là đồ thị Hamilton, và các đồ thị có độ bền gần $9/4$ không nhất thiết là đồ thị Hamilton.
- Để chỉ ra rằng không có chu trình Hamilton, hãy đếm các phía của một đồ thị hai phía, phân tích các trường hợp, hoặc áp dụng công thức Grinberg $\sum (k - 2)(f'_k - f''_k) = 0$ cho một đồ thị phẳng đã vẽ.
- Bài toán là NP-đầy đủ. Quy hoạch động trên các tập con giải nó trong thời gian $2^n n^2$, và các phép quay của Pósa tìm chu trình nhanh trong các đồ thị ngẫu nhiên dày.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{cl}(G)$ | bao đóng của đồ thị $G$ | @sec:ham-closure |
| $t(G)$ | độ bền của đồ thị $G$ | @sec:ham-toughness |
