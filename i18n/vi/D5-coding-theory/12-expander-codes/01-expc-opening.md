---
title: "Mã từ các đồ thị thưa"
source: content/D5-coding-theory/12-expander-codes/01-expc-opening.md
source_hash: "87e2a522"
translator: agent
reviewed_by: ""
---

Chương 4 đã chỉ ra rằng tồn tại các mã tốt ở mọi tốc độ, nhưng không cho bộ giải mã nhanh nào cho chúng. Theo @prop:lcod-hard, ta không thể mong có một bộ giải mã nhanh dùng được cho mọi mã tuyến tính. Vì vậy ta chỉ đòi hỏi điều đó cho một họ mã.

Câu hỏi như sau. Có hay không một họ mã tốt tiệm cận cùng một bộ giải mã sửa được một tỉ lệ cố định các chữ cái sai bằng $O(n)$ phép toán ở độ dài $n$?

Chương này trả lời là có. Cả khoảng cách lẫn bộ giải mã đều đến từ cùng một tính chất của một đồ thị.

## Đồ thị của một ma trận kiểm tra

::: definition def:expc-tanner (Đồ thị Tanner)
Cho $H = (h_{ji})$ là một ma trận cỡ $m \times n$ trên $\mathbb{F}_q$, và $C = \{x \in \mathbb{F}_q^n : Hx^{\mathsf T} = 0\}$. **Đồ thị Tanner** của $H$ là [[bipartite-graph|đồ thị hai phía]] có $n$ vị trí ở bên trái và $m$ hàng của $H$, gọi là các phép kiểm tra, ở bên phải. Vị trí $i$ và phép kiểm tra $j$ được nối với nhau khi và chỉ khi $h_{ji} \ne 0$. Ta cũng gọi nó là một đồ thị Tanner của mã $C$.
:::

::: lean def:expc-tanner
:::

Ở đây các hàng của $H$ có thể phụ thuộc tuyến tính, nên $H$ không nhất thiết là một ma trận kiểm tra như trong @def:lcod-parity-check. Với $q = 2$, đồ thị xác định $H$, và do đó xác định mã. Ta viết $C(G)$ cho mã nhị phân của đồ thị $G$. Một từ thuộc $C(G)$ khi và chỉ khi tại mỗi phép kiểm tra, các chữ cái ở những vị trí được nối với nó có tổng bằng 0. Với $q > 2$, ta còn phải ghi phần tử $h_{ji}$ lên mỗi cạnh.

::: example ex:expc-seven (Mã Hamming độ dài 7)
Cho cột $i$ của $H$ là số $i$ viết trong hệ cơ số hai, với chữ số thấp nhất ở trên cùng:
$$ H = \begin{bmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{bmatrix} . $$
Trong @fig:expc-opening, các vị trí 1, 2 và 4 có bậc 1, vị trí 7 có bậc 3, và các vị trí còn lại có bậc 2. Mỗi phép kiểm tra có bậc 4. Từ $1110000$ là một từ mã. Phép kiểm tra 1 đọc các vị trí 1 và 3 của nó, phép kiểm tra 2 đọc 2 và 3, còn phép kiểm tra 3 không đọc chữ cái 1 nào.
:::

## Một mã, nhiều đồ thị

Một đồ thị Tanner thuộc về một ma trận, mà một mã có nhiều ma trận. Nếu cộng hàng 1 vào hàng 2 thì mã không đổi, nhưng phép kiểm tra 2 giờ có các vị trí 1, 2, 5 và 6. Ta cũng có thể thêm tổng của hai hàng làm một hàng mới. Mã không thay đổi, nhưng đồ thị có thêm một phép kiểm tra.

Một bộ giải mã làm việc trên đồ thị sẽ thấy những khác biệt này. Vì vậy câu hỏi về bộ giải mã trở thành câu hỏi về các đồ thị tốt. Ta muốn có ít cạnh, vì mỗi cạnh tốn công. Ta cũng muốn mỗi tập nhỏ các vị trí có nhiều phép kiểm tra khác nhau, để vài lỗi để lại nhiều dấu vết.

::: check chk:expc-opening
1. Phép kiểm tra $h_1 + h_2 + h_3$ của ma trận trong @ex:expc-seven đọc những vị trí nào, với $h_j$ là hàng $j$?
2. Hãy vẽ đồ thị Tanner với một phép kiểm tra của mã nhị phân gồm mọi từ trọng số chẵn độ dài 5. Hãy vẽ thêm một đồ thị cho mã lặp độ dài 5 với bốn phép kiểm tra.
3. Một đồ thị Tanner nhị phân có một vị trí bậc 0. Khoảng cách tối thiểu của mã của nó là bao nhiêu?
:::
