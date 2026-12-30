---
title: "Bài tập"
source: content/A18-noncommutative-rings/05-primitive-rings-density/exercises.md
source_hash: "f53bc916"
translator: agent
reviewed_by: ""
---

::: exercise exr:prmt-integers {level=1}
Chỉ ra rằng $\mathbb{Z}$ và $\mathbb{Q} \times \mathbb{Q}$ không nguyên thủy trái. Với mỗi vành, tìm một môđun đơn và linh hóa tử của nó.
:::

::: exercise exr:prmt-matrix-ring {level=1}
Cho $D$ là một vành chia và $n \geq 1$. Chỉ ra rằng $M_n(D)$ là nguyên thủy trái, với các cột $D^n$ là một môđun đơn trung thành. Chỉ ra rằng các phép nhân bên phải $v \mapsto v d$ với $d \in D$ là $M_n(D)$-tuyến tính.
:::

::: exercise exr:prmt-weyl-square {level=1}
Tìm mọi $a \in A_1(\mathbb{Q})$ với $a(1) = 0$ và $a(x) = x^2$. Chỉ ra rằng chúng tạo thành tập $x^2 \partial + A_1(\mathbb{Q}) \partial^2$, và tìm phần tử có cấp nhỏ nhất trong đó.
:::

::: exercise exr:prmt-boolean {level=1}
Một vành là vành Boole khi $x^2 = x$ với mọi $x$. Chỉ ra rằng một vành Boole có $2 = 0$ và giao hoán. Gợi ý: khai triển $(x + x)^2$ và $(x + y)^2$.
:::

::: exercise exr:prmt-minimal-left {level=2}
Cho $R$ là một vành nguyên tố có một iđêan trái tối tiểu $L$. Chỉ ra rằng $R$ là nguyên thủy trái.
:::

::: exercise exr:prmt-corner {level=2}
Cho $R$ là một vành nguyên thủy trái và $e \neq 0$ là một phần tử với $e^2 = e$. Chỉ ra rằng $eRe$ là nguyên thủy trái. Gợi ý: nếu $V$ là một $R$-môđun đơn trung thành, hãy dùng $eV$.
:::

::: exercise exr:prmt-matrices {level=2}
Cho $R$ là một vành và $n \geq 1$. Chỉ ra rằng $M_n(R)$ là nguyên thủy trái khi và chỉ khi $R$ là nguyên thủy trái. Gợi ý: với một chiều, hãy dùng các cột $V^n$; với chiều kia, hãy dùng @exr:prmt-corner.
:::

::: exercise exr:prmt-finite-rank {level=2}
Cho $D$ là một vành chia, $V$ là một $D$-không gian phải có số chiều bất kỳ, và $F$ là tập các ánh xạ có hạng hữu hạn trong $\operatorname{End}(V_D)$. Chỉ ra rằng $F$ là một iđêan, và mọi iđêan khác không của $\operatorname{End}(V_D)$ đều chứa $F$.
:::

::: exercise exr:prmt-cube {level=2}
Cho $R$ là một vành sao cho $x^3 = x$ với mọi $x \in R$. Chứng minh rằng $R$ giao hoán chỉ bằng các đẳng thức, không dùng @thm:prmt-commutativity, theo các bước sau.

1. Chỉ ra rằng $6 = 0$ trong $R$, và $e = 3$ thỏa $e^2 = e$.
2. Chỉ ra rằng $R \cong eR \times (1 - e)R$ như các vành, rằng $2 = 0$ trong $eR$ và $3 = 0$ trong $(1 - e)R$, và rằng cả hai nhân tử đều thỏa $x^3 = x$.
3. Nếu $2 = 0$, chỉ ra rằng $x^2 = x$ với mọi $x$, rồi áp dụng @exr:prmt-boolean.
4. Nếu $3 = 0$, chỉ ra rằng mọi $x$ với $x^2 = x$ đều thuộc tâm, rằng mọi $x^2$ đều thuộc tâm, và sau đó rằng mọi $x$ đều thuộc tâm.
:::

::: exercise exr:prmt-center {level=2}
Chỉ ra rằng tâm của một vành nguyên thủy trái là một miền giao hoán. Chỉ ra rằng tâm là một trường khi môđun đơn trung thành có số chiều hữu hạn trên vành chia của nó. So sánh với @exr:prsr-centre.
:::

::: exercise exr:prmt-countable-nil {level=2}
Chỉ ra rằng mọi $\mathbb{C}$-đại số có số chiều đếm được đều có căn Jacobson nil. Sau đó chỉ ra rằng vành địa phương $\mathbb{C}[t]_{(t)}$ có căn Jacobson không nil, và tìm xem giả thiết nào của @thm:prmt-amitsur-nil không đúng với vành này.
:::

