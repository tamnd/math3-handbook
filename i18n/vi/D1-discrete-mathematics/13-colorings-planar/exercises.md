---
title: Bài tập
source: content/D1-discrete-mathematics/13-colorings-planar/exercises.md
source_hash: "6812cf0b"
translator: agent
reviewed_by: ""
---

::: exercise exr:col-small-graphs {level=1}
Tìm sắc số của mỗi đồ thị. Trong mỗi trường hợp hãy cho một cách tô màu và một lập luận cho cận dưới.

1. Đồ thị hai phía đầy đủ $K_{2,3}$.
2. Bánh xe $W_6$: một tâm được nối với sáu đỉnh của một chu trình $C_6$.
3. Đồ thị Petersen. (Nó có các đỉnh ngoài $0, \dots, 4$ với các cạnh $\{i, i+1 \bmod 5\}$, các đỉnh trong $5, \dots, 9$ với các cạnh $\{5 + i, 5 + (i + 2 \bmod 5)\}$, và các nan hoa $\{i, 5 + i\}$.)
4. Phần bù của $C_5$, trong đó hai đỉnh được nối khi chúng không kề nhau trên chu trình.
:::

::: exercise exr:col-greedy-run {level=1}
Đồ thị $G$ có các đỉnh $1, \dots, 6$ và các cạnh $12, 13, 23, 34, 45, 46, 56$.

1. Chạy @alg:greedy-coloring theo thứ tự $1, 2, 3, 4, 5, 6$ và theo thứ tự $5, 6, 4, 1, 2, 3$. Mỗi thứ tự dùng bao nhiêu màu?
2. Tìm $\chi(G)$.
3. Sắp xếp các đỉnh như Welsh và Powell làm, và tính cận @eq:col-welsh-powell.
:::

::: exercise exr:col-euler-check {level=1}
1. Một đồ thị phẳng đã vẽ liên thông có 8 đỉnh và mọi mặt có độ dài 3. Nó có bao nhiêu cạnh và bao nhiêu mặt?
2. Một đồ thị phẳng đã vẽ liên thông có 12 cạnh và 5 mặt. Nó có bao nhiêu đỉnh?
3. Vẽ một đồ thị phẳng đã vẽ có 5 đỉnh và 7 cạnh, liệt kê các mặt của nó cùng độ dài của chúng, và kiểm tra rằng tổng các độ dài bằng $2e$ và $v - e + f = 2$.
:::

::: exercise exr:col-edge-small {level=1}
Tìm chỉ số sắc của mỗi đồ thị, với một cách tô màu cạnh và một cận dưới.

1. Đường đi có 6 đỉnh.
2. Đồ thị đầy đủ $K_4$ và đồ thị đầy đủ $K_5$.
3. Đồ thị hai phía đầy đủ $K_{2,3}$.
4. Bánh xe $W_4$: một tâm được nối với bốn đỉnh của một chu trình $C_4$.
:::

::: exercise exr:col-euler-components {level=2}
Cho $G$ là một đồ thị phẳng đã vẽ có $v$ đỉnh, $e$ cạnh, $f$ mặt và $k$ thành phần liên thông.

1. Chứng minh rằng $v - e + f = 1 + k$. (Gợi ý: dùng quy nạp theo $e$ như trong @thm:euler-formula, và chú ý chỗ chứng minh thay đổi.)
2. Chứng minh rằng cận $e \le 3v - 6$ của @prop:planar-edge-bound đúng với mọi đồ thị phẳng có $v \ge 3$, liên thông hay không. (Gợi ý: áp dụng nó cho mỗi thành phần liên thông có ít nhất 3 đỉnh, và xét riêng các đồ thị mà mọi thành phần liên thông có nhiều nhất 2 đỉnh.)
:::

::: exercise exr:col-petersen-nonplanar {level=2}
Chu vi vòng (girth) của một đồ thị có chu trình là độ dài của chu trình ngắn nhất của nó.

1. Cho $G$ là một đồ thị phẳng liên thông có một chu trình, với chu vi vòng $g \ge 3$. Chứng minh rằng $e \le \frac{g}{g - 2}(v - 2)$.
2. Kiểm tra rằng các trường hợp $g = 3$ và $g = 4$ cho hai cận của @prop:planar-edge-bound.
3. Đồ thị Petersen có $v = 10$, $e = 15$ và chu vi vòng 5. Chứng minh rằng nó không phẳng.
:::

