---
title: "Ánh xạ, iđêan và lọc"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/03-ltc-maps-ideals.md
source_hash: "fe763129"
translator: agent
reviewed_by: ""
---

Một đồng cấu dàn giữ nguyên hội và giao. Một điều kiện yếu hơn thường dễ kiểm tra hơn: ánh xạ giữ nguyên thứ tự. Mục này so sánh hai điều kiện. Sau đó mục nghiên cứu các iđêan của một dàn, tức là các tập dưới đóng đối với phép hội. Chúng đóng vai trò giống như iđêan trong vành.

## Ánh xạ bảo toàn thứ tự

Cho $P$ và $Q$ là các tập sắp thứ tự bộ phận. Một **ánh xạ bảo toàn thứ tự** là một ánh xạ $f : P \to Q$ sao cho $a \le b$ kéo theo $f(a) \le f(b)$ với mọi $a, b \in P$. Nhiều sách gọi một ánh xạ như vậy là *đơn điệu*, và chương này dùng cả hai từ. Một song ánh bảo toàn thứ tự mà ánh xạ ngược cũng bảo toàn thứ tự là một [[order-isomorphism|đẳng cấu thứ tự]].

Mỗi đồng cấu dàn $f : L \to M$ đều bảo toàn thứ tự. Nếu $a \le b$, thì $a \vee b = b$ theo @thm:ltc-two-definitions, nên $f(a) \vee f(b) = f(a \vee b) = f(b)$, và $f(a) \le f(b)$.

