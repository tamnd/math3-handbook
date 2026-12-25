---
title: "Bài tập"
source: content/D7-extremal-combinatorics/10-flag-algebras/exercises.md
source_hash: "9460c19e"
translator: agent
reviewed_by: ""
---

::: exercise exr:flga-cycle-samples {level=1}
Tìm mật độ $d_0, \dots, d_3$ của bốn đồ thị trên ba đỉnh trong $C_5$ và trong $C_6$. Kiểm tra @eq:flga-edge-density trong cả hai trường hợp.
:::

::: exercise exr:flga-marked-three {level=1}
1. Cờ bù của một cờ có một đỉnh gốc lại là một cờ có một đỉnh gốc. Cờ nào là cờ bù của $\alpha_i$, với $i = 0, \dots, 5$?
2. Với mỗi đồ thị trong 11 đồ thị trên bốn đỉnh, hãy đếm các cờ mà bạn nhận được khi đánh dấu một đỉnh. Tổng bằng bao nhiêu?
:::

::: exercise exr:flga-edge-four {level=1}
Viết mật độ cạnh thành một tổ hợp của các đồ thị trên bốn đỉnh, bằng quy tắc dây chuyền. Dùng tổ hợp đó để tìm mật độ cạnh của $C_5$.
:::

::: exercise exr:flga-marked-edge {level=1}
Viết $e$ bằng các cờ $\alpha_0, \dots, \alpha_5$, và lấy trung bình của từng số hạng. Kiểm tra rằng kết quả là $\rho$, được viết bằng các đồ thị trên ba đỉnh.
:::

::: exercise exr:flga-edge-square {level=2}
Xét trong lớp mọi đồ thị.

1. Viết $e^3 = e \cdot e \cdot e$ bằng các cờ cỡ 4.
2. Viết $[\![ e^2 ]\!]$ và $[\![ e^3 ]\!]$ bằng các đồ thị. Tìm giá trị của chúng trong giới hạn của $K_{t,t}$ theo hai cách.
:::

::: exercise exr:flga-many-triangles {level=2}
Cho $\varphi$ là một giới hạn đồ thị, đặt $\rho = \varphi(K_2)$ và $\tau = \varphi(K_3)$.

1. Chứng minh rằng $\rho^2 \le \varphi(\frac13 D_2 + D_3)$ và $\rho \ge \varphi(\frac23 D_2 + D_3)$. Suy ra rằng $\tau \ge \rho (2\rho - 1)$.
2. Giả sử $\rho_0 > \frac12$. Chứng minh rằng tồn tại $\delta > 0$ và $n_0$ sao cho mọi đồ thị có $n \ge n_0$ đỉnh và mật độ cạnh ít nhất là $\rho_0$ đều có ít nhất là $\delta n^3$ tam giác.
:::

::: exercise exr:flga-random-limit {level=2}
Giả sử $0 \le p \le 1$. Với một đồ thị $F$ trên $\ell$ đỉnh, gọi $\varphi_p(F)$ là xác suất để một đồ thị ngẫu nhiên trên $[\ell]$ đẳng cấu với $F$. Ở đây, mỗi cặp đỉnh là một cạnh với xác suất $p$, độc lập với các cặp khác.

1. Chứng minh rằng $\varphi_p$ là một đồng cấu dương $\mathcal{A}^\emptyset \to \mathbb{R}$ cho lớp mọi đồ thị.
2. Với những giá trị $p$ nào thì $\varphi_p(D_0 + D_3) = \frac14$?
:::

::: exercise exr:flga-induced-path {level=2}
Tìm giá trị lớn nhất của $\varphi(D_2)$, trong đó $\varphi$ chạy trên các giới hạn đồ thị. Vậy ba đỉnh ngẫu nhiên có thể sinh ra một đường đi có hai cạnh thường xuyên đến mức nào?
:::

