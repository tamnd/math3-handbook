---
title: "Tóm tắt"
source: content/T5-local-fields/12-hasse-minkowski/summary.md
source_hash: "9849ec7d"
translator: agent
reviewed_by: ""
---

- Với $a, b \in \mathbb{Q}^\times$, tích của các ký hiệu Hilbert trên mọi chỗ bằng $1$ (@thm:lhmk-product-formula). Đây là luật thuận nghịch của Gauss cùng với hai luật bổ sung. Vậy số chỗ xấu của một đường cônic là số chẵn, và một chỗ được miễn kiểm tra (@cor:lhmk-one-place).
- Có một số hữu tỉ với các ký hiệu cho trước tại mọi chỗ nếu ba điều kiện đúng (@thm:lhmk-given-symbols). Đó là: hầu hết các dấu bằng $1$, tích của các dấu bằng $1$, và mỗi chỗ có nghiệm riêng của nó. Chứng minh dùng xấp xỉ yếu và một số nguyên tố từ định lý Dirichlet.
- Một dạng toàn phương trên $\mathbb{Q}$ có nghiệm hữu tỉ khi và chỉ khi nó có nghiệm trong $\mathbb{R}$ và trong mỗi $\mathbb{Q}_p$ (@thm:lhmk-hasse-minkowski). Một dạng không xác định có hạng ít nhất là $5$ luôn có nghiệm hữu tỉ (@cor:lhmk-meyer).
- Một dạng biểu diễn một số trên $\mathbb{Q}$ khi và chỉ khi nó biểu diễn số ấy tại mỗi chỗ (@cor:lhmk-represents). Hai dạng tương đương trên $\mathbb{Q}$ khi và chỉ khi chúng tương đương tại mỗi chỗ (@thm:lhmk-equivalence). @thm:lhmk-existence cho biết những bất biến nào xuất hiện.
- Một số nguyên $n \geq 1$ là tổng của ba bình phương khi và chỉ khi nó không có dạng $4^a(8b + 7)$ (@thm:lhmk-three-squares). Bổ đề Davenport-Cassels biến một nghiệm hữu tỉ thành một nghiệm nguyên (@lem:lhmk-davenport-cassels).
- Phương trình $2y^2 = x^4 - 17z^4$ có nghiệm tại mọi chỗ nhưng không có nghiệm nào trong $\mathbb{Q}$ (@thm:lhmk-lind-reichardt). Vậy nguyên lý không còn đúng với các phương trình bậc $4$.
- Hai dạng trên $\mathbb{Z}$ có thể tương đương trên $\mathbb{R}$ và trên mỗi $\mathbb{Z}_p$ nhưng không tương đương trên $\mathbb{Z}$ (@prop:lhmk-genus-example).
- Hữu hạn dấu quyết định xem một dạng có nghiệm hữu tỉ hay không (@alg:lhmk-decide), và một phép xuống thang tìm được một nghiệm của một đường cônic (@alg:lhmk-conic).

## Ký hiệu

Trong chương này, $v$ là một số nguyên tố hoặc $\infty$, và $Q$ là một dạng toàn phương trên $\mathbb{Q}$.

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Q}_\infty$ | trường $\mathbb{R}$, là bổ sung đầy đủ tại chỗ $\infty$ | trang đầu chương |
| $(a, b)_v$ | ký hiệu Hilbert trong $\mathbb{Q}_v$ | @sec:lhmk-product-formula |
| $e(u)$ | lớp của $\frac{u - 1}2$ modulo $2$, với $u \in \mathbb{Z}_2^\times$ | @sec:lhmk-product-formula |
| $o(u)$ | lớp của $\frac{u^2 - 1}8$ modulo $2$, với $u \in \mathbb{Z}_2^\times$ | @sec:lhmk-product-formula |
| $d(Q)$ | biệt thức, một lớp trong $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ | trang đầu chương |
| $\varepsilon_v(Q)$ | bất biến Hasse của $Q$ trên $\mathbb{Q}_v$ | trang đầu chương |

## Còn lại những điều kiện nào?

| Hạng | Chỗ thực | Các số nguyên tố cần kiểm tra | Nhận xét |
| --- | --- | --- | --- |
| hạng $2$ | có hai dấu khác nhau | $2$ và mọi số nguyên tố là ước của một hệ số | $-d(Q)$ phải là bình phương |
| hạng $3$ | có hai dấu khác nhau | $2$ và mọi số nguyên tố là ước của một hệ số | một chỗ được miễn kiểm tra |
| hạng $4$ | có hai dấu khác nhau | $2$ và mọi số nguyên tố là ước của một hệ số | chỉ có thể thiếu nghiệm ở nơi $d(Q)$ là bình phương |
| hạng $5$ trở lên | có hai dấu khác nhau | không có | định lý Meyer |

## “Tại mọi chỗ” quyết định được điều gì?

| Câu hỏi | Câu trả lời tại mọi chỗ có đủ không? | Ở đâu |
| --- | --- | --- |
| nghiệm của một dạng toàn phương trên $\mathbb{Q}$ | có | @thm:lhmk-hasse-minkowski |
| giá trị của một dạng toàn phương trên $\mathbb{Q}$ | có | @cor:lhmk-represents |
| sự tương đương của các dạng trên $\mathbb{Q}$ | có | @thm:lhmk-equivalence |
| sự tương đương của các dạng trên $\mathbb{Z}$ | không | @prop:lhmk-genus-example |
| nghiệm của một phương trình bậc $3$ hoặc $4$ | không | @sec:lhmk-failure |
