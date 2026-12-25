---
title: "Lời giải"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/solutions.md
source_hash: "d314070b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcfb-opening
1. Có $4^k$ hình vuông cạnh $4^{-k}$. Tổng các cạnh là $1$ với mọi $k$.
2. Ánh xạ $h$ có thể kéo giãn các khoảng cách với nhân tử $\sqrt5$. Vậy ta chỉ được $\sqrt5 \, \mathcal{H}^1(F) \ge 3$.
3. Trục $x$ thỏa mãn. Hình chiếu là $C$, và với mỗi $k$ có $2^k$ khoảng có độ dài $4^{-k}$ phủ nó. Trục $y$ cũng thỏa mãn, và đường chéo cũng vậy, như ta thấy ở @sec:rcfb-unrectifiable.
:::

::: answer chk:rcfb-definition
1. Tập $\mathbb{Q}^2$ đếm được, nên $\mathcal{H}^1(\mathbb{Q}^2) = 0$, và nó là $1$-khả trường. Mặt phẳng thì không. Độ đo $\mathcal{H}^1$ của nó không σ-hữu hạn, vì một tập với $\mathcal{H}^1(A) < \infty$ có diện tích $0$.
2. Tất cả các tập đó. Lấy $f_1$ là ánh xạ đồng nhất của $\mathbb{R}^n$.
3. Chứng minh dùng @thm:lipf-lusin, và dùng việc $f$ biến tập có độ đo không $Z$ thành một tập có độ đo không. Một ánh xạ liên tục có thể biến một tập có độ đo không thành cả một hình vuông.
:::

::: answer chk:rcfb-tangent
1. Đó là đường thẳng qua $0$ có hướng của $E$. Một điểm có độ dài $0$, và điểm $x$ không nhất thiết nằm trong $E$.
2. Đó là tích phân của $\varphi$ trên tia xuất phát từ $0$ theo hướng của đoạn thẳng. Vậy không có đường thẳng tiếp xúc xấp xỉ tại một đầu mút. Mật độ ở đó là $\frac12$.
3. Hàm $1$ không có giá compact. Tích phân trên $T$ sẽ vô hạn, và vế trái sẽ là $r^{-m} \mathcal{H}^m(E)$, một số không nhìn vào các điểm ở gần $x$.
:::

::: answer chk:rcfb-area
1. Đạo hàm tiếp tuyến biến vectơ đơn vị $(\cos \alpha, \sin \alpha)$ thành $\cos \alpha$. Vậy $J^E f = |\cos \alpha|$.
2. Tại hai cực, nơi $x_3 = \pm 1$. Ở đó mặt phẳng tiếp xúc trực giao với $e_3$.
3. Với công thức đối diện tích, ta so sánh các lát cắt của $E$ với các lát cắt trong $\mathbb{R}^m$. Ánh xạ $g_i$ thay đổi độ đo $\mathcal{H}^{m-k}$ của một lát cắt theo một nhân tử. Nhân tử này chỉ gần $1$ khi $\varepsilon$ nhỏ. Công thức diện tích là một đẳng thức chính xác cho $g$ và cho $f \circ g$ với $\varepsilon$ bất kỳ.
:::

::: answer chk:rcfb-cones
1. Với $m = n$ ta có $T = \mathbb{R}^n$ và $T^\perp = \{0\}$, nên $X(x, T, a) = \mathbb{R}^n$. Bổ đề nói rằng $E$ nằm trong đồ thị của hàm từ $\mathbb{R}^n$ vào $\{0\}$, và đồ thị này là $\mathbb{R}^n$.
2. Trên một đồ thị. Với $x, y \in E$, điều kiện nói rằng $|P_{T^\perp}(y - x)| \le |P_T(y - x)|$. Vậy $E$ là đồ thị của một hàm trên $P_T(E)$ với hằng số Lipschitz $1$, và hàm này mở rộng được lên $T$.
3. Cận $\mu(\overline{B}(y_i, \frac{\rho_i}{4})) \ge \frac1j (\frac{\rho_i}{4})^m$ cần một $j$ chung cho mọi $i$. Với $y_i \in E'$, số $j$ có thể tăng theo $i$.
:::

