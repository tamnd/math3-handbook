---
title: "Các tập đóng"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/03-dml-closure.md
source_hash: "ce662711"
translator: agent
reviewed_by: ""
---

Nhiều dàn của toán học là các họ tập hợp, sắp thứ tự theo quan hệ bao hàm, trong đó giao (của dàn) là giao của các tập hợp. Các không gian con của một không gian vectơ, các nhóm con của một nhóm và các quan hệ tương đương trên một tập là ba ví dụ. Trong cả ba họ này, hội không phải là hợp: hợp của hai đường thẳng trong một mặt phẳng không phải là một không gian con. Mục này chỉ ra điểm chung của mọi họ như vậy, và chứng minh rằng mỗi dàn hữu hạn là một họ như vậy.

## Hệ tập đóng và toán tử bao đóng

::: definition def:dml-closure-system (Hệ tập đóng) {lean="none: Mathlib builds a `ClosureOperator` from such a family with `ClosureOperator.ofCompletePred`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $E$ là một tập. Một **hệ tập đóng** trên $E$ là một họ $\mathcal{C}$ các tập con của $E$ có hai tính chất. Thứ nhất, $E \in \mathcal{C}$. Thứ hai, giao của mỗi họ con khác rỗng của $\mathcal{C}$ thuộc $\mathcal{C}$. Các phần tử của $\mathcal{C}$ là các *tập đóng*.
:::

Khi $E$ hữu hạn, họ $\mathcal{C}$ hữu hạn, và chỉ cần đòi hỏi $C \cap D \in \mathcal{C}$ với mọi $C, D \in \mathcal{C}$. Khi đó một giao của nhiều tập hơn là một giao hữu hạn, và ta tính nó bằng các phép giao của hai tập.

Sau đây là bốn hệ tập đóng.

- Các không gian con của một không gian vectơ $V$, xem như một họ các tập con của $E = V$.
- Các nhóm con của một nhóm $G$, xem như một họ các tập con của $E = G$.
- Các quan hệ tương đương trên một tập $S$, xem như một họ các tập con của $E = S \times S$. Giao của các quan hệ phản xạ, đối xứng và bắc cầu lại có ba tính chất đó.
- Các tập lồi của $\mathbb{R}^n$, với $E = \mathbb{R}^n$. Tập rỗng là tập lồi, và giao của các tập lồi là tập lồi.

Một hệ tập đóng trên $E$ cho một ánh xạ trên các tập con của $E$. Với $X \subseteq E$, đặt

$$ \overline{X} = \bigcap \, \{ C \in \mathcal{C} : X \subseteq C \} . $$ {#eq:dml-closure}

Họ ở vế phải khác rỗng, vì nó chứa $E$. Vậy $\overline{X}$ là một tập đóng. Nó là tập đóng nhỏ nhất chứa $X$. Với các không gian con, $\overline{X}$ là [[span|bao tuyến tính]] của $X$. Với các nhóm con, nó là nhóm con sinh bởi $X$. Với các quan hệ tương đương, nó là quan hệ tương đương nhỏ nhất chứa các cặp của $X$. Trong Chương 9 của D2, đây là bao đóng bắc cầu đã cho hội của $\Pi_n$.

Một *toán tử bao đóng* trên $E$ là một ánh xạ $X \mapsto \overline{X}$ trên các tập con của $E$ có ba tính chất, với mọi $X, Y \subseteq E$:

1. $X \subseteq \overline{X}$;
2. nếu $X \subseteq Y$, thì $\overline{X} \subseteq \overline{Y}$;
3. $\overline{\overline{X}} = \overline{X}$.

::: proposition prop:dml-closure-operator (Hệ tập đóng là toán tử bao đóng) {lean="none: Mathlib has `ClosureOperator`; the bijection with closure systems is planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $E$ là một tập.

1. Nếu $\mathcal{C}$ là một hệ tập đóng trên $E$, thì @eq:dml-closure định nghĩa một toán tử bao đóng, và các tập bất động của nó, tức là các tập có $\overline{X} = X$, chính là các phần tử của $\mathcal{C}$.
2. Nếu $X \mapsto \overline{X}$ là một toán tử bao đóng trên $E$, thì các tập bất động của nó lập thành một hệ tập đóng, và @eq:dml-closure cho hệ này cho lại toán tử ban đầu.

Vậy các hệ tập đóng và các toán tử bao đóng trên $E$ tương ứng một đối một với nhau. Các tập đóng của một hệ tập đóng lập thành một dàn theo quan hệ bao hàm. Giao của $C$ và $D$ là $C \cap D$, và hội của chúng là $\overline{C \cup D}$.
:::

::: proof
Phần 1. Mỗi tập trong phép giao @eq:dml-closure chứa $X$, nên $X \subseteq \overline{X}$. Nếu $X \subseteq Y$, thì mỗi tập đóng chứa $Y$ cũng chứa $X$. Vậy phép giao cho $X$ lấy trên nhiều tập hơn, và $\overline{X} \subseteq \overline{Y}$. Tiếp theo, $\overline{X}$ là tập đóng. Với một tập đóng $C$, chính $C$ là một trong các tập trong @eq:dml-closure, nên $\overline{C} \subseteq C$, và cùng với tính chất 1 ta được $\overline{C} = C$. Vậy $\overline{\overline{X}} = \overline{X}$. Cùng bước này chỉ ra rằng mỗi phần tử của $\mathcal{C}$ là bất động. Ngược lại, một tập bất động $X = \overline{X}$ là tập đóng, vì $\overline{X}$ là tập đóng.

Phần 2. Gọi $\mathcal{C}$ là họ các tập bất động. Theo tính chất 1, $E \subseteq \overline{E} \subseteq E$, nên $E \in \mathcal{C}$. Cho $C_i$ với $i \in I$ là các tập bất động, với $I$ khác rỗng, và đặt $D = \bigcap_i C_i$. Với mỗi $i$ ta có $D \subseteq C_i$, nên $\overline{D} \subseteq \overline{C_i} = C_i$ theo tính chất 2. Vậy $\overline{D} \subseteq D$, và cùng với tính chất 1, tập $D$ là bất động. Vậy $\mathcal{C}$ là một hệ tập đóng. Gọi $X^{*}$ là tập mà @eq:dml-closure cho đối với hệ này. Tập $\overline{X}$ là bất động theo tính chất 3, và nó chứa $X$, nên $X^{*} \subseteq \overline{X}$. Mỗi tập bất động $C$ với $X \subseteq C$ thỏa mãn $\overline{X} \subseteq \overline{C} = C$, nên $\overline{X} \subseteq X^{*}$. Vậy $X^{*} = \overline{X}$.

Cùng với phần 1, hai cách dựng này ngược nhau. Cuối cùng là dàn. Tập $C \cap D$ là tập đóng, và nó là tập lớn nhất nằm dưới cả $C$ lẫn $D$. Tập $\overline{C \cup D}$ là tập đóng, và nó chứa $C$ và $D$. Mỗi tập đóng $F$ chứa $C$ và $D$ thì chứa $C \cup D$. Khi đó $\overline{C \cup D} \subseteq \overline{F} = F$ theo tính chất 2. Vậy $\overline{C \cup D}$ là cận trên nhỏ nhất.
:::

Các tập đóng không chỉ lập thành một dàn. Mỗi họ con $\{C_i\}$ có một cận dưới lớn nhất $\bigcap_i C_i$ và một cận trên nhỏ nhất $\overline{\bigcup_i C_i}$. Trong chương này, các dàn phần lớn là hữu hạn, và khi đó hai khái niệm trùng nhau.

::: pitfall pit:dml-join-union (Hội của các tập đóng không phải là hợp)
Trong một hệ tập đóng, giao là giao của các tập hợp, nhưng hội là bao đóng của hợp. Lấy hai đường thẳng khác nhau $U$ và $W$ đi qua gốc tọa độ của $\mathbb{R}^2$. Khi đó $U \cup W$ không phải là một không gian con, và $U \vee W = \overline{U \cup W} = U + W = \mathbb{R}^2$. Hội chỉ là hợp trong các hệ đặc biệt, chẳng hạn dàn Boole của mọi tập con của $E$.
:::

::: example ex:dml-two-points (Các hệ tập đóng trên hai điểm)
Cho $E = \{1, 2\}$. Một hệ tập đóng chứa $E$, và nó có thể chứa hoặc không chứa từng tập $\emptyset$, $\{1\}$, $\{2\}$. Quy tắc duy nhất có thể không đúng là $\{1\} \cap \{2\} = \emptyset$: nếu cả hai tập một điểm đều đóng, thì $\emptyset$ đóng. Có $2^3 = 8$ cách chọn trong ba tập này, và một cách, $\{\{1\}, \{2\}, E\}$, vi phạm quy tắc. Vậy $E$ có 7 hệ tập đóng. Các dàn tập đóng của chúng là các xích có 1, 2 và 3 phần tử, và hình vuông $B_2$. Trên một tập 3 điểm có 61 hệ tập đóng, và @exr:dml-closure-count đếm chúng.
:::

## Mỗi dàn hữu hạn là một dàn tập đóng

::: proposition prop:dml-representation (Mỗi dàn hữu hạn là một dàn tập đóng) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. Với $x \in L$, đặt $\mathord{\downarrow} x = \{ y \in L : y \le x \}$. Khi đó họ $\mathcal{C} = \{ \mathord{\downarrow} x : x \in L \}$ là một hệ tập đóng trên $E = L$, và ánh xạ $x \mapsto \mathord{\downarrow} x$ là một đẳng cấu từ $L$ lên dàn các tập đóng của $\mathcal{C}$. Bao đóng của $X \subseteq L$ là $\overline{X} = \mathord{\downarrow} (\bigvee X)$, với $\bigvee \emptyset = \hat{0}$.
:::

::: proof
Dàn $L$ hữu hạn, nên nó có một phần tử lớn nhất $\hat{1}$ (Chương 9 của D2), và $E = L = \mathord{\downarrow} \hat{1} \in \mathcal{C}$. Một phần tử $y$ thuộc $\mathord{\downarrow} x \cap \mathord{\downarrow} x'$ khi và chỉ khi $y \le x$ và $y \le x'$, tức là khi và chỉ khi $y \le x \wedge x'$. Vậy $\mathord{\downarrow} x \cap \mathord{\downarrow} x' = \mathord{\downarrow} (x \wedge x')$. Vì $E$ hữu hạn, điều này chỉ ra rằng $\mathcal{C}$ là một hệ tập đóng.

Ánh xạ $x \mapsto \mathord{\downarrow} x$ là toàn ánh lên $\mathcal{C}$ theo định nghĩa của $\mathcal{C}$. Nếu $x \le x'$, thì $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. Nếu $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$, thì $x \in \mathord{\downarrow} x'$, nên $x \le x'$. Vậy ánh xạ này là một song ánh, và nó bảo toàn thứ tự theo cả hai chiều. Khi đó nó là một đẳng cấu dàn, như @sec:dml-operations đã chỉ ra.

Cuối cùng là bao đóng. Cho $X \subseteq L$ và $s = \bigvee X$, hội của hữu hạn phần tử của $X$. Một tập $\mathord{\downarrow} x$ chứa $X$ khi và chỉ khi $x$ là một cận trên của $X$, tức là khi và chỉ khi $s \le x$. Tập nhỏ nhất như vậy là $\mathord{\downarrow} s$. Vậy $\overline{X} = \mathord{\downarrow} s$.
:::

Hệ tập đóng của @prop:dml-representation dùng toàn bộ $L$ làm tập điểm, nên nó lớn. @sec:dml-decompositions chỉ ra rằng các phần tử bất khả quy đối với hội là đủ để làm điểm. Chương 5 dùng tập nhỏ hơn này cho các dàn phân phối, trong đó các tập đóng chính là các tập con đóng theo chiều đi xuống.

::: check chk:dml-closure

1. Trên $E = \{1, 2, 3\}$, đặt $\overline{\emptyset} = \emptyset$ và $\overline{X} = X \cup \{3\}$ với $X \ne \emptyset$. Chỉ ra rằng đây là một toán tử bao đóng, liệt kê các tập đóng của nó, và vẽ dàn của chúng.
2. Họ $\{\emptyset, \{1\}, \{2\}, \{1, 2, 3\}\}$ có phải là một hệ tập đóng trên $\{1, 2, 3\}$ không? Trong dàn của họ này, $\{1\} \vee \{2\}$ là gì?
3. Trong dàn ước $D_{12}$, tìm tập đóng $\overline{\{4, 3\}}$ của @prop:dml-representation.
:::
