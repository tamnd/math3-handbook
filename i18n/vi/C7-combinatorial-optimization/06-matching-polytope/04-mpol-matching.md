---
title: "Mọi cặp ghép"
source: content/C7-combinatorial-optimization/06-matching-polytope/04-mpol-matching.md
source_hash: "f8fc7579"
translator: agent
reviewed_by: ""
---

Một tam giác có bốn cặp ghép: tập rỗng và ba cặp ghép có một cạnh. Với các tọa độ $x_1, x_2, x_3$ cho các cạnh, chúng là các điểm 0, $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$. Điều kiện tại các đỉnh là $x_i + x_j \le 1$ với mỗi cặp cạnh. Các điều kiện này thêm vào góc nào?

Đặt cả ba thành đẳng thức. Ta được $(\frac12, \frac12, \frac12)$. Phần bên trái của @fig:mpol-triangle cho thấy đa diện lồi có góc thứ năm này. Bất đẳng thức $x_1 + x_2 + x_3 \le 1$ nói rằng một tam giác có nhiều nhất một cạnh của một cặp ghép. Nó cắt bỏ góc thứ năm, và phần còn lại là đa diện cặp ghép.

::: figure fig:mpol-triangle {fig=c7-mpol-triangle width=0.95}
Bên trái: các điểm $x \ge 0$ có $x_i + x_j \le 1$ của một tam giác. Góc có ba số một nửa được vẽ bằng một hình vuông tô kín. Bên phải: mặt phẳng $x_1 + x_2 + x_3 = 1$, được tô bóng, đã cắt bỏ góc này. Phần còn lại là bao lồi của bốn cặp ghép.
:::

## Các bất đẳng thức bông hoa

