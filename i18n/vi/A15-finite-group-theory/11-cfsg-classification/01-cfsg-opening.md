---
title: "Năm cấp không khớp vào đâu cả"
source: content/A15-finite-group-theory/11-cfsg-classification/01-cfsg-opening.md
source_hash: "973385a5"
translator: agent
reviewed_by: ""
---

Những số nào là cấp của một nhóm đơn không abel? Trong mục này ta so sánh hai danh sách. Danh sách thứ nhất gồm các nhóm mà ta biết cách dựng. Danh sách thứ hai gồm tất cả các nhóm.

## Các nhóm mà ta biết

Ta biết các nhóm $A_n$ với $n \ge 5$, và @thm:liet-table có các công thức cho cấp của các nhóm ma trận và các nhóm họ hàng của chúng. Vậy ta có thể liệt kê mọi cấp nhỏ hơn một cận cho trước. Với 1000000, kết quả rất ngắn.

| nhóm | với cấp nhỏ hơn 1000000 | số nhóm |
| --- | --- | --- |
| $A_n$ | $n = 5, 6, 7, 8, 9$ | 5 |
| $\mathrm{PSL}_2(q)$ | 37 lũy thừa nguyên tố $q \ne 9$ với $7 \le q \le 125$ | 37 |
| $\mathrm{PSL}_3(q)$ | $q = 3, 4, 5$ | 3 |
| $\mathrm{PSU}_3(q)$ | $q = 3, 4, 5$ | 3 |
| $\mathrm{PSp}_4(q)$ | $q = 3, 4$ | 2 |
| $\mathrm{Sz}(q)$ | $q = 8$ | 1 |

Bảng này cho 51 nhóm. Ta đã bỏ qua $\mathrm{PSL}_2(4)$, $\mathrm{PSL}_2(5)$, $\mathrm{PSL}_2(9)$ và $\mathrm{PSL}_3(2)$, vì chúng đẳng cấu với những nhóm đã có trong bảng. Hai trong 51 nhóm có cùng cấp. Các nhóm $A_8$ và $\mathrm{PSL}_3(4)$ đều có 20160 phần tử, và chúng không đẳng cấu với nhau theo @prop:pslq-20160.

## Các nhóm còn lại

Còn năm nhóm đơn không abel nữa có cấp nhỏ hơn 1000000.

| cấp | phân tích | tên | người tìm ra |
| --- | --- | --- | --- |
| 7920 | $2^4 \cdot 3^2 \cdot 5 \cdot 11$ | $M_{11}$ | Mathieu, 1861 |
| 95040 | $2^6 \cdot 3^3 \cdot 5 \cdot 11$ | $M_{12}$ | Mathieu, 1861 |
| 175560 | $2^3 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$ | $J_1$ | Janko, 1965 |
| 443520 | $2^7 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11$ | $M_{22}$ | Mathieu, 1861 |
| 604800 | $2^7 \cdot 3^3 \cdot 5^2 \cdot 7$ | $J_2$ | Janko, 1968 |

Các năm lấy từ bảng trong [@hiss2003]. Nhóm thứ hai là một người bạn cũ. Hai cách tráo mười hai lá bài trong Mục 1.1 sinh ra một nhóm cấp 95040, và Mục 11.3 cho thấy đó là $M_{12}$.

Liệu một con số như 7920 có thể ẩn trong một trong các họ vô hạn không? Mỗi họ có vô hạn nhóm, nhưng chính cấp đã loại trừ gần như tất cả các nhóm ấy.

::: example ex:cfsg-7920 (Không họ nào có một nhóm cấp 7920)
Các nhóm thay phiên có các cấp 60, 360, 2520, 20160 và các cấp lớn hơn, nên 7920 không nằm trong số đó. Bây giờ hãy nhìn @thm:liet-table. Mỗi cấp ở đó là $q^N$ nhân với một tích của các nhân tử $q^d \pm 1$ và có thể thêm $q^8 + q^4 + 1$, rồi chia cho một số $c$. Nếu $q$ là một lũy thừa của số nguyên tố $p$, thì $p$ không chia hết nhân tử nào trong các nhân tử này, và $p$ không chia hết $c$. Vậy $q^N$ là lũy thừa lớn nhất của $p$ chia hết cấp.

Với $7920 = 2^4 \cdot 3^2 \cdot 5 \cdot 11$, chỉ còn $q^N = 16, 9, 5$ hoặc $11$. Vậy $N \le 4$. Theo bảng, các kiểu với $N \le 4$ là $A_1$ với $N = 1$, ${}^2B_2$ với $N = 2$, các kiểu $A_2$, ${}^2A_2$ và ${}^2G_2$ với $N = 3$, và $C_2$ với $N = 4$.

- Với $N = 1$, các nhóm là $\mathrm{PSL}_2(q)$ với $q = 16, 9, 5, 11$. Cấp của chúng theo thứ tự đó là 4080, 360, 60 và 660.
- Với $N = 2$, ta sẽ cần $\mathrm{Sz}(4)$ hoặc $\mathrm{Sz}(3)$. Nhưng trong kiểu này $q$ là một lũy thừa của 2 với số mũ lẻ.
- Với $N = 3$, không lũy thừa nào phù hợp, vì 16, 9, 5 và 11 không phải là lập phương.
- Với $N = 4$, nhóm là $\mathrm{PSp}_4(2)$ có cấp 720. Nó không phải là nhóm đơn.

Các nhóm con hoán tử đơn của các ngoại lệ trong định lý có các cấp 360, 6048, 504 và 17971200. Vậy 7920 không phải là cấp của nhóm nào trong một họ.
:::

Chương trình của Mục 11.9 làm như thế với cả năm cấp và không tìm thấy nhóm nào trong một họ.

## Danh sách thứ hai có đầy đủ không?

Chiều kia khó hơn nhiều. Để nói rằng có 56 nhóm, ta phải biết rằng không thiếu nhóm đơn nào. Với các cấp nhỏ, ta có thể làm điều này bằng các định lý Sylow và bằng những phép đếm như trong Mục 4.7. Hölder xét các cấp đến 200 vào năm 1892. Cole đi đến 660, còn Miller và Ling đi đến 2001 vào năm 1900 [@solomon2001]. Với nhiều lý thuyết hơn và một máy tính, Marshall Hall tìm trong khoảng đến một triệu. Báo cáo của ông được công bố năm 1972 [@hall1972].

Với tất cả các cấp cùng một lúc, một phép tìm kiếm như thế là vô vọng. Không có số cuối cùng nào để thử. Điều ta có thể hy vọng là một định lý nói rằng: *các họ và hữu hạn nhóm khác, và không còn gì nữa*. Định lý ấy tồn tại. Phép đếm cho 56 nhóm của chúng tôi dùng nó, và chúng tôi đã so sánh các cấp với một danh sách đã công bố [@oeisa001034].

::: check chk:cfsg-opening
1. Vì sao bảng gồm 51 nhóm không chứa $\mathrm{PSL}_2(127)$?
2. Chứng minh rằng 175560 không phải là cấp của một nhóm trong một họ.
3. Trong danh sách mọi nhóm đơn xếp theo cấp, 7920 đứng giữa hai nhóm có các cấp 7800 và 9828. Đó là hai nhóm nào? Hãy viết cả hai dưới dạng $\mathrm{PSL}_2(q)$.
:::
