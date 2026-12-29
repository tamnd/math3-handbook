---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/solutions.md
source_hash: "062b167f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dml-opening

1. $\operatorname{lcm}(4, 25) = 100$ và $\gcd(10, 100) = 10$. Ở vế kia, $\gcd(10, 4) = 2$, $\gcd(10, 25) = 5$ và $\operatorname{lcm}(2, 5) = 10$. Cả hai vế đều bằng 10.
2. Ở đây $x = \{\mathbf{0}\} \le U = z$. Vế trái là $\{\mathbf{0}\} + (W \cap U) = \{\mathbf{0}\}$. Vế phải là $(\{\mathbf{0}\} + W) \cap U = W \cap U = \{\mathbf{0}\}$.
3. Lấy $X = \{1\}$, $Z = \{1, 2\}$ và $Y = \{3\}$. Khi đó $X \cup (Y \cap Z) = \{1\} \cup \emptyset = \{1\}$, và $(X \cup Y) \cap Z = \{1, 3\} \cap \{1, 2\} = \{1\}$. Ở đây $X \cup Y = \{1, 3\}$ không phải là tập con của $Z$, nhưng luật vẫn đúng.
:::

::: answer chk:dml-operations

1. $(4 \vee 3) \wedge 6 = 12 \wedge 6 = 6$, và $4 \vee (3 \wedge 6) = 4 \vee 3 = 12$.
2. $\max(x, x) = x$, và $\max$ và $\min$ không phụ thuộc vào thứ tự của các đối số. Cả $\max(\max(x, y), z)$ lẫn $\max(x, \max(y, z))$ đều là số lớn nhất trong ba số, và tương tự với $\min$. Vì $\min(x, y) \le x$, ta được $\max(x, \min(x, y)) = x$, và đối ngẫu cũng vậy. Thứ tự là $x \le y$ khi và chỉ khi $\max(x, y) = y$, tức là thứ tự thông thường của $\mathbb{R}$.
3. Nó không phải là một dàn con, vì thiếu $2 \vee 3 = 6$. Theo thứ tự chia hết, nó là một dàn. Ở đó 1 nằm dưới mọi phần tử và 12 nằm trên mọi phần tử. Hai phần tử duy nhất không so sánh được, 2 và 3, có cận trên nhỏ nhất là 12 và cận dưới lớn nhất là 1 trong tập này. Nó là một hình vuông.
:::

::: answer chk:dml-closure

1. Mỗi $X$ nằm trong $\overline{X}$. Nếu $X \subseteq Y$ và $X \ne \emptyset$, thì $Y \ne \emptyset$ và $X \cup \{3\} \subseteq Y \cup \{3\}$. Nếu $X = \emptyset$, thì $\overline{X} = \emptyset \subseteq \overline{Y}$. Cuối cùng, $\overline{X}$ khác rỗng khi $X$ khác rỗng, và $\overline{X} \cup \{3\} = \overline{X}$, nên $\overline{\overline{X}} = \overline{X}$. Các tập đóng là $\emptyset$, $\{3\}$, $\{1, 3\}$, $\{2, 3\}$ và $\{1, 2, 3\}$. Dàn của chúng là một hình vuông có thêm một phần tử mới $\emptyset$ ở dưới cùng.
2. Có. Họ này chứa $\{1, 2, 3\}$, và giao mới duy nhất là $\{1\} \cap \{2\} = \emptyset$, mà tập này thuộc họ. Hội $\{1\} \vee \{2\}$ là phần tử nhỏ nhất của họ chứa $\{1, 2\}$, nên nó là $\{1, 2, 3\}$.
3. $4 \vee 3 = 12$, nên bao đóng là $\mathord{\downarrow} 12 = \{1, 2, 3, 4, 6, 12\}$, tức là toàn bộ $D_{12}$.
:::

::: answer chk:dml-modular

1. Đường thẳng $y$ không nằm trong $z$, nên $y \cap z = \{\mathbf{0}\}$ và vế trái là $x$. Mặt phẳng $x + y$ khác $z$, vì nó chứa $y$. Hai mặt phẳng khác nhau cùng đi qua $x$ cắt nhau theo $x$, nên vế phải cũng là $x$.
2. Mỗi tập con của một xích là một xích, nên một xích không có dàn con $N_5$ nào. Theo @thm:dml-pentagon, $C_3$ là dàn môđula.
3. $4 \wedge 6 = 2$ và $4 \vee 6 = 12$. Các đoạn là $[2, 4] = \{2, 4\}$ và $[6, 12] = \{6, 12\}$, và ánh xạ cho $2 \mapsto 6$ và $4 \mapsto 12$.
:::

::: answer chk:dml-distributive

