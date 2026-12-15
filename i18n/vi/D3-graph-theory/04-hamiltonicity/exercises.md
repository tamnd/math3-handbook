---
title: Bài tập
source: content/D3-graph-theory/04-hamiltonicity/exercises.md
source_hash: "e5afe522"
translator: agent
reviewed_by: ""
---

::: exercise exr:ham-small {level=1}
Những đồ thị nào sau đây là đồ thị Hamilton, và những đồ thị nào có đường đi Hamilton: hình sao $K_{1,3}$, đồ thị hai phía đầy đủ $K_{2,3}$, bánh xe $W_n$ với $n \ge 3$, khối lập phương $Q_3$ và lăng trụ ngũ giác?
:::

::: exercise exr:ham-closure-small {level=1 compute=true}
Hãy dùng `examples/D3/hamilton`.

1. Dựng đồ thị của @fig:ham-closure, với danh sách cạnh trong chương trình vẽ hình của nó, và kiểm tra rằng `Closure` trả về $K_7$ và `Chvatal` trả về false.
2. Chạy `HeldKarp` trên đồ thị này và trên đồ thị Petersen.
3. Chạy `Toughness` trên chu trình $C_8$ và trên $K_{3,5}$, và so sánh với @chk:ham-toughness và @exr:ham-tough-kmn.
:::

::: exercise exr:ham-tough-kmn {level=1}
Cho $1 \le m \le n$ và $n \ge 2$. Chứng minh rằng $t(K_{m,n}) = m/n$. Với những $m$ và $n$ nào thì $K_{m,n}$ là 1-bền?
:::

::: exercise exr:ham-ore-edges {level=2}
Cho $G$ có $n \ge 3$ đỉnh và ít nhất $\binom{n-1}{2} + 2$ cạnh. Chứng minh rằng $G$ thỏa điều kiện Ore, nên nó là đồ thị Hamilton. Hãy tìm một đồ thị có $\binom{n-1}{2} + 1$ cạnh mà không là đồ thị Hamilton.
:::

::: exercise exr:ham-kmn {level=2}
Chứng minh rằng $K_{m,n}$ là đồ thị Hamilton khi và chỉ khi $m = n \ge 2$, và có đường đi Hamilton khi và chỉ khi $\lvert m - n \rvert \le 1$.
:::

::: exercise exr:ham-petersen-path {level=2}
Hãy tìm một đường đi Hamilton trong đồ thị Petersen. Chứng minh rằng không đường đi Hamilton nào của đồ thị Petersen có hai đầu mút kề nhau.
:::

::: exercise exr:ham-herschel {level=2}
Cho $G$ là đồ thị Herschel của @fig:ham-opening, với các phía có 5 và 6 đỉnh.

1. Chứng minh rằng $t(G) \le 5/6$.
2. Chứng minh rằng cả hai đầu mút của một đường đi Hamilton của $G$ đều nằm ở phía có 6 đỉnh.
3. Đồ thị là 3-liên thông với $\alpha(G) = 6$. @cor:ham-path-chvatal-erdos có áp dụng được không?
:::

::: exercise exr:ham-degree-sequences {level=2 compute=true}
Hãy viết một phiên bản của `Chvatal` nhận một danh sách bậc đã sắp xếp. Áp dụng nó cho các dãy $2, 2, 2, 2, 2$ và $2, 3, 3, 3, 3, 4$ và $1, 3, 3, 3, 4, 4$ và $2, 2, 3, 4, 4, 5, 5, 5$. Với mỗi dãy thỏa điều kiện, hãy dựng một đồ thị với các bậc này và tìm một chu trình Hamilton bằng `HeldKarp`. Việc dãy đầu tiên không thỏa cho bạn biết gì về $C_5$?
:::

::: exercise exr:ham-closure-traceable {level=3}
Cho $G$ có $n \ge 2$ đỉnh, và cho $u, v$ là hai đỉnh không kề nhau với $\deg(u) + \deg(v) \ge n - 1$. Chứng minh rằng $G$ có đường đi Hamilton khi và chỉ khi $G + uv$ có đường đi Hamilton. Hãy dùng @prop:ham-traceable. Suy ra rằng $G$ có đường đi Hamilton khi mọi hai đỉnh không kề nhau đều có tổng bậc ít nhất $n - 1$.
:::

