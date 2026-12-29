---
title: "Mạch"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/04-mtd-circuits.md
source_hash: "de2fd176"
translator: agent
reviewed_by: ""
---

Một tập vectơ phụ thuộc chứa một tập phụ thuộc tối tiểu, đó là giá của một hệ thức không có hệ số nào bằng không. Một tập cạnh có một chu trình thì chứa chu trình đó. Mục này gọi các tập phụ thuộc tối tiểu như vậy là mạch, chứng minh ba luật của chúng, và chỉ ra rằng các luật này lại định nghĩa matroid.

## Mạch, phần tử khuyên và phần tử song song

::: definition def:mtd-circuit (Mạch) {lean="none: Mathlib has `Matroid.IsCircuit`, defined as a minimal dependent set; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$. Một mạch của $M$ là một tập phụ thuộc $C \subseteq E$ sao cho mọi tập con thực sự của $C$ đều độc lập. Ta viết $\mathcal{C}(M)$ cho họ các mạch của $M$.
:::

Với tư cách một khái niệm, mạch có nơi định nghĩa là Chương 8 của C7. Vì $E$ hữu hạn, mỗi tập phụ thuộc chứa một mạch: bỏ dần các phần tử chừng nào tập còn phụ thuộc. Vậy một tập độc lập khi và chỉ khi nó không chứa mạch nào, và các mạch xác định matroid.

::: definition def:mtd-loop (Phần tử khuyên và phần tử song song) {lean="none: Mathlib has `Matroid.IsLoop`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$. Một phần tử $e$ là một **phần tử khuyên của matroid** $M$ nếu $\{e\}$ là một mạch, tức là nếu $\{e\}$ phụ thuộc. Hai phần tử khác nhau $e$ và $f$ là *song song* nếu $\{e, f\}$ là một mạch.
:::

Trong một matroid vectơ, một phần tử khuyên là một phần tử ứng với vectơ không, và hai phần tử song song khi và chỉ khi các vectơ của chúng khác không và vectơ này là bội của vectơ kia. Trong matroid chu trình của một đồ thị, các mạch là các tập cạnh của các chu trình. Một chu trình là phụ thuộc, và khi ta bỏ một cạnh của một chu trình, phần còn lại là một đường đi, tức là một rừng. Ngược lại, một tập phụ thuộc tối tiểu chứa một chu trình nên bằng chu trình đó. Các phần tử khuyên của $M(G)$ là các khuyên của $G$, và hai cạnh song song trong $M(G)$ khi và chỉ khi chúng là các cạnh song song của $G$. Đây là nguồn gốc của các từ này.

Trong matroid của @sec:mtd-opening, các mạch là $abc$, $cde$ và $abde$. Không có phần tử khuyên và không có phần tử song song.

## Ba luật của mạch

::: theorem thm:mtd-circuits (Các luật của mạch) {lean="none: Mathlib has `Matroid.IsCircuit.elimination`; the converse is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $E$ là một tập hữu hạn.

1. Họ $\mathcal{C}$ các mạch của một matroid trên $E$ có ba luật:
   - (C1) $\emptyset \notin \mathcal{C}$;
   - (C2) nếu $C_1, C_2 \in \mathcal{C}$ và $C_1 \subseteq C_2$, thì $C_1 = C_2$;
   - (C3) nếu $C_1, C_2 \in \mathcal{C}$, $C_1 \neq C_2$ và $e \in C_1 \cap C_2$, thì có một $C_3 \in \mathcal{C}$ sao cho $C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$.
2. Ngược lại, cho $\mathcal{C}$ là một họ các tập con của $E$ có (C1), (C2) và (C3). Khi đó các tập không chứa phần tử nào của $\mathcal{C}$ là các tập độc lập của một matroid trên $E$, và $\mathcal{C}$ là họ các mạch của matroid đó.
:::

Luật (C3) là *luật loại trừ*: hai mạch đi qua $e$ có một mạch nằm trong hợp của chúng và không chứa $e$.

::: proof
Phần 1. (C1) đúng vì $\emptyset$ độc lập. (C2) đúng vì mọi tập con thực sự của $C_2$ đều độc lập. Với (C3), ta dùng hàm hạng. Vì $C_1 \neq C_2$ và $C_1 \not\subseteq C_2$ theo (C2), tập $C_1 \cap C_2$ là một tập con thực sự của $C_1$, nên nó độc lập. Một mạch $C$ có $r(C) = \lvert C \rvert - 1$, vì $C$ bỏ đi một phần tử là một cơ sở của $C$. Theo (R3),
$$ r(C_1 \cup C_2) \le r(C_1) + r(C_2) - r(C_1 \cap C_2) = \lvert C_1 \rvert + \lvert C_2 \rvert - 2 - \lvert C_1 \cap C_2 \rvert = \lvert C_1 \cup C_2 \rvert - 2 . $$
Nếu $(C_1 \cup C_2) \setminus \{e\}$ độc lập, thì hạng $\lvert C_1 \cup C_2 \rvert - 1$ của nó sẽ lớn hơn $r(C_1 \cup C_2)$, trái với (R2). Vậy tập đó phụ thuộc, và nó chứa một mạch $C_3$.

Phần 2. Gọi $\mathcal{I}$ là họ các tập không chứa phần tử nào của $\mathcal{C}$. (I1) đúng theo (C1), và (I2) là rõ ràng. Trước hết là một bổ đề. *Nếu $I \in \mathcal{I}$, $e \notin I$ và $I \cup \{e\} \notin \mathcal{I}$, thì $I \cup \{e\}$ chứa đúng một phần tử của $\mathcal{C}$, và phần tử này chứa $e$.* Mỗi phần tử của $\mathcal{C}$ nằm trong $I \cup \{e\}$ đều chứa $e$, vì $I$ không chứa phần tử nào của $\mathcal{C}$. Nếu hai phần tử khác nhau $C$ và $C'$ cùng nằm trong $I \cup \{e\}$, thì (C3) sẽ cho một phần tử của $\mathcal{C}$ nằm trong $(C \cup C') \setminus \{e\} \subseteq I$, điều này sai.

Bây giờ ta chứng minh (I3) bằng quy nạp theo $k = \lvert I \setminus J \rvert$, cho mọi cặp $I, J \in \mathcal{I}$ với $\lvert I \rvert < \lvert J \rvert$. Nếu $k = 0$, thì $I \subsetneq J$, và mỗi $e \in J \setminus I$ có $I \cup \{e\} \subseteq J$, nên $I \cup \{e\} \in \mathcal{I}$. Cho $k \ge 1$, và giả sử $I \cup \{e\} \notin \mathcal{I}$ với mọi $e \in J \setminus I$. Gọi $C_e$ là phần tử của $\mathcal{C}$ trong $I \cup \{e\}$ mà bổ đề cho. Lấy một $f \in J \setminus I$. Tập $C_f$ không nằm trong $J$, vì $J \in \mathcal{I}$, nên nó chứa một phần tử $x \in I \setminus J$. Đặt $I' = (I \cup \{f\}) \setminus \{x\}$. Phần tử duy nhất của $\mathcal{C}$ trong $I \cup \{f\}$ là $C_f$, và nó chứa $x$, nên $I' \in \mathcal{I}$. Ngoài ra $\lvert I' \rvert = \lvert I \rvert < \lvert J \rvert$ và $\lvert I' \setminus J \rvert = k - 1$. Theo giả thiết quy nạp, có một $g \in J \setminus I'$ sao cho $I' \cup \{g\} \in \mathcal{I}$. Ở đây $g \neq f$, và $g \notin I$, vì $I \cap J \subseteq I'$. Vậy $C_g$ tồn tại. Nếu $x \notin C_g$, thì $C_g \subseteq I' \cup \{g\}$, điều này sai. Vậy $x \in C_g$. Các tập $C_f$ và $C_g$ khác nhau, vì $g \in C_g$ và $g \notin I \cup \{f\}$. Cả hai đều chứa $x$. Theo (C3), có một phần tử của $\mathcal{C}$ nằm trong
$$ (C_f \cup C_g) \setminus \{x\} \subseteq (I \setminus \{x\}) \cup \{f, g\} = I' \cup \{g\} , $$
điều này sai. Vậy (I3) được chứng minh.

Các mạch của matroid $(E, \mathcal{I})$ là các tập tối tiểu chứa một phần tử của $\mathcal{C}$. Đó là các phần tử tối tiểu của $\mathcal{C}$, và theo (C2), mọi phần tử của $\mathcal{C}$ đều tối tiểu. Vậy các mạch chính là các phần tử của $\mathcal{C}$.
:::

## Mạch cơ bản

::: proposition prop:mtd-fundamental (Mạch cơ bản) {lean="none: Mathlib has `Matroid.fundCircuit`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid, $I$ là một tập độc lập, và $e \notin I$ với $I \cup \{e\}$ phụ thuộc. Khi đó $I \cup \{e\}$ chứa đúng một mạch $C(e, I)$, và $e \in C(e, I)$. Với $f \in I \cup \{e\}$, tập $(I \cup \{e\}) \setminus \{f\}$ độc lập khi và chỉ khi $f \in C(e, I)$. Đặc biệt, nếu $B$ là một cơ sở và $e \notin B$, thì $(B \cup \{e\}) \setminus \{f\}$ là một cơ sở khi và chỉ khi $f \in C(e, B)$.
:::

::: proof
Tập $I \cup \{e\}$ phụ thuộc, nên nó chứa một mạch. Mỗi mạch trong nó đều chứa $e$, vì $I$ độc lập. Nếu nó chứa hai mạch khác nhau, thì (C3) sẽ cho một mạch nằm trong $I$. Vậy mạch $C(e, I)$ là duy nhất. Nếu $f \in C(e, I)$, thì $(I \cup \{e\}) \setminus \{f\}$ không chứa mạch nào, vì mạch duy nhất của $I \cup \{e\}$ chứa $f$; vậy tập đó độc lập. Nếu $f \notin C(e, I)$, thì $(I \cup \{e\}) \setminus \{f\}$ chứa $C(e, I)$ và phụ thuộc. Với một cơ sở $B$ và $e \notin B$, tập $B \cup \{e\}$ phụ thuộc do tính tối đại, và $(B \cup \{e\}) \setminus \{f\}$ có $\lvert B \rvert$ phần tử, nên nó là một cơ sở khi và chỉ khi nó độc lập (@prop:mtd-bases).
:::

Mạch $C(e, B)$ là **mạch cơ bản** của $e$ đối với cơ sở $B$. Với một cây khung $T$ của một đồ thị liên thông và một cạnh $e \notin T$, đó là chu trình duy nhất của $T \cup \{e\}$ (@prop:tree-exchange). Với một matroid vectơ có cơ sở $B$, viết $\varphi(e) = \sum_{b \in B} \lambda_b \varphi(b)$. Khi đó $C(e, B) = \{e\} \cup \{ b : \lambda_b \neq 0 \}$, tức là giá của hệ thức.

::: example ex:mtd-k4-circuits (Các mạch của $K_4$)
Cho các đỉnh của $K_4$ là $1, 2, 3, 4$, và gọi tên mỗi cạnh bằng hai đầu mút của nó. Matroid chu trình $M(K_4)$ có hạng $3$ và bảy mạch: bốn tam giác
$$ \{12, 13, 23\}, \quad \{12, 14, 24\}, \quad \{13, 14, 34\}, \quad \{23, 24, 34\} , $$
và ba chu trình độ dài 4 là $\{12, 23, 34, 14\}$, $\{12, 24, 34, 13\}$ và $\{13, 23, 24, 14\}$. Lấy hình sao $T = \{12, 13, 14\}$ làm cơ sở. Các mạch cơ bản của ba cạnh còn lại là các tam giác $C(23, T) = \{12, 13, 23\}$, $C(24, T) = \{12, 14, 24\}$ và $C(34, T) = \{13, 14, 34\}$. Loại trừ $12$ khỏi hai mạch đầu: hợp của chúng bỏ đi $12$ là $\{13, 23, 14, 24\}$, một chu trình độ dài 4. Loại trừ $13$ khỏi chu trình này và tam giác $\{13, 14, 34\}$: hợp của chúng bỏ đi $13$ là $\{14, 23, 24, 34\}$. Cạnh $14$ không nằm trên chu trình nào trong tập này, nên mạch duy nhất trong tập là tam giác $\{23, 24, 34\}$.
:::

## Loại trừ mạnh

Luật (C3) cho một mạch không chứa $e$, nhưng không nói gì về những phần tử khác mà mạch đó chứa. Một dạng mạnh hơn đưa một phần tử đã chọn vào mạch. @fig:mtd-circuits minh họa dạng này trong một đồ thị.

::: proposition prop:mtd-strong-elimination (Loại trừ mạnh) {lean="none: Mathlib has `Matroid.IsCircuit.strong_elimination`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $C_1$ và $C_2$ là hai mạch khác nhau của một matroid, $e \in C_1 \cap C_2$, và $f \in C_1 \setminus C_2$. Khi đó có một mạch $C_3$ sao cho $f \in C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$.
:::

::: proof
Giả sử mệnh đề sai, và trong mọi bộ $C_1, C_2, e, f$ làm mệnh đề sai, lấy một bộ có $\lvert C_1 \cup C_2 \rvert$ nhỏ nhất. Theo (C3), có một mạch $C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$, và $f \notin C_3$ vì bộ đã chọn làm mệnh đề sai. Mạch $C_3$ không nằm trong $C_1$: nếu nằm trong $C_1$ thì nó là một tập con thực sự của $C_1$, vì $e \notin C_3$, trái với (C2). Vậy $C_3$ chứa một phần tử $g \in C_2 \setminus C_1$.

Bây giờ xét $C_2$ và $C_3$, với $g \in C_2 \cap C_3$ và $e \in C_2 \setminus C_3$. Hợp của chúng nằm trong $C_1 \cup C_2$ và không chứa $f$, nên $\lvert C_2 \cup C_3 \rvert < \lvert C_1 \cup C_2 \rvert$. Theo cách chọn bộ sai nhỏ nhất, có một mạch $C_4$ sao cho $e \in C_4 \subseteq (C_2 \cup C_3) \setminus \{g\}$.

Cuối cùng, xét $C_1$ và $C_4$, với $e \in C_1 \cap C_4$ và $f \in C_1 \setminus C_4$, vì $f \notin C_2 \cup C_3$. Hợp của chúng nằm trong $C_1 \cup C_2$ và không chứa $g$, vì $g \notin C_1$ và $g \notin C_4$. Vậy $\lvert C_1 \cup C_4 \rvert < \lvert C_1 \cup C_2 \rvert$, và có một mạch $C_5$ sao cho $f \in C_5 \subseteq (C_1 \cup C_4) \setminus \{e\} \subseteq (C_1 \cup C_2) \setminus \{e\}$. Điều này mâu thuẫn với việc bộ $C_1, C_2, e, f$ làm mệnh đề sai.
:::

::: figure fig:mtd-circuits {fig=d13-mtd-circuits width=0.9}
Phép loại trừ trong một đồ thị gồm hai đỉnh $u$, $v$ và ba đường đi giữa chúng: cạnh $e = uv$, một đường đi bên trái và một đường đi bên phải. Bên trái: chu trình $C_1$ qua $e$ và đường đi bên trái. Ở giữa: chu trình $C_2$ qua $e$ và đường đi bên phải. Bên phải: chu trình $C_3$ trong $(C_1 \cup C_2) \setminus \{e\}$. Mỗi cạnh $f$ của đường đi bên trái nằm trong $C_1 \setminus C_2$ và trong $C_3$, đúng như phép loại trừ mạnh bảo đảm.
:::

::: check chk:mtd-circuits

1. Tìm mọi mạch của matroid chu trình của đồ thị có ba đỉnh, các cạnh $12$, $23$, $13$, và một khuyên tại đỉnh $1$.
2. Trong matroid của @sec:mtd-opening, tìm các mạch cơ bản của $c$ và của $e$ đối với cơ sở $abd$.
3. Chỉ ra rằng trong một matroid vectơ, hai mạch khác nhau $C_1$, $C_2$ qua $e$ cho một hệ thức có hệ số bằng không tại $e$, và dùng hệ thức đó để giải thích (C3) cho các vectơ.
:::
