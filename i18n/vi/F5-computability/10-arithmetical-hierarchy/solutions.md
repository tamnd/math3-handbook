---
title: "Lời giải"
source: content/F5-computability/10-arithmetical-hierarchy/solutions.md
source_hash: "6aabc7ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ahier-classes
1. $\Pi_2$, với các khối $\forall \forall$ và $\exists \exists$.
2. Có: $W_e \ne \emptyset \iff \exists x \, \exists s \, T(e, x, s)$, và phép thu gọn cho một $\exists$.
3. Nhân chứng $v$ phụ thuộc vào $y$, và một số phải chứa mọi nhân chứng $v_0, \dots, v_{z - 1}$.
:::

::: answer chk:ahier-index-sets
1. $e \in E \iff \forall x \, \forall s \, \neg T(e, x, s)$, nên là $\Pi_1$.
2. $W_{g(x)} = \mathbb{N}$: mỗi phép tìm kiếm kết thúc tại $z = 0$.
3. Điều đó đòi hỏi $\mathrm{Tot}$ là $\Sigma_2$, và @sec:ahier-post chứng minh rằng nó không phải.
:::

::: answer chk:ahier-oracles
1. Nó hỏi về $14$, $15$, $16$ và $17$, bốn câu hỏi, và xuất ra $17$.
2. Với lời sấm $\emptyset$, chương trình là một chương trình thông thường, và $K$ không quyết định được (@thm:halt-halting).
3. Có, theo @prop:ahier-preorder. Không phải lúc nào cũng $\le_m$: $K \le_m \overline{K}$ sẽ làm $K$ đối c.e., do đó quyết định được (@thm:cenum-complement).
:::

::: answer chk:ahier-jump
1. $\emptyset'$ là c.e. theo @thm:ahier-jump. $\emptyset''$ không là $\Pi_2$ (@thm:ahier-proper), nên không là $\Sigma_1$.
2. $A \equiv_T \emptyset$, nên $A' \equiv_T \emptyset' \equiv_T K$ theo @prop:ahier-jump-monotone.
3. Có: $A \le_m B$ cho $A \le_T B$, và khi đó $A' \le_1 B'$.
:::

::: answer chk:ahier-post
1. $\mathrm{Tot}$ là $\Pi_2$, do đó là $\Delta_3$, nên $\mathrm{Tot} \le_T \emptyset''$. Nếu $\mathrm{Tot} \le_T \emptyset'$ thì nó là $\Delta_2$, do đó là $\Sigma_2$, mà nó không phải.
2. Nếu không, $D$ có thể kiểm tra một lần chạy trong đó $\sigma$ trả lời “không” cho một phần tử của $C$.
3. Đó là các tập $\Delta_3$, trong số đó có $\mathrm{Fin}$ và $\mathrm{Tot}$.
:::

::: answer chk:ahier-limit
1. $1 - g(e, s)$, với $g$ là dự đoán cho $K$. Nó đổi nhiều nhất một lần.
2. $0$ với mọi $s$: $P_{22}$ không dừng trên đầu vào nào.
3. $g(x, s)$ chỉ chạy $s$ bước.
:::

::: answer chk:ahier-truth
1. Nó là $\Sigma_1$, nên là c.e. Phần bù của nó thì không: $K \le_m \mathrm{Tr}_{\Sigma_1}$ theo phần 1 của @prop:ahier-truth, nên $\overline{K}$ sẽ là c.e.
2. Các $x$ khác nhau cho các số hạng số $\bar{x}$ khác nhau.
3. Có. Đẩy $\neg$ qua một câu $\Pi_2$ là $\psi$ một cách tính được cho một câu $\Sigma_2$ là $\psi^*$ tương đương logic với $\neg \psi$. Khi đó $\psi$ đúng khi và chỉ khi $\ulcorner \psi^* \urcorner \notin \mathrm{Tr}_{\Sigma_2}$, một điều kiện $\Pi_2$.
:::

::: answer chk:ahier-link-ordinals
1. Không. $\emptyset^{(n + 1)} \le_m \emptyset^{(\omega)}$, nên điều này sẽ cho $\emptyset^{(n + 1)} \le_T \emptyset^{(n)}$, trái với @thm:ahier-jump.
2. Cặp $(1, 0)$.
3. $x \prec y$ nếu $x \ne 0$ và ($y = 0$ hoặc $x < y$): $0$ đứng cuối cùng.
:::

## Bài tập

::: solution exr:ahier-place
1. Bị chặn, nên là $\Delta_1$: $\bar{1} < x \wedge \forall y < x \, \forall z < x \, \neg (y \cdot z = x)$.
2. $\forall n \, \exists x \, \exists s \, (n < x \wedge T(e, x, s))$, nên là $\Pi_2$. Đây là $\overline{\mathrm{Fin}}$, là $\Pi_2$-đầy đủ theo @prop:ahier-fin, nên không là $\Sigma_2$.
3. $\exists s \, (T(e, 0, s) \wedge U(s) = 7)$, nên là $\Sigma_1$. Không là $\Pi_1$: chương trình $h(e)$ bỏ qua đầu vào của nó, chạy $P_e$ trên $e$ rồi xuất ra $7$ quy dẫn $K$ về tập này (định lý s-m-n).
:::

