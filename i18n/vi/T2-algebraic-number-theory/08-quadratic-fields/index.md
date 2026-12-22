---
title: "Trường bậc hai"
source: content/T2-algebraic-number-theory/08-quadratic-fields/index.md
source_hash: "2f08a12f"
translator: agent
reviewed_by: ""
---

Những số nguyên tố nào có dạng $x^2 + 5y^2$? Số nguyên tố $29 = 3^2 + 5 \cdot 2^2$ có dạng đó, và $41$, $61$, $89$, $101$ cũng vậy. Các số nguyên tố $3$, $7$, $23$, $43$ và $47$ thì không, mặc dù $-5$ là một bình phương modulo mỗi số đó. Chúng có một dạng khác, $2x^2 + 2xy + 3y^2$. Chẳng hạn $7 = 2 + 2 + 3$ và $23 = 2 \cdot 4 - 2 \cdot 2 \cdot 3 + 3 \cdot 9$. @fig:qfld-opening vẽ các số nguyên tố trong các lớp modulo $20$, và hai loại không bao giờ chung một cột.

::: figure fig:qfld-opening {fig=t2-qfld-opening width=0.95}
Các số nguyên tố dưới $200$ và nguyên tố cùng nhau với $20$, mỗi số trong cột ứng với thặng dư của nó modulo $20$. Một điểm đặc là một số nguyên tố $x^2 + 5y^2$, một hình vuông là một số nguyên tố $2x^2 + 2xy + 3y^2$, và một dấu chéo nhỏ là một số nguyên tố không thuộc dạng nào trong hai dạng.
:::

Trường $\mathbb{Q}(\sqrt{-5})$ có hai lớp iđêan, và có hai dạng. Đây không phải là sự tình cờ. Trong chương này, mỗi lớp iđêan của một trường bậc hai ứng với một lớp các dạng toàn phương hai biến, và ta có thể liệt kê các dạng bằng tay. Vậy nhóm lớp trở thành một bảng hữu hạn, cả với các trường thực. Khi đó tích trong bảng giải thích các cột, và nó cũng cho thấy các đồng dư dừng lại ở đâu.

## Mục tiêu

Sau chương này, bạn có thể:

- nói mọi số nguyên tố phân rã thế nào trong một trường bậc hai, bằng một đặc trưng chỉ phụ thuộc vào thặng dư của số nguyên tố modulo biệt thức;
- quyết định những trường bậc hai ảo nào có phép chia có dư theo chuẩn;
- đổi một iđêan thành một dạng và một dạng thành một iđêan, và tìm số lớp bằng cách đếm các dạng rút gọn;
- nhân các lớp bằng các hệ số của các dạng;
- tính phần tử khả nghịch cơ bản và số lớp hẹp của một trường bậc hai thực từ các chu trình dạng;
- dùng các đặc trưng giống để quyết định các dạng của một giống biểu diễn những số nguyên tố nào;
- giải thích vì sao $n^2 + n + 41$ là số nguyên tố với $n = 0, \dots, 39$.

## Kiến thức cần có

Từ tập này bạn cần các số nguyên của trường bậc hai (Chương 1), biệt thức (Chương 2), chuẩn và các lớp của iđêan (Chương 3). Bạn cũng cần sự phân rã của các số nguyên tố trong trường bậc hai (Chương 4). Chương này không dùng các Chương 5 đến 7. Từ T1 bạn cần [[quadratic-reciprocity|luật thuận nghịch bậc hai]] với [[jacobi-symbol|ký hiệu Jacobi]] (Chương 4), tổng hai bình phương (Chương 6), và [[pell-equation|phương trình Pell]] (Chương 8).

Trong chương này $K$ là một trường bậc hai, $d$ là biệt thức của nó, và $\alpha'$ là liên hợp của $\alpha \in K$. Với $d < 0$ ta viết $\sqrt d$ cho $i\sqrt{\lvert d \rvert}$, còn với $d > 0$ đó là căn dương. Mọi dạng đều là dạng toàn phương hai biến với hệ số nguyên.
