---
title: Định lý Tutte
source: content/D1-discrete-mathematics/12-matchings/06-tutte-theorem.md
source_hash: "dc8c296b"
translator: agent
reviewed_by: ""
---

Định lý Hall nói về đồ thị hai phía. Với một đồ thị tổng quát, các trở ngại cho một cặp ghép hoàn hảo đến từ các thành phần lẻ. Với một đồ thị $H$, cho $\operatorname{odd}(H)$ là số thành phần liên thông của $H$ có số đỉnh lẻ. Với một tập $S$ các đỉnh của $G$, đồ thị $G - S$ là $G$ bỏ đi các đỉnh của $S$ và các cạnh tại chúng.

## Điều kiện Tutte

Cho $G$ có một cặp ghép hoàn hảo $M$, và cho $S$ là một tập đỉnh. Một thành phần liên thông $H$ của $G - S$ có số đỉnh lẻ không thể được phủ bởi các cạnh nằm trong $H$. Vậy có một đỉnh của $H$ có bạn ghép nằm ngoài $H$, và bạn ghép này nằm trong $S$, vì không cạnh nào nối hai thành phần liên thông của $G - S$. Các thành phần lẻ khác nhau dùng các đỉnh khác nhau của $S$. Vậy
$$ \operatorname{odd}(G - S) \le \lvert S \rvert \quad \text{với mọi tập } S \text{ các đỉnh của } G . $$ {#eq:match-tutte-condition}
Với $S = \emptyset$, điều kiện nói rằng mỗi thành phần liên thông của $G$ có số đỉnh chẵn. Năm 1947 Tutte đã chứng minh rằng điều kiện này cũng là đủ [@tutte1947].

::: theorem thm:tutte (Định lý Tutte)
Một đồ thị $G$ có một cặp ghép hoàn hảo khi và chỉ khi @eq:match-tutte-condition đúng.
:::

::: lean thm:tutte
:::

Ở trên ta đã chứng minh rằng điều kiện là cần. Chứng minh rằng nó là đủ dài hơn, và ta để nó cho các sách trong phần ghi chú của chương này. Với một đồ thị hai phía, @thm:hall cho một con đường ngắn hơn (@exr:match-tutte-hall).

@fig:tutte-odd cho thấy một ứng dụng của định lý. Đồ thị có 16 đỉnh, và mỗi đỉnh có bậc 3. Cho $S = \{s\}$ là đỉnh ở tâm. Khi đó $G - S$ có ba thành phần liên thông, mỗi thành phần có 5 đỉnh, nên $\operatorname{odd}(G - S) = 3 > 1 = \lvert S \rvert$. Vậy đồ thị không có cặp ghép hoàn hảo. Mỗi cạnh trong ba cạnh tại $s$ là một [cầu]{.idx}: bỏ nó đi thì đồ thị mất liên thông (@def:bridge).

::: figure fig:tutte-odd {fig=d1-tutte-odd width=0.45}
Một đồ thị trong đó mỗi đỉnh có bậc 3, không có cặp ghép hoàn hảo. Bỏ đỉnh ở tâm $s$ thì còn lại ba thành phần liên thông, mỗi thành phần có 5 đỉnh. Nhiều nhất một trong số đó có thể được ghép với $s$.
:::

::: pitfall pit:match-even-not-enough (Số đỉnh chẵn là chưa đủ)
Một đồ thị liên thông có số đỉnh chẵn thỏa mãn điều kiện với $S = \emptyset$, nhưng nó vẫn có thể không thỏa mãn với các tập khác. Hình sao $K_{1,3}$ có bốn đỉnh, và bỏ đỉnh ở tâm thì còn lại ba thành phần liên thông, mỗi thành phần có một đỉnh. Vậy $K_{1,3}$ không có cặp ghép hoàn hảo. Tương tự, @fig:tutte-odd cho thấy một đồ thị chính quy chưa chắc có cặp ghép hoàn hảo, dù một đồ thị hai phía chính quy thì có (@cor:match-regular).
:::

## Định lý Petersen

Đồ thị của @fig:tutte-odd có cầu. Năm 1891 Petersen đã chứng minh rằng khi không có cầu thì điều này không thể xảy ra [@petersen1891].

::: theorem thm:match-petersen (Định lý Petersen) {lean="none: Mathlib has Tutte's theorem, but the parity count of the edges from each odd component is a proof of about 200 lines"}
Mỗi đồ thị trong đó mỗi đỉnh có bậc 3 và không cạnh nào là cầu đều có một cặp ghép hoàn hảo.
:::

::: proof
Ta kiểm tra @eq:match-tutte-condition và dùng @thm:tutte. Cho $S$ là một tập đỉnh, và cho $H$ là một thành phần lẻ của $G - S$, có $k$ đỉnh và $m_H$ cạnh nối tới $S$. Tổng các bậc của các đỉnh của $H$ bằng $3k$. Mỗi cạnh nằm trong $H$ đóng góp 2 vào tổng này, và mỗi cạnh từ $H$ tới $S$ đóng góp 1. Vậy $3k = 2 e + m_H$, trong đó $e$ là số cạnh nằm trong $H$. Vì $k$ lẻ nên $m_H$ lẻ, nên $m_H \ge 1$. Nếu $m_H = 1$ thì cạnh này là một cầu, vì $H$ chỉ gặp phần còn lại của $G$ qua cạnh đó. Vậy $m_H \ge 3$.

Mỗi đỉnh của $S$ là đầu mút của nhiều nhất 3 cạnh, nên có nhiều nhất $3 \lvert S \rvert$ cạnh kết thúc trong $S$. Các cạnh từ các thành phần lẻ tới $S$ nằm trong số đó, nên
$$ 3 \operatorname{odd}(G - S) \le \sum_{H} m_H \le 3 \lvert S \rvert . $$
Vậy $\operatorname{odd}(G - S) \le \lvert S \rvert$.
:::

Đồ thị Petersen (@def:graph-petersen) không có cầu, nên nó có một cặp ghép hoàn hảo. Năm cạnh nối chu trình ngoài với ngôi sao bên trong tạo thành một cặp ghép như vậy.

Chứng minh của @thm:tutte mà ta bỏ qua cũng cho một công thức cho $\nu(G)$. Đây là [công thức Tutte-Berge]{.idx}: một cặp ghép lớn nhất để lại đúng $\max_S \bigl( \operatorname{odd}(G - S) - \lvert S \rvert \bigr)$ đỉnh tự do. Thuật toán của Edmonds (@pit:match-odd-cycles) tìm ra một cặp ghép lớn nhất và một tập $S$ đạt giá trị lớn nhất này.

::: check chk:match-tutte
1. Dùng @eq:match-tutte-condition để chứng minh rằng hình sao $K_{1,5}$ và đường đi $P_5$ không có cặp ghép hoàn hảo.
2. Trong đồ thị Petersen, cho $S$ là năm đỉnh của chu trình ngoài. Tìm $\operatorname{odd}(G - S)$.
3. Cho $G$ liên thông với số đỉnh chẵn, và cho $v$ là một đỉnh. Chứng minh rằng $\operatorname{odd}(G - v)$ là số lẻ.
:::
