---
title: "Bài tập"
source: content/F5-computability/10-arithmetical-hierarchy/exercises.md
source_hash: "43334e73"
translator: agent
reviewed_by: ""
---

::: exercise exr:ahier-place {level=1}
Hãy đặt mỗi tập sau ở mức thấp nhất có thể trong phân cấp.

1. Tập các số nguyên tố.
2. Tập các $e$ sao cho $W_e$ vô hạn.
3. Tập các $e$ sao cho $\varphi_e(0) = 7$.
:::

::: exercise exr:ahier-one-quantifier {level=1}
Cho $R$ quyết định được. Hãy viết $\forall x \, \forall y \, R(x, y, z)$ với một lượng từ. Hãy viết $\exists x \, \forall y \, \forall z \, \exists w \, R(x, y, z, w)$ với ít lượng từ nhất có thể, và cho biết mức của nó.
:::

::: exercise exr:ahier-sigma-two {level=1}
Mọi tập $\Sigma_1$ có phải là tập $\Sigma_2$ không? Mọi tập $\Sigma_2$ có phải là tập $\Sigma_1$ không?
:::

::: exercise exr:ahier-both {level=1}
Hãy viết một chương trình có lời sấm xuất ra $1$ khi $x \in A$ và $x + 1 \in A$, và xuất ra $0$ trong trường hợp ngược lại.
:::

::: exercise exr:ahier-rec {level=2}
Hãy chứng minh rằng $\{ e : W_e \text{ is decidable} \}$ là $\Sigma_3$, bằng cách dùng @thm:cenum-complement.
:::

::: exercise exr:ahier-eq {level=2}
Cho $\mathrm{Eq} = \{ \pi(a, b) : \varphi_a = \varphi_b \}$, như trong Chương 7. Hãy chứng minh rằng $\mathrm{Eq}$ là $\Pi_2$-đầy đủ, bằng $\mathrm{Tot} \le_m \mathrm{Eq}$.
:::

::: exercise exr:ahier-empty {level=2}
Hãy chứng minh rằng $E = \{ e : W_e = \emptyset \}$ là $\Pi_1$-đầy đủ.
:::

::: exercise exr:ahier-delta-two {level=2}
Cho $A = \{ 2x : x \in K \} \cup \{ 2x + 1 : x \notin K \}$. Hãy chứng minh rằng $A$ là $\Delta_2$ và $A$ không là c.e. cũng không là đối c.e.
:::

::: exercise exr:ahier-once {level=2}
Hãy chứng minh rằng $A$ là c.e. khi và chỉ khi có một hàm tính được toàn phần $g$ với $g(x, 0) = 0$, $\chi_A(x) = \lim_s g(x, s)$, và $g(x, s)$ đổi theo $s$ nhiều nhất một lần với mỗi $x$.
:::

::: exercise exr:ahier-pairs-jump {level=2}
Cho $A'_0 = \{ \pi(e, x) : \varphi^A_e(x) \downarrow \}$. Hãy chứng minh rằng $A' \le_1 A'_0$ và $A'_0 \le_1 A'$, như trong @prop:rice-k-k0.
:::

::: exercise exr:ahier-tot-jump {level=2}
Hãy chứng minh rằng $\mathrm{Tot} \equiv_T \emptyset''$.
:::

::: exercise exr:ahier-two-changes {level=3}
Hãy chứng minh rằng $A$ có một dự đoán $g$ như trong @exr:ahier-once nhưng đổi nhiều nhất hai lần với mỗi $x$ khi và chỉ khi $A = C \setminus D$ với các tập c.e. $C$ và $D$. Hãy chứng minh rằng một tập $A$ như vậy là $\Delta_2$.
:::

::: exercise exr:ahier-low {level=3}
Một tập $A$ gọi là thấp nếu $A' \le_T \emptyset'$. Hãy chứng minh rằng mọi tập quyết định được đều thấp, mọi tập thấp đều là $\Delta_2$, và $\emptyset'$ không thấp.
:::

::: exercise exr:ahier-limit-direct {level=3}
Hãy chứng minh ($3 \Rightarrow 2$) của @thm:ahier-limit mà không dùng định lý Post: từ một dự đoán $g$ cho $A$, hãy tính $\chi_A$ với lời sấm $K$. Hãy lần lượt hỏi $K$ một câu hỏi $\Sigma_1$ với $s = 0, 1, 2, \dots$.
:::

::: exercise exr:ahier-kleene1943 {level=4 source=kleene1943}
Con đường của Kleene tránh dùng lời sấm. Với mỗi $n \ge 1$, hãy tìm một quan hệ $\Sigma_n$ là $U_n(e, x)$ sao cho mọi tập $\Sigma_n$ đều là $\{ x : U_n(e, x) \}$ với một $e$ nào đó. Hãy dùng $\{ x : \neg U_n(x, x) \}$ để chứng minh $\Sigma_n \neq \Pi_n$.
:::

::: exercise exr:ahier-shoenfield1959 {level=4 source=shoenfield1959}
Bổ đề giới hạn của Shoenfield: hãy chứng minh rằng $A \le_T B'$ khi và chỉ khi $\chi_A(x) = \lim_s g(x, s)$ với một hàm toàn phần $g$ nào đó tính được từ $B$. Hãy suy ra rằng $A \le_T \emptyset''$ khi và chỉ khi $\chi_A(x) = \lim_s \lim_t h(x, s, t)$ với một hàm tính được toàn phần $h$.
:::

::: exercise exr:ahier-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/hier`.

1. Hãy chạy `KStats(500, 100000)`. Bao nhiêu dự đoán cho $K$ đạt đến $1$, bao nhiêu dự đoán thay đổi, và lần đổi cuối cùng xảy ra khi nào?
2. Chương trình nào tạo ra lần đổi cuối cùng? Hãy giải thích thời gian dừng của nó.
3. Hãy chạy `GuessTot` trên $P_{1298}$ với $s \le 60$ và trên `Three` với $s \le 20$. Hãy đếm các giai đoạn có dự đoán $1$, và đếm số lần đổi bằng `Changes`.
:::

::: exercise exr:ahier-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng các mã `c : Nat.Partrec.Code` với `(c.eval 0).Dom` tạo thành một tập c.e. không tính được, bằng cách dùng `ComputablePred.halting_problem_re` và `ComputablePred.halting_problem`. Tập này nằm ở đâu trong phân cấp?
:::

::: lean exr:ahier-lean
:::
