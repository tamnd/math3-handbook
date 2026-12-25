---
title: Nhiều loại
source: content/P4-stochastic-processes/08-branching-processes/06-brp-multitype.md
source_hash: "d2ed4d1a"
translator: agent
reviewed_by: ""
---

Thường thì không phải mọi cá thể đều giống nhau. Một đứa trẻ không phải là một người lớn, và một người ở thành phố gặp nhiều người hơn một người ở làng. Một dòng có nhiều loại có một ma trận thay cho trung bình $m$.

::: definition def:brp-multitype (Quá trình phân nhánh nhiều loại)
Một **quá trình phân nhánh nhiều loại** với các loại $1, \ldots, d$ có, với mỗi loại $i$, một phân phối của một vectơ ngẫu nhiên $\xi^{(i)} = (\xi^{(i)}_1, \ldots, \xi^{(i)}_d)$ gồm các số nguyên không âm. Một cá thể loại $i$ có $\xi^{(i)}_j$ con loại $j$, độc lập với mọi cá thể khác. Vectơ hàng $Z_n \in \{0, 1, \ldots\}^d$ đếm số thành viên của mỗi loại trong thế hệ $n$. Ma trận trung bình $M$ có các phần tử $M_{ij} = \mathbb{E}[\xi^{(i)}_j]$, mà ta giả sử là hữu hạn.
:::

::: lean def:brp-multitype
:::

Khi biết $Z_n = z$, trung bình của $Z_{n+1}$ là $zM$, nên $\mathbb{E}[Z_n] = Z_0 M^n$ với một điểm xuất phát cố định. Gọi $q_i$ là xác suất tuyệt chủng xuất phát từ một cá thể loại $i$, và
$$ f_i(s) = \mathbb{E}\Big[ \prod_{j=1}^d s_j^{\xi^{(i)}_j} \Big] , \qquad s \in [0, 1]^d . $$
Thế hệ thứ nhất cho $\mathbb{P}(Z_{n+1} = 0 \mid Z_0 = e_i) = f_i(s)$, trong đó $s_j = \mathbb{P}(Z_n = 0 \mid Z_0 = e_j)$ và $e_i$ là một cá thể loại $i$. Vậy với $f = (f_1, \ldots, f_d)$, các phép lặp $f_n(0)$ tăng tới $q = (q_1, \ldots, q_d)$, như trường hợp một loại.

Có hai điều có thể hỏng. Thứ nhất, có thể có một loại không bao giờ xuất hiện trong con cháu của một loại khác. Ta loại trừ điều này bằng điều kiện $M$ là ma trận nguyên thủy: một lũy thừa $M^k$ nào đó chỉ có các phần tử dương. Thứ hai, mỗi cá thể có thể có đúng một con, hầu chắc chắn. Khi đó dòng không bao giờ tuyệt chủng. Ta gọi một quá trình như vậy là suy biến.

::: lemma lem:brp-perron (Trị riêng lớn nhất) {lean="none: định lý Perron-Frobenius không có trong Mathlib, nơi chỉ có định nghĩa Matrix.IsPrimitive"}
Cho $M$ là một ma trận nguyên thủy với các phần tử không âm. Tồn tại $\rho > 0$ và một vectơ $u$ với các phần tử dương sao cho $Mu = \rho u$. Mọi trị riêng $\lambda$ của $M$ thỏa mãn $\lvert \lambda \rvert \le \rho$.
:::

::: proof
Viết $x \ge y$ nếu bất đẳng thức đúng ở từng phần tử. Gọi $\rho$ là số $r$ lớn nhất sao cho $Mx \ge r x$ với một $x \ge 0$ nào đó có tổng các phần tử bằng 1. Số này tồn tại nhờ tính compact, và nó dương: không hàng nào của $M$ bằng không, nên $x = (\frac1d, \ldots, \frac1d)$ dùng được với một $r > 0$ nào đó. Giả sử $Mu \ge \rho u$ với một $x = u$ như vậy. Nếu $w = Mu - \rho u$ khác không thì $M^k w > 0$ ở từng phần tử. Với $y = M^k u > 0$, điều này nói rằng $My > \rho y$ ở từng phần tử, nên $\rho$ không phải là số lớn nhất. Do đó $Mu = \rho u$, và $u = \rho^{-k} M^k u > 0$. Nếu $Mz = \lambda z$ với một $z \ne 0$ phức thì $M \lvert z \rvert \ge \lvert \lambda \rvert \lvert z \rvert$ theo bất đẳng thức tam giác, nên $\lvert \lambda \rvert \le \rho$.
:::