::: answer chk:rcfb-unrectifiable
1. Sai khác các tập có độ đo không, $R$ là đoạn thẳng và $U$ là $F$ bỏ đi các điểm của đoạn thẳng. Tập $F$ cắt đoạn thẳng theo $C \times \{0\}$, một tập có độ đo không.
2. Có. Nếu $U' \subset U$ thì $\mathcal{H}^m(U' \cap f(\mathbb{R}^m)) \le \mathcal{H}^m(U \cap f(\mathbb{R}^m)) = 0$.
3. Định lý nói về hầu hết mọi $\theta$. Các hướng ngoại lệ tạo thành một tập có độ đo không, và $\arctan 2$ là một trong các hướng đó.
:::

::: answer chk:rcfb-continua
1. Một ví dụ là bao đóng $E$ của đồ thị hàm $\sin \frac1x$ trên $(0, 1]$. Nó compact và liên thông. Trong ảnh của $[0, 1]$ dưới một ánh xạ liên tục, hai điểm bất kỳ được nối bằng một đường nằm trong ảnh. Nhưng không đường nào trong $E$ nối hai điểm $(0, 0)$ và $(1, \sin 1)$. Tập này có độ dài vô hạn theo @thm:rcfb-continua.
2. Trong @lem:rcfb-growth, để có cận dưới của độ dài trong các hình cầu nhỏ. Rồi trong bước 3, ở đó phần của $E_j$ nằm giữa hai điểm còn thiếu sẽ tách khỏi phần còn lại. Và @lem:rcfb-blaschke cần điều này để chứng tỏ rằng $E$ liên thông.
3. Có. Xét một dãy con mà dọc theo nó $\mathcal{H}^1(E_j)$ tiến tới giới hạn dưới của nó. Nếu $E_j$ liên thông với vô số $j$ của dãy con, hãy dùng định lý cho các $j$ này. Nếu không, với mọi $j$ đủ lớn của dãy con, $E_j$ có hai phần $A_j$ và $B_j$. Theo @lem:rcfb-blaschke, với một dãy con nữa ta có $A_j \to A$ và $B_j \to B$, với $E = A \cup B$. Khi đó $\mathcal{H}^1(E) \le \mathcal{H}^1(A) + \mathcal{H}^1(B) \le \liminf_j (\mathcal{H}^1(A_j) + \mathcal{H}^1(B_j))$.
:::

::: answer chk:rcfb-beta
1. Đó là các tập con của một đường thẳng. Nếu $E$ không nằm trong một đường thẳng thì $E$ chứa ba điểm không cùng nằm trên một đường thẳng. Đặt $Q = [0, 2^k)^n$. Khi đó $3Q$ chứa hình lập phương $[-2^k, 2^k)^n$. Với $k$ lớn, ba điểm này nằm trong đó, và $\beta_E(Q) > 0$.
2. Với các hình lập phương nhỏ, $3Q$ chứa không quá một điểm của $E$, nên $\beta_E(Q) = 0$. Với các hình lập phương lớn, ta có cận ở trong bài, và tổng của cận này trên mọi mức là hữu hạn. Ở giữa hai loại đó có hữu hạn hình lập phương với $E \cap 3Q \ne \emptyset$.
3. Có. Tập này nằm trên hợp của hai đoạn thẳng, và hợp đó là một continuum có độ dài hữu hạn.
:::

::: answer chk:rcfb-computing
1. Một điểm $y$ của hình vuông $Q'$ nằm trong $3Q$ khi và chỉ khi $Q$ là $Q'$ hoặc là một trong tám hình vuông kề với nó.
2. Các tập $p_\theta(F_k)$ compact và giảm dần. Giao của chúng là $p_\theta(F)$. Thật vậy, nếu $t$ nằm trong tất cả các tập đó thì các tập compact $\{ x \in F_k : p_\theta(x) = t \}$ khác rỗng và giảm dần, nên chúng có một điểm chung. Độ dài của giao là giới hạn của các độ dài.
3. Câu cuối cùng. Cả bốn điểm nằm trên một đường thẳng, nên bao lồi chỉ có hai đỉnh.
:::

## Bài tập

::: solution exr:rcfb-union
Cho $E = \bigcup_j E_j$, và cho các ánh xạ $f_{j,i}$ phủ $E_j$, sai khác một tập có độ đo không $Z_j$. Tất cả các $f_{j,i}$ gộp lại là một số đếm được các ánh xạ, và chúng phủ $E$, sai khác tập có độ đo không $\bigcup_j Z_j$. Tập $E$ đo được vì là hợp của một số đếm được các tập đo được. Với một tập con đo được $E' \subset E$, các ánh xạ của $E$ cũng dùng được, vì $E' \setminus \bigcup_i f_i(\mathbb{R}^m) \subset E \setminus \bigcup_i f_i(\mathbb{R}^m)$.
:::