::: exercise exr:flga-rank-one {level=2}
Trong @ex:flga-mantel-matrix, thay $Q$ bằng một ma trận nửa xác định dương bất kỳ $\begin{pmatrix} a & b \\ b & c \end{pmatrix}$. Tính ba số $v(D_0), v(D_1), v(D_2)$. Chứng minh mà không dùng giới hạn rằng cận bằng $\frac12$ chỉ với một ma trận, và ma trận đó có hạng 1.
:::

::: exercise exr:flga-mix-certificates {level=2}
Hai chứng chỉ cho cùng một lớp, cùng một mục tiêu và cùng một số $m$ cho các cận $B_1$ và $B_2$. Giả sử $0 < \lambda < 1$.

1. Xây dựng một chứng chỉ cho một cận không vượt quá $\lambda B_1 + (1 - \lambda) B_2$.
2. Giả sử $B_1 = B_2 = B$, và giả sử $B$ là giá trị lớn nhất thực sự của $\varphi(T)$. Với những đồ thị $L$ nào thì $v(L) = B$ trong chứng chỉ mới?
:::

::: exercise exr:flga-four-cycles {level=2}
Gọi $N$ là cờ cỡ 3 có kiểu gồm hai đỉnh gốc *không kề nhau* và có đỉnh thứ ba kề với cả hai đỉnh gốc. Gọi $N'$ là cờ tương tự với hai đỉnh gốc *kề nhau*. Gọi $K_4^-$ là đồ thị $K_4$ bỏ đi một cạnh.

