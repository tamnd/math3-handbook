---
title: Lời giải
source: content/D3-graph-theory/05-vertex-coloring/solutions.md
source_hash: "fb851ecd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vcol-degeneracy
1. $K_n$ là $(n - 1)$-chính quy, nên độ suy biến của nó là $n - 1$ và $\operatorname{col}(K_n) = n$. Bánh xe $W_n$ có $\delta = 3$, và mọi đồ thị con cảm sinh có một đỉnh của vành với bậc nhiều nhất 3, nên độ suy biến của nó là 3 và $\operatorname{col} = 4$. Đồ thị Petersen là 3-chính quy: độ suy biến 3 và $\operatorname{col} = 4$, trong khi $\chi = 3$.
2. Trong một thứ tự nhỏ nhất sau cùng, mỗi đỉnh có nhiều nhất $d$ đỉnh kề đứng trước, và mỗi cạnh được đếm một lần, ở đầu mút đứng sau của nó.
3. Ba: điểm $3.5$ nằm trong ba khoảng, không điểm nào nằm trong bốn khoảng, và @prop:vcol-interval áp dụng được.
:::

::: answer chk:vcol-brooks
1. Chỉ hai đỉnh $y$ và $z$ không kề nhau mới dùng chung được một màu, và điều này tiết kiệm một màu tại $x$. Mỗi đỉnh khác $x$ cần một đỉnh kề đứng sau, trên một đường đi tới $x$ tránh $y$ và $z$.
2. Với các phía $\{a_1, a_2, a_3\}$ và $\{b_1, b_2, b_3\}$, lấy $x = a_1$, $y = b_1$, $z = b_2$. Thứ tự $b_1, b_2, a_2, a_3, b_3, a_1$ nhận các màu $1, 1, 2, 2, 1, 2$.
3. Các chu trình lẻ bị loại trừ trong trường hợp $\Delta \le 2$. Các đồ thị đầy đủ bị loại trừ trong bổ đề, bổ đề này cần một đỉnh có hai đỉnh kề không kề nhau.
:::

::: answer chk:vcol-mycielski
1. Đồ thị $M(K_2)$ có các cạnh $v_1 v_2$, $u_1 v_2$, $u_2 v_1$, $u_1 w$ và $u_2 w$. Chúng tạo thành chu trình $v_1 v_2 u_1 w u_2 v_1$.
2. Đồ thị $M(K_1)$ có các đỉnh $v_1$, $u_1$ và $w$ và một cạnh duy nhất $u_1 w$. Số clique của nó là 2, trong khi $\omega(K_1) = 1$. Chứng minh khẳng định về clique chặn một clique đi qua $w$ bởi $2 \le \omega(G)$, và điều này cần $G$ có một cạnh.
3. Đồ thị $M(C_5)$ có 11 đỉnh và 20 cạnh, nên $M(M(C_5))$ có $2 \cdot 11 + 1 = 23$ đỉnh và $3 \cdot 20 + 11 = 71$ cạnh.
:::

::: answer chk:vcol-erdos-girth
1. Trong cận $\mathbb{P}(X \ge n/2) \le 2g \, n^{\theta g - 1}$. Nó chỉ dần tới 0 nếu $\theta g < 1$.
2. Một tập độc lập của $G - F$, với một tập cạnh $F$, không nhất thiết độc lập trong $G$. Vậy xóa cạnh có thể làm $\alpha$ lớn, và cận của $\chi$ bị mất. Xóa đỉnh giữ cho mọi tập độc lập của $G'$ đều độc lập trong $G$.
3. Chứng minh cần một đồ thị tránh được cả hai biến cố xấu. Xác suất để một trong hai biến cố xảy ra nhiều nhất là tổng của hai xác suất, nên tổng này phải nhỏ hơn 1.
:::

