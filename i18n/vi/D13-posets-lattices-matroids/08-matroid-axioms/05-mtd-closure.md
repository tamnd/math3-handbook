---
title: "Bao đóng, phẳng và siêu phẳng"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/05-mtd-closure.md
source_hash: "e776a5d6"
translator: agent
reviewed_by: ""
---

Bao tuyến tính của một tập vectơ chứa những vectơ không thêm gì mới vào tập đó. Mục này định nghĩa cùng khái niệm đó trong mỗi matroid. Kết quả là một toán tử bao đóng theo nghĩa của @sec:dml-closure với thêm một luật, luật trao đổi; luật này lại đặc trưng cho matroid. Các tập đóng, tức là các phẳng (flat), là chủ đề của Chương 9.

## Bao đóng

::: definition def:mtd-closure (Bao đóng) {lean="none: Mathlib has `Matroid.closure`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$. **Bao đóng trong matroid** được định nghĩa như sau: bao đóng của một tập $A \subseteq E$ trong $M$ là
$$ \operatorname{cl}(A) = \{ e \in E : r(A \cup \{e\}) = r(A) \} . $$ {#eq:mtd-closure}
Một tập $A$ *sinh ra* $e$ nếu $e \in \operatorname{cl}(A)$.
:::

Mỗi $e \in A$ có $r(A \cup \{e\}) = r(A)$, nên $A \subseteq \operatorname{cl}(A)$. Với một matroid vectơ $M[\varphi]$, bao đóng của $A$ là tập các phần tử $e$ có $\varphi(e)$ nằm trong bao tuyến tính của các vectơ của $A$. Đặc biệt, trong mọi matroid, $\operatorname{cl}(\emptyset)$ là tập các phần tử khuyên của $M$.

Các mạch cũng mô tả được bao đóng. *Với $e \notin A$, ta có $e \in \operatorname{cl}(A)$ khi và chỉ khi có một mạch $C$ sao cho $e \in C \subseteq A \cup \{e\}$.* Thật vậy, cho $I$ là một cơ sở của $A$. Nếu $r(A \cup \{e\}) = r(A)$, thì $I \cup \{e\}$ phụ thuộc, và mạch $C(e, I)$ của @prop:mtd-fundamental nằm trong $A \cup \{e\}$ và chứa $e$. Ngược lại, cho $C$ là một mạch như vậy. Khi đó $A \cup C = A \cup \{e\}$ và $A \cap C = C \setminus \{e\}$, và (R3) cho
$$ r(A \cup \{e\}) + r(C \setminus \{e\}) \le r(A) + r(C) . $$
Vì $r(C) = \lvert C \rvert - 1 = r(C \setminus \{e\})$, ta được $r(A \cup \{e\}) \le r(A)$.

Nhắc lại từ @sec:dml-closure rằng một toán tử bao đóng trên $E$ là một ánh xạ $A \mapsto \overline{A}$ trên các tập con của $E$ có ba tính chất: $A \subseteq \overline{A}$; nếu $A \subseteq B$ thì $\overline{A} \subseteq \overline{B}$; và $\overline{\overline{A}} = \overline{A}$. Chương 4 viết $\overline{A}$; trong chương này ta viết $\operatorname{cl}(A)$.

::: theorem thm:mtd-closure (Các luật của bao đóng) {lean="none: Mathlib has `Matroid.closure` and `Matroid.closure_exchange`; the converse is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $E$ là một tập hữu hạn.

1. Bao đóng của một matroid trên $E$ là một toán tử bao đóng, và nó có *luật trao đổi*:
   - (CL4) nếu $e \notin \operatorname{cl}(A)$ và $e \in \operatorname{cl}(A \cup \{f\})$, thì $f \in \operatorname{cl}(A \cup \{e\})$.
2. Ngược lại, cho $\operatorname{cl}$ là một toán tử bao đóng trên $E$ có (CL4). Gọi $\mathcal{I}$ là họ các tập $I \subseteq E$ có $e \notin \operatorname{cl}(I \setminus \{e\})$ với mọi $e \in I$. Khi đó $(E, \mathcal{I})$ là một matroid, và bao đóng của nó là $\operatorname{cl}$. Không có matroid nào khác trên $E$ có bao đóng này.
:::

Trong một không gian vectơ, luật trao đổi là quen thuộc. Nếu $v$ không thuộc bao tuyến tính của $A$ nhưng thuộc bao tuyến tính của $A \cup \{w\}$, thì $v = a + \lambda w$ với $a$ thuộc bao tuyến tính của $A$ và $\lambda \neq 0$. Vậy $w = \lambda^{-1}(v - a)$ thuộc bao tuyến tính của $A \cup \{v\}$.

::: proof
Phần 1. Trước hết, $r(\operatorname{cl}(A)) = r(A)$. Từng phần tử của $\operatorname{cl}(A)$ không làm tăng hạng của $A$. Theo bổ đề trong chứng minh của @thm:mtd-rank (bổ đề đó chỉ dùng (R1) đến (R3)), mọi phần tử đó cùng lúc cũng không làm tăng hạng. Bây giờ đến bốn luật.

- Ta đã thấy $A \subseteq \operatorname{cl}(A)$.
- Cho $A \subseteq B$ và $e \in \operatorname{cl}(A)$. Áp dụng (R3) cho $A \cup \{e\}$ và $B$. Giao của chúng chứa $A$, nên hạng của giao ít nhất là $r(A) = r(A \cup \{e\})$. Vậy $r(B \cup \{e\}) \le r(A \cup \{e\}) + r(B) - r(A) = r(B)$, và $e \in \operatorname{cl}(B)$.
- Cho $e \in \operatorname{cl}(\operatorname{cl}(A))$. Khi đó $r(A \cup \{e\}) \le r(\operatorname{cl}(A) \cup \{e\}) = r(\operatorname{cl}(A)) = r(A)$, nên $e \in \operatorname{cl}(A)$. Cùng với luật thứ nhất, $\operatorname{cl}(\operatorname{cl}(A)) = \operatorname{cl}(A)$.
- (CL4). Ta có $r(A \cup \{e\}) = r(A) + 1$ và $r(A \cup \{e, f\}) = r(A \cup \{f\})$. Theo @eq:mtd-unit, $r(A \cup \{f\}) \le r(A) + 1$. Vậy $r(A) + 1 = r(A \cup \{e\}) \le r(A \cup \{e, f\}) = r(A \cup \{f\}) \le r(A) + 1$. Mọi số này bằng nhau, nên $r(A \cup \{e, f\}) = r(A \cup \{e\})$, và $f \in \operatorname{cl}(A \cup \{e\})$.

Phần 2. Kế hoạch: hai bổ đề cho (I3), và một phép so sánh thứ ba cho bao đóng.

(I1) đúng mà không có điều kiện nào phải kiểm tra. (I2): cho $I \in \mathcal{I}$, $J \subseteq I$ và $e \in J$. Khi đó $\operatorname{cl}(J \setminus \{e\}) \subseteq \operatorname{cl}(I \setminus \{e\})$, và tập này không chứa $e$.

*Bổ đề 1. Nếu $I \in \mathcal{I}$ và $x \notin \operatorname{cl}(I)$, thì $I \cup \{x\} \in \mathcal{I}$.* Phần tử $x$ không thuộc $\operatorname{cl}(I) = \operatorname{cl}((I \cup \{x\}) \setminus \{x\})$. Cho $e \in I$, và giả sử $e \in \operatorname{cl}((I \setminus \{e\}) \cup \{x\})$. Vì $e \notin \operatorname{cl}(I \setminus \{e\})$, (CL4) cho $x \in \operatorname{cl}(I)$, điều này sai.

*Bổ đề 2. Nếu $I, J \in \mathcal{I}$ và $J \subseteq \operatorname{cl}(I)$, thì $\lvert J \rvert \le \lvert I \rvert$.* Ta quy nạp theo $\lvert I \setminus J \rvert$. Nếu $I \subseteq J$ và $y \in J \setminus I$, thì $y \in \operatorname{cl}(I) \subseteq \operatorname{cl}(J \setminus \{y\})$, trái với $J \in \mathcal{I}$. Vậy $I \subseteq J$ buộc $J = I$. Bây giờ cho $x \in I \setminus J$. Nếu $J \subseteq \operatorname{cl}(I \setminus \{x\})$, thì giả thiết quy nạp cho cặp $I \setminus \{x\}$, $J$ cho $\lvert J \rvert \le \lvert I \rvert - 1$. Nếu không, lấy $y \in J$ với $y \notin \operatorname{cl}(I \setminus \{x\})$; khi đó $y \notin I$. Đặt $I' = (I \setminus \{x\}) \cup \{y\}$, tập này thuộc $\mathcal{I}$ theo Bổ đề 1. Vì $y \in \operatorname{cl}(I) = \operatorname{cl}((I \setminus \{x\}) \cup \{x\})$, (CL4) cho $x \in \operatorname{cl}(I')$. Vậy $I \subseteq \operatorname{cl}(I')$ và $J \subseteq \operatorname{cl}(I) \subseteq \operatorname{cl}(\operatorname{cl}(I')) = \operatorname{cl}(I')$. Vì $\lvert I' \setminus J \rvert = \lvert I \setminus J \rvert - 1$, giả thiết quy nạp cho $\lvert J \rvert \le \lvert I' \rvert = \lvert I \rvert$.

(I3): cho $I, J \in \mathcal{I}$ với $\lvert I \rvert < \lvert J \rvert$. Nếu $I \cup \{e\} \notin \mathcal{I}$ với mọi $e \in J \setminus I$, thì theo Bổ đề 1, mỗi phần tử $e$ như vậy nằm trong $\operatorname{cl}(I)$, nên $J \subseteq \operatorname{cl}(I)$, và Bổ đề 2 cho $\lvert J \rvert \le \lvert I \rvert$, điều này sai.

Bao đóng. Gọi $\operatorname{cl}_M$ là bao đóng của matroid $M = (E, \mathcal{I})$, cho $A \subseteq E$, và cho $I$ là một cơ sở của $A$ trong $M$. Mỗi $a \in A \setminus I$ có $I \cup \{a\} \notin \mathcal{I}$, nên $a \in \operatorname{cl}(I)$ theo Bổ đề 1. Vậy $I \subseteq A \subseteq \operatorname{cl}(I)$, và $\operatorname{cl}(A) = \operatorname{cl}(I)$. Một cơ sở của $A \cup \{e\}$ chứa $I$ thì là $I$ hoặc $I \cup \{e\}$, nên $e \in \operatorname{cl}_M(A)$ khi và chỉ khi $e \in I$ hoặc $I \cup \{e\} \notin \mathcal{I}$. Điều tương tự đúng với $\operatorname{cl}(I)$: nếu $e \notin I$ và $e \notin \operatorname{cl}(I)$, thì $I \cup \{e\} \in \mathcal{I}$ theo Bổ đề 1; nếu $e \notin I$ và $e \in \operatorname{cl}(I)$, thì $e \in \operatorname{cl}((I \cup \{e\}) \setminus \{e\})$ và $I \cup \{e\} \notin \mathcal{I}$. Vậy $\operatorname{cl}_M(A) = \operatorname{cl}(I) = \operatorname{cl}(A)$.

Cuối cùng, một matroid được xác định bởi bao đóng của nó, vì $I$ độc lập khi và chỉ khi $e \notin \operatorname{cl}(I \setminus \{e\})$ với mọi $e \in I$. Nếu $I$ độc lập, thì $r(I \setminus \{e\}) = \lvert I \rvert - 1 < r(I)$. Nếu $I$ phụ thuộc, thì nó chứa một mạch $C$; với $e \in C$, ta được $e \in \operatorname{cl}(C \setminus \{e\}) \subseteq \operatorname{cl}(I \setminus \{e\})$ theo cách mô tả bao đóng bằng mạch.
:::

::: example ex:mtd-convex (Một toán tử bao đóng không có luật trao đổi)
Cho $E$ là một tập hữu hạn các điểm trong mặt phẳng, và cho $\operatorname{cl}(A)$ là tập các điểm của $E$ nằm trong bao lồi của $A$. Đây là một toán tử bao đóng. Lấy ba điểm $p$, $m$, $q$ trên một đường thẳng, với $m$ nằm giữa $p$ và $q$, và $A = \{p\}$. Khi đó $m \notin \operatorname{cl}(\{p\})$ và $m \in \operatorname{cl}(\{p, q\})$, nhưng $q \notin \operatorname{cl}(\{p, m\})$. Vậy (CL4) không đúng, và bao đóng này không phải là bao đóng của một matroid.
:::

## Phẳng và siêu phẳng

::: definition def:mtd-flat (Phẳng và siêu phẳng) {lean="none: Mathlib has the structure `Matroid.IsFlat`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$. Một **phẳng** của $M$ là một tập $F \subseteq E$ với $\operatorname{cl}(F) = F$. Một **siêu phẳng của matroid** $M$ là một phẳng của $M$ có hạng $r(M) - 1$.
:::

Vậy một phẳng là một tập mà ta không thể thêm phần tử nào vào nó mà không làm tăng hạng. Trong một matroid vectơ gồm các vectơ của $V$, các phẳng là các tập $\{ e : \varphi(e) \in U \}$ với $U$ là các không gian con của $V$. Trong matroid của @sec:mtd-opening, tập $\{a, b, c\}$ là một siêu phẳng: nó có hạng 2, và thêm $d$ hoặc $e$ làm tăng hạng lên 3.

::: proposition prop:mtd-flats (Phẳng) {lean="none: Mathlib has `Matroid.IsFlat` and `Matroid.closure`; the statement on chains of flats is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ với bao đóng $\operatorname{cl}$ và hàm hạng $r$.

1. Các phẳng của $M$ tạo thành một hệ tập đóng trên $E$, và $\operatorname{cl}(A)$ là giao của mọi phẳng chứa $A$.
2. Nếu $F \subsetneq G$ là các phẳng, thì $r(F) < r(G)$. Phẳng duy nhất có hạng $r(M)$ là $E$.
3. Nếu $F$ là một phẳng và $e \notin F$, thì $\operatorname{cl}(F \cup \{e\})$ là một phẳng có hạng $r(F) + 1$. Nếu $F \subsetneq G$ là các phẳng và không có phẳng nào nằm thực sự giữa chúng, thì $G = \operatorname{cl}(F \cup \{e\})$ với mọi $e \in G \setminus F$, và $r(G) = r(F) + 1$.
4. Cho $F$ là một phẳng. Mỗi xích các phẳng $\operatorname{cl}(\emptyset) = F_0 \subsetneq F_1 \subsetneq \dots \subsetneq F_k = F$ không thể làm mịn thêm bằng một phẳng khác thì có $k = r(F)$, và $r(F_i) = i$ với mọi $i$. Các siêu phẳng chính là các phẳng tối đại trong số các phẳng khác $E$.
:::

::: proof
Phần 1. Theo @thm:mtd-closure, ánh xạ $\operatorname{cl}$ là một toán tử bao đóng. Theo @prop:dml-closure-operator, các tập bất động của nó, tức là các phẳng, tạo thành một hệ tập đóng, và $\operatorname{cl}(A)$ là giao của các phẳng chứa $A$. (Trực tiếp: nếu $F$ và $G$ là các phẳng, thì $\operatorname{cl}(F \cap G) \subseteq \operatorname{cl}(F) \cap \operatorname{cl}(G) = F \cap G$.)

Phần 2. Lấy $e \in G \setminus F$. Vì $F$ là một phẳng, $e \notin \operatorname{cl}(F)$, nên $r(F) < r(F \cup \{e\}) \le r(G)$. Nếu $r(G) = r(M) = r(E)$, thì mỗi $e \in E$ có $r(G) \le r(G \cup \{e\}) \le r(E) = r(G)$, nên $e \in \operatorname{cl}(G) = G$, và $G = E$.

Phần 3. Tập $\operatorname{cl}(F \cup \{e\})$ là một phẳng, và hạng của nó là $r(F \cup \{e\}) = r(F) + 1$, vì $r(\operatorname{cl}(A)) = r(A)$ và $e \notin \operatorname{cl}(F)$. Bây giờ cho $G$ phủ $F$ trong các phẳng, và cho $e \in G \setminus F$. Phẳng $\operatorname{cl}(F \cup \{e\})$ chứa $F \cup \{e\}$ và nằm trong $\operatorname{cl}(G) = G$. Nó không phải là $F$, nên nó là $G$, và $r(G) = r(F) + 1$.

Phần 4. Một xích không thể làm mịn thêm thì đi từ mỗi phẳng đến một phẳng phủ nó. Theo phần 3, hạng tăng đúng 1 ở mỗi bước, và $r(F_0) = r(\operatorname{cl}(\emptyset)) = r(\emptyset) = 0$. Vậy $r(F_i) = i$ và $k = r(F)$. Một phẳng $H \neq E$ là tối đại trong các phẳng như vậy khi và chỉ khi $E$ phủ $H$. Theo phần 3 và phần 2, điều này xảy ra khi và chỉ khi $r(H) = r(E) - 1$.
:::

Vậy hạng của một phẳng là một độ dài, theo nghĩa của xích trong một tập sắp thứ tự. Chương 9 biến điều này thành một định lý về dàn các phẳng.

::: example ex:mtd-k4-flats (Các phẳng của $K_4$)
Trong $M(K_4)$, với các tên của @ex:mtd-k4-circuits, các phẳng như sau.

- Hạng 0: $\emptyset$, vì $K_4$ không có khuyên.
- Hạng 1: sáu cạnh đơn lẻ, vì $K_4$ không có cạnh song song.
- Hạng 2: bốn tam giác, và ba cặp cạnh đối nhau $\{12, 34\}$, $\{13, 24\}$, $\{14, 23\}$. Một tam giác có hạng 2, và mỗi cạnh khác có một đầu mút nằm ngoài tam giác, nên nó làm tăng hạng lên 3. Một cặp cạnh đối nhau có hạng 2, và mỗi cạnh khác nối hai cạnh đó thành một đường đi có ba cạnh, có hạng 3. Một tập gồm hai cạnh có chung một đầu mút không phải là một phẳng: bao đóng của nó là tam giác.
- Hạng 3: toàn bộ tập $E$.

Vậy $M(K_4)$ có $1 + 6 + 7 + 1 = 15$ phẳng, và bảy siêu phẳng của nó là bảy phẳng có hạng 2. @fig:mtd-flats vẽ các phẳng đó theo hạng, với một đoạn nối từ mỗi phẳng đến mỗi phẳng phủ nó. Mỗi cạnh nằm trong hai tam giác và một cặp cạnh đối nhau, nên mỗi phẳng có hạng 1 được phủ bởi ba phẳng có hạng 2.
:::

::: figure fig:mtd-flats {fig=d13-mtd-flats width=0.95}
Mười lăm phẳng của matroid chu trình của $K_4$, xếp theo hạng từ 0 (dưới cùng) đến 3 (trên cùng). Mỗi hình nhỏ cho thấy $K_4$ với các cạnh của phẳng được vẽ đậm. Hàng hạng 2 gồm bốn tam giác và ba cặp cạnh đối nhau; đó là các siêu phẳng. Một đoạn nối hai phẳng khi phẳng ở trên phủ phẳng ở dưới.
:::

::: pitfall pit:mtd-flat-union (Hợp của hai phẳng)
Giao của hai phẳng là một phẳng, nhưng hợp của chúng không nhất thiết là một phẳng. Trong $M(K_4)$, các phẳng $\{12\}$ và $\{34\}$ có hợp $\{12, 34\}$ là một phẳng, nhưng $\{12\}$ và $\{23\}$ có hợp $\{12, 23\}$, mà bao đóng của nó là tam giác $\{12, 13, 23\}$. Phẳng nhỏ nhất chứa $F$ và $G$ là $\operatorname{cl}(F \cup G)$, như trong @pit:dml-join-union. Ngoài ra, hạng của một phẳng không phải là số phần tử của nó: tam giác và cặp $\{12, 34\}$ đều có hạng 2.
:::

::: check chk:mtd-closure

1. Trong matroid của @sec:mtd-opening, tìm $\operatorname{cl}(\{a, b\})$, $\operatorname{cl}(\{a, d\})$ và $\operatorname{cl}(\{c, d\})$, và liệt kê các siêu phẳng.
2. Chỉ ra rằng $\operatorname{cl}(\emptyset)$ là tập các phần tử khuyên, và nó nằm trong mọi phẳng.
3. Trên $E = \{1, 2, 3\}$, cho $\operatorname{cl}(A) = A$ với $\lvert A \rvert \le 1$ và $\operatorname{cl}(A) = E$ trong các trường hợp còn lại. Kiểm tra (CL4), và tìm matroid đó.
:::