1. Chứng minh rằng $[\![ N^2 ]\!] + [\![ N'^2 ]\!] = \frac13 C_4 + \frac13 K_4^- + K_4$.
2. Chứng minh rằng tổng này ít nhất là $\rho^4$ trong mọi giới hạn.
:::

::: exercise exr:flga-ten-of-fourteen {level=2}
Chứng minh rằng các đồ thị $L_4$, $L_6$, $L_7$ và $L_{11}$ trong bảng của @lem:flga-pentagon-certificate không phải là đồ thị con cảm sinh của một đồ thị thổi phồng của ngũ giác. Chứng minh rằng mười đồ thị còn lại là đồ thị con cảm sinh của một đồ thị như vậy.
:::

::: exercise exr:flga-blowup-trick {level=3}
Cho $T$ là một đồ thị có $h$ đỉnh.

1. Giả sử $r \ge 3$, và giả sử $\varphi(T) \le B$ với mọi giới hạn của các đồ thị không chứa $K_r$. Chứng minh rằng mọi đồ thị không chứa $K_r$ có $n$ đỉnh có không quá $B n^h / h!$ đồ thị con cảm sinh đẳng cấu với $T$. Kết quả này cho ta điều gì khi $T = K_2$ và $r = 3$?
2. Theo @thm:esst-erdos-stone, với các giới hạn của đồ thị không chứa $C_5$, ta có $\rho \le \frac12$. Chứng minh rằng kết luận của Phần 1 sai với lớp này và $T = K_2$. Bước nào không còn đúng?
:::

::: exercise exr:flga-goodman-small {level=3}
Các cạnh của $K_n$ được tô bằng hai màu.

1. Giả sử $n = 2k$ là số chẵn. Chứng minh rằng số tam giác đơn sắc nhỏ nhất có thể là $2 \binom k3$. Với $n = 6$, số này bằng 2.
2. Chứng minh rằng với $n = 7$, số nhỏ nhất là 4.
:::

::: exercise exr:flga-two-thirds {level=3}
Cho $g$ là đường cong trong @eq:flga-razborov-curve.

1. Chứng minh mà không dùng @thm:flga-razborov rằng $\frac29$ là mật độ tam giác nhỏ nhất của một giới hạn có $\rho = \frac23$.
2. Chứng minh rằng $g'(\rho) = \frac{3 (t - 1)(t + w)}{t (t + 1)}$ bên trong mỗi khoảng. Suy ra rằng mỗi cung đều lõm.
3. Tìm hệ số góc của $g$ ở hai phía của $\rho = \frac23$, và so sánh chúng với hệ số góc của parabol.
:::

::: exercise exr:flga-no-finite-graph {level=3}
Cho $\varphi$ là một đồng cấu dương trên $\mathcal{A}^\emptyset$ cho lớp mọi đồ thị, và cho $G$ là một đồ thị có $n \ge 2$ đỉnh. Giả sử $\varphi(F) = p(F; G)$ với mọi đồ thị $F$ có không quá $n$ đỉnh. Chứng minh rằng đồ thị $G$ là đồ thị đầy đủ hoặc không có cạnh nào. Do đó giới hạn $\varphi_{1/2}$ của @exr:flga-random-limit không có đồ thị hữu hạn nào có cùng các mật độ.

*Gợi ý.* Giá trị $\varphi(G)$ bằng bao nhiêu? Sau đó dùng @thm:ramsey-finite.
:::

::: exercise exr:flga-complete-four {level=4 source=razborov2007}
Bài đọc có hướng dẫn này tìm một chứng chỉ chặt cho các đồ thị không chứa $K_4$, với $T = K_2$ và $m = 4$. Dùng kiểu 1 với các cờ $e, \bar e$, và kiểu gồm hai đỉnh gốc kề nhau với các cờ $N_\emptyset, N_1, N_2, N_{12}$. Chỉ số cho biết những đỉnh gốc nào kề với đỉnh thứ ba.

1. Tìm giá trị của mọi cờ này trong giới hạn của $K_{t,t,t}$. Những tổ hợp $a e + b \bar e$ nào có thể có mặt trong một chứng chỉ chặt?
2. Lấy bình phương của $e - 2\bar e$ và của $N_1 + N_2 - 2N_{12}$. Tìm trung bình của hai bình phương đó cho mười đồ thị $L \ne K_4$ trên bốn đỉnh.
3. Tìm hai hệ số sao cho $v(L) = \frac23$ với mọi đồ thị $L$ xuất hiện trong $K_{t,t,t}$. Kiểm tra các đồ thị còn lại.
4. Suy ra rằng mọi đồ thị không chứa $K_4$ có $n$ đỉnh có không quá $\frac{n^2}{3}$ cạnh.
5. Đọc trong bài báo gốc cách cùng một đại số xử lý các cấu trúc khác ngoài đồ thị.
:::

::: exercise exr:flga-list-fourteen {level=2 compute=true}
Viết một chương trình liệt kê các đồ thị không chứa tam giác trên năm đỉnh, sai khác đẳng cấu. Cho chương trình tìm mật độ của các đồ thị đó trong giới hạn của các đồ thị thổi phồng của ngũ giác, dưới dạng phân số chính xác. Kiểm tra rằng các mật độ có tổng bằng 1.
:::

::: exercise exr:flga-lean {level=2 lean=true}
Chứng minh bằng Lean rằng mọi cách tô các cạnh của $K_6$ bằng hai màu đều có ít nhất là hai tam giác đơn sắc. Dùng các số nguyên $x_{ij} \in \{0, 1\}$ cho các màu, và bất đẳng thức $(d - 2)(d - 3) \ge 0$ với các số nguyên $d$.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn cách mà một bình phương của một mật độ có thể chứng minh một điều về tam giác, với đồ thị của hình lập phương làm ví dụ.
2. Một máy tính tìm ra một chứng chỉ, và một chương trình thứ hai kiểm tra chứng chỉ đó. Đây có phải là một chứng minh không? Bạn muốn thấy những gì trước khi tin vào chứng minh đó?
3. Chứng minh cho ngũ giác không nói tại sao ngũ giác là hình dạng tốt nhất. Bạn có thể thấy đồ thị thổi phồng của ngũ giác ở đâu trong chứng chỉ?
4. Dự án nhỏ: chọn một đồ thị nhỏ $T$, và dùng một chương trình để tìm mật độ lớn nhất của $T$ trong các đồ thị không chứa tam giác trên 6, 7 và 8 đỉnh. Đoán giới hạn tốt nhất.