1. $p \vee (q \wedge r) = p \vee \hat{0} = p$, và $(p \vee q) \wedge (p \vee r) = \hat{1} \wedge \hat{1} = \hat{1}$. Luật đối ngẫu cũng không đúng.
2. Không có phần tử nào như vậy. Dàn $D_{12}$ là dàn phân phối theo @exr:dml-divisors, nên một phần tử $a$ như vậy sẽ cho $4 = 2$ theo @cor:dml-cancellation.
3. Chỉ $N_5$ và $M_3$. Một dàn con có năm phần tử của một dàn có năm phần tử là toàn bộ dàn đó. Xích và hai hình vuông có thêm một phần tử mới ở trên cùng hoặc ở dưới cùng không đẳng cấu với $N_5$ hay $M_3$.
:::

::: answer chk:dml-semimodular

1. Các xích tối đại $\hat{0} < a < c < \hat{1}$ và $\hat{0} < b < \hat{1}$ có độ dài 3 và 2. Vậy $N_5$ không phân bậc, và Phần 1 của chứng minh nói rằng một dàn nửa môđula là phân bậc.
2. $x \wedge y = \hat{0}$ và $x \vee y = 12|34$. Các hạng cho $1 + 1 = 2 + 0$, một đẳng thức.
3. Có, vì $|X| + |Y| = |X \cup Y| + |X \cap Y|$. Điều này phù hợp với @cor:dml-both-sides, vì $B_n$ là dàn phân phối và do đó là dàn môđula.
:::

::: answer chk:dml-decompositions

1. Các phần tử bất khả quy đối với hội là các lũy thừa của số nguyên tố 2, 4, 3, 9. Phân tích không thừa của 36 là $\{4, 9\}$.
2. Chẳng hạn $\hat{1} = 12 \vee 23 \vee 34$ và $\hat{1} = 12 \vee 13 \vee 14$. Một tập nguyên tử có hội $\hat{1}$ khi các cặp của nó nối liền bốn điểm, và nó không thừa khi không bỏ được cặp nào. Một tập nguyên tử là một phân tích không thừa của $\hat{1}$ khi và chỉ khi các cặp của nó lập thành một cây trên bốn điểm, và mỗi cây như vậy có 3 cạnh. Vậy cả hai phân tích đều có 3 hạng tử. @thm:dml-kurosh-ore không áp dụng được ở đây, vì $\Pi_4$ không phải là dàn môđula.
3. Trong $D_{30}$, mỗi $d$ có phần bù $30/d$. Trong $D_{12}$, 1 và 12 là phần bù của nhau, và 3 và 4 cũng vậy. Các phần tử 2 và 6 không có phần bù: một $y$ với $\gcd(2, y) = 1$ là 1 hoặc 3, và $\operatorname{lcm}(2, 1) = 2$, $\operatorname{lcm}(2, 3) = 6$. Với 6, chỉ $y = 1$ thỏa mãn $\gcd(6, y) = 1$.
:::

::: answer chk:dml-free

1. $x \wedge (y \vee xz) = xy \vee xz$, theo luật phân phối và $x \wedge x = x$.
2. Trong các tập trên của hình lập phương, một dạng chuẩn nằm dưới $X_1$ khi và chỉ khi mỗi tập trong phản xích của nó chứa $x$, vì $\chi_S \in X_1$ khi và chỉ khi $1 \in S$. Vậy các phần tử nằm dưới $x$ là $xyz$, $xy$, $xz$, $xy \vee xz$ và chính $x$.
3. Sáu phần tử $xy$, $xz$, $yz$, $x$, $y$, $z$. Một phản xích có từ hai tập trở lên cho một hội của các phần tử nhỏ hơn, và $xyz$ là phần tử nhỏ nhất. Dưới $xy$ chỉ có $xyz$. Dưới $x$ có $xyz$, $xy$, $xz$ và $xy \vee xz$, và hội của hai phần tử bất kỳ trong số đó nằm dưới hoặc bằng $xy \vee xz < x$.
:::

::: solution exr:dml-five-distributive
Xích có năm phần tử và hai hình vuông có thêm một phần tử mới ở trên cùng hoặc ở dưới cùng là các dàn phân phối, còn $N_5$ và $M_3$ thì không. Một dàn con đẳng cấu với $N_5$ hoặc $M_3$ có năm phần tử, nên trong một dàn có năm phần tử, nó là toàn bộ dàn đó. Xích và hai hình vuông không đẳng cấu với $N_5$ hay $M_3$. Xích không có cặp phần tử nào không so sánh được, và mỗi hình vuông có đúng một cặp như vậy. Nhưng $N_5$ có hai cặp như vậy và $M_3$ có ba cặp. Vậy theo @thm:dml-diamond, ba dàn này là dàn phân phối. Các dàn $N_5$ và $M_3$ thì không, theo Bước 1 của chứng minh của @thm:dml-diamond.
:::

