---
title: "Số hạng thứ hai"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/06-esst-second-term.md
source_hash: "29ae504d"
translator: agent
reviewed_by: ""
---

Với một đồ thị $H$ có $\chi(H) = 3$, ta biết rằng $\operatorname{ex}(n, H) = \frac{n^2}{4} + o(n^2)$. Số hạng $o(n^2)$ lớn đến đâu? Với tam giác, nó bằng 0 khi $n$ chẵn. Với khối bát diện, nó còn lớn hơn cả cấp tuyến tính: ta có thể thêm khoảng $n^{3/2}$ cạnh vào đồ thị Turán. Cách dựng đặt một đồ thị không có chu trình 4 đỉnh vào một phần và một cặp ghép vào phần kia.

*Đồ thị nối* (join) của hai đồ thị trên hai tập đỉnh rời nhau $A$ và $B$ có mọi cạnh của hai đồ thị đó và mọi cặp $ab$ với $a \in A$ và $b \in B$.

::: theorem thm:esst-octahedron (Một cận dưới cho khối bát diện)
Với mọi $n \ge 2$,
$$ \operatorname{ex}(n, K_{2,2,2}) \ge \left\lfloor \frac{n^2}{4} \right\rfloor + \operatorname{ex}\left( \left\lceil \frac{n}{2} \right\rceil, C_4 \right) + \left\lfloor \frac{n}{4} \right\rfloor . $$
Vậy $\operatorname{ex}(n, K_{2,2,2}) \ge \frac{n^2}{4} + \left( \frac{\sqrt{2}}{8} + o(1) \right) n^{3/2}$ khi $n \to \infty$.
:::

::: proof
Cho $A$ có $\lceil n/2 \rceil$ đỉnh, với một đồ thị không chứa $C_4$ có $\operatorname{ex}(\lceil n/2 \rceil, C_4)$ cạnh. Cho $B$ có $\lfloor n/2 \rfloor$ đỉnh, với một cặp ghép gồm $\lfloor \lfloor n/2 \rfloor / 2 \rfloor = \lfloor n/4 \rfloor$ cạnh. Gọi $G$ là đồ thị nối của chúng, như trong @fig:esst-octahedron. Số cặp giữa $A$ và $B$ là $\lceil n/2 \rceil \lfloor n/2 \rfloor = \lfloor n^2/4 \rfloor$, nên $G$ có số cạnh như trong định lý.

Giả sử $G$ chứa một khối bát diện $O$ với tập đỉnh $X$. Ta đếm các đỉnh của $X$ nằm trong $A$.

*Có ít nhất bốn đỉnh trong $A$.* Lấy bốn đỉnh của $X \cap A$. Hai đỉnh còn lại của $O$ đối diện nhau hoặc kề nhau. Nếu chúng đối diện nhau, bốn đỉnh đã lấy tạo thành hai cặp đối diện, và $O$ có một chu trình 4 đỉnh trên chúng. Nếu chúng kề nhau, bốn đỉnh đã lấy là $x, x', y, z$, với $x$ đối diện $x'$ và $y$, $z$ lấy từ hai cặp còn lại. Khi đó $x y x' z$ là một chu trình 4 đỉnh của $O$. Trong cả hai trường hợp, đồ thị trên $A$ chứa $C_4$, mâu thuẫn.

*Có nhiều nhất ba đỉnh trong $A$.* Khi đó có ba đỉnh của $X$ nằm trong $B$. Trong $O$, mỗi đỉnh chỉ không kề đúng một đỉnh khác. Vậy trong ba đỉnh này có nhiều nhất một cặp không kề nhau, và một đỉnh nào đó kề với cả hai đỉnh kia. Trong một cặp ghép không đỉnh nào có hai láng giềng, mâu thuẫn.

Với khẳng định thứ hai, @thm:tur-c4 cho $\operatorname{ex}(\lceil n/2 \rceil, C_4) = (\frac{1}{2} + o(1)) (\frac{n}{2})^{3/2}$, và $\frac{1}{2} \cdot 2^{-3/2} = \frac{\sqrt{2}}{8}$. Các số hạng $\lfloor n/4 \rfloor$ và $\lfloor n^2/4 \rfloor - \frac{n^2}{4}$ là $o(n^{3/2})$.
:::

