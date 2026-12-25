---
title: Định lý cấu trúc Gallai-Edmonds
source: content/D3-graph-theory/02-general-matchings/05-gmat-gallai-edmonds.md
source_hash: "d53d5bae"
translator: agent
reviewed_by: ""
---

Một đồ thị có thể có nhiều cặp ghép cực đại và nhiều rào chắn. Gallai và Edmonds đã tìm ra một phân hoạch các đỉnh mà mọi cặp ghép cực đại đều tôn trọng, và một rào chắn đến từ phân hoạch đó.

## Các tập D, A và C

::: definition def:gmat-gallai-edmonds-sets (Các tập Gallai-Edmonds)
Cho $G$ là một đồ thị. Tập $D(G)$ gồm các đỉnh bị một cặp ghép cực đại nào đó của $G$ bỏ sót. Tập $A(G)$ gồm các đỉnh nằm ngoài $D(G)$ có một đỉnh kề trong $D(G)$. Tập $C(G)$ gồm mọi đỉnh còn lại. Phân hoạch $D(G), A(G), C(G)$ là **phân tích Gallai-Edmonds** của $G$.
:::

::: lean def:gmat-gallai-edmonds-sets
:::

Ta viết $D$, $A$ và $C$ khi đồ thị đã rõ, và $c(D)$ cho số thành phần liên thông của $G[D]$. Nếu $G$ có cặp ghép hoàn hảo thì $D = A = \emptyset$ và $C = V(G)$. Nếu $G$ là tới hạn nhân tử thì $D = V(G)$. Một đỉnh của $A$ hoặc $C$ được mọi cặp ghép cực đại phủ. @fig:gmat-gallai-edmonds cho thấy ba tập này.

::: figure fig:gmat-gallai-edmonds {fig=d3-gmat-gallai-edmonds width=0.65}
Các tập Gallai-Edmonds của một đồ thị có mười một đỉnh. Tập $D$ có tam giác $d_1 d_2 d_3$ và các đỉnh đơn lẻ $d_4$ và $d_5$. Tập $A$ là $\{a_1, a_2\}$, và $C$ là chu trình độ dài 4 $c_1 c_2 c_3 c_4$.
:::

::: theorem thm:gmat-gallai-edmonds (Định lý cấu trúc Gallai-Edmonds) {lean="none: rests on Gallai's lemma and the Tutte-Berge formula; the proof is long"}
Cho $G$ là một đồ thị có $n$ đỉnh và các tập $D$, $A$ và $C$.

1. Mọi thành phần liên thông của $G[D]$ là tới hạn nhân tử.
2. Đồ thị $G[C]$ có cặp ghép hoàn hảo.
3. Các thành phần lẻ của $G - A$ là các thành phần liên thông của $G[D]$, và $A$ là một rào chắn. Vậy $\nu(G) = \bigl( n - c(D) + \lvert A \rvert \bigr)/2$.
4. Mọi cặp ghép cực đại của $G$ gồm một cặp ghép gần hoàn hảo của mỗi thành phần liên thông của $G[D]$, một cặp ghép hoàn hảo của $G[C]$, và một cạnh tại mỗi đỉnh của $A$. Các cạnh này đi tới $D$, vào các thành phần liên thông khác nhau của $G[D]$.
:::

Ở đây một cặp ghép gần hoàn hảo của một đồ thị có số đỉnh lẻ là một cặp ghép phủ mọi đỉnh trừ một. Chứng minh bỏ các đỉnh của $A$ đi, mỗi lần một đỉnh. Bổ đề sau nói rằng việc này không làm thay đổi $D$ lẫn $C$.

::: lemma lem:gmat-stability (Bổ đề ổn định) {lean="none: needs the Gallai-Edmonds sets D, A and C, which are not in Mathlib"}
Cho $a \in A(G)$. Khi đó $\nu(G - a) = \nu(G) - 1$, và
$$ D(G - a) = D(G), \qquad A(G - a) = A(G) - a, \qquad C(G - a) = C(G) . $$
:::

Chứng minh là @exr:gmat-stability.

::: proof (Chứng minh của @thm:gmat-gallai-edmonds)
Áp dụng @lem:gmat-stability cho các đỉnh của $A$, mỗi lần một đỉnh. Đồ thị $G' = G - A$ có $D(G') = D$, $A(G') = \emptyset$, $C(G') = C$ và $\nu(G') = \nu(G) - \lvert A \rvert$. Vì $A(G')$ rỗng nên không cạnh nào của $G'$ nối $D$ với $C$. Vậy mỗi thành phần liên thông của $G'$ nằm trong $D$ hoặc trong $C$.

Một cặp ghép cực đại của $G'$ gồm các cặp ghép cực đại của các thành phần liên thông của nó. Cho $K$ là một thành phần liên thông của $G'$ nằm trong $D$. Mỗi đỉnh của $K$ bị một cặp ghép cực đại nào đó của $G'$ bỏ sót, nên nó bị một cặp ghép cực đại nào đó của $K$ bỏ sót. Theo @lem:gmat-gallai, $K$ là tới hạn nhân tử. Vậy các thành phần liên thông của $G[D]$ là các thành phần liên thông của $G'$ nằm trong $D$, và chúng là tới hạn nhân tử. Đây là phần thứ nhất. Một cặp ghép cực đại của $G'$ phủ mọi đỉnh của $C$, nên các thành phần liên thông của $G'$ nằm trong $C$ có cặp ghép hoàn hảo. Đây là phần thứ hai.

Đếm số cạnh: $\nu(G') = \bigl( \lvert D \rvert - c(D) + \lvert C \rvert \bigr)/2 = \bigl( n - \lvert A \rvert - c(D) \bigr)/2$. Vậy $\nu(G) = \bigl( n + \lvert A \rvert - c(D) \bigr)/2$. Các thành phần lẻ của $G - A$ là $c(D)$ thành phần liên thông của $G[D]$, nên $2\nu(G) = n - \operatorname{odd}(G - A) + \lvert A \rvert$. Theo @cor:gmat-barrier-maximum, $A$ là một rào chắn. Đây là phần thứ ba. Phần thứ hai của hệ quả đó, áp dụng cho rào chắn $A$, là phần thứ tư.
:::

::: example
Trong @fig:gmat-gallai-edmonds, $\nu = (11 - 3 + 2)/2 = 5$. Cặp ghép $\{a_1 d_4, a_2 d_5, d_2 d_3, c_1 c_2, c_3 c_4\}$ bỏ sót $d_1$, và $\{a_1 d_1, a_2 d_4, d_2 d_3, c_1 c_2, c_3 c_4\}$ bỏ sót $d_5$. Theo phần thứ tư, các cạnh $a_1 c_1$ và $a_2 c_4$ không nằm trong cặp ghép cực đại nào.
:::

Định lý biến @thm:gmat-tutte-berge thành một bức tranh. Tập $A$ là một rào chắn chính tắc: mỗi đỉnh của $A$ phải dùng một thành phần lẻ, và mỗi thành phần lẻ còn thừa lại tốn một đỉnh tự do. @sec:gmat-blossom tính $D$, $A$ và $C$ từ một cặp ghép cực đại.

::: check chk:gmat-gallai-edmonds
1. Tìm $D$, $A$ và $C$ cho hình sao $K_{1,3}$ và cho đường đi $P_4$.
2. Một đồ thị có $D$ gồm hai tam giác, $A = \{a\}$, và $C$ là một cạnh đơn lẻ. Tìm $\nu$ theo phần thứ ba của định lý.
3. Trong @fig:gmat-gallai-edmonds, tìm một cặp ghép cực đại bỏ sót $d_2$.
:::