::: solution exr:dml-chain
Trong một xích, $x \vee y = \max(x, y)$ và $x \wedge y = \min(x, y)$. Nếu $x \le y$ hoặc $x \le z$, giả sử $x \le y$, thì $x \wedge (y \vee z) = x$, và $(x \wedge y) \vee (x \wedge z) = x \vee (x \wedge z) = x$. Trường hợp $x \le z$ cũng vậy, với $y$ và $z$ đổi chỗ cho nhau. Nếu không, thì $y < x$ và $z < x$. Khi đó $y \vee z = \max(y, z) < x$, và cả hai vế đều là $y \vee z$. Các trường hợp này bao gồm mọi thứ tự của $x$, $y$, $z$.

Bằng @thm:dml-diamond: mỗi tập con của một xích là một xích, và cả $N_5$ lẫn $M_3$ đều không phải là xích. Vậy một xích không có dàn con $N_5$ hay $M_3$ nào.
:::

::: solution exr:dml-divisors
Cho $n = p_1^{e_1} \cdots p_r^{e_r}$. Ánh xạ $d \mapsto (a_1, \dots, a_r)$, trong đó $p_i^{a_i}$ là lũy thừa của $p_i$ trong $d$, là một song ánh từ $D_n$ lên $C_{e_1} \times \dots \times C_{e_r}$. Nó bảo toàn thứ tự theo cả hai chiều, vì $d \mid d'$ khi và chỉ khi mỗi số mũ của $d$ nhiều nhất bằng số mũ tương ứng của $d'$. Vậy nó là một đẳng cấu dàn. Mỗi xích $C_{e_i}$ là dàn phân phối theo @exr:dml-chain. Trong một tích, các phép toán tác động theo từng tọa độ, nên luật đúng ở mỗi tọa độ và do đó đúng trong tích. Một đẳng cấu chuyển luật sang $D_n$. Với $n = 1$, dàn có một phần tử, và luật đúng.
:::

::: solution exr:dml-m3-modular
Cho $x \le z$. Nếu $x = z$, cả hai vế đều là $x$: $x \vee (y \wedge x) = x$ và $(x \vee y) \wedge x = x$ theo luật hấp thụ. Nếu $x < z$, thì trong $M_3$ hoặc $x = \hat{0}$ hoặc $z = \hat{1}$, vì hai phần tử ở giữa không so sánh được. Với $x = \hat{0}$, cả hai vế đều là $y \wedge z$. Với $z = \hat{1}$, cả hai vế đều là $x \vee y$. Vậy chỉ các cặp với $x = z$, với $x = \hat{0}$ và với $z = \hat{1}$ cần kiểm tra, và trong mỗi trường hợp hai vế bằng nhau.
:::

::: solution exr:dml-n5-complements
Phần bù của $\hat{0}$ chỉ là $\hat{1}$, và ngược lại. Với $a$, các phần tử $y$ có $a \wedge y = \hat{0}$ là $\hat{0}$ và $b$, và chỉ $b$ thỏa mãn $a \vee b = \hat{1}$. Theo cùng cách, $c$ chỉ có phần bù $b$. Với $b$, các phần tử $y$ có $b \wedge y = \hat{0}$ là $\hat{0}$, $a$ và $c$, và $a \vee b = c \vee b = \hat{1}$. Vậy $b$ có hai phần bù $a$ và $c$, và $N_5$ là dàn có phần bù. Theo @cor:dml-cancellation, trong một dàn phân phối mỗi phần tử có nhiều nhất một phần bù. Vậy $N_5$ không phải là dàn phân phối.
:::

::: solution exr:dml-sublattice
1. Một dàn con $S$ dùng các phép toán của $L$. Vậy với $x, y, z \in S$, hai vế của @eq:dml-distributive được tính trong $L$, và ở đó chúng bằng nhau.
2. Với $x, y \in L$, ta có $f(x) \vee f(y) = f(x \vee y) \in f(L)$, và tương tự với giao, nên $f(L)$ là một dàn con. Với $u = f(x)$, $v = f(y)$, $w = f(z)$,

    $$ u \wedge (v \vee w) = f(x \wedge (y \vee z)) = f((x \wedge y) \vee (x \wedge z)) = (u \wedge v) \vee (u \wedge w) . $$

3. Tập $S = \{\emptyset, \{1\}, \{2\}, \{3\}, \{1, 2, 3\}\}$ của @pit:dml-subset-lattice là một hình thoi $M_3$ theo thứ tự của $B_3$, nên nó không phải là dàn phân phối. Điều này không mâu thuẫn với phần 1, vì $S$ không phải là một dàn con: hội của $\{1\}$ và $\{2\}$ trong $S$ là $\{1, 2, 3\}$, không phải hội $\{1, 2\}$ của $B_3$.
:::