::: solution exr:ahier-one-quantifier
$\forall w \, R(\pi_1(w), \pi_2(w), z)$. Công thức thứ hai trở thành $\exists x \, \forall v \, \exists w \, R(x, \pi_1(v), \pi_2(v), w)$, một dạng $\Sigma_3$. Nói chung không có dạng nào ngắn hơn: $\mathrm{Cof}$ có dạng này và là $\Sigma_3$-đầy đủ.
:::

::: solution exr:ahier-sigma-two
Có: thêm một $\forall$ trên một biến mới ở cuối. Không: $\mathrm{Fin}$ là $\Sigma_2$ và không là $\Pi_2$ (@sec:ahier-post), còn mọi tập $\Sigma_1$ đều là $\Pi_2$.
:::

::: solution exr:ahier-both
$\mathrm{ask}(1, 6), \mathrm{inc}(1), \mathrm{ask}(1, 6), \mathrm{inc}(0), \mathrm{halt}, \mathrm{halt}$. Một câu trả lời “không” nhảy đến lệnh $6$ với $R_0 = 0$. Phép thử `TestBoth` kiểm tra nó với các số nguyên tố, với $x < 40$.
:::

::: solution exr:ahier-rec
$W_e$ quyết định được khi và chỉ khi $\exists d \, \forall x \, \big( (x \in W_e \vee x \in W_d) \wedge \neg (x \in W_e \wedge x \in W_d) \big)$. Phần trong ngoặc là $\Sigma_1 \wedge \Pi_1$, do đó là $\Delta_2$, nên $\forall x$ của nó là $\Pi_2$ theo @thm:ahier-closure, và toàn bộ là $\Sigma_3$.
:::

::: solution exr:ahier-eq
$\pi(a, b) \in \mathrm{Eq}$ khi và chỉ khi với mọi $x$ và $s$, $T(a, x, s)$ kéo theo $\exists t \, (T(b, x, t) \wedge U(t) = U(s))$, và điều tương tự khi đổi chỗ $a$ và $b$. Đây là $\Pi_2$. Theo định lý s-m-n, cho $h(e)$ chạy $P_e$ trên $x$ rồi xuất ra $0$, và cho $z$ tính hàm hằng $0$. Khi đó $e \in \mathrm{Tot} \iff \pi(h(e), z) \in \mathrm{Eq}$. Sau đó dùng @thm:ahier-tot và @prop:rice-transitive.
:::

::: solution exr:ahier-empty
$E$ là $\Pi_1$ theo @chk:ahier-index-sets. Nếu $\overline{A} = W_a$, cho $f(x)$ bỏ qua đầu vào của nó và chạy $P_a$ trên $x$. Khi đó $W_{f(x)} = \emptyset \iff x \in A$.
:::

::: solution exr:ahier-delta-two
Với lời sấm $K$, hỏi về $\lfloor x / 2 \rfloor$ và đảo câu trả lời khi $x$ lẻ. Vậy $A \le_T K \le_T \emptyset'$ (@prop:ahier-empty-jump), và $A$ là $\Delta_2$ theo @thm:ahier-limit. Ánh xạ $x \mapsto 2x + 1$ quy dẫn $\overline{K}$ về $A$, và $x \mapsto 2x$ quy dẫn $\overline{K}$ về $\overline{A}$, nên cả $A$ lẫn $\overline{A}$ đều không là c.e.
:::

::: solution exr:ahier-once
Nếu $A = W_e$, đặt $g(x, 0) = 0$ và, với $s \ge 1$, $g(x, s) = 1$ khi $P_e$ dừng trên $x$ trong vòng $s - 1$ bước. Ngược lại, một dự đoán như vậy không bao giờ quay lại từ $1$ về $0$, nên $x \in A \iff \exists s \, g(x, s) = 1$, do đó $A$ là c.e. theo @prop:cenum-projection.
:::

::: solution exr:ahier-pairs-jump
$e \mapsto \pi(e, e)$ quy dẫn $A'$ về $A'_0$. Theo định lý s-m-n và phép độn, cho $f$ là một hàm tính được đơn ánh sao cho chương trình có lời sấm $f(z)$ bỏ qua đầu vào của nó và tính $\varphi^A_{\pi_1(z)}(\pi_2(z))$. Khi đó $f(z) \in A' \iff z \in A'_0$.
:::

::: solution exr:ahier-tot-jump
$\mathrm{Tot}$ là $\Delta_3$, nên $\mathrm{Tot} \le_T \emptyset''$ theo @thm:ahier-post. Ngoài ra $\overline{\emptyset''}$ là $\Pi_2$, nên $\overline{\emptyset''} \le_m \mathrm{Tot}$ theo @thm:ahier-tot, và $\emptyset'' \le_T \mathrm{Tot}$ theo @prop:ahier-preorder.
:::

