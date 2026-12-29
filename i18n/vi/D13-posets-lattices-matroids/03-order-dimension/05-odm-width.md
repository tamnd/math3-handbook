---
title: "Số chiều và độ rộng"
source: content/D13-posets-lattices-matroids/03-order-dimension/05-odm-width.md
source_hash: "9eec0916"
translator: agent
reviewed_by: ""
---

Một xích cần một mở rộng tuyến tính. Mục này chỉ ra rằng một tập sắp thứ tự chia được thành $w$ xích cần nhiều nhất $w$ mở rộng. Công cụ là một mở rộng tuyến tính cho mỗi xích, đặt các phần tử của xích cao nhất mà thứ tự cho phép.

::: lemma lem:odm-chain-up (Một xích được đẩy lên) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $C$ là một xích của một tập sắp thứ tự hữu hạn $P$. Khi đó có một mở rộng tuyến tính $L$ của $P$ đặt $y$ trước $c$ với mọi $c \in C$ và mọi $y \in P$ mà $y \parallel c$.
:::

::: proof
Cho $S$ là tập các cặp $(c, y)$ trong đó $c \in C$ và $y \parallel c$. Ta cần một mở rộng đảo mọi cặp của $S$. Theo @lem:odm-alternating, chỉ cần chỉ ra rằng không có chu trình xen kẽ nào chỉ gồm các cặp trong $S$.

Giả sử $(c_1, y_1), \dots, (c_k, y_k)$ là một chu trình như vậy, tức là $c_i \le y_{i+1}$ với mọi $i$, trong đó $y_{k+1} = y_1$. Các phần tử $c_1, \dots, c_k$ nằm trong xích $C$, nên có một phần tử lớn nhất trong số đó, chẳng hạn $c_j$. Khi đó
$$ c_{j+1} \le c_j \le y_{j+1} , $$
trong đó $c_{k+1} = c_1$. Vậy $c_{j+1} \le y_{j+1}$, mâu thuẫn với $c_{j+1} \parallel y_{j+1}$.
:::

Chứng minh chỉ dùng điều sau: các phần tử thứ nhất của các cặp so sánh được với nhau. @fig:odm-chain-up cho thấy một mở rộng như vậy cho một xích có ba phần tử.

::: figure fig:odm-chain-up {fig=d13-odm-chain-up width=0.7}
Bên trái: một tập sắp thứ tự có sáu phần tử và xích $C = \{c_1, c_2, c_3\}$, được tô màu. Bên phải: mở rộng tuyến tính $L = x \, z \, c_1 \, y \, c_2 \, c_3$, đọc từ dưới lên trên. Mỗi $c_i$ đứng sau mọi phần tử không so sánh được với $c_i$: $x$ và $z$ đứng trước $c_1$, các phần tử $x, y, z$ đứng trước $c_2$, và $y$ và $z$ đứng trước $c_3$.
:::

Bây giờ hãy nhắc lại độ rộng $w(P)$, tức là số phần tử lớn nhất của một phản xích (@def:dlw-width), và định lý Dilworth: một tập sắp thứ tự hữu hạn có độ rộng $w$ là hợp của $w$ xích (@thm:dlw-dilworth).

::: proposition prop:odm-width (Số chiều không vượt quá độ rộng) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn khác rỗng. Khi đó $\dim P \le w(P)$.
:::

::: proof
Đặt $w = w(P)$. Theo @thm:dlw-dilworth, $P$ là hợp của các xích $C_1, \dots, C_w$. Với mỗi $i$, cho $L_i$ là một mở rộng tuyến tính mà @lem:odm-chain-up cho ứng với xích $C_i$. Cho $x \parallel y$. Phần tử $x$ nằm trong một xích $C_i$ nào đó, và khi đó $L_i$ đặt $y$ trước $x$. Vậy $L_1, \dots, L_w$ là một bộ hiện thực, và $\dim P \le w$.
:::

Cận này là chính xác với các ví dụ chuẩn. Trong $S_n$, các phần tử $a_1, \dots, a_n$ lập thành một phản xích, và $S_n$ là hợp của $n$ xích $\{a_i, b_{i+1}\}$, trong đó $b_{n+1} = b_1$. Vậy $w(S_n) = n = \dim S_n$. Cận này cũng có thể cách xa giá trị thật: một phản xích có $n \ge 2$ phần tử có độ rộng $n$ và số chiều $2$. Một tập sắp thứ tự có độ rộng $2$ mà không phải là xích thì có số chiều đúng bằng $2$.

::: check chk:odm-width

1. Với xích $C = \{a, b\}$ của $2 + 1$, trong đó $a < b$ và $c$ đứng riêng, hãy tìm mở rộng tuyến tính của @lem:odm-chain-up.
2. Cho $P$ có các phần tử $1, \dots, 6$, sắp thứ tự theo quan hệ chia hết. Tìm độ rộng của $P$ và một cách phân hoạch $P$ thành đúng số xích đó. @prop:odm-width cho cận nào?
3. Trong chứng minh của @lem:odm-chain-up, vì sao cần phần tử lớn nhất $c_j$, mà không thể lấy một phần tử bất kỳ của chu trình?
:::
