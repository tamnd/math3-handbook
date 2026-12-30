---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/solutions.md
source_hash: "a5e0b02b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ttp-opening

1. $G \setminus c$ là chu trình bốn cạnh $1, 2, 4, 3$, có $4$ cây khung. Trong $G / c$, các đỉnh $2$ và $3$ gộp lại, và $a, b$ và $d, e$ trở thành hai cặp cạnh song song, có $2 \cdot 2 = 4$ cây khung.
2. Trong $H \setminus b$, đỉnh $1$ không có cạnh nào, nên $H \setminus b$ không có cây khung. $H / b$ là chu trình hai cạnh $d, e$, có $2$ cây khung. Vậy $\tau(H) = 0 + 2$.
3. $P(G, 3) = 3 \cdot 2 \cdot 1 \cdot 1 = 6$. Đỉnh $3$ nhận màu $3$, rồi đỉnh $4$ nhận màu $1$: có một cách tô màu.
:::

::: answer chk:ttp-rank-polynomial

1. $T(U_{2,2}) = x^2$ và $T(U_{0,2}) = y^2$. Còn lại $U_{1,2}$, có đa thức $x + y$, và matroid gồm một phần tử đối khuyên và một phần tử khuyên, có đa thức $xy$.
2. Theo @thm:mdm-dual, $U_{2,4}^{*} = U_{2,4}$, nên $T(x, y) = T(y, x)$.
3. $T(2, 2) = 8 = 2^3$, nên $\lvert E \rvert = 3$. Chỉ các tập có hạng $0$, tức là các tập gồm các phần tử khuyên, cho $x^{r(E)}$. Với $\ell$ phần tử khuyên, hệ số là $\sum_{A} (y - 1)^{\lvert A \rvert} = y^{\ell} \neq 0$, nên bậc theo $x$ là $r(E) = 2$.
:::

::: answer chk:ttp-recursion

1. Một phần tử của $U_{1,3}$ không là phần tử khuyên và cũng không là phần tử đối khuyên, nên $T = T(U_{1,2}) + T(U_{0,2})$. Trong $U_{1,2}$, một phần tử không là phần tử khuyên và cũng không là phần tử đối khuyên, nên $T(U_{1,2}) = x + y$; trong $U_{0,2}$, cả hai phần tử đều là phần tử khuyên. Vậy $T(U_{1,3}) = x + y + y^2$.
2. Phần 2 của @thm:ttp-recursion cho $T(M) = x \, T(M / e)$.
3. Xóa cạnh đó thì còn lại một chu trình hai cạnh có thêm một cạnh treo, với $x(x + y)$. Co cạnh đó thì được ba cạnh song song, với $x + y + y^2$. Tổng là $x^2 + x + y + xy + y^2$.
:::

::: answer chk:ttp-values

1. $T(U_{2,4}) = x^2 + 2x + 2y + y^2$ cho $6$ cơ sở, $11$ tập độc lập ($1 + 4 + 6$) và $11$ tập sinh ($6 + 4 + 1$).
2. $(1 - t)^2 + (1 - t) = (t - 1)(t - 2)$.
3. $T(C_n; 2, 0) = 2^{n-1} + \dots + 2 = 2^n - 2$. Hai định hướng đi vòng quanh chu trình không là định hướng không chu trình.
:::

::: answer chk:ttp-universal

1. $a = b = x_0 = y_0 = 1$. Tam giác có $3 = 1 + 2$ cơ sở: đường đi còn lại sau một phép xóa có $1$, và chu trình hai cạnh còn lại sau một phép co có $2$.
2. $\operatorname{Rel}(C_n; p) = q \, p^{n-1} (n - 1 + 1/q) = p^n + n p^{n-1} q$: mọi cạnh đều còn tốt, hoặc có chính xác một cạnh bị hỏng.
3. Các tập có $\lvert E \setminus A \rvert = r(E) - r(A)$: mỗi phần tử nằm ngoài $A$ làm tăng hạng, nên $E \setminus A$ độc lập trong $M / A$.
:::

