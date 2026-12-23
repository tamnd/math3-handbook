---
title: Bài tập
source: content/F5-computability/07-reductions/exercises.md
source_hash: "1e6b9e4e"
translator: agent
reviewed_by: ""
---

::: exercise exr:rice-index-sets {level=1}
Những tập nào sau đây là tập chỉ số: $\{ e : \varphi_e(3) = 5 \}$, $\{ e : P_e \text{ has } 10 \text{ instructions} \}$, $\{ e : W_e \text{ is finite} \}$? Những tập nào trong số đó quyết định được?
:::

::: exercise exr:rice-pcp-small {level=1}
Tìm một lời giải của $\frac{1}{111}, \frac{10111}{10}, \frac{10}{0}$. Chứng minh rằng $\frac{ab}{aba}, \frac{ba}{b}$ không có lời giải.
:::

::: exercise exr:rice-decidable-reduces {level=1}
Cho $A$ quyết định được và $\emptyset \ne B \ne \mathbb{N}$. Chứng minh rằng $A \le_m B$. Suy ra $A \le_m K$.
:::

::: exercise exr:rice-one-matrix {level=2}
Chứng minh rằng tính khả tử của một ma trận $3 \times 3$ đơn lẻ $A$ quyết định được: $A^k = 0$ với một $k$ nào đó khi và chỉ khi $A^3 = 0$.
:::

::: exercise exr:rice-constant {level=2}
Chứng minh hai lần rằng $\{ e : \varphi_e \text{ is total and constant} \}$ không quyết định được: một lần với hàm $g$ của @sec:rice-programs, và một lần với @thm:rice-rice.
:::

::: exercise exr:rice-pcp-bound {level=2}
Chứng minh rằng không có hàm toàn phần tính được $b$ nào có tính chất sau: mọi thể hiện của bài toán tương ứng Post có lời giải, được viết bằng $n$ chữ cái, đều có một lời giải gồm nhiều nhất $b(n)$ quân domino.
:::

::: exercise exr:rice-semi-thue {level=2}
Không dùng lập luận của Post, chứng minh rằng câu hỏi “$x \Rightarrow^* y$?” cho một hệ nửa Thue không quyết định được.
:::

::: exercise exr:rice-satisfiable {level=2}
Chứng minh rằng không có chương trình nào quyết định được một câu bậc nhất có mô hình hay không, và không có chương trình nào liệt kê được các câu có mô hình. Dùng @thm:rice-church và @prop:henk-listable.
:::

::: exercise exr:rice-k-complete {level=3}
Cho $A = W_a$ với một $a$ nào đó. Chứng minh rằng $A \le_1 K$. Dùng định lý s-m-n như trong @prop:rice-k-k0.
:::

::: exercise exr:rice-rice1953 {level=4 source=rice1953}
Rice phát biểu định lý của ông cho các lớp $\mathcal{C}$ gồm các tập: tập $\{ e : W_e \in \mathcal{C} \}$ quyết định được chỉ khi nó là $\emptyset$ hoặc $\mathbb{N}$. Hãy suy ra điều này từ @thm:rice-rice. Sau đó cho một lớp $\mathcal{C}$ mà với nó chứng minh cho $K \le_1 \mathbb{N} \setminus \{ e : W_e \in \mathcal{C} \}$.
:::

::: exercise exr:rice-post1946 {level=4 source=post1946}
Post chứng minh định lý của ông cho các quân domino trên hai chữ cái. Hãy suy ra điều này từ @thm:rice-pcp: mã hóa các chữ cái $c_1, \dots, c_m$ thành các từ $0 1^i$ và chứng minh rằng thể hiện đã mã hóa có lời giải đúng khi thể hiện cũ có lời giải.
:::

::: exercise exr:rice-compute {level=2 compute=true}
Dùng gói `examples/F5/reduce`.

1. Chạy `Search` trên thể hiện của @fig:rice-pcp, và trên ba quân domino đầu của nó với cận $30$.
2. Dựng `FromTM` cho hải ly bận rộn hai trạng thái trên băng trống. Kiểm tra rằng nó có $18$ quân domino và `Search` với quân domino đầu được cố định tìm ra một lời giải gồm $35$ quân domino. Cắt từ của lời giải tại các chữ cái $\#$ và so sánh các khối với vết của lần chạy.
3. Áp dụng `ToPCP` và tìm lại. Lời giải có bao nhiêu quân domino và bao nhiêu chữ cái?
4. Chạy `Derive` trên `ThueFromTM` từ $[A]$ và đếm số bước.
:::

::: exercise exr:rice-lean {level=2 lean=true}
Chứng minh trong Lean rằng tính chất “mã trả về $0$ trên đầu vào $0$” không tính được: `¬ComputablePred fun c : Nat.Partrec.Code => (0 : ℕ) ∈ c.eval 0`. Dùng `ComputablePred.rice₂` với các mã `Code.zero` và `Code.succ`.
:::

::: lean exr:rice-lean
:::