Đây là một phần của định lý Perron-Frobenius [@seneta2006, Chapter 1]. Số $\rho$ đóng vai trò của $m$, và $u_i$ là một giá trị cho một cá thể loại $i$. Giá trị tổng $Z_n \cdot u = \sum_i Z_{n,i} u_i$ tăng theo thừa số $\rho$ tính trung bình.

::: proposition prop:brp-multitype (Tuyệt chủng với nhiều loại) {lean="none: chứng minh dựa vào định lý Perron-Frobenius, mà Lean chưa có"}
Cho $M$ là ma trận nguyên thủy, và giả sử quá trình không suy biến. Nếu $\rho \le 1$ thì $q_i = 1$ với mọi loại $i$. Nếu $\rho > 1$ thì $q_i < 1$ với mọi loại $i$.
:::

::: proof
*Giả sử $\rho > 1$.* Ta xét $f$ gần $(1, \ldots, 1)$. Gọi $\lvert x \rvert$ là tổng các phần tử của $x$, và thay $\xi^{(i)}$ bằng $0$ nếu $\lvert \xi^{(i)} \rvert > K$. Theo định lý hội tụ đơn điệu, có một $K$ sao cho ma trận trung bình mới $M'$ thỏa mãn $M'u \ge r u$ với một $r > 1$ nào đó. Các số $a_l \in [0, 1]$ thỏa mãn $1 - \prod_l (1 - a_l) \ge \sum_l a_l - \frac12 (\sum_l a_l)^2$. Vậy với $\varepsilon > 0$ nhỏ và $s = (1, \ldots, 1) - \varepsilon u$,
$$ 1 - f_i(s) \ge \varepsilon (M'u)_i - \tfrac12 \varepsilon^2 K^2 \max_j u_j^2 \ge \varepsilon r u_i - \tfrac12 \varepsilon^2 K^2 \max_j u_j^2 \ge \varepsilon u_i . $$
Đây chính là $f(s) \le s$. Vì $f$ tăng theo từng biến và $0 \le s$, quy nạp cho $f_n(0) \le s$, nên $q \le s$ và $q_i \le 1 - \varepsilon u_i < 1$.

*Giả sử $\rho \le 1$.* Khi đó $Z_n \cdot u$ là một martingale trên không âm, nên nó hội tụ hầu chắc chắn. Dưới mỗi cận, nó chỉ có hữu hạn giá trị khả dĩ, nên nó là hằng số kể từ một thời điểm nào đó. Nếu $\rho < 1$ thì trung bình $\rho^n \, \mathbb{E}[Z_0 \cdot u]$ của nó tiến tới $0$, và hằng số đó là $0$. Giả sử $\rho = 1$, và giả sử hằng số đó là một $c > 0$ nào đó với xác suất dương.

Ta khẳng định rằng với một loại $j$ nào đó, biến $\xi^{(j)} \cdot u$ không là hằng số. Trung bình của nó là $(Mu)_j = u_j$. Nếu mọi biến này đều là hằng số thì một cá thể có giá trị nhỏ nhất sẽ có đúng một con, cũng với giá trị nhỏ nhất. Vì $M$ là ma trận nguyên thủy, con cháu của cá thể đó đạt tới mọi loại, nên mọi $u_i$ sẽ bằng nhau. Khi đó mỗi cá thể sẽ có đúng một con, và quá trình sẽ suy biến.

Tập $H$ gồm các $z$ với $z \cdot u = c$ là hữu hạn. Từ mỗi $z \in H$, một loại $j$ như trong khẳng định xuất hiện sau $k$ thế hệ với xác suất dương, vì $M^k > 0$. Ở bước tiếp theo giá trị thay đổi với xác suất dương, vì một tổng các biến độc lập không phải tất cả đều là hằng số thì không là hằng số. Vậy có một $\varepsilon > 0$ sao cho từ mỗi $z \in H$, giá trị rời khỏi $c$ trong vòng $k + 1$ bước với xác suất ít nhất $\varepsilon$. Theo tính chất Markov, giá trị ở lại tại $c$ suốt $l(k + 1)$ bước với xác suất nhiều nhất $(1 - \varepsilon)^l$. Do đó nó ở lại mãi mãi với xác suất $0$, mâu thuẫn.
:::

::: example ex:brp-two-types (Hai nhóm lây nhiễm cho nhau)
Giả sử số con là các biến Poisson độc lập với các trung bình
$$ M = \begin{pmatrix} 0.9 & 0.6 \\ 0.2 & 0.5 \end{pmatrix} . $$
Chẳng hạn, số người mà một người loại 1 lây nhiễm có phân phối Poisson với trung bình $1.5$. Mỗi người trong số đó thuộc loại 1 với xác suất $0.6$, một cách độc lập (@exr:dl-poisson-thinning). Đa thức đặc trưng là $\lambda^2 - 1.4 \lambda + 0.33$, với các nghiệm $1.1$ và $0.3$. Vậy $\rho = 1.1 > 1$, và $u = (3, 1)$. Mỗi loại tự nó sẽ tuyệt chủng, vì $0.9 < 1$ và $0.5 < 1$, nhưng cùng nhau chúng có thể sống sót. Một cá thể loại 2 trung bình chỉ có $0.7$ con, vậy mà nó vẫn có thể khởi đầu một dòng vô hạn. Phép lặp cho $q_1 = 0.7909$ và $q_2 = 0.9227$. Về lâu dài, hai loại xuất hiện thường xuyên như nhau, vì $(1, 1) M = 1.1 \, (1, 1)$.
:::

Câu cuối cùng dùng nửa còn lại của lý thuyết. Nếu $\rho > 1$, $M$ là ma trận nguyên thủy và $v > 0$ là vectơ hàng với $vM = \rho v$ và $v \cdot u = 1$, thì $Z_n / \rho^n \to W v$ hầu chắc chắn với một số ngẫu nhiên $W \ge 0$. Kesten và Stigum đã chứng minh rằng $\mathbb{P}(W > 0) > 0$ khi và chỉ khi $\mathbb{E}[\xi^{(i)}_j \log^+ \xi^{(i)}_j] < \infty$ với mọi $i, j$ [@kestenstigum1966]. Ta không chứng minh điều này.

::: pitfall pit:brp-primitive (Một ma trận trung bình không nguyên thủy)
Giả sử số con là các biến Poisson độc lập với các trung bình $M = \begin{pmatrix} 1.2 & 0.3 \\ 0 & 0.5 \end{pmatrix}$. Trị riêng lớn nhất là $1.2 > 1$, nhưng một cá thể loại 2 chỉ có con loại 2, với trung bình $0.5$. Vậy $q_2 = 1$, trong khi $q_1 < 1$. Không lũy thừa nào của $M$ có phần tử dương ở góc dưới bên trái. Nếu $M$ không nguyên thủy, một số $\rho$ duy nhất không nhất thiết quyết định cho mọi loại.
:::

::: check chk:brp-multitype
1. Một cá thể loại 1 có một con loại 2, và một cá thể loại 2 có 0 hoặc 2 con loại 1, mỗi khả năng với xác suất $\frac12$. Ma trận $M$ có nguyên thủy không? Dòng có tuyệt chủng không?
2. Trong ví dụ, số nào lớn hơn, $q_1$ hay $q_2$? Hãy nêu lý do trước khi xem.
3. Chứng minh cho trường hợp $\rho > 1$ dùng ở đâu việc $u$ chỉ có các phần tử dương?
:::
