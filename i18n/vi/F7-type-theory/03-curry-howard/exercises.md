---
title: Bài tập
source: content/F7-type-theory/03-curry-howard/exercises.md
source_hash: "09a78864"
translator: agent
reviewed_by: ""
---

::: exercise exr:cuho-term-of-derivation {level=1}
Cho các hạng thức chứng minh của các phép suy dẫn sau theo định dạng văn bản của F2, bằng @alg:cuho-extract, và cho kiểu của mỗi hạng thức. Kiểm tra các câu trả lời của bạn bằng `cuho -extract`.

1. `(impI 1 {(p → q) → ((p ∧ r) → (q ∧ r))} (impI 2 {(p ∧ r) → (q ∧ r)} (andI {q ∧ r} (impE {q} (hyp 1 {p → q}) (andE1 {p} (hyp 2 {p ∧ r}))) (andE2 {r} (hyp 2 {p ∧ r})))))`
2. `(impI 1 {(p ∨ q) → (q ∨ p)} (orE 2 3 {q ∨ p} (hyp 1 {p ∨ q}) (orI2 {q ∨ p} (hyp 2 {p})) (orI1 {q ∨ p} (hyp 3 {q}))))`
3. `(impI 1 {¬¬(p ∨ ¬p)} (impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI2 {p ∨ ¬p} (impI 2 {¬p} (impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI1 {p ∨ ¬p} (hyp 2 {p})))))))`
:::

::: exercise exr:cuho-derivation-of-term {level=1}
Vẽ các phép suy dẫn của các hạng thức đóng sau, với một nhãn trên mỗi giả thiết và trên quy tắc rút bỏ nó.

1. $\lambda x{:}p \to q \to r.\lambda y{:}q.\lambda z{:}p.x z y$
2. $\lambda f{:}p \to q.\lambda a{:}p.(\lambda g{:}p \to q.\lambda b{:}p.g b) f ((\lambda c{:}p.c) a)$

Hạng thức thứ hai có các redex. Tìm các đường vòng mà chúng tạo ra trong phép suy dẫn của nó, và cho dạng chuẩn tắc của nó.
:::

::: exercise exr:cuho-three-p {level=1}
1. Liệt kê các hạng thức chuẩn tắc đóng có kiểu $p \to p \to p$. Công thức đó có bao nhiêu phép suy dẫn chuẩn tắc, sai khác tên của các nhãn?
2. Chỉ ra rằng kiểu $(p \to p) \to p \to p$ có vô hạn hạng thức chuẩn tắc đóng. Bổ đề nào của Chương 2 liệt kê chúng?
:::

::: exercise exr:cuho-de-morgan {level=2}
1. Cho các hạng thức đóng có các kiểu $\neg(p \vee q) \to \neg p \wedge \neg q$, $\neg p \wedge \neg q \to \neg(p \vee q)$ và $\neg p \vee \neg q \to \neg(p \wedge q)$.
2. Cho một mô hình Kripke có ba thế giới bác bỏ $\neg(p \wedge q) \to \neg p \vee \neg q$. Kiểm tra nó bằng `cuho -kripke`.
:::

::: exercise exr:cuho-remove-detour {level=2}
Cho $M$ là hạng thức
$$ \begin{aligned} &(\lambda f{:}(p \to p) \vee q \to q \vee (p \to p).f(\operatorname{inl}_q(\lambda y{:}p.y))) \\ &\quad (\lambda s{:}(p \to p) \vee q.\operatorname{case} s \operatorname{of} \operatorname{inl} u \Rightarrow \operatorname{inr}_q u \mid \operatorname{inr} v \Rightarrow \operatorname{inl}_{p \to p} v). \end{aligned} $$

1. Cho kiểu của $M$, và vẽ phép suy dẫn của nó.
2. Chuẩn hóa $M$ bằng @alg:cuho-normalize. Cho loại của mỗi đường vòng và phép suy dẫn sau mỗi bước.
3. Dạng chuẩn tắc chứng minh vế nào của phép tuyển? Kiểm tra vết bằng `cuho -normalize`.
:::

