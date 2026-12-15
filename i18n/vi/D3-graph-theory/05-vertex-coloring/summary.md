---
title: Tóm tắt
source: content/D3-graph-theory/05-vertex-coloring/summary.md
source_hash: "ac87a82f"
translator: agent
reviewed_by: ""
---

- Các cận $\omega(G) \le \chi(G)$ và $n/\alpha(G) \le \chi(G) \le \Delta(G) + 1$ đến từ D1. Thứ tự nhỏ nhất sau cùng cho $\chi(G) \le \operatorname{col}(G) = 1 + \max_H \delta(H)$. Các đồ thị khoảng có $\chi = \omega$, nhờ thuật toán tham lam theo thứ tự các đầu mút trái.
- Định lý Brooks: một đồ thị liên thông không đầy đủ và không phải chu trình lẻ có $\chi \le \Delta$. Chứng minh của Lovász tô hai đỉnh kề không kề nhau của $x$ trước tiên và tô $x$ sau cùng.
- Đồ thị Mycielski $M(G)$ có $\chi(M(G)) = \chi(G) + 1$ và $\omega(M(G)) = \omega(G)$. Vậy có các đồ thị không có tam giác với sắc số bất kỳ.
- Định lý Erdős: với mọi $k$ và $g$, có một đồ thị với chu vi vòng lớn hơn $g$ và $\chi > k$. Chứng minh xóa một đỉnh khỏi mỗi chu trình ngắn của một đồ thị ngẫu nhiên.
- Một đồ thị $k$-tới hạn có $\delta \ge k - 1$, không có clique tách, và là $(k - 1)$-liên thông cạnh. Phép nối Hajós giữ $\chi \ge k$, và nó dựng được mọi đồ thị với $\chi \ge k$.
- Đa thức sắc độ thỏa mãn $P(G, k) = P(G - e, k) - P(G/e, k)$. Nó là đa thức monic bậc $n$, với $-m$ là hệ số thứ hai và các hệ số đan dấu. Cây cho $k(k - 1)^{n-1}$, và chu trình cho $(k - 1)^n + (-1)^n (k - 1)$.
- Một đồ thị là hoàn hảo nếu $\chi(H) = \omega(H)$ với mọi đồ thị con cảm sinh $H$. Đồ thị hai phía, phần bù của chúng và đồ thị dây cung là hoàn hảo. Một đồ thị là đồ thị dây cung khi và chỉ khi nó có một thứ tự khử hoàn hảo, và phép tìm kiếm theo chiều rộng theo thứ tự từ điển tìm ra một thứ tự như vậy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{col}(G)$ | số tô màu của đồ thị $G$ | @sec:vcol-degeneracy |
| $g(G)$ | chu vi vòng của đồ thị $G$ | @sec:vcol-mycielski |
| $M(G)$ | đồ thị Mycielski của $G$ | @sec:vcol-mycielski |
| $P(G, k)$ | đa thức sắc độ của $G$ tại $k$ | @sec:vcol-chromatic-polynomial |
