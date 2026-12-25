---
title: "Ràng buộc hiệu"
source: content/D12-algorithms/06-graph-algorithms/07-gra-difference-constraints.md
source_hash: "48713a1d"
translator: agent
reviewed_by: ""
---

Một kế hoạch công việc đặt ra các quy tắc như “công việc 2 bắt đầu muộn nhất 3 giờ sau công việc 1” và “công việc 4 bắt đầu sớm nhất 3 giờ trước công việc 2”. Với $x_i$ là thời điểm bắt đầu của công việc $i$, các quy tắc này đọc là $x_2 - x_1 \le 3$ và $x_4 - x_2 \le -3$. Một **hệ ràng buộc hiệu** là một tập hữu hạn các bất đẳng thức $x_j - x_i \le b$ với các ẩn $x_1, \dots, x_n$, trong đó $b$ là các số thực. Nếu $x$ là một nghiệm thì $x + c$ cũng vậy với mọi hằng số $c$, vì các hiệu không thay đổi.

Đồ thị ràng buộc có một đỉnh $v_i$ cho mỗi ẩn, một cung $(v_i, v_j)$ có trọng số $b$ cho mỗi ràng buộc $x_j - x_i \le b$, và một đỉnh thêm $v_0$ với một cung $(v_0, v_i)$ có trọng số 0 tới mỗi $v_i$. Bất đẳng thức $x_j \le x_i + b$ có dạng của bất đẳng thức tam giác $\delta(v_0, v_j) \le \delta(v_0, v_i) + w(v_i, v_j)$, và đó là toàn bộ ý tưởng.

::: proposition prop:gra-difference-constraints (Ràng buộc hiệu và chu trình âm) {lean="none: thư viện này chỉ có một chiều, rằng có nghiệm thì không có chu trình âm, chưa có chiều ngược lại"}
Một hệ ràng buộc hiệu có nghiệm khi và chỉ khi đồ thị ràng buộc của nó không có chu trình âm. Khi đó $x_i = \delta(v_0, v_i)$ là một nghiệm, và thuật toán Bellman-Ford từ $v_0$ tìm ra nghiệm đó, hoặc báo rằng không có nghiệm, trong $O(n(n + m))$ bước với $m$ ràng buộc.
:::

::: proof
Giả sử không có chu trình âm. Đỉnh $v_0$ tới được mọi đỉnh, nên mỗi $\delta(v_0, v_i)$ hữu hạn. Với mỗi ràng buộc $x_j - x_i \le b$, một đường đi ngắn nhất tới $v_i$ tiếp theo bởi cung $(v_i, v_j)$ là một hành trình tới $v_j$, nên $\delta(v_0, v_j) \le \delta(v_0, v_i) + b$. Vậy $x_i = \delta(v_0, v_i)$ thỏa mãn mọi ràng buộc.

Cho $C = (v_{i_0}, v_{i_1}, \dots, v_{i_k} = v_{i_0})$ là một chu trình âm. Nó không đi qua $v_0$, vì không cung nào đi vào $v_0$. Mỗi cung của nó là một ràng buộc $x_{i_t} - x_{i_{t-1}} \le b_t$. Cộng $k$ bất đẳng thức này với $x$ bất kỳ. Các vế trái có tổng bằng 0, và các vế phải có tổng bằng $w(C) < 0$. Vậy không $x$ nào thỏa mãn tất cả chúng. Đồ thị ràng buộc có $n + 1$ đỉnh và $m + n$ cung, nên @thm:gra-bellman-ford cho cận đó.
:::

@fig:gra-difference-constraints cho thấy năm ràng buộc với bốn ẩn. Thuật toán Bellman-Ford cho $x = (-3, 0, -2, -3)$, và mọi ràng buộc đều đúng, bốn trong số đó xảy ra dấu bằng. Nếu cận cuối cùng $-3$ được hạ xuống $-4$, thì chu trình $v_1, v_2, v_4, v_1$ có trọng số $3 - 4 + 0 = -1$. Thật vậy, tổng của $x_2 - x_1 \le 3$, $x_4 - x_2 \le -4$ và $x_1 - x_4 \le 0$ cho $0 \le -1$, nên hệ đó không có nghiệm. Hàm `SolveDifference` của gói Go dựng đồ thị và chạy `BellmanFord`. Phép thử của nó kiểm tra mọi ràng buộc của nghiệm và so sánh kết luận với Floyd-Warshall trên các hệ ngẫu nhiên.

::: figure fig:gra-difference-constraints {fig=d12-gra-difference-constraints width=0.9}
Trái: các ràng buộc $x_2 - x_1 \le 3$, $x_3 - x_2 \le -2$, $x_4 - x_3 \le 1$, $x_1 - x_4 \le 0$ và $x_4 - x_2 \le -3$. Phải: đồ thị ràng buộc với đỉnh thêm $v_0$ và các cung trọng số 0 của nó, vẽ nét đứt. Mỗi đỉnh $v_i$ mang $\delta(v_0, v_i)$, tức nghiệm $x = (-3, 0, -2, -3)$.
:::

Các ràng buộc có dạng $x_i \le b$ hay $x_i \ge b$ cũng phù hợp: chúng là $x_i - x_0 \le b$ và $x_0 - x_i \le -b$ với thêm một ẩn $x_0$, và một nghiệm được tịnh tiến sao cho $x_0 = 0$. Một bài toán quy hoạch tuyến tính cho phép các bất đẳng thức tuyến tính tổng quát. Các hệ hiệu là trường hợp riêng mà đường đi ngắn nhất giải được, và C7 xử lý trường hợp tổng quát.

::: check chk:gra-difference-constraints
1. Viết đồ thị ràng buộc của $x_2 - x_1 \le 1$, $x_3 - x_2 \le 1$, $x_1 - x_3 \le -3$. Hệ này có nghiệm không?
2. Nghiệm nào của @fig:gra-difference-constraints có $x_2 = 10$?
:::
