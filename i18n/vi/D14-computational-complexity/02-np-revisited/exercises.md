---
title: "Bài tập"
source: content/D14-computational-complexity/02-np-revisited/exercises.md
source_hash: "c26b7a8e"
translator: agent
reviewed_by: ""
---

::: exercise exr:npcr-tally-sparse {level=1}
Chỉ ra rằng mỗi tập đơn ký hiệu đều thưa, và tìm đa thức $p$ nhỏ nhất dùng được cho mọi tập đơn ký hiệu. Nêu một tập thưa không phải là tập đơn ký hiệu và có một từ với mỗi độ dài.
:::

::: exercise exr:npcr-three-sat-padding {level=1}
Viết ra $\mathrm{pad}(\varphi, 10)$ cho $\varphi = (x_1 \vee \neg x_2 \vee x_3)$ với hàm chèn cho $\mathrm{3SAT}$ trong chứng minh của @prop:npcr-sat-paddable. Sau đó kiểm tra ba tính chất của @def:npcr-paddable cho hàm này, kể cả với các từ không phải là mã.
:::

::: exercise exr:npcr-primes {level=1}
Cho $\mathrm{PRIMES}$ là tập các cách viết nhị phân của các số nguyên tố. Chỉ ra rằng $\mathrm{PRIMES} \in \mathrm{NP} \cap \mathrm{coNP}$. Đưa ra một chứng chỉ đầy đủ của số nguyên tố $29$.
:::

::: exercise exr:npcr-factor {level=1}
Giả sử $\mathrm{FACTOR} \in \mathrm{P}$. Chỉ ra rằng có một máy tìm được phân tích của $N$ thành thừa số nguyên tố trong thời gian đa thức theo $\log N$. Bao nhiêu câu hỏi $\langle N, d \rangle \in \mathrm{FACTOR}$ là đủ cho một số $N$ có $600$ chữ số thập phân?
:::

::: exercise exr:npcr-count-sets {level=2}
Có bao nhiêu tập đơn ký hiệu, và có bao nhiêu tập thưa? Sau đó, từ mỗi tập chỉ giữ lại các từ có độ dài không vượt quá $n$. Các tập đơn ký hiệu cho bao nhiêu tập khác nhau? Tìm một cận cho các tập thưa với một đa thức $p$ đã cho, và so sánh với số lượng của mọi tập.
:::

::: exercise exr:npcr-exp-nexp {level=2}
Chỉ ra rằng từ $\mathrm{E} = \mathrm{NE}$ suy ra $\mathrm{EXP} = \mathrm{NEXP}$. Vì sao cùng lập luận đó không cho thấy rằng từ $\mathrm{EXP} = \mathrm{NEXP}$ suy ra $\mathrm{E} = \mathrm{NE}$?
:::

::: exercise exr:npcr-tally-converse {level=2}
Chiều thứ hai trong chứng minh của @thm:npcr-tally cho thấy một nửa của mỗi khẳng định sau đây về tập $U_A$ của @eq:npcr-tally-set. Chứng minh các nửa còn lại: $A \in \mathrm{NE}$ khi và chỉ khi $U_A \in \mathrm{NP}$, và $A \in \mathrm{E}$ khi và chỉ khi $U_A \in \mathrm{P}$.
:::

::: exercise exr:npcr-graph-padding {level=2}
Chỉ ra rằng $\mathrm{CLIQUE}$ và $\mathrm{HAMILTONIAN\ PATH}$ là chèn được.

(a) Với $\mathrm{CLIQUE}$, hoàn thành chứng minh của @prop:npcr-sat-paddable. Bạn tìm các chữ cái của $y$ trong đồ thị mới như thế nào?

(b) Với $\mathrm{HAMILTONIAN\ PATH}$, thêm vào đồ thị $G$ một đỉnh $u$ được nối với mọi đỉnh của $G$, và một đỉnh $v$ được nối với $u$. Sau $v$ là một xích gồm các tam giác hoặc các đường đi có ba đỉnh, mỗi chữ cái một hình.
:::

::: exercise exr:npcr-finite {level=2}
Giả sử $\mathrm{P} \neq \mathrm{NP}$. Chỉ ra trực tiếp, không dùng @thm:npcr-mahaney, rằng không tập hữu hạn nào là NP-khó. Bạn có thể nói gì về một tập có phần bù hữu hạn?
:::

::: exercise exr:npcr-tfnp-hard {level=2}
Giả sử $\mathrm{NP} = \mathrm{coNP}$. Chỉ ra rằng có một bài toán trong $\mathrm{TFNP}$ là NP-khó. Vậy mệnh đề đảo của @prop:npcr-tfnp là đúng.
:::

::: exercise exr:npcr-sparse-conp {level=2}
Cho $S$ là một tập thưa, và giả sử mỗi tập trong $\mathrm{coNP}$ quy dẫn được về $S$. Chỉ ra rằng $\mathrm{P} = \mathrm{NP}$. Hãy thay đổi cách tỉa trong @alg:npcr-pruning.
:::

::: exercise exr:npcr-slow-growth {level=2}
Với một hàm $h$, gọi $S_h$ là tập các từ $\varphi \, 0 \, 1^{n^{h(n)}}$ với $\varphi \in \mathrm{SAT}$ và $n = |\varphi| \geq 1$.

(a) Giả sử $h$ tính được từ $1^n$ trong thời gian đa thức, và $h(n) \geq \frac n{\log n}$ với $n \geq 2$. Chỉ ra rằng $S_h \in \mathrm{P}$.

(b) Hàm $H$ của @eq:npcr-ladner-h chỉ tăng khi $\Pi$ đã tìm ra một lỗi. Chứng minh của @thm:npcr-ladner dùng điều này ở chỗ nào? Ta mất gì nếu thay vào đó ta lấy $h(n) = \lceil \log \log n \rceil$ với $n \geq 4$?

