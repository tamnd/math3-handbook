---
title: "Tóm tắt"
source: content/A9-lie-algebras/09-dynkin-classification/summary.md
source_hash: "6aa488c2"
translator: agent
reviewed_by: ""
---


- Ma trận Cartan của một cơ sở nghiệm có các phần tử $c_{ij} = \langle\alpha_i, \alpha_j\rangle$ (@def:dynk-cartan-matrix). Nó xác định hệ nghiệm sai khác đẳng cấu (@thm:dynk-cartan-determines), và các định thức con chính của nó đều dương (@prop:dynk-det).
- Đồ thị Coxeter có $c_{ij}c_{ji}$ cạnh giữa $i$ và $j$. Sơ đồ Dynkin thêm các mũi tên chỉ về phía các nghiệm ngắn hơn, và nó chứa cùng thông tin như ma trận (@def:dynk-diagram). Nó liên thông khi và chỉ khi hệ nghiệm bất khả quy (@prop:dynk-connected).
- Các vectơ đơn vị của một cơ sở nghiệm tạo thành một tập chấp nhận được. Đồ thị của nó không có chu trình và có nhiều nhất ba cạnh tại một đỉnh, và có thể co các xích lại (@lem:dynk-admissible-rules).
- Các sơ đồ Dynkin liên thông là $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$ và $G_2$ (@thm:dynk-diagrams). Các cây có ba nhánh thỏa mãn $1/p + 1/q + 1/r > 1$.
- Mỗi sơ đồ trong đó thuộc về đúng một hệ nghiệm bất khả quy, sai khác đẳng cấu (@thm:dynk-root-systems). $F_4$, $E_8$, $E_7$ và $E_6$ có $48$, $240$, $126$ và $72$ nghiệm (@prop:dynk-exceptional-roots).
- Một hệ nghiệm bất khả quy có một nghiệm cao nhất, và ta đến được nó từ mọi nghiệm dương bằng cách cộng các nghiệm đơn (@prop:dynk-highest).
- Các hệ thức Serre đúng trong mọi đại số Lie nửa đơn (@prop:dynk-serre-hold). Định lý Serre, được phát biểu mà không chứng minh, nói rằng chúng định nghĩa một đại số nửa đơn có hệ nghiệm đã cho (@thm:dynk-serre).
- Các đại số nửa đơn có các hệ nghiệm đẳng cấu thì đẳng cấu với nhau (@thm:dynk-isomorphism).
- Các đại số Lie đơn trên $\mathbb{C}$ là bốn dãy cổ điển và năm đại số ngoại lệ có các số chiều $14$, $52$, $78$, $133$ và $248$ (@thm:dynk-classification).
- Các sơ đồ A, D và E cũng phân loại các quiver có hữu hạn biểu diễn không phân tích được (@prop:dynk-gabriel), và phép gập cho các kiểu còn lại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C = (c_{ij})$ | ma trận Cartan, với phép ghép cặp của $\alpha_i$ và $\alpha_j$ ở vị trí $(i, j)$ | @sec:dynk-cartan-matrix |
| $T_{p,q,r}$ | cây có ba nhánh gồm $p$, $q$ và $r$ đỉnh với một đỉnh chung | @sec:dynk-classification-diagrams |
| $E_6$, $E_7$, $E_8$, $F_4$ | các hệ nghiệm ngoại lệ ngoài $G_2$, và các sơ đồ của chúng | @sec:dynk-construction |
| $\theta$ | nghiệm cao nhất | @sec:dynk-construction |
| $e_i$, $f_i$, $h_i$ | các phần tử sinh ứng với nghiệm đơn $\alpha_i$ | @sec:dynk-isomorphism |
| $L(C)$ | đại số Lie với các hệ thức Serre của $C$ | @sec:dynk-isomorphism |
| $\mathfrak{e}_6$, $\mathfrak{e}_7$, $\mathfrak{e}_8$, $\mathfrak{f}_4$, $\mathfrak{g}_2$ | các đại số Lie ngoại lệ | @sec:dynk-classification |
| $N$ | số các nghiệm dương | @sec:dynk-classification |
| $q(d)$ | dạng toàn phương của một quiver | @sec:dynk-ade |
