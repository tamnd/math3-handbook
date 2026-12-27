---
title: "Bài tập"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/exercises.md
source_hash: "f5eabf72"
translator: agent
reviewed_by: ""
---

::: exercise exr:cw-product-cells {level=1}
Cho một đường tròn cấu trúc có $m$ đỉnh và $m$ cạnh, và một đường tròn thứ hai cấu trúc có $n$ đỉnh và $n$ cạnh. Cấu trúc tích trên $S^1 \times S^1$ có bao nhiêu ô ở mỗi số chiều? Hãy kiểm tra rằng tổng đan dấu bằng $0$. Những giá trị nào của $m$ và $n$ cho cấu trúc của @fig:cw-skeleta?
:::

::: exercise exr:cw-genus-two-word {level=1}
Hãy viết một từ của một bát giác cho mặt $M_2$, theo @prop:cw-sum-words. Hãy dùng @alg:cw-word để kiểm tra rằng cả tám đỉnh nằm trong một lớp và $\chi = -2$. Sau đó hãy viết một phép trình bày của $\pi_1(M_2)$ theo @prop:cw-presentation.
:::

::: exercise exr:cw-rp2-cells {level=1}
Cho $\mathbb{R}P^2$ cấu trúc của @prop:cw-projective. Hãy mô tả ba ô của nó như các tập đường thẳng đi qua gốc tọa độ của $\mathbb{R}^3$. Đồng nhất $\mathbb{R}P^1$ với $S^1$ bởi $[\cos \theta, \sin \theta] \mapsto e^{2 i \theta}$, và hãy viết ánh xạ dán của ô $2$ chiều dưới dạng một ánh xạ $S^1 \to S^1$. Hãy tìm $\pi_1(\mathbb{R}P^2)$ từ @prop:cw-presentation.
:::

::: exercise exr:cw-lean-closed-cell {level=1 lean=true}
Hãy chứng minh trong Lean rằng mỗi ô đóng của một phức CW là compact. Trong Mathlib, một phức CW là một tập `C` trong một không gian tôpô với một thể hiện `CWComplex C`. Kiểu `cell C n` đánh chỉ số các ô $n$ chiều của nó, và `closedCell n i` là ô đóng của ô `i`.

```lean
import Mathlib.Topology.CWComplex.Classical.Basic

open Topology RelCWComplex

example {X : Type*} [TopologicalSpace X] (C : Set X) [CWComplex C] (n : ℕ) (i : cell C n) :
    IsCompact (closedCell n i) := by
  sorry
```
:::

::: lean exr:cw-lean-closed-cell
:::

::: exercise exr:cw-sphere-word {level=2}
Lấy đa giác của từ $a a^{-1}$ là đĩa đóng $D^2$, với các đỉnh $1$ và $-1$, sao cho phép dán đồng nhất $z$ với $\bar{z}$ với $z \in S^1$. Với $(x, y) \in D^2$, đặt $\rho = \sqrt{1 - x^2}$, và đặt
$$ f(x, y) = \bigl( x, \ \rho \cos(\pi y / \rho), \ \rho \sin(\pi y / \rho) \bigr) \quad (\rho > 0) , \qquad f(\pm 1, 0) = (\pm 1, 0, 0) . $$
Hãy chứng tỏ rằng $f$ là một ánh xạ liên tục lên $S^2$ dán đúng các điểm $z$ và $\bar{z}$ của $S^1$. Hãy kết luận rằng $X_{a a^{-1}} \cong S^2$.
:::

::: exercise exr:cw-cpn-cells {level=2}
Hãy chứng tỏ rằng ánh xạ $\mathbb{C}P^1 \to S^2 \subseteq \mathbb{C} \times \mathbb{R}$ cho bởi
$$ [z_0, z_1] \mapsto \frac{\bigl( 2 z_0 \bar{z}_1, \ |z_0|^2 - |z_1|^2 \bigr)}{|z_0|^2 + |z_1|^2} $$
được định nghĩa tốt và là một phép đồng phôi. Hãy viết ánh xạ dán của ô $4$ chiều của $\mathbb{C}P^2$ trong @prop:cw-projective dưới dạng một ánh xạ $S^3 \to S^2$, và kiểm tra rằng nó là toàn ánh.
:::

::: exercise exr:cw-s-infinity {level=2}
Bài tập này cho một chứng minh thứ hai rằng $S^\infty$ co rút được.

