---
title: Lời giải
source: content/N6-measure/02-sigma-algebras/solutions.md
source_hash: "f6eae4d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:salg-algebras
1. Họ thứ nhất là một đại số: nó là họ các hợp của các ô $\{1\}$ và $\{2, 3, 4\}$. Họ thứ hai thì không, vì thiếu phần bù $\{2, 3, 4\}$ của $\{1\}$.
2. Với $E_1, E_2, \dots \in \mathcal{A}$, các tập $A_n = E_1 \cup \dots \cup E_n$ thuộc $\mathcal{A}$ và tăng, với cùng hợp như các $E_n$.
3. Nó là một đại số: phép lấy phần bù đổi chỗ các tập hữu hạn và các tập đối hữu hạn, hợp của hai tập hữu hạn là hữu hạn, và một hợp với một tập đối hữu hạn là đối hữu hạn. Nó không phải là một σ-đại số: các số chẵn là hợp của các tập $\{2n\}$, và chúng không hữu hạn cũng không đối hữu hạn.
:::

::: answer chk:salg-generated
1. Các nguyên tử là $\{1\}$, $\{2\}$, $\{3\}$ và $\{4, 5\}$, nên $\sigma(\{A, B\})$ có $2^4 = 16$ phần tử.
2. Các tập một điểm nằm trong σ-đại số $\mathcal{C}$ gồm các tập đếm được và đối đếm được, nên $\sigma(\text{các điểm}) \subseteq \mathcal{C}$. Mỗi tập đếm được là một hợp đếm được các điểm, và mỗi tập đối đếm được là phần bù của một tập như vậy, nên $\mathcal{C} \subseteq \sigma(\text{các điểm})$. Khoảng $[0, 1]$ là một tập Borel không thuộc $\mathcal{C}$.
3. Các nửa đường thẳng $(x, \infty)$ là tập mở, nên chúng là tập Borel. Phần bù của chúng là các nửa đường thẳng $(-\infty, x]$ với $x$ hữu tỉ, và theo @prop:salg-borel-generators các nửa đường thẳng này sinh ra $\mathcal{B}(\mathbb{R})$.
:::

::: answer chk:salg-measures
1. $\mu(\{a, b, c\}) = 0.55$, $\mu(\{c, d, e\}) = 0.60$, và hợp là $X$, có độ đo $1$. Giao là $\{c\}$, có độ đo $0.15$, và $1 + 0.15 = 0.55 + 0.60$.
2. $\mu([0, 1]) = 5$, $\mu((0, 1)) = 0$ và $\mu(\{1, 2, 3\}) = 3$.
3. $\mu(A_n) = n$ tăng tới $\infty = \mu(\mathbb{N})$.
:::

::: answer chk:salg-complete
1. Các tập không là các tập Borel không chứa $0$. Mệnh đề $x^2 > 0$ chỉ sai tại $0$, và $\{0\}$ không phải là tập không, nên nó không đúng $\mu$-h.k.n. Mệnh đề $x^2 \ge 0$ đúng khắp nơi, nên nó đúng $\mu$-h.k.n.
2. Tập không là $\{1, 2\}$, nên $\overline{\mathcal{A}}$ có $8$ tập $\emptyset$, $\{1\}$, $\{2\}$, $\{1, 2\}$, $\{3, 4\}$, $\{1, 3, 4\}$, $\{2, 3, 4\}$ và $X$.
3. Nếu không gian đầy đủ thì mỗi $N$ nằm trong một tập không đều thuộc $\mathcal{A}$, nên $A \cup N \in \mathcal{A}$. Ngược lại, nếu $\overline{\mathcal{A}} = \mathcal{A}$ thì một tập con $N$ của một tập không là $\emptyset \cup N \in \mathcal{A}$.
:::

::: answer chk:salg-pi-lambda
1. Không: hai khoảng rời nhau giao nhau bằng $\emptyset$, mà $\emptyset$ không phải là một khoảng $[a, b]$ với $a \le b$. Khi thêm $\emptyset$, họ này là một π-hệ.
2. $\{\emptyset, X, \{1, 2\}, \{3, 4\}, \{1, 3\}, \{2, 4\}\}$. Nó không phải là một σ-đại số, vì thiếu $\{1, 2\} \cap \{1, 3\} = \{1\}$.
3. Theo luật De Morgan, $E \cap F = (E^c \cup F^c)^c$, nên hệ này là một π-hệ, và áp dụng được @lem:salg-pi-dynkin.
:::

