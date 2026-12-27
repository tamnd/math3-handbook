---
title: "Thế"
source: content/C7-combinatorial-optimization/03-paths-trees/02-spst-potentials.md
source_hash: "9e42de6e"
translator: agent
reviewed_by: ""
---

Một đồ thị có hướng nhỏ với một chi phí âm có các cung $s \to a$ với chi phí 3, $a \to t$ với chi phí $-2$ và $s \to t$ với chi phí 2. Có hành trình nào từ $s$ đến $t$ tốn ít hơn 1 không? Hãy cho các đỉnh những số $\pi(s) = 0$, $\pi(a) = 3$ và $\pi(t) = 1$. Không cung nào làm con số này tăng nhiều hơn chi phí của nó: các hiệu là 3, $-2$ và 1. Vậy không hành trình nào từ $s$ đến $t$ tốn ít hơn 1, và hành trình $s, a, t$ tốn đúng 1.

## Thế chấp nhận được

Trong chương này, một đồ thị có hướng $D = (V, A)$ là hữu hạn. Đồ thị có thể có khuyên và cung song song. Các kết quả của D12 mà ta dùng vẫn đúng. Trong các cung song song, chỉ cung rẻ nhất là đáng kể. Một khuyên có chi phí ít nhất bằng 0 không đóng vai trò gì, còn một khuyên có chi phí âm là một chu trình âm. Mỗi cung $a$ có một chi phí thực $c(a)$. Một cung từ $v$ đến $w$ được viết là $a = (v, w)$, kể cả khi có những cung song song với nó. Một *hành trình* có thể lặp lại đỉnh và cung, và chi phí của nó tính mỗi cung đúng số lần hành trình dùng cung đó. Một *đường đi* không lặp lại đỉnh nào. D12 gọi một hành trình có chi phí nhỏ nhất là một đường đi ngắn nhất (@def:gra-shortest-weight). Ta cũng làm như vậy, và viết $\delta(s, v)$ cho chi phí của nó, *khoảng cách* từ $s$ đến $v$. Nếu không có chu trình âm, ta có thể cắt bỏ các chu trình của một hành trình mà chi phí không tăng. Vậy khi đó có một đường đi ngắn nhất là đường đi theo nghĩa chặt chẽ.