1. Hãy dùng @thm:cw-compact-finite để chứng tỏ rằng mỗi vòng trong $S^\infty$ nằm trong một $S^n$ nào đó. Hãy suy ra rằng $S^\infty$ đơn liên.
2. Đặt $O(x) = (0, x_1, 0, x_2, 0, x_3, \ldots)$. Hãy chứng tỏ rằng $(1 - t) x + t O(x) \neq 0$ với $x \in S^\infty$ và $t \in I$, và $\cos(\pi t / 2) O(x) + \sin(\pi t / 2) e_1$ là một vectơ đơn vị.
3. Hãy dùng hai công thức này để dựng một phép co rút điểm của $S^\infty$, và kiểm tra rằng nó liên tục như trong chứng minh của @prop:cw-s-infinity.
:::

::: exercise exr:cw-name-words {level=2}
Hãy tìm $V$, $\chi$ và kiểu của các từ $a b c d a^{-1} b^{-1} c^{-1} d^{-1}$, $a b c a^{-1} c b$ và $a b a c b c$ bằng @alg:cw-word, làm bằng tay. Hãy gọi tên các mặt của chúng theo @thm:cw-classification. Sau đó hãy kiểm tra các câu trả lời bằng hàm `Classify` của `examples/G5/surfaces/surfaces.go`.
:::

::: exercise exr:cw-rpn-subcomplexes {level=2}
Hãy tìm mọi phức con của $\mathbb{R}P^n$ với cấu trúc của @prop:cw-projective. Sau đó hãy tìm mọi phức con của $S^n$ với cấu trúc có hai ô ở mỗi số chiều, và đếm chúng.
:::

::: exercise exr:cw-compute-words {level=2 compute=true}
Hãy dùng các hàm `NormalForm` và `Words` của `examples/G5/surfaces/surfaces.go`.

1. Hãy in ra các bước của `NormalForm` cho ba từ của @exr:cw-name-words và cho từ của @exr:cw-reduce-by-hand.
2. Với $n \le 4$, hãy đếm các từ có $n$ cặp mà các chữ cái xuất hiện lần đầu theo thứ tự bảng chữ cái với số mũ $+1$, xếp theo các mặt của chúng.
3. Các số đếm của mặt cầu là $1, 2, 5, 14$. Hãy chứng tỏ rằng các từ của $S^2$ trong danh sách này là các từ định hướng được trong đó không có hai cặp nào cắt nhau. Hai cặp $a$ và $b$ cắt nhau nếu từ có dạng $a \ldots b \ldots a^{-1} \ldots b^{-1}$.
:::

::: exercise exr:cw-earring {level=2}
Cho $C_n$ là đường tròn bán kính $1/n$ tâm tại điểm $(1/n, 0)$ của $\mathbb{R}^2$, và đặt $H = \bigcup_{n \ge 1} C_n$. Đây là bông tai Hawaii. Hãy chứng tỏ rằng $H \setminus \{ 0 \}$ có vô hạn thành phần. Hãy chứng tỏ rằng một phức CW hữu hạn bỏ đi một điểm chỉ có hữu hạn thành phần. Hãy suy ra từ @thm:cw-compact-finite rằng $H$ không đồng phôi với một phức CW nào.
:::

::: exercise exr:cw-hep-deformation {level=3}
Cho $A$ là một phức con của một phức CW $X$, và đặt $R = X \times \{ 0 \} \cup A \times I$. Hãy chứng minh rằng $R$ là một co rút biến dạng của $X \times I$. Trước hết hãy chứng tỏ rằng $D^n \times \{ 0 \} \cup S^{n-1} \times I$ là một co rút biến dạng của $D^n \times I$, bằng đồng luân đường thẳng tới phép co rút $r$ của @thm:htpy-disc-hep. Sau đó hãy thực hiện phép biến dạng các ô $n$ chiều trong khoảng thời gian $[2^{-n-1}, 2^{-n}]$.
:::

::: exercise exr:cw-reduce-by-hand {level=3}
Cho $w = a b a^{-1} c b^{-1} c^{-1}$. Hãy tìm các lớp đỉnh của nó. Hãy rút gọn $w$ về dạng chuẩn tắc theo các bước của chứng minh của @thm:cw-classification. Với mỗi bước biến đổi, hãy nêu tên bước và phần của @lem:cw-moves mà nó dùng.
:::