Cho $U$ là một tập có số đỉnh lẻ. Một cặp ghép có nhiều nhất $(\lvert U \rvert - 1)/2$ cạnh có cả hai đầu trong $U$. Vậy mỗi cặp ghép thỏa
$$ x(E[U]) \le \frac{\lvert U \rvert - 1}{2} \qquad \text{với mỗi tập lẻ } U \subseteq V . $$ {#eq:mpol-blossom}
Đây là **bất đẳng thức bông hoa** (blossom inequality) của $U$. Với một tập có một đỉnh, nó nói rằng $0 \le 0$. Một nửa tổng của các bất đẳng thức $x(\delta(v)) \le 1$ trên $U$ chỉ cho $x(E[U]) \le \lvert U \rvert / 2$. Với một tập lẻ, bất đẳng thức bông hoa làm tròn vế phải xuống. Chương 7 biến bước này thành một phương pháp.

::: theorem thm:mpol-matching-polytope (Edmonds: đa diện cặp ghép) {lean="none: Mathlib không có đa diện lồi của các cặp ghép trong đồ thị tổng quát"}
Cho $G = (V, E)$ là một đồ thị không có khuyên. Khi đó $\operatorname{M}(G)$ là tập mọi $x \in \mathbb{R}^E$ thỏa
$$ x \ge 0, \qquad x(\delta(v)) \le 1 \ (v \in V), \qquad x(E[U]) \le \tfrac12 (\lvert U \rvert - 1) \ (U \subseteq V \text{ lẻ}) . $$ {#eq:mpol-matching-system}
:::

Ý tưởng là cho mỗi đỉnh tự do một bạn cặp. Lấy một bản sao thứ hai của đồ thị, và nối mỗi đỉnh với bản sao của nó, như trong @fig:mpol-two-copies.

::: figure fig:mpol-two-copies {fig=c7-mpol-two-copies width=0.8}
Hai bản của một đồ thị có năm đỉnh, và một cạnh nét đứt giữa mỗi đỉnh và bản sao của nó. Các cạnh đậm là một cặp ghép của đồ thị, bản sao của cặp ghép ấy, và cạnh giữa hai bản của đỉnh tự do. Chúng tạo thành một cặp ghép hoàn hảo.
:::

::: proof
Mỗi cặp ghép thỏa hệ này, nên mỗi tổ hợp lồi của các cặp ghép cũng vậy. Bây giờ giả sử $x$ thỏa hệ. Gọi $\widehat{G}$ là đồ thị gồm $G$, một bản sao $G'$ với một đỉnh $v'$ cho mỗi $v$ và một cạnh $e'$ cho mỗi $e$, và các cạnh $vv'$ với mọi $v \in V$. Đặt
$$ \widehat x_e = \widehat x_{e'} = x_e, \qquad \widehat x_{vv'} = 1 - x(\delta(v)) . $$
Không có giá trị nào âm, và tổng tại mỗi đỉnh của $\widehat{G}$ là 1. Ta kiểm tra các lát cắt lẻ. Một tập lẻ của $\widehat{G}$ có dạng $W = A \cup B'$ với $A, B \subseteq V$, trong đó $\lvert A \rvert + \lvert B \rvert$ là số lẻ. Cạnh $vv'$ nằm trong lát cắt của nó nếu $v$ nằm trong đúng một trong hai tập $A$ và $B$. Vậy
$$ \widehat x(\delta(W)) = x(\delta(A)) + x(\delta(B)) + \sum_{v \in A \mathbin{\triangle} B} \bigl( 1 - x(\delta(v)) \bigr) . $$ {#eq:mpol-two-cuts}
Một trong hai tập $A \setminus B$ và $B \setminus A$ là lẻ, vì các cỡ của chúng có tổng lẻ. Gọi tập đó là $C$. Mỗi cạnh trong $\delta(C)$ nằm trong $\delta(A)$ hoặc trong $\delta(B)$. Để thấy điều này, giả sử $C = A \setminus B$, và $pq$ là một cạnh có $p \in C$ và $q \notin C$. Nếu $q \notin A$ thì cạnh này nằm trong $\delta(A)$. Nếu $q \in A$ thì $q \in B$ và $p \notin B$, nên cạnh này nằm trong $\delta(B)$. Trường hợp $C = B \setminus A$ cũng như vậy. Trong tổng của @eq:mpol-two-cuts, ta chỉ giữ lại các số hạng của $C$. Ta được
$$ \widehat x(\delta(W)) \ge x(\delta(C)) + \lvert C \rvert - \sum_{v \in C} x(\delta(v)) = \lvert C \rvert - 2 x(E[C]) \ge 1 . $$
Ở đây, tổng trên $C$ đếm mỗi cạnh bên trong $C$ hai lần và mỗi cạnh của $\delta(C)$ một lần, và bước cuối cùng là bất đẳng thức bông hoa của $C$.

Vậy $\widehat x$ thỏa hệ của @thm:mpol-edmonds cho $\widehat{G}$, và nó là một tổ hợp lồi của các cặp ghép hoàn hảo của $\widehat{G}$. Các cạnh của một cặp ghép hoàn hảo của $\widehat{G}$ nằm trong $G$ tạo thành một cặp ghép của $G$. Vậy $x$ là một tổ hợp lồi của các cặp ghép của $G$.
:::

Với một tam giác, đồ thị $\widehat{G}$ là hình lăng trụ của @sec:mpol-opening. Điểm có ba số một nửa trở thành điểm $h$, và bất đẳng thức bông hoa của tam giác trở thành lát cắt giữa hai tam giác.

## Các số nguyên trong bài toán đối ngẫu

Theo định lý, trọng số lớn nhất của một cặp ghép là giá trị tối ưu của một bài toán quy hoạch tuyến tính. Bài toán đối ngẫu của nó có một số $y_v \ge 0$ cho mỗi đỉnh và một số $z_U \ge 0$ cho mỗi tập lẻ có $\lvert U \rvert \ge 3$. Đó là giá trị nhỏ nhất của
$$ \sum_{v \in V} y_v + \sum_U \frac{\lvert U \rvert - 1}{2}\, z_U \quad \text{với điều kiện} \quad y_u + y_v + \sum_{U \ni u, v} z_U \ge w_e \ \text{ với mỗi cạnh } e = uv . $$ {#eq:mpol-matching-dual}
Với các trọng số nguyên, @cor:wmat-max-weight đã tìm được một nghiệm tối ưu trong đó mỗi $y_v$ là một bội của $\frac12$. Ta có thể làm tốt hơn.

::: theorem thm:mpol-cunningham-marsh (Cunningham và Marsh) {lean="none: Mathlib không có hệ nguyên đối ngẫu hoàn toàn"}
Cho $G$ là một đồ thị không có khuyên. Hệ @eq:mpol-matching-system là nguyên đối ngẫu hoàn toàn: với mỗi hàng nguyên $w$, bài toán @eq:mpol-matching-dual có một nghiệm tối ưu nguyên.
:::

::: proof
Gọi $\nu(w)$ là trọng số lớn nhất của một cặp ghép. Theo tính đối ngẫu yếu, giá trị nhỏ nhất trong @eq:mpol-matching-dual ít nhất là $\nu(w)$. Vậy ta cần một nghiệm nguyên có giá trị $\nu(w)$. Giả sử có một cặp $(G, w)$ không có nghiệm như thế, và lấy một cặp có $\lvert V \rvert + \lvert E \rvert + \sum_e \lvert w_e \rvert$ nhỏ nhất. Một cạnh có $w_e \le 0$ không làm thay đổi $\nu(w)$, và ràng buộc của nó luôn đúng. Vậy $w_e \ge 1$ với mỗi cạnh. Ngoài ra, $G$ liên thông và có ít nhất một cạnh.

*Trường hợp 1: có một đỉnh $v$ được phủ bởi mỗi cặp ghép nặng nhất.* Giảm trọng số của mỗi cạnh tại $v$ đi 1, và gọi kết quả là $w'$. Các cặp ghép nặng nhất mất đúng 1, và trước đó mọi cặp ghép khác có trọng số nhiều nhất là $\nu(w) - 1$. Vậy $\nu(w') = \nu(w) - 1$. Cặp $(G, w')$ nhỏ hơn, nên nó có một nghiệm nguyên với giá trị $\nu(w')$. Cộng 1 vào $y_v$. Đây là một nghiệm nguyên cho $w$ với giá trị $\nu(w)$, mâu thuẫn.

*Trường hợp 2: với mỗi đỉnh, có một cặp ghép nặng nhất không phủ nó.* Bây giờ đặt $w'_e = w_e - 1 \ge 0$ với *mọi* cạnh. Trong mọi cặp ghép có trọng số $w'(M)$ lớn nhất, hãy xét các cặp ghép có số cạnh lớn nhất, và gọi chúng là *tốt*. Một cặp ghép tốt $M$ thỏa, với mỗi cặp ghép $N$ có $\lvert N \rvert \le \lvert M \rvert$,
$$ w(N) = w'(N) + \lvert N \rvert \le w'(M) + \lvert M \rvert = w(M) . $$ {#eq:mpol-good}
Nó không hoàn hảo: nếu nó hoàn hảo thì trong @eq:mpol-good không có dấu bằng với mỗi $N$ không hoàn hảo, và mỗi cặp ghép nặng nhất sẽ là hoàn hảo, trái với giả thiết của Trường hợp 2.

Giả sử có một $M$ tốt để đúng một đỉnh tự do. Khi đó $n$ lẻ, không có cặp ghép nào có nhiều hơn $\lvert M \rvert = (n-1)/2$ cạnh, và @eq:mpol-good cho $\nu(w) = \nu(w') + (n-1)/2$. Lấy một nghiệm nguyên cho $w'$ và cộng 1 vào $z_V$. Một lần nữa ta có một nghiệm nguyên cho $w$ với giá trị $\nu(w)$.

Vậy mỗi cặp ghép tốt để ít nhất hai đỉnh tự do. Chọn một $M$ tốt và hai đỉnh tự do $u, v$ có khoảng cách nhỏ nhất có thể trong $G$. Khoảng cách này ít nhất là 2. Thật vậy, nếu có cạnh $uv$ thì ta có thể thêm nó vào $M$; trọng số $w'$ sẽ không giảm, và sẽ có thêm một cạnh. Gọi $t$ là một đỉnh bên trong của một đường đi ngắn nhất từ $u$ đến $v$. Khoảng cách từ nó đến $u$ và đến $v$ đều nhỏ hơn khoảng cách giữa hai đỉnh này, nên $M$ phủ $t$. Theo giả thiết, có một cặp ghép $N$ nặng nhất đối với $w$ không phủ $t$.

Gọi $P$ là thành phần chứa $t$ trong đồ thị có tập cạnh $M \mathbin{\triangle} N$. Nó là một đường đi bắt đầu tại $t$ bằng một cạnh của $M$, và các cạnh của nó nằm xen kẽ trong $M$ và trong $N$. Gọi $M_P$ và $N_P$ là tập các cạnh của $P$ trong $M$ và trong $N$. Nếu ta đổi hai tập này cho nhau trên $P$ trong cả hai cặp ghép, thì $N$ không thể nặng thêm đối với $w$, và $M$ không thể nặng thêm đối với $w'$: $w(M_P) \le w(N_P)$ và $w'(N_P) \le w'(M_P)$. Cộng hai bất đẳng thức. Vì $w = w' + 1$ trên mỗi cạnh, ta được $\lvert M_P \rvert \le \lvert N_P \rvert$. Nhưng $P$ bắt đầu bằng một cạnh của $M$, nên $\lvert M_P \rvert \ge \lvert N_P \rvert$. Do đó hai số này bằng nhau, và khi đó bất đẳng thức thứ nhất nói rằng $w'(M_P) \le w'(N_P)$, nên hai trọng số này cũng bằng nhau. Vậy cặp ghép $M' = M \mathbin{\triangle} P$ là tốt. Nó để $t$ tự do. Các đỉnh $u$ và $v$ tự do trong $M$, nên mỗi đỉnh chỉ có thể là một đầu mút của $P$. Đường đi này có một đầu mút khác $t$, nên $M'$ cũng để $u$ hoặc $v$ tự do. Cặp đỉnh này gần nhau hơn $u, v$, mâu thuẫn.
:::

Theo @thm:pldy-tdi, một hệ nguyên đối ngẫu hoàn toàn với vế phải nguyên chỉ có các góc nguyên. Vậy chứng minh này cho @thm:mpol-matching-polytope một lần nữa, không cần hai bản sao.

::: pitfall pit:mpol-which-system (Định lý nói về một dạng)
Một hệ khác của cùng đa diện lồi có thể không có tính chất này. Với các cặp ghép *hoàn hảo* và các lát cắt lẻ của @eq:mpol-system, các chi phí nguyên có thể buộc bài toán đối ngẫu có các số một nửa. Với các người chơi, ba cạnh của một tam giác đều chặt trong mỗi nghiệm đối ngẫu tối ưu, nên mỗi đỉnh có số $\frac12$. Ngoài ra, không phải nghiệm tối ưu nào của @eq:mpol-matching-dual cũng là nghiệm nguyên: với một cạnh duy nhất có trọng số 1, $y = (\frac12, \frac12)$ cũng tối ưu.
:::

## Công thức của Tutte và Berge

Cho mọi cạnh trọng số 1. Khi đó $\nu(w)$ là cỡ lớn nhất $\nu(G)$ của một cặp ghép. Một nghiệm nguyên trông như thế nào? Gọi $A$ là tập các đỉnh có $y_v \ge 1$, và $\mathcal{U}$ là họ các tập có $z_U \ge 1$. Mỗi cạnh không có đầu nào trong $A$ nằm bên trong một tập của $\mathcal{U}$. Giá trị cho ta
$$ \nu(G) \ge \lvert A \rvert + \sum_{U \in \mathcal{U}} \Bigl\lfloor \frac{\lvert U \rvert}{2} \Bigr\rfloor . $$ {#eq:mpol-berge-dual}
Bây giờ hễ trong họ có hai tập $X, Y$ có đỉnh chung, hãy thay chúng bằng hợp của chúng, và làm như vậy cho đến khi không làm được nữa. Hợp này có nhiều nhất $\lvert X \rvert + \lvert Y \rvert - 1$ đỉnh, và $\lfloor \frac{a + b - 1}{2} \rfloor \le \lfloor \frac a2 \rfloor + \lfloor \frac b2 \rfloor$ với mọi số nguyên $a, b$. Vậy tổng không tăng. Cuối cùng, các tập không có đỉnh chung, và mỗi thành phần $K$ của $G - A$ mà có cạnh thì nằm trọn trong một tập trong số đó. Vậy tổng ít nhất là $\sum_K \lfloor \lvert K \rvert / 2 \rfloor$ trên mọi thành phần của $G - A$. Gọi $\operatorname{odd}(G - A)$ là số thành phần có số đỉnh lẻ. Khi đó
$$ \nu(G) \ge \lvert A \rvert + \sum_K \Bigl\lfloor \frac{\lvert K \rvert}{2} \Bigr\rfloor = \frac{n + \lvert A \rvert - \operatorname{odd}(G - A)}{2} . $$
Mặt khác, một cặp ghép có nhiều nhất $\lvert A \rvert$ cạnh có một đầu trong $A$ và nhiều nhất $\lfloor \lvert K \rvert / 2 \rfloor$ cạnh trong $K$. Vậy vế phải cũng là một cận trên, với mỗi tập $A$. Đây là công thức Tutte-Berge (@thm:gmat-tutte-berge).

::: check chk:mpol-matching
1. Viết bất đẳng thức bông hoa của một tam giác có thêm một đỉnh thứ tư nối vào một đỉnh của nó. Lấy $U$ là tam giác.
2. Một chu trình có năm đỉnh có trọng số 1 trên mỗi cạnh. Tìm một nghiệm tối ưu nguyên của bài toán đối ngẫu.
3. Trong chứng minh với hai bản, lấy $A = B$. Tập $A \cup B'$ có phải là một tập lẻ không?
4. Hai tam giác có chung một đỉnh. Tìm một nghiệm đối ngẫu tối ưu nguyên cho các trọng số 1, và tập $A$.
:::
