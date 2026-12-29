---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/exercises.md
source_hash: "ce645035"
translator: agent
reviewed_by: ""
---

::: exercise exr:mtd-u24-bases {level=1}
Liệt kê các cơ sở của matroid đều $U_{2,4}$. Kiểm tra phần 2 của @prop:mtd-bases với các cơ sở $\{1, 2\}$ và $\{3, 4\}$ và phần tử $1$.
:::

::: exercise exr:mtd-four-cycle-circuits {level=1}
Một đồ thị có các đỉnh $1, 2, 3, 4$ và năm cạnh: $a = 12$, một cạnh thứ hai $a'$ giữa $1$ và $2$, $b = 23$, $c = 34$ và $d = 14$. Tìm mọi mạch của matroid chu trình của nó, và tìm hạng của matroid đó.
:::

::: exercise exr:mtd-triangle-ranks {level=1}
Một tam giác trên các đỉnh $1, 2, 3$ có các cạnh $a = 12$, $b = 23$, $c = 13$, và thêm một cạnh $a'$ song song với $a$. Tìm hạng của từng tập trong 16 tập cạnh, và liệt kê các phẳng.
:::

::: exercise exr:mtd-vector-loops {level=1}
Trên $\mathbb{Q}$, lấy các vectơ $1 \mapsto (1, 2, 0)$, $2 \mapsto (0, 0, 0)$, $3 \mapsto (2, 4, 0)$, $4 \mapsto (0, 1, 1)$, $5 \mapsto (1, 3, 1)$, $6 \mapsto (3, 6, 0)$. Tìm các phần tử khuyên, các cặp phần tử song song, hạng và mọi mạch của matroid vectơ.
:::

::: exercise exr:mtd-uniform-flats {level=1}
Tìm mọi phẳng và mọi siêu phẳng của matroid đều $U_{k,n}$.
:::

::: exercise exr:mtd-symmetric-exchange {level=2}
Cho $B_1$ và $B_2$ là các cơ sở của một matroid, và cho $e \in B_1 \setminus B_2$. Chỉ ra rằng có một $f \in B_2 \setminus B_1$ làm cho cả $(B_1 \setminus \{e\}) \cup \{f\}$ lẫn $(B_2 \setminus \{f\}) \cup \{e\}$ đều là cơ sở. (Hãy tìm $f$ trong mạch cơ bản $C(e, B_2)$, ở ngoài $\operatorname{cl}(B_1 \setminus \{e\})$.)
:::

::: exercise exr:mtd-hyperplanes {level=2}
Cho $M$ là một matroid trên $E$ với $r(M) \ge 1$, và cho $\mathcal{H}$ là họ các siêu phẳng của nó. Chỉ ra rằng họ đó có ba luật: (H1) $E \notin \mathcal{H}$; (H2) nếu $H_1, H_2 \in \mathcal{H}$ và $H_1 \subseteq H_2$, thì $H_1 = H_2$; (H3) nếu $H_1 \neq H_2$ thuộc $\mathcal{H}$ và $e \in E$, thì có một $H_3 \in \mathcal{H}$ chứa $(H_1 \cap H_2) \cup \{e\}$. Kiểm tra (H3) trong $M(K_4)$ với hai tam giác và cạnh không nằm trong tam giác nào trong hai tam giác đó.
:::

::: exercise exr:mtd-graph-closure {level=2}
Cho $G$ là một đa đồ thị với tập đỉnh $V$ và tập cạnh $E$, và cho $A \subseteq E$. Chỉ ra rằng trong $M(G)$, bao đóng $\operatorname{cl}(A)$ gồm $A$, các khuyên của $G$, và các cạnh có hai đầu mút nằm trong cùng một thành phần của đồ thị $(V, A)$. Mô tả các phẳng của $M(G)$ theo cùng cách đó.
:::

::: exercise exr:mtd-parallel-classes {level=2}
Cho $M$ là một matroid trên $E$, và cho $L = \operatorname{cl}(\emptyset)$ là tập các phần tử khuyên của nó. Chỉ ra rằng các tập $F \setminus L$, với $F$ chạy qua các phẳng hạng 1, tạo thành một phân hoạch của $E \setminus L$. Chỉ ra rằng hai phần tử khác nhau ở ngoài $L$ nằm trong cùng một phần khi và chỉ khi chúng song song. Các phần là gì khi $M$ là matroid đơn?
:::

::: exercise exr:mtd-partition-transversal {level=2}
Cho $E$ là hợp rời của các tập khác rỗng $E_1, \dots, E_m$, và cho $k_1, \dots, k_m \ge 0$ là các số nguyên. Gọi $I \subseteq E$ là độc lập nếu $\lvert I \cap E_i \rvert \le k_i$ với mọi $i$. Chỉ ra rằng điều này định nghĩa một matroid hoành, gọi là một *matroid phân hoạch*, bởi một họ trong đó mỗi $E_i$ xuất hiện $k_i$ lần.
:::

::: exercise exr:mtd-uniform-transversal {level=2}
Chỉ ra rằng matroid đều $U_{k,n}$ là một matroid hoành.
:::

::: exercise exr:mtd-small-count {level=2 compute=true}
Viết một chương trình liệt kê mọi họ các tập con của $\{1, \dots, n\}$ có (I1), (I2) và (I3), với $n \le 4$. Đếm các họ đó, và đếm chúng sai khác một phép đẳng cấu. Kiểm tra các số $1, 2, 4, 8, 17$ của @sec:mtd-small và các số $1, 4, 7, 4, 1$ theo hạng với $n = 4$.
:::