::: answer chk:salg-uniqueness
1. Các nửa đường thẳng $[x, \infty)$ tạo thành một π-hệ, vì $[x, \infty) \cap [y, \infty) = [\max(x, y), \infty)$. Phần bù của chúng $(-\infty, x)$ cho $(-\infty, x] = \bigcap_n (-\infty, x + \frac1n)$, nên chúng sinh ra $\mathcal{B}(\mathbb{R})$ theo @prop:salg-borel-generators. Vì $\mu(\mathbb{R}) = \nu(\mathbb{R}) = 1$, @thm:salg-uniqueness cho $\mu = \nu$.
2. Độ đo đếm và hai lần độ đo đếm: cả hai gán $\infty$ cho mỗi khoảng mở $(a, b)$ với $a < b$, và $0$ cho $\emptyset$.
3. Các tập $(a - \frac1n, a]$ giảm tới $\{a\}$ và có độ đo hữu hạn, nên $\mu(\{a\}) = \lim_n \left(F(a) - F(a - \frac1n)\right) = F(a) - F(a^-)$, là bước nhảy của $F$ tại $a$.
:::

## Bài tập

::: solution exr:salg-two-sets
Các nguyên tử là $\{1, 2\} = A \setminus B$, $\{3\} = A \cap B$, $\{4\} = B \setminus A$ và $\{5\}$. $16$ hợp là $\emptyset$, $\{1, 2\}$, $\{3\}$, $\{4\}$, $\{5\}$, $\{1, 2, 3\}$, $\{1, 2, 4\}$, $\{1, 2, 5\}$, $\{3, 4\}$, $\{3, 5\}$, $\{4, 5\}$, $\{1, 2, 3, 4\}$, $\{1, 2, 3, 5\}$, $\{1, 2, 4, 5\}$, $\{3, 4, 5\}$ và $X$. Tập $\{1\}$ không phải là một phần tử, còn $\{1, 2, 5\}$ thì có.
:::

::: solution exr:salg-which-families
1. Một π-hệ, vì $\{1\} \cap \{2\} = \emptyset$. Không phải hệ Dynkin hay đại số, vì thiếu $X$.
2. Không phải π-hệ: thiếu $\{2, 3, 4\} \cap \{1, 2\} = \{2\}$. Không phải hệ Dynkin: $\{1\}$ và $\{3, 4\}$ rời nhau, và hợp $\{1, 3, 4\}$ của chúng bị thiếu. Do đó không phải đại số.
3. Một hệ Dynkin: nó chứa $X$ và các phần bù, và các cặp rời nhau duy nhất là một tập và phần bù của nó, hoặc các cặp chứa $\emptyset$. Không phải π-hệ, vì thiếu $\{1, 2\} \cap \{1, 3\} = \{1\}$, và do đó không phải đại số.
4. Đây là $8$ hợp của các ô $\{1\}$, $\{2\}$ và $\{3, 4\}$, nên họ này là một σ-đại số, và là cả ba.
:::

::: solution exr:salg-three-sets
1. $\mu(C) = 0.9 - 0.2 - 0.3 = 0.4$ và $\mu(A \cup C) = 0.6$.
2. Theo phần 2 của @prop:salg-subadditive, $\mu(A \cup B \cup C) = \mu(A \cup B) + \mu(C) - \mu((A \cap C) \cup (B \cap C))$. Áp dụng cùng quy tắc cho $\mu(A \cup B)$ và cho $\mu((A \cap C) \cup (B \cap C))$, với số hạng giao là $\mu(A \cap B \cap C)$, rồi gom các số hạng.
:::

::: solution exr:salg-generators
1. Các tập compact là tập đóng, nên chúng là tập Borel. Mỗi $[a, b]$ là compact, và $(a, b) = \bigcup_n [a + \frac1n, b - \frac1n]$, nên các khoảng mở nằm trong σ-đại số sinh bởi các tập compact. Áp dụng phần 1 của @prop:salg-borel-generators.
2. Mỗi $[a, b) = \bigcap_n (a - \frac1n, b)$ là một tập Borel. Với $a < b$ hữu tỉ, $(a, b) = \bigcup_n [a + \frac1n, b)$, với $n$ lớn, là một hợp đếm được các khoảng như vậy có đầu mút hữu tỉ. Áp dụng @prop:salg-borel-generators với các đầu mút hữu tỉ.

