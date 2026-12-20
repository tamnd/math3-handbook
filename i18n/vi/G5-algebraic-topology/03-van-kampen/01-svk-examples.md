---
title: "Dán không gian, dán nhóm"
source: content/G5-algebraic-topology/03-van-kampen/01-svk-examples.md
source_hash: "5ed9f2eb"
translator: agent
reviewed_by: ""
---

Cho $X = S^1 \vee S^1$ là hình số tám, với điểm chung $x_0$ của hai đường tròn làm điểm gốc. Cho $a$ là vòng tại $x_0$ chạy một lần quanh đường tròn bên trái, và $b$ là vòng chạy một lần quanh đường tròn bên phải, như trong @fig:svk-opening. Câu hỏi của mục này dễ phát biểu. Các lớp $[a]$ và $[b]$ có giao hoán trong $\pi_1(X, x_0)$ hay không? Nói cách khác, vòng $a \cdot b$ có đồng luân với vòng $b \cdot a$ khi giữ cố định các đầu mút hay không?

## Chương 2 cho ta những gì

Chương 2 cho một phần câu trả lời. Nhóm cơ bản của đường tròn là $\mathbb{Z}$, sinh bởi vòng chạy một lần quanh nó (@thm:fgrp-circle). Cho $r_a \colon X \to S^1$ là ánh xạ đồng nhất trên đường tròn bên trái và gửi đường tròn bên phải về điểm $x_0$. Ánh xạ này liên tục theo bổ đề dán (@thm:tmap-pasting), vì hai đường tròn đóng trong $X$ và hai ánh xạ trùng nhau tại $x_0$. Đồng cấu cảm sinh (@def:fgrp-induced) gửi $[a]$ đến phần tử sinh $1$ của $\mathbb{Z}$ và $[b]$ đến $0$. Ánh xạ $r_b$ co đường tròn bên trái lại thì làm ngược lại. Vậy cặp $(r_a, r_b)$ cho một đồng cấu
$$ \pi_1(X, x_0) \to \mathbb{Z}^2, \quad [a] \mapsto (1, 0), \quad [b] \mapsto (0, 1). $$
Đồng cấu này là toàn ánh. Vậy $[a] \neq 1$, $[b] \neq 1$ và $[a] \neq [b]$, và hơn thế: các lớp $[a]^m [b]^n$ với $(m, n) \in \mathbb{Z}^2$ đôi một khác nhau.

Nhưng đồng cấu này không trả lời được câu hỏi. Đích của nó là abel, nên nó gửi $[a][b]$ và $[b][a]$ đến cùng một phần tử $(1, 1)$. Mọi đồng cấu vào một nhóm abel đều làm như vậy. Để tách $[a][b]$ khỏi $[b][a]$, ta cần một đồng cấu từ $\pi_1(X, x_0)$ vào một nhóm không abel, và Chương 2 không cho ta đồng cấu nào như thế. Các nhóm duy nhất mà Chương 2 tính được là $\mathbb{Z}$, các tích $\mathbb{Z}^n$ và nhóm tầm thường, và tất cả đều abel.

Xuyến cho thấy câu hỏi này không hiển nhiên. Biên của hình vuông của xuyến trở thành một bản sao của $X$ trong $T^2$, với $a$ và $b$ là ảnh của các cạnh. Trong $T^2$, hai vòng giao hoán: $\pi_1(T^2) \cong \mathbb{Z}^2$ (@prop:fgrp-product), và chính hình vuông cho một đồng luân từ $a \cdot b$ đến $b \cdot a$, ở hình (c) của @fig:svk-opening. Vậy câu trả lời phụ thuộc vào không gian bao quanh các vòng. Trong $X$ không có hình vuông nào để trượt qua, và ta sẽ thấy rằng $a \cdot b$ và $b \cdot a$ không đồng luân trong $X$. Chứng minh cần một cách tính nhóm của một không gian từ nhóm của các phần của nó.

## Từ và quan hệ

