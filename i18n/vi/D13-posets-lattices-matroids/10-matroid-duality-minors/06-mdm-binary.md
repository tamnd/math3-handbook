---
title: "Matroid nhị phân"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/06-mdm-binary.md
source_hash: "b68c96c7"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{F}_2$ có hai phần tử $0$ và $1$, với $1 + 1 = 0$. Một **matroid nhị phân** là một matroid biểu diễn được trên $\mathbb{F}_2$. Trên $\mathbb{F}_2$, hệ số khác không duy nhất là $1$, nên một hệ thức tuyến tính giữa các cột nói rằng một tập cột có tổng bằng $0$. Nhờ đó các matroid nhị phân dễ mô tả. Định lý chính của mục này nêu bốn cách mô tả, và một trong số đó dùng một minor cấm.

## Đối mạch cơ bản

Cho $M$ là một matroid trên $E$ với một cơ sở $B$. Với $e \notin B$ ta có mạch cơ bản $C(e, B)$ của @prop:mtd-fundamental. Về phía đối ngẫu, phần 2 của @thm:mdm-dual cho biết $E \setminus B$ là một cơ sở của $M^{*}$. Vậy mỗi $b \in B$ có một mạch cơ bản trong $M^{*}$ đối với $E \setminus B$. Ta viết $C^{*}(b, B)$ cho mạch đó và gọi nó là *đối mạch cơ bản* của $b$. Nó là một đối mạch của $M$, và $C^{*}(b, B) \cap B = \{b\}$.