::: solution exr:ahier-two-changes
Các $x$ có dự đoán đổi ít nhất một lần tạo thành một tập c.e. $C$, các $x$ có hai lần đổi tạo thành một tập c.e. $D$, và $A = C \setminus D$. Ngược lại, cho $C_s$ và $D_s$ là các số mà trên đó các chương trình cho $C$ và $D$ dừng trong vòng $s$ bước. Đặt $g(x, 0) = 0$ và, với $s \ge 1$, $g(x, s) = 1$ khi và chỉ khi $x \in C_{s - 1} \setminus D_{s - 1}$. Dự đoán đổi nhiều nhất hai lần, với giới hạn $\chi_{C \setminus D}(x)$. Vậy $A$ là $\Delta_2$ theo @thm:ahier-limit.
:::

::: solution exr:ahier-low
Nếu $A$ quyết định được, $A' \equiv_T \emptyset'$ theo @prop:ahier-jump-monotone. Nếu $A$ thấp, $A \le_T A' \le_T \emptyset'$, nên $A$ là $\Delta_2$. Nếu $\emptyset'$ thấp, thì $\emptyset'' \le_T \emptyset'$ sẽ mâu thuẫn với @thm:ahier-jump.
:::

::: solution exr:ahier-limit-direct
Quan hệ $Q(x, s) \iff \exists t \ge s \, g(x, t) \ne g(x, s)$ là $\Sigma_1$, nên theo @exr:rice-k-complete, qua hàm ghép cặp, $Q(x, s) \iff f(x, s) \in K$ với một hàm tính được $f$. Hỏi xem $f(x, s) \in K$ hay không với $s = 0, 1, 2, \dots$, và tại câu trả lời “không” đầu tiên thì xuất ra $g(x, s)$. Một $s$ như vậy tồn tại, và khi đó $g(x, s)$ là giới hạn $\chi_A(x)$.
:::

::: solution exr:ahier-kleene1943
Cho $U_1(e, x) \iff x \in W_e$ và $U_{n + 1}(e, x) \iff \exists y \, \neg U_n(e, \pi(x, y))$. Bằng quy nạp, $U_n$ là $\Sigma_n$ và liệt kê các tập $\Sigma_n$. Nếu $x \in B \iff \exists y \, P(x, y)$ với $P$ thuộc $\Pi_n$, thì phần bù của $\{ \pi(x, y) : P(x, y) \}$ là $\{ z : U_n(e, z) \}$ với một $e$ nào đó, và khi đó $x \in B \iff U_{n + 1}(e, x)$. Nếu $\{ x : \neg U_n(x, x) \} = \{ x : U_n(e, x) \}$, thì $U_n(e, e) \iff \neg U_n(e, e)$.
:::

::: solution exr:ahier-shoenfield1959
Chứng minh của @thm:ahier-limit tương đối hóa được: nếu $A \le_T B'$, hãy xấp xỉ $B'$ bởi $\{ d < s : \varphi^B_d(d) \text{ halts within } s \text{ steps} \}$. Ngược lại, các câu hỏi của @exr:ahier-limit-direct là c.e. đối với $B$, nên $B'$ trả lời được chúng theo @thm:ahier-jump. Với khẳng định cuối, lấy $B = \emptyset'$, và viết một hàm toàn phần $g \le_T \emptyset'$ thành $\lim_t h(x, s, t)$ bằng cùng chứng minh ấy cho hàm.
:::

::: solution exr:ahier-compute
1. $450$ trong số $500$ dự đoán đạt đến $1$ trước giai đoạn $100000$: $418$ dự đoán đổi một lần và $32$ dự đoán bằng $1$ ngay từ giai đoạn $0$. Lần đổi cuối cùng ở giai đoạn $749$.
2. $P_{374} = \mathrm{dec}(1, 0), \mathrm{dec}(0, 1)$. Mỗi vòng hai bước giảm $R_1$ đi $1$. Sau $374$ vòng, $\mathrm{dec}(1, 0)$ nhảy đến $0$ và dừng: $2 \cdot 374 + 1 = 749$ bước.
3. Với $P_{1298}$, dự đoán bằng $1$ tại $30$ giai đoạn lẻ cho đến $60$, với $60$ lần đổi. Với `Three`, nó bằng $1$ tại các giai đoạn $1$, $2$ và $3$, với $2$ lần đổi cho đến giai đoạn $20$.
:::

::: solution exr:ahier-lean
```lean
open Nat.Partrec in
example : REPred (fun c : Code => (c.eval 0).Dom) ∧
    ¬ComputablePred (fun c : Code => (c.eval 0).Dom) :=
  ⟨ComputablePred.halting_problem_re 0, ComputablePred.halting_problem 0⟩
```
Đây là bản tương tự, cho các mã của Mathlib, của $\{ e : \varphi_e(0) \downarrow \}$, tập này là $\Sigma_1$-đầy đủ nhờ phép quy dẫn $h$ của @exr:ahier-place khi bỏ đầu ra $7$.
:::