::: solution exr:rcfb-koch-length
Độ dài là $4^k \cdot 3^{-k} = (\frac43)^k$. Ta cần $k > \frac{\log 100}{\log (4/3)} = 16.007\ldots$ Vậy $k = 17$. Thật vậy, $(\frac43)^{16} = 99.77$ và $(\frac43)^{17} = 133.03$.
:::

::: solution exr:rcfb-circle-tangent
Cho $x = (\cos \alpha, \sin \alpha)$. Ở gần $x$, đường tròn là đồ thị của một hàm lớp $C^1$ trên đường thẳng $T = \{ v : v \cdot x = 0 \}$, và đạo hàm tại điểm nằm dưới $x$ bằng $0$. Nửa còn lại của đường tròn cách $x$ một khoảng dương, nên nó không ảnh hưởng đến giới hạn. Theo bước 1 trong chứng minh của @thm:rcfb-tangent, đường thẳng tiếp xúc xấp xỉ tồn tại tại mọi $x \in E$. Nó là $T_xE = T$, tập các vectơ trực giao với $x$.

Nếu $x \notin E$ thì có một hình cầu $B(x, \delta)$ không gặp $E$. Nếu $\varphi = 0$ ở ngoài $B(0, R)$ thì tích phân trong @eq:rcfb-tangent bằng $0$ với $Rr < \delta$. Giới hạn là $0$, và không có đường thẳng nào mà tích phân trên nó bằng giới hạn này với mỗi $\varphi$. Vậy không có đường thẳng tiếp xúc xấp xỉ nào.
:::

::: solution exr:rcfb-countable
Ta có $\mathcal{H}^1(D) = 0$. Vậy $D$ đo được, và nó là $1$-khả trường với một ánh xạ $f_1$ bất kỳ. Ta cũng có $\mathcal{H}^1(D \cap f(\mathbb{R})) = 0$ với mỗi $f$, nên $D$ là thuần túy không $1$-khả trường. Tại mọi $x \in \mathbb{R}^n$, tích phân trong @eq:rcfb-tangent bằng $0$ với mọi $r$ và $\varphi$. Tích phân của $\varphi$ trên một đường thẳng $T$ qua $0$ là dương nếu $\varphi \ge 0$ và $\varphi(0) > 0$. Vậy không có điểm nào mà tại đó $D$ có đường thẳng tiếp xúc xấp xỉ.
:::

::: solution exr:rcfb-product
*Các tập có độ đo không.* Cho $\mathcal{H}^m(Z) = 0$ và $\varepsilon > 0$, $\delta \in (0, 1)$. Có các tập $Z_j$ phủ $Z$ và các số $d_j \in (0, \delta)$ với $\operatorname{diam} Z_j \le d_j$ và $\sum_j d_j^m < \varepsilon$. (Lấy một phép phủ có các đường kính đủ nhỏ, rồi cộng một số nhỏ vào mỗi đường kính.) Cắt $[0, 1]$ thành không quá $\frac{1}{d_j} + 1 \le \frac{2}{d_j}$ khoảng $I$ có độ dài không quá $d_j$. Các tập $Z_j \times I$ phủ $Z \times [0, 1]$ và có đường kính không quá $\sqrt2 \, d_j$. Tổng các lũy thừa không quá
$$ \sum_j \frac{2}{d_j} (\sqrt2 \, d_j)^{m+1} = 2^{(m+3)/2} \sum_j d_j^m < 2^{(m+3)/2} \varepsilon . $$
Ở đây $\delta$ và $\varepsilon$ là bất kỳ. Vậy $\mathcal{H}^{m+1}(Z \times [0, 1]) = 0$.

*Tập $E \times [0, 1]$.* Theo @lem:rcfb-pieces, $E = Z \cup \bigcup_i K_i$ với các $K_i$ compact và một tập có độ đo không $Z$. Vậy $E \times [0, 1]$ là hợp của các tập compact $K_i \times [0, 1]$ và một tập có độ đo không, nên nó đo được. Giả sử các ánh xạ Lipschitz $f_i$ phủ $E$, sai khác một tập có độ đo không $Z'$. Khi đó các ánh xạ $(u, t) \mapsto (f_i(u), t)$ từ $\mathbb{R}^{m+1}$ vào $\mathbb{R}^{n+1}$ là Lipschitz. Chúng phủ $E \times [0, 1]$, sai khác một tập con của $Z' \times [0, 1]$, một tập có độ đo không.
:::

