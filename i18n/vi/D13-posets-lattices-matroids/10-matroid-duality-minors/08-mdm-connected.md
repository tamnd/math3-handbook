---
title: "Matroid liên thông"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/08-mdm-connected.md
source_hash: "e49f189d"
translator: agent
reviewed_by: ""
---

Một số matroid tách thành các mảnh không tác động lẫn nhau: không mạch nào có phần tử chung với hai mảnh. Mục này tìm các mảnh đó, chỉ ra rằng phép lấy đối ngẫu giữ nguyên chúng, và liên hệ chúng với các đồ thị 2-liên thông.

::: definition def:mdm-connected (Matroid liên thông) {lean="none: Mathlib has no connectivity of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$. Với $x, y \in E$, viết $x \sim y$ khi $x = y$ hoặc có một mạch chứa cả $x$ và $y$. Một **matroid liên thông** là một matroid trong đó $x \sim y$ với mọi $x, y \in E$.
:::

Vậy matroid trên tập rỗng và mọi matroid trên một phần tử đều liên thông.

::: definition def:mdm-direct-sum (Tổng trực tiếp) {lean="none: Mathlib has `Matroid.disjointSum`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M_1$ và $M_2$ là các matroid trên hai tập rời nhau $E_1$ và $E_2$, với các hàm hạng $r_1$ và $r_2$. Matroid trên $E_1 \cup E_2$ với hàm hạng $r(X) = r_1(X \cap E_1) + r_2(X \cap E_2)$ là **tổng trực tiếp của các matroid** $M_1$ và $M_2$, ký hiệu là $M_1 \oplus M_2$.
:::

Mỗi điều kiện (R1), (R2), (R3) đúng với $r_1$ và $r_2$, nên đúng với tổng $r$. Một tập là độc lập trong $M_1 \oplus M_2$ khi và chỉ khi nó có dạng $I_1 \cup I_2$ với $I_j$ độc lập trong $M_j$. Vậy các mạch của $M_1 \oplus M_2$ là các mạch của $M_1$ và các mạch của $M_2$. Ta lặp lại cách xây dựng này cho nhiều hơn hai matroid; thứ tự không quan trọng.

::: proposition prop:mdm-components (Thành phần) {lean="none: Mathlib has `Matroid.IsCircuit.strong_elimination` but no components of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$.

1. Quan hệ $\sim$ là một quan hệ tương đương trên $E$. Các lớp của nó là các *thành phần* của $M$.
2. Nếu $T$ là một hợp của các thành phần thì $r(X) = r(X \cap T) + r(X \setminus T)$ với mọi $X \subseteq E$. Vậy $M$ là tổng trực tiếp của các thu hẹp của nó lên các thành phần của nó.
3. $M$ và $M^{*}$ có cùng các thành phần.
4. Mỗi phần tử khuyên và mỗi phần tử đối khuyên của $M$ tạo thành một thành phần có một phần tử.
:::

::: proof
Phần 1. Quan hệ này có tính phản xạ và tính đối xứng. Để có tính bắc cầu, ta chỉ ra điều sau: nếu hai mạch $C_1 \ni x$ và $C_2 \ni z$ có một phần tử chung thì có một mạch chứa $x$ và $z$. Ta quy nạp theo $\lvert C_1 \cup C_2 \rvert$. Nếu $x \in C_2$ hoặc $z \in C_1$ thì xong. Nếu không, lấy $y \in C_1 \cap C_2$. Theo @prop:mtd-strong-elimination, có một mạch $C_3$ sao cho $x \in C_3 \subseteq (C_1 \cup C_2) \setminus \{y\}$. Nếu $z \in C_3$ thì xong. Nếu không, có một $f \in C_3$ nằm trong $C_2 \setminus C_1$, vì không mạch nào nằm trong $C_1 \setminus \{y\}$. Bây giờ $f \in C_2 \cap C_3$ và $z \in C_2 \setminus C_3$. Theo @prop:mtd-strong-elimination, có một mạch $C_4$ sao cho $z \in C_4 \subseteq (C_2 \cup C_3) \setminus \{f\}$. Không mạch nào nằm trong $C_2 \setminus \{f\}$, nên $C_4$ có phần tử chung với $C_3 \setminus C_2 \subseteq C_1$. Vậy $C_1$ và $C_4$ có một phần tử chung, và $C_1 \cup C_4 \subseteq (C_1 \cup C_2) \setminus \{f\}$. Theo giả thiết quy nạp, có một mạch chứa $x$ và $z$.

Phần 2. Cho $I_1$ là một cơ sở của $X \cap T$ và $I_2$ là một cơ sở của $X \setminus T$. Các phần tử của một mạch có quan hệ $\sim$ với nhau, nên mỗi mạch nằm trong $T$ hoặc trong $E \setminus T$. Vậy $I_1 \cup I_2$ không chứa mạch nào, và $r(X) \ge \lvert I_1 \rvert + \lvert I_2 \rvert$. Bất đẳng thức kia là (R3).

Phần 3. Cho $T$ là một thành phần. Theo phần 2 và @eq:mdm-dual-rank, $r^{*}(X) = r^{*}(X \cap T) + r^{*}(X \setminus T)$ với mọi $X$. Nếu một mạch $C$ của $M^{*}$ có phần tử chung với cả $T$ và $E \setminus T$ thì ta sẽ có $r^{*}(C) = \lvert C \cap T \rvert + \lvert C \setminus T \rvert = \lvert C \rvert$, vì các tập con thực sự của nó độc lập trong $M^{*}$. Vậy mỗi thành phần của $M^{*}$ nằm trong một thành phần của $M$. Vì $(M^{*})^{*} = M$, chiều ngược lại cũng đúng.

Phần 4. Một phần tử khuyên $e$ tạo thành mạch $\{e\}$, và không mạch nào khác chứa $e$. Một phần tử đối khuyên của $M$ là một phần tử khuyên của $M^{*}$, nên phần 3 áp dụng được.
:::

Ngược lại, nếu $M = M_1 \oplus M_2$ thì mỗi mạch nằm trong $E_1$ hoặc $E_2$, nên mỗi thành phần nằm trong $E_1$ hoặc trong $E_2$. Ta cũng cần một phép thử bằng hạng. *Nếu $E = P \cup Q$ với $P \cap Q = \emptyset$ và $r(P) + r(Q) = r(E)$ thì không mạch nào có phần tử chung với cả $P$ và $Q$.* Thật vậy, với $X \subseteq E$, áp dụng (R3) cho $X \cup P$ và $Q$, rồi cho $X$ và $P$, ta có
$$ r(E) + r(X \cap Q) \le r(P \cup (X \cap Q)) + r(Q) , \qquad r(P \cup (X \cap Q)) + r(X \cap P) \le r(X) + r(P) . $$
Cộng lại, ta được $r(X \cap P) + r(X \cap Q) \le r(X)$. Với một mạch $X$ có phần tử chung với $P$ và $Q$, vế trái bằng $\lvert X \rvert$, mâu thuẫn. Vậy trong một matroid liên thông, mỗi cách chia như vậy với $P, Q \neq \emptyset$ đều có $r(P) + r(Q) \ge r(E) + 1$.

::: theorem thm:mdm-connected (Phép xóa hoặc phép co vẫn liên thông) {lean="none: Mathlib has no connectivity of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid liên thông trên $E$ với $\lvert E \rvert \ge 2$, và cho $e \in E$. Khi đó $M \setminus e$ hoặc $M / e$ là liên thông.
:::

::: proof
Theo phần 4 của @prop:mdm-components, $e$ không là phần tử khuyên và cũng không là phần tử đối khuyên. Vậy $r(\{e\}) = 1$ và $r(E \setminus \{e\}) = r(E)$. Giả sử cả hai minor đều không liên thông. Tập nền $E \setminus \{e\}$ của chúng khác rỗng. Theo phần 2 của @prop:mdm-components, tập này tách thành hai tập khác rỗng $X_1, X_2$ với $r(X_1) + r(X_2) = r(E)$, và tách thành hai tập khác rỗng $Y_1, Y_2$ với $r_{M/e}(Y_1) + r_{M/e}(Y_2) = r_{M/e}(E \setminus \{e\})$. Theo @eq:mdm-contraction-rank, đẳng thức thứ hai nói rằng $r(Y_1 \cup \{e\}) + r(Y_2 \cup \{e\}) = r(E) + 1$.

Với $P \subseteq E$, đặt $\lambda(P) = r(P) + r(E \setminus P) - r(E)$. Theo phép thử ở trên, $\lambda(P) \ge 1$ khi $P \neq \emptyset$ và $P \neq E$. Áp dụng (R3) cho $X_1$ và $Y_1 \cup \{e\}$, cho $X_2$ và $Y_2 \cup \{e\}$, rồi cộng lại, ta có
$$ 2 r(E) + 1 \ge r(X_1 \cup Y_1 \cup \{e\}) + r(X_1 \cap Y_1) + r(X_2 \cup Y_2 \cup \{e\}) + r(X_2 \cap Y_2) . $$
Hai tập $X_1 \cap Y_1$ và $X_2 \cup Y_2 \cup \{e\}$ là phần bù của nhau trong $E$, và hai tập $X_2 \cap Y_2$ và $X_1 \cup Y_1 \cup \{e\}$ cũng vậy. Vậy bất đẳng thức nói rằng $\lambda(X_1 \cap Y_1) + \lambda(X_2 \cap Y_2) \le 1$. Do đó $X_1 \cap Y_1 = \emptyset$ hoặc $X_2 \cap Y_2 = \emptyset$. Tương tự, $X_1 \cap Y_2 = \emptyset$ hoặc $X_2 \cap Y_1 = \emptyset$.

Giả sử $X_1 \cap Y_1 = \emptyset$. Khi đó $X_1 \subseteq Y_2$, nên $X_1 \cap Y_2 = X_1 \neq \emptyset$, và do đó $X_2 \cap Y_1 = \emptyset$. Vậy $Y_1$ không giao với $X_1$ và cũng không giao với $X_2$, nên $Y_1 = \emptyset$, mâu thuẫn. Nếu $X_2 \cap Y_2 = \emptyset$ thì cùng các bước đó, với các chỉ số đổi chỗ cho nhau, cho $Y_2 = \emptyset$.
:::

Ví dụ, $U_{n-1,n}$ với $n \ge 3$ là liên thông, vì $E$ là một mạch. Xóa một phần tử, ta được $U_{n-1,n-1}$, một matroid chỉ gồm các phần tử đối khuyên và không liên thông. Co một phần tử, ta được $U_{n-2,n-1}$, một matroid liên thông.

## Đồ thị

Cho $G$ là một đồ thị không có khuyên và không có đỉnh cô lập. Một khuyên sẽ tự tạo thành một thành phần, và một đỉnh cô lập không làm thay đổi $M(G)$. Nếu $G$ có hai đỉnh thì $M(G) = U_{1,k}$ trên $k$ cạnh song song của nó, và $M(G)$ liên thông.

::: proposition prop:mdm-graph-connected (Matroid chu trình liên thông) {lean="none: Mathlib has no connectivity of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $G$ là một đồ thị có ít nhất ba đỉnh, không có khuyên và không có đỉnh cô lập. Khi đó $M(G)$ liên thông khi và chỉ khi $G$ là 2-liên thông (@def:kcon-k-connected).
:::

Các cạnh song song không ảnh hưởng đến định nghĩa này: nó chỉ nói về các đỉnh và về tính liên thông.

::: proof
Giả sử $M(G)$ liên thông. Nếu $G$ có hai thành phần thì hai cạnh, mỗi cạnh nằm trong một thành phần, sẽ không cùng nằm trên chu trình nào. Giả sử $G - v$ không liên thông, và gọi $E_1$ là tập các cạnh có một đầu mút trong một thành phần $K$ của $G - v$. Một cạnh trong $E_1$ và một cạnh ngoài $E_1$ cùng nằm trên một chu trình $C$. Vậy $C$ có một đỉnh trong $K$ và một đỉnh trong một thành phần khác của $G - v$. Khi đó $C - v$ chứa một đường đi giữa hai đỉnh đó trong $G - v$, mâu thuẫn. Vậy $G$ là 2-liên thông.

Ngược lại, cho $G$ là 2-liên thông và giả sử $M(G)$ có một thành phần $T$ với $T \neq E$. Gọi $n$ là số đỉnh. Gọi $V_1$ là tập các đầu mút của các cạnh trong $T$, gọi $c_1$ là số thành phần của $(V_1, T)$, và định nghĩa $V_2$ và $c_2$ theo cách tương tự cho $E \setminus T$. Theo @eq:mtd-graph-rank và phần 2 của @prop:mdm-components, ta có
$$ n - 1 = r(E) = r(T) + r(E \setminus T) = (\lvert V_1 \rvert - c_1) + (\lvert V_2 \rvert - c_2) . $$
Vì $V_1 \cup V_2$ chứa đủ $n$ đỉnh, ta có $\lvert V_1 \cap V_2 \rvert = c_1 + c_2 - 1$. Mỗi $v \in V_1 \cap V_2$ nằm trong một trong $c_1$ thành phần thứ nhất và trong một trong $c_2$ thành phần thứ hai. Vậy nếu đếm theo từng thành phần thì tổng số đỉnh như vậy trong tất cả $c_1 + c_2$ thành phần là $2(c_1 + c_2) - 2$. Mỗi thành phần $K$ chứa ít nhất một đỉnh như vậy: nếu không thì mọi cạnh tại một đỉnh của $K$ đều nằm trong $K$, và $K$ là toàn bộ đồ thị liên thông $G$. Vậy có một thành phần $K$ chứa đúng một đỉnh $v \in V_1 \cap V_2$. Mỗi cạnh tại một đỉnh khác $v$ của $K$ đều nằm trong $K$, và $K$ có một đỉnh như vậy. Một cạnh của phía bên kia có một đầu mút nằm ngoài $K$. Vậy $G - v$ không liên thông, mâu thuẫn.
:::

::: check chk:mdm-connected

1. Tìm các thành phần của matroid chu trình của hai tam giác có chung một đỉnh.
2. Cho $e$ là một cạnh của $K_4$. Matroid nào trong hai matroid $M(K_4) \setminus e$ và $M(K_4) / e$ là liên thông? Dùng @ex:mdm-k4-minors.
3. $U_{0,2}$ có liên thông không? $U_{1,1} \oplus U_{1,1}$ có liên thông không?
:::
