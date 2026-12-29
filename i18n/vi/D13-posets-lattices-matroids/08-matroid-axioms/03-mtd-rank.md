---
title: "Hạng"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/03-mtd-rank.md
source_hash: "a75446c6"
translator: agent
reviewed_by: ""
---

Hạng của một ma trận là số lớn nhất các cột độc lập. Mục này gán cho mỗi tập con của một matroid một hạng theo cùng cách đó. Hàm hạng tuân theo ba luật, và ba luật này định nghĩa matroid một cách đầy đủ như các luật của tập độc lập.

## Thu hẹp và hạng

Cho $M = (E, \mathcal{I})$ là một matroid và $X \subseteq E$. Các tập độc lập của $M$ nằm trong $X$ lại tuân theo (I1), (I2) và (I3), vì ba luật chỉ nói về các tập độc lập và các phần tử của chúng. Vậy chúng tạo thành một matroid $M | X$ trên $X$, gọi là *thu hẹp* của $M$ về $X$. Các cơ sở của nó là các tập con độc lập tối đại của $X$. Theo @prop:mtd-bases, chúng có cùng kích thước, và mỗi tập con độc lập của $X$ nằm trong một cơ sở như vậy.

::: definition def:mtd-rank (Hàm hạng) {lean="none: Mathlib has `Matroid.eRk` with values in the extended natural numbers; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M = (E, \mathcal{I})$ là một matroid. Hàm hạng của $M$ là ánh xạ $r$ trên các tập con của $E$ cho bởi
$$ r(A) = \max \, \{ \lvert I \rvert : I \in \mathcal{I}, \ I \subseteq A \} . $$
Ta viết $r_M$ khi có nhiều hơn một matroid đang được xét. Một *cơ sở của* $A$ là một tập độc lập $I \subseteq A$ với $\lvert I \rvert = r(A)$, tức là một cơ sở của $M | A$. Số $r(E)$ là hạng $r(M)$ của $M$.
:::

Với tư cách một khái niệm, hàm hạng có nơi định nghĩa là Chương 8 của C7, ở đó nó được dùng cho tối ưu hóa. Một tập $A$ độc lập khi và chỉ khi $r(A) = \lvert A \rvert$. Vậy hàm hạng xác định matroid.

Với matroid vectơ $M[\varphi]$ của @prop:mtd-vectors, $r(A)$ là số chiều của bao tuyến tính của các vectơ $\varphi(e)$ với $e \in A$. Với một ma trận, đây là hạng của các cột trong $A$, như trong A1 (@def:rank). Với matroid chu trình $M(G)$ của một đồ thị có $n$ đỉnh,
$$ r(A) = n - c(A) , $$ {#eq:mtd-graph-rank}
trong đó $c(A)$ là số thành phần của đồ thị $(V, A)$ có mọi đỉnh của $G$ và các cạnh trong $A$. Thật vậy, một rừng tối đại trong $A$ là một cây khung trong mỗi thành phần của $(V, A)$, và nó có $n - c(A)$ cạnh theo @prop:tree-forest-edges.

## Ba luật

::: theorem thm:mtd-rank (Các luật của hạng) {lean="none: Mathlib has `Matroid.eRk` and its law `Matroid.eRk_inter_add_eRk_union_le`; the converse is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $E$ là một tập hữu hạn.

1. Hàm hạng $r$ của một matroid trên $E$ có ba luật sau, với mọi $A, B \subseteq E$:
   - (R1) $0 \le r(A) \le \lvert A \rvert$;
   - (R2) nếu $A \subseteq B$, thì $r(A) \le r(B)$;
   - (R3) $r(A \cup B) + r(A \cap B) \le r(A) + r(B)$.
2. Ngược lại, cho $r$ là một ánh xạ từ các tập con của $E$ vào các số nguyên có (R1), (R2) và (R3). Khi đó $\mathcal{I} = \{ A \subseteq E : r(A) = \lvert A \rvert \}$ là họ các tập độc lập của một matroid trên $E$, và hàm hạng của matroid này là $r$.
:::

Luật (R3) được gọi là *tính dưới môđun*. Trước khi chứng minh, sau đây là một bước mà ta dùng thường xuyên. Với mọi $A \subseteq E$ và $e \in E$,
$$ r(A) \le r(A \cup \{e\}) \le r(A) + 1 . $$ {#eq:mtd-unit}
Với hàm hạng của một matroid, điều này đúng vì một cơ sở của $A \cup \{e\}$ bỏ đi $e$ là một tập con độc lập của $A$. Với một ánh xạ có (R1) đến (R3), điều này suy ra từ (R2) và, khi $e \notin A$, từ (R3) áp dụng cho $A$ và $\{e\}$: $r(A \cup \{e\}) + r(\emptyset) \le r(A) + r(\{e\}) \le r(A) + 1$, với $r(\emptyset) = 0$ theo (R1).

::: proof
Kế hoạch như sau. Phần 1 đếm một cơ sở của $A \cup B$ được mở rộng từ một cơ sở của $A \cap B$. Phần 2 trước hết chỉ ra rằng những phần tử không làm tăng hạng khi thêm từng phần tử một thì cũng không làm tăng hạng khi thêm cùng lúc. Sau đó ba luật của tập độc lập suy ra nhanh chóng.

Phần 1. Luật (R1) đúng vì $\emptyset$ là một tập con độc lập của $A$ và mỗi tập con độc lập của $A$ có nhiều nhất $\lvert A \rvert$ phần tử. Luật (R2) đúng vì một tập con độc lập của $A$ là một tập con độc lập của $B$. Với (R3), cho $I$ là một cơ sở của $A \cap B$. Nó là một tập con độc lập của $A \cup B$, nên nó nằm trong một cơ sở $J$ của $A \cup B$. Tập $J \cap A$ là một tập con độc lập của $A$, nên $\lvert J \cap A \rvert \le r(A)$, và tương tự $\lvert J \cap B \rvert \le r(B)$. Tập $J \cap A \cap B$ độc lập, nằm trong $A \cap B$ và chứa $I$. Vì $I$ là một tập con độc lập tối đại của $A \cap B$, ta được $J \cap A \cap B = I$. Bây giờ ta đếm:
$$ r(A) + r(B) \ge \lvert J \cap A \rvert + \lvert J \cap B \rvert = \lvert J \cap (A \cup B) \rvert + \lvert J \cap A \cap B \rvert = \lvert J \rvert + \lvert I \rvert . $$
Vì $\lvert J \rvert = r(A \cup B)$ và $\lvert I \rvert = r(A \cap B)$, đây là (R3).

Phần 2. Trước hết là một bổ đề. *Cho $A \subseteq E$, và cho $X \subseteq E$ là một tập với $r(A \cup \{x\}) = r(A)$ với mọi $x \in X$. Khi đó $r(A \cup X) = r(A)$.* Ta quy nạp theo $\lvert X \rvert$. Với $X = \emptyset$, không có gì phải chứng minh. Nếu không, viết $X = X' \cup \{x\}$ với $x \notin X'$. Theo giả thiết quy nạp, $r(A \cup X') = r(A)$. Áp dụng (R3) cho các tập $A \cup X'$ và $A \cup \{x\}$. Hợp của chúng là $A \cup X$, và giao của chúng chứa $A$, nên hạng của giao ít nhất là $r(A)$ theo (R2). Vậy
$$ r(A \cup X) + r(A) \le r(A \cup X') + r(A \cup \{x\}) = 2\, r(A) , $$
và $r(A \cup X) \le r(A)$. Cùng với (R2), ta được dấu bằng.

Bây giờ đến các luật của tập độc lập. (I1): $r(\emptyset) = 0$ theo (R1), nên $\emptyset \in \mathcal{I}$. (I2): cho $J \in \mathcal{I}$ và $I \subseteq J$. Theo (R3) với $I$ và $J \setminus I$, và theo (R1),
$$ \lvert J \rvert = r(J) \le r(I) + r(J \setminus I) - r(\emptyset) \le r(I) + \lvert J \setminus I \rvert , $$
nên $r(I) \ge \lvert J \rvert - \lvert J \setminus I \rvert = \lvert I \rvert$. Cùng với (R1), $r(I) = \lvert I \rvert$ và $I \in \mathcal{I}$. (I3): cho $I, J \in \mathcal{I}$ với $\lvert I \rvert < \lvert J \rvert$. Giả sử $I \cup \{e\} \notin \mathcal{I}$ với mọi $e \in J \setminus I$. Theo @eq:mtd-unit, hạng $r(I \cup \{e\})$ bằng $\lvert I \rvert$ hoặc $\lvert I \rvert + 1$, và giá trị thứ hai sẽ đưa $I \cup \{e\}$ vào $\mathcal{I}$. Vậy $r(I \cup \{e\}) = r(I)$ với mọi $e \in J \setminus I$, và điều đó cũng đúng với $e \in I$. Bổ đề với $X = J$ và (R2) cho
$$ \lvert J \rvert = r(J) \le r(I \cup J) = r(I) = \lvert I \rvert , $$
điều này sai. Vậy có một $e \in J \setminus I$ sao cho $I \cup \{e\} \in \mathcal{I}$.

Cuối cùng là hàm hạng. Cho $A \subseteq E$ và cho $I$ là một phần tử tối đại của $\mathcal{I}$ nằm trong $A$. Nó có $\lvert I \rvert$ phần tử, và đó là hạng của $A$ trong matroid mới. Với mỗi $e \in A \setminus I$, tập $I \cup \{e\}$ không thuộc $\mathcal{I}$, nên $r(I \cup \{e\}) = r(I)$ như trong chứng minh của (I3). Bổ đề với $X = A \setminus I$ cho $r(A) = r(I) = \lvert I \rvert$.
:::

## Ví dụ và một lời cảnh báo

Với các không gian con $U$ và $W$ của một không gian vectơ, $\dim(U + W) + \dim(U \cap W) = \dim U + \dim W$. Hạng của các tập vectơ chỉ tuân theo bất đẳng thức (R3), vì bao tuyến tính của $A \cap B$ có thể nhỏ hơn giao của các bao tuyến tính của $A$ và $B$. Trong matroid của @sec:mtd-opening, lấy $A = \{a, b\}$ và $B = \{d, e\}$. Hai bao tuyến tính cắt nhau theo đường thẳng qua $c = (1, 1, 0)$, nhưng $A \cap B = \emptyset$:
$$ r(A \cup B) + r(A \cap B) = 3 + 0 < 4 = r(A) + r(B) . $$
Với $A = \{a, b, c\}$ và $B = \{c, d, e\}$, dấu bằng xảy ra: $3 + 1 = 2 + 2$.

::: example ex:mtd-rank-fails (Hạng của một họ không phải là matroid)
Với một họ $\mathcal{F}$ bất kỳ tuân theo (I1) và (I2), ta có thể định nghĩa $r(A)$ là kích thước lớn nhất của một phần tử của $\mathcal{F}$ nằm trong $A$. Các luật (R1) và (R2) đúng. Với các cặp ghép @eq:mtd-bad-list của đường đi $y\,x\,z$, lấy $A = \{x, y\}$ và $B = \{x, z\}$. Khi đó $r(A) = r(B) = 1$, $r(A \cap B) = r(\{x\}) = 1$, và $r(A \cup B) = r(\{x, y, z\}) = 2$. Vậy $2 + 1 > 1 + 1$, và (R3) không đúng; theo @thm:mtd-rank, điều này tất yếu xảy ra.
:::

::: pitfall pit:mtd-rank-words (Hạng của một tập và hạng của matroid)
Ở đây từ hạng có ba cách dùng: hạng $r(A)$ của một tập, hạng $r(M) = r(E)$ của matroid, và hạng của một ma trận trong A1. Với một ma trận $A$, hạng của ma trận là $r(M[A])$, hạng của toàn bộ matroid các cột của nó. Một tập có hạng $k$ không nhất thiết có $k$ phần tử: trong $M(K_4)$, một tam giác có ba cạnh và có hạng 2.
:::

::: check chk:mtd-rank

1. Trong matroid chu trình của $K_4$, dùng @eq:mtd-graph-rank để tìm hạng của một tam giác, của một đường đi có ba cạnh, và của một cặp ghép hoàn hảo.
2. Chỉ ra rằng $r(A \cup \{e, f\}) = r(A)$ khi $r(A \cup \{e\}) = r(A \cup \{f\}) = r(A)$, chỉ từ (R2) và (R3).
3. Cho $r(A) = \min(\lvert A \rvert, 2)$ trên một tập $E$ có bốn phần tử. Kiểm tra (R3) với $A = \{1, 2\}$ và $B = \{3, 4\}$, và liệt kê các tập độc lập.
:::