::: exercise exr:prmt-compute {level=2 compute=true}
Dùng `Prescribe` của `examples/A18/density`, hoặc chương trình của riêng bạn. Với mỗi danh sách $(g_0, \dots, g_4)$, tìm toán tử có cấp nhỏ nhất trong $A_1(\mathbb{Q})$ với $a(x^j) = g_j$ với $j = 0, \dots, 4$, và giải thích đáp án.

1. $g_j = x^j + j x^{j-1}$.
2. $(0, 0, 2, 6x, 12x^2)$.
3. $(1, x, x^2, x^3, x^4 + 1)$.
:::

::: exercise exr:prmt-square-central {level=3}
Cho $R$ là một vành mà trong đó $x^2 - x$ thuộc tâm với mọi $x$. Chỉ ra rằng $R$ giao hoán. Gợi ý: thay $x$ bằng $x + y$.
:::

::: exercise exr:prmt-two-modules {level=3}
Cho $V_1$ và $V_2$ là các $R$-môđun trái đơn không đẳng cấu với nhau, với các vành chia $D_1$ và $D_2$. Cho $v_1, \dots, v_n \in V_1$ độc lập trên $D_1$ và $u_1, \dots, u_m \in V_2$ độc lập trên $D_2$. Chỉ ra rằng với $w_1, \dots, w_n \in V_1$ và $y_1, \dots, y_m \in V_2$ bất kỳ, có $r \in R$ với $r v_i = w_i$ và $r u_j = y_j$ với mọi $i$ và $j$. Gợi ý: đặt $z = (v_1, \dots, v_n, u_1, \dots, u_m)$ trong $M = V_1^n \oplus V_2^m$, và chỉ ra rằng $Rz = M$.
:::

::: exercise exr:prmt-end-quotient {level=4}
Cho $k$ là một trường, $V$ là một $k$-không gian với cơ sở $e_1, e_2, \dots$, $R = \operatorname{End}_k(V)$ và $F$ là iđêan các ánh xạ có hạng hữu hạn.

1. Chỉ ra rằng các iđêan của $R$ là $0$, $F$ và $R$. Gợi ý: với $T$ có hạng vô hạn, tìm $A$ và $B$ trong $R$ với $A T B = 1$.
2. Chỉ ra rằng $R/F$ là một vành đơn, và do đó nó nguyên thủy trái.
3. Chỉ ra rằng $R/F$ không Artin trái.

Chúng tôi tự viết bài tập này. Các sự kiện trong bài là cổ điển, nhưng chúng tôi chưa tra một nguồn nào cho chúng.
:::

::: exercise exr:prmt-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy điền chứng minh. Định lý `jacobson_density` của Mathlib nhận một môđun nửa đơn $M$ trên $R$, một ánh xạ $f$ giao hoán với mọi ánh xạ $R$-tuyến tính của $M$, và một tập hữu hạn $s$ các vectơ. Nó cho $r \in R$ tác động trùng với $f$ trên $s$. Hãy áp dụng nó cho hai vectơ.

```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] [IsSemisimpleModule R M]
    (f : Module.End (Module.End R M) M) (m₁ m₂ : M) :
    ∃ r : R, f m₁ = r • m₁ ∧ f m₂ = r • m₂ := by
  sorry
```
:::

## Cùng trao đổi

- Định lý trù mật đòi hỏi các vectơ độc lập trên $D$, không phải trên $\mathbb{Z}$ hay trên một trường nằm trong $R$. Điều gì không còn đúng với các vectơ chỉ độc lập trên một vành nhỏ hơn?
- Vì sao định nghĩa vành nguyên thủy trái đòi hỏi một môđun trung thành? Những kết quả nào của chương này không còn đúng với một vành có một môđun đơn không trung thành?
- Chứng minh của @thm:prmt-commutativity đưa về các vành chia. Những bước nào sẽ dễ hơn nếu có một số mũ $n$ dùng được cho mọi $x$?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao $M_2(\mathbb{Q})$ đưa các vectơ $(1, 1)$ và $(1, -1)$ tới hai vectơ bất kỳ, và vì sao không phần tử nào của vành đưa $(1, 1)$ và $(2, 2)$ tới $(1, 0)$ và $(0, 1)$.
- Dự án: mở rộng `examples/A18/density` cho các toán tử của @eq:prmt-free-operators trên ba chữ cái $x, y, z$ với $z e_i = e_{i^3 + 2}$, và thử xem các đa thức chỉ số của các từ khác nhau có độ dài không quá $6$ có khác nhau hay không.