::: solution exr:rcfb-image
Viết $E = Z \cup \bigcup_i K_i$ như trong @lem:rcfb-pieces. Khi đó $f(E) = f(Z) \cup \bigcup_i f(K_i)$. Các tập $f(K_i)$ compact, và $\mathcal{H}^m(f(Z)) \le \operatorname{Lip}(f)^m \mathcal{H}^m(Z) = 0$. Vậy $f(E)$ đo được. Giả sử các ánh xạ $f_i$ phủ $E$, sai khác một tập có độ đo không $Z'$. Khi đó các ánh xạ Lipschitz $f \circ f_i$ phủ $f(E)$, sai khác một tập con của tập có độ đo không $f(Z')$.

Câu trả lời cho câu hỏi là không. Theo @thm:rcfb-four-corner, $F$ là thuần túy không $1$-khả trường. Ánh xạ Lipschitz $(x, y) \mapsto (x + 2y, 0)$ biến nó thành cả đoạn thẳng $[0, 3] \times \{0\}$, đoạn này là $1$-khả trường và có độ dài $3$.
:::

::: solution exr:rcfb-infinite
Tập $E$ là hợp của các đường thẳng $\mathbb{R} \times \{q\}$, $q \in \mathbb{Q}$. Mỗi đường thẳng là ảnh của $\mathbb{R}$ dưới ánh xạ Lipschitz $t \mapsto (t, q)$. Vậy $E$ là $1$-khả trường.

Cho $x = (x_1, x_2)$ và $r > 0$. Có vô số số hữu tỉ $q$ với $|q - x_2| < \frac r2$. Với mỗi số như vậy, đường thẳng $\mathbb{R} \times \{q\}$ cắt $B(x, r)$ theo một đoạn thẳng có độ dài $2\sqrt{r^2 - (q - x_2)^2} > \sqrt3 \, r$. Vậy $\mathcal{H}^1(E \cap B(x, r)) = \infty$. Cho $\varphi \in C_c(\mathbb{R}^2)$ với $\varphi \ge 0$ và $\varphi = 1$ trên $B(0, 1)$. Tích phân của $\varphi(\frac{y - x}{r})$ trên $E$ ít nhất là $\mathcal{H}^1(E \cap B(x, r)) = \infty$.
:::

