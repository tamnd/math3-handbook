---
title: Lời giải
source: content/F5-computability/07-reductions/solutions.md
source_hash: "f80d0c48"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rice-reductions
1. Có: $f(x) = 0$ với $x$ chẵn và $f(x) = 1$ với $x$ lẻ. Không: $0 \in \{ 0 \}$ sẽ đòi hỏi $f(0) \in \emptyset$.
2. Không. Tập các số chẵn là vô hạn và quy dẫn về $\{ 0 \}$.
3. Nó là đơn ánh, vì $\pi$ là một song ánh từ $\mathbb{N}^2$ lên $\mathbb{N}$.
:::

::: answer chk:rice-programs
1. Chính $e \mapsto g(e)$: $\varphi_{g(e)}(7) = 0$ đúng khi $e \in K$.
2. Có. Giải mã $e$ và đếm các lệnh.
3. Có. $W_{g(e)} = W_0 = \mathbb{N}$ nếu $e \in K$, và $W_{g(e)} = \emptyset \ne W_0$ nếu không.
:::

::: answer chk:rice-theorem
1. Tập thứ nhất là một tập chỉ số không tầm thường, nên nó không quyết định được. Tập thứ hai quyết định được: chạy $P_e$ trên $3$ trong $3$ bước.
2. Hằng $0$, hàm của $P_0$.
3. $W_u = \emptyset$ là hữu hạn, nên $u \in A$, và trường hợp thứ hai được áp dụng: $K \le_1 \mathbb{N} \setminus A$.
:::

