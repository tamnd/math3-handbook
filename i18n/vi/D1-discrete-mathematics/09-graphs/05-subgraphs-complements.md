---
title: Đồ thị con và đồ thị bù
source: content/D1-discrete-mathematics/09-graphs/05-subgraphs-complements.md
source_hash: "cd7c010e"
translator: agent
reviewed_by: ""
---

Một đồ thị thường chứa một đồ thị nhỏ hơn có ý nghĩa với câu hỏi đang xét: một tam giác bạn bè, một đường đi giữa hai thị trấn, các môn thi của một lớp. Mục này làm chính xác chữ “chứa” theo hai cách, rồi lộn trái một đồ thị bằng đồ thị bù của nó.

## Đồ thị con

::: definition def:subgraph (Đồ thị con)
Một đồ thị $H$ là một **đồ thị con** của đồ thị $G$ khi $V(H) \subseteq V(G)$ và $E(H) \subseteq E(G)$. Ta viết $H \subseteq G$. Khi $V(H) = V(G)$, đồ thị con đó là [bao trùm]{.idx}.
:::

::: lean def:subgraph
:::

Một đồ thị con giữ lại một số đỉnh và một số cạnh, và mỗi cạnh được giữ lại phải giữ cả hai đầu mút của nó, vì $H$ là một đồ thị. Một đồ thị con bao trùm giữ mọi đỉnh và bỏ đi một số cạnh. Chương 11 tìm các đồ thị con bao trùm là cây, và Chương 12 tìm các đồ thị con bao trùm trong đó mỗi đỉnh có bậc 1.

::: definition def:induced-subgraph (Đồ thị con cảm sinh)
Cho $G = (V, E)$ là một đồ thị và $S \subseteq V$. **Đồ thị con cảm sinh** bởi $S$ là đồ thị $G[S]$ có tập đỉnh $S$ và có các cạnh là mọi cạnh của $G$ có cả hai đầu mút thuộc $S$.
:::

::: lean def:induced-subgraph
:::

Vậy $G[S]$ là đồ thị con lớn nhất của $G$ có tập đỉnh $S$: nó giữ lại mọi cạnh có thể giữ. Một đồ thị con $H$ của $G$ là một [đồ thị con cảm sinh]{.idx} khi $H = G[V(H)]$. @fig:subgraph-induced cho thấy sự khác nhau.

::: figure fig:subgraph-induced {fig=d1-subgraph-induced width=1.0}
Trái: một đồ thị $G$ có năm đỉnh và bảy cạnh. Giữa: một đồ thị con $H$ có tập đỉnh $S = \{1, 2, 3, 4\}$ và ba cạnh $12$, $23$, $34$. Các cạnh nét đứt $14$ và $13$ của $G$ nối các đỉnh thuộc $S$ nhưng không thuộc $H$, nên $H$ không phải là đồ thị con cảm sinh. Phải: đồ thị con cảm sinh $G[S]$, giữ lại cả năm cạnh của $G$ nằm trong $S$.
:::

Hai phép toán cho ra đồ thị con cảm sinh và đồ thị con bao trùm. Với một đỉnh $v$, đồ thị $G - v = G[V \setminus \{v\}]$ bỏ đi $v$ cùng mọi cạnh tại $v$. Với một cạnh $e$, đồ thị $G - e = (V, E \setminus \{e\})$ bỏ đi $e$ và giữ lại cả hai đầu mút của nó. Các chứng minh quy nạp theo số đỉnh thường bỏ đi một đỉnh, như chứng minh của @thm:graph-havel-hakimi đã làm.

Một tập đỉnh $S$ là một [clique]{.idx} khi $G[S]$ là đồ thị đầy đủ, và là một [tập độc lập]{.idx} khi $G[S]$ không có cạnh nào. Trong một đồ thị bạn bè, một clique là một nhóm người mà ai cũng quen nhau, còn một tập độc lập là một nhóm người lạ với nhau. Chương 14 chứng minh rằng mọi đồ thị đủ lớn đều có một clique lớn hoặc một tập độc lập lớn.

