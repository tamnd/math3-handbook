---
title: "Bài tập"
source: content/G9-differential-topology/09-h-cobordism-theorem/exercises.md
source_hash: "27c5e0e1"
translator: agent
reviewed_by: ""
---

::: exercise exr:hcob-count {level=1}
Cho $W$ là một h-cobordism với $c_\lambda$ quai chỉ số $\lambda$ tương đối với $V$.

1. Hãy chứng tỏ rằng $\sum_\lambda (-1)^\lambda c_\lambda = 0$.
2. Cho $\dim W = 6$, và giả sử mọi chỉ số nằm giữa $2$ và $4$. Hạng của $D_3$ và của $D_4$ bằng bao nhiêu?
3. Giả sử mọi quai có chỉ số $3$ hoặc $4$. Bạn biết gì về $c_3$, $c_4$ và $D_4$?
:::

::: exercise exr:hcob-one-five {level=1}
Hai $\lambda$-quai và hai $(\lambda+1)$-quai có ma trận $D_{\lambda+1} = \begin{pmatrix} 1 & 5 \\ 0 & 1 \end{pmatrix}$.

1. Các phép trượt nào đưa nó về ma trận đơn vị?
2. Hãy viết ra $P$ và $P^{-1}$ như trong @eq:hcob-basis.
3. Giả sử còn có một quai chỉ số $\lambda + 2$. Cột của nó trong $D_{\lambda+2}$ là gì?
:::

::: exercise exr:hcob-dimensions {level=1}
1. Cho $P$ là một đa tạp có số chiều $6$ chứa hai mặt cầu nhúng có số chiều $r \leq s$ với $r + s = 6$. Với những $r$ và $s$ nào thì bạn có thể dùng @thm:hcob-whitney-trick, và với điều kiện nào về các nhóm cơ bản?
2. Cho $\dim W = 6$ và $\lambda = 2$. Mức $N_2$, các mặt cầu dán của các 3-quai và các mặt cầu đai của các 2-quai có số chiều bao nhiêu?
3. Giả thiết nào của thủ thuật không được thỏa mãn khi $\dim W = 6$ và $\lambda = 3$?
:::

::: exercise exr:hcob-cylinder-pair {level=1}
Lấy hình vành khăn $S^1 \times [0, 1]$ với $V = S^1 \times 0$. Hãy vẽ một phân tích có một cặp khử lẫn nhau với các chỉ số $0$ và $1$, và một phân tích có một cặp với các chỉ số $1$ và $2$. Hãy đánh dấu mặt cầu dán, mặt cầu đai và điểm chung của chúng trong cả hai hình vẽ, và viết ra các ma trận.
:::

::: exercise exr:hcob-three-slides {level=2}
1. Hãy đưa $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ về ma trận đơn vị bằng ba phép trượt, mỗi phép với một trong các dấu $\pm 1$.
2. Hãy chứng tỏ rằng không có danh sách các phép trượt nào đưa $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ về ma trận đơn vị. Hãy làm điều đó bằng các phép trượt và một lần đổi định hướng.
3. Các phép trượt của phần 1 làm gì với cơ sở $e_1$, $e_2$ của $C_{\lambda+1}$?
:::

::: exercise exr:hcob-other-side {level=2}
Cho $W$ là một đa tạp compact có định hướng với $\partial W = V \sqcup V'$ và $H_*(W, V) = 0$.