::: exercise exr:mtd-greedy-min {level=2}
Chỉ ra rằng thuật toán tham lam sắp xếp các phần tử từ trọng số nhỏ nhất đến lớn nhất trả về một cơ sở có trọng số nhỏ nhất trong một matroid, với mọi trọng số. Giải thích vì sao điều này chứng minh tính đúng đắn của thuật toán Kruskal trong D1 (@alg:kruskal). Thuật toán đó có tìm được một tập độc lập có trọng số nhỏ nhất không?
:::

::: exercise exr:mtd-k4-not-transversal {level=2}
Chỉ ra rằng matroid chu trình $M(K_4)$ không phải là một matroid hoành. (Giả sử nó là matroid hoành, với một họ $A_1, \dots, A_m$, và đặt $N(e) = \{ i : e \in A_i \}$. Dùng định lý Hall (@thm:hall) để chỉ ra rằng ba cạnh của một tam giác có tổng cộng đúng hai chỉ số. Sau đó chỉ ra rằng không cạnh nào có hai chỉ số.)
:::

::: exercise exr:mtd-greedy-bottleneck {level=3}
Cho $M$ là một matroid với một trọng số $w$.

1. Cho $B$ là một cơ sở có trọng số lớn nhất. Chỉ ra rằng trọng số nhỏ nhất của một phần tử của $B$ ít nhất bằng trọng số nhỏ nhất của một phần tử của một cơ sở bất kỳ.
2. Cho $b_1 \ge \dots \ge b_r$ là các trọng số của cơ sở mà thuật toán tham lam trả về, và $c_1 \ge \dots \ge c_r$ là các trọng số của một cơ sở bất kỳ. Chỉ ra rằng $b_i \ge c_i$ với mọi $i$. Đây là một kết quả của Gale [@gale1968].
:::

::: exercise exr:mtd-matching-matroid {level=3}
Cho $G$ là một đồ thị bất kỳ với tập đỉnh $V$. Chỉ ra rằng các tập $S \subseteq V$ mà có một cặp ghép phủ mọi đỉnh của $S$ là các tập độc lập của một matroid trên $V$. (So sánh một cặp ghép cho $I$ với một cặp ghép cho $J$ qua hiệu đối xứng của chúng, như trong chứng minh của @thm:mtd-transversal.)
:::

::: exercise exr:mtd-rado {level=4 source=rado1942}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$, và cho $A_1, \dots, A_m \subseteq E$. Với $K \subseteq \{1, \dots, m\}$, viết $A(K) = \bigcup_{i \in K} A_i$. Chứng minh định lý Rado: có một hệ đại diện phân biệt của $(A_1, \dots, A_m)$ độc lập trong $M$ khi và chỉ khi $r(A(K)) \ge \lvert K \rvert$ với mọi $K$.

1. Chứng minh rằng điều kiện là cần.
2. Cho điều kiện đúng, và cho $x \neq y$ là các phần tử của $A_1$. Chỉ ra rằng điều kiện vẫn đúng khi thay $A_1$ bằng $A_1 \setminus \{x\}$ hoặc khi thay $A_1$ bằng $A_1 \setminus \{y\}$. (Nếu cả hai đều không đúng, hãy tìm các tập $K, L \subseteq \{2, \dots, m\}$ và áp dụng (R3).)
3. Thu nhỏ các tập cho đến khi mỗi tập có một phần tử, và hoàn tất chứng minh.
4. Trường hợp matroid tự do là định lý nào của D1?
:::

::: exercise exr:mtd-lean-uniform {level=2 lean=true}
Matroid đều hạng $k$ trên một tập $E$ có các tập độc lập là các tập con hữu hạn của $E$ có nhiều nhất $k$ phần tử. Chứng minh luật bổ sung của nó trong Lean, để `IndepMatroid.ofFinset` có thể dựng nó.

```lean
import Mathlib

open Finset

abbrev unifIndep {α : Type*} (E : Set α) (k : ℕ) (I : Finset α) : Prop :=
  I.card ≤ k ∧ (I : Set α) ⊆ E

theorem unifIndep_aug {α : Type*} [DecidableEq α] (E : Set α) (k : ℕ) ⦃I J : Finset α⦄
    (hI : unifIndep E k I) (hJ : unifIndep E k J) (hIJ : I.card < J.card) :
    ∃ e ∈ J, e ∉ I ∧ unifIndep E k (insert e I) := by
  sorry
```
:::

## Cùng trao đổi

- Kể cho một người bạn điều mà năm vectơ và năm cạnh của @sec:mtd-opening có chung, mà không dùng từ matroid. Sau đó cho người bạn xem danh sách @eq:mtd-bad-list và hỏi danh sách đó thiếu gì.
- Chương này cho matroid bằng các tập độc lập, hạng, mạch, bao đóng và thuật toán tham lam. Cách mô tả nào tốt nhất để kiểm tra rằng một họ là một matroid? Hãy thảo luận qua ví dụ các công việc ở @sec:mtd-greedy và các hệ đại diện ở @sec:mtd-transversals.
- Matroid của Vámos tuân theo mọi luật của chương này, nhưng không có họ vectơ nào cho nó. Điều này nói gì về các luật? Có một danh sách luật nào nắm bắt đúng các matroid vectơ không?
- *Dạy lại cho người khác.* Giải thích chứng minh rằng thuật toán tham lam đúng, với tổng @eq:mtd-abel trên một ví dụ nhỏ có bốn phần tử. Hỏi người nghe xem chứng minh dùng luật bổ sung ở đâu.
- Dự án: Với mỗi $n \le 6$, liệt kê các matroid đơn hạng 3 trên $n$ phần tử dưới dạng hình vẽ các điểm và các đường. Tìm xem những matroid nào trong số đó là matroid chu trình của đồ thị, những matroid nào là matroid hoành, và những matroid nào biểu diễn được trên $\mathbb{F}_2$.
