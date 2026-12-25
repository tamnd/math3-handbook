---
title: "Liên kết: các chữ số và các quỹ đạo"
source: content/T8-diophantine-approximation/11-metric-approximation/09-dmet-link-dynamics.md
source_hash: "bafccb55"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của N16 Lý thuyết ergodic. Không có phần nào khác của quyển này phụ thuộc vào nó.

## Các chữ số và các quỹ đạo {#sec:dmet-link-digits link=N16}

Viết $\xi = [0; a_1, a_2, \dots]$ dưới dạng liên phân số. Một thương riêng $a_{k+1}$ lớn có nghĩa là phân số hội tụ $\frac{p_k}{q_k}$ xấp xỉ tốt, vì sai số nằm giữa $\frac1{(a_{k+1}+2)q_k^2}$ và $\frac1{a_{k+1}q_k^2}$ (T1, @thm:cfr-error). Ánh xạ Gauss bỏ đi thương riêng đầu tiên. Vậy lý thuyết độ đo của phép xấp xỉ là lý thuyết về những lần một quỹ đạo của ánh xạ này ghé qua các điểm gần $0$.

N16 đi theo con đường này. Ánh xạ Gauss có một độ đo bất biến và là ergodic (N16, @thm:gkm-ergodic). Với các số $b_k \geq 1$, hầu mọi $\xi$ có $a_k \geq b_k$ vô hạn lần khi và chỉ khi $\sum\frac1{b_k} = \infty$ (N16, @thm:gkm-borel-bernstein). Điều này cho một chứng minh thứ hai của @cor:dmet-khinchin nếu $q\psi(q)$ không tăng (N16, @thm:gkm-khinchin-approx). Nó cũng cho thấy rằng hầu như không có số nào có các thương riêng bị chặn (N16, @prop:gkm-badly-approximable).

Các chữ số cần một hàm $\psi$ đều đặn: chúng không cho biết một mẫu số $q_k$ có nằm trong một tập cho trước hay không. Các tập $A_q$ của chương này cho phép mọi $\psi$.

Với các hệ dạng, các quỹ đạo nằm trong không gian các dàn. Chương 1 chứng tỏ rằng $A$ xấp xỉ kém khi và chỉ khi quỹ đạo của dàn của nó bị chặn (@thm:dgeo-dani). Trong ngôn ngữ này, @thm:dmet-groshev nói hầu mọi quỹ đạo đi ra vô cùng xa đến mức nào. Với một số, @thm:dmet-bad-winning và @thm:dmet-winning-dimension nói rằng các điểm có quỹ đạo bị chặn tạo thành một tập có số chiều $1$. Giả thuyết Littlewood nói rằng một số quỹ đạo nhất định của nhóm các ma trận đường chéo không bị chặn. Quyển X8 Động lực học thuần nhất sẽ bàn về các dòng này.

::: check chk:dmet-link-dynamics
1. Cho $\psi(q) = \frac1{q\log q}$. Với $a_{k+1}$ lớn cỡ nào thì chắc chắn $\lvert\xi - \frac{p_k}{q_k}\rvert < \frac{\psi(q_k)}{q_k}$?
2. Xét hàm $\psi$ với $\psi(q) = \frac1{100q}$ tại các số nguyên tố và $0$ ở những chỗ khác. Vì sao các chữ số không thể thấy hàm này theo cách đơn giản của câu trả lời thứ nhất?
:::
