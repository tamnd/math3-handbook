---
title: "Bài tập"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/exercises.md
source_hash: "a76f33f5"
translator: agent
reviewed_by: ""
---

::: exercise exr:eqvt-inverse-composite {level=1}
Cho $f : A \to B$ và $g : B \to C$ là các ánh xạ có thớ co rút được. Chứng minh rằng $g \circ f$ là một ánh xạ có thớ co rút được, và $f$ có một nghịch đảo cũng là ánh xạ có thớ co rút được. Hãy dùng chu trình của @sec:eqvt-adjoint để đi lại giữa ba định nghĩa, và nói rõ ở mỗi bước bạn dùng dạng nào.
:::

::: exercise exr:eqvt-contractible-unit {level=1}
Cho $!_A : A \to \mathbf{1}$ là ánh xạ có giá trị $\star$. Chứng minh rằng $A$ co rút được khi và chỉ khi $!_A$ là một tương đương. Hãy đưa ra dữ liệu theo cả hai chiều.
:::

::: exercise exr:eqvt-unit-laws {level=1}
Hãy đưa ra một nghịch đảo kèm hai đồng luân của phép chiếu thứ nhất $A \times \mathbf{1} \to A$, và của ánh xạ $\mathbf{0} + A \to A$ vốn là ánh xạ đồng nhất trên $\mathrm{inr}$.
:::

::: exercise exr:eqvt-two-times {level=1}
Hãy đưa ra một cặp ánh xạ tường minh và hai đồng luân để chứng minh $\mathbf{2} \times A \simeq A + A$.
:::

::: exercise exr:eqvt-fin-five {level=1 compute=true}
Cho $f : \mathrm{Fin}(5) \to \mathrm{Fin}(3)$ có các giá trị $2, 0, 2, 1, 0$. Hãy liệt kê ba thớ của $f$ và số phần tử của chúng. Sau đó giải thích, trong lý thuyết kiểu, vì sao $f$ không phải là một ánh xạ có thớ co rút được: hãy nêu một thớ và hai phần tử của nó mà giữa chúng không có đường nào. Kiểm tra danh sách của bạn bằng chương trình trong examples/F11/equivalences.
:::

::: exercise exr:eqvt-retract-prop {level=2}
Giả sử giữa hai phần tử bất kỳ của $B$ đều có một đường, và cho $A$ là một cái co rút của $B$ qua $(s, r, H)$. Hãy đưa ra, với mọi $x, y : A$, một đường $x = y$.
:::

::: exercise exr:eqvt-swap-not-id {level=2}
Cho $s : \mathbf{2} \to \mathbf{2}$ là phép đổi chỗ của @ex:eqvt-swap. Chứng minh rằng $s$ là một ánh xạ có thớ co rút được, và nêu tâm của cả hai thớ. Sau đó chứng minh rằng không có đồng luân $s \sim \mathrm{id}_{\mathbf{2}}$ nào: hãy đưa ra một ánh xạ $(s \sim \mathrm{id}_{\mathbf{2}}) \to \mathbf{0}$.
:::

::: exercise exr:eqvt-two-of-six {level=2}
Cho $f : A \to B$, $g : B \to C$ và $h : C \to D$, và cho $g \circ f$ và $h \circ g$ là các tương đương. Chứng minh rằng $f$, $g$ và $h$ là các tương đương. Gợi ý: trước hết hãy tìm một nghịch đảo trái và một nghịch đảo phải của $g$.
:::

::: exercise exr:eqvt-coproduct-paths {level=2}
Cho $a_0 : A$. Định nghĩa $\mathrm{code} : A + B \to \mathcal{U}$ bởi $\mathrm{code}(\mathrm{inl}(a)) := (a_0 = a)$ và $\mathrm{code}(\mathrm{inr}(b)) := \mathbf{0}$. Hãy dùng @thm:eqvt-fundamental-identity để chứng minh $(\mathrm{inl}(a_0) = z) \simeq \mathrm{code}(z)$ với mọi $z : A + B$. So sánh công việc này với chứng minh của @thm:pths-coproduct.
:::

::: exercise exr:eqvt-composite-fibre {level=2}
Cho $f : A \to B$, $g : B \to C$ và $c : C$. Chứng minh
$$\mathrm{fib}_{g \circ f}(c) \simeq \sum_{w : \mathrm{fib}_g(c)} \mathrm{fib}_f(\mathrm{pr}_1 w),$$
trong đó bạn đưa ra một cặp ánh xạ tường minh và hai đồng luân.
:::

::: exercise exr:eqvt-total-counterexample {level=2}
Định nghĩa $P, Q : \mathbf{2} \to \mathcal{U}$ bởi $P(0_{\mathbf{2}}) := \mathbf{1}$, $P(1_{\mathbf{2}}) := \mathbf{0}$, $Q(0_{\mathbf{2}}) := \mathbf{0}$ và $Q(1_{\mathbf{2}}) := \mathbf{1}$. Chứng minh $\sum_{x : \mathbf{2}} P(x) \simeq \sum_{x : \mathbf{2}} Q(x)$. Sau đó đưa ra một ánh xạ từ $\prod_{x : \mathbf{2}} (P(x) \to Q(x))$ tới $\mathbf{0}$. Giả thiết nào của @thm:eqvt-total không được thỏa mãn đối với tương đương giữa hai không gian toàn phần này?
:::