Các đĩa mở là tập mở. Cho $U \subseteq \mathbb{R}^2$ mở, $x \in U$ và $B(x, r) \subseteq U$. Lấy một điểm $q$ có tọa độ hữu tỉ với $|x - q| < \frac r3$, và một số hữu tỉ $s$ với $\frac r3 < s < \frac{2r}3$. Khi đó $x \in B(q, s)$, và với $y \in B(q, s)$, $|y - x| < s + \frac r3 < r$, nên $B(q, s) \subseteq U$. Vậy $U$ là hợp của đếm được các đĩa có tâm và bán kính hữu tỉ nằm trong $U$.
:::

::: solution exr:salg-finite-or-uncountable
1. Gọi $E \in \mathcal{A}$ là lớn nếu có vô hạn phần tử của $\mathcal{A}$ nằm trong $E$. Tập $X$ là lớn. Cho $E$ lớn, và lấy $G \in \mathcal{A}$ với $G \subseteq E$, $G \ne \emptyset$ và $G \ne E$. Một phần tử $F \subseteq E$ là $(F \cap G) \cup (F \cap (E \setminus G))$, nên nếu $G$ và $E \setminus G$ mỗi tập chỉ có hữu hạn phần tử nằm dưới nó thì $E$ cũng vậy. Vậy một trong hai tập là lớn. Gọi nó là $E_1$, và gọi $A_1$ là tập còn lại, khác rỗng. Lặp lại với $E_1$ thay cho $X$ để được $A_2 \subseteq E_1$ và một tập lớn $E_2 \subseteq E_1$, và cứ thế. Mỗi $A_{n+1}$ nằm trong $E_n$, tập này rời với $A_1, \dots, A_n$.
2. Với mỗi tập $S \subseteq \mathbb{N}$, hợp $\bigcup_{n \in S} A_n$ thuộc $\mathcal{A}$, và các tập $S$ khác nhau cho các hợp khác nhau, vì các $A_n$ rời nhau và khác rỗng. Vậy $\mathcal{A}$ có ít nhất nhiều phần tử bằng $\mathcal{P}(\mathbb{N})$, là tập không đếm được (@cor:card-power-nat-uncountable).
:::

::: solution exr:salg-finitely-additive
1. Nếu $E$ và $F$ rời nhau và cả hai hữu hạn thì hợp hữu hạn và $0 = 0 + 0$. Nếu một tập vô hạn thì hợp vô hạn và $\infty = \infty$. Nhưng $\mathbb{N}$ là hợp rời nhau của các tập $\{n\}$, và $\mu(\mathbb{N}) = \infty \ne 0 = \sum_n \mu(\{n\})$.
2. Hai tập đối hữu hạn luôn giao nhau, vì giao của chúng là đối hữu hạn. Vậy trong hai phần tử rời nhau có nhiều nhất một tập đối hữu hạn, và $\nu(E \cup F) = \nu(E) + \nu(F)$ trong mọi trường hợp. Nhưng $\nu(\mathbb{N}) = 1$ và $\sum_n \nu(\{n\}) = 0$, dù $\mathbb{N}$ và mọi $\{n\}$ đều là phần tử của đại số.
:::

::: solution exr:salg-countable-measure
Tập rỗng đếm được, nên $\mu(\emptyset) = 0$. Cho các $E_n$ là các phần tử rời nhau. Hai tập đối đếm được luôn giao nhau, vì $\mathbb{R}$ không đếm được, nên có nhiều nhất một $E_n$ đối đếm được. Nếu không có tập nào như vậy thì hợp đếm được và cả hai vế bằng $0$. Nếu $E_m$ đối đếm được thì hợp đối đếm được, và cả hai vế bằng $1$. Độ đo này đầy đủ: các tập không là các tập đếm được, và các tập con của chúng đếm được, nên chúng là phần tử.
:::

::: solution exr:salg-dirac-completion
Các tập không là các tập Borel không chứa $0$. Cho $S$ là một tập không phải tập Borel. Khi đó $S \setminus \{0\}$ cũng không phải tập Borel, vì nếu không thì $S$ sẽ là hợp của hai tập Borel. Nó nằm trong tập không $\mathbb{R} \setminus \{0\}$, nên $\mu$ không đầy đủ. Trong bổ sung, mỗi $E$ với $0 \notin E$ là $\emptyset \cup E$ với $E \subseteq \mathbb{R} \setminus \{0\}$, có độ đo $0$, và mỗi $E$ với $0 \in E$ là $\{0\} \cup (E \setminus \{0\})$, có độ đo $\delta_0(\{0\}) = 1$. Vậy $\overline{\mathcal{A}} = \mathcal{P}(\mathbb{R})$ và $\bar\mu = \delta_0$.
:::