::: lemma lem:mdm-fundamental-pair (Mạch cơ bản và đối mạch cơ bản) {lean="none: Mathlib has `Matroid.fundCircuit` and `Matroid.fundCocircuit` but not this statement at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $B$ là một cơ sở của $M$, cho $b \in B$ và $e \notin B$. Khi đó $e \in C^{*}(b, B)$ khi và chỉ khi $b \in C(e, B)$.
:::

::: proof
Áp dụng @prop:mtd-fundamental cho $M^{*}$ và cơ sở $E \setminus B$ của nó. Khi đó $e \in C^{*}(b, B)$ khi và chỉ khi $((E \setminus B) \cup \{b\}) \setminus \{e\}$ là một cơ sở của $M^{*}$. Theo phần 2 của @thm:mdm-dual, điều này xảy ra khi và chỉ khi phần bù $(B \setminus \{b\}) \cup \{e\}$ là một cơ sở của $M$. Theo @prop:mtd-fundamental cho $M$, điều này xảy ra khi và chỉ khi $b \in C(e, B)$.
:::

Với một cơ sở $B$ của $M$, gọi $N_B$ là ma trận trên $\mathbb{F}_2$ có các hàng đánh chỉ số bởi $B$ và các cột đánh chỉ số bởi $E$, xây dựng như sau. Cột của $b \in B$ là vectơ đơn vị của hàng $b$. Với $e \notin B$, phần tử ở hàng $b$ bằng $1$ khi và chỉ khi $b \in C(e, B)$. Theo @lem:mdm-fundamental-pair, hàng $b$ của $N_B$ có phần tử $1$ tại đúng các cột thuộc $C^{*}(b, B)$.

Nếu $M$ là nhị phân thì $M = M[N_B]$. Thật vậy, @prop:mdm-standard-form cho một biểu diễn $(I_r \mid D)$ trên $\mathbb{F}_2$, trong đó cột của $e \notin B$ có phần tử khác không tại đúng các hàng thuộc $C(e, B) \setminus \{e\}$. Phần tử khác không duy nhất trong $\mathbb{F}_2$ là $1$, nên ma trận này là $N_B$.

## Bốn cách mô tả

::: theorem thm:mdm-binary (Matroid nhị phân) {lean="none: Mathlib has no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên một tập hữu hạn $E$. Bốn điều kiện sau là tương đương.

1. $M$ là nhị phân.
2. Với mỗi mạch $C$ và mỗi đối mạch $D$ của $M$, số $\lvert C \cap D \rvert$ là số chẵn.
3. $M = M[N_B]$ với mỗi cơ sở $B$ của $M$.
4. $M$ không có minor nào đẳng cấu với $U_{2,4}$.
:::

::: proof
Ta chứng minh 1 $\Rightarrow$ 3 $\Rightarrow$ 1, rồi 1 $\Rightarrow$ 2 $\Rightarrow$ 3, và cuối cùng 1 $\Rightarrow$ 4 $\Rightarrow$ 3.

1 $\Rightarrow$ 3 là nhận xét trước định lý. 3 $\Rightarrow$ 1: $N_B$ là một ma trận trên $\mathbb{F}_2$.

1 $\Rightarrow$ 2. Cho $M = M[A]$ trên $\mathbb{F}_2$, với $A$ có hạng $r$ và có $r$ hàng (@prop:mdm-standard-form). Cho $D$ là một đối mạch. Theo @prop:mdm-cocircuits, $H = E \setminus D$ là một siêu phẳng, nên các cột của $H$ sinh ra một không gian con $W$ có số chiều $r - 1$. Bổ sung một vectơ vào một cơ sở của $W$ để được một cơ sở của $\mathbb{F}_2^r$ (@thm:basis-exists). Theo @prop:map-from-basis, có một ánh xạ tuyến tính $f : \mathbb{F}_2^r \to \mathbb{F}_2$ bằng $0$ trên cơ sở của $W$ và bằng $1$ trên vectơ mới. Hạt nhân của nó là $W$. Với $e \in D$ ta có $e \notin \operatorname{cl}(H)$, nên $a_e \notin W$ và $f(a_e) = 1$. Với $e \in H$ ta có $f(a_e) = 0$. Bây giờ cho $C$ là một mạch. Các cột của nó phụ thuộc tối tiểu, nên mỗi cột có hệ số $1$ trong hệ thức, và $\sum_{e \in C} a_e = 0$. Áp dụng $f$: số các $e \in C \cap D$ bằng $0$ trong $\mathbb{F}_2$, tức là một số chẵn.

2 $\Rightarrow$ 3. Cho $B$ là một cơ sở, và gọi $n_e$ là cột của $e$ trong $N_B$. Trước hết ta chỉ ra rằng mỗi đối mạch $D$ bằng hiệu đối xứng $D'$ của các tập $C^{*}(b, B)$ với $b \in D \cap B$. Vì $C^{*}(b, B) \cap B = \{b\}$, hai tập $D'$ và $D$ có cùng các phần tử trong $B$. Với $e \notin B$, mạch $C(e, B)$ nằm trong $B \cup \{e\}$ và có chung với $D$ một số chẵn phần tử. Vậy $e \in D$ khi và chỉ khi $\lvert C(e, B) \cap D \cap B \rvert$ là số lẻ. Theo @lem:mdm-fundamental-pair, số này bằng số các $b \in D \cap B$ sao cho $e \in C^{*}(b, B)$. Vậy $e \in D$ khi và chỉ khi $e \in D'$.

Cho $C$ là một mạch của $M$. Phần tử ở hàng $b$ của $\sum_{e \in C} n_e$ bằng $\lvert C \cap C^{*}(b, B) \rvert$ theo modulo 2, và số này bằng $0$ theo điều kiện 2. Vậy $C$ phụ thuộc trong $M[N_B]$, và mọi tập phụ thuộc trong $M$ cũng vậy. Bây giờ cho $X$ là một tập độc lập trong $M$. Giả sử $\sum_{e \in Y} n_e = 0$ với một tập khác rỗng $Y \subseteq X$. Mở rộng $Y$ thành một cơ sở $B'$ và lấy $y \in Y$. Đối mạch $D = C^{*}(y, B')$ chỉ có chung với $Y$ phần tử $y$. Theo bước đầu, tổng các phần tử của $n_e$ ở các hàng $b \in D \cap B$ bằng $1$ khi và chỉ khi $e \in D$. Cộng các hàng này của hệ thức, ta được $\lvert D \cap Y \rvert = 1$ trong $\mathbb{F}_2$ ở vế trái và $0$ ở vế phải. Vậy $X$ độc lập trong $M[N_B]$.

1 $\Rightarrow$ 4. Theo phần 3 của @prop:mdm-representable-dual, mỗi minor của một matroid nhị phân là nhị phân. Theo @prop:mdm-line, $U_{2,4}$ không là nhị phân, và mọi matroid đẳng cấu với nó cũng vậy.

4 $\Rightarrow$ 3. Giả sử 4 đúng và 3 sai. Ta gọi một minor $K$ của $M$ là xấu nếu $K \neq M[N_B]$ với một cơ sở $B$ nào đó của $K$. Lấy một minor xấu $K$ có ít phần tử nhất, và cố định một cơ sở $B$ như vậy. Đặt $K' = M[N_B]$, một matroid nhị phân trên cùng tập $E$, và đặt $k = \lvert B \rvert$. Theo phần 3 của @prop:mdm-minors, mỗi minor của $K$ là một minor của $M$.

(a) Trong $K'$, cột của $e \notin B$ là tổng các cột của $C(e, B) \setminus \{e\}$. Vậy $B$ là một cơ sở của $K'$, và $e$ có cùng mạch cơ bản trong $K$ và trong $K'$ (@prop:mtd-fundamental). Do đó một tập $(B \setminus \{f\}) \cup \{e\}$ là một cơ sở của $K$ khi và chỉ khi nó là một cơ sở của $K'$.

(b) Cho $g \in B$. Theo @prop:mtd-fundamental, $f \in C(e, B) \setminus \{g\}$ khi và chỉ khi $((B \setminus \{g\}) \cup \{e\}) \setminus \{f\}$ là một cơ sở của $K / g$. Vậy ma trận $N_{B \setminus \{g\}}$ của $K / g$ là $N_B$ bỏ đi hàng và cột của $g$. Theo chứng minh của @prop:mdm-representable-dual, ma trận này biểu diễn $K' / g$. Theo cách chọn $K$, ta có $K / g = K' / g$. Các cơ sở của $K / g$ là các tập $Z \setminus \{g\}$ với $Z$ là một cơ sở của $K$ chứa $g$. Vậy một tập có phần tử chung với $B$ là một cơ sở của $K$ khi và chỉ khi nó là một cơ sở của $K'$.

(c) Cho $e \notin B$. Tương tự, $K \setminus e = K' \setminus e$, nên một tập thiếu ít nhất một phần tử của $E \setminus B$ là một cơ sở của $K$ khi và chỉ khi nó là một cơ sở của $K'$.

Hai matroid có cùng hạng $k$ và khác nhau, nên có một tập $Y$ là cơ sở của đúng một trong hai matroid. Theo (b) và (c), $Y = E \setminus B$. Vậy $\lvert Y \rvert = k$. Nếu $k \le 1$ thì $Y$ thuộc trường hợp của (a). Vậy $k \ge 2$. Không phần tử $y \in Y$ nào là phần tử khuyên: theo (a), một phần tử khuyên của $K$ là một phần tử khuyên của $K'$, và khi đó $Y$ không là cơ sở của matroid nào trong hai matroid.

(d) Giả sử $k \ge 3$. Lấy $y \in Y$ và $b \in C(y, B) \setminus \{y\}$. Theo (a), $(B \setminus \{b\}) \cup \{y\}$ là một cơ sở của cả hai matroid. Các cơ sở của $K / y \setminus b$ là các tập $Z \setminus \{y\}$ với $Z$ là một cơ sở của $K$ sao cho $y \in Z$ và $b \notin Z$, và điều tương tự đúng với $K'$. Vậy $B \setminus \{b\}$ là một cơ sở của cả hai minor. Với $x \in Y \setminus \{y\}$ và $f \in B \setminus \{b\}$, tập $(B \setminus \{b, f\}) \cup \{x, y\}$ có phần tử chung với $B$, vì $k \ge 3$. Theo (b) và @prop:mtd-fundamental, hai minor có cùng các mạch cơ bản đối với $B \setminus \{b\}$, nên có cùng ma trận $N_0$. Theo cách chọn $K$, ta có $K / y \setminus b = M[N_0]$. Minor $K' / y \setminus b$ là nhị phân, nên nó bằng $M[N_0]$ theo 1 $\Rightarrow$ 3. Nhưng $Y \setminus \{y\}$ là cơ sở của đúng một trong hai minor. Đây là một mâu thuẫn.

(e) Vậy $k = 2$, với $B = \{b_1, b_2\}$ và $Y = \{y_1, y_2\}$. Giả sử một mạch $C(y_i, B)$ nào đó gồm hai phần tử, chẳng hạn $\{b, y_i\}$. Khi đó $y_i \in \operatorname{cl}(\{b\})$ và $b \in \operatorname{cl}(\{y_i\})$ trong cả hai matroid. Vậy $Y$ và $(Y \setminus \{y_i\}) \cup \{b\}$ có cùng bao đóng và cùng hạng trong mỗi matroid. Tập thứ hai có phần tử chung với $B$, nên theo (b), $Y$ là một cơ sở của $K$ khi và chỉ khi nó là một cơ sở của $K'$. Điều này sai, nên $C(y_1, B) = \{b_1, b_2, y_1\}$ và $C(y_2, B) = \{b_1, b_2, y_2\}$. Khi đó $y_1$ và $y_2$ có cùng cột $(1, 1)$ trong $N_B$, nên $Y$ không là cơ sở của $K'$. Do đó $Y$ là một cơ sở của $K$. Theo (a), các tập $\{b_1, b_2\}$ và $\{b_i, y_j\}$ là các cơ sở của $K$. Vậy mỗi cặp là một cơ sở, và $K \cong U_{2,4}$. Điều này mâu thuẫn với 4.
:::

Điều kiện 2 cho một phép thử nhanh với đồ thị.

::: example ex:mdm-graphs-binary (Matroid chu trình là nhị phân)
Cho $G$ là một đồ thị. Một chu trình $C$ và một lát cắt tối tiểu $D$ của $G$ có chung một số chẵn cạnh. Thật vậy, khi bỏ $D$ đi, một thành phần của $G$ tách thành hai phần với các tập đỉnh $S$ và $S'$, và do tính tối tiểu, mỗi cạnh của $D$ nối $S$ với $S'$. Một hành trình đi một vòng quanh $C$ thì đi từ $S$ sang $S'$ rồi trở lại, nên nó dùng một số chẵn cạnh của $D$. Các mạch của $M(G)$ là các chu trình, và các đối mạch là các lát cắt tối tiểu (@prop:mdm-bonds). Theo @thm:mdm-binary, $M(G)$ là nhị phân. Ma trận của đoạn tiếp theo, đọc trên $\mathbb{F}_2$, nơi $-1 = 1$, là một biểu diễn: đó là ma trận liên thuộc đỉnh-cạnh với một cột bằng không cho mỗi khuyên.
:::

## Matroid chính quy và minor cấm

::: definition def:mdm-regular (Matroid chính quy) {lean="none: Mathlib has no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Một **matroid chính quy** là một matroid biểu diễn được trên mọi trường.
:::

Mỗi matroid chu trình là chính quy. Theo @prop:mtd-graphs, trên mọi trường, $M(G)$ là matroid của các vectơ @eq:mtd-edge-vector. Cột của một cạnh có $1$ ở hàng của đầu và $-1$ ở hàng của đuôi của cạnh đó, và một khuyên có cột bằng không. Theo phần 3 của @prop:mdm-representable-dual, mỗi matroid đối đồ thị cũng là chính quy.

::: definition def:mdm-excluded-minor (Minor cấm) {lean="none: Mathlib has `Matroid.IsMinor` but no excluded minors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $\mathcal{C}$ là một lớp matroid chứa mọi minor của mỗi matroid trong lớp đó và mọi matroid đẳng cấu với một thành viên. Một **minor cấm** đối với $\mathcal{C}$ là một matroid không thuộc $\mathcal{C}$, trong khi mọi minor của nó, trừ chính nó, đều thuộc $\mathcal{C}$.
:::

Một matroid thuộc $\mathcal{C}$ khi và chỉ khi nó không có minor nào đẳng cấu với một minor cấm đối với $\mathcal{C}$. Thật vậy, nếu $M \notin \mathcal{C}$ thì một minor nhỏ nhất của $M$ nằm ngoài $\mathcal{C}$ là một minor cấm. Theo @thm:mdm-binary, các matroid đẳng cấu với $U_{2,4}$ là các minor cấm đối với lớp các matroid nhị phân. @sec:mdm-frontier phát biểu các minor cấm của một số lớp khác.

::: check chk:mdm-binary

1. Viết $N_B$ cho $M(K_4)$ và cơ sở $B = \{12, 13, 14\}$, với tên các cạnh của @ex:mdm-k4-minors.
2. Kiểm tra điều kiện 2 của @thm:mdm-binary cho $U_{2,3}$.
3. $U_{3,5}$ có là nhị phân không? Tìm một minor đẳng cấu với $U_{2,4}$, hoặc chỉ ra rằng không có minor nào như vậy.
:::
