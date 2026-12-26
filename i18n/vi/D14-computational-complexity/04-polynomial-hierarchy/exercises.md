---
title: "Bài tập"
source: content/D14-computational-complexity/04-polynomial-hierarchy/exercises.md
source_hash: "6663636a"
translator: agent
reviewed_by: ""
---

::: exercise exr:phie-three-problems {level=1}
Viết mỗi bài toán với các lượng từ của nó trên các từ có độ dài đa thức và với một phần lõi thuộc $\mathrm{P}$, rồi cho biết mức của bài toán. (a) Đồ thị $G$ có một chu trình đi qua mọi đỉnh. (b) Công thức $\varphi$ ở dạng chuẩn tuyển đúng với mọi phép gán. (c) Không có công thức nào có ít ký hiệu hơn $\varphi$ mà có cùng giá trị với $\varphi$ với mọi phép gán.
:::

::: exercise exr:phie-sigma-one {level=1}
Chứng minh $\Sigma_1^p = \mathrm{NP}$. Một bộ kiểm chứng của @def:npc-verifier cho phép các chứng chỉ có độ dài tùy ý không vượt quá $p(|x|)$, còn @def:phie-hierarchy đòi hỏi độ dài đúng bằng $q(|x|)$.
:::

::: exercise exr:phie-ph-pspace {level=1}
Chỉ ra rằng $\Sigma_k^p \subseteq \mathrm{PSPACE}$ với mỗi $k$ bằng một máy thử mọi giá trị của các từ đứng sau lượng từ. Máy này dùng bao nhiêu không gian?
:::

::: exercise exr:phie-p-p {level=1}
Chỉ ra rằng $\mathrm{P}^{\mathrm{P}} = \mathrm{P}$ và $\mathrm{NP}^{\mathrm{P}} = \mathrm{NP}$.
:::

::: exercise exr:phie-p-np {level=2}
Chỉ ra rằng nếu $\mathrm{P} = \mathrm{NP}$ thì $\mathrm{PH} = \mathrm{P}$.
:::

::: exercise exr:phie-ph-pspace-collapse {level=2}
Chỉ ra rằng nếu $\mathrm{PH} = \mathrm{PSPACE}$ thì $\mathrm{PH} = \Sigma_k^p$ với một $k$ nào đó.
:::

::: exercise exr:phie-critical {level=2}
Một công thức ở dạng chuẩn hội được gọi là *không thỏa được tối tiểu* nếu công thức này không thỏa được, nhưng trở nên thỏa được khi ta bỏ đi một mệnh đề tuyển tùy ý của nó. Chỉ ra rằng tập các mã của những công thức này thuộc $\mathrm{DP}$.
:::

::: exercise exr:phie-last-assignment {level=2}
Với một công thức thỏa được $\varphi$ có các biến $x_1, \dots, x_n$, gọi $\mathrm{last}(\varphi)$ là phép gán $a_1 \cdots a_n$ thỏa $\varphi$ mà lớn nhất khi đọc như một số nhị phân. (a) Chỉ ra rằng một máy tất định với một lời sấm trong $\mathrm{NP}$ tính được $\mathrm{last}(\varphi)$ trong thời gian đa thức. (b) Gọi $\mathrm{LASTBIT}$ là tập các cặp $\langle \varphi, i \rangle$ sao cho $\varphi$ thỏa được và $a_i = 1$ trong $\mathrm{last}(\varphi)$. Chỉ ra rằng $\mathrm{LASTBIT}$ là đầy đủ cho $\mathrm{P}^{\mathrm{NP}}$ đối với $\leq_p$.
:::

::: exercise exr:phie-np-cap-conp {level=2}
Chỉ ra rằng $\mathrm{NP}^{\mathrm{NP} \cap \mathrm{coNP}} = \mathrm{NP}$.
:::

::: exercise exr:phie-oracle-in-p {level=2}
Cho $A \in \mathrm{P}$. Chỉ ra rằng $\Sigma_k^{p, A} = \Sigma_k^p$ với mỗi $k$, và $\mathrm{NP}^{\mathrm{NP}^A} = \Sigma_2^p$.
:::