::: solution exr:dml-median
1. Mỗi phần tử trong $x \wedge y$, $y \wedge z$, $z \wedge x$ nằm dưới mỗi phần tử trong $x \vee y$, $y \vee z$, $z \vee x$. Chẳng hạn $x \wedge y \le y \le y \vee z$. Vậy $m \le m'$.
2. Theo luật đối ngẫu của @prop:dml-two-laws, $(y \vee x) \wedge (y \vee z) = y \vee (x \wedge z)$. Khi đó luật thứ nhất cho

    $$ \begin{aligned} m' &= \bigl( y \vee (x \wedge z) \bigr) \wedge (z \vee x) = \bigl( y \wedge (z \vee x) \bigr) \vee (x \wedge z) \\ &= (y \wedge z) \vee (y \wedge x) \vee (x \wedge z) = m , \end{aligned} $$

    trong đó bước ở giữa dùng $(x \wedge z) \wedge (z \vee x) = x \wedge z$.
3. Trong $M_3$ với các phần tử ở giữa $p$, $q$, $r$, mọi giao của hai phần tử đều là $\hat{0}$ và mọi hội của hai phần tử đều là $\hat{1}$, nên $m = \hat{0}$ và $m' = \hat{1}$. Trong $N_5$, $m = \hat{0} \vee \hat{0} \vee a = a$ và $m' = \hat{1} \wedge \hat{1} \wedge c = c$. Nếu $L$ không phải là dàn phân phối, thì theo @thm:dml-diamond nó có một dàn con $N_5$ hoặc $M_3$, và ba phần tử đó cho $m \ne m'$ trong $L$. Cùng với phần 2, điều này chứng minh khẳng định.
:::

::: solution exr:dml-affine-plane
1. Mặt phẳng thuộc $L$. Hai đường thẳng khác nhau cắt nhau tại một điểm hoặc tại $\emptyset$, một điểm và một đường thẳng cắt nhau tại điểm đó hoặc tại $\emptyset$, và hai điểm cắt nhau tại $\emptyset$. Vậy $L$ đóng đối với phép giao, và nó có $1 + 4 + 6 + 1 = 12$ phần tử. Giao là $\cap$. Hội của hai điểm khác nhau là đường thẳng đi qua chúng. Hội của một điểm và một đường thẳng không chứa điểm đó là mặt phẳng. Hội của hai đường thẳng khác nhau cũng vậy, vì không phần tử nào của $L$ có ba điểm.
2. Mỗi xích tối đại là $\emptyset$, một điểm, một đường thẳng, mặt phẳng, có độ dài 3. Vậy $L$ phân bậc, với các hạng 0, 1, 2, 3. Với $x$, $y$ so sánh được, hai vế của @eq:dml-rank-inequality bằng nhau. Với hai điểm, $1 + 1 = 2 + 0$. Với một điểm và một đường thẳng không chứa điểm đó, $1 + 2 = 3 + 0$. Với hai đường thẳng có một điểm chung, $2 + 2 = 3 + 1$. Với hai đường thẳng không có điểm chung, $2 + 2 > 3 + 0$. Vậy bất đẳng thức đúng, và $L$ là dàn nửa môđula theo @thm:dml-semimodular.
3. Các đường thẳng $\ell = \{00, 10\}$ và $\ell' = \{01, 11\}$ cho $2 + 2 > 3 + 0$. Các phần tử $\emptyset < \{00\} < \ell < \mathbb{F}_2^2$ và $\ell'$ lập thành một ngũ giác: $\{00\} \wedge \ell' = \ell \wedge \ell' = \emptyset$, và $\{00\} \vee \ell' = \ell \vee \ell' = \mathbb{F}_2^2$.
:::

::: solution exr:dml-n5-semimodular
1. Lấy $x = b$ và $y = a$. Khi đó $x \wedge y = \hat{0} \lessdot b$, nhưng $x \vee y = \hat{1}$ và $a < c < \hat{1}$, nên $\hat{1}$ không phủ $a$.
2. Ánh xạ $\hat{0} \mapsto \hat{1}$, $a \mapsto c$, $c \mapsto a$, $b \mapsto b$, $\hat{1} \mapsto \hat{0}$ đảo ngược thứ tự của $N_5$, nên nó là một đẳng cấu từ $N_5$ lên đối ngẫu của nó. Khi đó đối ngẫu không phải là dàn nửa môđula, nghĩa là $N_5$ không phải là dàn nửa môđula dưới.
3. Lấy $\hat{0}$, hai nguyên tử $a$ và $b$, ba phần tử hạng 2 là $a \vee b$, $a^{+}$ và $b^{+}$, trong đó $a^{+}$ chỉ phủ $a$ và $b^{+}$ chỉ phủ $b$, và $\hat{1}$ nằm trên mọi phần tử. Mỗi xích tối đại có độ dài 3. Các cặp không so sánh được cho $1 + 1 = 2 + 0$ với $a, b$; $1 + 2 = 3 + 0$ với $a, b^{+}$ và với $b, a^{+}$; $2 + 2 = 3 + 1$ với $a^{+}, a \vee b$ và với $b^{+}, a \vee b$; và $2 + 2 > 3 + 0$ với $a^{+}, b^{+}$. Vậy dàn này là dàn nửa môđula theo @thm:dml-semimodular và không phải là dàn môđula theo @cor:dml-both-sides.
:::