::: answer chk:rice-pcp
1. $1, 2$ là một lời giải của mỗi thể hiện: $ab \cdot b = a \cdot bb$ và $a \cdot bb = ab \cdot b$.
2. $\frac{\# A 1}{\# B \sqcup 1}$, rồi $\frac{1}{1}$, rồi $\frac{\#}{\#}$.
3. Một ký hiệu trống ở đầu bên phải của một cấu hình không làm thay đổi gì trong lần chạy: dù sao đầu đọc cũng đọc một ký hiệu trống ở đó.
:::

::: answer chk:rice-word
1. Có: cả hai đều rút gọn về từ rỗng. Các lớp lập thành nhóm $\mathbb{Z}$, với $a$ ứng với $1$ và $b$ ứng với $-1$.
2. Hàng $B, 1 \mapsto 1, \mathrm{R}, H$, được dùng như quy tắc $B 1 \to 1 H$.
3. Có, đúng một cách: mọi viên gạch đều có $b = c = 0$, và mọi hàng đều đọc là $0000$.
:::

::: answer chk:rice-church
1. Nếu không có nó, các số hạng số có thể có cùng một giá trị. Trong cấu trúc có một phần tử $0$ và $S(0) = 0$, $S$ là đơn ánh.
2. $\forall t \, \forall x \, \bigl( \mathsf{Q}_A(t, x) \wedge \mathsf{C}_{\sqcup}(t, x) \to \mathsf{Q}_B(S(t), S(x)) \wedge \mathsf{C}_1(S(t), x) \wedge F(t, x) \bigr)$.
3. Không phải lúc nào cũng vậy. Với hải ly bận rộn trên băng trống, lấy $\mathbb{N}$ với $\mathsf{Q}_A$ chỉ đúng tại $(0, 0)$, $\mathsf{Q}_B$ chỉ đúng tại $(1, 1)$, mọi $\mathsf{Q}_q$ khác đều rỗng, và các $\mathsf{C}_a$ chỉ đúng ở những chỗ mà $\iota$ và $\mathsf{C}_1(1, 0)$ đòi hỏi. Khi đó $\alpha$, $\iota$ và $\rho$ không có $F$ đều đúng, còn $\eta$ sai. Có: cấu trúc dự kiến của một lần chạy không dừng vẫn thỏa mãn phần còn lại và không thỏa mãn $\eta$.
:::

::: answer chk:rice-mathematics
1. Không: $\det A = -1$, nên $A^k \ne 0$. Không: vì $B^4 = -B$, các lũy thừa của $B$ là $\pm B$, $\pm B^2$ và $\pm B^3$, không cái nào bằng $0$.
2. Một bộ quyết định cho $K$ phải là một chương trình duy nhất cho mọi $e$. Biết rằng với mỗi $e$, một trong hai chương trình là đúng, không cho ta một chương trình duy nhất nào.
3. Có. Một câu hỏi đơn lẻ là quyết định được: $x = 1, y = 0$ là một nghiệm, nên chương trình “trả lời có” quyết định nó.
:::

## Bài tập

::: solution exr:rice-index-sets
Tập thứ nhất và tập thứ ba là các tập chỉ số, vì chúng chỉ phụ thuộc vào $\varphi_e$. Cả hai đều không tầm thường, nên theo @thm:rice-rice không tập nào quyết định được. Tập thứ hai không phải là một tập chỉ số, theo bổ đề độn, và nó quyết định được.
:::

::: solution exr:rice-pcp-small
Lời giải là $2, 1, 1, 3$: cả hai từ đều là $101111110$. Với thể hiện thứ hai, một lời giải bắt đầu bằng $\frac{ab}{aba}$ để từ dưới đi trước một đoạn $a$. Khi đó quân domino tiếp theo so sánh $ab$ với $aaba$, hoặc $ba$ với $ab$, và cả hai đều thất bại. Một lời giải bắt đầu bằng $\frac{ba}{b}$ để từ trên đi trước một đoạn $a$. Khi đó quân domino tiếp theo so sánh $aab$ với $aba$, hoặc $aba$ với $b$, và cả hai đều thất bại.
:::

::: solution exr:rice-decidable-reduces
Lấy $b_1 \in B$ và $b_0 \notin B$. Đặt $f(x) = b_1$ nếu $x \in A$ và $f(x) = b_0$ nếu không. Nó là toàn phần và tính được vì $A$ quyết định được. $K$ không phải là $\emptyset$ cũng không phải là $\mathbb{N}$: $0 \in K$ và $22 \notin K$.
:::

::: solution exr:rice-one-matrix
Nếu $A^k = 0$, mọi trị riêng $\lambda$ của $A$ trên $\mathbb{C}$ đều có $\lambda^k = 0$, nên đa thức đặc trưng là $t^3$. Theo định lý Cayley-Hamilton, $A^3 = 0$. Vậy việc tính $A^3$ quyết định được câu hỏi.
:::

::: solution exr:rice-constant
Với $g$: $\varphi_{g(e)}$ là hằng $0$ nếu $e \in K$ và không xác định ở đâu cả nếu không, nên $g$ quy dẫn $K$ về tập đó. Với Rice: tập đó là một tập chỉ số, nó chứa $0$ và không chứa $22$, nên nó không quyết định được.
:::

::: solution exr:rice-pcp-bound
Nếu có $b$, một chương trình sẽ quyết định được bài toán: thử mọi dãy gồm nhiều nhất $b(n)$ quân domino, hữu hạn dãy, và trả lời có nếu một dãy là lời giải. Điều này mâu thuẫn với @thm:rice-pcp.
:::

::: solution exr:rice-semi-thue
Dùng $T_{M_K}$ từ chứng minh của @thm:rice-word-semigroups. Vì $T_{M_K}$ tất định trên các từ có một trạng thái, phép suy dẫn đi tới từ $[q_0 1^e]$ đi theo lần chạy, nên $[q_0 1^e] \Rightarrow^* [h]$ đúng khi $e \in K$.
:::

::: solution exr:rice-satisfiable
$\sigma$ có một mô hình đúng khi $\neg \sigma$ không hằng đúng. Một bộ quyết định cho việc có mô hình sẽ quyết định được tính hằng đúng, trái với @thm:rice-church. Nếu một chương trình liệt kê các câu có mô hình, nó sẽ liệt kê các câu $\sigma$ không hằng đúng, là những câu có $\neg \sigma$ nằm trong danh sách. Chạy nó song song với chương trình của @prop:henk-listable: mỗi $\sigma$ xuất hiện trong một danh sách, và điều này quyết định được tính hằng đúng.
:::

::: solution exr:rice-k-complete
Cho $P_c$, trên $(x, y)$, chạy $\Phi(a, x)$ và xuất ra $0$. Đặt $f(x) = s^1_1(c, x)$. Khi đó $P_{f(x)}$ trên bất kỳ đầu vào nào cũng dừng đúng khi $x \in W_a$, nên $f(x) \in K \iff x \in A$. $f$ là đơn ánh theo @exr:halt-smn-length.
:::

::: solution exr:rice-rice1953
$\{ e : W_e \in \mathcal{C} \}$ chỉ phụ thuộc vào $\varphi_e$, vì $W_e$ là miền xác định của nó, nên nó là một tập chỉ số. Với $\mathcal{C} = \{ \emptyset \}$, chỉ số $u = 22$ của hàm rỗng nằm trong tập $E$, và chứng minh cho $K \le_1 \mathbb{N} \setminus E$.
:::

::: solution exr:rice-post1946
Cho $\kappa$ thay mỗi $c_i$ bằng $0 1^i$. Mọi từ đã mã hóa tách theo đúng một cách thành các khối $0 1^i$, tại các chữ $0$ của nó. Vậy $\kappa(x) = \kappa(y)$ kéo theo $x = y$. Một dãy là lời giải của thể hiện đã mã hóa đúng khi $\kappa$ của từ trên bằng $\kappa$ của từ dưới, tức là đúng khi nó là lời giải của thể hiện cũ. Phép mã hóa là tính được, nên nó quy dẫn bài toán về bài toán trên hai chữ cái.
:::

::: solution exr:rice-compute
1. Lời giải $1, 2, 3, 1, 4$ với từ $abcaaabc$; không có lời giải nào với nhiều nhất $30$ quân domino trên ba quân đầu.
2. Các khối là $A \sqcup$, $1 B \sqcup$, $A 1 1$, $B \sqcup 1 1$, $A \sqcup 1 1 1$, $1 B 1 1 1$, $1 1 H 1 1$, rồi $1 1 H 1$, $1 1 H$, $1 H$ và $H$. Bảy khối đầu là lần chạy $6$ bước, với các ký hiệu trống được thêm vào.
3. $36$ quân domino và $102$ chữ: $50$ chữ, mỗi chữ kèm một dấu sao, và $\star \$$. Cuộc tìm kiếm đi qua $14\,133$ trạng thái.
4. $12$ bước, qua $13$ từ của @fig:rice-thue.
:::

::: solution exr:rice-lean
```lean
open Nat.Partrec in
theorem out_zero_not_computable :
    ¬ComputablePred fun c : Code => (0 : ℕ) ∈ c.eval 0 := by
  have h := ComputablePred.rice₂ {c : Code | (0 : ℕ) ∈ c.eval 0}
    (fun cf cg e => by simp [e])
  intro hc
  rcases h.1 hc with h0 | h1
  · have : Code.zero ∈ {c : Code | (0 : ℕ) ∈ c.eval 0} := Part.mem_some 0
    rw [h0] at this
    simp at this
  · have : Code.succ ∈ {c : Code | (0 : ℕ) ∈ c.eval 0} := by
      rw [h1]; trivial
    simp [Code.eval] at this
```

Tập các mã là một tập chỉ số, nên `rice₂` nói rằng nó rỗng hoặc là tất cả. `Code.zero` trả về $0$ và nằm trong nó, còn `Code.succ` trả về $1$ và không nằm trong nó.
:::