::: exercise exr:cuho-search-by-hand {level=2}
Chạy @alg:cuho-inhabit bằng tay trên $((p \to q) \to r) \to q \to r$ và trên $\neg\neg(\neg\neg p \to p)$. Vẽ hai cây tìm kiếm, cho các hạng thức, và so sánh chúng với đầu ra của `cuho -inhabit`. Trong cây thứ hai, những mục tiêu nào thất bại, và tại sao?
:::

::: exercise exr:cuho-kripke-refute {level=2}
Tìm một mô hình Kripke bác bỏ mỗi công thức, và nói thế giới nào không cưỡng bức nó.

1. $(p \to q) \vee (q \to p)$
2. $((p \wedge q) \to r) \to (p \to r) \vee (q \to r)$
3. $\neg\neg(p \vee q) \to \neg\neg p \vee \neg\neg q$
4. $(\neg\neg p \to p) \to p \vee \neg p$

Kiểm tra mỗi mô hình bằng `cuho -kripke`.
:::

::: exercise exr:cuho-disjunction-use {level=2}
1. Dùng @prop:cuho-disjunction và các bảng chân trị để chỉ ra rằng $\nvdash_{\mathrm{i}} (p \to q) \vee (q \to p)$ và $\nvdash_{\mathrm{i}} \neg p \vee \neg\neg p$, dù cả hai công thức đều là các hằng đúng cổ điển.
2. Cùng lập luận đó có chỉ ra được $\nvdash_{\mathrm{i}} \neg\neg p \to p$ không? Phương pháp nào của chương này chỉ ra điều đó?
:::

::: exercise exr:cuho-twenty {level=2 compute=true}
Chạy `cuho -twenty`, lệnh này in một hạng thức hoặc một phản mô hình cho mỗi công thức trong hai mươi công thức.

1. Kiểm tra bằng tay rằng các phản mô hình của $(\neg q \to \neg p) \to p \to q$ và $((p \to q) \to q) \to (q \to p) \to p$ bác bỏ chúng.
2. Kiểm tra bằng tay rằng các hạng thức của $\neg\neg\neg p \to \neg p$ và $(\neg\neg p \to \neg\neg q) \to \neg\neg(p \to q)$ có các kiểu này.
3. Mỗi công thức trong năm công thức không có hạng thức là một hằng đúng cổ điển. Chỉ ra rằng phủ định kép của nó có cư dân, cho $(\neg p \to p) \to p$, bằng một hạng thức hoặc bằng `cuho -inhabit`.
:::

::: exercise exr:cuho-lean-terms {level=2 lean=true}
Trong Lean, chứng minh các mệnh đề sau bằng các hạng thức, không dùng các tactic. Dùng `fun`, hàm tạo vô danh `⟨_, _⟩`, `.1`, `.2`, `Or.inl`, `Or.inr`, `Or.elim` và `absurd`.

1. `(p → q) ∧ (q → r) → p → r`
2. `p ∨ q → q ∨ p`
3. `¬(p ∨ q) → ¬p ∧ ¬q` và `¬p ∨ ¬q → ¬(p ∧ q)`
4. `p → ¬p → q`

Dùng `#print axioms` để kiểm tra rằng không chứng minh nào dùng một tiên đề. Sau đó chứng minh `¬¬p → p` bằng `Classical.byContradiction`, và nói `#print axioms` in ra gì cho nó và tại sao.
:::

::: lean exr:cuho-lean-terms
:::

::: exercise exr:cuho-negative-compute {level=2 compute=true}
1. Tính $(p \wedge \neg q)^{\mathrm{N}}$, $(\neg\neg p \to p)^{\mathrm{N}}$ và $(p \vee \neg p)^{\mathrm{N}}$ theo @def:cuho-negative, và kiểm tra chúng bằng `Negative`.
2. Hạng thức của $(\neg\neg p \to p)^{\mathrm{N}}$ trong @sec:cuho-classical chứa một $\operatorname{abort}$. Tìm một hạng thức đóng ngắn hơn có cùng kiểu mà không có $\operatorname{abort}$.
3. Tại sao cuộc tìm kiếm của @alg:cuho-inhabit tìm ra hạng thức dài hơn trước?
:::