::: solution exr:dml-closure-count
1. Một họ các tập con của một tập hữu hạn là họ hữu hạn. Vậy giao của một họ con khác rỗng là giao của hữu hạn tập, và ta có thể tính nó bằng các phép giao của hai tập.
2. Viết $A = \{2, 3\}$, $B = \{1, 3\}$, $C = \{1, 2\}$. Hai tập bất kỳ trong ba tập này cắt nhau tại một điểm, và hai tập một điểm khác nhau cắt nhau tại $\emptyset$.

    - Không có cặp nào. Các tập một điểm trong $\mathcal{C}$ cho một tập điểm $S$ bất kỳ. Nếu $|S| \le 1$, tập $\emptyset$ có thể thuộc hoặc không thuộc họ, điều này cho $2 + 3 \cdot 2 = 8$ hệ. Nếu $|S| \ge 2$, thì $\emptyset$ phải thuộc họ, điều này cho 4 hệ. Tổng cộng 12.
    - Một cặp, chẳng hạn $C$. Nếu $3 \in S$, thì $\{3\} \cap C = \emptyset$ phải thuộc họ. Nếu $|S| \ge 2$, thì $\emptyset$ cũng phải thuộc họ. Vậy $\emptyset$ chỉ tự do khi $S = \emptyset$, $\{1\}$, $\{2\}$. Điều này cho $3 \cdot 2 + 5 = 11$, và $3 \cdot 11 = 33$ với ba cặp.
    - Hai cặp, chẳng hạn $B$ và $C$. Khi đó $B \cap C = \{1\}$ phải thuộc họ. Với $S = \{1\}$, tập $\emptyset$ tự do, và với ba tập $S$ lớn hơn, nó phải thuộc họ. Điều này cho 5, và 15 với ba cách chọn.
    - Ba cặp. Khi đó mọi tập một điểm và $\emptyset$ đều thuộc họ, và $\mathcal{C}$ chứa cả 8 tập con. Điều này cho 1.

    Tổng số là $12 + 33 + 15 + 1 = 61$. Phép thử `TestClosureSystems` của `examples/D13/lattice` đếm được cùng số đó.
3. Một dàn đẳng cấu với $B_3$ có 8 phần tử, nên chỉ họ gồm mọi tập con cho $B_3$. Một họ là một xích các tập khi và chỉ khi dàn của nó là một xích. Một xích có bốn phần tử chứa $\{1, 2, 3\}$ và ba tập con thực sự có kích thước 0, 1, 2, tập trước nằm trong tập sau. Có $3 \cdot 2 = 6$ xích như vậy, và mỗi xích là một hệ tập đóng.
:::

::: solution exr:dml-convex
1. Giao của hai tập lồi là tập lồi: $\{i, \dots, j\} \cap \{k, \dots, l\}$ là $\{\max(i, k), \dots, \min(j, l)\}$ hoặc là tập rỗng. Tập $E$ là tập lồi. Có $n(n + 1)/2$ cặp $i \le j$, và một tập rỗng. Hội của hai tập lồi khác rỗng là tập lồi nhỏ nhất chứa cả hai, tức là $\{\min, \dots, \max\}$ của hợp của chúng. Tập rỗng là phần tử nhỏ nhất.
2. $\{i, \dots, j\} = \{i\} \vee \{j\}$, và $\emptyset$ là hội rỗng, nên dàn này là dàn nguyên tử. Các phần tử phủ một tập lồi $x \ne E$ chính là các tập lồi có thêm một điểm, nên mỗi xích tối đại thêm một điểm ở mỗi bước, từ $\emptyset$ đến $E$. Vậy dàn này phân bậc với hạng $n$, và $\rho(x) = |x|$.
3. Nếu $x \cap y \ne \emptyset$, thì $x \cup y$ là tập lồi, nên $x \vee y = x \cup y$ và $x \wedge y = x \cap y$, và hai vế bằng nhau. Nếu $x \cap y = \emptyset$, thì $\rho(x \wedge y) = 0$ và $x \vee y \supseteq x \cup y$, nên $\rho(x \vee y) \ge \rho(x) + \rho(y)$. Như trong chứng minh của @cor:dml-both-sides, đối ngẫu có hàm hạng $n - \rho$, và bất đẳng thức này là @eq:dml-rank-inequality cho đối ngẫu. Vậy đối ngẫu là dàn nửa môđula theo @thm:dml-semimodular. Với $n \ge 3$, các tập $x = \{1\}$ và $y = \{3\}$ cho $1 + 1 < 3 + 0$, nên dàn này không phải là dàn nửa môđula.
4. Một phần bù $y$ của $\{2\}$ thỏa mãn $2 \notin y$ và $\{2\} \vee y = E$, nên $y$ chứa 1 và $n$. Một tập lồi chứa 1 và $n$ thì chứa 2. Vậy không có phần bù nào. Dàn này là dàn nguyên tử nhưng không phải là dàn có phần bù. Điều này không mâu thuẫn với @prop:dml-atomistic, vì dàn này không phải là dàn nửa môđula, và do đó không phải là dàn môđula.
:::