::: answer chk:ttp-activities

1. Mỗi mạch cơ bản là toàn bộ tam giác, và $C^{*}(u, B)$ gồm $u$ và phần tử nằm ngoài $B$. Với $c$ nhỏ nhất: $ab$ có $\operatorname{Ex} = \{c\}$, hạng tử $y$; $ac$ có $\operatorname{In} = \{c\}$, hạng tử $x$; $bc$ có $\operatorname{In} = \{b, c\}$, hạng tử $x^2$.
2. Nếu $e \in B$, thì $e$ nhỏ nhất trong $C^{*}(e, B)$; nếu không, $e$ nhỏ nhất trong $C(e, B)$. Vậy mọi hạng tử có $i + j \ge 1$, và hạng tử tự do bằng $0$.
3. Các chu trình của $13$, $14$, $23$ có các cạnh nhỏ nhất là $12$, $12$, $23$. Các lát cắt của $12$, $24$, $34$ là $\{12, 13, 14\}$, $\{13, 14, 23, 24\}$, $\{13, 23, 34\}$. Vậy $\operatorname{In} = \{12\}$, $\operatorname{Ex} = \{23\}$.
:::

::: answer chk:ttp-flows

1. $F(C_n, k) = -(1 - k) = k - 1$. Trên một chu trình có mọi cạnh cùng một chiều, các điều kiện buộc mọi giá trị bằng nhau, và giá trị chung là một trong $k - 1$ giá trị khác $0$.
2. Tại $3$: vào $1 + 2$, ra $3$. Tại $4$: vào $2 + 3 + 3 = 8 \equiv 0$, không có gì ra.
3. Hai mặt nhận hai màu khác nhau: $k(k - 1)$. Và $F(C_2, k) = k - 1$.
:::

::: answer chk:ttp-codes

1. $M(C) = U_{n,n}$, $T = x^n$, và định lý cho $(1 + (p - 1) z)^n$: chọn $k$ vị trí khác không và các giá trị của chúng.
2. $M(C) = U_{1,3}$, $T = x + y + y^2$, và $(1 - z) z^2 \bigl( \frac{1 + z}{1 - z} + \frac{1}{z} + \frac{1}{z^2} \bigr) = 1 + z^3$.
3. $\frac12 \bigl( (1 + z)^3 + (1 - z)^3 \bigr) = 1 + 3z^2$: các từ $000, 110, 101, 011$.
:::

## Bài tập

::: solution exr:ttp-tree-cycle
Mỗi cạnh của một rừng là một cầu, nên dùng phần 2 của @thm:ttp-recursion $m$ lần, ta được $x^m$. Trong $C_n$, một cạnh không là khuyên và cũng không là cầu, nên $T(C_n) = T(P) + T(C_{n-1})$ với một đường đi $P$ có $n - 1$ cạnh, và $T(C_1) = y$ với một khuyên. Quy nạp cho công thức.
:::

::: solution exr:ttp-u24-activities
Các mạch là các tập ba phần tử, nên $C(f, B) = B \cup \{f\}$; các đối mạch cũng là các tập ba phần tử, và $C^{*}(u, B)$ không chứa phần tử còn lại của $B$. Các cơ sở $12$, $13$, $14$, $23$, $24$, $34$ lần lượt cho $x^2, x, x, y, y, y^2$, với $\operatorname{In}(12) = \{1, 2\}$ và $\operatorname{Ex}(34) = \{1, 2\}$. Tổng $x^2 + 2x + 2y + y^2$ khớp với bảng.
:::

::: solution exr:ttp-double-side
Hạng bằng $2$. Theo cặp (đối hạng, số khuyết): $\emptyset$ cho $(2, 0)$; bốn tập một phần tử cho $(1, 0)$; cặp cạnh song song cho $(1, 1)$; năm cặp khác cho $(0, 0)$; bốn tập ba phần tử cho $(0, 1)$; và $E$ cho $(0, 2)$. Tổng là $x^2 + x + y + xy + y^2$. Vậy $T(G; 2, 0) = 6$. Đếm trực tiếp: hai cạnh song song hướng cùng chiều, và tam giác có $8 - 2 = 6$ định hướng không chu trình.
:::