::: solution exr:salg-restriction
1. $\mu_E(\emptyset) = 0$, và nếu các $A_n$ rời nhau thì các $A_n \cap E$ cũng vậy, với hợp $\left(\bigcup_n A_n\right) \cap E$.
2. $E = X \cap E$; phần bù của $A \cap E$ trong $E$ là $A^c \cap E$; và $\bigcup_n (A_n \cap E) = \left(\bigcup_n A_n\right) \cap E$. Mỗi $A \cap E$ thuộc $\mathcal{A}$, và một phần tử $B \subseteq E$ là $B \cap E$.
3. Nếu $X = \bigcup_n X_n$ với $\mu(X_n) < \infty$ thì các $Y_n = X_1 \cup \dots \cup X_n$ tăng tới $X$, và $\mu(Y_n) \le \sum_{k \le n} \mu(X_k) < \infty$. Chiều ngược lại đúng theo @def:salg-measure, vì các tập tăng là một trường hợp riêng.
:::

::: solution exr:salg-compute
Một lần chạy với $10\,000$ lần thử cho các giá trị trung bình sau:

| $m$ | số nguyên tử trung bình | $2^m (1 - (1 - 2^{-m})^{10})$ | tỉ lệ có $10$ nguyên tử |
| --- | --- | --- | --- |
| $1$ | $1.998$ | $1.998$ | $0$ |
| $2$ | $3.766$ | $3.775$ | $0$ |
| $3$ | $5.897$ | $5.895$ | $0$ |
| $4$ | $7.590$ | $7.609$ | $0.026$ |
| $5$ | $8.701$ | $8.705$ | $0.203$ |
| $6$ | $9.328$ | $9.325$ | $0.481$ |

Mỗi điểm nhận một từ ngẫu nhiên gồm $m$ câu trả lời, là một trong $2^m$ từ, mọi từ đồng khả năng. Các nguyên tử là các từ mà có điểm nào đó nhận được. Một từ cho trước bị cả $10$ điểm bỏ qua với xác suất $(1 - 2^{-m})^{10}$, và lấy tổng trên $2^m$ từ cho số kỳ vọng. σ-đại số là toàn bộ tập lũy thừa khi $10$ điểm nhận $10$ từ khác nhau, điều này với $m = 6$ có xác suất $\frac{64 \cdot 63 \cdots 55}{64^{10}} \approx 0.477$. Với $m \le 3$ có nhiều nhất $8$ từ, nên không bao giờ có $10$ nguyên tử.
:::

::: solution exr:salg-lean
Phần thứ nhất là `Measure.dirac_apply_of_mem`, không cần tính đo được. Với phần thứ hai, `Measure.dirac_apply'` viết $\delta_a(s)$ thành hàm chỉ thị của $s$ tại $a$ khi $s$ đo được. Phần thứ ba là `tendsto_measure_iUnion_atTop`; Mathlib chứng minh nó cho mọi tập, không chỉ các tập đo được, vì nó làm việc với độ đo ngoài. Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.

```lean
import Mathlib

open MeasureTheory Set Filter Topology

theorem dirac_of_mem {α : Type*} [MeasurableSpace α] {a : α} {s : Set α} (h : a ∈ s) :
    Measure.dirac a s = 1 :=
  Measure.dirac_apply_of_mem h

theorem dirac_of_not_mem {α : Type*} [MeasurableSpace α] {a : α} {s : Set α}
    (hs : MeasurableSet s) (h : a ∉ s) : Measure.dirac a s = 0 := by
  rw [Measure.dirac_apply' a hs, Set.indicator_of_notMem h]

theorem from_below {α : Type*} [MeasurableSpace α] (μ : Measure α) (A : ℕ → Set α)
    (hA : Monotone A) : Tendsto (fun n => μ (A n)) atTop (𝓝 (μ (⋃ n, A n))) :=
  tendsto_measure_iUnion_atTop hA
```
:::