::: solution exr:dml-count
Chương trình in ra các số đếm sau với $n = 1, \dots, 7$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| dàn | 1 | 1 | 1 | 2 | 5 | 15 | 53 |
| phân phối | 1 | 1 | 1 | 2 | 3 | 5 | 8 |
| môđula | 1 | 1 | 1 | 2 | 4 | 8 | 16 |
| nửa môđula | 1 | 1 | 1 | 2 | 4 | 8 | 17 |

`All` liệt kê các thứ tự trên các phần tử nằm giữa $\hat{0}$ và $\hat{1}$, giữ lại các thứ tự cho một dàn, và giữ lại một dàn từ mỗi lớp đẳng cấu. Bằng tay: một dàn có bốn phần tử có hai phần tử ở giữa, và hai phần tử này so sánh được hoặc không. Điều này cho xích $C_3$ và hình vuông $B_2$, cả hai đều là dàn phân phối. Năm dàn có năm phần tử là các dàn của @ex:dml-five-lattices. Ba dàn là dàn phân phối theo @exr:dml-five-distributive, $M_3$ là dàn môđula nhưng không phải là dàn phân phối, và $N_5$ không phải là dàn nửa môđula theo @exr:dml-n5-semimodular. Vậy các số đếm với $n = 5$ là 3, 4 và 4, như chương trình cho biết. Dàn nửa môđula duy nhất có 7 phần tử mà không phải là dàn môđula là dàn của @exr:dml-n5-semimodular.
:::

::: solution exr:dml-lean
Chứng minh thứ nhất dùng luật phân phối của hội đối với giao, `sup_inf_left`, rồi dùng $x \sqcup z = z$, tức là `sup_eq_right.mpr h`. Chứng minh thứ hai áp dụng kết quả thứ nhất cho các số tự nhiên, trong đó $\sqcup$ là $\max$ và $\sqcap$ là $\min$. Với các ước của một số, số mũ của một số nguyên tố $p$ trong $\gcd$ và $\operatorname{lcm}$ là $\min$ và $\max$ của các số mũ, như trong @sec:dml-opening. Vậy đây là luật môđula cho $p^a$, $p^b$, $p^c$.

```lean
import Mathlib

theorem modular_of_distrib {α : Type*} [DistribLattice α] {x z : α} (y : α) (h : x ≤ z) :
    x ⊔ (y ⊓ z) = (x ⊔ y) ⊓ z := by
  rw [sup_inf_left, sup_eq_right.mpr h]

example (a b c : ℕ) (h : a ≤ c) : max a (min b c) = min (max a b) c :=
  modular_of_distrib b h
```
:::

::: solution exr:dml-chains-length
1. Các phần tử $d_i \vee c_1$ tăng theo $i$, và chúng nằm trong $[c_1, \hat{1}]$. Giả sử $d_i \vee c_1 = d_{i+1} \vee c_1$. Nếu $c_1 \le d_i$, thì điều này nói rằng $d_i = d_{i+1}$, mà điều này sai. Vậy $c_1 \not\le d_i$, và khi đó $c_1 \wedge d_i = \hat{0}$, vì $c_1$ là một nguyên tử. Điều kiện về quan hệ phủ, dùng cho $c_1$ và $d_i$, cho $d_i \lessdot d_i \vee c_1$. Bây giờ $d_i < d_{i+1} \le d_{i+1} \vee c_1 = d_i \vee c_1$, nên $d_{i+1} = d_i \vee c_1$, và $c_1 \le d_{i+1}$. Vậy $i$ là chỉ số cuối cùng với $c_1 \not\le d_i$. Có nhiều nhất một chỉ số như vậy.
2. Với $n = 0$, dàn có một phần tử. Cho $n \ge 1$. Đoạn $[c_1, \hat{1}]$ là dàn nửa môđula, vì nó có cùng các hội, các giao và các quan hệ phủ, và $c_1 \lessdot \dots \lessdot c_n$ là một xích tối đại có độ dài $n - 1$ trong đoạn đó. Theo giả thiết quy nạp, mỗi xích của $[c_1, \hat{1}]$ có nhiều nhất $n$ phần tử. Cho $d_0 < \dots < d_m$ là một xích hữu hạn của $L$. Theo phần 1, các phần tử $d_i \vee c_1$ lập thành một xích trong $[c_1, \hat{1}]$ có ít nhất $m$ phần tử khác nhau. Vậy $m \le n$, và xích có nhiều nhất $n + 1$ phần tử. Một xích vô hạn sẽ có một phần hữu hạn gồm $n + 2$ phần tử, nên không có xích vô hạn.
3. Cho $D$ là một xích tối đại. Theo phần 2, nó hữu hạn, với độ dài $m \le n$. Nó chứa $\hat{0}$ và $\hat{1}$, và mỗi bước của $D$ là một quan hệ phủ, vì $D$ là tối đại. Vậy phần 2 áp dụng được với $D$ thay cho xích $c_0, \dots, c_n$, và cho $n \le m$. Vậy $m = n$.
:::