::: solution exr:ttp-k23
Cho hai phần là $\{u, v\}$ và $\{1, 2, 3\}$. Xóa $u1$ thì còn lại một chu trình bốn cạnh có thêm một cạnh treo, với $x(x^3 + x^2 + x + y)$. Co cạnh đó thì được $K_4$ bỏ đi một cạnh, như trong @eq:ttp-diamond. Tổng là $x^4 + 2x^3 + 3x^2 + x + 3xy + y + y^2$, và giá trị của nó tại $(1, 1)$ là $12$. Đếm trực tiếp: một cây khung nối $u$ với $v$ qua chính xác một đỉnh ở giữa ($3$ cách), và mỗi đỉnh ở giữa còn lại chọn $u$ hoặc $v$ ($4$ cách).
:::

::: solution exr:ttp-triangle-dual
Tam giác có hai mặt, và mỗi cạnh ngăn cách hai mặt đó. Vậy đồ thị đối ngẫu có hai đỉnh và ba cạnh song song, với $T = x + y + y^2$, tức là $x^2 + x + y$ khi đổi chỗ $x$ và $y$.
:::

::: solution exr:ttp-uniform
Ở đây $r(A) = \min(\lvert A \rvert, r)$. Mỗi tập trong $\binom{n}{k}$ tập có kích thước $k \le r$ có hạng tử $(x - 1)^{r - k}$, và mỗi tập có kích thước $k \ge r$ có hạng tử $(y - 1)^{k - r}$.
:::

::: solution exr:ttp-x-equals-y
Nếu $E \ne \emptyset$, thì hạng tử tự do bằng $0$ theo quy nạp: mỗi trường hợp của @thm:ttp-recursion nhân với $x$ hoặc $y$, hoặc cộng hai đa thức như vậy ($T = 1$ chỉ khi $E = \emptyset$). Với $\lvert E \rvert = 2$, bốn matroid có $x^2$, $y^2$, $xy$ và $x + y$. Cho $\lvert E \rvert \ge 3$. Nếu $e$ là một phần tử khuyên, thì $T = y \, T(M \setminus e)$ không có hạng tử $x$, và hạng tử $y$ của nó là hạng tử tự do của $T(M \setminus e)$, tức là bằng $0$. Với một phần tử đối khuyên, lập luận giống vậy khi đổi chỗ $x$ và $y$. Trong trường hợp còn lại, $T(M) = T(M \setminus e) + T(M / e)$, và giả thiết quy nạp áp dụng được cho cả hai.
:::

::: solution exr:ttp-strong
$T(K_4; 0, 2) = 4 + 12 + 8 = 24$. Một định hướng không mạnh khi và chỉ khi có một tập $S$ với $\emptyset \ne S \ne V$ không có cung nào đi ra khỏi $S$. Nếu $\lvert S \rvert = 1$, thì đỉnh của nó là một đỉnh thu, và nếu $\lvert S \rvert = 3$, thì đỉnh thứ tư là một đỉnh nguồn. Nếu $S = \{a, b\}$ với cung $ab$, thì $b$ là một đỉnh thu. Có $4 \cdot 8 = 32$ định hướng có một đỉnh nguồn, $32$ định hướng có một đỉnh thu, và $4 \cdot 3 \cdot 2 = 24$ định hướng có cả hai. Vậy $64 - 40 = 24$ định hướng là mạnh.
:::

::: solution exr:ttp-theta-flows
Định hướng mọi cạnh theo cùng một chiều. Các luồng là các bộ ba $(a, b, c)$ với $a + b + c = 0$. Trên $\mathbb{Z}_4$, trong $9$ cặp $(a, b)$ với $a, b \ne 0$, có ba cặp có $a + b = 0$, nên còn lại $6$. Trên $\mathbb{Z}_2 \times \mathbb{Z}_2$, điều kiện $c = a + b \ne 0$ đòi hỏi $a \ne b$: có $3 \cdot 2 = 6$ cặp. Định lý cho $(1 - k) + (1 - k)^2 = (k - 1)(k - 2) = 6$.
:::