::: solution exr:salg-limits-of-sets
1. Các tập $B_n = \bigcap_{k \ge n} E_k$ tăng tới $\liminf E_n$, và $\mu(B_n) \le \inf_{k \ge n} \mu(E_k)$. Theo @thm:salg-continuity, $\mu(\liminf E_n) = \lim_n \mu(B_n) \le \lim_n \inf_{k \ge n} \mu(E_k) = \liminf \mu(E_n)$.
2. Các tập $C_n = \bigcup_{k \ge n} E_k$ giảm tới $\limsup E_n$, có độ đo hữu hạn, và $\mu(C_n) \ge \sup_{k \ge n} \mu(E_k)$. Phần 2 của @thm:salg-continuity cho khẳng định. Với độ đo đếm trên $\mathbb{N}$ và $E_n = \{n\}$, mỗi điểm chỉ nằm trong một $E_n$, nên $\limsup E_n = \emptyset$, trong khi $\mu(E_n) = 1$.
3. Với mỗi $n$, $\mu(\limsup E_n) \le \mu(C_n) \le \sum_{k \ge n} \mu(E_k)$, theo @prop:salg-subadditive, và phần đuôi của một chuỗi hội tụ tiến tới $0$.
:::

::: solution exr:salg-completion-sandwich
Nếu $E = A \cup N$ với $N \subseteq Z$ và $\mu(Z) = 0$, lấy $B = A \cup Z$; khi đó $A \subseteq E \subseteq B$ và $B \setminus A \subseteq Z$. Ngược lại, nếu $A \subseteq E \subseteq B$ với $\mu(B \setminus A) = 0$ thì $E = A \cup (E \setminus A)$ với $E \setminus A \subseteq B \setminus A$. Trong cả hai trường hợp $\bar\mu(E) = \mu(A)$ và $\mu(B) = \mu(A) + \mu(B \setminus A) = \mu(A)$.
:::

::: solution exr:salg-monotone-class
1. Với các phần tử $E_1, E_2, \dots$ của một lớp đơn điệu $\mathcal{M}$ đồng thời là một đại số, các tập $E_1 \cup \dots \cup E_n$ là phần tử và tăng, nên hợp $\bigcup_n E_n$ của chúng là một phần tử.
2. Họ các tập $A$ với $A^c \in \mathcal{M}$ là một lớp đơn điệu, vì phép lấy phần bù biến dãy tăng thành dãy giảm, và nó chứa $\mathcal{A}_0$. Vậy nó chứa $\mathcal{M}$, và $\mathcal{M}$ đóng với phần bù. Bước 1: với $B \in \mathcal{A}_0$, các tập $A$ với $A \cap B \in \mathcal{M}$ tạo thành một lớp đơn điệu, vì $\left(\bigcup_n A_n\right) \cap B = \bigcup_n (A_n \cap B)$ và tương tự với giao. Nó chứa $\mathcal{A}_0$, nên nó chứa $\mathcal{M}$. Bước 2: với $A \in \mathcal{M}$, các tập $C$ với $C \cap A \in \mathcal{M}$ tạo thành một lớp đơn điệu chứa $\mathcal{A}_0$ theo bước 1, nên nó chứa $\mathcal{M}$. Vậy $\mathcal{M}$ đóng với giao và phần bù, và $X \in \mathcal{A}_0 \subseteq \mathcal{M}$, nên nó là một đại số.
3. Theo phần 1 và 2, $\mathcal{M}$ là một σ-đại số chứa $\mathcal{A}_0$, nên $\sigma(\mathcal{A}_0) \subseteq \mathcal{M}$. Một σ-đại số là một lớp đơn điệu, nên $\mathcal{M} \subseteq \sigma(\mathcal{A}_0)$.
:::

::: solution exr:salg-four-points
1. Cho $\mu$ gán cho mỗi điểm $\frac14$, và $\nu = \frac12 \delta_1 + \frac12 \delta_4$. Cả hai gán $\frac12$ cho $\{1, 2\}$ và cho $\{1, 3\}$, và $\mu(\{1\}) = \frac14 \ne \frac12 = \nu(\{1\})$. Các nguyên tử của hai tập này là bốn điểm, nên chúng sinh ra $\mathcal{P}(X)$.
2. Họ $\{\{1, 2\}, \{1, 3\}, \{1\}\}$ là một π-hệ, và tổng khối lượng của cả hai đều là $1$. Áp dụng @thm:salg-uniqueness.
3. Mỗi tập $(a, b] \cap \mathbb{Q}$ với $a < b$ là vô hạn, nên cả hai độ đo gán cho nó $\infty$. Hai tập như vậy giao nhau theo một tập cùng dạng hoặc theo $\emptyset$. Mỗi điểm $\{q\} = \bigcap_n (q - \frac1n, q] \cap \mathbb{Q}$ thuộc σ-đại số sinh ra, và mỗi tập con của $\mathbb{Q}$ cũng vậy, như một hợp đếm được các điểm. Nhưng $\mu(\{0\}) = 1 \ne 2 = \nu(\{0\})$. Giả thiết không thỏa mãn là giả thiết về các tập $X_n$: không phần tử nào của π-hệ có độ đo hữu hạn.
:::

