---
title: Chu trình lẻ và thành phần lẻ
source: content/D3-graph-theory/02-general-matchings/01-gmat-odd-components.md
source_hash: "a2d12261"
translator: agent
reviewed_by: ""
---

Các cặp ghép của D1 có mặt trong mọi đồ thị, nhưng phép tìm đường tăng của D1 cần một đồ thị hai phía. Chu trình lẻ làm hỏng phép tìm kiếm, và thành phần lẻ chặn các cặp ghép hoàn hảo.

## Cặp ghép cực đại

Nhắc lại rằng một [[matching|cặp ghép]] $M$ của $G$ là một tập cạnh không có đầu mút chung (@def:matching). Một đỉnh được $M$ phủ khi nó là đầu mút của một cạnh của $M$, và tự do nếu ngược lại. Một **cặp ghép cực đại** của $G$ là một cặp ghép có số cạnh lớn nhất. Số này là **số cặp ghép** $\nu(G)$. Cặp ghép cực đại không nhất thiết duy nhất, và một cặp ghép mà không thêm được cạnh nào vào nó thì không nhất thiết cực đại.

Định lý Berge (@thm:berge) đúng trong mọi đồ thị: một cặp ghép $M$ là cực đại khi và chỉ khi $G$ không có [[augmenting-path|đường tăng]] nào đối với $M$. Để tìm một cặp ghép cực đại, chỉ cần tìm các đường tăng. Trong một đồ thị hai phía, phép tìm kiếm của @alg:bipartite-matching tìm được chúng. Trong một đồ thị tổng quát nó có thể thất bại, như @fig:gmat-odd-cycle cho thấy.

::: figure fig:gmat-odd-cycle {fig=d3-gmat-odd-cycle width=0.5}
Phép tìm kiếm của D1 trên chu trình độ dài 5 $r\,a\,b\,c\,d$ với đỉnh thêm $f$ và $M = \{ab, cd\}$. Các mũi tên chỉ thứ tự của nó. Nó tới $d$ sau cùng và dừng, nhưng $r\,d\,c\,b\,a\,f$ là một đường tăng.
:::

@fig:gmat-odd-cycle lặp lại ví dụ của @pit:match-odd-cycles. Phép tìm kiếm từ $r$ thăm mỗi đỉnh một lần. Nó tới $a$ bằng một cạnh nằm ngoài $M$, nên nó chỉ được rời $a$ dọc theo cạnh $ab$ của $M$. Đường tăng tới $a$ bằng cạnh $ba$ của $M$, và rời đi dọc theo $af$. Trong một đồ thị hai phía, mỗi đỉnh hoặc nằm ở vị trí chẵn trên mọi đường đi xen kẽ từ $r$, hoặc nằm ở vị trí lẻ trên mọi đường đi như vậy. Một chu trình lẻ đi qua $r$ cho mỗi đỉnh của nó cả hai loại vị trí. @sec:gmat-blossom sửa phép tìm kiếm bằng cách co các chu trình lẻ.

## Thành phần lẻ và độ thiếu hụt

Một **thành phần lẻ** của một đồ thị $H$ là một [[connected-component|thành phần liên thông]] của $H$ có số đỉnh lẻ, và $\operatorname{odd}(H)$ là số thành phần lẻ của $H$. D1 đã chứng minh điều kiện Tutte @eq:match-tutte-condition cho một đồ thị có cặp ghép hoàn hảo: mỗi thành phần lẻ của $G - S$ gửi một đỉnh tới bạn cặp riêng của nó trong $S$. Cùng phép đếm đó chặn mọi cặp ghép.

::: definition def:gmat-deficiency (Độ thiếu hụt)
Với một tập đỉnh $S$ của một đồ thị $G$, đặt $\operatorname{def}_G(S) = \operatorname{odd}(G - S) - \lvert S \rvert$. **Độ thiếu hụt** của $G$ là
$$ \operatorname{def}(G) = \max_{S \subseteq V(G)} \bigl( \operatorname{odd}(G - S) - \lvert S \rvert \bigr) , $$
trong đó $S$ chạy qua mọi tập đỉnh, kể cả tập rỗng.
:::

::: lean def:gmat-deficiency
:::

Tập rỗng cho $\operatorname{def}(G) \ge \operatorname{odd}(G) \ge 0$. Điều kiện Tutte nói rằng $\operatorname{def}(G) = 0$.

::: proposition prop:gmat-deficiency-parity (Chặn theo độ thiếu hụt)
Cho $G$ có $n$ đỉnh, và cho $S$ là một tập đỉnh.

1. $\operatorname{odd}(G - S) - \lvert S \rvert \equiv n \pmod 2$.
2. Mọi cặp ghép của $G$ để lại ít nhất $\operatorname{odd}(G - S) - \lvert S \rvert$ đỉnh tự do. Vậy $\nu(G) \le \bigl( n - \operatorname{def}(G) \bigr)/2$.
:::

::: proof
Số đỉnh là $n = \lvert S \rvert + \sum_K \lvert K \rvert$, lấy tổng theo các thành phần liên thông $K$ của $G - S$. Theo modulo 2, tổng này là $\operatorname{odd}(G - S)$, và $\lvert S \rvert \equiv -\lvert S \rvert$. Điều này cho phần thứ nhất.

Cho $M$ là một cặp ghép. Nếu một thành phần lẻ $K$ được phủ bởi các cạnh của $M$ nằm trong $K$ thì $\lvert K \rvert$ chẵn. Vậy mỗi thành phần lẻ có một đỉnh tự do hoặc được ghép với một đỉnh nằm ngoài $K$. Đỉnh ngoài đó nằm trong $S$, vì không có cạnh nào nối hai thành phần liên thông của $G - S$. Nhiều nhất $\lvert S \rvert$ thành phần lẻ có được bạn cặp trong $S$, nên ít nhất $\operatorname{odd}(G - S) - \lvert S \rvert$ thành phần trong số đó chứa một đỉnh tự do. Một cặp ghép phủ $2\lvert M \rvert$ đỉnh, nên $2\lvert M \rvert \le n - \operatorname{def}_G(S)$ với mọi $S$.
:::

::: lean prop:gmat-deficiency-parity
:::

::: example
Trong @fig:gmat-opening, tập $S = \{s, t\}$ cho $\operatorname{odd}(G - S) - \lvert S \rvert = 4 - 2 = 2$. Vậy mọi cặp ghép để lại ít nhất hai sinh viên tự do, và $\nu(G) \le 5$. Cặp ghép $\{sa, bc, de, tf, hi\}$ có năm cạnh, nên $\nu(G) = 5$ và $\operatorname{def}(G) = 2$.
:::

@sec:gmat-tutte-berge chứng minh rằng chặn của mệnh đề luôn đạt được. Có một tập $S$ làm phép đếm trở nên chính xác.

::: check chk:gmat-odd-components
1. Tìm $\nu$ và $\operatorname{def}$ của hình sao $K_{1,3}$ và của đường đi $P_5$.
2. Trong @fig:gmat-odd-cycle, phép đổi dọc theo đường đi $r\,d\,c\,b\,a\,f$ cho cặp ghép nào?
3. Cho $n$ chẵn. Chứng minh rằng $\operatorname{odd}(G - S)$ và $\lvert S \rvert$ có cùng tính chẵn lẻ với mọi tập $S$.
:::