::: exercise exr:phie-alternating-path {level=2}
Một đồ thị $G$ có các cạnh có hướng, và các đỉnh của $G$ thuộc hai loại: đỉnh tồn tại và đỉnh với mọi. Gọi $R$ là tập đỉnh nhỏ nhất có ba tính chất sau: tập này chứa $t$, chứa mỗi đỉnh tồn tại có một đỉnh kế tiếp trong $R$, và chứa mỗi đỉnh với mọi $v$ sao cho $v$ có ít nhất một đỉnh kế tiếp và mọi đỉnh kế tiếp của $v$ đều thuộc $R$. Chỉ ra rằng tập các bộ ba $\langle G, s, t \rangle$ với $s \in R$ thuộc $\mathrm{AL}$, và nêu một thuật toán trực tiếp chạy trong thời gian đa thức.
:::

::: exercise exr:phie-turing-complete {level=2}
Cho $A \in \mathrm{NP}$ với $\mathrm{SAT} \leq_T^p A$. Chỉ ra rằng $\mathrm{NP}^A = \Sigma_2^p$.
:::

::: exercise exr:phie-all-words {level=2}
Cho $M$ là một máy tất định có lời sấm. Với mọi lời sấm $X$, máy $M$ quyết định đúng trên đầu vào $1^n$ xem $X$ có chứa một từ có độ dài $n$ hay không. Chỉ ra rằng $M$ hỏi tất cả $2^n$ từ có độ dài $n$ khi $X = \emptyset$. Một máy không tất định cần bao nhiêu câu hỏi trên mỗi nhánh?
:::

::: exercise exr:phie-simulation {level=3}
(a) Chỉ ra rằng $\Sigma_k^{p, \mathrm{TQBF}} = \mathrm{PSPACE}$ với mọi $k \geq 1$. (b) Suy ra rằng một chứng minh của $\Sigma_2^p \neq \Sigma_1^p$ không thể tương đối hóa được. Các chứng minh chỉ dùng phép mô phỏng và phép chéo hóa thì tương đối hóa được.
:::

::: exercise exr:phie-root-two {level=3}
Cho $c \geq 1$ và $\varepsilon > 0$ là các số hữu tỉ với $c (c + \varepsilon) < 2$. Chỉ ra rằng không có máy nào quyết định $\mathrm{SAT}$ trong thời gian $O(m^c)$ và không gian $O(m^{\varepsilon})$. Điều kiện này cho phép những số mũ $c$ nào khi $\varepsilon$ nhỏ?
:::

::: exercise exr:phie-sparse {level=4 source=mahaney1982}
Cho $S \in \mathrm{NP}$ là một tập thưa với $\mathrm{SAT} \leq_T^p S$. Chỉ ra rằng $\mathrm{PH} = \Delta_2^p$. Gợi ý: một máy tìm số các từ của $S$ có độ dài không vượt quá một số cho trước bằng phép tìm kiếm nhị phân với một lời sấm trong $\mathrm{NP}$.
:::

::: exercise exr:phie-compute {level=2 compute=true}
Dùng `Search`, `Doubling` và `Graph.Alpha` của gói `examples/D14/hierarchy` trên $100$ đồ thị ngẫu nhiên với $n = 16$, $32$ và $64$ đỉnh, trong đó mỗi cạnh có mặt với xác suất $1/2$. Đưa ra tổng của các số $\alpha(G)$ và tổng của các số câu hỏi của mỗi cách tìm. Cách tìm nào hỏi ít câu hỏi hơn khi $n$ tăng?
:::

::: exercise exr:phie-lean {level=2 lean=true}
Một hệ phân cấp trừu tượng có các lớp tập $\sigma_k$ và $\pi_k$, trong đó $\pi_k$ là lớp các phần bù của các tập trong $\sigma_k$. Một toán tử $E$ trên các lớp là đơn điệu và đóng vai trò của lượng từ tồn tại: ta có $\sigma_{k+1} = E(\pi_k)$ và $E(\sigma_k) \subseteq \sigma_k$. Chứng minh trong Lean rằng nếu $\sigma_k \subseteq \pi_k$ thì $\sigma_j \subseteq \sigma_k$ với mọi $j \geq k$.

```lean
import Mathlib.Order.Monotone.Basic
import Mathlib.Order.BooleanAlgebra.Set

theorem collapse {β : Type*} (E : Set (Set β) → Set (Set β)) (hE : Monotone E)
    (σ π : ℕ → Set (Set β)) (hπ : ∀ k, π k = {A | Aᶜ ∈ σ k})
    (hσ : ∀ k, σ (k + 1) = E (π k)) (hmerge : ∀ k, E (σ k) ⊆ σ k)
    (k : ℕ) (h : σ k ⊆ π k) : ∀ j, k ≤ j → σ j ⊆ σ k := by
  sorry
```
:::
