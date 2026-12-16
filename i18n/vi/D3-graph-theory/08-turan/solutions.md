---
title: "Lời giải"
source: content/D3-graph-theory/08-turan/solutions.md
source_hash: "c23c0c8e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tur-mantel
1. $\operatorname{ex}(5, K_3) = \lfloor 25/4 \rfloor = 6$, và đồ thị cực trị duy nhất là $K_{2,3}$.
2. Ở bước $\deg v \le \alpha$: tập $N(v)$ là độc lập chỉ vì không cạnh nào bên trong nó khép một tam giác với $v$.
3. @prop:tur-triangle-count cho ít nhất $10 \cdot (40 - 36)/18 = 20/9 > 2$ tam giác, nên có ít nhất ba tam giác.
:::

::: answer chk:tur-turan
1. $t_3(7) = 21 - 3 - 2 \cdot 1 = 16$, từ các phần $3, 2, 2$. $t_4(7) = 21 - 3 \cdot 1 = 18$, từ các phần $2, 2, 2, 1$.
2. Bỏ một đỉnh của một phần lớn nhất của $T_r(n)$. Phần còn lại là $T_r(n - 1)$, và đỉnh đó có $n - \lceil n/r \rceil$ láng giềng.
3. Nếu $u$ kề $v$, thì $u$ thuộc $N(v)$ và không thể được nối với chính nó. Ngoài ra, một clique của đồ thị mới có thể chứa cả $u$ và $v$, và khi đó $v$ không thể thế chỗ $u$.
:::

::: answer chk:tur-more-proofs
1. Chặn là $\frac{1}{n+1} + \frac{n}{2}$, trong khi $\alpha(K_{1,n}) = n$. Chặn này kém khi các bậc chênh lệch nhau nhiều.
2. Với $n = rq$, mọi bậc đều bằng $n - q$, nên chặn là $\frac{n}{n - q + 1}$. Các phần là những tập độc lập lớn nhất, nên $\alpha = q$, và chặn nhiều nhất là $q$.
3. Đặt $\frac{1}{2}$ lên hai đầu mút của một cạnh. Vì $\omega(C_5) = 2$, @thm:tur-motzkin-straus nói rằng $\frac{1}{4}$ là giá trị lớn nhất.
:::

::: answer chk:tur-stability
1. Chứng minh dùng điều $C$ không có dây cung và chu trình đi qua $w$ không ngắn hơn $C$. Cả hai đều cần một chu trình lẻ ngắn nhất.
2. Đồ thị Petersen có chu vi 5, nên nó không có tam giác, và các chu trình 5 đỉnh của nó cho thấy nó không phải là đồ thị hai phía. Bậc nhỏ nhất của nó là $3 \le 2 \cdot 10/5 = 4$.
3. Lấy $C_5 = v_1 \dots v_5$ và một đỉnh $w$ nối với $v_1$ và $v_3$.
:::

::: answer chk:tur-bipartite
1. Nó cho $\operatorname{ex}(n, K_{1,t}) \le \frac{(t-1)n}{2}$. Một đồ thị không có $K_{1,t}$ có mọi bậc nhiều nhất $t - 1$, và một đồ thị $(t-1)$-chính quy đạt được cận này.
2. Các điểm là $100, 010, 001, 110, 101, 011, 111$. Các cạnh là tam giác $100, 010, 001$, các cạnh $100$-$011$, $010$-$101$, $001$-$110$, và các cạnh từ $111$ tới ba điểm tuyệt đối $110, 101, 011$: chín cạnh.
3. Hai vectơ khác không chỉ phụ thuộc tuyến tính khi vectơ này là bội của vectơ kia, và khi đó chúng đặt tên cho cùng một điểm.
:::

