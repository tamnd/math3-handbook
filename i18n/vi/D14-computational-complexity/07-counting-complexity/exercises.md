---
title: "Bài tập"
source: content/D14-computational-complexity/07-counting-complexity/exercises.md
source_hash: "c40c67ad"
translator: agent
reviewed_by: ""
---

::: exercise exr:shrp-three-rows {level=1}
Tính vĩnh thức và định thức của
$$ \begin{pmatrix} 1 & 2 & 0 \\ 3 & 1 & 1 \\ 0 & 2 & 1 \end{pmatrix} . $$
Vẽ đồ thị có hướng ứng với ma trận này và liệt kê các phủ chu trình của đồ thị cùng với trọng số của chúng.
:::

::: exercise exr:shrp-board {level=1}
Gọi $a_n$ là số tất cả các cách đặt các quân domino lên một bàn cờ $2 \times n$ sao cho không có hai quân nào chồng lên nhau. Có thể có ô để trống. Gọi $b_n$ là số tương ứng cho bàn cờ có thêm một ô ở hàng trên, nên $a_0 = b_0 = 1$. Chỉ ra rằng $b_n = a_n + b_{n-1}$ với $n \geq 1$ và $a_n = 2 a_{n-1} + a_{n-2} + 2 b_{n-2}$ với $n \geq 2$. Tính $a_4$.
:::

