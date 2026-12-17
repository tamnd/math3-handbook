---
title: Bài tập
source: content/D3-graph-theory/05-vertex-coloring/exercises.md
source_hash: "ad17b13f"
translator: agent
reviewed_by: ""
---

::: exercise exr:vcol-degeneracy-small {level=1}
Tìm độ suy biến, số tô màu và sắc số của khối bát diện $K_{2,2,2}$, của lưới $3 \times 3$ và của $K_{3,5}$.
:::

::: exercise exr:vcol-mycielski-path {level=1}
Cho $P_3$ là đường đi $v_1 v_2 v_3$. Vẽ $M(P_3)$, đếm số đỉnh và số cạnh của nó, và tìm $\chi(M(P_3))$ và $\omega(M(P_3))$. Tìm một chu trình độ dài 5 trong $M(P_3)$.
:::

::: exercise exr:vcol-poly-small {level=1 compute=true}
Bằng phép xóa và phép co, tính các đa thức sắc độ của $K_4 - e$ và của [đồ thị nơ]{.idx}, gồm hai tam giác có chung một đỉnh. Kiểm tra cả hai kết quả bằng `ChromaticPolynomial` trong `examples/D3/coloring`.
:::

::: exercise exr:vcol-petersen-girth {level=2}
1. Mô tả đồ thị Petersen bằng các tập con 2 phần tử của $\{1, \dots, 5\}$, hai tập kề nhau khi chúng rời nhau. Chỉ ra rằng nó không có chu trình độ dài 3 hay 4, nên chu vi vòng của nó là 5.
2. Chỉ ra rằng một đồ thị 3-chính quy có chu vi vòng ít nhất 5 có ít nhất 10 đỉnh.
:::

::: exercise exr:vcol-edges-bound {level=2}
Dùng @thm:vcol-szekeres-wilf để chỉ ra rằng mọi đồ thị có $m$ cạnh đều có
$$ \chi(G) \le \frac{1}{2} + \sqrt{2m + \frac{1}{4}} . $$
Với những đồ thị nào thì dấu bằng xảy ra?
:::

::: exercise exr:vcol-critical-connected {level=2}
Cho $G$ là $k$-tới hạn.

1. Chỉ ra rằng $G$ liên thông.
2. Chỉ ra rằng $\chi(G - v) = \chi(G - e) = k - 1$ với mọi đỉnh $v$ và mọi cạnh $e$.
3. Cho $k \ge 4$. Dùng định lý Brooks để chỉ ra rằng một đồ thị $k$-tới hạn và $(k - 1)$-chính quy là $K_k$.
:::

::: exercise exr:vcol-wheel-polynomial {level=2 compute=true}
Cho $W_n$ là bánh xe với vành gồm $n$ đỉnh. Chỉ ra rằng
$$ P(W_n, k) = k \bigl( (k - 2)^n + (-1)^n (k - 2) \bigr) . $$
Suy ra $\chi(W_n)$ trong trường hợp chẵn và trong trường hợp lẻ của $n$. Kiểm tra công thức với $3 \le n \le 8$ bằng `ChromaticPolynomial` và đồ thị `Wheel(n)` của `examples/D1/coloring`.
:::

::: exercise exr:vcol-components {level=2}
1. Chỉ ra rằng đa thức sắc độ của một hợp rời là tích các đa thức của các phần.
2. Cho $G$ liên thông có $n$ đỉnh. Chỉ ra rằng hệ số $c_1$ của $k$ trong $P(G, k)$ có $(-1)^{n-1} c_1 > 0$.
3. Suy ra rằng số thành phần liên thông của $G$ là số $i$ nhỏ nhất với $c_i \ne 0$.
:::

::: exercise exr:vcol-critical-small {level=2 compute=true}
Dùng `ChromaticNumber` của `examples/D1/coloring`.

1. Kiểm tra rằng $W_5$ và con thoi Moser của @fig:vcol-hajos có $\chi = 4$, và bỏ đi một cạnh bất kỳ cho $\chi = 3$.
2. Giải thích vì sao phép kiểm tra các cạnh này cho thấy cả hai đồ thị đều là 4-tới hạn.
3. Vì sao không bánh xe nào có vành chẵn là 4-tới hạn?
:::