::: answer chk:tur-erdos-stone
1. $\chi(W_5) = 4$, vì chu trình 5 đỉnh cần ba màu và tâm cần màu thứ tư, nên $\pi(W_5) = \frac{2}{3}$. $Q_3$ là đồ thị hai phía, nên $\pi(Q_3) = 0$.
2. $\chi(K_{3,3,3}) = 3$, nên $\operatorname{ex}(n, K_{3,3,3}) = (\frac{1}{2} + o(1)) \frac{n^2}{2}$, và giới hạn là $\frac{1}{4}$.
3. $K_4$ bỏ đi một cạnh có một tam giác và $\chi = 3$.
:::

## Bài tập

::: solution exr:tur-small
Với $n = 1, \dots, 8$: $t_2(n) = 0, 1, 2, 4, 6, 9, 12, 16$; $t_3(n) = 0, 1, 3, 5, 8, 12, 16, 21$; $t_4(n) = 0, 1, 3, 6, 9, 13, 18, 24$.
:::

::: solution exr:tur-saturated
Vì $n \ge r$ và các kích thước phần chênh nhau nhiều nhất 1, mọi phần đều khác rỗng. Cho cạnh mới nối $u$ và $v$ trong cùng một phần. Lấy một đỉnh từ mỗi phần trong $r - 1$ phần còn lại. Cùng với $u$ và $v$, chúng tạo thành một $K_{r+1}$.
:::

::: solution exr:tur-path-caro-wei
Hai đầu mút có bậc 1 và $n - 2$ đỉnh còn lại có bậc 2, nên chặn là $1 + \frac{n-2}{3} = \frac{n+1}{3}$. Nhưng $\alpha(P_n) = \lceil n/2 \rceil$. Với $n = 8$, chặn là 3 và $\alpha = 4$.
:::

::: solution exr:tur-triangle-count
Cho cạnh mới là $uv$ nằm trong phía $A$. Một tam giác phải dùng $uv$, vì phần còn lại của đồ thị là hai phía. Đỉnh thứ ba của nó là một láng giềng chung của $u$ và $v$, và đó là $n/2$ đỉnh của phía kia. @prop:tur-triangle-count cho $(n^2 + 4)/(3n)$, khoảng $n/3$.
:::

::: solution exr:tur-path-p4
Cho $H$ là một đồ thị liên thông không có $P_4$. Nếu $H$ có một chu trình, chu trình đó là một tam giác, vì một chu trình dài hơn chứa $P_4$, và $H$ không có đỉnh nào khác, vì một đỉnh nối với tam giác cho một $P_4$. Nếu $H$ là một cây, hai cạnh bất kỳ có chung một đỉnh, nên $H$ là một hình sao. Vậy một thành phần có $k$ đỉnh có nhiều nhất $k$ cạnh, với đẳng thức chỉ khi đó là $K_3$. Vậy $\operatorname{ex}(n, P_4) = n$ nếu $3 \mid n$, chỉ đạt được bởi các tam giác rời nhau. Ngược lại, một thành phần nào đó là hình sao, và $\operatorname{ex}(n, P_4) = n - 1$, đạt được bởi các tam giác rời nhau và một hình sao.
:::

::: solution exr:tur-mantel-cs
Đẳng thức trong $e(G) \le n^2/4$ buộc đẳng thức trong @eq:tur-cs-degrees, nên mọi bậc đều bằng $2e(G)/n = n/2$. Nó cũng buộc $\deg u + \deg v = n$ với mỗi cạnh $uv$, nên $N(u)$ và $N(v)$ chia $V$ thành hai tập kích thước $n/2$. Cả hai tập đều độc lập. Một đỉnh $x \in N(u)$ không có láng giềng trong $N(u)$, nên $N(x) \subseteq N(v)$, và $|N(x)| = n/2$ cho $N(x) = N(v)$. Tương tự, mọi đỉnh của $N(v)$ kề với mọi đỉnh của $N(u)$.
:::

