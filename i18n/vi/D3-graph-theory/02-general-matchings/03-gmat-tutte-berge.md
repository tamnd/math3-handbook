---
title: Công thức Tutte-Berge
source: content/D3-graph-theory/02-general-matchings/03-gmat-tutte-berge.md
source_hash: "a7d95bd7"
translator: agent
reviewed_by: ""
---

Chặn của @prop:gmat-deficiency-parity là chính xác. Định lý Tutte, áp dụng cho một đồ thị lớn hơn, cho một công thức tính $\nu(G)$, và các tập đạt được công thức này chứng minh rằng một cặp ghép là cực đại.

## Công thức

::: theorem thm:gmat-tutte-berge (Công thức Tutte-Berge) {lean="none: Mathlib has Tutte's theorem only for perfect matchings; the form with the deficiency is a long proof"}
Với mọi đồ thị $G$ có $n$ đỉnh,
$$ \nu(G) = \frac{n - \operatorname{def}(G)}{2} = \min_{S \subseteq V(G)} \frac{n + \lvert S \rvert - \operatorname{odd}(G - S)}{2} . $$ {#eq:gmat-tutte-berge}
:::

::: proof
Hai vế phải bằng nhau theo định nghĩa của $\operatorname{def}(G)$, và @prop:gmat-deficiency-parity cho $\nu(G) \le (n - \operatorname{def}(G))/2$. Với chiều ngược lại, đặt $d = \operatorname{def}(G)$. Cho $G'$ là $G$ được thêm $d$ đỉnh mới, mỗi đỉnh kề với mọi đỉnh khác, cũ và mới. Khi đó $G'$ thỏa điều kiện của @thm:gmat-tutte (@exr:gmat-tutte-berge-from-tutte), nên nó có một cặp ghép hoàn hảo $M'$. Các cạnh của $M'$ tại các đỉnh mới có nhiều nhất $d$ cạnh. Các cạnh còn lại tạo thành một cặp ghép của $G$ có ít nhất $(n + d)/2 - d = (n - d)/2$ cạnh.
:::

**Công thức Tutte-Berge** @eq:gmat-tutte-berge chứa định lý Tutte: $G$ có cặp ghép hoàn hảo đúng khi $\nu(G) = n/2$, tức là khi $\operatorname{def}(G) = 0$. Công dụng khác của nó là làm chứng chỉ. Một cặp ghép và một tập $S$ cho cùng giá trị trong công thức chứng minh lẫn nhau là tối ưu.

## Rào chắn

::: definition def:gmat-barrier (Rào chắn)
Một **rào chắn** của một đồ thị $G$ là một tập đỉnh $S$ với $\operatorname{odd}(G - S) - \lvert S \rvert = \operatorname{def}(G)$.
:::

::: lean def:gmat-barrier
:::

Một đồ thị có thể có nhiều rào chắn. Nếu $G$ có cặp ghép hoàn hảo thì tập rỗng là một rào chắn. Với một chu trình lẻ, tập rỗng cũng là một rào chắn, vì nó để lại một thành phần lẻ và $\nu = (n - 1)/2$. @fig:gmat-barrier cho thấy một rào chắn có ba đỉnh.

::: figure fig:gmat-barrier {fig=d3-gmat-barrier width=0.75}
Tập rỗng ruột $S = \{s_1, s_2, s_3\}$ là một rào chắn. Đồ thị $G - S$ có các thành phần lẻ $u_1$, $u_2$, $u_3$, $abc$ và $def$ và thành phần chẵn $gh$, nên $\operatorname{def}(G) = 5 - 3 = 2$ và $\nu(G) = (14 - 2)/2 = 6$.
:::

::: corollary cor:gmat-barrier-maximum (Rào chắn và cặp ghép cực đại) {lean="none: rests on the Tutte-Berge formula"}
1. Cho $M$ là một cặp ghép của $G$ và $S$ là một tập đỉnh với $2\lvert M \rvert = n - \operatorname{odd}(G - S) + \lvert S \rvert$. Khi đó $M$ là một cặp ghép cực đại và $S$ là một rào chắn.
2. Cho $S$ là một rào chắn và $M$ là một cặp ghép cực đại. Khi đó $M$ ghép mỗi đỉnh của $S$ với một đỉnh của một thành phần lẻ của $G - S$, các đỉnh khác nhau của $S$ ứng với các thành phần khác nhau. Trong mỗi thành phần lẻ $K$ của $G - S$, có đúng một đỉnh không được ghép với một đỉnh của $K$. Mỗi thành phần chẵn của $G - S$ được phủ bởi các cạnh của $M$ nằm bên trong nó.
:::

::: proof
Với phần thứ nhất, @prop:gmat-deficiency-parity cho $2\lvert M' \rvert \le n - \operatorname{def}_G(S) = 2\lvert M \rvert$ với mọi cặp ghép $M'$, nên $M$ là cực đại. Khi đó $\operatorname{def}(G) = n - 2\lvert M \rvert = \operatorname{def}_G(S)$ theo @thm:gmat-tutte-berge.

Với phần thứ hai, làm theo chứng minh của @prop:gmat-deficiency-parity. Cho $k$ là số đỉnh của $S$ mà $M$ ghép vào các thành phần lẻ, mỗi đỉnh vào một thành phần khác nhau. Mỗi thành phần lẻ khác chứa một đỉnh tự do, nên $M$ để lại ít nhất $\operatorname{odd}(G - S) - k$ đỉnh tự do. Nó để lại đúng $\operatorname{def}(G) = \operatorname{odd}(G - S) - \lvert S \rvert$ đỉnh tự do, nên $k = \lvert S \rvert$. Khi đó các đỉnh tự do là đúng một đỉnh trong mỗi thành phần lẻ không có bạn cặp trong $S$. Vậy trong mỗi thành phần lẻ có một đỉnh tự do hoặc được ghép vào $S$, và các đỉnh còn lại được ghép bên trong thành phần đó. Toàn bộ $S$ đã được dùng, nên các đỉnh của các thành phần chẵn được ghép bên trong chúng.
:::

::: example
Trong @fig:gmat-barrier, cặp ghép $\{s_1 u_1, s_2 u_2, s_3 u_3, bc, de, gh\}$ có sáu cạnh và để lại $a$ và $f$ tự do. Cùng với $S$ nó thỏa phần thứ nhất của hệ quả, nên nó là cực đại. Như phần thứ hai nói, $S$ đi vào ba thành phần lẻ khác nhau, mỗi tam giác giữ một đỉnh nằm ngoài phần cặp ghép bên trong nó, và $gh$ được ghép bên trong.
:::

@prop:gmat-hall-from-tutte đã suy ra định lý Hall từ định lý Tutte. Với một đồ thị hai phía, rào chắn của @sec:gmat-gallai-edmonds cũng cho định lý Kőnig (@thm:konig), với một phủ đỉnh đọc ra từ nó (@exr:gmat-dulmage-mendelsohn).

::: check chk:gmat-tutte-berge
1. Tìm $\nu$ và một rào chắn của hình sao $K_{1,k}$ với $k \ge 2$.
2. Tìm một cặp ghép cực đại của đồ thị trong @fig:gmat-barrier mà trong đó $u_1$ tự do.
3. Cho $S$ là một rào chắn của $G$ và $M$ là một cặp ghép cực đại. Chứng minh rằng $M$ phủ mọi đỉnh của $S$.
:::