(c) Có người định nghĩa $H(n)$ là số $i$ nhỏ nhất sao cho $P_i$ quyết định đúng $S$ trên mọi từ có không quá $n$ chữ cái. Tìm hai vấn đề của định nghĩa này.
:::

::: exercise exr:npcr-incomparable {level=3}
Giả sử $\mathrm{P} \neq \mathrm{NP}$. Xây dựng $A, B \in \mathrm{NP}$ sao cho $A \not\le_p B$ và $B \not\le_p A$. Chỉ ra rằng cả hai tập đều là NP-trung gian. (Gợi ý: cắt các độ dài thành các khoảng. Trên mỗi khoảng, một trong hai tập là $\mathrm{SAT}$ còn tập kia rỗng. Một tiến trình như trong chứng minh của @thm:npcr-ladner quyết định khi nào một khoảng kết thúc.)
:::

::: exercise exr:npcr-density {level=3}
Cho $A$ và $B$ là các tập quyết định được với $A \le_p B$ và $B \not\le_p A$, trong đó $A$ không rỗng và không phải là tập mọi từ. Xây dựng một tập quyết định được $C$ sao cho $A \le_p C \le_p B$, $B \not\le_p C$ và $C \not\le_p A$. (Gợi ý: cho $C$ gồm các từ $0x$ với $x \in A$ và các từ $1x$ với $x \in B$ mà $|x|$ nằm trong một số khoảng nhất định.)
:::

::: exercise exr:npcr-clause-count {level=3}
Viết công thức cho máy $N_{3,5}$ của @ex:npcr-snapshots, với $4$ bit cho $12$ trạng thái, $2$ bit cho mỗi ký hiệu trong hai ký hiệu và $1$ bit cho lựa chọn. Các trạng thái là: đoán, thừa số $3$ với các số nhớ từ $0$ tới $2$, thừa số $5$ với các số nhớ từ $0$ tới $4$, sai, có và không. Dùng các cây quyết định đầy đủ như trong @lem:npcr-determined cho sáu loại điều kiện, và thêm một mệnh đề tuyển cho mỗi chữ cái của $x$. Chỉ ra rằng có đúng $58\,405 n + 29\,253$ mệnh đề tuyển. Tìm số này với $n = 3$.
:::

::: exercise exr:npcr-uniform-diagonal {level=4 source=schoening1982}
Một lớp $\mathcal{C}$ các tập được gọi là *trình bày được đệ quy* nếu lớp này rỗng hoặc có một danh sách $C_1, C_2, \dots$ gồm đúng các tập của nó. Phải có một thuật toán quyết định từ $i$ và $x$ xem có $x \in C_i$ hay không. Lớp này được gọi là *đóng với các thay đổi hữu hạn* nếu cùng với một tập $C$, lớp chứa mỗi tập chỉ khác $C$ ở hữu hạn từ.

(a) Cho $\mathcal{C}_1$ và $\mathcal{C}_2$ là các lớp trình bày được đệ quy và đóng với các thay đổi hữu hạn, và cho $A_1 \notin \mathcal{C}_1$ và $A_2 \notin \mathcal{C}_2$ là các tập quyết định được. Xây dựng một tập $A$ với $A \notin \mathcal{C}_1 \cup \mathcal{C}_2$. Nếu $A_1 \in \mathrm{P}$, và nếu $A_2$ không rỗng và không phải là tập mọi từ, thì tập của bạn phải thỏa mãn $A \le_p A_2$.

(b) Chỉ ra rằng $\mathrm{P}$ trình bày được đệ quy. Chỉ ra rằng lớp các tập NP-đầy đủ trình bày được đệ quy.

(c) Suy ra @thm:npcr-ladner.
:::

::: exercise exr:npcr-compute-pruning {level=2 compute=true}
Dùng `Pruned`, `Labels` và `Random3` của gói `examples/D14/npsets` cho các công thức ngẫu nhiên với $m = 8, 12, 16$ biến, $\lfloor 4.3 m \rfloor$ mệnh đề tuyển có ba literal và $B = 4$ hoặc $8$ nhãn trong $S$. Lấy $9$ nhãn nằm ngoài $S$. Cho biết trung bình và giá trị lớn nhất của số nhãn được tính trên $50$ công thức, và so sánh với $2Bm$ và với kích thước của cây.
:::

::: exercise exr:npcr-lean {level=2 lean=true}
Cho $f$ quy dẫn $A$ về $B$ và cho $g$ quy dẫn $B$ về $A$, cả hai đều là đơn ánh, và giả sử $g$ làm cho mỗi từ dài ra. Chứng minh trong Lean rằng có một song ánh $h$ sao cho $x \in A$ khi và chỉ khi $h(x) \in B$, và $|h(x)| \leq \max(|f(x)|, |x|)$. Dùng `Function.Embedding.schroeder_bernstein_of_rel`. Điều này không cho phần nào của @thm:npcr-berman-hartmanis?

```lean
import Mathlib.SetTheory.Cardinal.SchroederBernstein

open Function in
theorem same_set {A B : Set (List Bool)} {f g : List Bool → List Bool}
    (hf : Injective f) (hg : Injective g)
    (hA : ∀ x, x ∈ A ↔ f x ∈ B) (hB : ∀ y, y ∈ B ↔ g y ∈ A)
    (hlen : ∀ y, y.length < (g y).length) :
    ∃ h : List Bool → List Bool, Bijective h ∧ (∀ x, x ∈ A ↔ h x ∈ B) ∧
      ∀ x, (h x).length ≤ max (f x).length x.length := by
  sorry
```
:::
