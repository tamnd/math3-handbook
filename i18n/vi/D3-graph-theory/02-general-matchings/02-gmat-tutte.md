---
title: Định lý Tutte
source: content/D3-graph-theory/02-general-matchings/02-gmat-tutte.md
source_hash: "6f9f3693"
translator: agent
reviewed_by: ""
---

D1 đã phát biểu định lý Tutte và chứng minh rằng điều kiện của nó là cần. Ở đây ta chứng minh rằng nó là đủ. Chứng minh là của Lovász, theo dạng mà Diestel trình bày [@diestel2017, Section 2.2].

## Chứng minh

::: theorem thm:gmat-tutte (Định lý Tutte)
Một đồ thị $G$ có cặp ghép hoàn hảo khi và chỉ khi $\operatorname{odd}(G - S) \le \lvert S \rvert$ với mọi tập đỉnh $S$ của $G$.
:::

::: lean thm:gmat-tutte
:::

Chứng minh thêm cạnh vào $G$ chừng nào chưa có cặp ghép hoàn hảo nào xuất hiện. Thêm cạnh không giúp điều kiện bị vi phạm. Cho cạnh $e$ nối hai thành phần liên thông của $G - S$. Khi đó hai thành phần lẻ trở thành một thành phần chẵn, một thành phần lẻ và một thành phần chẵn trở thành một thành phần lẻ, hoặc hai thành phần chẵn trở thành một thành phần chẵn. Vậy $\operatorname{odd}(G + e - S) \le \operatorname{odd}(G - S)$ với mọi $S$.

::: proof
@eq:match-tutte-condition đã cho chiều cần. Với chiều ngược lại, cho $G$ thỏa điều kiện và giả sử $G$ không có cặp ghép hoàn hảo. Tập $S = \emptyset$ cho $\operatorname{odd}(G) = 0$, nên $n$ chẵn. Thêm cạnh vào $G$, mỗi lần một cạnh, chừng nào đồ thị còn chưa có cặp ghép hoàn hảo. Kết quả là một đồ thị $G^*$ trên các đỉnh của $G$, không có cặp ghép hoàn hảo, và trong đó mỗi cạnh mới sẽ tạo ra một cặp ghép hoàn hảo. Theo nhận xét ở trên, $G^*$ cũng thỏa điều kiện. Cho $S$ là tập các đỉnh của $G^*$ kề với mọi đỉnh khác.

Trước hết giả sử mọi thành phần liên thông của $G^* - S$ là một đồ thị đầy đủ. Ta dựng một cặp ghép hoàn hảo của $G^*$, một mâu thuẫn. Điều kiện cho nhiều nhất $\lvert S \rvert$ thành phần lẻ. Ghép một đỉnh của mỗi thành phần lẻ với một đỉnh riêng của nó trong $S$; điều này làm được, vì mỗi đỉnh của $S$ kề với mọi đỉnh. Phần còn lại của mỗi thành phần có số đỉnh chẵn và là đầy đủ, nên nó có cặp ghép hoàn hảo. Các đỉnh của $S$ còn tự do tạo thành một đồ thị đầy đủ. Số lượng $\lvert S \rvert - \operatorname{odd}(G^* - S)$ của chúng là chẵn theo @prop:gmat-deficiency-parity, nên chúng cũng có cặp ghép hoàn hảo. @fig:gmat-tutte-proof minh họa trường hợp này.

::: figure fig:gmat-tutte-proof {fig=d3-gmat-tutte-proof width=0.6}
Trường hợp thứ nhất của chứng minh. Các đỉnh rỗng $s_1$ và $s_2$ tạo thành $S$, và các thành phần liên thông của $G^* - S$ là đầy đủ. Các cạnh đậm tạo thành cặp ghép hoàn hảo mà chứng minh dựng: $s_1$ nhận $x$, $s_2$ nhận $a$ từ tam giác, và phần còn lại ghép cặp bên trong các thành phần.
:::

Bây giờ giả sử có một thành phần liên thông $K$ của $G^* - S$ không đầy đủ. Khi đó $K$ có hai đỉnh ở khoảng cách 2, nên có $a, b, c \in K$ với $ab$ và $bc$ là cạnh còn $ac$ không phải là cạnh. Vì $b \notin S$ nên có một đỉnh $d$ không kề với $b$. Các đỉnh $a$ và $c$ kề với $b$, nên $d \ne a, c$. Theo cách chọn $G^*$, đồ thị $G^* + ac$ có một cặp ghép hoàn hảo $M_1$, và $G^* + bd$ có một cặp ghép hoàn hảo $M_2$, với $ac \in M_1$ và $bd \in M_2$.

Bắt đầu tại $d$ với cạnh của $M_1$ tại nó, rồi lần lượt lấy các cạnh của $M_2$ và $M_1$, và dừng trước cạnh đầu tiên không nằm trong $G^*$. Mỗi đỉnh có một cạnh của $M_1$ và một cạnh của $M_2$, nên hành trình này đi theo một chu trình của $M_1 \cup M_2$, và nó không thể quay về $d$, vì cạnh $M_2$ của $d$ là $bd$. Vậy nó là một đường đi $P$ của $G^*$, và cạnh kế sau nó là $ac$ hoặc $bd$. Nếu đó là $bd$ thì $P$ kết thúc tại $b$ bằng một cạnh của $M_1$, và $C = P + bd$ là một chu trình. Nếu đó là $ac$ thì $P$ kết thúc tại một đỉnh $v \in \{a, c\}$ bằng một cạnh của $M_2$, và $C = P + vb + bd$ là một chu trình; ở đây $b \notin P$, vì $bd$ là cạnh $M_2$ của $b$.