::: answer chk:vcol-critical
1. Đồ thị cần ba màu vì có $C_5$, và ba màu là đủ: đỉnh mới tránh hai màu của các đỉnh kề của nó. Đồ thị con thực sự $C_5$ của nó cũng có $\chi = 3$, nên đồ thị không phải là 3-tới hạn.
2. Không có đồ thị nào. Các đồ thị 3-tới hạn là các chu trình lẻ, mà chúng là 2-chính quy.
3. Nó là phép nối Hajós của hai bản sao của $K_4$, nên $\chi \ge 4$ theo @prop:vcol-hajos-join. Nó có $\Delta = 4$ và không đầy đủ, nên $\chi \le 4$ theo định lý Brooks.
:::

::: answer chk:vcol-chromatic-polynomial
1. $P(K_{1,3}, k) = k (k - 1)^3$, như với mọi cây. Trong $K_4 - e$, hai đỉnh bậc 3 nhận $k (k - 1)$ cách tô và mỗi đỉnh còn lại nhận $k - 2$ cách, nên $P = k (k - 1)(k - 2)^2$.
2. Không. Nó có $n = 4$, $m = 3$ và $c_1 = 0$, nên theo @exr:vcol-components đồ thị có ít nhất hai thành phần liên thông. Khi đó nó là một tam giác và một đỉnh, với đa thức $k^4 - 3k^3 + 2k^2$.
3. $P(C_4, -1) = 14$: tất cả 16 phép định hướng trừ hai chu trình có hướng.
:::

::: answer chk:vcol-perfect
1. Vành của $W_5$ là một $C_5$ cảm sinh, nên $W_5$ không hoàn hảo. $W_6$ là hoàn hảo: một đồ thị con cảm sinh không chứa tâm là đồ thị hai phía, và một đồ thị con cảm sinh chứa tâm là tâm được nối với một đồ thị hai phía $H'$, với $\chi = \omega(H') + 1 = \omega$.
2. Các lá, vì hai đỉnh kề của một đỉnh không bao giờ kề nhau. Đảo ngược của một thứ tự tìm kiếm theo chiều rộng là một thứ tự khử hoàn hảo.
3. Nếu $uv$ và $vw$ là các cạnh và $v$ là đỉnh đơn hình, thì $uw$ là một cạnh. Vậy không có hai đỉnh nào của một thành phần liên thông ở khoảng cách 2, và mỗi thành phần liên thông là đầy đủ.
:::

## Bài tập

::: solution exr:vcol-degeneracy-small
Khối bát diện là 4-chính quy: độ suy biến 4, $\operatorname{col} = 5$, và $\chi = 3$ với các cặp đối diện làm lớp màu. Trong một đồ thị con của lưới, đỉnh trên cùng của cột ngoài cùng bên trái có nhiều nhất hai đỉnh kề, và lưới có một chu trình độ dài 4: độ suy biến 2, $\operatorname{col} = 3$, $\chi = 2$. Theo @ex:vcol-degeneracy-values, $K_{3,5}$ có độ suy biến 3, $\operatorname{col} = 4$ và $\chi = 2$.
:::

::: solution exr:vcol-mycielski-path
Đồ thị $M(P_3)$ có $2 \cdot 3 + 1 = 7$ đỉnh và $3 \cdot 2 + 3 = 9$ cạnh: $v_1 v_2$, $v_2 v_3$, $u_1 v_2$, $u_2 v_1$, $u_2 v_3$, $u_3 v_2$ và $u_1 w$, $u_2 w$, $u_3 w$. Theo @thm:vcol-mycielski, $\chi = 3$ và $\omega = 2$. Chu trình $w u_1 v_2 v_1 u_2 w$ có độ dài 5.
:::

::: solution exr:vcol-poly-small
Trong $K_4 - e$, cho $f$ nối hai đỉnh bậc 3. Khi đó $(K_4 - e) - f = C_4$ và $(K_4 - e)/f$ là một đường đi có 3 đỉnh, nên
$$ P(K_4 - e, k) = k (k - 1)(k^2 - 3k + 3) - k (k - 1)^2 = k (k - 1)(k - 2)^2 . $$
Trong đồ thị nơ, cho $f$ là một cạnh không đi qua đỉnh chung. Khi đó $P = k (k - 1)^3 (k - 2) - k (k - 1)^2 (k - 2) = k (k - 1)^2 (k - 2)^2$.
:::