::: example ex:graph-subgraph-count (Có bao nhiêu đồ thị con?)
$K_4$ có bao nhiêu đồ thị con bao trùm? Một đồ thị con bao trùm là một cách chọn một tập con của 6 cạnh, nên có $2^6 = 64$ đồ thị như thế. $K_4$ có bao nhiêu đồ thị con cảm sinh có ít nhất một đỉnh? Một đồ thị con cảm sinh là một cách chọn một tập con khác rỗng của 4 đỉnh, nên có $2^4 - 1 = 15$ đồ thị như thế, và mỗi đồ thị đó là một đồ thị đầy đủ.
:::

## Đồ thị bù

::: definition def:complement-graph (Đồ thị bù)
**Đồ thị bù** của đồ thị $G = (V, E)$ là đồ thị $\overline{G}$ có cùng tập đỉnh $V$, trong đó hai đỉnh khác nhau kề nhau khi và chỉ khi chúng không kề nhau trong $G$.
:::

::: lean def:complement-graph
:::

Các cạnh của $G$ và của $\overline{G}$ gộp lại là tất cả $\binom{n}{2}$ cặp đỉnh, và không cặp nào thuộc cả hai. Do đó
$$ \lvert E(G) \rvert + \lvert E(\overline{G}) \rvert = \binom{n}{2} , \qquad \deg_G(v) + \deg_{\overline{G}}(v) = n - 1 $$ {#eq:graph-complement-counts}
với mọi đỉnh $v$: mỗi đỉnh trong $n - 1$ đỉnh còn lại là đỉnh kề của $v$ trong đúng một trong hai đồ thị. Đồ thị bù của đồ thị bù lại là $G$. @fig:complement vẽ một đồ thị có 6 cạnh và đồ thị bù của nó có 4 cạnh. Đồ thị bù của $K_n$ là đồ thị rỗng trên $n$ đỉnh. Một clique của $G$ là một tập độc lập của $\overline{G}$, và điều ngược lại cũng đúng.

::: figure fig:complement {fig=d1-complement width=0.75}
Trái: đồ thị $G$ gồm chu trình $1, 2, 3, 4, 5$ và dây cung $13$. Phải: đồ thị bù $\overline{G}$ của nó, với bốn cạnh $14$, $24$, $25$, $35$ được tô màu và các cạnh của $G$ vẽ mờ. Hai đồ thị gộp lại có đủ 10 cặp đỉnh, và trong hai đồ thị gộp lại mỗi đỉnh có 4 đỉnh kề.
:::

Trong @fig:complement, bậc trong $G$ của các đỉnh $1, \dots, 5$ là $3, 2, 3, 2, 2$, còn trong $\overline{G}$ là $1, 2, 1, 2, 2$, khớp với @eq:graph-complement-counts. Có những đồ thị có cùng hình dạng với đồ thị bù của chúng. Chu trình $C_5$ là một ví dụ: đồ thị bù của nó là ngôi sao năm cánh, cũng là một chu trình độ dài 5. Một đồ thị như thế gọi là [tự bù]{.idx}, và @exr:graph-self-complementary tìm những giá trị $n$ có đồ thị tự bù.

::: example ex:graph-complement-bipartite (Đồ thị bù của $K_{p,q}$)
Đồ thị bù của $K_{p,q}$ không có cạnh nào nối hai phía, vì $K_{p,q}$ có tất cả các cạnh đó. Nó có mọi cạnh bên trong mỗi phía, vì $K_{p,q}$ không có cạnh nào như thế. Vậy nó gồm một $K_p$ và một $K_q$ nằm cạnh nhau, không có cạnh nào nối chúng.
:::

::: pitfall pit:graph-subgraph-not-induced (Đồ thị con không nhất thiết là cảm sinh)
“Đồ thị $G$ chứa một tam giác” nghĩa là $K_3$ là một đồ thị con. “Đồ thị $G$ chứa $C_4$” nói về một đồ thị con, nên $K_4$ chứa $C_4$, dù không có 4 đỉnh nào của $K_4$ cảm sinh ra một $C_4$. Một số sách dùng chữ “chứa” cho đồ thị con cảm sinh. Hãy xem một phát biểu dùng nghĩa nào.
:::

::: check chk:graph-subgraphs
1. Cho $G$ là đồ thị của @fig:subgraph-induced. Hãy tìm $G[\{3, 4, 5\}]$ và $G - 3$.
2. Đồ thị bù của $C_6$ có bao nhiêu cạnh, và dãy bậc của nó là gì?
3. Mọi đồ thị con cảm sinh của một đồ thị hai phía có phải là đồ thị hai phía không? Mọi đồ thị con thì sao?
:::