Điều ngược lại không đúng. Cho $2 \times 2$ là dàn $\{0, a, b, 1\}$ trong đó $a$ và $b$ không so sánh được, $0$ là phần tử nhỏ nhất và $1$ là phần tử lớn nhất. Cho $4$ là xích $0 < 1 < 2 < 3$. Đặt
$$ f(0) = 0, \quad f(a) = 1, \quad f(b) = 2, \quad f(1) = 3 . $$ {#eq:ltc-bad-bijection}
Khi đó $f$ là một song ánh bảo toàn thứ tự. Nhưng $f(a \vee b) = f(1) = 3$, trong khi $f(a) \vee f(b) = 1 \vee 2 = 2$. Vậy $f$ không phải là một đồng cấu dàn. Ánh xạ ngược của nó không bảo toàn thứ tự: $1 \le 2$, nhưng $f^{-1}(1) = a$ không nằm dưới $f^{-1}(2) = b$. Mệnh đề tiếp theo nói rằng đây là điều duy nhất có thể sai đối với một song ánh [@burrissankappanavar1981, Theorem I.2.3].

::: proposition prop:ltc-order-iso (Đẳng cấu thứ tự là đẳng cấu dàn) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Cho $L$ và $M$ là các dàn, và cho $f : L \to M$ là một song ánh. Khi đó $f$ là một đẳng cấu dàn khi và chỉ khi $f$ và $f^{-1}$ bảo toàn thứ tự.
:::

::: proof
Cho $f$ là một đẳng cấu dàn. Khi đó $f$ bảo toàn thứ tự, như đã chỉ ra ở trên. Ánh xạ ngược cũng là một đồng cấu dàn. Cho $x, y \in M$, và đặt $a = f^{-1}(x)$ và $b = f^{-1}(y)$. Khi đó $f(a \vee b) = f(a) \vee f(b) = x \vee y$, nên $f^{-1}(x \vee y) = a \vee b = f^{-1}(x) \vee f^{-1}(y)$. Điều tương tự đúng cho giao. Vậy $f^{-1}$ cũng bảo toàn thứ tự.

Bây giờ cho $f$ và $f^{-1}$ bảo toàn thứ tự, và cho $a, b \in L$. Vì $a \le a \vee b$ và $b \le a \vee b$, ta có $f(a) \le f(a \vee b)$ và $f(b) \le f(a \vee b)$. Vậy $f(a \vee b)$ là một cận trên của $f(a)$ và $f(b)$. Cho $u \in M$ là một cận trên khác. Khi đó $a = f^{-1}(f(a)) \le f^{-1}(u)$, và tương tự $b \le f^{-1}(u)$. Vậy $a \vee b \le f^{-1}(u)$, và $f(a \vee b) \le u$. Vậy $f(a \vee b)$ là cận trên nhỏ nhất $f(a) \vee f(b)$. Chứng minh cho giao là chứng minh đối ngẫu.
:::

Chứng minh cho thấy nhiều hơn thế: một đẳng cấu thứ tự bảo toàn cận trên nhỏ nhất của mọi tập con, khi cận đó tồn tại. Ta dùng điều này cho các dàn đầy đủ ở @sec:ltc-algebraic.

## Iđêan và lọc

Trong một vành, một iđêan đóng đối với phép cộng, và nó hấp thụ các tích (@def:rng-ideal). Trong một dàn, phép hội đóng vai trò của phép cộng, và thứ tự đóng vai trò của tính hấp thụ.

::: definition def:ltc-ideal (Iđêan và lọc của dàn) {lean="none: Mathlib has Order.Ideal and Order.PFilter at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $L$ là một dàn. Một **iđêan của dàn** $L$ là một tập dưới khác rỗng $I \subseteq L$ sao cho $a \vee b \in I$ với mọi $a, b \in I$. Một **lọc của dàn** $L$ là một tập trên khác rỗng $F \subseteq L$ sao cho $a \wedge b \in F$ với mọi $a, b \in F$. Một iđêan hay một lọc là *thực sự* khi nó không phải là toàn bộ $L$.
:::

Một lọc của $L$ là một iđêan của dàn đối ngẫu. Vậy mỗi phát biểu về iđêan cho một phát biểu về lọc nhờ tính đối ngẫu. Với một đại số Boole, các lọc của định nghĩa này là các lọc của F2 (@def:bool-filter): một tập trên khác rỗng chứa $1$, và F2 đòi hỏi $1 \in F$ thay cho “khác rỗng”.

Với mỗi $a \in L$, tập $\mathord{\downarrow} a$ là một iđêan. Nó khác rỗng, nó là một tập dưới, và $x, y \le a$ kéo theo $x \vee y \le a$. Ta gọi nó là *iđêan chính* của $a$. Tương tự, $\mathord{\uparrow} a$ là lọc chính của $a$. Trong một dàn hữu hạn, mỗi iđêan $I$ là iđêan chính. Cho $m$ là hội của mọi phần tử của $I$, lập từng cặp một. Khi đó $m \in I$, vì $I$ đóng đối với phép hội, và mỗi phần tử của $I$ nằm dưới $m$. Vậy $I = \mathord{\downarrow} m$.

::: example ex:ltc-finite-sets (Một iđêan không phải là iđêan chính)
Cho $L = \mathcal{P}(\mathbb{N})$ là tập mọi tập con của $\mathbb{N}$, sắp thứ tự theo quan hệ bao hàm (@def:power-set). Hội là hợp và giao là giao của các tập. Các tập con hữu hạn của $\mathbb{N}$ lập thành một iđêan $I$: một tập con của một tập hữu hạn là hữu hạn, và hợp của hai tập hữu hạn là hữu hạn. Iđêan này không phải là iđêan chính. Nếu $I = \mathord{\downarrow} A$, thì $A$ hữu hạn, vì $A \in I$. Khi đó, với mỗi $n \notin A$, $A \cup \{n\}$ là một tập hữu hạn không nằm trong $A$, và đây là một mâu thuẫn. Tương tự, các tập có phần bù hữu hạn lập thành một lọc không phải là lọc chính.
:::

## Dàn các iđêan

Cho $\mathcal{I}(L)$ là tập các iđêan của $L$, sắp thứ tự theo quan hệ bao hàm. Đây là một dàn. Giao của hai iđêan $I$ và $J$ là $I \cap J$, và hội là
$$ I \vee J = \{x \in L : x \le i \vee j \text{ với ít nhất một cặp } i \in I, j \in J\} . $$ {#eq:ltc-ideal-join}

Đây là chứng minh. Tập $I \cap J$ là một tập dưới và đóng đối với phép hội, vì $I$ và $J$ đều có các tính chất đó. Nó khác rỗng: với $i \in I$ và $j \in J$, phần tử $i \wedge j$ thuộc cả hai. Vậy $I \cap J$ là một iđêan, và nó là iđêan lớn nhất nằm trong cả $I$ và $J$.

Cho $K$ là tập ở vế phải của @eq:ltc-ideal-join. Nó khác rỗng và là một tập dưới. Nó đóng đối với phép hội: nếu $x \le i \vee j$ và $x' \le i' \vee j'$, thì
$$ x \vee x' \le (i \vee i') \vee (j \vee j') , $$ {#eq:ltc-ideal-join-closed}
với $i \vee i' \in I$ và $j \vee j' \in J$. Nó chứa $I$: với $i \in I$, lấy một $j \in J$ bất kỳ, và khi đó $i \le i \vee j$. Tương tự, nó chứa $J$. Nếu một iđêan chứa $I$ và $J$, thì nó chứa mỗi $i \vee j$ và mỗi phần tử nằm dưới phần tử đó, nên nó chứa $K$. Vậy $K$ là iđêan nhỏ nhất chứa $I$ và $J$.

Ánh xạ $a \mapsto \mathord{\downarrow} a$ là một đồng cấu dàn đơn ánh từ $L$ vào $\mathcal{I}(L)$. Nó là đơn ánh, vì $a$ là phần tử lớn nhất của $\mathord{\downarrow} a$. Ta có $\mathord{\downarrow} a \cap \mathord{\downarrow} b = \mathord{\downarrow}(a \wedge b)$, vì $x \le a$ và $x \le b$ khi và chỉ khi $x \le a \wedge b$. Theo @eq:ltc-ideal-join, $\mathord{\downarrow} a \vee \mathord{\downarrow} b$ là tập các $x$ nằm dưới một $i \vee j$ nào đó với $i \le a$ và $j \le b$. Mỗi phần tử $i \vee j$ như vậy nằm dưới $a \vee b$, và $a \vee b$ là một trong số chúng. Vậy $\mathord{\downarrow} a \vee \mathord{\downarrow} b = \mathord{\downarrow}(a \vee b)$.

Vậy mỗi dàn nằm trong dàn các iđêan của nó. Với một dàn hữu hạn, hai dàn này đẳng cấu, vì mỗi iđêan là iđêan chính. Trong @ex:ltc-finite-sets thì chúng không đẳng cấu.

::: check chk:ltc-maps-ideals

1. Tìm mọi ánh xạ bảo toàn thứ tự từ xích $2$ vào chính nó. Những ánh xạ nào trong số đó là đồng cấu dàn?
2. Trong các ước của $60$, liệt kê các phần tử của iđêan $\mathord{\downarrow} 12$ và của lọc $\mathord{\uparrow} 12$.
3. Chứng minh rằng hợp của hai iđêan của một dàn là một iđêan khi một trong hai iđêan chứa iđêan kia. Hãy nêu hai iđêan của các ước của $60$ mà hợp của chúng không phải là một iđêan.
:::
