---
title: "Các họ đóng với phép hợp trong D7"
source: content/P5-information-theory/03-entropy-inequalities/11-shea-link-union-closed.md
source_hash: "d699ec10"
translator: agent
reviewed_by: ""
---

## Entropy của một hợp {#sec:shea-link-union-entropy link=D7}

Một [[union-closed-family|họ đóng với phép hợp]] là một họ hữu hạn $\mathcal{F}$ gồm các tập hữu hạn, chứa $A \cup B$ với mọi $A, B \in \mathcal{F}$. Giả thuyết của Frankl nói rằng có một phần tử nằm trong ít nhất một nửa số tập, nếu $\mathcal{F}$ chứa một tập khác rỗng. Năm 2022, Justin Gilmer tìm ra cận đầu tiên không phụ thuộc vào họ: có một phần tử nằm trong ít nhất 1 phần trăm số tập [@gilmer2022]. D7 chứng minh điều này với hằng số tốt hơn $\psi = \frac{3 - \sqrt5}2 = 0.382$ (@thm:sunf-gilmer).

Chứng minh là một bất đẳng thức cho một entropy. Cho $A$ và $B$ độc lập và có phân phối đều trên $\mathcal{F}$. Hợp $A \cup B$ lại thuộc $\mathcal{F}$, nên $H(A \cup B) \le \log |\mathcal{F}| = H(A)$. Giả sử với mỗi phần tử, tỉ lệ các tập chứa phần tử đó nhỏ hơn $\psi$. Khi đó D7 khai triển $H(A \cup B)$ bằng quy tắc dây chuyền, lần lượt theo từng phần tử của tập nền. Một phần tử chỉ vắng mặt trong $A \cup B$ khi nó vắng mặt trong cả hai tập. Với các xác suất nhỏ, bit này có entropy lớn hơn bit của $A$, và D7 so sánh hai entropy đó trong @lem:sunf-two-variables. Tổng các số hạng cho $H(A \cup B) > H(A)$, và đó là một mâu thuẫn.

Ở đây quy tắc dây chuyền có cùng vai trò như trong @sec:shea-shearer. Một cận cho một số đếm trở thành một cận cho một bit dưới một điều kiện, và với một bit thì bất đẳng thức có thể được chứng minh bằng giải tích.