::: solution exr:dml-two-chains
1. Mỗi phần tử của dàn con được sinh ra là giá trị của một biểu thức theo hữu hạn phần tử của $C \cup D$. Lấy ba phần tử của dàn con đó, và các tập hữu hạn $C_0 \subseteq C$ và $D_0 \subseteq D$ gồm các phần tử mà các biểu thức của chúng dùng. Gọi $o$ là giao và $i$ là hội của $C_0 \cup D_0$. Khi đó $C_0 \cup \{o, i\}$ và $D_0 \cup \{o, i\}$ là các xích hữu hạn có chung hai đầu mút $o$ và $i$. Ba phần tử đó nằm trong dàn con mà hai xích này sinh ra. Nếu dàn con đó là dàn phân phối, thì luật đúng với ba phần tử đó.
2. Với $p = 1$, khẳng định là $c_0 \vee (c_1 \wedge \delta_1) = c_1 \wedge (c_0 \vee \delta_1)$, tức là luật môđula cho $c_0 \le c_1$. Cho $p \ge 2$, và gọi $A$ và $c_{p-1} \wedge B$ là hai vế với $p - 1$, nên theo giả thiết quy nạp $A = c_{p-1} \wedge B$ với $B = \bigwedge_{s < p} (c_{s-1} \vee \delta_s)$. Vế trái với $p$ là $A \vee (c_p \wedge \delta_p)$. Vì $A \le c_{p-1} \le c_p$, luật môđula cho $A \vee (\delta_p \wedge c_p) = (A \vee \delta_p) \wedge c_p$. Vì $\delta_p \le \delta_s \le c_{s-1} \vee \delta_s$ với $s < p$, ta có $\delta_p \le B$, và luật môđula cho

    $$ A \vee \delta_p = \delta_p \vee (c_{p-1} \wedge B) = (\delta_p \vee c_{p-1}) \wedge B . $$

    Vậy vế trái với $p$ là $c_p \wedge (c_{p-1} \vee \delta_p) \wedge B$, chính là vế phải với $p$.
3. Lấy max và min theo từng điểm của hai hàm không tăng, ta được các hàm không tăng. Vậy $H$ là một dàn con của tích của $p$ xích $\{0, \dots, q\}$, và nó là dàn phân phối theo @exr:dml-chain và @exr:dml-sublattice. Cho $h, h' \in H$, và đặt $\delta_s = d_{h(s)}$ và $\delta'_s = d_{h'(s)}$. Vì $D$ là một xích, $d_{\max(h(s), h'(s))} = \delta_s \vee \delta'_s$, và vì $\delta_s$ và $\delta'_s$ so sánh được, $c_s \wedge (\delta_s \vee \delta'_s) = (c_s \wedge \delta_s) \vee (c_s \wedge \delta'_s)$. Vậy vế trái của @eq:dml-staircase cho $\varphi(h \vee h') = \varphi(h) \vee \varphi(h')$. Theo cùng cách, vế phải cho $\varphi(h \wedge h') = \varphi(h) \wedge \varphi(h')$. Với $1 \le s \le p$, đặt $h(r) = q$ với $r \le s$ và $h(r) = 0$ với $r > s$. Khi đó $\varphi(h) = c_0 \vee c_1 \vee \dots \vee c_s \vee o = c_s$. Hàm $h = 0$ cho $c_0$. Với $0 \le t \le q$, hàm hằng $h = t$ cho $\varphi(h) = c_0 \vee (c_p \wedge d_t) = o \vee d_t = d_t$, vì các hạng tử $c_s \wedge d_t$ tăng theo $s$.
4. Theo @exr:dml-sublattice, $\varphi(H)$ là một dàn con phân phối của $L$. Nó chứa cả hai xích, nên nó chứa dàn con mà hai xích sinh ra. Khi đó dàn con này là dàn phân phối theo @exr:dml-sublattice.
:::

::: solution exr:dml-relative
Cho $x \le z \le y$. Tập các $w \in [x, y]$ với $z \wedge w = x$ chứa $x$, và $L$ hữu hạn, nên tập đó có một phần tử tối đại $w$. Giả sử $z \vee w < y$. Vì $y$ là một hội của các nguyên tử, có một nguyên tử $p \le y$ với $p \not\le z \vee w$. Khi đó $p \not\le w$, nên $w \wedge p = \hat{0} \lessdot p$, và điều kiện về quan hệ phủ cho $w \lessdot w \vee p$. Đặt $u = z \wedge (w \vee p)$. Khi đó $x = z \wedge w \le u$. Nếu $u \le w$, thì $u \le z \wedge w = x$, nên $u = x$. Nếu $u \not\le w$, thì $w < w \vee u \le w \vee p$, nên $w \vee u = w \vee p$, vì $w \vee p$ phủ $w$. Khi đó $p \le w \vee u \le w \vee z$, mà điều này sai. Vậy $z \wedge (w \vee p) = x$. Vì $w \vee p \le y$, phần tử $w \vee p$ thuộc $[x, y]$ và lớn hơn $w$, trái với cách chọn $w$. Vậy $z \vee w = y$, và $w$ là một phần bù của $z$ trong $[x, y]$.
:::