::: exercise exr:vcol-zykov {level=3}
Chứng minh @thm:vcol-zykov. Với cận dưới, lấy một cách tô bằng $k$ màu, và lần lượt chọn $x_1, x_2, \dots$ sao cho $x_i$ có một màu mà $x_1, \dots, x_{i-1}$ không có.
:::

::: exercise exr:vcol-hajos-critical {level=3}
Cho $G_1$ và $G_2$ là $k$-tới hạn với $k \ge 3$. Chứng minh rằng phép nối Hajós của chúng là $k$-tới hạn.
:::

::: exercise exr:vcol-chordal-polynomial {level=3 compute=true}
Cho $v_1, \dots, v_n$ là một thứ tự khử hoàn hảo của $G$, và cho $d_i$ là số đỉnh kề của $v_i$ đứng sau nó.

1. Chứng minh rằng $P(G, k) = \prod_{i=1}^{n} (k - d_i)$. Vậy đa thức sắc độ của một đồ thị dây cung chỉ có nghiệm nguyên.
2. Tính $P(G, k)$ với đồ thị của @fig:vcol-chordal, và kiểm tra bằng `ChromaticPolynomial`.
3. Chỉ ra rằng $C_4$ không phải là đồ thị dây cung bằng đa thức của nó.
:::

::: exercise exr:vcol-interval-chordal {level=3}
1. Chỉ ra rằng trong một đồ thị khoảng, khoảng có đầu mút phải nằm xa nhất về bên trái là một đỉnh đơn hình. Suy ra rằng các đồ thị khoảng là đồ thị dây cung.
2. Cho $S$ là cây thu được từ hình sao $K_{1,3}$ khi mỗi cạnh nhận một đỉnh mới ở giữa. Chỉ ra rằng $S$ là đồ thị dây cung nhưng không phải là đồ thị khoảng.
:::

::: exercise exr:vcol-brooks-paper {level=4}
R. L. Brooks phát biểu định lý của mình ở dạng sau [@brooks1941]. Cho $G$ là một đồ thị với $\Delta(G) = \Delta \ge 3$ không chứa $K_{\Delta + 1}$. Chứng minh rằng $\chi(G) \le \Delta$. Chỉ ra bằng một ví dụ rằng điều kiện $\Delta \ge 3$ là cần thiết.
:::

::: exercise exr:vcol-lovasz-paper {level=4}
Chứng minh của Lovász [@lovasz1975] không cần thứ tự theo khoảng cách. Cho $x, y, z$ như trong @lem:vcol-lovasz-triple, và cho $T$ là một cây khung bất kỳ của $G - y - z$ với gốc $x$.

1. Chỉ ra rằng thuật toán tham lam theo thứ tự $y$, $z$, rồi một thứ tự bất kỳ của $G - y - z$ trong đó mỗi đỉnh đứng trước đỉnh cha của nó trong $T$, dùng nhiều nhất $\Delta$ màu.
2. Chỉ ra rằng một đồ thị 3-liên thông không đầy đủ có thể được tô màu theo cách này trong thời gian $O(n + m)$.
:::

::: exercise exr:vcol-mycielski-critical {level=4 compute=true}
Chứng minh rằng phép dựng Mycielski [@mycielski1955] giữ tính tới hạn: nếu $G$ là $k$-tới hạn với $k \ge 2$, thì $M(G)$ là $(k + 1)$-tới hạn. Xét lần lượt ba loại cạnh $v_i v_j$, $u_i v_j$ và $u_i w$. Dùng chương trình để kiểm tra rằng đồ thị Grötzsch là 4-tới hạn.
:::

::: exercise exr:vcol-erdos-independence {level=4}
Dùng chứng minh của @thm:vcol-erdos-girth với $g = 3$, như trong bài báo của Erdős [@erdos1959]. Chỉ ra rằng với mọi $\varepsilon > 0$ và mọi $N$ lớn, có một đồ thị không có tam giác với $N$ đỉnh và $\alpha(G) < N^{2/3 + \varepsilon}$.
:::

::: exercise exr:vcol-dirac-small {level=4}
Theo tinh thần của Dirac [@dirac1952b], chứng minh rằng không đồ thị $k$-tới hạn nào có đúng $k + 1$ đỉnh. Trước hết chỉ ra rằng nếu $\chi(G) = n - 1$, thì $\overline{G}$ là một hình sao cùng với các đỉnh cô lập. Hãy đưa ra một đồ thị 4-tới hạn có 6 đỉnh.
:::