::: exercise exr:ham-posa {level=3}
Hãy suy ra @cor:ham-posa từ @thm:ham-chvatal-degree.
:::

::: exercise exr:ham-grinberg-mod3 {level=3}
Cho $G$ là một đồ thị phẳng đã vẽ trong đó mọi mặt có độ dài 5 hoặc 8, trừ một mặt có độ dài 9. Chứng minh rằng $G$ không là đồ thị Hamilton. Grinberg đã dựng một đồ thị phẳng 3-chính quy, 3-liên thông loại này với 44 đỉnh [@grinberg1968].
:::

::: exercise exr:ham-petersen-minus {level=3}
Một đồ thị $G$ có $n \ge 4$ đỉnh là *hypohamilton* nếu nó không là đồ thị Hamilton và $G - v$ là đồ thị Hamilton với mọi đỉnh $v$.

1. Hãy tìm một chu trình Hamilton của đồ thị Petersen bỏ đi $u_0$. Đồ thị Petersen có một tự đẳng cấu đưa $u_0$ tới một đỉnh khác bất kỳ. Hãy kết luận rằng nó là hypohamilton.
2. Chứng minh rằng mọi đồ thị hypohamilton đều 3-liên thông.
:::

::: exercise exr:ham-line-graph {level=3}
Cho $G$ có ít nhất ba cạnh. Một đường đi không lặp cạnh khép kín $T$ của $G$ là *trội* nếu mọi cạnh của $G$ có một đầu mút nằm trên $T$. Chứng minh rằng nếu $G$ có một đường đi không lặp cạnh khép kín trội, thì đồ thị đường $L(G)$ của Chương 3 là đồ thị Hamilton.
:::

::: exercise exr:ham-tough-bounds {level=3}
Cho $G$ liên thông và không đầy đủ. Chứng minh rằng $\kappa(G)/\alpha(G) \le t(G) \le \kappa(G)/2$. Hãy kiểm tra cả hai cận trên đồ thị Petersen.
:::

::: exercise exr:ham-bondy-paper {level=4}
Một đồ thị là *liên thông Hamilton* nếu mọi hai đỉnh đều là hai đầu mút của một đường đi Hamilton. Cho $G$ có $n \ge 3$ đỉnh, và cho $u, v$ là hai đỉnh không kề nhau với $\deg(u) + \deg(v) \ge n + 1$. Chứng minh rằng $G$ liên thông Hamilton khi và chỉ khi $G + uv$ liên thông Hamilton [@bondy1976]. Với hai đỉnh $x, y$, hãy thêm một đỉnh mới $z$ kề với $x$ và $y$, và áp dụng @thm:ham-closure.
:::

::: exercise exr:ham-chvatal-erdos-paper {level=4}
Chứng minh rằng một đồ thị $G$ với $\kappa(G) \ge \alpha(G) + 1$ là liên thông Hamilton [@chvatal1972]. Với hai đỉnh $x, y$, hãy lấy một đường đi dài nhất $P$ từ $x$ tới $y$ và một đỉnh $w$ nằm ngoài nó, và đi theo chứng minh của @thm:ham-chvatal-erdos với một quạt từ $w$ tới $P$.
:::

::: exercise exr:ham-posa-lemma {level=4}
Cho $P = x_0 x_1 \dots x_k$ là một đường đi dài nhất của $G$. Một phép quay tại một cạnh $x_k x_i$ với $i < k - 1$ giữ nguyên $x_0$ và cho đầu mút mới $x_{i+1}$. Gọi $R$ là tập các đầu mút của các đường đi nhận được từ $P$ bằng một dãy các phép quay. Gọi $N(R)$ là tập các đỉnh nằm ngoài $R$ có một láng giềng trong $R$. Gọi $R^-$ là tập các đỉnh đứng ngay trước một đỉnh của $R$ trên $P$, và $R^+$ là tập các đỉnh đứng ngay sau một đỉnh như thế. Hãy chứng minh bổ đề Pósa: $N(R) \subseteq R^- \cup R^+$, và do đó $\lvert N(R) \rvert \le 2 \lvert R \rvert - 1$.
:::
