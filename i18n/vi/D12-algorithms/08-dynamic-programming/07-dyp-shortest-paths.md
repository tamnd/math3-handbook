---
title: "Đường đi ngắn nhất như các quy hoạch động"
source: content/D12-algorithms/08-dynamic-programming/07-dyp-shortest-paths.md
source_hash: "9a1afe34"
translator: agent
reviewed_by: ""
---

## Ba bảng của Chương 6

Các thuật toán đường đi ngắn nhất của Chương 6 là các quy hoạch động, và các bài toán con của chúng giải thích thời gian chạy của chúng.

- Trong một đồ thị không chu trình, bài toán con của một đỉnh $v$ là khoảng cách từ $s$ tới $v$, và các cung của nó là các cung đi vào $v$. Thứ tự tôpô (@def:gra-topological) là một thứ tự của đồ thị bài toán con, và @alg:gra-dag-paths điền bảng trong $O(n + m)$ bước.
- Khi có chu trình, các khoảng cách tới các đỉnh phụ thuộc lẫn nhau, và đồ thị bài toán con sẽ có một chu trình. Bellman-Ford thêm một số đếm các cung: cho $d_k(v)$ là trọng số nhỏ nhất của một hành trình từ $s$ tới $v$ có nhiều nhất $k$ cung. Khi đó $d_k(v) = \min\bigl(d_{k-1}(v), \min_{(u, v)} (d_{k-1}(u) + w(u, v))\bigr)$, và $k \le n - 1$ là đủ khi không có chu trình âm. Đây là @alg:gra-bellman-ford, với $n$ vòng gồm $m$ phép nới lỏng.
- Floyd-Warshall giới hạn các đỉnh trong. Cho $d_k(i, j)$ là trọng số nhỏ nhất của một đường đi từ $i$ tới $j$ có các đỉnh trong nằm trong $\{1, \dots, k\}$. Một đường đi tốt nhất như vậy dùng $k$ một lần hoặc không dùng, nên $d_k(i, j) = \min\bigl(d_{k-1}(i, j), d_{k-1}(i, k) + d_{k-1}(k, j)\bigr)$. Bảng có $n^3$ mục, mỗi mục trong $O(1)$ bước (@alg:gra-floyd-warshall).

Trong mỗi trường hợp, tham số mới $k$ cắt các chu trình của đồ thị bài toán con, như $j$ đã làm với các tiền tố trong @sec:dyp-intervals.

## Nguyên lý tối ưu

Mọi chứng minh của chương này dùng một tính chất: một phần của một nghiệm tối ưu là một nghiệm tối ưu của một bài toán con. Bellman gọi đây là nguyên lý tối ưu [@bellman1957]. Với đường đi, nó được phát biểu như sau.

::: proposition prop:dyp-optimality (Đường đi con của đường đi ngắn nhất)
Cho $G$ là một đồ thị có hướng với trọng số trên các cung và không có chu trình nào có trọng số âm. Nếu $P$ là một đường đi ngắn nhất từ $s$ tới $t$, và $u$ đứng trước $v$ trên $P$, thì phần của $P$ từ $u$ tới $v$ là một đường đi ngắn nhất từ $u$ tới $v$.
:::

::: proof
Viết $P$ dưới dạng $P_1 P_2 P_3$, với $P_2$ là phần từ $u$ tới $v$. Nếu một đường đi $Q$ từ $u$ tới $v$ có trọng số nhỏ hơn $P_2$, thì hành trình $P_1 Q P_3$ sẽ có trọng số nhỏ hơn $P$. Một hành trình từ $s$ tới $t$ lặp lại một đỉnh thì chứa một chu trình, và bỏ chu trình đó không làm tăng trọng số, vì không có chu trình nào âm. Lặp lại cho tới khi hành trình là một đường đi. Điều này cho một đường đi từ $s$ tới $t$ nhẹ hơn $P$, điều này sai.
:::

::: lean prop:dyp-optimality
:::

Nguyên lý thất bại với đường đi đơn dài nhất, một đường đi không lặp lại đỉnh nào và có số cung lớn nhất. Một đường đi đơn dài nhất từ $s$ tới $t$ có thể chứa một phần từ $u$ tới $v$ không phải là dài nhất từ $u$ tới $v$. Ngoài ra, hai phần dài nhất không nhất thiết nối thành một đường đi đơn, vì chúng có thể có chung một đỉnh (@exr:dyp-longest-path). Các bài toán con không còn độc lập: đường đi tốt nhất từ $u$ tới $v$ phụ thuộc vào các đỉnh mà phần còn lại của đường đi đã dùng. Để ghi nhớ các đỉnh đó, trạng thái phải chứa một tập, như trong @thm:dyp-held-karp, và bảng trở nên lớn theo hàm mũ. Trong một đồ thị không chu trình, không đường đi nào có thể lặp lại một đỉnh, nguyên lý lại đúng, và đường đi dài nhất mất $O(n + m)$ bước.

::: check chk:dyp-shortest-paths
1. Viết $d_k(v)$ với $k = 0, 1, 2, 3$ cho đường đi $s \to a \to b \to c$ với mọi trọng số bằng 1.
2. Chứng minh của @prop:dyp-optimality dùng điều kiện không có chu trình nào âm ở đâu?
:::
