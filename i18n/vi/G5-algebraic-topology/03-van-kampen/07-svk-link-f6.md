---
title: "Định lý như một đối tích thớ"
source: content/G5-algebraic-topology/03-van-kampen/07-svk-link-f6.md
source_hash: "e4ab066a"
translator: agent
reviewed_by: ""
---

F6 đã hứa rằng nhóm cơ bản biến một hợp các tập mở thành một đối tích thớ của các nhóm. Mục này phát biểu định lý bằng ngôn ngữ ấy và chỉ ra nơi nó dừng lại. Phần còn lại của tập sách không phụ thuộc vào mục này.

## Nhóm cơ bản của một đối tích thớ {#sec:svk-pushout-link link=F6}

F6 phát biểu lời hứa này trong @ex:lim-pushouts. Cho $X = U \cup V$ với $U$ và $V$ mở, và cho $x_0 \in U \cap V$. Hình vuông các phép bao hàm, với $U \cap V$ ở một góc và $X$ ở góc đối diện, là một hình vuông đối tích thớ trong phạm trù các không gian theo nghĩa của @def:lim-pullback. Một cặp ánh xạ $U \to Z$ và $V \to Z$ trùng nhau trên $U \cap V$ dán lại thành một ánh xạ $X \to Z$ theo bổ đề dán cho các tập mở (@thm:tmap-pasting), và ánh xạ dán được là ánh xạ duy nhất có các thu hẹp này. Hàm tử $\pi_1$ gửi hình vuông ấy đến một hình vuông các nhóm, và hình vuông này giao hoán vì $\pi_1$ bảo toàn phép hợp thành. Phần 2 của @thm:svk-van-kampen nói rằng $\pi_1(X, x_0)$ là tích hỗn hợp $\pi_1(U) \ast_{\pi_1(U \cap V)} \pi_1(V)$. Theo tính chất phổ dụng sau @def:svk-amalgam, tích hỗn hợp này là đối tích thớ của các nhóm trong @ex:lim-pushouts. Vậy định lý nói rằng $\pi_1$ bảo toàn các đối tích thớ này, khi $U$, $V$ và $U \cap V$ liên thông đường.

## Grupoit {#sec:svk-groupoid-link link=F6}

Với đường tròn được phủ bởi hai cung mở, đối tích thớ của các nhóm là tầm thường, nên $\pi_1$ không bảo toàn mọi đối tích thớ của các không gian (@exr:svk-arcs-circle). Câu trả lời của Brown [@brown1967] là giữ nhiều hơn một điểm gốc. Cho $A$ là một tập các điểm của $X$. Grupoit cơ bản $\pi_1(X, A)$ là phạm trù có các vật là các điểm của $A$. Các cấu xạ từ $a$ đến $b$ của nó là các lớp đường đi từ $a$ đến $b$ theo quan hệ đồng luân giữ cố định hai đầu, hợp thành bằng cách nối các đường đi. Mỗi cấu xạ có một nghịch đảo, là đường đi ngược lại, nên đây là một grupoit theo nghĩa của @def:cat-groupoid. Nhóm các cấu xạ từ $a$ đến chính nó là $\pi_1(X, a)$.

Định lý Brown, mà ta phát biểu và không chứng minh, như sau. Cho $X = U \cup V$ với $U$ và $V$ mở, và cho $A$ gặp mỗi thành phần liên thông đường của $U$, $V$ và $U \cap V$. Khi đó hình vuông gồm các grupoit $\pi_1(U \cap V, A)$, $\pi_1(U, A)$, $\pi_1(V, A)$ và $\pi_1(X, A)$ là một đối tích thớ trong phạm trù các grupoit. Khi $U \cap V$ liên thông đường và $A = \{ x_0 \}$, đây chính là @thm:svk-van-kampen.

Với đường tròn, cho $A = \{ p, q \}$ với một điểm trong mỗi thành phần của $U \cap V$. Trong $\pi_1(U, A)$ có đúng một cấu xạ $a$ từ $p$ đến $q$, là lớp của đường đi qua $U$, vì $U$ co rút được. Tương tự, $\pi_1(V, A)$ có đúng một cấu xạ $b$ từ $p$ đến $q$. Grupoit $\pi_1(U \cap V, A)$ chỉ có các cấu xạ đồng nhất, vì $p$ và $q$ nằm trong các thành phần khác nhau. Đối tích thớ là grupoit tự do trên hai mũi tên $a$ và $b$ từ $p$ đến $q$. Nhóm của nó tại $p$ gồm các từ $(a b^{-1})^n$, theo thứ tự của các đường đi, và nó là nhóm cyclic vô hạn sinh bởi $a b^{-1}$, vòng đi ra qua $U$ và trở về qua $V$. Vậy định lý Brown cho $\pi_1(S^1) \cong \mathbb{Z}$ từ hai cung, trường hợp mà @thm:svk-van-kampen không xử lý được.
