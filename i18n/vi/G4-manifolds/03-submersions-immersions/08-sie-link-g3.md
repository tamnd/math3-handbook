---
title: Mặt chính quy là đa tạp con
source: content/G4-manifolds/03-submersions-immersions/08-sie-link-g3.md
source_hash: "9cc56aec"
translator: agent
reviewed_by: ""
---

G3 đã nghiên cứu các mặt trong $\mathbb{R}^3$ qua các tham số hóa, và đã chứng minh rằng đồ thị và tập mức chính quy là mặt. Mục này cho thấy các mặt của G3 chính là các đa tạp con nhúng $2$ chiều của $\mathbb{R}^3$, và hai định lý chính của G3 là các trường hợp riêng của các định lý của chương này.

## Mặt chính quy là đa tạp con nhúng {#sec:sie-link-g3-surfaces link=G3}

Cho $S \subseteq \mathbb{R}^3$ là một [[regular-surface|mặt chính quy]] (@def:rsf-regular-surface). Theo @prop:smf-regular-surface, nó là một đa tạp trơn $2$ chiều có các bản đồ là các ánh xạ ngược $\mathbf{x}^{-1}$ của các [[surface-parametrization|tham số hóa]] của nó. Trong bản đồ $\mathbf{x}^{-1}$ và bản đồ đồng nhất của $\mathbb{R}^3$, phép bao hàm $\iota$ có biểu diễn địa phương $\mathbf{x}$. Vi phân của nó là đơn ánh theo điều kiện 3 của định nghĩa, nên $\iota$ là một phép dìm. Theo điều kiện 2, $\mathbf{x}$ là một đồng phôi lên tập mở $V \cap S$ của $S$ trong tôpô không gian con, nên tôpô của đa tạp $S$ là tôpô không gian con. Vậy $\iota$ là một phép nhúng trơn, và $S$ là một đa tạp con nhúng của $\mathbb{R}^3$ có số chiều $2$.

Ngược lại, cho $S$ là một đa tạp con nhúng của $\mathbb{R}^3$ có số chiều $2$, và $(V, \varphi)$ là một bản đồ lát cắt. Ánh xạ $\mathbf{x}(u, v) = \varphi^{-1}(u, v, 0)$, trên tập mở các $(u, v)$ có $(u, v, 0) \in \varphi(V)$, là trơn, là một đồng phôi lên $V \cap S$, và có vi phân là đơn ánh, vì $\varphi^{-1}$ là một vi phôi. Vậy $\mathbf{x}$ là một tham số hóa theo nghĩa của G3, và $S$ là một mặt chính quy. Hai khái niệm trùng nhau, và theo tính duy nhất trong @thm:sie-slice-chart, các cấu trúc trơn cũng trùng nhau.

Các định lý của G3 giờ đây suy ra từ chương này.

- @thm:rsf-level-set là @thm:sie-regular-level-set cho một hàm $F \colon W \to \mathbb{R}$ trên một tập mở $W \subseteq \mathbb{R}^3$, với $m - n = 3 - 1 = 2$. Công thức hạt nhân @eq:sie-kernel nói rằng mặt phẳng tiếp xúc tại $\mathbf{p}$ là mặt phẳng trực giao với $\nabla F(\mathbf{p})$.
- @thm:rsf-graph là @prop:sie-graph với $m = 2$ và $n = 1$. Bản đồ lát cắt $(x, y, z) \mapsto (x, y, z - f(x, y))$ của nó làm đồ thị trở nên phẳng.
- @prop:rsf-local-graph nói rằng mỗi mặt chính quy địa phương là một đồ thị trên một mặt phẳng tọa độ. Đây là bản đồ lát cắt của @prop:sie-graph, đọc theo chiều ngược lại. Nó cũng suy ra từ định lý hạng: phép chiếu của $S$ lên một mặt phẳng tọa độ mà trên đó $d\mathbf{x}$ có hạng $2$ là một vi phôi địa phương.
- @prop:rsf-cone chỉ ra rằng mặt nón $x^2 + y^2 = z^2$ không chính quy tại đỉnh. @sec:sie-level-sets cho một chứng minh thứ hai, bằng vectơ tiếp xúc: các đường thẳng trên mặt nón có vận tốc tại đỉnh sinh ra $\mathbb{R}^3$.

Cách nhìn mới cho thêm gì? Thứ nhất, không gian bao quanh có thể là một đa tạp bất kỳ, nên các tập mức của ánh xạ giữa các nhóm ma trận và các mặt cầu cũng được cùng một định lý bao quát. Thứ hai, G3 không có chỗ cho một mặt tự cắt. Một mặt tham số hóa có vi phân là đơn ánh, chẳng hạn một phép dìm của mặt xuyến có một đường cong tự cắt, giờ đây là một đa tạp con dìm, hoặc là một phép dìm không đơn ánh. Thứ ba, tính duy nhất trong @thm:sie-slice-chart cho thấy cấu trúc trơn của một mặt chính quy chỉ phụ thuộc vào tập hợp, không phụ thuộc vào các tham số hóa đã chọn.

::: check chk:sie-link-g3
1. Viết mặt cầu bán kính $2$ dưới dạng một tập mức chính quy và cho mặt phẳng tiếp xúc của nó tại $(0, 0, 2)$.
2. Mặt $z = x^2 - y^2$ là một đồ thị. Hãy cho một bản đồ lát cắt phủ toàn bộ mặt này.
:::