::: exercise exr:shrp-sums {level=1}
Cho $f, g \in \mathrm{\#P}$. Chỉ ra rằng $f + g$ và $f \cdot g$ thuộc $\mathrm{\#P}$.
:::

::: exercise exr:shrp-fp {level=1}
Một máy Turing tính được hàm $f \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$ trong thời gian đa thức, với các giá trị viết trong hệ nhị phân. Chỉ ra rằng $f \in \mathrm{\#P}$.
:::

::: exercise exr:shrp-pp-oracle {level=2}
Chỉ ra rằng $\mathrm{P}^{\mathrm{PP}} = \mathrm{P}^{\mathrm{\#P}}$, trong đó $\mathrm{P}^{\mathrm{PP}}$ là hợp của các lớp $\mathrm{P}^A$ với $A \in \mathrm{PP}$. Gợi ý: với $g \in \mathrm{\#P}$, tập tất cả các $\langle z, k \rangle$ có $g(z) > k$ thuộc $\mathrm{PP}$.
:::

::: exercise exr:shrp-mod-two {level=2}
(a) Chỉ ra rằng $\operatorname{perm} M \equiv \det M \pmod 2$ với mỗi ma trận nguyên, và một máy tìm được số dư này trong thời gian đa thức. (b) Suy ra rằng ta quyết định được trong thời gian đa thức xem số cặp ghép hoàn hảo của một đồ thị hai phía có lẻ hay không.
:::

::: exercise exr:shrp-clause-table {level=2}
Hoàn thành chứng minh của @lem:shrp-clause: với mỗi tập $F$ gồm không quá hai cung ngoài, tìm phủ chu trình tương ứng, và chỉ ra rằng đó là phủ duy nhất.
:::

::: exercise exr:shrp-ryser {level=2}
Chứng minh công thức Ryser @eq:shrp-ryser. Gợi ý: khai triển tích thành một tổng theo tất cả các hàm từ tập các hàng vào tập các cột.
:::

::: exercise exr:shrp-parity-oracle {level=2}
Cho $A \in \mathrm{\oplus P}$. Một tập $D$ thuộc $\mathrm{\oplus P}^A$ nếu có một đa thức $q$ và một tập $B \in \mathrm{P}^A$ sao cho $x \in D$ khi và chỉ khi số các $y \in \{0,1\}^{q(|x|)}$ có $\langle x, y \rangle \in B$ là số lẻ. Chỉ ra rằng $\mathrm{\oplus P}^A \subseteq \mathrm{\oplus P}$. Gợi ý: đoán các câu trả lời của lời sấm.
:::

::: exercise exr:shrp-two-sat {level=2}
Dùng @exr:shrp-independent-sets để chỉ ra rằng số phép gán thỏa mãn của một công thức có hai literal trong mỗi mệnh đề tuyển là #P-đầy đủ, ngay cả khi mọi literal đều là phủ định của các biến.
:::

::: exercise exr:shrp-naive {level=2}
Cho $\varphi = (x_1 \wedge \dots \wedge x_{40}) \vee (x_{41} \wedge \dots \wedge x_{80})$. (a) Tính số $s$ các phép gán thỏa mãn $\varphi$. (b) Ta lấy một triệu phép gán có phân phối đều của $80$ biến. Tìm một cận trên cho xác suất để có một phép gán trong số đó thỏa mãn $\varphi$. (c) Với sai số $10$ phần trăm, @thm:shrp-karp-luby cần bao nhiêu mẫu?
:::

::: exercise exr:shrp-boxes {level=2}
Một *hộp* là tích của $d$ đoạn $[a_j, b_j]$ với các số nguyên $a_j < b_j$. Mô tả một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho thể tích của hợp của $m$ hộp, trong đó các số được cho trong hệ nhị phân. Vì sao không thể dùng một điểm ngẫu nhiên của một hộp lớn bao quanh tất cả các hộp đó?
:::

::: exercise exr:shrp-sampling {level=2}
Một máy có lời sấm cho $\mathrm{\#SAT}$ và có các đồng xu cân đối nhận một công thức thỏa được $\varphi$ và $1^k$. Chỉ ra rằng trong thời gian đa thức, máy có thể đưa ra một phép gán thỏa mãn ngẫu nhiên có phân phối đều hoặc trả lời “không có kết quả”, và xác suất của câu trả lời này không vượt quá $2^{-k}$.
:::

::: exercise exr:shrp-independent-sets {level=3}
Chỉ ra rằng số tất cả các tập độc lập của một đồ thị là #P-đầy đủ.

1. Cho $\Gamma$ là một đồ thị hai phía có $n$ đỉnh ở mỗi phía. Nối mỗi đỉnh của phía thứ nhất với $k$ đỉnh mới có bậc $1$. Biểu diễn số tất cả các cặp ghép của đồ thị mới theo các số $m_i$, trong đó $m_i$ là số cặp ghép của $\Gamma$ có $i$ cạnh.
2. Dùng nhiều giá trị của $k$ để tìm $m_n$.
3. Chuyển từ các cặp ghép sang các tập độc lập.
:::

::: exercise exr:shrp-mod-four {level=3}
Chỉ ra rằng một máy tìm được vĩnh thức của một ma trận nguyên theo môđun $4$ trong thời gian đa thức. Gợi ý: vĩnh thức thay đổi thế nào nếu ta cộng một bội của một hàng vào một hàng khác?
:::

::: exercise exr:shrp-average {level=3}
Chứng minh @cor:shrp-average. Dùng @lem:spcx-primes cho số lượng các số nguyên tố.
:::

::: exercise exr:shrp-third-level {level=3}
Cho $T \subseteq \{0, 1\}^M$ là một tập với $M \geq 1$ và $|T| \geq 1$. Với một danh sách $h$ gồm $k$ phương trình $a \cdot y = b$, gọi $h(y)$ là từ gồm $k$ bit $a \cdot y + b$. Gọi $I(k)$ là mệnh đề sau: có $M$ danh sách, mỗi danh sách gồm $k$ phương trình, sao cho với mỗi $y \in T$, có một danh sách $h$ trong số đó thỏa mãn $h(z) \neq h(y)$ với mọi $z \in T$ có $z \neq y$.

1. Chỉ ra rằng: nếu $|T| \leq 2^{k-1}$, thì $I(k)$ đúng. Nếu $I(k)$ đúng, thì $|T| \leq M \cdot 2^k$.
2. Cho $f \in \mathrm{\#P}$, và cho $p \geq 1$ là một đa thức. Chỉ ra rằng một máy tất định chạy trong thời gian đa thức với một lời sấm trong $\Sigma_2^p$ tính được, với mỗi $x$, một số $F$ thỏa mãn @eq:shrp-stockmeyer.
:::

::: exercise exr:shrp-lipton-half {level=4}
Cho $0 < \varepsilon \leq \frac12$ và $N \geq \frac{2n+1}{\varepsilon} + \frac{3}{\varepsilon^2}$, và cho $p > N$ là một số nguyên tố. Cho $\beta$ trùng với vĩnh thức trên ít nhất một tỉ lệ $\frac12 + \varepsilon$ của tất cả các ma trận $n \times n$ trên $\mathbb{F}_p$. Chỉ ra rằng một máy xác suất có $\beta$ làm lời sấm, trong thời gian đa thức theo $N$ và $\log p$, tìm được vĩnh thức của mỗi ma trận $A$ với xác suất ít nhất là $\frac23$. Máy được phép lấy các phần tử có phân phối đều của $\mathbb{F}_p$. Gợi ý: lấy các điểm $A + tR + t^2 Q$ và dùng @thm:bwd-welch.
:::

::: exercise exr:shrp-compute {level=2 compute=true}
(a) Các phần tử của một ma trận $n \times n$ là các đồng xu cân đối độc lập. Kỳ vọng của vĩnh thức của ma trận này là bao nhiêu? (b) Với $1 \leq i, j \leq 18$, đặt $m_{ij} = 1$ nếu số dư của $i j$ theo môđun $19$ không vượt quá $9$, và $m_{ij} = 0$ trong trường hợp còn lại. Tính vĩnh thức bằng hàm `Permanent` của gói `examples/D14/counting` và so sánh với kỳ vọng. (c) Định thức của ma trận này là bao nhiêu?
:::

::: exercise exr:shrp-lean-ryser {level=3 lean=true}
Chứng minh công thức Ryser trong Lean. Ở đây `#Sᶜ` là $n - |S|$.

```lean
import Mathlib.LinearAlgebra.Matrix.Permanent
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.Enumerative.InclusionExclusion
import Mathlib.Data.Fintype.Perm

open Finset Equiv

theorem ryser {n : ℕ} {R : Type*} [CommRing R] (M : Matrix (Fin n) (Fin n) R) :
    M.permanent = ∑ S : Finset (Fin n), (-1) ^ #Sᶜ * ∏ i, ∑ j ∈ S, M i j := by
  sorry
```
:::
