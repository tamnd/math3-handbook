---
title: "Các miền bị chặn và bất biến beta"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/07-zsl-beta.md
source_hash: "20ead78e"
translator: agent
reviewed_by: ""
---

Một sắp xếp tâm không có miền bị chặn nào. Cắt nó bằng một mặt phẳng afin không đi qua $0$, thì các miền bị chặn xuất hiện. Mục này chỉ ra rằng số các miền đó chỉ phụ thuộc vào matroid của các vectơ pháp tuyến. Số đó là bất biến beta của matroid.

## Bất biến

::: definition def:zsl-beta (Bất biến beta) {lean="none: Mathlib has `Polynomial.derivative` and `Matroid`, but no characteristic polynomial of a matroid; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $M$ là một matroid hạng $r$ trên một tập hữu hạn $E$, với đa thức đặc trưng $\chi(M, t)$ của @def:glt-characteristic. **Bất biến beta của matroid** $M$ là
$$ \beta(M) = (-1)^{r-1} \, \chi'(M, 1) , $$ {#eq:zsl-beta}
trong đó $\chi'(M, t)$ là đạo hàm của $\chi(M, t)$ theo $t$.
:::

Các bài giảng của Stanley gọi nó là bất biến beta Crapo [@stanley2007, Lecture 4, Exercise 22]. Lấy đạo hàm của @eq:glt-subsets và đặt $t = 1$. Mỗi hạng tử có $r(A) = r$ chứa thừa số $r - r(A) = 0$, nên
$$ \chi'(M, 1) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \bigl( r - r(A) \bigr) = r \sum_{A \subseteq E} (-1)^{\lvert A \rvert} - \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, r(A) . $$
Nếu $E \neq \emptyset$, thì tổng thứ nhất bằng $0$, vì số tập con của $E$ có kích thước chẵn bằng số tập con có kích thước lẻ. Nếu $E = \emptyset$, thì $r = 0$. Trong cả hai trường hợp, ta có
$$ \beta(M) = (-1)^{r} \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, r(A) . $$ {#eq:zsl-beta-sum}

Ba trường hợp đặc biệt sau suy ra từ @eq:zsl-beta-sum.

- Matroid rỗng có $\beta = 0$, vì hạng tử duy nhất của nó là $r(\emptyset) = 0$.
- Một matroid có phần tử khuyên có $\chi(M, t) = 0$ theo @def:glt-characteristic, nên $\beta(M) = 0$. Ví dụ, matroid gồm một phần tử khuyên có $\beta = 0$.
- Matroid gồm một phần tử đối khuyên, tức là $U_{1,1}$ trên $\{e\}$ với $r(\{e\}) = 1$, có $\chi = t - 1$ và $\beta = (-1)^0 \cdot 1 = 1$.

Với $M(K_4)$, @eq:glt-k4-poly cho $\chi = t^3 - 6t^2 + 11t - 6$, nên $\chi'(1) = 3 - 12 + 11 = 2$, và $r = 3$ cho $\beta(M(K_4)) = 2$. Theo cùng cách đó, @prop:glt-chromatic cho $\chi(M(K_n), t) = (t - 1)(t - 2) \cdots (t - n + 1)$ với $n \ge 2$. Quy tắc đạo hàm của tích tại $t = 1$ chỉ để lại hạng tử không chứa thừa số $t - 1$. Vậy $\chi'(1) = (-1)(-2) \cdots (-(n - 2))$, và $\beta(M(K_n)) = (n - 2)!$.

## Xóa, co và liên thông

::: theorem thm:zsl-beta (Các tính chất của bất biến beta) {lean="none: Mathlib has `Matroid.delete` and `Matroid.contract`, but no beta invariant; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $M$ là một matroid trên một tập hữu hạn $E$.

1. Nếu $e \in E$ không là phần tử khuyên và cũng không là phần tử đối khuyên, thì $\beta(M) = \beta(M \setminus e) + \beta(M / e)$.
2. Nếu $M = M_1 \oplus M_2$, trong đó các tập nền $E_1$ và $E_2$ đều khác rỗng, thì $\beta(M) = 0$.
3. $\beta(M) \ge 0$. Hơn nữa, $\beta(M) > 0$ khi và chỉ khi $M$ liên thông, $E \neq \emptyset$, và $M$ không có phần tử khuyên.
:::

Vậy $\beta(M) > 0$ khi và chỉ khi $M$ liên thông và có ít nhất hai phần tử, hoặc $M$ gồm một phần tử đối khuyên. Theo phần 4 của @prop:mdm-components, một matroid liên thông có ít nhất hai phần tử thì không có phần tử khuyên.

::: proof
Với một matroid $N$ có hàm hạng $r_N$, viết $S(N) = \sum_{A} (-1)^{\lvert A \rvert} r_N(A)$, trong đó $A$ chạy trên các tập con của tập nền của $N$. Khi đó @eq:zsl-beta-sum nói rằng $\beta(N) = (-1)^{r(N)} S(N)$.

Phần 1. Đặt $r = r(E)$. Vì $e$ không là phần tử đối khuyên, ta có $r(E \setminus \{e\}) = r$, nên $M \setminus e$ có hạng $r$. Vì $e$ không là phần tử khuyên, ta có $r(\{e\}) = 1$, và @eq:mdm-contraction-rank cho $r_{M/e}(A_0) = r(A_0 \cup \{e\}) - 1$ với $A_0 \subseteq E \setminus \{e\}$. Vậy $M / e$ có hạng $r - 1$. Nếu $E = \{e\}$, thì $e$ là phần tử khuyên hoặc phần tử đối khuyên. Vậy $E \setminus \{e\} \neq \emptyset$, và $\sum_{A_0} (-1)^{\lvert A_0 \rvert} = 0$, với tổng lấy trên các tập con $A_0$ của $E \setminus \{e\}$. Chia các tập con $A$ của $E$ thành các tập $A_0$ không chứa $e$ và các tập $A_0 \cup \{e\}$:
$$ S(M) = \sum_{A_0} (-1)^{\lvert A_0 \rvert} r(A_0) - \sum_{A_0} (-1)^{\lvert A_0 \rvert} \bigl( r_{M/e}(A_0) + 1 \bigr) = S(M \setminus e) - S(M / e) . $$
Nhân với $(-1)^r$. Khi đó $\beta(M) = (-1)^{r} S(M \setminus e) + (-1)^{r-1} S(M / e) = \beta(M \setminus e) + \beta(M / e)$.

Phần 2. Mỗi $A \subseteq E$ có dạng $A_1 \cup A_2$ với $A_j = A \cap E_j$, và theo @def:mdm-direct-sum, $r(A) = r_1(A_1) + r_2(A_2)$. Vậy
$$ S(M) = \sum_{A_1 \subseteq E_1} (-1)^{\lvert A_1 \rvert} r_1(A_1) \sum_{A_2 \subseteq E_2} (-1)^{\lvert A_2 \rvert} + \sum_{A_1 \subseteq E_1} (-1)^{\lvert A_1 \rvert} \sum_{A_2 \subseteq E_2} (-1)^{\lvert A_2 \rvert} r_2(A_2) . $$
Vì $E_1$ và $E_2$ đều khác rỗng, các tổng không chứa hạng đều bằng $0$. Vậy $S(M) = 0$ và $\beta(M) = 0$.

Phần 3. Ta quy nạp theo $\lvert E \rvert$. Nếu $\lvert E \rvert \le 1$, thì $M$ liên thông theo @def:mdm-connected, và $M$ là matroid rỗng, một phần tử khuyên hoặc một phần tử đối khuyên. Các trường hợp đặc biệt ở trên lần lượt cho $0$, $0$ và $1$, như phần 3 khẳng định.

Cho $\lvert E \rvert \ge 2$. Nếu $M$ không liên thông, gọi $T$ là một thành phần của nó. Khi đó $T \neq E$, và theo phần 2 của @prop:mdm-components, $M$ là tổng trực tiếp của các thu hẹp của nó lên $T$ và lên $E \setminus T$. Cả hai tập đều khác rỗng, nên theo phần 2, $\beta(M) = 0$.

Cho $M$ liên thông. Theo phần 4 của @prop:mdm-components, không phần tử nào là phần tử khuyên hoặc phần tử đối khuyên. Lấy $e \in E$. Theo phần 1 và theo giả thiết quy nạp, $\beta(M) = \beta(M \setminus e) + \beta(M / e) \ge 0$. Theo @thm:mdm-connected, một trong hai minor là liên thông. Tập nền $E \setminus \{e\}$ của nó có $\lvert E \rvert - 1 \ge 1$ phần tử.

- Nếu $\lvert E \rvert \ge 3$, thì minor này liên thông và có ít nhất hai phần tử. Vậy nó không có phần tử khuyên, và theo giả thiết quy nạp, bất biến beta của nó là dương. Vậy $\beta(M) > 0$.
- Nếu $\lvert E \rvert = 2$, chẳng hạn $E = \{e, f\}$, thì có một mạch chứa $e$ và $f$. Mạch đó là $\{e, f\}$, vì không phần tử nào trong hai phần tử là phần tử khuyên. Vậy $r(\{f\}) = 1$ và $r(E) = 1$. Khi đó $M \setminus e$ là phần tử đối khuyên $U_{1,1}$ trên $\{f\}$, với $\beta = 1$, và $\beta(M) \ge 1$.
:::

Phần 1 là một hệ thức truy hồi cùng loại với luật xóa và co của đa thức Tutte trong Chương 11. Với ít nhất hai phần tử, $\beta(M)$ là một trong các hệ số của đa thức đó.

## Một siêu phẳng ở vô cực

Cho $\mathcal{A}$ là một sắp xếp tâm trong $\mathbb{R}^n$ mà mọi siêu phẳng của nó đều chứa $0$, nên $b_K = 0$ với mỗi $K \in \mathcal{A}$. Đặt $r = \operatorname{rank} \mathcal{A} \ge 1$, và gọi $M$ là matroid vectơ của các vectơ pháp tuyến, như trong @eq:har-matroid. Cố định $H \in \mathcal{A}$, và cắt $\mathcal{A}$ bằng mặt phẳng song song $\{ x : a_H \cdot x = 1 \}$. Chọn $p$ với $a_H \cdot p = 1$ và một cơ sở $w_1, \dots, w_{n-1}$ của $H$, rồi đặt $\theta(y) = p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$. Theo @thm:solution-structure, $\theta$ là một song ánh từ $\mathbb{R}^{n-1}$ lên mặt phẳng song song. Với $K \in \mathcal{A} \setminus \{H\}$, đặt
$$ K^{\theta} = \theta^{-1}(K) = \{ y \in \mathbb{R}^{n-1} : c_K \cdot y + a_K \cdot p = 0 \} , \qquad c_K = (a_K \cdot w_1, \dots, a_K \cdot w_{n-1}) . $$
Đặt $\mathcal{D}_H = \{ K^{\theta} : K \in \mathcal{A} \setminus \{H\} \}$. Ta nói rằng $H$ đi ra vô cực, vì mặt phẳng song song không cắt $H$.

Mỗi $K^{\theta}$ là một siêu phẳng, và $K \mapsto K^{\theta}$ là đơn ánh. Thật vậy, các vectơ $p, w_1, \dots, w_{n-1}$ tạo thành một cơ sở của $\mathbb{R}^n$, vì $p \notin H$. Nếu $c_K = 0$, thì cả $a_K$ và $a_H$ đều trực giao với $w_1, \dots, w_{n-1}$. Khi đó theo @thm:rank-nullity, hai vectơ này tỉ lệ với nhau, và $K = H$. Nếu $K^{\theta} = L^{\theta}$, thì theo @lem:har-same-hyperplane, $c_L = \lambda c_K$ và $a_L \cdot p = \lambda \, a_K \cdot p$ với một số $\lambda$. Vậy $a_L - \lambda a_K$ trực giao với cơ sở, $a_L = \lambda a_K$, và $L = K$. Vậy $\mathcal{D}_H$ là một sắp xếp trong $\mathbb{R}^{n-1}$ gồm $\lvert \mathcal{A} \rvert - 1$ siêu phẳng. Một cách chọn $p$ và cơ sở khác thay đổi $\theta$ bởi một song ánh afin của $\mathbb{R}^{n-1}$, và song ánh này giữ nguyên số miền và số miền bị chặn tương đối.

::: corollary cor:zsl-infinity (Một siêu phẳng ở vô cực) {lean="none: Mathlib has `Polynomial.derivative` but no arrangements; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$, $r \ge 1$, $M$, $H$ và $\mathcal{D}_H$ như ở trên. Khi đó
$$ R(\mathcal{A}) = 2 \, R(\mathcal{D}_H) , \qquad B(\mathcal{D}_H) = \beta(M) . $$ {#eq:zsl-infinity}
Vậy $B(\mathcal{D}_H)$ là như nhau với mọi $H \in \mathcal{A}$. Nếu $\mathcal{A}$ là cốt yếu, thì $\beta(M)$ miền này là bị chặn.
:::

::: proof
Bước 1: nón. Đặt $\Phi(y, s) = s \, p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$ với $y \in \mathbb{R}^{n-1}$ và $s \in \mathbb{R}$. Đây là một song ánh tuyến tính của $\mathbb{R}^n$, vì $p, w_1, \dots, w_{n-1}$ là một cơ sở. Với $K \in \mathcal{A}$, ta có
$$ a_K \cdot \Phi(y, s) = c_K \cdot y + (a_K \cdot p) \, s , \qquad a_H \cdot \Phi(y, s) = s . $$
Phần tử $K^{\theta}$ có phương trình $c_K \cdot y = -a_K \cdot p$. Vậy theo @def:har-cone, $\Phi^{-1}(K)$ là siêu phẳng $cK^{\theta}$ của nó trong nón $c\mathcal{D}_H$, và $\Phi^{-1}(H)$ là siêu phẳng $H_0 = \{ s = 0 \}$. Vậy $\Phi$ biến các siêu phẳng của $c\mathcal{D}_H$ một đối một lên các siêu phẳng của $\mathcal{A}$. Một song ánh tuyến tính biến các giao thành các giao và giữ nguyên số chiều. Vậy $L(c\mathcal{D}_H)$ và $L(\mathcal{A})$ đẳng cấu với nhau và có cùng các số chiều. Theo @eq:har-characteristic và @prop:har-cone, ta có
$$ \chi(\mathcal{A}, t) = \chi(c\mathcal{D}_H, t) = (t - 1) \, \chi(\mathcal{D}_H, t) . $$

Bước 2: hạng. Cả $\mathcal{A}$ và $c\mathcal{D}_H$ đều là tâm, và $\Phi$ giữ nguyên số chiều của giao của mọi siêu phẳng của chúng. Vậy @eq:har-dim cho $\operatorname{rank} c\mathcal{D}_H = r$. Các vectơ pháp tuyến của $c\mathcal{D}_H$ là các vectơ $(c_K, a_K \cdot p)$ và $(0, \dots, 0, 1)$. Trừ các bội của vectơ cuối cùng khỏi các vectơ còn lại. Khi đó bao tuyến tính có số chiều $\operatorname{rank} \mathcal{D}_H + 1$, nên $\operatorname{rank} \mathcal{D}_H = r - 1$.

Bước 3: các miền. Theo @thm:zsl-zaslavsky cho $\mathcal{A}$ trong $\mathbb{R}^n$ và cho $\mathcal{D}_H$ trong $\mathbb{R}^{n-1}$, ta có
$$ R(\mathcal{A}) = (-1)^n (-2) \, \chi(\mathcal{D}_H, -1) = 2 \, (-1)^{n-1} \chi(\mathcal{D}_H, -1) = 2 \, R(\mathcal{D}_H) . $$

Bước 4: các miền bị chặn. Theo @eq:har-matroid, $\chi(\mathcal{A}, t) = t^{n-r} \chi(M, t)$. Tập nền của $M$ khác rỗng, vì $r \ge 1$. Vậy @eq:glt-subsets tại $t = 1$ cho $\chi(M, 1) = \sum_{A} (-1)^{\lvert A \rvert} = 0$. Vậy $\chi(M, t) = (t - 1) \, q(t)$ với một đa thức $q$, và quy tắc đạo hàm của tích cho $\chi'(M, 1) = q(1)$. Bây giờ Bước 1 cho $(t - 1) \, \chi(\mathcal{D}_H, t) = (t - 1) \, t^{n-r} q(t)$. Tích của hai đa thức khác không thì khác không, nên $\chi(\mathcal{D}_H, t) = t^{n-r} q(t)$. Theo @thm:zsl-zaslavsky và Bước 2, ta có
$$ B(\mathcal{D}_H) = (-1)^{r-1} \chi(\mathcal{D}_H, 1) = (-1)^{r-1} q(1) = (-1)^{r-1} \chi'(M, 1) = \beta(M) . $$
Nếu $\mathcal{A}$ là cốt yếu, thì $r = n$, nên $\mathcal{D}_H$ có hạng $n - 1$ trong $\mathbb{R}^{n-1}$ và là cốt yếu. Theo phần 1 của @prop:zsl-essential, các miền bị chặn tương đối của nó là bị chặn.
:::

Đây là một bài tập trong các bài giảng của Stanley [@stanley2007, Lecture 4, Exercise 22(c)]. Với $n = 1$, hệ quả nói rằng điểm $0$ của $\mathbb{R}$ cắt đường thẳng thành $2$ phần, và $\mathbb{R}^0$ là một miền bị chặn. Thật vậy, $M$ gồm một phần tử đối khuyên, với $\beta = 1$.

Với $\mathcal{B}_n$, lấy $H = \{ x_1 = x_2 \}$. Matroid của các vectơ pháp tuyến là $M(K_n)$, nên siêu phẳng $x_1 - x_2 = 1$ cắt các siêu phẳng còn lại theo một sắp xếp có $(n - 2)!$ miền bị chặn. Ở đây $\mathcal{B}_n$ không cốt yếu, và các miền đó là bị chặn tương đối.

@fig:zsl-infinity cho thấy một ví dụ trong $\mathbb{R}^3$. Đoạn văn sau hình giải thích nó.

::: figure fig:zsl-infinity {fig=d13-zsl-infinity width=0.85}
Năm mặt phẳng đi qua $0$ trong $\mathbb{R}^3$ với các vectơ pháp tuyến $e_1, e_2, e_3, (1, 1, 1), (1, 2, 0)$, bị cắt bởi hai mặt phẳng. (a) Trong mặt phẳng $x_3 = 1$, ba trong bốn đường thẳng đi qua một điểm. (b) Trong mặt phẳng $x_1 + 2x_2 = 1$, hai trong bốn đường thẳng song song với nhau. Mỗi hình có $10$ miền, và $2$ miền trong số đó bị chặn (được tô màu).
:::

Trong @fig:zsl-infinity, tập phụ thuộc duy nhất gồm ba vectơ pháp tuyến là $\{e_1, e_2, (1, 2, 0)\}$. Vậy dàn các phẳng có $5$ nguyên tử và $8$ đường thẳng, trong đó một đường thẳng có ba điểm. @def:glt-characteristic cho $\chi(M, t) = t^3 - 5t^2 + 9t - 5 = (t - 1)(t^2 - 4t + 5)$. Vậy $\beta(M) = 1 - 4 + 5 = 2$, và $R(\mathcal{A}) = -\chi(M, -1) = 20$. Hai hình không giống nhau, nhưng @eq:zsl-infinity cho $10$ miền và $2$ miền bị chặn trong cả hai hình. Các phép thử của `examples/D13/regions` kiểm tra @eq:zsl-infinity với mỗi cách chọn $H$ trong sắp xếp này và trong $\mathcal{B}_4$ và $\mathcal{B}_5$.

::: check chk:zsl-beta

1. Tính $\beta(U_{1,3})$, tức là ba phần tử song song, từ @eq:zsl-beta-sum.
2. Hai đường thẳng đi qua $0$ trong $\mathbb{R}^2$ có matroid $U_{2,2}$. Tìm $\beta$, và kiểm tra @eq:zsl-infinity bằng một hình vẽ.
:::