::: solution exr:salg-translation
1. Khoảng $(0, 1]$ là hợp rời nhau của $q$ tịnh tiến $(0, \frac1q] + \frac jq$, $j = 0, \dots, q - 1$, nên $1 = q \, \mu((0, \frac1q])$. Với $a < b$ hữu tỉ, viết $b - a = \frac pq$; khi đó $(a, b]$ là hợp rời nhau của $p$ tịnh tiến $(0, \frac1q] + a + \frac jq$, $j = 0, \dots, p - 1$.
2. Cho $a < b$ là các số thực, và lấy các số hữu tỉ $a_m \downarrow a$ và $b_n \downarrow b$. Với $n$ cố định, các khoảng $(a_m, b_n]$ tăng tới $(a, b_n]$, nên $\mu((a, b_n]) = \lim_m (b_n - a_m) = b_n - a$. Các khoảng $(a, b_n]$ giảm tới $(a, b]$ và có độ đo hữu hạn, nên $\mu((a, b]) = \lim_n (b_n - a) = b - a$.
3. Hai độ đo như vậy bằng nhau trên mọi $(a, b]$, với giá trị hữu hạn, nên chúng bằng nhau theo @cor:salg-line.
:::

::: solution exr:salg-borel-1898
Cho $\mathcal{B}_0$ là họ nhỏ nhất chứa các khoảng của $[0, 1]$ và đóng với hai phép toán. Nó chứa $[0, 1]$, và phần bù $[0, 1] \setminus E$ là một hiệu thuộc loại được phép, nên $\mathcal{B}_0$ là một hệ Dynkin trên $[0, 1]$. Các khoảng, cùng với $\emptyset$, tạo thành một π-hệ sinh ra $\mathcal{B}([0, 1])$, nên $\mathcal{B}([0, 1]) \subseteq \mathcal{B}_0$ theo @thm:salg-pi-lambda. Ngược lại, $\mathcal{B}([0, 1])$ chứa các khoảng và đóng với cả hai phép toán, nên $\mathcal{B}_0 \subseteq \mathcal{B}([0, 1])$. Borel còn phải chứng minh rằng các quy tắc của ông gán cho mỗi tập đúng một giá trị: một tập có thể đạt được theo nhiều cách, và giá trị không được phụ thuộc vào cách, và không được âm. Các bài giảng không đưa ra chứng minh đầy đủ cho điều này. Theo @thm:salg-uniqueness có nhiều nhất một giá trị như vậy, và Chương 3, theo Lebesgue, chứng minh rằng có một giá trị như vậy.
:::

::: solution exr:salg-dynkin-1961
Cho $\mathcal{L}$ chứa $X$ và đóng với các hiệu thực sự và các hợp tăng. Khi đó $E^c = X \setminus E \in \mathcal{L}$. Nếu $E$ và $F$ là các phần tử rời nhau thì $E \subseteq F^c$, nên $F^c \setminus E \in \mathcal{L}$ và phần bù $E \cup F$ của nó thuộc $\mathcal{L}$. Bằng quy nạp, các hợp hữu hạn rời nhau là phần tử, và một hợp đếm được rời nhau là hợp tăng của các phần hữu hạn của nó. Vậy $\mathcal{L}$ là một hệ Dynkin. Ngược lại, một hệ Dynkin đóng với các hiệu thực sự, như đã chỉ ra trước @lem:salg-pi-dynkin, và một hợp tăng $\bigcup_n A_n$ là hợp rời nhau của $A_1$ và các hiệu thực sự $A_{n+1} \setminus A_n$. Theo ngôn ngữ của Dynkin, định lý phát biểu: nếu một π-hệ $\mathcal{P}$ nằm trong một hệ $\mathcal{L}$ loại này thì $\sigma(\mathcal{P}) \subseteq \mathcal{L}$. Chứng minh của @thm:salg-pi-lambda vẫn đi qua: trong bước 1, $A^c \cap B = B \setminus (A \cap B)$ là một hiệu thực sự, và một hợp tăng của các tập $A_n$ cho hợp tăng của các tập $A_n \cap B$.
:::