::: solution exr:rcfb-bv
Hàm $v$ tăng, nên $s$ tăng ngặt. Đặt $S = s([a, b])$. Đây là một tập con của khoảng $[s(a), s(b)] = [a, b + V]$, có độ dài $b - a + V$. Với $x < x'$, các biến phân cộng lại với nhau (@prop:bv-additive), nên $|u(x') - u(x)| \le v(x') - v(x)$, và ta có
$$ |(x', u(x')) - (x, u(x))| \le (x' - x) + |u(x') - u(x)| \le s(x') - s(x) . $$
Vậy ánh xạ $\gamma \colon S \to \mathbb{R}^2$, $\gamma(s(x)) = (x, u(x))$, có hằng số Lipschitz $1$, và $\gamma(S) = G$. Theo @thm:lipf-kirszbraun, nó mở rộng được thành một ánh xạ Lipschitz trên $\mathbb{R}$.

Hàm $u$ là hiệu của hai hàm tăng $v$ và $v - u$. Vậy nó là một hàm Borel, và đồ thị $G$ của nó là một tập Borel. Do đó $G$ là $1$-khả trường. Theo @prop:haus-lipschitz, $\mathcal{H}^1(G) \le \mathcal{H}^1(S) \le b - a + V$.
:::

::: solution exr:rcfb-touching
Gọi $T$ là trục $x$. Mỗi parabol trong hai parabol là đồ thị của một hàm lớp $C^1$ trên $T$ với đạo hàm $0$ tại $0$. Chúng chỉ gặp nhau tại điểm $0$. Áp dụng @eq:rcfb-smooth-blow-up cho mỗi parabol ở gần $0$, ta được giới hạn $2 \int_T \varphi \, d\mathcal{H}^1$. Lấy $\varphi \ge 0$ với $\varphi(0) > 0$ và chỉ phụ thuộc vào $|x|$. Khi đó mọi đường thẳng qua $0$ cho cùng một số dương, và giới hạn bằng hai lần số này. Vậy $E$ không có đường thẳng tiếp xúc xấp xỉ tại $0$. Mật độ ở đó là $2$.

Tại mọi điểm khác của $E$, tiếp tuyến tồn tại. Theo hệ quả, các tiếp tuyến của hai parabol trùng nhau tại hầu hết mọi điểm chung. Điểm chung duy nhất là $0$, một tập có độ đo không, nên ở đây hệ quả không nói gì. Dù vậy, các tiếp tuyến vẫn trùng nhau.
:::

::: solution exr:rcfb-diagonal
Tập $C$ là hợp của $\frac14 C$ và $\frac14 C + \frac34$. Hai phép đồng dạng có tỉ số $\frac14$, và chúng biến khoảng mở $(0, 1)$ thành các khoảng con rời nhau $(0, \frac14)$ và $(\frac34, 1)$. Theo @thm:haus-self-similar, số chiều $s$ của $C$ thỏa mãn $2 \cdot 4^{-s} = 1$, nên $s = \frac12$.

Một điểm $(t, t)$ nằm trong $F = C \times C$ khi và chỉ khi $t \in C$. Vậy đường chéo thứ nhất cắt $F$ theo ảnh của $C$ dưới ánh xạ $t \mapsto (t, t)$, ánh xạ này nhân các khoảng cách với $\sqrt2$. Ảnh này có số chiều $\frac12$.

Tập $C$ thỏa mãn $1 - C = C$. Thật vậy, vì $\sum_j 3 \cdot 4^{-j} = 1$ nên số $1 - \sum_j a_j 4^{-j}$ là $\sum_j (3 - a_j) 4^{-j}$, lại có các chữ số trong $\{0, 3\}$. Vậy một điểm $(t, 1 - t)$ nằm trong $F$ khi và chỉ khi $t \in C$, và đường chéo thứ hai cho số chiều $\frac12$ theo cùng cách đó.
:::

::: solution exr:rcfb-arctan2
1. Ta có $F \subset F_k \subset [0, 1]^2$. Vậy $[0, 3] = h(F) \subset h(F_k) \subset h([0, 1]^2) = [0, 3]$ theo @eq:rcfb-onto.
2. Một điểm $z = (x, y) \in F$ có các chữ số $a_j, b_j \in \{0, 3\}$, và chúng được xác định bởi $z$. Thật vậy, chữ số đầu tiên cho biết $x \le \frac14$ hay $x \ge \frac34$, và cứ thế tiếp tục. Ta có $h(z) = 3 \sum_j c_j 4^{-j}$ với $3c_j = a_j + 2b_j$. Ánh xạ $(a_j, b_j) \mapsto c_j$ là một song ánh lên $\{0, 1, 2, 3\}$. Nếu $\frac t3$ chỉ có một khai triển trong cơ số $4$ thì $t$ xác định mọi $c_j$, và do đó xác định $z$. Các số trong $[0, 1]$ có hai khai triển là các số $i 4^{-k}$ với $i$ và $k$ nguyên, $0 < i < 4^k$. Gọi $N$ là tập đếm được gồm các số $3i4^{-k}$.
3. Không. Giả sử $A \subset F$ có $\mathcal{H}^1(A) > 0$ và có một ánh xạ Lipschitz $g \colon h(A) \to A$ với $g(h(z)) = z$. Theo @thm:lipf-kirszbraun, nó mở rộng được thành một ánh xạ Lipschitz $g \colon \mathbb{R} \to \mathbb{R}^2$. Khi đó $A \subset F \cap g(\mathbb{R})$. Tập này có độ đo không, vì $F$ là thuần túy không $1$-khả trường. Đây là một mâu thuẫn.
:::

::: solution exr:rcfb-circles
Có một số đếm được các đường tròn như vậy. Đường tròn với tâm $c$ và bán kính $\rho > 0$ là ảnh của $\mathbb{R}$ dưới ánh xạ Lipschitz $t \mapsto c + \rho (\cos t, \sin t)$. Vậy $E$ là $1$-khả trường.

Cho $B(x, r)$ là một hình cầu. Chọn một tâm hữu tỉ $c$ với $|c - x| < \frac r4$. Có vô số số hữu tỉ $\rho \in (\frac r4, \frac r2)$. Với mỗi số như vậy, đường tròn tâm $c$ với bán kính $\rho$ nằm trong $B(x, r)$, và độ dài của nó lớn hơn $\frac{\pi r}{2}$. Các đường tròn này rời nhau. Vậy $\mathcal{H}^1(E \cap B(x, r)) = \infty$.

Các điểm của parabol nằm trên đường tròn $(x - c_1)^2 + (y - c_2)^2 = \rho^2$ thỏa mãn phương trình $(x - c_1)^2 + (x^2 - c_2)^2 = \rho^2$. Đây là một phương trình đa thức bậc $4$ đối với $x$, nên có không quá bốn điểm như vậy. Do đó parabol cắt $E$ theo một tập đếm được.
:::

::: solution exr:rcfb-projection-length
Hàm `Length(6, 1, q)` của gói cho các số sau.

| $q$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| độ dài | $0.2517$ | $1.3416$ | $0.5040$ | $0.2302$ | $0.3884$ | $0.5712$ | $0.6125$ | $0.7442$ |

Với $q = 8$, độ dài là $0.7442$ ở mỗi bước từ $1$ đến $6$. Ta tìm hình chiếu của $F$ theo hướng này. Cho $e_j, f_j \in \{0, 1\}$ và $a_j = 3e_j$, $b_j = 3f_j$. Khi đó ta có
$$ x + 8y = 3 \sum_{j \ge 1} (e_j + 8 f_j) 4^{-j} = 6 f_1 + 3 \sum_{j \ge 1} (e_j + 2 f_{j+1}) 4^{-j} , $$
vì $8 \cdot 4^{-j} = 2 \cdot 4^{-(j-1)}$. Các chữ số $e_j + 2f_{j+1}$ nhận mọi giá trị trong $\{0, 1, 2, 3\}$, và chúng không phụ thuộc vào $f_1$. Vậy ảnh của $F$ là $[0, 3] \cup [6, 9]$, có độ dài $6$. Hình chiếu có độ dài $\frac{6}{\sqrt{65}} = 0.7442$. Các bước có độ dài ít nhất bằng số này vì $F \subset F_k$, và bước $1$ có độ dài $\frac{24}{4 \sqrt{65}} = \frac{6}{\sqrt{65}}$. Vì các bước giảm dần, mọi bước từ bước $1$ trở đi đều có độ dài này.
:::

::: solution exr:rcfb-half
Đặt $L_j = \mathcal{H}^1(E_j)$ và $\ell = \liminf_j L_j$. Ta có thể giả sử $\ell < \infty$, và $L_j \to \ell$ với một dãy con. Theo @thm:rcfb-continua, có các ánh xạ $\gamma_j$ từ $[0, 1]$ lên $E_j$ (toàn ánh) với các hằng số $2L_j$. Mọi $E_j$ đều nằm trong một hình cầu. Theo định lý Arzelà-Ascoli, một dãy con hội tụ đều tới một ánh xạ $\gamma$, và $\gamma$ có hằng số $2\ell$.

Ta chứng minh $\gamma([0, 1]) = E$. Một điểm $\gamma(t)$ là giới hạn của các điểm $\gamma_j(t) \in E_j$, nên khoảng cách từ nó đến $E$ là $0$. Cho $x \in E$. Có các $x_j \in E_j$ với $x_j \to x$, và $x_j = \gamma_j(t_j)$. Với một dãy con ta có $t_j \to t$, và khi đó $\gamma_j(t_j) \to \gamma(t)$, vì sự hội tụ là đều. Vậy $x = \gamma(t)$. Theo @prop:haus-lipschitz, $\mathcal{H}^1(E) \le 2\ell \, \mathcal{H}^1([0, 1]) = 2\ell$.
:::

::: solution exr:rcfb-normal-cone
1. Đặt
$$ E = [0, 1] \times \{0\} \; \cup \; \bigcup_{k \ge 1} \Big\{ \Big( \frac{i}{k 2^k}, 2^{-k} \Big) : i = 0, 1, \dots, k 2^k \Big\} . $$
Các điểm ở ngoài đoạn thẳng tạo thành một tập đếm được, nên $E$ là $1$-khả trường với $\mathcal{H}^1(E) = 1$. Nó bị chặn. Nó cũng đóng. Thật vậy, xét một dãy các điểm khác nhau của $E$ ở ngoài đoạn thẳng. Ở mỗi độ cao, dãy chỉ có hữu hạn điểm, nên các độ cao của nó tiến tới $0$ và các điểm giới hạn của nó nằm trong đoạn thẳng. Đường thẳng tiếp xúc xấp xỉ tại $x = (t, 0)$ với $0 < t < 1$ là trục $x$, ký hiệu $T$, vì các điểm thêm vào tạo thành một tập có độ đo không.

Với mỗi $k$ có một $i$ với $|\frac{i}{k 2^k} - t| \le \frac{1}{k 2^k}$. Với điểm $y$ này ta có $|P_T(y - x)| \le \frac1k 2^{-k} = \frac1k |P_{T^\perp}(y - x)|$, và $|y - x| \le 2 \cdot 2^{-k}$. Với $k$ lớn ta có $\frac1k \le \varepsilon$ và $|y - x| < r$.

2. Cho $E$ là một continuum với $0 < \mathcal{H}^1(E) < \infty$. Tại hầu hết mọi $x \in E$, đường thẳng $T = T_xE$ tồn tại. Bước 2 trong chứng minh của @thm:rcfb-golab cho thấy @eq:rcfb-strip với mỗi $\varepsilon \in (0, \frac14)$ và mọi $r < r_0(\varepsilon)$. Cho $y \in E$ với $0 < |y - x| < 2r_0$, và lấy $r = \frac12 |y - x|$. Khi đó $|P_{T^\perp}(y - x)| \le \varepsilon r = \frac\varepsilon2 |y - x| < \frac18 |y - x|$. Vậy $|P_T(y - x)| > |P_{T^\perp}(y - x)|$, và tính chất này không đúng tại $x$ với $\varepsilon = 1$ và $r = 2r_0$.
:::

::: solution exr:rcfb-density-set
Theo @thm:rcfb-tangent, mật độ của $\mathcal{H}^1 \llcorner E$ là $1$ tại hầu hết mọi $x \in E$. Vậy $D(E)$ là một tập có độ đo không.

Đặt $g(t) = d(t, C)$ với $t \in [0, 1]$, đặt $S = [0, 1] \times \{0\}$ và gọi $G$ là đồ thị của $g$. Hàm $g$ có hằng số Lipschitz $1$, và nó bằng $0$ tại các điểm của $C$ và chỉ tại đó. Tập $E = S \cup G$ compact, nó là $1$-khả trường, và $\mathcal{H}^1(E) \le 1 + \sqrt2$. Ta có $G \cap S = C \times \{0\}$, một tập có độ đo không.

Cho $c \in C$ với $0 < c < 1$ và $x = (c, 0)$, và cho $r$ đủ nhỏ để $(c - r, c + r) \subset [0, 1]$. Với $|t - c| \le \frac{r}{\sqrt2}$ ta có $0 \le g(t) \le |t - c| \le \frac{r}{\sqrt2}$. Vậy điểm $(t, g(t))$ nằm trong $\overline{B}(x, r)$. Phép chiếu lên trục $x$ không làm tăng độ dài, nên phần này của $G$ có độ dài ít nhất $\sqrt2 \, r$. Gộp lại, ta có
$$ \frac{\mathcal{H}^1(E \cap \overline{B}(x, r))}{2r} \ge \frac{2r + \sqrt2 \, r}{2r} = 1 + \frac{1}{\sqrt2} . $$
Vậy mật độ tại $x$ khác $1$, nếu nó tồn tại. Tập $C$ không đếm được, vì các dãy chữ số khác nhau trong $\{0, 3\}$ cho các số khác nhau. Vậy $D(E)$ không đếm được.
:::

::: solution exr:rcfb-lean
```lean
import Mathlib.Topology.MetricSpace.HausdorffDimension

open MeasureTheory MeasureTheory.Measure
open scoped NNReal ENNReal

variable {X Y : Type*} [MetricSpace X] [MetricSpace Y] [MeasurableSpace X] [BorelSpace X]
  [MeasurableSpace Y] [BorelSpace Y]

theorem image_null {K d : ℝ≥0} {f : X → Y} (hf : LipschitzWith K f) (s : Set X)
    (hd : dimH s < d) : μH[(d : ℝ)] (f '' s) = 0 := by
  have h0 : μH[(d : ℝ)] s = 0 := hausdorffMeasure_of_dimH_lt hd
  have h := hf.hausdorffMeasure_image_le d.coe_nonneg s
  rw [h0, mul_zero] at h
  exact le_antisymm h zero_le

theorem dim_image_le {K : ℝ≥0} {f : X → Y} (hf : LipschitzWith K f) (s : Set X) :
    dimH (f '' s) ≤ dimH s := by
  by_contra! h
  obtain ⟨d, h1, h2⟩ := ENNReal.lt_iff_exists_nnreal_btwn.mp h
  have h3 : μH[(d : ℝ)] (f '' s) = ⊤ := hausdorffMeasure_of_lt_dimH h2
  rw [image_null hf s h1] at h3
  exact ENNReal.zero_ne_top h3
```

Trong định lý thứ nhất, `h0` nói rằng `s` có độ đo `0` theo số chiều `d`. Định lý `hausdorffMeasure_image_le` của thư viện là @prop:haus-lipschitz: độ đo của ảnh không quá `K ^ d` lần độ đo của `s`. Trong định lý thứ hai, ta giả sử số chiều của ảnh lớn hơn. Khi đó có một số `d` nằm hẳn giữa hai số chiều. Ảnh có độ đo vô hạn theo số chiều `d`, vì `d` nhỏ hơn số chiều của nó, và có độ đo `0` theo định lý thứ nhất.

Độ đo của thư viện là độ đo của N6, không có nhân tử $\omega_s 2^{-s}$. Nhân tử này không ảnh hưởng đến việc một độ đo bằng $0$ hay vô hạn.
:::

::: solution exr:rcfb-inner
Ta gọi một ánh xạ Lipschitz $\gamma \colon [0, 1] \to E$ từ $x$ đến $y$ là *ngắn nhất* nếu hằng số của nó là $d_E(x, y)$. Theo @lem:rcfb-arcs, nó tồn tại với $x \ne y$.

1. Số $d_E(x, y)$ hữu hạn, và $|x - y| = |\gamma(1) - \gamma(0)| \le d_E(x, y)$. Vậy $d_E(x, y) = 0$ chỉ khi $x = y$. Đường cong đảo ngược $t \mapsto \gamma(1 - t)$ cho thấy $d_E(y, x) = d_E(x, y)$. Với bất đẳng thức tam giác, cho $\gamma$ là ngắn nhất từ $x$ đến $y$ và $\sigma$ là ngắn nhất từ $y$ đến $z$, với ba điểm khác nhau. Đặt $a = d_E(x, y)$ và $b = d_E(y, z)$. Đi dọc theo $\gamma$ trong thời gian $\frac{a}{a + b}$ rồi dọc theo $\sigma$ trong thời gian $\frac{b}{a + b}$. Cả hai phần có hằng số $a + b$. Vậy $d_E(x, z) \le a + b$. Nếu có hai điểm bằng nhau thì bất đẳng thức suy ra từ các khẳng định đầu tiên.

2. Theo phần 1, $d_E(x_j, x) \to 0$ kéo theo $|x_j - x| \to 0$. Với chiều ngược lại, giả sử $x_j \to x$ nhưng với một dãy con ta có $d_E(x_j, x) \ge \delta > 0$. Theo @thm:rcfb-continua, có một ánh xạ $\gamma$ từ $[0, 1]$ lên $E$ (toàn ánh) với hằng số $2L$. Viết $x_j = \gamma(t_j)$. Với một dãy con nữa ta có $t_j \to t$, và $\gamma(t) = \lim_j x_j = x$. Phần của $\gamma$ giữa $t_j$ và $t$, được kéo giãn thành $[0, 1]$, nối $x_j$ với $x$ và có hằng số $2L |t_j - t|$. Vậy $d_E(x_j, x) \le 2L |t_j - t| \to 0$, một mâu thuẫn.

3. Cho $\gamma$ là ngắn nhất từ $x$ đến $y$ với hằng số $\ell = d_E(x, y)$, và cho $0 \le s < t \le 1$. Phần của $\gamma$ trên $[s, t]$, được kéo giãn thành $[0, 1]$, có hằng số $\ell(t - s)$. Vậy $d_E(\gamma(s), \gamma(t)) \le \ell (t - s)$, và điều tương tự đúng trên $[0, s]$ và $[t, 1]$. Theo bất đẳng thức tam giác, ta có
$$ \ell \le d_E(x, \gamma(s)) + d_E(\gamma(s), \gamma(t)) + d_E(\gamma(t), y) \le \ell s + \ell (t - s) + \ell (1 - t) = \ell . $$
Vậy cả ba bất đẳng thức đều là đẳng thức.
:::
