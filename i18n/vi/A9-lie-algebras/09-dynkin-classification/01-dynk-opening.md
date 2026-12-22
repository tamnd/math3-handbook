---
title: "Chín sơ đồ"
source: content/A9-lie-algebras/09-dynkin-classification/01-dynk-opening.md
source_hash: "74cfc0b3"
translator: agent
reviewed_by: ""
---


Ta bắt đầu từ câu trả lời và ngắm nó trước khi chứng minh.

## Danh sách

Với mỗi sơ đồ của @fig:dynk-opening, bảng cho số nghiệm của hệ nghiệm và số chiều của đại số Lie đơn tương ứng.

| Kiểu | Điều kiện | Số nghiệm | Số chiều | Đại số |
| --- | --- | --- | --- | --- |
| $A_n$ | $n \geq 1$ | $n(n + 1)$ | $n(n + 2)$ | $\mathfrak{sl}_{n+1}$ |
| $B_n$ | $n \geq 2$ | $2n^2$ | $n(2n + 1)$ | $\mathfrak{so}_{2n+1}$ |
| $C_n$ | $n \geq 3$ | $2n^2$ | $n(2n + 1)$ | $\mathfrak{sp}_{2n}$ |
| $D_n$ | $n \geq 4$ | $2n(n - 1)$ | $n(2n - 1)$ | $\mathfrak{so}_{2n}$ |
| $E_6$ | | $72$ | $78$ | $\mathfrak{e}_6$ |
| $E_7$ | | $126$ | $133$ | $\mathfrak{e}_7$ |
| $E_8$ | | $240$ | $248$ | $\mathfrak{e}_8$ |
| $F_4$ | | $48$ | $52$ | $\mathfrak{f}_4$ |
| $G_2$ | | $12$ | $14$ | $\mathfrak{g}_2$ |

Chỉ số dưới là hạng, tức số đỉnh của sơ đồ. Trong mọi hàng số chiều là hạng cộng với số nghiệm. Đó là phân tích không gian nghiệm: mỗi nghiệm cho một đường thẳng, và đại số con xuyến tối đại có số chiều $n$. Ta đã tìm các số của bốn hàng đầu trong Chương 7. Ở đó $G_2$ là hệ nghiệm cuối cùng của mặt phẳng.

Các điều kiện đặt lên $n$ tránh sự lặp lại. Trong Chương 7 các tên $B_1$, $C_1$, $C_2$ và $D_3$ cũng có nghĩa, nhưng $B_1$ và $C_1$ là $A_1$, $C_2$ là $B_2$, và $D_3$ là $A_3$. Ta trở lại các trường hợp này trong Mục 9.8.

## Cách đọc một sơ đồ

Một sơ đồ có một đỉnh cho mỗi nghiệm đơn. Hai đỉnh không được nối, hoặc được nối bằng một nét, hoặc bằng hai hay ba nét với một mũi tên. Sơ đồ mã hóa các số nguyên $c_{ij} = \langle\alpha_i, \alpha_j\rangle$ theo quy tắc sau.

- $c_{ii} = 2$.
- Nếu các đỉnh $i$ và $j$ không được nối, thì $c_{ij} = c_{ji} = 0$.
- Nếu chúng được nối bằng một nét, thì $c_{ij} = c_{ji} = -1$.
- Nếu chúng được nối bằng $m \geq 2$ nét với một mũi tên từ $i$ đến $j$, thì $c_{ij} = -m$ và $c_{ji} = -1$.

Trong trường hợp cuối $\alpha_i$ là nghiệm dài hơn. Chẳng hạn, mũi tên của $G_2$ đi từ $2$ đến $1$. Vậy $c_{21} = -3$ và $c_{12} = -1$, và $\alpha_1$ ngắn. Đây là hai số nguyên của @ex:rsys-g2-coordinates.

::: example ex:dynk-read-f4 (Ma trận của $F_4$)
Sơ đồ của $F_4$ là một xích $1, 2, 3, 4$, với hai nét và một mũi tên từ $2$ đến $3$. Theo quy tắc trên $c_{23} = -2$ và $c_{32} = -1$, và các cặp đỉnh kề khác cho $-1$. Vậy các số nguyên ấy tạo thành ma trận
$$ \begin{pmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & -2 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 2 \end{pmatrix} . $$
Các nghiệm $\alpha_1$ và $\alpha_2$ dài, còn $\alpha_3$ và $\alpha_4$ ngắn.
:::

## Các câu hỏi

Một số đồ thị vắng mặt trong danh sách. Không có tam giác, không có đỉnh nào với bốn đỉnh kề, và không có sơ đồ nào với hai mũi tên. Một xích có thể rẽ nhánh với các nhánh có độ dài như ở $E_8$, nhưng đồ thị lớn hơn kế tiếp có dạng này thì không có mặt. Vậy có hai câu hỏi.

- Vì sao chỉ có chín kiểu này xuất hiện?
- Vì sao mỗi kiểu trong đó xuất hiện, trước hết như một hệ nghiệm rồi như một đại số Lie?

Các Mục 9.2 đến 9.5 trả lời câu hỏi thứ nhất. Chúng chỉ dùng hình học của những vectơ có ít góc khả dĩ. Mục 9.6 viết ra các hệ nghiệm. Các Mục 9.7 và 9.8 đi từ các hệ nghiệm đến các đại số.

::: check chk:dynk-opening
1. Viết ra các số nguyên $c_{ij}$ cho sơ đồ của $B_3$. Nghiệm đơn nào ngắn?
2. Ba kiểu trong bảng có một đại số với số chiều $78$. Đó là những kiểu nào?
3. Những đại số đơn nào trong bảng có hạng lẻ và nhiều nhất $24$ nghiệm?
:::