::: exercise exr:cuho-stable-facts {level=2}
Cho các hạng thức đóng có các kiểu sau, với các công thức $C$ và $D$. Hai kiểu đầu là các sự kiện trong chứng minh của @lem:cuho-stable chưa có hạng thức trong văn bản.

1. $\neg\neg(C \wedge D) \to \neg\neg C$
2. $\neg\neg(C \to D) \to C \to \neg\neg D$
3. $\neg\neg C \wedge \neg\neg D \to \neg\neg(C \wedge D)$
:::

::: exercise exr:cuho-glue {level=3}
Bài tập này chứng minh tính chất tuyển (@prop:cuho-disjunction) bằng các mô hình Kripke.

1. Cho $w$ là một thế giới của một mô hình Kripke $K$, và cho $K_w$ là mô hình có các thế giới $v \geq w$, cùng thứ tự và ánh xạ $V$ của $K$. Chứng minh rằng $v \Vdash A$ trong $K_w$ khi và chỉ khi $v \Vdash A$ trong $K$, với mỗi thế giới $v$ của $K_w$.
2. Giả sử $\nvdash_{\mathrm{i}} A$ và $\nvdash_{\mathrm{i}} B$. Lấy các mô hình hữu hạn $K_1$ và $K_2$ có các gốc $r_1 \nVdash A$ và $r_2 \nVdash B$, bằng phần 1 và @thm:cuho-kripke-complete. Dựng một mô hình $K$ từ hai mô hình đó, không có thế giới chung, và một gốc mới $r$ ở dưới cả hai, với $V(r) = \emptyset$. Chứng minh rằng $K$ là một mô hình Kripke và $r \nVdash A \vee B$.
3. Kết luận rằng $\nvdash_{\mathrm{i}} A \vee B$.
:::

::: exercise exr:cuho-unravel {level=3}
Cho $K = (W, \leq, V)$ là một mô hình Kripke hữu hạn và $w \in W$. Cho $T$ là tập các dãy hữu hạn $(w_0, w_1, \dots, w_k)$ với $w_0 = w$ và $w_0 < w_1 < \dots < w_k$ trong $K$. Sắp thứ tự $T$ bằng quan hệ “là một đoạn đầu của”, và gán cho một dãy các biến $V(w_k)$ của thế giới cuối cùng của nó.

1. Chứng minh rằng $T$ là một mô hình Kripke hữu hạn có thứ tự là một cây với gốc $(w)$.
2. Chứng minh rằng một dãy cưỡng bức $A$ trong $T$ khi và chỉ khi thế giới cuối cùng của nó cưỡng bức $A$ trong $K$.
3. Kết luận rằng một công thức có một phản mô hình hữu hạn thì có một phản mô hình có thứ tự là một cây hữu hạn.
:::

::: exercise exr:cuho-glivenko {level=3}
1. Cho $w$ là một thế giới tối đại của một mô hình Kripke: không thế giới nào khác ở trên nó. Chứng minh rằng $w \Vdash A$ khi và chỉ khi $A$ đúng dưới phép gán giá trị $V(w)$ của F2.
2. Chứng minh rằng trong một mô hình Kripke hữu hạn mỗi thế giới có một thế giới tối đại ở trên nó.
3. Chứng minh định lý Glivenko: nếu $A$ là một hằng đúng cổ điển, thì $\vdash_{\mathrm{i}} \neg\neg A$. Dùng phần 2 và @thm:cuho-kripke-complete.
4. Với $A = \neg\neg p \to p$ và $A = p \vee \neg p$, so sánh công thức $\neg\neg A$ của định lý Glivenko với bản dịch $A^{\mathrm{N}}$ của @prop:cuho-double-negation.
:::