::: figure fig:esst-octahedron {fig=d7-esst-octahedron width=1}
Cách dựng. (a) Với $n = 9$, phần $A$ có 5 đỉnh với 6 cạnh và không có chu trình 4 đỉnh, còn $B$ có 4 đỉnh với một cặp ghép. Cùng với 20 cặp giữa hai phần, ta được 28 cạnh. (b) Một khối bát diện có bốn đỉnh trong $A$ thì có một chu trình 4 đỉnh ở đó. (c) Một khối bát diện có ba đỉnh trong $B$ thì có một đường đi 3 đỉnh ở đó.
:::

::: example ex:esst-octahedron-small (Các giá trị chính xác đến $n = 9$)
Các giá trị $\operatorname{ex}(m, C_4)$ với $m = 3, 4, 5$ là 3, 4 và 6. Với $m = 3$ đó là tam giác, với $m = 4$ là một tam giác thêm một cạnh, và với $m = 5$ là hai tam giác có một đỉnh chung. Từ @thm:esst-octahedron ta được
$$ 9 + 3 + 1 = 13, \qquad 12 + 4 + 1 = 17, \qquad 16 + 4 + 2 = 22, \qquad 20 + 6 + 2 = 28 $$
cạnh với $n = 6, 7, 8, 9$. Với $n = 6$, đây là con số của @ex:esst-six. Một phép tìm kiếm trên các tập cạnh còn thiếu có thể có cho $\operatorname{ex}(7, K_{2,2,2}) = 17$ (@sec:esst-computing). Bây giờ @eq:esst-average với $k = 2$ cho
$$ \operatorname{ex}(8, K_{2,2,2}) \le \left\lfloor \frac{8 \cdot 17}{6} \right\rfloor = 22, \qquad \operatorname{ex}(9, K_{2,2,2}) \le \left\lfloor \frac{9 \cdot 22}{7} \right\rfloor = 28 . $$
Vậy cách dựng là tốt nhất với $n = 6, 7, 8, 9$. Với $n = 10$, hai cận là 33 và 35.
:::

## Cách dựng này tốt đến đâu?

Erdős và Simonovits đã chứng minh rằng cách dựng là tốt nhất với mọi $n$ đủ lớn [@erdossimonovits1971]. Mỗi đồ thị cực trị cho khối bát diện trên $n \ge n_0$ đỉnh là đồ thị nối của một đồ thị cực trị cho $C_4$ và một đồ thị cực trị cho đường đi 3 đỉnh. Đồ thị thứ hai này là một cặp ghép lớn nhất. Hai phần có $\frac{n}{2} + o(n)$ đỉnh. Ta phát biểu định lý này mà không chứng minh. Một chứng minh bắt đầu từ tính ổn định, như trong Chương 1: một đồ thị cực trị ở gần $T_2(n)$, và sau đó ta nghiên cứu một ít cạnh nằm bên trong các phần.

Cùng với @thm:tur-c4, định lý vừa phát biểu cho số hạng thứ hai. Nếu hai phần có $a$ và $n - a$ đỉnh, số cạnh không vượt quá
$$ a (n - a) + \operatorname{ex}(a, C_4) + \frac{n - a}{2} \le \frac{n^2}{4} + \left( \frac{1}{2} + o(1) \right) \left( \frac{n}{2} \right)^{3/2} + \frac{n}{2} . $$
Vậy $\operatorname{ex}(n, K_{2,2,2}) = \frac{n^2}{4} + (\frac{\sqrt{2}}{8} + o(1)) \, n^{3/2}$. Số hạng thứ hai của một đồ thị có sắc số 3 là một bài toán về [[bipartite-graph|đồ thị hai phía]], ở đây là về chu trình 4 đỉnh. Chương 3 nghiên cứu các bài toán như vậy.

::: pitfall pit:esst-both-parts (Chỉ một phần có nhiều cạnh)
Ta không thể đặt vào cả hai phần một đồ thị không chứa $C_4$ có nhiều cạnh. Giả sử mỗi phần có một đỉnh với hai láng giềng nằm trong chính phần đó. Khi đó hai đường đi 3 đỉnh cùng mọi cặp giữa chúng tạo thành một đồ thị chứa khối bát diện. Hai đầu mút của mỗi đường đi là một cặp đối diện, và hai đỉnh giữa là cặp thứ ba.
:::

::: check chk:esst-second-term
1. Đồ thị nối của hai đường đi 3 đỉnh có 13 cạnh. Ta có thể bỏ cạnh nào để còn lại khối bát diện?
2. Từ @thm:esst-octahedron ta được gì với $n = 12$, biết $\operatorname{ex}(6, C_4) = 7$?
3. Vì sao số hạng $n^{3/2}$ không mâu thuẫn với @thm:esst-erdos-stone?
:::