::: solution exr:dml-dilworth
1. Nếu $g(x) = 0$ với mọi $x$, lấy một hàng tối tiểu $j$ với $c_j \ne 0$. Khi đó $g(j) = c_j + \sum_{j' < j} c_{j'} = c_j \ne 0$, mà điều này sai. Vậy mọi $c_j$ đều bằng 0.
2. Nếu $j \le a$, thì $j \vee a = a$. Nếu không, thì $j \in \operatorname{Irr}(L)$, và $j$ phủ đúng một phần tử $j_*$. Mỗi $y < j$ thỏa mãn $y \le j_*$, nên $j \wedge a \le j_*$. Theo @thm:dml-transposition, $y \mapsto y \vee a$ là một đẳng cấu từ $[j \wedge a, j]$ lên $[a, j \vee a]$. Trong $[j \wedge a, j]$, phần tử $j$ phủ đúng một phần tử, nên trong $[a, j \vee a]$, phần tử $j \vee a$ phủ đúng một phần tử. Mọi phần tử mà $j \vee a$ phủ trong $[a, \hat{1}]$ đều nằm trong $[a, j \vee a]$. Vậy $j \vee a \in \operatorname{Irr}([a, \hat{1}])$. Các phần tử phủ một phần tử $x \ge a$ nào đó cũng $\ge a$, nên một phần tử $x \ge a$ bị phủ bởi đúng một phần tử trong $L$ khi và chỉ khi nó bị phủ bởi đúng một phần tử trong $[a, \hat{1}]$. Điều này cho $M([a, \hat{1}]) = M(L) \cap [a, \hat{1}]$.
3. Với $x \ge a$, hàng $j$ thỏa mãn $j \le x$ khi và chỉ khi $j \vee a \le x$. Vậy trên $[a, \hat{1}]$ ta có $g(x) = \sum_{k \le x} c'_k$, trong đó $k$ chạy trên $\operatorname{Irr}([a, \hat{1}]) \cup \{a\}$ và $c'_k$ là tổng của các $c_j$ với $j \vee a = k$. Hàm $g$ này bằng không trên $M([a, \hat{1}]) \cup \{\hat{1}\}$ theo phần 2. Đoạn này là một dàn môđula có ít phần tử hơn, nên theo giả thiết quy nạp và phần 1, mọi $c'_k$ đều bằng 0, và $g = 0$ trên $[a, \hat{1}]$. Mỗi $x \ne \hat{0}$ nằm trên một nguyên tử. Phép quy nạp bắt đầu với $|L| = 1$, khi hàng duy nhất và cột duy nhất là $\hat{0} = \hat{1}$.
4. Nếu $L$ có một nguyên tử, thì $\hat{0}$ bị phủ bởi đúng một phần tử, nên $\hat{0} \in M(L)$ và $g(\hat{0}) = 0$ theo giả thiết. Nếu $L$ có hai nguyên tử $a \ne b$, đặt $z = a \vee b$. Theo @cor:dml-both-sides, $\rho(z) = 2$, nên các phần tử nằm dưới $z$ là $\hat{0}$, $t \ge 2$ nguyên tử $p \le z$, và $z$. Phần tử $z$ phủ ít nhất hai nguyên tử, nên nó không phải là một hàng. Phần 3 cho $0 = g(p) = c_{\hat{0}} + c_p$ với mỗi nguyên tử trong $t$ nguyên tử đó, và $0 = g(z) = c_{\hat{0}} + \sum_p c_p = (1 - t) c_{\hat{0}}$. Vậy $c_{\hat{0}} = 0$. Nếu $L$ có một phần tử, thì phần 3 đã xét trường hợp này.
5. Theo các phần 1 đến 4, $|\operatorname{Irr}(L)| + 1$ hàng của $A$ là các vectơ độc lập tuyến tính trong một không gian có số chiều $|M(L)| + 1$. Vậy $|\operatorname{Irr}(L)| \le |M(L)|$. Đối ngẫu của $L$ là dàn môđula, và các phần tử bất khả quy đối với hội của nó là các phần tử bất khả quy đối với giao của $L$. Vậy cũng có $|M(L)| \le |\operatorname{Irr}(L)|$. Phép thử `TestDilworth` của `examples/D13/lattice` kiểm tra hạng của $A$ và phát biểu tổng quát của Dilworth trên mọi dàn môđula có nhiều nhất 7 phần tử.
:::