::: exercise exr:col-random-orders {level=2 compute=true}
Viết một chương trình chạy @alg:greedy-coloring trên một đồ thị theo thứ tự Welsh-Powell và theo $T$ thứ tự ngẫu nhiên lấy từ một bộ sinh có hạt giống, và báo cáo số màu ít nhất tìm được, như `BestOfRandomOrders` trong `examples/D1/coloring` làm.

1. Chạy nó trên đồ thị vương miện có $2m$ đỉnh với $m = 4, 8, 16$ và $T = 100$. Nó có tìm được 2 màu không?
2. Chạy nó trên đồ thị Petersen và trên đồ thị Mycielski của $C_5$ (xem @exr:col-mycielski), có sắc số lần lượt là 3 và 4. Một thứ tự ngẫu nhiên tìm được sắc số thường xuyên đến mức nào?
3. Với các đồ thị ngẫu nhiên có 50 đỉnh, trong đó mỗi cặp là một cạnh với xác suất $1/2$, hãy so sánh số màu tốt nhất với $\Delta + 1$ và với cận @eq:col-welsh-powell.
:::

::: exercise exr:col-lean-cycle {level=2 lean=true}
Trong Lean với Mathlib, `SimpleGraph.cycleGraph n` là chu trình trên `Fin n`, và `G.chromaticNumber` là sắc số trong `ℕ∞`. Định lý `SimpleGraph.chromaticNumber_cycleGraph_of_odd` nói rằng `(cycleGraph n).chromaticNumber = 3` khi `2 ≤ n` và `Odd n`.

1. Phát biểu và chứng minh trong Lean rằng `(SimpleGraph.cycleGraph 7).chromaticNumber = 3`.
2. Định lý `SimpleGraph.Colorable.mono_left` nói rằng một đồ thị con `G ≤ G'` của một đồ thị `G'` tô được bằng `n` màu thì cũng tô được bằng `n` màu. Dùng nó để chứng minh rằng một đồ thị `G ≤ completeGraph (Fin 5)` trên `Fin 5` tô được bằng 5 màu.
3. Giải thích vì sao phần 2 khớp với nhận xét sau @ex:col-wheel.
:::

::: lean exr:col-lean-cycle
:::

::: exercise exr:col-lean-bipartite {level=3 lean=true}
Định lý `SimpleGraph.Walk.three_le_chromaticNumber_of_odd_loop` nói rằng một đồ thị có một đường đi khép kín độ dài lẻ có sắc số ít nhất 3.

1. Tìm định lý này và định nghĩa của `SimpleGraph.Walk` trong Mathlib, và viết bằng lời một đường đi khép kín độ dài lẻ là gì.
2. Chứng minh trong Lean rằng đồ thị đầy đủ trên `Fin 3` có sắc số ít nhất 3, bằng một đường đi khép kín độ dài 3.
3. Một đường đi khép kín độ dài lẻ không nhất thiết là một chu trình. Hãy chứng minh trên giấy rằng mỗi đường đi khép kín độ dài lẻ chứa một chu trình độ dài lẻ, để định lý khớp với @cor:col-three-odd-cycle.
:::

::: lean exr:col-lean-bipartite
:::

::: exercise exr:col-degeneracy {level=3}
Một đồ thị $G$ là $d$-suy biến nếu mỗi đồ thị con của nó có ít nhất một đỉnh có một đỉnh bậc nhiều nhất $d$.

1. Chứng minh rằng một đồ thị $d$-suy biến có $\chi(G) \le d + 1$. (Gợi ý: lặp đi lặp lại việc bỏ một đỉnh có bậc nhỏ nhất, và tô màu theo thứ tự ngược lại.)
2. Chứng minh rằng các đồ thị phẳng là 5-suy biến, và suy ra lại @prop:col-six-colors.
3. Chứng minh rằng các cây là 1-suy biến, và một đồ thị $d$-suy biến có $n$ đỉnh có nhiều nhất $dn$ cạnh.
4. Chứng tỏ rằng với mọi đồ thị, cận của phần 1 ít nhất cũng tốt bằng @thm:greedy-bound.
:::

::: exercise exr:col-five-color {level=3}
Viết ra chứng minh của @thm:five-color một cách đầy đủ chi tiết.

