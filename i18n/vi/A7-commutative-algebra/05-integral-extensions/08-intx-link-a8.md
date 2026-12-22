---
title: "Liên kết: số nguyên đại số trong lý thuyết nhóm"
source: content/A7-commutative-algebra/05-integral-extensions/08-intx-link-a8.md
source_hash: "bc612a2d"
translator: agent
reviewed_by: ""
---

A8 cần các phần tử nguyên trên $\mathbb{Z}$ để chứng minh rằng bậc của một đặc trưng bất khả quy chia hết cấp của nhóm. Nó xây dựng chúng bằng tay, và chỉ cho các số phức. Bạn đọc đã biết A8 có thể đọc Chương 7 của nó bằng ngôn ngữ của chương này. Các chương sau không phụ thuộc vào mục này.

## Số nguyên đại số như phần tử nguyên {#sec:intx-link-a8-integers link=A8}

Một [[algebraic-integer|số nguyên đại số]] (@def:bpq-algebraic-integer) là một số phức nguyên trên $\mathbb{Z}$, theo nghĩa của @def:intx-integral cho $\mathbb{Z} \subseteq \mathbb{C}$. Các kết quả của Mục 7.2 trong A8 là những trường hợp riêng của chương này.

- Phép kiểm tra bằng môđun @prop:bpq-module-criterion chính là @thm:intx-integral-criteria với $A = \mathbb{Z}$. A8 chứng minh nó bằng sự kiện rằng một môđun con của $\mathbb{Z}^r$ là tự do, vì $\mathbb{Z}$ là một miền iđêan chính. Mẹo định thức không cần sự kiện đó, nên nó dùng được trên mọi vành.
- Việc các số nguyên đại số tạo thành một vành (@thm:bpq-ring) là phần 3 của @prop:intx-tower. Vành đó là bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{C}$.
- Phần 1 của @prop:bpq-rational chính là @lem:intx-minpoly với $A = \mathbb{Z}$, miền đóng nguyên theo @prop:intx-ufd-normal. Phần 2 nói rằng $\mathbb{Z}$ đóng nguyên. A8 chứng minh cả hai bằng bổ đề Gauss, còn chương này dùng sự phân tích duy nhất.

Các giá trị của các đặc trưng trung tâm (@prop:bpq-central-integral) nguyên vì lý do của phần 1 trong @prop:intx-tower. Bao tuyến tính trên $\mathbb{Z}$, ký hiệu $M$, của các số $\omega_\chi(E)$ là một vành, vì các tổng lớp nhân với nhau với các hằng số cấu trúc nguyên. Nó là một $\mathbb{Z}$-đại số hữu hạn, nên mọi phần tử của nó đều nguyên. Chứng minh rằng bậc chia hết cấp (@thm:bpq-degree-divides) khi đó kết thúc bằng một dòng của chương này. Số $|G|/\chi(1)$ hữu tỉ và nguyên trên $\mathbb{Z}$, nên nó nằm trong $\mathbb{Z}$, vì vành này đóng nguyên.

A8 đã tìm ra giá trị $2 + 2\sqrt 5$ của một đặc trưng trung tâm của $A_5$, một nghiệm của $x^2 - 4x - 16$. Theo ngôn ngữ của @prop:intx-quadratic, nó nằm trong $\mathbb{Q}(\sqrt 5)$ với vết $4$ và chuẩn $-16$, và nó bằng $4\varphi$ với $\varphi = (1 + \sqrt 5)/2$. Vậy nó nằm trong $\mathbb{Z}[\varphi]$, bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt 5)$, vì $5 \equiv 1 \pmod 4$. Chương trình @alg:intx-quadratic trả về $t = 4$ và $n = -16$ cho nó.
