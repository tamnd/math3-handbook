---
title: "Liên kết: hàm tử biểu diễn được"
source: content/G5-algebraic-topology/09-cohomology/08-coh-link-f6.md
source_hash: "58f17edb"
translator: agent
reviewed_by: ""
---

F6 gọi một hàm tử là biểu diễn được khi nó là tập các ánh xạ vào một vật cố định. Mục này phát biểu lại Mục 9.7 bằng ngôn ngữ đó. Các chương sau không phụ thuộc vào nó.

## Đối đồng điều như các ánh xạ vào một không gian {#sec:coh-link-representable link=F6}

Cho $\mathcal{H}$ là phạm trù có các vật là các phức CW liên thông và các cấu xạ là các lớp đồng luân của các ánh xạ. Hàm tử $H^1(\cdot; \mathbb{Z})$, theo sau bởi hàm tử quên xuống các tập, là một tiền bó trên $\mathcal{H}$ (@def:yon-presheaf). Theo @thm:coh-circle-maps, các song ánh $[X, S^1] \to H^1(X; \mathbb{Z})$, $[f] \mapsto f^* u$, là tự nhiên theo $X$. Vậy tiền bó này biểu diễn được, với đường tròn là vật biểu diễn của nó (@def:yon-representable) và $u$ là phần tử phổ dụng của nó (@def:yon-universal-element).

Theo bổ đề Yoneda (@thm:yon-lemma), các ánh xạ tự nhiên từ tiền bó này vào chính nó tương ứng với các phần tử của $H^1(S^1; \mathbb{Z}) \cong \mathbb{Z}$. Vậy mỗi ánh xạ như vậy là phép nhân với một số nguyên $k$, và trên các ánh xạ nó là phép hợp với ánh xạ $z \mapsto z^k$ của đường tròn.

Điều tương tự đúng ở mỗi bậc. Với mỗi nhóm abel $G$ và $n \ge 1$ có một phức CW với $\pi_n \cong G$ và mọi nhóm đồng luân khác của nó tầm thường, đó là không gian Eilenberg-Mac Lane của $G$ ở bậc $n$. Khi đó $H^n(X; G)$ là tập các lớp đồng luân của các ánh xạ từ $X$ vào không gian đó, một cách tự nhiên theo $X$. Định lý biểu diễn được của Brown [@brown1962] là một chiều ngược lại. Cho $F$ là một hàm tử phản biến từ phạm trù đồng luân của các phức CW liên thông có điểm gốc tới các tập có điểm gốc. Giả sử $F$ biến các tổng nêm tùy ý thành các tích. Giả sử thêm rằng nó có tính chất Mayer-Vietoris sau. Cho $X = A \cup B$ với các phức con $A$ và $B$ sao cho $A$, $B$ và $A \cap B$ liên thông và chứa điểm gốc. Khi đó các phần tử của $F(A)$ và $F(B)$ trùng nhau trên $A \cap B$ là các thu hẹp của một phần tử của $F(X)$. Khi đó $F$ biểu diễn được.