Trong cả hai trường hợp, $C$ là một chu trình có các cạnh lần lượt nằm trong $M_2$ và nằm ngoài $M_2$, và $bd$ là cạnh duy nhất của nó nằm ngoài $G^*$. Thay các cạnh của $M_2$ trên $C$ bằng các cạnh còn lại của $C$. Kết quả là một cặp ghép hoàn hảo của $G^*$, một mâu thuẫn.
:::

Chứng minh không cho cách nhanh để tìm cặp ghép. @sec:gmat-blossom cho một cách. Anderson tìm ra một chứng minh ngắn khác, bằng định lý Hall (@exr:gmat-anderson).

## Lại định lý Petersen

D1 đã suy ra định lý Petersen từ định lý Tutte: một đồ thị bậc ba không có cầu thì có cặp ghép hoàn hảo (@thm:match-petersen). Cùng phép đếm đó cho phép hai cầu.

::: corollary cor:gmat-petersen-again (Đồ thị bậc ba có ít cầu) {lean="none: Mathlib has Tutte's theorem, but the count of the edges from odd components in a cubic graph is a long proof"}
Mọi đồ thị bậc ba có nhiều nhất hai cầu đều có cặp ghép hoàn hảo.
:::

::: proof
Cho $S$ là một tập đỉnh, và cho $K$ là một thành phần lẻ của $G - S$ có $m_K$ cạnh đi tới $S$. Như trong chứng minh của @thm:match-petersen, $m_K$ lẻ. Nếu $m_K = 1$ thì cạnh duy nhất đó là một cầu, và các thành phần khác nhau cho các cầu khác nhau. Vậy nhiều nhất hai thành phần lẻ có $m_K = 1$, và các thành phần khác có $m_K \ge 3$. Các đỉnh của $S$ là đầu mút của nhiều nhất $3 \lvert S \rvert$ cạnh, nên
$$ 3 \operatorname{odd}(G - S) - 4 \le \sum_K m_K \le 3 \lvert S \rvert . $$
Vậy $\operatorname{odd}(G - S) \le \lvert S \rvert + 4/3$, và $\operatorname{odd}(G - S) \le \lvert S \rvert + 1$. Một đồ thị bậc ba có $3n = 2m$, nên $n$ chẵn, và @prop:gmat-deficiency-parity làm cho $\operatorname{odd}(G - S) - \lvert S \rvert$ chẵn. Vậy $\operatorname{odd}(G - S) \le \lvert S \rvert$, và @thm:gmat-tutte áp dụng được.
:::

Ba cầu có thể chặn một cặp ghép hoàn hảo: đồ thị của @fig:tutte-odd trong D1 là bậc ba và không có cặp ghép hoàn hảo nào.

## Định lý Hall suy từ định lý Tutte

Định lý Tutte chứa định lý Hall (@thm:hall).

::: proposition prop:gmat-hall-from-tutte (Hall suy từ Tutte)
Cho $G$ là đồ thị hai phía với hai phía $X$ và $Y$, và cho $\lvert N(T) \rvert \ge \lvert T \rvert$ với mọi $T \subseteq X$. Khi đó $G$ có một cặp ghép phủ $X$.
:::

::: proof
Tập $T = X$ cho $\lvert Y \rvert \ge \lvert X \rvert$. Thêm $\lvert Y \rvert - \lvert X \rvert$ đỉnh mới vào $X$, mỗi đỉnh kề với mọi đỉnh của $Y$. Điều kiện Hall vẫn đúng, vì một tập chứa một đỉnh mới có toàn bộ $Y$ là các đỉnh kề. Vậy ta có thể giả sử $\lvert X \rvert = \lvert Y \rvert$. Cho $H$ là $G$ được thêm mọi cạnh giữa các đỉnh của $Y$, và cho $S$ là một tập đỉnh của $H$.

Trong $H - S$, các đỉnh của $Y - S$ nằm trong một thành phần liên thông. Mọi thành phần khác là một đỉnh đơn lẻ $x \in X - S$ với $N(x) \subseteq S$. Cho $T$ là tập các đỉnh này. Khi đó $N(T) \subseteq S \cap Y$, và điều kiện Hall cho $\lvert T \rvert \le \lvert S \rvert$. Vậy $\operatorname{odd}(H - S) \le \lvert S \rvert + 1$. Bây giờ $H$ có $2 \lvert X \rvert$ đỉnh, nên @prop:gmat-deficiency-parity cho $\operatorname{odd}(H - S) \le \lvert S \rvert$. Theo @thm:gmat-tutte, $H$ có một cặp ghép hoàn hảo. Không đỉnh nào của $X$ được ghép bên trong $X$, nên $\lvert X \rvert$ đỉnh của $X$ dùng hết $Y$. Vậy không cạnh nào bên trong $Y$ được dùng, và cặp ghép nằm trong $G$.
:::

::: lean prop:gmat-hall-from-tutte
:::

::: check chk:gmat-tutte
1. Chứng minh rằng thêm một cạnh giữa hai thành phần lẻ của $G - S$ làm $\operatorname{odd}(G - S)$ giảm 2.
2. Trong chứng minh của @thm:gmat-tutte, vì sao cạnh của $M_1$ tại $d$ là một cạnh của $G^*$?
3. Vẽ một đồ thị bậc ba có đúng một cầu, và tìm một cặp ghép hoàn hảo của nó.
:::