1. Giải thích vì sao $G - v$ là phẳng và vì sao thứ tự theo chiều kim đồng hồ của các đỉnh kề của $v$ được xác định tốt.
2. Trong trường hợp $v_3 \in K$, chứng minh rằng đường đi $P$ và các cạnh $v v_1$ và $v v_3$ tạo thành một chu trình.
3. Giải thích vì sao $v_2$ và $v_4$ không nằm trên $C$, và vì sao mọi đường đi từ $v_2$ tới $v_4$ trong $G - v$ đều gặp $C$.
4. Chứng minh dùng ở đâu việc xích $K$ theo các màu 1 và 3, chứ không phải 1 và 2?
5. Biến chứng minh thành một thuật toán tô 5 màu một đồ thị phẳng đã vẽ, và ước lượng số bước của nó.
:::

::: exercise exr:col-platonic {level=3}
Một khối Platon có các mặt là các đa giác đều có $p \ge 3$ cạnh, và $q \ge 3$ mặt gặp nhau tại mỗi đỉnh. Đồ thị của nó là một đồ thị phẳng đã vẽ liên thông, $q$-chính quy, với mọi mặt có độ dài $p$.

1. Chứng minh rằng $qv = 2e = pf$.
2. Dùng @thm:euler-formula để chứng minh rằng $\frac{1}{p} + \frac{1}{q} = \frac12 + \frac1e$.
3. Suy ra rằng $(p, q)$ là một trong các cặp $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ và $(5, 3)$, và tìm $v$, $e$ và $f$ trong mỗi trường hợp. So sánh với @fig:platonic-graphs.
4. Một quả bóng đá được khâu từ các ngũ giác và lục giác, với ba mặt tại mỗi đỉnh. Chứng minh rằng nó có đúng 12 ngũ giác.
:::

::: exercise exr:col-konig-edge {level=3}
Cho $G$ là một đồ thị hai phía trong đó mọi đỉnh có bậc $d \ge 1$.

1. Dùng định lý Hall (@thm:hall) để chứng minh rằng $G$ có một cặp ghép hoàn hảo.
2. Bỏ cặp ghép hoàn hảo đó và dùng quy nạp theo $d$ để chứng minh rằng $\chi'(G) = d$.
3. Dùng phần 2 để tìm một cách tô màu cạnh của đồ thị lập phương $Q_3$ bằng 3 màu.
:::

::: exercise exr:col-mycielski {level=4 source=mycielski1955}
Cho $G$ là một đồ thị có các đỉnh $x_1, \dots, x_n$. Đồ thị Mycielski $M(G)$ có các đỉnh $x_1, \dots, x_n$, các đỉnh mới $y_1, \dots, y_n$, và thêm một đỉnh $z$. Các cạnh của nó là các cạnh của $G$, một cạnh $y_i x_j$ với mỗi cạnh $x_i x_j$ của $G$, và các cạnh $y_i z$ với mọi $i$.

1. Vẽ $M(K_2)$ và chứng tỏ rằng nó là chu trình $C_5$. Đồ thị $M(C_5)$ có 11 đỉnh và được gọi là đồ thị Grötzsch.
2. Chứng minh rằng nếu $G$ không có tam giác thì $M(G)$ không có tam giác.
3. Chứng minh rằng $\chi(M(G)) \le \chi(G) + 1$.
4. Chứng minh rằng $\chi(M(G)) \ge \chi(G) + 1$. (Gợi ý: giả sử $M(G)$ có một cách tô bằng $k = \chi(G)$ màu, và cho $z$ có màu $k$. Tô lại mỗi $x_i$ có màu $k$ bằng màu của $y_i$, và chứng tỏ rằng điều này cho một cách tô màu $G$ bằng $k - 1$ màu.)
5. Suy ra rằng với mỗi $k \ge 2$ có một đồ thị không có tam giác và có sắc số $k$.
:::

## Cùng trao đổi

- Thuật toán tham lam dùng mỗi đỉnh một lần và không bao giờ thay đổi một màu. Hãy thảo luận bạn được gì và mất gì với quy tắc này, lấy đồ thị vương miện của @fig:greedy-order làm ví dụ.
- Định lý bốn màu lần đầu được chứng minh với sự trợ giúp của máy tính. Vào thời điểm đó một số nhà toán học không chấp nhận chứng minh này. Hãy thảo luận điều gì làm cho một chứng minh thuyết phục được bạn, và việc kiểm tra bằng một trợ lý chứng minh có làm thay đổi câu trả lời hay không.
- Một thời khóa biểu của trường học là một bài toán tô màu. Hãy tìm một việc lập kế hoạch khác là một bài toán tô màu, và cho biết các đỉnh, các cạnh và các màu là gì.