::: solution exr:ttp-bridge-flow
Cho $f$ là một cầu, và cho $S$ là tập đỉnh của thành phần liên thông của $G \setminus f$ chứa đuôi của $f$. Cộng các điều kiện $\delta_v(\varphi) = 0$ với $v \in S$. Một cạnh có cả hai đầu mút trong $S$ đóng góp $\varphi(e) - \varphi(e) = 0$. Chỉ có $f$ đi ra khỏi $S$, nên tổng là $-\varphi(f) = 0$.
:::

::: solution exr:ttp-hyperbola
Đặt $y - 1 = (x - 1)^{-1}$. Hạng tử của $A$ là $(x - 1)^{r(E) - \lvert A \rvert}$, và định lý nhị thức cho $(x - 1)^{r(E)} (1 + (x - 1)^{-1})^{\lvert E \rvert} = (x - 1)^{r(E) - \lvert E \rvert} x^{\lvert E \rvert}$.
:::

::: solution exr:ttp-series
Cho $e_1, e_2$ là các cạnh mới. Chúng nằm trên một chu trình, vì $e$ nằm trên một chu trình, nên $e_1$ không là khuyên và cũng không là cầu. Trong $G' \setminus e_1$, cạnh $e_2$ là một cầu, và co nó thì được $G \setminus e$; vậy $T(G' \setminus e_1) = x \, T(G \setminus e)$. Ngoài ra $G' / e_1 = G$. Với chu trình hai cạnh, $(x + y) + x \cdot x$ là đa thức của tam giác, và với tam giác, $(x^2 + x + y) + x \cdot x^2$ là đa thức của $C_4$.
:::

::: solution exr:ttp-compute
Có ba nhóm. Ba cây có $T = x^4$. Ba đồ thị là một tam giác có thêm hai cầu: hai cạnh treo tại một đỉnh, hai cạnh treo tại hai đỉnh khác nhau, hoặc một đường đi gồm hai cạnh tại một đỉnh. Chúng có $T = x^2(x^2 + x + y)$. Hai đồ thị có $T = x(x^3 + 2x^2 + x + 2xy + y + y^2)$: $K_4$ bỏ đi một cạnh, có thêm một cạnh treo tại một đỉnh bậc $2$ hoặc tại một đỉnh bậc $3$. Trong mỗi nhóm, các đồ thị được dán tại các đỉnh từ cùng các mảnh, nên @prop:ttp-sum cho cùng một tích.
:::

::: solution exr:ttp-largest
Với một cơ sở $B$ và $u \in B$, phần bù của $C^{*}(u, B)$ là siêu phẳng $\operatorname{cl}(B \setminus \{u\})$, theo phần 3 của @prop:mdm-cocircuits. Vì $e$ là phần tử lớn nhất, việc bỏ $e$ khỏi một mạch hoặc một đối mạch có chứa ít nhất một phần tử khác $e$ thì không làm thay đổi phần tử nhỏ nhất của nó.

1. Cho $e \notin B$. Các mạch cơ bản trong $M \setminus e$ vẫn như cũ, và $C^{*}_{M \setminus e}(u, B) = C^{*}(u, B) \setminus \{e\}$, vì các bao đóng trong $M \setminus e$ là các bao đóng trong $M$ bỏ đi $e$. Cho $e \in B$ và $B' = B \setminus \{e\}$. Các bao đóng trong $M / e$ là $\operatorname{cl}(X \cup \{e\}) \setminus \{e\}$, nên $C^{*}_{M / e}(u, B') = C^{*}(u, B)$. Mạch của $M / e$ trong $B' \cup \{f\}$ là $C(f, B) \setminus \{e\}$, vì thêm $e$ vào nó, nếu cần, ta được một mạch của $M$ trong $B \cup \{f\}$. Cuối cùng, $e$ nhỏ nhất trong $C^{*}(e, B)$ chỉ khi $C^{*}(e, B) = \{e\}$, tức là một phần tử đối khuyên, và $e$ nhỏ nhất trong $C(e, B)$ chỉ khi $C(e, B) = \{e\}$, tức là một phần tử khuyên.
2. Một phần tử khuyên có $C(e, B) = \{e\}$, và một phần tử đối khuyên có $C^{*}(e, B) = \{e\}$. Tính hoạt động của các phần tử khác giữ nguyên như trong 1.