::: exercise exr:cuho-linear {level=3}
1. Chứng minh rằng $(p \to q) \vee (q \to p)$ được cưỡng bức tại mọi thế giới của mọi mô hình Kripke có thứ tự tuyến tính.
2. Gọi một mô hình Kripke là có hướng nếu hai thế giới bất kỳ ở trên một thế giới $w$ có một thế giới chung ở trên chúng. Chứng minh rằng $\neg p \vee \neg\neg p$ được cưỡng bức tại mọi thế giới của một mô hình có hướng.
3. Mô hình nào trong các mô hình của @fig:cuho-kripke là tuyến tính, và mô hình nào là có hướng?
:::

::: exercise exr:cuho-howard1980 {level=4 source=howard1980}
Howard mở rộng sự tương ứng tới logic bậc nhất. Thêm vào các hạng thức chứng minh phép trừu tượng hóa $\lambda x.M$ trên một biến cá thể $x$, phép áp dụng $M t$ cho một hạng thức $t$ của ngôn ngữ, cặp $\langle t, M \rangle$ và $\operatorname{let} \langle x, y \rangle = M \operatorname{in} N$.

1. Viết các quy tắc định kiểu cho các hạng thức này khớp với các quy tắc của F2 cho $\forall$ và $\exists$ (@def:fnd-forall-rules, @def:fnd-exists-rules), với điều kiện biến riêng của @def:fnd-eigenvariable.
2. Cho các đường vòng loại $\forall$ và $\exists$ cùng các kết quả rút gọn của chúng, và chứng minh rằng các kết quả rút gọn giữ nguyên kiểu.
3. Trong quy tắc cho $M t$, kiểu của hạng thức phụ thuộc vào hạng thức $t$. Giải thích tại sao điều này làm cho các kiểu của logic bậc nhất là các kiểu phụ thuộc theo nghĩa của Chương 7.
:::

::: exercise exr:cuho-statman1979 {level=4 source=statman1979}
Bài tập này chỉ ra rằng bài toán cư trú chỉ với $\to$ là PSPACE-khó. Chứng minh của Statman mã hóa các công thức Boole có lượng từ; phép quy dẫn ở đây là một phép đơn giản hơn cùng loại. Cho $\Phi$ là một công thức Boole có lượng từ đóng trong đó mỗi biến bị ràng buộc một lần, và trong đó $\neg$ chỉ xuất hiện trước các biến. Với mỗi biến $p$, lấy hai nguyên tử $t_p$ và $f_p$, và với mỗi lần xuất hiện của một công thức con $\varphi$, lấy một nguyên tử $a_\varphi$. Cho $\Gamma$ chứa các công thức sau:

1. $t_p \to a_\varphi$ nếu $\varphi$ là $p$, và $f_p \to a_\varphi$ nếu $\varphi$ là $\neg p$;
2. $a_\psi \to a_\chi \to a_\varphi$ nếu $\varphi = \psi \wedge \chi$, và $a_\psi \to a_\varphi$ và $a_\chi \to a_\varphi$ nếu $\varphi = \psi \vee \chi$;
3. $(t_p \to a_\psi) \to (f_p \to a_\psi) \to a_\varphi$ nếu $\varphi = \forall p.\psi$;
4. $(t_p \to a_\psi) \to a_\varphi$ và $(f_p \to a_\psi) \to a_\varphi$ nếu $\varphi = \exists p.\psi$.

Chứng minh rằng $\Phi$ đúng khi và chỉ khi $\Gamma \vdash_{\mathrm{i}} a_\Phi$. Dùng quy nạp theo $\varphi$ và hình dạng của các hạng thức chuẩn tắc (@lem:cuho-normal-shape), với một tập $\Delta$ chứa $t_p$ hoặc $f_p$ cho mỗi biến bị ràng buộc ở trên $\varphi$. Kết luận rằng bài toán là PSPACE-khó, vì giá trị chân lý của các công thức Boole có lượng từ là PSPACE-đầy đủ.
:::
