---
title: "Phương pháp Perron"
source: content/N9-partial-differential-equations/04-green-poisson/06-pgn-perron.md
source_hash: "d579b83b"
translator: agent
reviewed_by: ""
---

## Hàm điều hòa dưới lớn nhất

Cho $U$ là một tập mở bị chặn, và cho $g$ liên tục trên $\partial U$. Gọi $m$ và $M$ là giá trị nhỏ nhất và giá trị lớn nhất của $g$. Xét họ
$$ S_g = \{ v \text{ liên tục trên } \bar U , \text{ điều hòa dưới trên } U , \ v \le g \text{ trên } \partial U \} . $$ {#eq:pgn-family}
Họ này khác rỗng, vì hằng số $m$ thuộc về nó. Nếu bài toán Dirichlet với dữ kiện $g$ có một nghiệm $h$ thì $v \le h$ với mỗi $v \in S_g$, theo phép so sánh trong @prop:plp-subharmonic-rules. Hơn nữa $h$ thuộc $S_g$. Vậy $h$ là phần tử lớn nhất của $S_g$.

::: definition def:pgn-perron (Nghiệm Perron)
Nghiệm Perron ứng với dữ kiện $g$ là hàm
$$ u_g(x) = \sup \{ v(x) : v \in S_g \} , \qquad x \in U . $$ {#eq:pgn-perron}
Việc dựng một hàm điều hòa dưới dạng một cận trên đúng như vậy là **phương pháp Perron**.
:::

::: lean def:pgn-perron
:::

Theo phép so sánh với hằng số $M$, mỗi $v \in S_g$ thỏa mãn $v \le M$. Vậy cận trên đúng là hữu hạn, và $m \le u_g \le M$.

Ba tính chất của họ này làm cho chứng minh chạy được. Nếu $v_1, v_2 \in S_g$ thì $\max(v_1, v_2) \in S_g$. Nếu $v \in S_g$ và $\bar B \subset U$ là một hình cầu đóng thì nâng điều hòa $V$ của $v$ trên $B$ thuộc $S_g$ và $v \le V$. Nâng điều hòa tồn tại theo @thm:pgn-dirichlet-ball, và nó không làm thay đổi $v$ trên $\partial U$. Cuối cùng, một dãy tăng các hàm điều hòa có một cận trên thì có giới hạn điều hòa (@cor:plp-harnack-principle).

::: theorem thm:pgn-perron (Nghiệm Perron là điều hòa) {lean="none: needs the Harnack principle and the harmonic lift on balls of R^n, which Mathlib does not have"}
Cho $U$ là một tập mở bị chặn và cho $g$ liên tục trên $\partial U$. Khi đó $u_g$ điều hòa trên $U$. Nếu bài toán Dirichlet cho $U$ và $g$ có một nghiệm thì $u_g$ chính là nghiệm này trên $U$.
:::

::: proof
Khẳng định cuối đã được chứng minh ở trên, vì $h \in S_g$ và $v \le h$ với mọi $v \in S_g$. Viết $u = u_g$. Cho $B$ là một hình cầu với $\bar B \subset U$ và cho $x_0 \in B$. Chỉ cần chứng minh rằng $u$ điều hòa trên $B$. Ta dựng một hàm điều hòa $V$ trên $B$ trùng với $u$ tại $x_0$, rồi chứng minh rằng $V = u$ trên toàn bộ $B$.

*Bước 1.* Chọn $w_k \in S_g$ với $w_k(x_0) \to u(x_0)$, và đặt $v_k = \max(m, w_1, \dots, w_k)$. Khi đó $v_k \in S_g$, $v_1 \le v_2 \le \dots$, và $v_k(x_0) \to u(x_0)$. Gọi $V_k$ là nâng điều hòa của $v_k$ trên $B$. Theo @prop:plp-lift, $V_k \in S_g$, $v_k \le V_k$ và $V_1 \le V_2 \le \dots$. Vậy $v_k(x_0) \le V_k(x_0) \le u(x_0)$, và $V_k(x_0) \to u(x_0)$. Trên $B$, các hàm $V_k$ điều hòa, tăng và không vượt quá $M$. Theo nguyên lý Harnack, chúng hội tụ trên $B$ tới một hàm điều hòa $V$. Ta có $V \le u$ trên $B$ và $V(x_0) = u(x_0)$.

*Bước 2.* Giả sử $V(x_1) < u(x_1)$ với một $x_1 \in B$ nào đó. Theo định nghĩa của $u$, có $w \in S_g$ với $V(x_1) < w(x_1)$. Đặt $w_k' = \max(V_k, w) \in S_g$, và gọi $W_k$ là nâng điều hòa của nó trên $B$. Các hàm $w_k'$ tăng, nên các hàm $W_k$ cũng tăng. Như ở bước 1, chúng hội tụ trên $B$ tới một hàm điều hòa $W \le u$. Vì $V_k \le w_k' \le W_k$, ta được $V \le W$ trên $B$.

*Bước 3.* Tại $x_0$ ta có $u(x_0) = V(x_0) \le W(x_0) \le u(x_0)$. Vậy hàm điều hòa $W - V \ge 0$ đạt giá trị nhỏ nhất $0$ tại điểm $x_0$ của $B$. Một hình cầu là liên thông, và theo nguyên lý cực đại mạnh thì $W = V$ trên $B$. Nhưng $W(x_1) \ge w(x_1) > V(x_1)$. Mâu thuẫn này cho thấy $V = u$ trên $B$.
:::

::: example ex:pgn-perron-disc (Các hàm dâng lên tới nghiệm)
Cho $U$ là hình tròn đơn vị và $g(y) = y_1^2$ trên đường tròn. Nghiệm là $u = \frac12 (1 + x_1^2 - x_2^2)$. Hàm $v = x_1^2$ thuộc $S_g$, với $v = g$ trên đường tròn. Nâng điều hòa của nó trên hình tròn bán kính $\rho < 1$ quanh $0$ bằng $\frac12 (\rho^2 + x_1^2 - x_2^2)$ ở đó. Khi $\rho \to 1$, các nâng điều hòa dâng lên tới $u$ (@fig:pgn-perron). Những phần tử nhỏ hơn của $S_g$ là hằng số $0$ và $2|x_1| s - s^2$ với $0 < s < 1$, vì $(|y_1| - s)^2 \ge 0$.
:::

::: figure fig:pgn-perron {fig=n9-pgn-perron width=0.75}
Các phần tử của $S_g$ với hình tròn đơn vị và $g = y_1^2$, trên đường thẳng $x_2 = 0$. Đó là hàm $\max(0, |x_1| - \frac14)$, hàm $x_1^2$, và các nâng điều hòa của $x_1^2$ trên các hình tròn bán kính $0.5$ và $0.8$. Đường cong đậm là nghiệm $\frac12(1 + x_1^2)$.
:::

## Những giá trị biên nào được đạt

Các giới hạn của $u_g$ tại biên có thể sai, như mục sau cho thấy.

::: definition def:pgn-regular (Điểm biên chính quy)
Cho $U$ là một tập mở bị chặn. Một điểm $x_0 \in \partial U$ là một **điểm biên chính quy** nếu $u_g(x) \to g(x_0)$ khi $x \to x_0$, $x \in U$, với mọi $g$ liên tục trên $\partial U$.
:::

::: lean def:pgn-regular
:::

Có một phép thử tính chính quy chỉ dùng một hàm so sánh. Một *hàm chắn* tại $x_0$ là một hàm $\beta$ liên tục trên $\bar U$ và điều hòa trên trên $U$, với $\beta(x_0) = 0$ và $\beta > 0$ trên $\bar U \setminus \{x_0\}$.

::: lemma lem:pgn-barrier (Hàm chắn) {lean="none: needs the Perron method and the maximum principle for subharmonic functions on R^n, which Mathlib does not have"}
Cho $U$ là một tập mở bị chặn và $x_0 \in \partial U$.

1. Nếu có một hàm chắn tại $x_0$ thì $x_0$ chính quy.
2. Chỉ cần có một hàm chắn gần $x_0$: một số $\rho > 0$ và một hàm $\beta$ liên tục trên $\bar U \cap \bar B(x_0, \rho)$, điều hòa trên trên $U \cap B(x_0, \rho)$, bằng $0$ tại $x_0$ và dương ở những chỗ khác.
:::

::: proof
*Phần 1.* Cho $\varepsilon > 0$. Chọn $\delta > 0$ với $|g(y) - g(x_0)| \le \varepsilon$ khi $y \in \partial U$, $|y - x_0| < \delta$. Trên tập compact $\bar U \setminus B(x_0, \delta)$, hàm chắn có một giá trị nhỏ nhất dương. Vậy có $c > 0$ với $c\beta \ge 2 \max |g|$ ở đó. Khi đó với mọi $y \in \partial U$
$$ g(x_0) - \varepsilon - c\beta(y) \le g(y) \le g(x_0) + \varepsilon + c\beta(y) . $$ {#eq:pgn-barrier-bounds}
Vế trái, xem như một hàm trên $\bar U$, liên tục và điều hòa dưới. Vậy nó thuộc $S_g$, và nó không vượt quá $u_g$. Với mỗi $v \in S_g$, hàm $v - c\beta$ điều hòa dưới, và theo bất đẳng thức bên phải, nó không vượt quá $g(x_0) + \varepsilon$ trên $\partial U$. Theo phép so sánh, nó không vượt quá $g(x_0) + \varepsilon$ trên $U$. Lấy cận trên đúng theo $v$. Tóm lại $|u_g(x) - g(x_0)| \le \varepsilon + c\beta(x)$ trên $U$. Khi $x \to x_0$ thì $\beta(x) \to 0$, và vế trái không vượt quá $2\varepsilon$ ở gần $x_0$.

*Phần 2.* Gọi $E$ là tập các điểm của $\bar U$ với $\frac{\rho}{2} \le |x - x_0| \le \rho$. Tập này compact. Gọi $s > 0$ là giá trị nhỏ nhất của $\beta$ trên $E$, hoặc $s = 1$ nếu $E$ rỗng. Đặt $\beta' = \min(\beta, s)$ khi $|x - x_0| \le \frac\rho2$ và $\beta' = s$ tại các $x \in \bar U$ còn lại. Trên $E$ ta có $\min(\beta, s) = s$, nên $\beta'$ liên tục. Mỗi điểm của $U$ có một lân cận trên đó $\beta'$ bằng $\min(\beta, s)$ hoặc bằng hằng số $s$. Cả hai đều điều hòa trên, theo phần 1 của @prop:plp-subharmonic-rules áp dụng cho $-\beta$ và $-s$. Vậy $\beta'$ là một hàm chắn.
:::

Tập $U$ có một hình cầu ngoài tại $x_0 \in \partial U$ nếu có một hình cầu mở $B(a, R)$ với $B(a, R) \cap U = \emptyset$ và $|x_0 - a| = R$ (@fig:pgn-exterior-ball).

::: figure fig:pgn-exterior-ball {fig=n9-pgn-exterior-ball width=0.95}
(a) Một miền có một hình cầu ngoài tại $x_0$. Hình cầu nhỏ hơn chỉ gặp bao đóng của miền tại $x_0$. (b) Hàm chắn $\beta(x) = \frac{1}{R} - \frac{1}{|x - a|}$ trong $\mathbb{R}^3$ trên đường thẳng từ $a$ qua $x_0$, với $R = 1$.
:::

::: theorem thm:pgn-regular (Bài toán Dirichlet trên một tập bị chặn) {lean="none: needs the Perron method with barriers, which Mathlib does not have"}
Cho $U$ là một tập mở bị chặn trong $\mathbb{R}^n$, $n \ge 2$.

1. Nếu $U$ có một hình cầu ngoài tại $x_0 \in \partial U$ thì $x_0$ là một điểm biên chính quy.
2. Bài toán Dirichlet
$$ \Delta u = 0 \ \text{ trên } U , \qquad u = g \ \text{ trên } \partial U , \qquad u \text{ liên tục trên } \bar U , $$ {#eq:pgn-dirichlet}
có nghiệm với mọi $g$ liên tục trên $\partial U$ khi và chỉ khi mọi điểm biên đều chính quy. Khi đó nghiệm là duy nhất, và nó bằng $u_g$ trên $U$.

Đặc biệt, @eq:pgn-dirichlet có đúng một nghiệm với mọi $g$ liên tục nếu $U$ có một hình cầu ngoài tại mọi điểm biên.
:::

::: proof
*Phần 1.* Gọi $B(a, R)$ là hình cầu ngoài. Thay nó bằng hình cầu $B(a', R')$ với $R' = \frac R2$ và $a' = \frac12(a + x_0)$. Bao đóng của hình cầu này nằm trong $B(a, R) \cup \{x_0\}$. Hình cầu mở $B(a, R)$ không gặp $U$, nên nó không gặp $\bar U$. Do đó $\bar B(a', R') \cap \bar U = \{x_0\}$. Bây giờ đặt
$$ \beta(x) = \Phi(x_0 - a') - \Phi(x - a') . $$ {#eq:pgn-ball-barrier}
Hàm này điều hòa trên $\mathbb{R}^n \setminus \{a'\}$ và bằng $0$ khi $|x - a'| = R'$. Vì $\Phi(z)$ giảm ngặt theo $|z|$, hàm này dương khi $|x - a'| > R'$, và do đó dương trên $\bar U \setminus \{x_0\}$. Vậy $\beta$ là một hàm chắn, và @lem:pgn-barrier áp dụng được.

*Phần 2.* Giả sử mọi điểm biên đều chính quy. Đặt $u = u_g$ trên $U$ và $u = g$ trên $\partial U$. Theo @thm:pgn-perron, hàm này điều hòa trên $U$. Cho $x_0 \in \partial U$. Khi $x \to x_0$, ta có $u(x) \to g(x_0)$ với $x \in U$ nhờ tính chính quy, và với $x \in \partial U$ nhờ tính liên tục của $g$. Vậy $u$ liên tục trên $\bar U$, và nó là một nghiệm. Đó là nghiệm duy nhất, theo @cor:plp-uniqueness.

Ngược lại, giả sử có nghiệm với mọi $g$. Theo @thm:pgn-perron, nghiệm đó bằng $u_g$ trên $U$, và vì nó liên tục trên $\bar U$ nên $u_g(x) \to g(x_0)$ với mỗi $x_0 \in \partial U$. Vậy mọi điểm biên đều chính quy. Khẳng định cuối suy ra từ cả hai phần.
:::

Một tập lồi có một hình cầu ngoài với bán kính tùy ý tại mỗi điểm biên, nằm ở phía bên kia của một mặt phẳng tựa. Vậy bài toán Dirichlet giải được trên các hình lập phương, các khối đa diện lồi và mọi tập mở lồi bị chặn khác. Giả sử biên, một cách địa phương, là đồ thị của một hàm lớp $C^2$, với $U$ chỉ nằm ở một phía. Khi đó $U$ có một hình cầu ngoài tại mỗi điểm, vì các đạo hàm cấp hai chặn độ cong. Một góc chĩa vào trong miền thì không có hình cầu ngoài. Với $n = 2$, @exr:pgn-exterior-cone chứng minh rằng một nón ngoài là đủ.

::: corollary cor:pgn-green-exists (Sự tồn tại của hàm Green) {lean="none: needs the solution of the Dirichlet problem on a bounded open set, which Mathlib does not have"}
Cho $U$ là một tập mở bị chặn mà mọi điểm biên đều chính quy. Khi đó $U$ có một hàm Green. Cho $f$ thuộc lớp $C^1$ trên $\mathbb{R}^n$ và bằng $0$ ngoài một hình cầu. Khi đó với mỗi $g$ liên tục, bài toán $-\Delta u = f$ trên $U$ với $u = g$ trên $\partial U$ có đúng một nghiệm liên tục trên $\bar U$.
:::

::: proof
Với $x \in U$, hàm $y \mapsto \Phi(y - x)$ liên tục trên $\partial U$, nên hàm $h_x$ của @def:pgn-green tồn tại. Với khẳng định thứ hai, gọi $N$ là thế vị Newton của $f$. Theo @thm:pgn-newtonian, $u$ là một nghiệm khi và chỉ khi $u - N$ điều hòa trên $U$ với các giá trị biên $g - N$. Có đúng một hàm như vậy.
:::

::: check chk:pgn-perron
1. Chứng minh của @thm:pgn-perron dùng giá trị lớn nhất của hai phần tử của $S_g$ ở đâu?
2. Cho $U = (0, 1)$ và $n = 1$. Những hàm nào là điều hòa dưới, và $u_g$ là gì?
3. Cho $U$ là vỏ cầu $1 < |x| < 2$. Điểm $a$ và bán kính $R$ nào cho một hình cầu ngoài tại một điểm $x_0$ với $|x_0| = 1$?
:::