::: solution exr:vcol-petersen-girth
1. Ba cặp đôi một rời nhau cần 6 phần tử. Trong một chu trình độ dài 4 $A B C D$, các cặp $B \ne D$ đều tránh $A \cup C$, tập này có ít nhất 3 phần tử, nên chúng nằm trong một tập có 2 phần tử, một mâu thuẫn. Chu trình $\{1,2\}, \{3,4\}, \{5,1\}, \{2,3\}, \{4,5\}$ có độ dài 5.
2. Một đỉnh, 3 đỉnh kề của nó và 6 đỉnh kề tiếp theo của chúng đôi một khác nhau, vì một sự trùng nhau sẽ khép một chu trình độ dài nhiều nhất 4.
:::

::: solution exr:vcol-edges-bound
Cho $d = \max_H \delta(H)$, và cho $H$ đạt giá trị đó. Khi đó $H$ có ít nhất $d + 1$ đỉnh bậc ít nhất $d$, nên $m \ge d (d + 1)/2$. Với $x = d + 1 \ge \chi(G)$, điều này đọc là $x (x - 1)/2 \le m$, và nó cho $x \le \frac{1}{2} + \sqrt{2m + \frac{1}{4}}$. Với $K_n$ vế phải là $\frac{1}{2} + (n - \frac{1}{2}) = n = \chi$. Dấu bằng cần $\chi = d + 1$ và $m = d(d + 1)/2$, nên $G$ là $K_{d+1}$ cùng với các đỉnh cô lập.
:::

::: solution exr:vcol-critical-connected
1. Sắc số của một hợp rời là giá trị lớn nhất trên các phần của nó, nên một phần sẽ là một đồ thị con thực sự với $\chi = k$.
2. Cả hai đều là đồ thị con thực sự, nên $\chi \le k - 1$. Một màu mới cho $v$, hoặc cho một đầu mút của $e$, mở rộng một cách tô màu lên $G$, nên $\chi \ge k - 1$.
3. Đồ thị liên thông, và nó không phải là chu trình lẻ, vì bậc của nó là $k - 1 \ge 3$. Nếu nó không đầy đủ, định lý Brooks sẽ cho $\chi \le k - 1$. Vậy nó là $K_k$.
:::

::: solution exr:vcol-wheel-polynomial
Tâm nhận một trong $k$ màu. Vành phải tránh màu đó và là một chu trình được tô bằng $k - 1$ màu, nên theo @eq:vcol-cycle-polynomial nó có $(k - 2)^n + (-1)^n (k - 2)$ cách tô. Tại $k = 3$, giá trị là $3 (1 + (-1)^n)$. Vậy $\chi(W_n) = 3$ với $n$ chẵn và $\chi(W_n) = 4$ với $n$ lẻ. Chẳng hạn, $P(W_5, 4) = 120$ và $P(W_6, 3) = 6$.
:::

::: solution exr:vcol-components
1. Các phần được tô màu độc lập với nhau.
2. Với một cây, $c_1 = (-1)^{n-1}$. Nếu không, lấy $e$ trên một chu trình. Khi đó $G - e$ và $G/e$ liên thông, với $n$ và $n - 1$ đỉnh, và $(-1)^{n-1} c_1(G) = (-1)^{n-1} c_1(G - e) + (-1)^{n-2} c_1(G/e) > 0$ theo giả thiết quy nạp.
3. Số hạng bậc thấp nhất của một tích là tích của các số hạng bậc thấp nhất, và mỗi thành phần liên thông góp $c_1 k$.
:::

::: solution exr:vcol-critical-small
1. Chương trình báo $\chi = 4$ với cả hai đồ thị, và $\chi = 3$ sau mỗi lần bỏ một cạnh. $W_5$ có 10 cạnh và con thoi có 11 cạnh.
2. Không đồ thị nào có đỉnh cô lập. Một đồ thị con thực sự chứa mọi cạnh thì chứa mọi đỉnh, nên nó là toàn bộ đồ thị. Mọi đồ thị con thực sự khác nằm trong $G - e$ với một cạnh $e$ nào đó, và $\chi(G - e) = 3$.
3. Theo @exr:vcol-wheel-polynomial, một bánh xe có vành chẵn có $\chi = 3$.
:::