::: definition def:spst-potential (Thế chấp nhận được)
Cho $D = (V, A)$ là một đồ thị có hướng với các chi phí thực $c$. Một **thế chấp nhận được** cho $c$ là một hàm $\pi : V \to \mathbb{R}$ thỏa
$$ \pi(w) - \pi(v) \le c(a) \quad \text{với mỗi cung } a = (v, w) . $$ {#eq:spst-potential}
*Chi phí rút gọn* của cung $a = (v, w)$ là $c_\pi(a) = c(a) + \pi(v) - \pi(w)$.
:::

Vậy $\pi$ chấp nhận được đúng khi mọi chi phí rút gọn đều không âm. Một cung có chi phí rút gọn 0 được gọi là *chặt*. Nếu thay mỗi cạnh của một đồ thị bằng hai cung có cùng chi phí, mỗi chiều một cung, thì @eq:spst-potential chính là điều kiện @eq:spst-strings cho các sợi dây.

Khi cộng các chi phí rút gọn dọc theo một hành trình $P$ từ $s$ đến $t$, tổng thu gọn lại: mỗi đỉnh ở giữa xuất hiện một lần với dấu $+$ và một lần với dấu $-$. Do đó
$$ c_\pi(P) = c(P) + \pi(s) - \pi(t) . $$ {#eq:spst-telescope}
Lượng hiệu chỉnh chỉ phụ thuộc vào hai đầu. Vậy $c$ và $c_\pi$ có cùng các đường đi ngắn nhất, và mỗi chu trình có cùng một chi phí theo cả hai. Đây là @prop:gra-johnson, trong đó hàm này được gọi là $h$. Trong C4, chi phí rút gọn của một cột có được bằng cách trừ đi các hệ số nhân của các hàng (@def:lpsx-reduced-cost). Đó là cùng một con số, nếu cột của cung $(v, w)$ có phần tử $1$ ở hàng $w$ và $-1$ ở hàng $v$.

::: pitfall pit:spst-sign (Người ta dùng cả hai dấu)
Một số sách định nghĩa thế với dấu ngược lại, $\pi(v) - \pi(w) \le c(a)$. Khi đó các số giảm dọc theo một đường đi, và $\pi(s) - \pi(t)$ là cận. Trong tập sách này, thế *tăng* dọc theo một đường đi, nhiều nhất bằng chi phí. Hãy thử dấu với một cung trước khi bạn dùng một công thức của sách khác.
:::

Những chi phí nào có một thế chấp nhận được? Nếu $\pi$ chấp nhận được, thì mỗi chu trình $C$ có $c(C) = c_\pi(C) \ge 0$. Vậy không có [[negative-cycle|chu trình âm]]. Ngược lại, giả sử không có chu trình âm. Thêm một đỉnh mới $q$ và một cung có chi phí 0 từ $q$ đến mỗi đỉnh. Theo @prop:gra-johnson, các khoảng cách $\pi(v) = \delta(q, v)$ thỏa @eq:spst-potential. Thuật toán Bellman-Ford tính các khoảng cách này, hoặc tìm ra một chu trình âm (@thm:gra-bellman-ford). *Vậy có một thế chấp nhận được khi và chỉ khi không có chu trình âm.* Nếu các chi phí là số nguyên, các khoảng cách này là số nguyên.

## Hiệu lớn nhất

::: theorem thm:spst-duality (Đường đi ngắn nhất và thế) {lean="none: bài tập exr:spst-lean-potential chứng minh bất đẳng thức cho các hành trình trong một đồ thị"}
Cho $D$ là một đồ thị có hướng với các chi phí thực $c$ và không có chu trình âm, và cho $t$ tới được từ $s$. Khi đó
$$ \delta(s, t) = \max \{ \pi(t) - \pi(s) : \pi \text{ là một thế chấp nhận được} \} . $$
Nếu các chi phí là số nguyên, thì giá trị lớn nhất đạt được tại một thế có các giá trị nguyên.
:::

::: proof
Cho $\pi$ là một thế chấp nhận được và $P$ là một hành trình từ $s$ đến $t$. Theo @eq:spst-telescope, $c(P) - (\pi(t) - \pi(s)) = c_\pi(P) \ge 0$. Vậy $\pi(t) - \pi(s) \le \delta(s, t)$.

Để có đẳng thức, ta cần một thế tốt. Cho $\rho$ là một thế chấp nhận được bất kỳ. Nó tồn tại vì không có chu trình âm, và với các chi phí nguyên ta lấy một thế nguyên. Cho $d(v)$ là khoảng cách từ $s$ đến $v$ theo các chi phí rút gọn $c_\rho \ge 0$. Nó có thể bằng $\infty$, nhưng $d(t)$ hữu hạn. Cắt các khoảng cách ở độ cao $d(t)$, rồi cộng vào:
$$ \pi(v) = \rho(v) + \min(d(v), d(t)) . $$ {#eq:spst-cut-off}
Để thấy $\pi$ chấp nhận được, cho $a = (v, w)$ là một cung, và viết $d'(v) = \min(d(v), d(t))$. Ta khẳng định $d'(w) - d'(v) \le c_\rho(a)$. Nếu $d(v) \ge d(t)$, vế trái nhiều nhất bằng 0. Nếu $d(v) < d(t)$, thì $d'(w) \le d(w) \le d(v) + c_\rho(a) = d'(v) + c_\rho(a)$. Bây giờ
$$ \pi(w) - \pi(v) = \rho(w) - \rho(v) + d'(w) - d'(v) \le \rho(w) - \rho(v) + c_\rho(a) = c(a) . $$
Vì $d(s) = 0$, ta có $\pi(t) - \pi(s) = \rho(t) - \rho(s) + d(t)$. Theo @eq:spst-telescope áp dụng cho một đường đi ngắn nhất, số này bằng $\delta(s, t)$.
:::

Chứng minh cắt các khoảng cách vì có thể có những đỉnh không tới được từ $s$. Khi mọi khoảng cách $\delta(s, v)$ đều hữu hạn, chính hàm $\pi(v) = \delta(s, v)$ là một nghiệm.

Điều kiện bù ở đây có một dạng đơn giản. Cho $\pi$ là một thế có hiệu lớn nhất. Theo @eq:spst-telescope, một hành trình $P$ từ $s$ đến $t$ tốn $\delta(s, t) + c_\pi(P)$. *Vậy $P$ ngắn nhất đúng khi mỗi cung của nó đều chặt.* Còn $c_\pi(a)$ cho biết một hành trình thiệt ít nhất bao nhiêu nếu nó dùng cung $a$.

::: example ex:spst-route (Đường đi từ A đến G)
Lấy bản đồ như một đồ thị có hướng với 24 cung, và thế $\pi(v) = 15 - \delta(v, G)$. Các giá trị của nó từ A đến H là $0, 3, 6, 11, 7, 9, 15, 3$. Ta biết $\pi(G) - \pi(A) = 15$. Hãy nhìn các chi phí rút gọn của ba đường đi.

| đường đi | chi phí rút gọn của các cung | tổng | độ dài |
| --- | --- | --- | --- |
| A, C, D, G | 0, 0, 0 | 0 | 15 |
| A, B, E, D, G | 2, 0, 0, 0 | 2 | 17 |
| A, B, C, D, G | 2, 2, 0, 0 | 4 | 19 |

Với cung từ A đến B, con số này là $5 + 0 - 3 = 2$. Ai đi từ A đến B thì ngay lúc ấy đã mất 2 kilômét, dù mọi lựa chọn khác đều hoàn hảo. @fig:spst-potential vẽ ba đường đi này.
:::

::: figure fig:spst-potential {fig=c7-spst-potential width=0.8}
Ba đường đi từ A đến G. Tọa độ ngang là độ dài đã đi, và tọa độ dọc là thế $\pi(v) = 15 - \delta(v, G)$. Không bước nào dốc hơn đường chéo. Đường đi nét liền A, C, D, G nằm trên đường chéo. Đường đi nét đứt A, B, E, D, G kết thúc cách đường chéo 2 đơn vị về bên phải, và đường đi nét chấm A, B, C, D, G kết thúc cách 4 đơn vị về bên phải. Khoảng hở theo chiều ngang này là tổng các chi phí rút gọn.
:::

## Bài toán quy hoạch tuyến tính đằng sau

Cho $\delta^-(v)$ là tập các cung đi vào $v$, và $\delta^+(v)$ là tập các cung đi ra khỏi $v$. Khuyên không thuộc tập nào trong hai tập này. Với $s \ne t$, cho một đơn vị chảy từ $s$ đến $t$:
$$ \min cx \quad \text{với ràng buộc} \quad x \ge 0, \quad x(\delta^-(v)) - x(\delta^+(v)) = \begin{cases} 1 & \text{nếu } v = t, \\ -1 & \text{nếu } v = s, \\ 0 & \text{với các đỉnh khác}. \end{cases} $$ {#eq:spst-flow}
Vectơ liên thuộc của một đường đi từ $s$ đến $t$ chấp nhận được, và giá trị của nó là chi phí của đường đi. Các quy tắc của @prop:pldy-duality cho bài toán đối ngẫu. Nó có một ẩn tự do $\pi(v)$ cho mỗi đỉnh, ràng buộc $\pi(w) - \pi(v) \le c(a)$ cho mỗi cung, và hàm mục tiêu $\pi(t) - \pi(s)$ cần làm lớn nhất. Vậy @thm:spst-duality nói rằng bài toán @eq:spst-flow có một nghiệm tối ưu là một đường đi. Ta cũng thấy điều gì xảy ra khi thiếu các giả thiết.

- *$t$ không tới được, và không có chu trình âm.* Cho $U$ là tập các đỉnh không tới được từ $s$. Không cung nào đi vào $U$. Vậy ta có thể cộng một số $M \ge 0$ bất kỳ vào $\pi$ trên $U$, và $\pi$ vẫn chấp nhận được. Hiệu $\pi(t) - \pi(s)$ không có cận trên, và @eq:spst-flow không có nghiệm chấp nhận được.
- *$t$ tới được, và có một chu trình âm.* Khi đó không tồn tại thế chấp nhận được. Bài toán @eq:spst-flow không bị chặn, vì ta có thể cộng thêm vectơ liên thuộc của chu trình hết lần này đến lần khác.

Nếu $t$ không tới được và có một chu trình âm, thì cả hai bài toán đều không có nghiệm chấp nhận được.

::: pitfall pit:spst-negative-cycle (Một chu trình âm ở xa)
Cho một đồ thị có hướng có cung $s \to t$ với chi phí 5 và một chu trình âm không tới được từ $s$. Khoảng cách $\delta(s, t) = 5$ hữu hạn, nhưng không có thế chấp nhận được, và bài toán @eq:spst-flow không bị chặn. Cách khắc phục là xóa mỗi đỉnh không nằm trên một hành trình nào từ $s$ đến $t$. Việc này không làm thay đổi $\delta(s, t)$. Nếu vẫn còn một chu trình âm, thì $\delta(s, t) = -\infty$, còn nếu không, định lý áp dụng được.
:::

## Tìm kiếm có ước đoán

Thuật toán Dijkstra xét các đỉnh theo thứ tự khoảng cách từ $s$. Nó đi về mọi hướng, kể cả hướng ra xa $t$. Giả sử ta có một ước đoán $h(v)$ về khoảng cách còn lại từ $v$ đến $t$. Khi đó lẽ tự nhiên là đi tiếp ở đỉnh có khoảng cách đã đi cộng với ước đoán là nhỏ nhất. Khi nào thì cách này đúng?

Ta đòi hỏi hai điều ở ước đoán:
$$ h(t) = 0 \quad \text{và} \quad h(v) \le c(a) + h(w) \ \text{ với mỗi cung } a = (v, w) . $$ {#eq:spst-guess}
Điều thứ hai nói rằng một bước không thể làm ước đoán giảm nhiều hơn chi phí của bước đó. Cộng các bất đẳng thức dọc theo một hành trình từ $v$ đến $t$ cho $h(v) \le \delta(v, t)$: ước đoán không bao giờ quá lớn. Nói theo lời của mục này, *$-h$ là một thế chấp nhận được*, và các chi phí rút gọn của nó là
$$ c_{-h}(a) = c(a) - h(v) + h(w) \ge 0 . $$

::: algorithm alg:spst-astar (Tìm kiếm A*) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị có hướng với các chi phí thực $c$, hai đỉnh $s$ và $t$, và một ước đoán $h$ thỏa @eq:spst-guess.
1. Đặt $d[s] = 0$ và $d[v] = \infty$ với mỗi đỉnh khác. Chưa đỉnh nào hoàn tất.
2. Trong các đỉnh chưa hoàn tất và có $d[v] < \infty$, chọn một đỉnh $u$ có $d[u] + h(u)$ nhỏ nhất. Nếu không có đỉnh nào, dừng lại và báo rằng $t$ không tới được.
3. Hoàn tất $u$. Nếu $u = t$, dừng lại, trả về $d[t]$, và đi ngược theo các cung cuối để tìm một đường đi.
4. Với mỗi cung $a = (u, w)$ có $d[u] + c(a) < d[w]$, trong đó $w$ chưa hoàn tất, đặt $d[w] = d[u] + c(a)$ và ghi $a$ là cung cuối của $w$. Quay lại bước 2.
:::

Phương pháp này được gọi là tìm kiếm A\*, đọc là **tìm kiếm A sao**. Với $h = 0$ và các chi phí không âm, nó là thuật toán Dijkstra dừng lại ở $t$.

::: theorem thm:spst-astar (Ước đoán làm cho việc tìm kiếm nhỏ lại) {lean="none: Mathlib không có thuật toán tìm kiếm trên đồ thị; được các phép thử Go kiểm tra"}
Cho $D$ có $n$ đỉnh và $m$ cung, và cho $h$ thỏa @eq:spst-guess.

1. @alg:spst-astar dừng sau nhiều nhất $n$ vòng và $O(n^2 + m)$ bước. Nó trả về $\delta(s, t)$ và một đường đi ngắn nhất, hoặc nó báo đúng rằng $t$ không tới được từ $s$.
2. Cho $t$ tới được và $K = \delta(s, t)$. Mỗi đỉnh $v$ đã hoàn tất có $d[v] = \delta(s, v)$ và $\delta(s, v) + h(v) \le K$. Mỗi đỉnh $v$ có $\delta(s, v) + h(v) < K$ đều được hoàn tất.
3. Cho $h'$ là một ước đoán khác thỏa @eq:spst-guess, $h' \le h$, và cho $t$ tới được. Nếu phép tìm kiếm với $h$ hoàn tất $v$ mà phép tìm kiếm với $h'$ thì không, thì $\delta(s, v) + h(v) = \delta(s, v) + h'(v) = K$.
:::

::: proof
Vì $-h$ là một thế chấp nhận được, không có chu trình âm.

1. Đặt $d'[v] = d[v] - h(s) + h(v)$. Khi đó mỗi vòng chọn đỉnh chưa hoàn tất có $d'[u]$ nhỏ nhất. Phép so sánh ở bước 4 cũng chính là $d'[u] + c_{-h}(a) < d'[w]$. Vậy lần chạy này là một lần chạy của thuật toán Dijkstra với các chi phí $c_{-h} \ge 0$. Theo @thm:dijkstra-correct, vốn cũng đúng cho đồ thị có hướng (@sec:gra-bellman-ford), $d'[u]$ là khoảng cách từ $s$ đến $u$ theo $c_{-h}$ khi $u$ được hoàn tất. Theo @eq:spst-telescope, khoảng cách theo $c$ là $d'[u] + h(s) - h(u) = d[u]$, với cùng các đường đi ngắn nhất. Nếu không chọn được đỉnh nào, thì mọi đỉnh tới được đều đã hoàn tất, và $t$ không nằm trong số đó. Mỗi vòng hoàn tất một đỉnh, và nó so sánh nhiều nhất $n$ số. Tất cả các lần thực hiện bước 4 gộp lại xét mỗi cung nhiều nhất một lần.
2. Các giá trị $d'[u]$ của những đỉnh được chọn không bao giờ giảm. Thật vậy, $u$ đã có giá trị nhỏ nhất, và mỗi giá trị mới là $d'[u] + c_{-h}(a) \ge d'[u]$. Đỉnh được chọn cuối cùng là $t$, với $d'[t] = K - h(s)$. Vậy mỗi $v$ đã hoàn tất có $\delta(s, v) - h(s) + h(v) \le K - h(s)$. Bây giờ cho $\delta(s, v) + h(v) < K$, và giả sử $v$ chưa hoàn tất khi thuật toán kết thúc. Lấy một đường đi ngắn nhất từ $s$ đến $v$, và cho $w$ là đỉnh đầu tiên chưa hoàn tất của nó. Đỉnh này không phải là $s$, vốn được chọn đầu tiên. Đỉnh $u$ đứng trước nó đã hoàn tất với khoảng cách đúng. Đỉnh $u$ này không phải là $t$, vì các khoảng cách theo $c_{-h}$ không giảm dọc theo đường đi, và tại $v$ khoảng cách nhỏ hơn $d'[t]$. Vậy phép tìm kiếm đã xét cung từ $u$ đến $w$, và $d'[w]$ là khoảng cách từ $s$ đến $w$ theo $c_{-h}$. Do đó $d'[w] \le \delta(s, v) - h(s) + h(v) < d'[t]$, vì các chi phí $c_{-h}$ không âm. Vậy vòng cuối cùng lẽ ra đã chọn $w$ chứ không phải $t$, mâu thuẫn.
3. Theo phần 2 cho $h$ và cho $h'$, ta có $K \ge \delta(s, v) + h(v) \ge \delta(s, v) + h'(v) \ge K$.
:::

Vậy một ước đoán lớn hơn hoàn tất cũng những đỉnh ấy hoặc ít hơn, trừ những đỉnh có tổng đúng bằng $K$. Với những đỉnh này, quy tắc khi bằng nhau quyết định. Cho các chi phí không âm và $h \ge 0$, và so sánh với Dijkstra, tức là $h' = 0$. Các ngoại lệ có $\delta(s, v) = K$ và $h(v) = 0$. Vậy không có ngoại lệ nào nếu $h(v) > 0$ với mỗi $v \ne t$. Nếu $t$ tới được từ mỗi đỉnh, thì ước đoán tốt nhất là chính khoảng cách còn lại $h(v) = \delta(v, t)$, và khi đó mọi đỉnh đã hoàn tất đều nằm trên các đường đi ngắn nhất từ $s$ đến $t$.

::: example ex:spst-guess-map (Một ước đoán cho bản đồ)
Trong hình của @fig:gopt-opening, độ dài của mỗi con đường là khoảng cách theo chiều ngang cộng với khoảng cách theo chiều dọc giữa hai đầu của nó. Cho $h(v)$ là khoảng cách cùng loại từ $v$ đến G, đo dọc theo hai trục. Theo bất đẳng thức tam giác cho khoảng cách này, @eq:spst-guess đúng.

| thị trấn | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ước đoán $h$ | 15 | 10 | 9 | 4 | 6 | 6 | 0 | 10 |
| khoảng cách đến G | 15 | 12 | 9 | 4 | 8 | 6 | 0 | 12 |

Xuất phát ở A. Khi đó B, C và H đang mở, với các tổng $5 + 10$, $6 + 9$ và $5 + 10$, đều bằng 15. Khi các tổng bằng nhau, chương trình của ta chọn đỉnh có khoảng cách đã đi lớn nhất, nên nó lấy C. Khi đó D có tổng $11 + 4 = 15$ và F có $11 + 6 = 17$. Nó lấy D rồi lấy G. Bốn thị trấn được hoàn tất. Phép tìm kiếm của Dijkstra hoàn tất cả tám. Với một quy tắc khác cho trường hợp bằng nhau, B, H và E cũng có thể được hoàn tất, vì các tổng của chúng đúng bằng 15. F không bao giờ được hoàn tất.
:::

Phép tìm kiếm còn cho nghiệm đối ngẫu. Theo @eq:spst-cut-off với $\rho = -h$, và sai khác hằng số $h(s)$, hàm
$$ \pi(v) = \min(d[v] + h(v), \ d[t]) - h(v) $$ {#eq:spst-search-potential}
là một thế chấp nhận được có $\pi(t) - \pi(s) = \delta(s, t)$. Ở đây $d[v]$ là giá trị khi phép tìm kiếm kết thúc. Công thức này cũng đúng cho một đỉnh chưa hoàn tất: với đỉnh đó, cả $d[v] + h(v)$ lẫn $\delta(s, v) + h(v)$ đều ít nhất bằng $d[t]$, nên giá trị nhỏ nhất là $d[t]$. Trong ví dụ, ta được $\pi = (0, 5, 6, 11, 9, 9, 15, 5)$.

Đây là vòng lặp của chương trình. Nó tìm tổng nhỏ nhất bằng cách nhìn mọi đỉnh.

```go file=examples/C7/paths/search.go region=search
for !done[t] {
    u := -1
    for v := range d.N { // the open vertex with the smallest sum of distance and guess
        if done[v] || r.Dist[v] == None {
            continue
        }
        if u < 0 || r.Dist[v]+guess[v] < r.Dist[u]+guess[u] ||
            r.Dist[v]+guess[v] == r.Dist[u]+guess[u] && r.Dist[v] > r.Dist[u] {
            u = v
        }
    }
    if u < 0 {
        return r // t is not reachable from s
    }
    done[u] = true
    r.Finished = append(r.Finished, u)
    for _, i := range out[u] {
        if a := d.Arcs[i]; !done[a.To] && r.Dist[u]+a.Cost < r.Dist[a.To] {
            r.Dist[a.To], r.Last[a.To] = r.Dist[u]+a.Cost, i
        }
    }
}
```

@fig:spst-astar so sánh hai ước đoán trên một lưới có bức tường.

::: figure fig:spst-astar {fig=c7-spst-astar width=0.95}
Hai phép tìm kiếm từ $s$ đến $t$ trên một lưới có $26 \cdot 13$ điểm và các chi phí đơn vị. Bức tường, vẽ như một dấu ngoặc đậm, chiếm 13 điểm và mở về bên trái. Các chấm lớn là các điểm đã hoàn tất, các chấm nhỏ là các điểm chưa hoàn tất. Đường kẻ là một đường đi ngắn nhất có 22 bước. Bên trái: với ước đoán 0, phép tìm kiếm hoàn tất 284 trong 325 điểm. Bên phải: ước đoán là khoảng cách theo chiều ngang cộng với khoảng cách theo chiều dọc đến $t$, và 74 điểm được hoàn tất.
:::

Với ước đoán $\max(\lvert x_v - x_t \rvert, \lvert y_v - y_t \rvert)$, tức là số lớn hơn trong hai khoảng cách, phép tìm kiếm hoàn tất 175 điểm. Ước đoán này nằm giữa hai ước đoán kia, và con số cũng vậy. Ước đoán không biết đến bức tường. Phép tìm kiếm chạy vào trong dấu ngoặc, lấp đầy nó, rồi đi vòng qua.

::: check chk:spst-potentials
1. Trong @ex:spst-route, hãy tính các chi phí rút gọn của đường đi A, H, E, D, G và của cung từ D quay lại C.
2. Một đồ thị có hướng có các đỉnh $v$ và $w$, một cung $v \to w$ với chi phí 3 và một cung $w \to v$ với chi phí $-2$. Hiệu $\pi(w) - \pi(v)$ có thể nhận những giá trị nào? Điều gì thay đổi nếu chi phí thứ hai là $-4$?
3. Phép tìm kiếm trên bản đồ hoàn tất những thị trấn nào với ước đoán $h(v) = \delta(v, G)$? Quy tắc khi bằng nhau có ảnh hưởng gì không?
:::