1. Dùng @thm:hndl-duality, hãy chứng tỏ rằng $H_*(W, V') = 0$.
2. Hãy chứng minh lại điều đó bằng các ma trận của một phân tích quai và của phân tích đối ngẫu của nó.
3. Hãy hoàn thành chứng minh sự tương đương của các điều kiện 2 và 3 trong @prop:hcob-homology-form.
:::

::: exercise exr:hcob-contractible {level=2}
Cho $M$ là một $n$-đa tạp compact có định hướng, $n \geq 2$, có đồng điều của một điểm.

1. Hãy chứng tỏ rằng $\partial M$ khác rỗng.
2. Hãy chứng tỏ rằng $\partial M$ có đồng điều của $S^{n-1}$.
3. Cho $n = 3$. Hãy chứng tỏ rằng mỗi thành phần của $\partial M$ là một mặt cầu, và chỉ có một thành phần.
:::

::: exercise exr:hcob-minus-disc {level=2}
Cho $\Sigma$ là một mặt cầu đồng luân có số chiều $n \geq 3$, và cho $f \colon D^n \to \Sigma$ là một phép nhúng trơn. Hãy chứng tỏ rằng $M = \Sigma \setminus f(\operatorname{int} D^n)$ đơn liên và có đồng điều của một điểm.
:::

::: exercise exr:hcob-linear-gluing {level=2}
Dán hai đĩa dọc theo biên của chúng bằng một vi phôi $\varphi$ của $S^{n-1}$.

1. Cho $\varphi$ là hạn chế của một ánh xạ trực giao. Hãy chứng tỏ rằng $D^n \cup_\varphi D^n$ vi phôi với $S^n$.
2. Hãy chứng tỏ rằng kết luận đó vẫn đúng nếu $\varphi$ là hạn chế của một vi phôi của $D^n$.
3. Cho $\varphi$ và $\psi$ là các vi phôi của $S^{n-1}$, và giả sử $\psi$ đẳng luân với ánh xạ đồng nhất. Hãy chứng tỏ rằng $D^n \cup_{\varphi\psi} D^n \cong D^n \cup_\varphi D^n$.
:::

::: exercise exr:hcob-four-handles {level=3}
Cho $M$ là một 6-đa tạp đóng đơn liên có các nhóm đồng điều của $S^3 \times S^3$. Hãy chứng tỏ rằng $M$ có một phân tích quai với bốn quai, có các chỉ số $0$, $3$, $3$ và $6$.

*Gợi ý.* Hãy lấy hai đĩa ra. Với mỗi chỉ số cần bỏ đi, chứng minh của định lý h-cobordism chỉ dùng một nhóm đồng điều.
:::

::: exercise exr:hcob-slice-exterior {level=3}
Cho $\Delta \subset D^{n+3}$ là một đĩa trơn có số chiều $n + 1$, $n \geq 1$, gặp $S^{n+2} = \partial D^{n+3}$ một cách hoành và đúng tại biên $K \cong S^n$ của nó. Gọi $X$ là phần bù của một ống mở mảnh quanh $\Delta$ trong $D^{n+3}$, và $Y = X \cap S^{n+2}$ là phần bù của ống quanh $K$.

1. Hãy chứng tỏ rằng $X$ có đồng điều của một đường tròn. Đường tròn nào sinh ra $H_1(X)$?
2. Hãy chứng tỏ rằng $Y$ cũng có đồng điều của một đường tròn, và $H_*(X, Y) = 0$.

*Gợi ý.* Hãy tính $H_*(D^{n+3}, X)$ bằng phép cắt bỏ. Phân thớ pháp của một đĩa là tầm thường.
:::

::: exercise exr:hcob-surface-curves {level=3}
Cho $F$ là một mặt đóng có định hướng có giống $2$ và $M \subset F$ là một đường tròn cắt nó thành hai phần $F_1$ và $F_2$ có giống $1$. Hãy tìm một đường tròn $N \subset F$ gặp $M$ một cách hoành tại hai điểm có dấu ngược nhau, sao cho không có phép đẳng luân nào của $F$ di chuyển $M$ ra khỏi $N$. Ngoài các số chiều, giả thiết nào của thủ thuật Whitney còn thiếu?

*Gợi ý.* Hãy xét lớp của $N$ trong $H_1(F) = H_1(F_1) \oplus H_1(F_2)$.
:::

::: exercise exr:hcob-schoenflies {level=3}
Cho $S \subset S^n$ là một đa tạp con trơn vi phôi với $S^{n-1}$, và cho $n \geq 6$. Hãy chứng tỏ rằng $S$ cắt $S^n$ thành hai phần, và bao đóng của mỗi phần vi phôi với $D^n$.

*Gợi ý.* Hãy dùng định lý van Kampen và dãy Mayer-Vietoris cho hai phần, rồi dùng @thm:hcob-disc.
:::

::: exercise exr:hcob-no-one-handles {level=3}
Cho $M$ là một đa tạp đóng đơn liên có số chiều $n \geq 5$.

1. Hãy chứng tỏ rằng $M$ có một phân tích quai với một 0-quai, một $n$-quai và mọi chỉ số khác nằm giữa $2$ và $n - 2$.
2. Cho $n = 5$. Hãy chứng tỏ rằng số các 2-quai và số các 3-quai trong phân tích này bằng nhau, và $H_2(M)$ là đối hạt nhân của một ma trận vuông.
3. Ngược lại, hãy chứng tỏ rằng một đa tạp đóng có một phân tích như trong phần 1 là đơn liên.

*Gợi ý.* Hãy lấy hai đĩa ra và dùng @prop:hcob-index-0-1.
:::

::: exercise exr:hcob-with-boundary {level=4 source=kosinski1993}
Hai đầu của một h-cobordism có thể có biên. Cho $W$ là một đa tạp compact có góc với biên $V \cup Q \cup V'$. Ở đây $Q \cong \partial V \times [0, 1]$ gặp $V$ tại $\partial V \times 0$ và gặp $V'$ tại $\partial V' = \partial V \times 1$. Giả sử $W$, $V$ và $V'$ đơn liên, $H_*(W, V) = 0$ và $\dim W \geq 6$. Hãy chứng tỏ rằng vi phôi $Q \cong \partial V \times [0, 1]$ mở rộng được thành một vi phôi $W \cong V \times [0, 1]$. Hãy đi qua chứng minh của chương này và nói điều gì thay đổi. Biên $\partial V$ có cần phải liên thông không?
:::

::: exercise exr:hcob-mazur {level=4 source=mazur1961}
Cho $K$ là một đường tròn trong $S^1 \times S^2 = \partial(S^1 \times D^3)$ đồng luân với $S^1 \times \mathrm{pt}$. Gắn một 2-quai vào $S^1 \times D^3$ dọc theo $K$ với một khung pháp nào đó, và gọi kết quả là $M$.

1. Hãy chứng tỏ rằng $M$ co rút được và $\partial M$ có đồng điều của $S^3$.
2. Hãy chứng tỏ rằng $M \cong D^4$ nếu $K = S^1 \times \mathrm{pt}$, với mỗi khung pháp.
3. Mazur tìm được một đường tròn $K$ sao cho $\pi_1(\partial M)$ không tầm thường. Hãy đọc phép dựng của ông, và vẽ $K$. Hãy kết luận rằng $M$ không đồng phôi với $D^4$.
4. Hãy chứng tỏ rằng $M \times [0, 1] \cong D^5$ với mỗi $K$.
:::

::: exercise exr:hcob-random-matrices {level=2 compute=true}
Lấy 500 ma trận ngẫu nhiên có định thức $1$ và có các cỡ từ $2$ đến $8$. Hãy tạo mỗi ma trận cỡ $c$ như một tích của $6c$ ma trận sơ cấp ngẫu nhiên $I \pm E_{ij}$. Hãy đưa chúng về ma trận đơn vị bằng @alg:hcob-reduce, và kiểm tra các danh sách bằng @alg:hcob-check. Số dòng phụ thuộc vào cỡ như thế nào? Trong quá trình đó, các phần tử lớn đến mức nào?
:::

::: exercise exr:hcob-lean-matrices {level=2 lean=true}
Hãy chứng minh trong Lean rằng hai ma trận sơ cấp $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ sinh ra nhóm các ma trận nguyên $2 \times 2$ có định thức $1$. Vậy với cỡ $2$, các phép trượt là đủ. Mathlib biết rằng các ma trận `S` và `T` sinh ra nhóm này.

```lean
import Mathlib.LinearAlgebra.Matrix.FixedDetMatrices

open Matrix ModularGroup Subgroup
open scoped MatrixGroups

def upper (m : ℤ) : SL(2, ℤ) := ⟨!![1, m; 0, 1], by simp [Matrix.det_fin_two]⟩

def lower (m : ℤ) : SL(2, ℤ) := ⟨!![1, 0; m, 1], by simp [Matrix.det_fin_two]⟩

theorem S_eq : S = upper (-1) * lower 1 * upper (-1) := by
  sorry

theorem slides_generate :
    closure {upper 1, lower 1} = (⊤ : Subgroup SL(2, ℤ)) := by
  sorry
```
:::

## Cùng trao đổi

- Định lý h-cobordism nói rằng đa tạp là một hình trụ. Nó không nói những phép trượt nào cho thấy điều đó. Một máy tính có thể làm những bước nào của chứng minh, và những bước nào cần nhiều hơn các ma trận?
- Trong số chiều $3$, giả thuyết Poincaré là trường hợp khó, còn trong các số chiều cao, nó đã được giải sớm hơn bốn mươi năm. Hãy giải thích cho một người bạn tại sao nhiều chiều hơn có thể làm cho một bài toán dễ hơn.
- “Đồng điều quyết định mọi thứ với các đa tạp đơn liên.” Hãy tìm phát biểu chính xác là đúng, và một phản ví dụ cho câu này khi hiểu đúng theo câu chữ.

*Dự án.* Hãy đọc các Mục từ 5 đến 9 trong các bài giảng của Milnor [@milnor1965b]. Hãy lập một bảng các bước của ông bên cạnh các bước của chương này. Ông dùng một trường kiểu gradient ở đâu, và ta dùng một ánh xạ dán ở đâu?