::: solution exr:vcol-zykov
Một đỉnh mới có các đỉnh kề nằm trong các đồ thị $H_i$ khác nhau, nên chúng đôi một không kề nhau. Cùng với việc các $H_i$ không có tam giác, điều này cho thấy $G$ không có tam giác. Tô $H_i$ bằng $1, \dots, i$ và tô các đỉnh mới bằng $k + 1$.

Giả sử $c$ tô $G$ bằng $k$ màu. Đồ thị $H_i$ dùng ít nhất $i$ màu, nên khi đã có $x_1, \dots, x_{i-1}$ với các màu khác nhau, có một $x_i \in H_i$ có một màu mà chúng không có. Khi đó $x_1, \dots, x_k$ dùng cả $k$ màu, và đỉnh kề mới chung của chúng không còn màu nào.
:::

::: solution exr:vcol-hajos-critical
Theo @prop:vcol-hajos-join, $\chi(G) \ge k$. Một cách tô $G_i - x_i y_i$ bằng $k - 1$ màu cho $x_i$ và $y_i$ cùng một màu. Cho các màu khớp nhau tại $x$ và cho $y_2$ một màu mới: vậy $\chi(G) = k$.

Cho $f$ là một cạnh. Nếu $f = y_1 y_2$, hai cách tô bằng $k - 1$ màu ghép được với nhau. Nếu $f$ đến từ $G_1$, tô $G_1 - f$ bằng $k - 1$ màu sao cho $x$ và $y_1$ khác màu, và tô $G_2 - x_2 y_2$ sao cho $x$ và $y_2$ cùng màu. Vậy $\chi(G - f) \le k - 1$. Không đỉnh nào của $G$ cô lập, vì $\delta(G_i) \ge 2$, nên chỉ cần xét các cạnh như trong @exr:vcol-critical-small.
:::

::: solution exr:vcol-chordal-polynomial
1. Lần lượt tô $v_n, \dots, v_1$. Các đỉnh kề đã được tô của $v_i$ là $d_i$ đỉnh kề đứng sau của nó, chúng tạo thành một clique và vì thế có $d_i$ màu khác nhau. Vậy $v_i$ có $k - d_i$ lựa chọn.
2. Các giá trị $d_i$ là $0, 1, 1, 2, 2, 2, 2, 3$, nên $P(G, k) = k (k - 1)^2 (k - 2)^4 (k - 3)$, như chương trình xác nhận.
3. $P(C_4, k) = k (k - 1)(k^2 - 3k + 3)$ có nghiệm không thực.
:::

::: solution exr:vcol-interval-chordal
1. Nếu $J = [a', b']$ giao $I = [a, b]$ và $b \le b'$, thì $J$ chứa $b$. Vậy các đỉnh kề của $I$ tạo thành một clique. Các đồ thị con cảm sinh của đồ thị khoảng là đồ thị khoảng, nên điều này cho một thứ tự khử hoàn hảo.
2. Một cây là đồ thị dây cung. Cho $c$ là tâm, $m_1, m_2, m_3$ là các đỉnh ở giữa và $\ell_2$ là lá tại $m_2$. Các khoảng của các $m_i$ rời nhau; cho $m_2$ nằm giữa hai khoảng kia. Khoảng của $c$ giao các khoảng của $m_1$ và $m_3$, nên nó chứa khoảng của $m_2$. Khi đó $\ell_2$ giao $c$, điều này sai.
:::

::: solution exr:vcol-brooks-paper
Cho $H$ là một thành phần liên thông của $G$. Nếu $\Delta(H) < \Delta$, thuật toán tham lam tô $H$ bằng nhiều nhất $\Delta$ màu. Nếu $\Delta(H) = \Delta \ge 3$, thì $H$ không phải là chu trình lẻ, và nó không đầy đủ, vì một đồ thị đầy đủ có bậc $\Delta$ là $K_{\Delta+1}$. Theo @thm:vcol-brooks, $\chi(H) \le \Delta$. Các thành phần liên thông có thể dùng chung các màu. Với $\Delta = 2$, chu trình $C_5$ không chứa $K_3$ và có $\chi = 3$.
:::