::: exercise exr:eqvt-qinv-id {level=2}
Với $g, k : A \to A$, định nghĩa $\mathrm{happly}_{g,k} : (g = k) \to (g \sim k)$ nhờ quy nạp đường, với $\mathrm{happly}_{g,g}(\mathrm{refl}_g) := \lambda x.\, \mathrm{refl}_{g(x)}$. Giả sử tính ngoại diên của hàm, như một giả thiết được nêu tên: mỗi $\mathrm{happly}_{g,k}$ có một nghịch đảo kèm hai đồng luân. Chứng minh rằng kiểu $\sum_{g : A \to A} ((g \sim \mathrm{id}_A) \times (g \sim \mathrm{id}_A))$ gồm các nghịch đảo kèm hai đồng luân của $\mathrm{id}_A$ tương đương với $\prod_{x : A} (x = x)$.
:::

::: exercise exr:eqvt-transfer {level=2}
Cho $e : A \to B$ là một tương đương. Chứng minh rằng $A$ co rút được khi và chỉ khi $B$ co rút được, và rằng giữa hai phần tử bất kỳ của $A$ đều có một đường khi và chỉ khi điều tương tự đúng trong $B$. Hãy dùng @thm:eqvt-ap-equivalence cho một chiều.
:::

::: exercise exr:eqvt-count {level=2 compute=true}
Hãy đếm các cặp $(s, r)$ gồm các ánh xạ $s : \mathrm{Fin}(2) \to \mathrm{Fin}(3)$ và $r : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ với $r \circ s = \mathrm{id}$, trước hết bằng tay rồi bằng một chương trình. Sau đó kiểm tra tất cả $256$ ánh xạ $\mathrm{Fin}(4) \to \mathrm{Fin}(4)$ qua các thớ của chúng và đếm các ánh xạ có đúng một điểm trong mỗi thớ. Hai số đó là $12$ và $24$. Hãy giải thích cả hai số.
:::

::: exercise exr:eqvt-identity-system {level=3}
Cho $R : A \to A \to \mathcal{U}$ và $\rho : \prod_{a : A} R(a, a)$. Giả sử $R$ có quy tắc quy nạp đường có gốc, trong đó quy tắc tính chỉ đúng nhờ một đường: với mỗi $a : A$, mỗi $D : \prod_{y : A} (R(a, y) \to \mathcal{U})$ và mỗi $d : D(a, \rho(a))$, có $s : \prod_{y : A} \prod_{t : R(a, y)} D(y, t)$ cùng với một đường $s(a, \rho(a)) = d$. Chứng minh rằng mỗi họ ánh xạ $h_a : \prod_{y : A} ((a = y) \to R(a, y))$ có một đường $h_a(a, \mathrm{refl}_a) = \rho(a)$ đều gồm các tương đương. Sau đó chứng minh rằng hai họ như thế $h_a$ và $h'_a$ đồng luân với nhau: hãy đưa ra $h_a(y, p) = h'_a(y, p)$ với mọi $y$ và $p$.
:::

::: exercise exr:eqvt-pullback-composite {level=3}
Cho $f : A \to B$, $g : B \to C$ và $k : D \to C$. Viết $P := B \times_C D$ với các phép chiếu $\pi_1, \pi_2$ và đồng luân $\pi$ của nó. Chứng minh $A \times_B P \simeq A \times_C D$, trong đó $A \times_B P$ là tích thớ của $f$ và $\pi_1$, còn $A \times_C D$ là tích thớ của $g \circ f$ và $k$. Hãy đưa ra ánh xạ, mọi đồng luân của các hình vuông mà bạn dùng, và thứ tự trong mỗi hợp thành. Hãy dùng @prop:eqvt-pullback-paste.
:::

::: exercise exr:eqvt-lean-bijective {level=2 lean=true}
Trong Lean, hãy dựng một `Equiv` từ một ánh xạ có đúng một nghịch ảnh cho mỗi điểm. Dùng `Function.bijective_iff_existsUnique` và `Equiv.ofBijective`. Vì sao Lean không cần dữ liệu nào ngoài sự tồn tại của các nghịch ảnh, trong khi @thm:eqvt-contractible-fibres cần một tâm và một phép co rút?

```lean
noncomputable example {α β : Type} (f : α → β) (h : ∀ b : β, ∃! a : α, f a = b) :
    α ≃ β := by
  sorry
```
:::

## Cùng trao đổi

- Hãy nói cho một người bạn biết vì sao “$f$ có một nghịch đảo kèm hai đồng luân” không cùng loại phát biểu với “$f$ là một song ánh”, dù với các tập hữu hạn cả hai cho cùng các ánh xạ.
- Luật tam giác gắn hai đồng luân với nhau. Hãy thảo luận vì sao một luật là đủ, và luật tam giác thứ hai của lý thuyết phạm trù sẽ thêm điều gì.
- *Dạy lại cho người khác.* Giải thích định lý cơ bản về kiểu đồng nhất, dùng kiểu một điểm có gốc trong @fig:eqvt-singleton làm hình minh họa. Cho thấy vì sao một không gian toàn phần co rút được buộc mỗi ánh xạ $\kappa_x$ là một tương đương.
- Dự án: Mở rộng chương trình trong examples/F11/equivalences để đếm, với $n \le 4$, các ánh xạ $\mathrm{Fin}(n) \to \mathrm{Fin}(n)$ có một nghịch đảo trái, có một nghịch đảo phải, và có cả hai. Giải thích ba số đếm được.