Vậy tổng $A(M)$ của @thm:ttp-activities thỏa mãn $A(M) = A(M \setminus e) + A(M / e)$, $y \, A(M \setminus e)$ hoặc $x \, A(M / e)$, khi chia các cơ sở của $M$ theo điều kiện $e \in B$. Đó là các luật của @thm:ttp-recursion cho cùng phần tử $e$, và $A = T = 1$ khi $E = \emptyset$. Quy nạp theo $\lvert E \rvert$ cho $A(M) = T(M)$. Số đếm cần tìm là hệ số của $x$, và hệ số này không phụ thuộc vào thứ tự.
:::

::: solution exr:ttp-fano-code
Các tập có nhiều nhất $2$ phần tử đều độc lập: có $1, 7, 21$ tập như vậy. Trong $35$ tập ba phần tử, $7$ đường thẳng có hạng $2$ và $28$ tập có hạng $3$. Các tập lớn hơn có hạng $3$. So với tổng $\sum_S (1 - z)^{\lvert S \rvert} z^{7 - \lvert S \rvert} = 1$ (mỗi tập có trọng số $1$), các thừa số $2^{3 - r(S)}$ thêm vào
$$ \begin{aligned} & 7 z^7 + 21 (1 - z) z^6 + 21 (1 - z)^2 z^5 + 7 (1 - z)^3 z^4 \\ &= 7 z^4 \bigl( z + (1 - z) \bigr)^3 = 7z^4 . \end{aligned} $$
Vậy $W_C = 1 + 7z^4$. Một từ $v \in C^{\perp}$ có ba vị trí khác không $S$ thì có $\sum_{i \in S} a_i = 0$, nên các cột trong $S$ là ba vectơ $a, b, a + b$: một đường thẳng. Mỗi đường thẳng cho một từ như vậy.
:::

::: solution exr:ttp-bicycle
Đặt $\mathbb{1} = (1, \dots, 1)$ và $R = C \cap C^{\perp}$.

Bước 1. Theo chứng minh của @thm:ttp-codes, có $2^{r - r(A)}$ từ mã của $C$ triệt tiêu trên $A$. Vì $C^{\perp}$ là không gian null của $N$, các từ của $C^{\perp}$ triệt tiêu ngoài $A$ là các quan hệ giữa các cột trong $A$, và số của chúng là $2^{\lvert A \rvert - r(A)}$. Tại $(-1, -1)$, hạng tử của $A$ là $(-2)^{r + \lvert A \rvert - 2r(A)} = (-1)^{r + \lvert A \rvert} \, 2^{r - r(A)} \, 2^{\lvert A \rvert - r(A)}$. Vậy $T(-1, -1) = (-1)^r \sum (-1)^{\lvert A \rvert}$, trong đó tổng chạy theo các bộ ba $(A, c, v)$ với $c \in C$ bằng không trên $A$ và $v \in C^{\perp}$ bằng không ngoài $A$.

Bước 2. Cố định $c$ và $v$. Các tập $A$ chạy từ giá của $v$ đến tập không điểm $Z$ của $c$. Tổng các dấu của chúng bằng $0$, trừ khi hai tập đó bằng nhau, tức là $c + v = \mathbb{1}$, và khi đó tổng bằng $(-1)^{\operatorname{wt}(v)}$. Vậy $T(-1, -1) = (-1)^r \sum_{c \in S} (-1)^{n - \operatorname{wt}(c)}$, trong đó $S$ là tập các $c \in C$ có $c + \mathbb{1} \in C^{\perp}$.