Câu trả lời là một nhóm cho bởi phần tử sinh và quan hệ, nên ta nhắc lại ngôn ngữ của A3. Cho $S$ là một tập. Một từ trên $S$ là một dãy hữu hạn các chữ cái $s$ và $s^{-1}$ với $s \in S$, và từ ấy gọi là rút gọn khi không có chữ cái nào đứng cạnh nghịch đảo của nó. [[free-group|Nhóm tự do]] $F(S)$ là tập các từ rút gọn, với phép nhân “nối rồi rút gọn” (@def:pres-free-group). Mỗi từ có đúng một dạng rút gọn (@thm:pres-reduced-unique). Mỗi ánh xạ $f$ từ $S$ vào một nhóm $G$ mở rộng thành đúng một đồng cấu $F(S) \to G$ (@thm:pres-universal).

Cho $R \subseteq F(S)$. Nhóm với [[group-presentation|phép trình bày]] $\langle S \mid R \rangle$ là $F(S) / \langle\langle R \rangle\rangle$, thương theo bao đóng chuẩn tắc của $R$, tức nhóm con chuẩn tắc nhỏ nhất chứa $R$ (@def:pres-presentation). Một đồng cấu đi ra từ $\langle S \mid R \rangle$ là một ánh xạ trên $S$ mà mở rộng của nó lên $F(S)$ triệt tiêu mọi phần tử của $R$. Đây là định lý von Dyck (@thm:pres-dyck). Mọi nhóm đều có một phép trình bày, vì mọi nhóm đều là thương của một nhóm tự do (@prop:pres-every-group).

Ba phép trình bày xuất hiện đi xuất hiện lại trong chương này:
$$ \langle a \mid \varnothing \rangle \cong \mathbb{Z}, \qquad \langle a \mid a^n \rangle \cong \mathbb{Z}/n, \qquad \langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2 . $$
Phép trình bày cuối là @prop:pres-z2. Nhóm tự do trên hai chữ cái là $F_2 = \langle a, b \mid \varnothing \rangle$, và trong đó các từ rút gọn $a b$ và $b a$ khác nhau, nên $F_2$ không abel.

## Câu trả lời và kế hoạch

Mục 3.3 chứng minh rằng $\pi_1(X, x_0)$ là nhóm tự do trên $[a]$ và $[b]$ (@ex:svk-figure-eight). Vậy $[a][b] \neq [b][a]$, và hình số tám không có kiểu đồng luân của xuyến hay của đường tròn. Công cụ là định lý của Seifert và van Kampen. Cho một không gian là hợp của hai tập mở $U$ và $V$, với $U$, $V$ và $U \cap V$ liên thông đường. Định lý nói rằng nhóm của $U \cup V$ được dựng từ nhóm của $U$ và của $V$, theo một quy tắc chỉ phụ thuộc vào các đồng cấu đi ra từ nhóm của $U \cap V$.

Mục 3.2 dựng các nhóm mà quy tắc ấy cần: tích tự do và tích tự do hỗn hợp. Mục 3.3 chứng minh định lý. Các Mục 3.4 đến 3.6 áp dụng định lý cho đồ thị, cho các không gian có dán thêm ô, và cho các mặt và hai nút trong không gian. Mục 3.7 giải thích quy tắc ấy như một đối tích thớ theo ngôn ngữ của F6.

Xuyến đã gợi ý câu trả lời cho các phức ô. Xuyến là hình số tám được dán thêm một đĩa dọc theo vòng $a b a^{-1} b^{-1}$. Nhóm $\langle a, b \mid a b a^{-1} b^{-1} \rangle$ của nó là nhóm của hình số tám thêm một quan hệ, chính là từ của đĩa. Mục 3.5 chứng minh rằng điều này xảy ra với mỗi đĩa.

::: check chk:svk-examples
1. Cho $r_a \colon X \to S^1$ là ánh xạ ở trên. Hãy tìm ảnh qua $(r_a)_*$ của lớp của vòng $a \cdot b \cdot a^{-1} \cdot a \cdot a$.
2. Trong $F_2 = F(\{ a, b \})$, hãy tìm dạng rút gọn của $a b b^{-1} a^{-1} b$ và của $a^{-1} b a b^{-1} b a^{-1}$.
3. Vì sao mọi đồng cấu từ một nhóm $G$ vào một nhóm abel đều gửi $g h g^{-1} h^{-1}$ đến phần tử đơn vị, với mọi $g, h \in G$?
:::