::: exercise exr:cw-step-four {level=3}
Bài tập này làm đầy đủ bước 4 của chứng minh của @thm:cw-classification. Cho $w$ là một từ có $V = 1$ trong đó mỗi cặp bị xoắn là một khối $x x$. Cho $a$ là một cặp không bị xoắn không thuộc một khối $c d c^{-1} d^{-1}$ nào, và viết $w = a P a^{-1} Q$.

1. Hãy chứng tỏ rằng mỗi khối của $w$ nằm bên trong $P$ hoặc bên trong $Q$.
2. Giả sử không có cặp nào có một cạnh trong $P$ và cạnh kia trong $Q$. Hãy chứng tỏ rằng các đỉnh từ điểm cuối của $a$ tới điểm đầu của $a^{-1}$ tạo thành một hợp các lớp không chứa điểm đầu của $a$. Hãy suy ra rằng tồn tại một cặp $b$ như ở bước 4.
3. Hãy chứng tỏ rằng bước quai giữ nguyên $V = 1$ và mọi khối, và bước 4 kết thúc sau nhiều nhất $E / 2$ bước quai.
4. Hãy áp dụng các bước 4 và 5 cho từ $x x a b c d a^{-1} b^{-1} c^{-1} d^{-1}$, và kiểm tra kết quả bằng $\chi$.
:::

::: exercise exr:cw-klein-diagonal {level=3}
Hãy cắt hình vuông $a b a b^{-1}$ của $K$ dọc theo đường chéo $c$ từ điểm đầu của $a$ thứ nhất tới điểm cuối của $b$. Hãy lật một trong hai tam giác và dán chúng dọc theo $a$, theo @lem:cw-cut-paste. Hãy chứng tỏ rằng kết quả là một từ có dạng $x x y y$. Hãy suy ra @prop:cw-klein-rp2 từ @prop:cw-sum-words.
:::

::: exercise exr:cw-handle-crosscap {level=3}
1. Hãy dùng @prop:cw-three-crosscaps và @prop:cw-sum-words để chứng tỏ rằng $M_g \# \mathbb{R}P^2 \cong N_{2g+1}$ với $g \ge 1$.
2. Hãy suy ra rằng $M_g \# N_h \cong N_{2g+h}$ với $g, h \ge 1$.
3. Hãy kiểm tra câu trả lời của phần 2 bằng $\chi$ và @thm:cw-classification.
:::

::: exercise exr:cw-dehn1907 {level=4 source=dehn1907}
Dehn và Heegaard [@dehn1907] đã rút gọn đa giác của một mặt về một dạng chuẩn tắc bằng cách cắt và dán. Một dạng chuẩn tắc giữ lại các quai của một mặt không định hướng được dùng một hoặc hai khối xoắn. Ký hiệu $H_g$ là từ $c_1 d_1 c_1^{-1} d_1^{-1} \cdots c_g d_g c_g^{-1} d_g^{-1}$.

1. Hãy chứng tỏ rằng mỗi $N_h$ đồng phôi với đúng một trong các mặt $X_{x x H_g}$ và $X_{x x y y H_g}$ với $g \ge 0$.
2. Hãy tìm $\pi_1$ của các mặt này từ các từ, và chứng tỏ rằng abel hóa có thể nhìn thấy từ quan hệ.
3. Hãy chứng tỏ rằng $X_{x x y y H_g} \cong K \# M_g$ với $g \ge 1$.
:::

::: exercise exr:cw-brahana1921 {level=4 source=brahana1921}
Brahana [@brahana1921] đã đưa ra chứng minh đầy đủ đầu tiên rằng mỗi từ của đa giác rút gọn được về một dạng chuẩn tắc. Ông bắt đầu từ một mặt được cắt thành các tam giác. Cho $W$ là một họ gồm $F$ từ có độ dài $3$ có mặt liên thông.

1. Hãy chứng tỏ rằng có thể sắp thứ tự các tam giác sao cho mỗi tam giác sau tam giác đầu tiên có một cạnh được dán với một cạnh của một tam giác đứng trước.
2. Hãy dán chúng theo thứ tự này. Hãy chứng tỏ rằng kết quả là một từ có độ dài $F + 2$.
3. Hãy chứng tỏ rằng từ này có cùng số $V$ lớp đỉnh như $W$, và kiểm tra rằng $\chi$ của nó bằng $\chi(W)$.
4. Với phép tam giác phân của @fig:cw-triangulation, từ đó dài bao nhiêu, và bạn được mặt nào?
:::
