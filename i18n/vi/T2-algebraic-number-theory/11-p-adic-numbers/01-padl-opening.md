---
title: "Một căn bậc hai của 2"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/01-padl-opening.md
source_hash: "41171fa7"
translator: agent
reviewed_by: ""
---

## Mỗi lần một chữ số

Phương trình đồng dư $x^2 \equiv 2 \pmod 7$ có các nghiệm $3$ và $4$. Ta lấy $3$ và tìm một nghiệm modulo $49$ có dạng $3 + 7t$. Vì
$$ (3 + 7t)^2 - 2 = 7 + 42t + 49t^2 \equiv 7(1 + 6t) \pmod{49} , $$
ta cần $1 + 6t \equiv 0 \pmod 7$. Vậy $t = 1$, và $x = 10$. Bước tiếp theo cũng làm như vậy. Trong mỗi bước, chữ số mới là nghiệm của một phương trình đồng dư tuyến tính với hệ số $2 \cdot 3$, nguyên tố cùng nhau với $7$. Vậy luôn có đúng một chữ số:

| Modulo | Nghiệm | Trong cơ số $7$ |
| --- | --- | --- |
| $7$ | $3$ | $3$ |
| $7^2$ | $10$ | $3 + 1 \cdot 7$ |
| $7^3$ | $108$ | $3 + 1 \cdot 7 + 2 \cdot 7^2$ |
| $7^4$ | $2166$ | $3 + 1 \cdot 7 + 2 \cdot 7^2 + 6 \cdot 7^3$ |
| $7^5$ | $4567$ | $3 + 1 \cdot 7 + 2 \cdot 7^2 + 6 \cdot 7^3 + 1 \cdot 7^4$ |

Tập T1 đã làm điều này cho các đa thức modulo lũy thừa của số nguyên tố (T1, @thm:zn-hensel). Ở đó, mỗi lũy thừa $7^k$ có nghiệm riêng của nó. Bây giờ ta muốn một số là nghiệm của mọi phương trình đồng dư.

Hãy so sánh điều này với các số thập phân $1$, $1.4$, $1.41$, $1.414$ của số thực $\sqrt2$. Bình phương của chúng tới gần $2$, và chúng tới gần nhau. Người ta dựng các số thực để một dãy như vậy có giới hạn. Các số $x_1 = 3$, $x_2 = 10$, $x_3 = 108, \dots$ có cùng hai tính chất đó, nếu “gần” nghĩa là “đồng dư modulo một lũy thừa cao của $7$”. Số $x_k^2 - 2$ chia hết cho $7^k$, và $x_{k + 1} - x_k$ cũng vậy.

## Một tổng các lũy thừa của 2

Một câu đố cũ khác có cùng câu trả lời. Tổng $s$ của chuỗi $1 + 2 + 4 + 8 + \cdots$ có vẻ là $-1$, vì $s = 1 + 2s$. Với các số thực, điều này vô nghĩa, vì các tổng riêng $2^n - 1$ tăng không bị chặn. Nhưng $2^n - 1$ khác $-1$ một lượng $2^n$. Nếu các số có một lũy thừa cao của $2$ là nhỏ thì các tổng riêng hội tụ tới $-1$ (N3, @ex:ms-2-adic-series).

Vậy với mỗi số nguyên tố $p$, ta muốn một khoảng cách mà trong đó $p^k$ nhỏ với $k$ lớn. N3 định nghĩa nó bằng [[p-adic-absolute-value|giá trị tuyệt đối $p$-adic]]. Nó bổ sung $\mathbb{Q}$ thành không gian $\mathbb{Q}_p$ các [[p-adic-number|số $p$-adic]]. Trong $\mathbb{Q}_7$, dãy $3, 10, 108, 2166, \dots$ có giới hạn $\xi$ với $\xi^2 = 2$.

## Các câu hỏi của chương

1. Có những khoảng cách khác thuộc loại này trên $\mathbb{Q}$ không (@sec:padl-absolute-values)?
2. Các phần tử của $\mathbb{Q}_p$ trông như thế nào, và khi nào một phương trình có nghiệm ở đó (@sec:padl-field và @sec:padl-hensel)?
3. Các nghiệm trong $\mathbb{Q}_p$ nói gì về các nghiệm trong $\mathbb{Z}$ hay $\mathbb{Q}$ (@sec:padl-series và @sec:padl-local-global)?
4. Với một trường số, cái gì thay cho các số nguyên tố $p$ (@sec:padl-places)?

::: check chk:padl-opening
1. Bắt đầu với nghiệm kia là $4$ modulo $7$. Tìm các nghiệm modulo $49$ và $343$ tiếp nối nó.
2. Vì sao không có dãy nào loại này cho $x^2 = 2$ và số nguyên tố $5$?
3. Tổng $1 + 3 + 9 + 27 + \cdots$ theo khoảng cách $3$-adic là số hữu tỉ nào?
:::