::: solution exr:tur-caro-wei-equality
Với một hợp các clique $K_{k_1}, \dots, K_{k_j}$, cả hai vế đều bằng $j$. Với chiều ngược lại, cho $v$ có bậc nhỏ nhất $d$, và cho $G' = G - N[v]$, trong đó $N[v] = N(v) \cup \{v\}$. Mỗi đỉnh của $N[v]$ có bậc ít nhất $d$, nên nó góp nhiều nhất $\frac{1}{d+1}$ vào chặn, và $d + 1$ đỉnh này góp nhiều nhất 1. Các bậc trong $G'$ không vượt quá các bậc trong $G$. Vậy theo quy nạp
$$ \alpha(G) \ge 1 + \alpha(G') \ge 1 + \sum_{x \in G'} \frac{1}{\deg_{G'} x + 1} \ge \sum_{x \in G} \frac{1}{\deg_G x + 1} . $$
Nếu đẳng thức xảy ra, thì mọi đỉnh của $N[v]$ có bậc $d$, và không cạnh nào nối $N(v)$ với $G'$. Vậy $N[v]$ là một thành phần trong đó mọi bậc đều bằng $|N[v]| - 1$, tức là một clique. Đẳng thức cũng xảy ra với $G'$, và quy nạp hoàn tất chứng minh.
:::

::: solution exr:tur-turan-unique
Cho $G$ không có $K_{r+1}$ và có $t_r(n)$ cạnh, với $n > r$, và lấy $A$ như trong chứng minh của @thm:tur-turan. Mọi bất đẳng thức ở đó đều là đẳng thức. Vậy mỗi đỉnh nằm ngoài $A$ không kề đúng một đỉnh của $A$, và $e(G - A) = t_r(n - r)$. Cho $A = \{a_1, \dots, a_r\}$, và cho $Q_i$ là tập các đỉnh bên ngoài không kề $a_i$. Hai đỉnh của $Q_i$ không kề nhau, nếu không chúng cùng $A \setminus \{a_i\}$ sẽ tạo thành một $K_{r+1}$. Vậy $G - A$ là một đồ thị con của đồ thị $r$-phần đầy đủ với các phần $Q_i$. Đồ thị đó có nhiều nhất $t_r(n - r)$ cạnh theo @prop:tur-edge-count, nên $G - A$ bằng nó, và các $Q_i$ có kích thước chênh nhau nhiều nhất 1. Vậy $G$ là đồ thị $r$-phần đầy đủ với các phần $Q_i \cup \{a_i\}$, và nó là $T_r(n)$.
:::

::: solution exr:tur-motzkin-straus
$f$ liên tục trên tập đóng và bị chặn $\Delta$, nên nó có giá trị lớn nhất. Lấy một điểm cực đại $x$ có ít thành phần khác không nhất. Giả sử $u$ và $v$ thuộc giá và không kề nhau. Cho $g(s) = f(x + s(e_u - e_v))$ với $-x_u \le s \le x_v$. Không số hạng nào của $f$ chứa $x_u x_v$, $x_u^2$ hay $x_v^2$, nên $g$ tuyến tính theo $s$. Một đầu mút của khoảng cho $g \ge f(x)$, nên nó là một điểm cực đại, và nó có ít hơn một thành phần khác không. Đây là một mâu thuẫn. Vậy giá $K$ là một clique, với $k \le \omega$ đỉnh. Khi đó $f(x) = \frac{1}{2}\big(1 - \sum_{v \in K} x_v^2\big)$, và Cauchy-Schwarz cho $\sum_{v \in K} x_v^2 \ge \frac{1}{k}$. Vậy $f(x) \le \frac{1}{2}(1 - \frac{1}{k}) \le \frac{1}{2}(1 - \frac{1}{\omega})$.
:::

::: solution exr:tur-odd-girth
Đi theo chứng minh của @thm:tur-andrasfai với một chu trình lẻ ngắn nhất $C$, có độ dài $\ell \ge 2k + 1 \ge 5$. Chu trình này không có dây cung, và mỗi đỉnh nằm ngoài $C$ có nhiều nhất hai láng giềng trên $C$, theo cùng lập luận. Vậy $\sum_{v \in C} \deg v \le 2n$. Nhưng tổng này lớn hơn $\ell \cdot \frac{2n}{2k+1} \ge 2n$. Trong đồ thị thổi phồng của $C_{2k+1}$ với các phần kích thước $t$, chu trình lẻ ngắn nhất có độ dài $2k + 1$, và mọi bậc đều bằng $2t = \frac{2n}{2k+1}$.
:::

::: solution exr:tur-polarity
Các $z$ với $x \cdot z = 0$ tạo thành một không gian con số chiều 2, với $p^2 - 1$ vectơ khác không, nên chúng tạo thành $p + 1$ điểm. Các láng giềng của $x$ là những điểm này trừ chính $x$. Vậy $\deg x = p$ nếu $x$ là điểm tuyệt đối, và bằng $p + 1$ trong trường hợp còn lại. Phương trình $x_1^2 + x_2^2 + x_3^2 = 0$ có $p^2 - 1$ nghiệm khác không, chúng tạo thành $p + 1$ điểm. Vậy có $p + 1$ điểm tuyệt đối, và
$$ 2 e(\operatorname{ER}_p) = (p + 1)\, p + p^2 (p + 1) = p (p + 1)^2 . $$
:::

::: solution exr:tur-reiman
Tổng $\sum_v \binom{\deg v}{2}$ đếm các cặp $\{a, b\}$ có một láng giềng chung $v$, mỗi lần cho một $v$ như vậy. Khi không có $C_4$, một cặp có nhiều nhất một láng giềng chung, nên tổng nhiều nhất là $\binom{n}{2}$. Theo @eq:tur-cs-degrees, $\sum_v (\deg v)^2 \ge 4m^2/n$, nên $4m^2/n - 2m \le n(n-1)$. Bất đẳng thức bậc hai theo $m$ này cho $m \le \frac{n}{4}(1 + \sqrt{4n - 3})$. Với $n = p^2 + p + 1$ ta có $4n - 3 = (2p + 1)^2$, nên cận là $\frac{1}{2}(p+1)(p^2 + p + 1)$. Đồ thị $\operatorname{ER}_p$ chỉ thiếu $\frac{p+1}{2}$ so với cận này.
:::

::: solution exr:tur-erdos-stone-paper
Bài báo tìm được các phần có kích thước tăng như một hàm logarit lặp của $n$. Phép quy nạp theo $r$ của nó lấy một đồ thị $r$-phần đầy đủ lớn và tìm nhiều đỉnh được nối với những mảnh lớn của mọi phần của nó. Các công trình sau này nâng kích thước lên bậc $\log n$.
:::

::: solution exr:tur-andrasfai-paper
Định lý chính là định lý trong @rem:tur-andrasfai-general. Các đồ thị chặt nối một đồ thị thổi phồng của $C_5$ với các phần kích thước $a$ với một đồ thị Turán có $r - 2$ phần kích thước $3a$.
:::

::: solution exr:tur-motzkin-straus-paper
Bài báo suy ra định lý Turán như trong @sec:tur-more-proofs. Giá trị lớn nhất cũng có thể đạt tại những điểm có giá không phải là clique. Với đường đi $a b c$, mọi điểm $(s, \frac{1}{2}, \frac{1}{2} - s)$ đều cho $f = \frac{1}{4}$.
:::

::: solution exr:tur-kst-paper
Một đồ thị $G$ trên $n$ đỉnh không có $K_{s,t}$ có ma trận kề không có khối $s \times t$ nào toàn số 1. Một khối như vậy sẽ có tập hàng và tập cột rời nhau, vì đường chéo bằng 0, nên nó sẽ cho một $K_{s,t}$. Ma trận có $2e(G)$ số 1, và cận của bài báo, được chứng minh bằng phép đếm của @thm:tur-kst trên các cột, cho định lý.
:::
