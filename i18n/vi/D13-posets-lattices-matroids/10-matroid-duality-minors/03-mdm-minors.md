---
title: "Phép xóa và phép co"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/03-mdm-minors.md
source_hash: "ea99c5c4"
translator: agent
reviewed_by: ""
---

Một đồ thị cho các đồ thị nhỏ hơn theo hai cách: bỏ một cạnh đi, hoặc co cạnh đó lại thành một điểm. Mục này làm điều tương tự cho một matroid. Hai phép toán này đối ngẫu với nhau, và thứ tự ta áp dụng chúng không quan trọng.

## Hai phép toán

::: definition def:mdm-minor (Phép xóa, phép co và minor) {lean="none: Mathlib has `Matroid.delete`, `Matroid.contract` and `Matroid.IsMinor`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$, và cho $T \subseteq E$.

1. *Phép xóa* cho matroid $M \setminus T$, là thu hẹp $M | (E \setminus T)$. Hàm hạng của nó là $r(A)$ với $A \subseteq E \setminus T$.
2. *Phép co* cho matroid $M / T$ trên $E \setminus T$ với hàm hạng
$$ r_{M/T}(A) = r(A \cup T) - r(T) \qquad (A \subseteq E \setminus T) . $$ {#eq:mdm-contraction-rank}
3. Một *minor* của $M$ là một matroid nhận được từ $M$ bằng một dãy hữu hạn các phép xóa và phép co.

Với một phần tử, ta viết $M \setminus e$ và $M / e$.
:::

Thu hẹp là một matroid theo @sec:mtd-rank. Ánh xạ @eq:mdm-contraction-rank tuân theo các luật của @thm:mtd-rank. (R1): $r(A \cup T) \ge r(T)$ theo (R2), và $r(A \cup T) \le r(T) + \lvert A \rvert$ theo @eq:mtd-unit, áp dụng một lần cho mỗi phần tử của $A$. (R2) suy ra từ (R2) của $r$. (R3): ta có $(A \cup T) \cup (B \cup T) = (A \cup B) \cup T$ và $(A \cup T) \cap (B \cup T) = (A \cap B) \cup T$, nên từ (R3) của $r$ ta được (R3) của $r_{M/T}$ sau khi trừ $2 r(T)$. Vậy $M / T$ là một matroid. Mỗi minor là một matroid trên một tập con của $E$, và $M$ là một minor của chính nó.

Các tập độc lập của $M / T$ có một dạng đơn giản. Cho $J$ là một cơ sở của $T$ trong $M$. Khi đó $T \subseteq \operatorname{cl}(J)$, nên $r(I \cup T) = r(I \cup J)$ với $I \subseteq E \setminus T$. Do đó $r_{M/T}(I) = \lvert I \rvert$ khi và chỉ khi $r(I \cup J) = \lvert I \rvert + \lvert J \rvert$. Tức là, $I$ độc lập trong $M / T$ khi và chỉ khi $I \cup J$ độc lập trong $M$.

Nếu $e$ là một phần tử khuyên, thì $r(\{e\}) = 0$ và $r(A \cup \{e\}) = r(A)$ với mọi $A$. Vậy $M / e = M \setminus e$. Nếu $e$ là một phần tử đối khuyên, thì $r(A \cup \{e\}) = r(A) + 1$ với mỗi $A \subseteq E \setminus \{e\}$. Thật vậy, $r(E \setminus \{e\}) = r(E) - 1$, vì $E \setminus \{e\}$ không chứa cơ sở nào. Nếu $r(A \cup \{e\}) = r(A)$, thì (R3), áp dụng cho các tập $A \cup \{e\}$ và $E \setminus \{e\}$, sẽ dẫn tới $r(E) + r(A) \le r(A) + r(E) - 1$. Vì ngoài ra $r(\{e\}) = 1$, ta lại được $M / e = M \setminus e$.

::: proposition prop:mdm-minors (Các luật của minor) {lean="none: Mathlib has `Matroid.dual_delete`, `Matroid.contract_contract` and `Matroid.contract_delete_comm`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$, và cho $S$ và $T$ là hai tập con rời nhau của $E$.

1. $(M \setminus T)^{*} = M^{*} / T$ và $(M / T)^{*} = M^{*} \setminus T$.
2. $(M / S) / T = M / (S \cup T)$, $(M \setminus S) \setminus T = M \setminus (S \cup T)$ và $(M / S) \setminus T = (M \setminus T) / S$.
3. Mỗi minor của $M$ bằng $M / C \setminus D$ với hai tập rời nhau $C, D \subseteq E$ nào đó.
:::

::: proof
Phần 1. Cho $A \subseteq E \setminus T$. Tập nền của $M \setminus T$ là $E \setminus T$, nên @eq:mdm-dual-rank cho ta
$$ r_{(M \setminus T)^{*}}(A) = \lvert A \rvert - r(E \setminus T) + r(E \setminus (A \cup T)) . $$
Theo @eq:mdm-contraction-rank và @eq:mdm-dual-rank cho $M$, ta có
$$ \begin{aligned} r_{M^{*}/T}(A) &= r^{*}(A \cup T) - r^{*}(T) \\ &= \bigl( \lvert A \cup T \rvert - r(E) + r(E \setminus (A \cup T)) \bigr) - \bigl( \lvert T \rvert - r(E) + r(E \setminus T) \bigr) . \end{aligned} $$
Vì $A \cap T = \emptyset$, hai giá trị này bằng nhau. Với khẳng định thứ hai, áp dụng khẳng định thứ nhất cho $M^{*}$. Khi đó $(M^{*} \setminus T)^{*} = M^{**} / T = M / T$ theo phần 3 của @thm:mdm-dual. Lấy đối ngẫu ở cả hai vế.

Phần 2. Với $A \subseteq E \setminus (S \cup T)$, ta có
$$ r_{(M/S)/T}(A) = \bigl( r(A \cup T \cup S) - r(S) \bigr) - \bigl( r(T \cup S) - r(S) \bigr) = r(A \cup S \cup T) - r(S \cup T) , $$
và đây là $r_{M / (S \cup T)}(A)$. Khẳng định về phép xóa là rõ ràng. Cả $(M / S) \setminus T$ và $(M \setminus T) / S$ đều có hạng $r(A \cup S) - r(S)$ trên $A \subseteq E \setminus (S \cup T)$.

Phần 3. Theo phần 2, ta có thể chuyển mỗi phép co trong một dãy lên trước mỗi phép xóa, rồi gộp các phép co thành một phép co và các phép xóa thành một phép xóa. Các tập mà ta co và xóa thì rời nhau, vì mỗi bước bỏ đi các phần tử của nó.
:::

Theo phần 1, một minor của $M^{*}$ là đối ngẫu của một minor của $M$: $(M / C \setminus D)^{*} = M^{*} \setminus C / D$.

## Đồ thị

Với một đồ thị $G$ và một cạnh $e$, phép xóa $G \setminus e$ bỏ $e$ đi; D3 viết $G - e$. Phép co $G / e$ dùng cho matroid cần một phiên bản của phép co đồ thị giữ lại mọi cạnh khác. Cho $e = uv$ với $u \neq v$. Khi đó $G / e$ bỏ $e$, nhập $u$ và $v$ thành một đỉnh mới, và giữ mọi cạnh khác với tên cũ. Một cạnh giữa $u$ và $v$ song song với $e$ trở thành một khuyên, và hai cạnh $uw$ và $vw$ trở thành song song. Nếu $e$ là một khuyên, thì $G / e = G \setminus e$. Phép co của @def:kcon-contraction bỏ các khuyên và cạnh song song này, nên nó không cho cùng một đồ thị.

Matroid chu trình đi theo đồ thị: $M(G) \setminus e = M(G \setminus e)$ và $M(G) / e = M(G / e)$. Đẳng thức thứ nhất đúng vì các chu trình của $G \setminus e$ là các chu trình của $G$ không chứa $e$. Với đẳng thức thứ hai, cho $e = uv$ với $u \neq v$, và cho $A \subseteq E \setminus \{e\}$. Nhập $u$ và $v$ thành một đỉnh có cùng tác dụng lên các thành phần như thêm cạnh $e$. Vậy đồ thị $(V, A)$ của $G / e$ có $c(A \cup \{e\})$ thành phần, và $G / e$ có $n - 1$ đỉnh. Theo @eq:mtd-graph-rank, ta có
$$ r_{G/e}(A) = (n - 1) - c(A \cup \{e\}) = r(A \cup \{e\}) - 1 = r(A \cup \{e\}) - r(\{e\}) . $$
Với một khuyên $e$, cả hai vế đều là $M(G) \setminus e$. Cùng với phần 2 của @prop:mdm-minors, ta thấy mỗi minor của $M(G)$ là matroid của một đồ thị nhận được từ $G$ bằng cách xóa và co các cạnh. Đặc biệt, một minor của một matroid chu trình lại là một matroid chu trình.

::: example ex:mdm-k4-minors (Hai minor của $K_4$)
Gọi tên các cạnh của $K_4$ theo các đầu mút của chúng, $12, 13, 14, 23, 24, 34$, như trong @fig:mdm-minors. Xóa cạnh $14$. Kết quả là đồ thị của @sec:mdm-opening, với $a = 12$, $b = 13$, $c = 23$, $d = 24$, $e = 34$. Matroid của nó có hạng 3, tám cơ sở và ba mạch $abc$, $cde$ và $abde$. Bây giờ thay vào đó hãy co $14$. Các đỉnh $1$ và $4$ trở thành một đỉnh $w$. Hai cạnh $12$ và $24$ trở thành các cạnh song song giữa $w$ và $2$, còn hai cạnh $13$ và $34$ trở thành các cạnh song song giữa $w$ và $3$. Matroid $M(K_4) / 14$ có hạng 2. Các mạch của nó là hai cặp song song $\{12, 24\}$ và $\{13, 34\}$ và bốn tam giác $\{x, y, 23\}$ với $x \in \{12, 24\}$ và $y \in \{13, 34\}$. Các cơ sở của nó là $\binom{5}{2} - 2 = 8$ cặp không song song.
:::

::: figure fig:mdm-minors {fig=d13-mdm-minors width=0.85}
Bên trái: $K_4$ với cạnh $14$ được vẽ đậm. Ở giữa: phép xóa $K_4 \setminus 14$, tức là đồ thị của @sec:mdm-opening. Bên phải: phép co $K_4 / 14$, trong đó các đỉnh $1$ và $4$ đã trở thành một đỉnh $w$. Đồ thị này có hai cặp cạnh song song.
:::

## Các phẳng của một phép co

Chương 9 đã nhận xét rằng một đoạn $[F, E]$ của dàn các phẳng lại là một dàn các phẳng (@prop:glt-intervals). Phép co cho ta matroid ứng với đoạn đó.

::: proposition prop:mdm-contraction-flats (Các phẳng của một phép co) {lean="none: Mathlib has `Matroid.contract` and `Matroid.IsFlat`, but not this statement; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ và cho $T \subseteq E$.

1. Với $A \subseteq E \setminus T$, bao đóng của $A$ trong $M / T$ là $\operatorname{cl}(A \cup T) \setminus T$.
2. Các phẳng của $M / T$ là các tập $F \setminus T$, với $F$ chạy qua các phẳng của $M$ có $T \subseteq F$. Ánh xạ $F \mapsto F \setminus T$ là một phép đẳng cấu từ đoạn $[\operatorname{cl}(T), E]$ của $L(M)$ lên $L(M / T)$.
3. Với $e \in E$, dàn $L(M / e)$ đẳng cấu với đoạn $[\operatorname{cl}(\{e\}), E]$ của $L(M)$. Nếu $e$ là một phần tử khuyên, đoạn này là toàn bộ $L(M)$.
:::

::: proof
Phần 1. Cho $x \in E \setminus (A \cup T)$. Theo @eq:mdm-contraction-rank, $r_{M/T}(A \cup \{x\}) = r_{M/T}(A)$ khi và chỉ khi $r(A \cup T \cup \{x\}) = r(A \cup T)$, tức là khi $x \in \operatorname{cl}(A \cup T)$.

Phần 2. Theo phần 1, $A \subseteq E \setminus T$ là một phẳng của $M / T$ khi và chỉ khi $\operatorname{cl}(A \cup T) \setminus T = A$. Vì $A \cup T \subseteq \operatorname{cl}(A \cup T)$, điều này đúng khi và chỉ khi $\operatorname{cl}(A \cup T) = A \cup T$, tức là khi $A \cup T$ là một phẳng của $M$. Vậy các phẳng của $M / T$ là các tập $F \setminus T$, với $F$ chạy qua các phẳng $F \supseteq T$. Một phẳng $F$ chứa $T$ khi và chỉ khi nó chứa $\operatorname{cl}(T)$, vì bao đóng là một toán tử bao đóng (@thm:mtd-closure) và $\operatorname{cl}(F) = F$. Ánh xạ $F \mapsto F \setminus T$ có ánh xạ ngược $A \mapsto A \cup T$, và cả hai ánh xạ đều bảo toàn quan hệ bao hàm. Vậy nó là một phép đẳng cấu của các tập sắp thứ tự.

Phần 3 là phần 2 với $T = \{e\}$. Nếu $e$ là một phần tử khuyên, thì $\operatorname{cl}(\{e\}) = \operatorname{cl}(\emptyset)$, phẳng nhỏ nhất của $M$.
:::

::: example ex:mdm-k4-interval (Một đoạn trong các phẳng của $K_4$)
Dàn $L(M(K_4))$ có $1 + 6 + 7 + 1$ phẳng. Bảy phẳng hạng 2 là bốn tam giác và ba cặp cạnh không có đầu mút chung. Các phẳng chứa $14$ là $\{14\}$, các tam giác $\{12, 14, 24\}$ và $\{13, 14, 34\}$, cặp $\{14, 23\}$ và $E$. @fig:mdm-interval cho thấy đoạn này. Bỏ $14$ khỏi mỗi phẳng đó, ta được $\emptyset$, $\{12, 24\}$, $\{13, 34\}$, $\{23\}$ và $E \setminus \{14\}$, tức là năm phẳng của matroid $M(K_4) / 14$ của @ex:mdm-k4-minors.
:::

::: figure fig:mdm-interval {fig=d13-mdm-interval width=0.8}
Dàn các phẳng của $M(K_4)$. Mỗi phẳng được gọi tên bằng các cạnh của nó, và một vạch đứng ngăn cách hai cạnh không có đầu mút chung. Năm phẳng đậm tạo thành đoạn phía trên $\{14\}$. Đoạn này đẳng cấu với dàn các phẳng của $M(K_4) / 14$.
:::

::: check chk:mdm-minors

1. Tính $U_{2,4} \setminus e$ và $U_{2,4} / e$ với một phần tử $e$.
2. Một phần tử đối khuyên $e$ của $M$ là một phần tử khuyên của $M^{*}$. Kiểm tra phần 1 của @prop:mdm-minors trong trường hợp này: vì sao $(M \setminus e)^{*} = M^{*} \setminus e$?
3. Tìm các phẳng của $M(K_4)$ nằm trên phẳng $\{12, 34\}$. Matroid $M(K_4) / \{12, 34\}$ là matroid nào?
:::