Bước 3. Mỗi $b \in R$ có $b \cdot b = 0$, nên $\operatorname{wt}(b)$ chẵn và $\mathbb{1} \cdot b = 0$. Vậy $\mathbb{1} \in R^{\perp} = C + C^{\perp}$, và $S$ khác rỗng. Nếu $c_0 \in S$, thì $S = c_0 + R$, có $2^d$ phần tử. Vì $\operatorname{wt}(c_0 + b) \equiv \operatorname{wt}(c_0) + \operatorname{wt}(b)$, mọi phần tử của $S$ có trọng số cùng tính chẵn lẻ với $\operatorname{wt}(c_0)$.

Bước 4. Với $c \in C$, đẳng thức $c \cdot (\mathbb{1} + c_0) = 0$ cho $c \cdot c_0 = c \cdot c$. Dạng $c \cdot c'$ chuyển xuống $Q = C / R$, có số chiều $m = r - d$, trên đó dạng này không suy biến, và lớp $w$ của $c_0$ có $\langle u, u \rangle = \langle u, w \rangle$ với mọi $u$. Ta chứng minh $\langle w, w \rangle \equiv m$ bằng quy nạp theo $m$. Nếu $\langle u, u \rangle = 0$ với mọi $u$, thì $w = 0$, và $m$ chẵn: lấy $u \ne 0$ và $u'$ với $\langle u, u' \rangle = 1$, rồi tách $Q$ thành không gian sinh bởi chúng và phần bù trực giao của không gian đó. Trong trường hợp còn lại, lấy $u$ với $\langle u, u \rangle = 1$. Khi đó $Q = \langle u \rangle \oplus u^{\perp}$, và $w = u + w'$ với $w'$ là phần tử cùng loại trong $u^{\perp}$. Vậy $\langle w, w \rangle = 1 + \langle w', w' \rangle \equiv 1 + (m - 1)$.

Vậy $\operatorname{wt}(c_0) = c_0 \cdot c_0 \equiv r - d$, và $T(-1, -1) = (-1)^{r + n - r + d} \, 2^d = (-1)^n (-2)^d$.
:::

::: solution exr:ttp-lean
Định lý nhị thức `Finset.sum_pow_mul_eq_add_pow` cho mỗi thừa số, và `Finset.sum_mul` cùng với `Finset.mul_sum` tách tổng kép thành một tích.

```lean
import Mathlib

open Finset

theorem tutte_loops_coloops {α R : Type*} [DecidableEq α] [CommRing R]
    (C L : Finset α) (x y : R) :
    ∑ S ∈ C.powerset, ∑ U ∈ L.powerset,
      (x - 1) ^ (C.card - S.card) * (y - 1) ^ U.card = x ^ C.card * y ^ L.card := by
  have hC : ∑ S ∈ C.powerset, (x - 1) ^ (C.card - S.card) = x ^ C.card := by
    have h := Finset.sum_pow_mul_eq_add_pow (1 : R) (x - 1) C
    rw [show (1 : R) + (x - 1) = x by ring] at h
    simpa using h
  have hL : ∑ U ∈ L.powerset, (y - 1) ^ U.card = y ^ L.card := by
    have h := Finset.sum_pow_mul_eq_add_pow (y - 1) (1 : R) L
    rw [show (y - 1) + 1 = y by ring] at h
    simpa using h
  calc ∑ S ∈ C.powerset, ∑ U ∈ L.powerset, (x - 1) ^ (C.card - S.card) * (y - 1) ^ U.card
      = (∑ S ∈ C.powerset, (x - 1) ^ (C.card - S.card)) * ∑ U ∈ L.powerset, (y - 1) ^ U.card := by
        rw [Finset.sum_mul]; simp_rw [Finset.mul_sum]
    _ = x ^ C.card * y ^ L.card := by rw [hC, hL]
```
:::
