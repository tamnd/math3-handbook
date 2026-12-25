---
title: "Khoảng cách từ độ giãn nở"
source: content/D5-coding-theory/12-expander-codes/04-expc-distance.md
source_hash: "85f7afb1"
translator: agent
reviewed_by: ""
---

Một từ mã là một từ mà không phép kiểm tra nào nhìn thấy lỗi của nó. Nếu tập các vị trí có chữ cái khác không của nó có một láng giềng duy nhất thì phép kiểm tra đó sẽ thấy đúng một chữ cái khác không. Điều này không thể xảy ra.

::: theorem thm:expc-distance (Độ giãn nở cho khoảng cách)
Cho $H$ là một ma trận trên $\mathbb{F}_q$ có đồ thị Tanner là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ với $\alpha \ge 1/2$, và cho $C = \{x : Hx^{\mathsf T} = 0\}$. Khi đó mọi từ mã khác không của $C$ có trọng số lớn hơn $\gamma n$. Vì vậy nếu $C \ne \{0\}$ thì $d(C) > \gamma n$.
:::

::: proof
Cho $x \in C$ khác không, và gọi $S$ là tập các vị trí có $x_i \ne 0$. Giả sử $|S| \le \gamma n$. Theo @thm:expc-unique, tập $S$ có một láng giềng duy nhất $j$, chỉ được nối với $i \in S$. Trong tổng $\sum_k h_{jk} x_k = 0$, chỉ có số hạng $h_{ji} x_i$ khác 0. Đây là một mâu thuẫn. Khẳng định về $d(C)$ suy ra từ @thm:lcod-min-weight.
:::

::: lean thm:expc-distance
:::

Chứng minh không nhìn vào các phần tử của $H$. Bất kỳ số khác không nào trên các cạnh cũng cho cùng một cận.

::: definition def:expc-expander-code (Mã giãn nở)
Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ với $\alpha \ge 1/2$ và các phép kiểm tra có bậc nhiều nhất là $d$. Mã nhị phân $C(G)$ là một **mã giãn nở** của $G$.
:::

::: lean def:expc-expander-code
:::

Cận $d$ có ý nghĩa với bộ giải mã: nó giới hạn khối lượng công việc tại một phép kiểm tra. Với khoảng cách, nó không đóng vai trò gì.

::: example ex:expc-lines-distance (Mã của các điểm và các đường thẳng)
Đồ thị của @ex:expc-lines cho một mã nhị phân độ dài 169 và số chiều 36, với các phép kiểm tra bậc 13. Theo @thm:expc-distance, khoảng cách tối thiểu của nó ít nhất là 7. Một lập luận trực tiếp cho kết quả tốt hơn. Cho $i$ là một vị trí có chữ cái 1. Mỗi phép kiểm tra trong 11 phép kiểm tra của nó có một chữ cái 1 thứ hai. Đó là 11 vị trí khác nhau, vì hai điểm có nhiều nhất một đường thẳng chung. Vậy khoảng cách ít nhất là 12.
:::

## Mã tốt từ các đồ thị ngẫu nhiên

Trong đồ thị ngẫu nhiên của @thm:expc-random, một phép kiểm tra có thể có bậc lớn. Ta tách các phép kiểm tra như vậy.

::: proposition prop:expc-good (Mã giãn nở là tốt tiệm cận) {lean="none: dựa trên thm:expc-random"}
Cho $0 < R < 1$. Tồn tại $\gamma > 0$ và $d$ có tính chất sau. Với mọi $n$ đủ lớn, có một đồ thị giãn nở hai phía $(5, \gamma, 3/4)$, gọi là $G$, với $n$ vị trí và các phép kiểm tra bậc nhiều nhất là $d$. Mã $C(G)$ của nó có tốc độ ít nhất là $R$. Các mã này tạo thành một họ mã tốt tiệm cận.
:::

::: proof
Đặt $\beta = (1 - R)/2$ và $m = \lceil \beta n \rceil$. Vì $3/4 < 1 - 1/5$, @thm:expc-random cho một $\gamma$ sao cho với mọi $n$ đủ lớn, có một đồ thị $G_0$ với $m$ phép kiểm tra là đồ thị giãn nở hai phía $(5, \gamma, 3/4)$.

Đặt $d = \lceil 20/(1 - R) \rceil$. Thay mỗi phép kiểm tra bậc $D \ge 1$ trong $G_0$ bằng $\lceil D/d \rceil$ phép kiểm tra. Chia $D$ cạnh của nó cho các phép kiểm tra mới, sao cho mỗi phép kiểm tra nhận nhiều nhất $d$ cạnh và ít nhất một cạnh. Bỏ các phép kiểm tra bậc 0. Gọi đồ thị mới là $G$. Mỗi vị trí vẫn có năm phép kiểm tra khác nhau. Một phép kiểm tra trong $N(S)$ được thay bằng các phép kiểm tra mà trong đó có ít nhất một phép được nối với $S$. Vậy $|N(S)|$ không nhỏ đi, và $G$ cũng là một đồ thị giãn nở hai phía $(5, \gamma, 3/4)$.

Các bậc $D$ có tổng bằng $5n$, và $\lceil D/d \rceil \le 1 + D/d$. Vậy $G$ có nhiều nhất
$$ m + \frac{5n}{d} \le \frac{(1 - R)n}{2} + 1 + \frac{(1 - R)n}{4} = \frac{3(1 - R)n}{4} + 1 $$
phép kiểm tra. Với $n \ge 4/(1 - R)$, số này nhiều nhất là $(1 - R)n$. Theo @prop:expc-ldpc-rate, tốc độ của $C(G)$ ít nhất là $R$. Theo @thm:expc-distance, khoảng cách tương đối lớn hơn $\gamma$.
:::

Tốc độ có thể là một số bất kỳ nhỏ hơn 1, nhưng khi đó $\gamma$ nhỏ. Các mã trên đường cong Gilbert-Varshamov của Chương 4 có khoảng cách lớn hơn nhiều. Các mã giãn nở có một điều khác: đồ thị của chúng chỉ cho bộ giải mã biết phải làm gì.

::: check chk:expc-distance
1. Một đồ thị Tanner là một đồ thị giãn nở hai phía $(5, 1/100, 3/5)$ với 2000 vị trí. @thm:expc-distance, vốn cần $\alpha \ge 1/2$, nói gì về khoảng cách của một mã $C \ne \{0\}$ của đồ thị này?
2. Chứng minh của @prop:expc-good dùng $c = 5$ ở đâu? Liệu $c = 4$ có dùng được không?
3. Một phép kiểm tra bậc 7 được tách với $d = 3$. Có bao nhiêu phép kiểm tra mới, và vì sao mã mới nằm trong mã cũ?
:::