::: solution exr:vcol-lovasz-paper
1. Mỗi đỉnh $v \ne x$ của $G - y - z$ có đỉnh cha của nó là một đỉnh kề đứng sau, nên nhiều nhất $\Delta - 1$ đỉnh kề được tô trước nó. Gốc $x$ đứng cuối cùng, và $y, z$ dùng chung một màu.
2. Tìm kiếm từ một đỉnh $r$ bất kỳ. Một đỉnh $z$ ở khoảng cách 2, qua $x$, cho $y = r$. Nếu không, $r$ kề với mọi đỉnh, và một đỉnh $y$ có bậc nhỏ hơn $n - 1$ có một đỉnh không kề $z$; lấy $x = r$. Một phép tìm kiếm thứ hai dựng $T$.
:::

::: solution exr:vcol-mycielski-critical
Theo @thm:vcol-mycielski, $\chi(M(G)) = k + 1$. Vì $M(G)$ không có đỉnh cô lập, chỉ cần tô $M(G) - f$ bằng $k$ màu với mỗi cạnh $f$. Trong mỗi trường hợp dưới đây, $c$ tô một đồ thị con của $G$ bằng $1, \dots, k - 1$.

*Cạnh $u_i w$.* Cho $c$ tô $G - v_i$. Cho $v_j$ và $u_j$ màu $c(v_j)$ với $j \ne i$, và cho $v_i$, $u_i$ và $w$ màu $k$. Ba đỉnh này đôi một không kề nhau trong $M(G) - f$.

*Cạnh $v_i v_j$.* Cho $c$ tô $G - f$, sao cho $c(v_i) = c(v_j) = a$. Cho $v_l$ màu $c(v_l)$. Cho $u_l$ màu $k$ nếu $c(v_l) = a$, và màu $c(v_l)$ trong trường hợp còn lại, và cho $w$ màu $a$.

*Cạnh $u_i v_j$.* Cho $c$ tô $G - v_i v_j$. Cho $v_i$ màu $k$, các $v_l$ khác màu $c(v_l)$, mỗi $u_l$ màu $c(v_l)$, và $w$ màu $k$. Một cạnh $u_l v_m$ của $M(G) - f$ có $m = i$, hoặc đến từ một cạnh $v_l v_m$ của $G - v_i v_j$.

Chương trình xác nhận rằng đồ thị Grötzsch có $\chi = 3$ sau khi bỏ một cạnh bất kỳ trong 20 cạnh của nó.
:::

::: solution exr:vcol-erdos-independence
Cố định $\theta < 1/3$ với $1 - \theta < 2/3 + \varepsilon$. Áp dụng chứng minh với $g = 3$ và $n = 2N$. Với $N$ lớn, nó cho một đồ thị không có tam giác $G'$ với nhiều hơn $N$ đỉnh và
$$ \alpha(G') < a \le 3 (2N)^{1 - \theta} \ln (2N) + 1 . $$
Lấy $N$ đỉnh của nó. Đồ thị con cảm sinh không có tam giác, và số độc lập của nó nhiều nhất là $\alpha(G')$. Vì $1 - \theta < 2/3 + \varepsilon$, cận này nhỏ hơn $N^{2/3 + \varepsilon}$ với $N$ lớn.
:::

::: solution exr:vcol-dirac-small
Nếu $\chi(G) = n - 1$, thì $\overline{G}$ có một cạnh. Hai cạnh rời nhau $ab, cd$ của $\overline{G}$ sẽ cho các lớp màu $\{a, b\}$ và $\{c, d\}$, và một tam giác sẽ cho một lớp cỡ 3. Trong cả hai trường hợp $\chi \le n - 2$. Vậy các cạnh của $\overline{G}$ đôi một có điểm chung và không tạo thành tam giác: chúng tạo thành một hình sao với tâm $x$.

Cho $G$ là $k$-tới hạn với $k + 1$ đỉnh. Khi đó $\overline{G} - x$ không có cạnh, nên $G - x = K_k$ là một đồ thị con thực sự với $\chi = k$, một mâu thuẫn. Bánh xe $W_5$ là 4-tới hạn với 6 đỉnh.
:::
