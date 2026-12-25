---
title: Bài tập
source: content/A5-galois-theory/06-galois-fundamental-theorem/exercises.md
source_hash: "3a0a23c2"
translator: agent
reviewed_by: ""
---

::: exercise exr:ftgt-x2-minus-3 {level=1}
Tìm nhóm Galois của $x^2 - 3$ trên $\mathbb{Q}$, trên $\mathbb{Q}(\sqrt 3)$ và trên $\mathbb{Q}(\sqrt 2)$. Trong mỗi trường hợp, hãy cho biết nhóm tác động lên các nghiệm như thế nào.
:::

::: exercise exr:ftgt-galois-or-not {level=1}
Mở rộng nào trong các mở rộng sau là Galois? Hãy nêu lý do cho từng mở rộng: $\mathbb{Q}(\sqrt 2 + \sqrt 3)/\mathbb{Q}$, $\mathbb{Q}(\sqrt[3]{5})/\mathbb{Q}$, $\mathbb{Q}(i, \sqrt[3]{2})/\mathbb{Q}$, $\mathbb{Q}(e^{2\pi i/5})/\mathbb{Q}$ và $\mathbb{F}_9/\mathbb{F}_3$.
:::

::: exercise exr:ftgt-fourth-root-2 {level=1}
Cho $\delta = \sqrt[4]{2}$ là số thực. Tìm $\operatorname{Aut}(\mathbb{Q}(\delta)/\mathbb{Q})$ và trường cố định của nó. Những điều kiện nào trong bốn điều kiện của @thm:ftgt-galois-equiv không thỏa mãn với $\mathbb{Q}(\delta)/\mathbb{Q}$?
:::

::: exercise exr:ftgt-orbit-v4 {level=1}
Trong $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, tìm quỹ đạo của $\sqrt 2 + \sqrt 6$ dưới $V_4$ và đa thức tối tiểu của nó trên $\mathbb{Q}$. Phần tử $\sqrt 2 + \sqrt 6$ có sinh ra $L$ không? Những phần tử nào của $V_4$ giữ cố định $\sqrt 2\sqrt 3$?
:::

::: exercise exr:ftgt-zeta7-real {level=1}
Cho $\zeta = e^{2\pi i/7}$ và $c = \zeta + \zeta^6 = 2\cos(2\pi/7)$. Chứng minh rằng phép liên hợp phức là $\sigma_6$, và trường cố định của nó là $\mathbb{Q}(c)$, có bậc 3. Tìm đa thức tối tiểu của $c$ dưới dạng tích trên quỹ đạo $\{\zeta + \zeta^6, \zeta^2 + \zeta^5, \zeta^3 + \zeta^4\}$ của nó.
:::

::: exercise exr:ftgt-three-quadratics {level=2 compute=true}
Cho $L$ là trường phân rã của $(x^2 - 2)(x^2 - 3)(x^2 - 5)$ trên $\mathbb{Q}$. Chứng minh rằng $\operatorname{Gal}(L/\mathbb{Q}) \cong (\mathbb{Z}/2)^3$. Chứng minh rằng nhóm có 7 nhóm con chỉ số 2, và liệt kê 7 trường bậc hai nằm trong $L$. Sau đó chạy `Correspondence` của gói `examples/A5/galois` trên sáu nghiệm, và kiểm tra số nhóm con và các trường bậc hai mà nó tìm ra.
:::

::: exercise exr:ftgt-zeta8 {level=2}
Cho $\zeta = e^{2\pi i/8}$. Chứng minh rằng $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q}) \cong (\mathbb{Z}/8)^\times$ là một nhóm bốn Klein. Tìm ba nhóm con cấp 2 của nó và các trường cố định của chúng, mỗi trường với một phần tử sinh là một tổng quỹ đạo của một lũy thừa của $\zeta$.
:::

::: exercise exr:ftgt-x4-minus-5-over-i {level=2}
Tìm nhóm Galois của $x^4 - 5$ trên $\mathbb{Q}(i)$, và mọi trường nằm giữa $\mathbb{Q}(i)$ và trường phân rã.
:::

::: exercise exr:ftgt-cyclic-four {level=2}
Cho $L/K$ là Galois với một nhóm cyclic cấp 4. Chứng minh rằng có đúng một trường nằm thực sự giữa $K$ và $L$, và trường đó là Galois trên $K$. Tìm trường đó với $L = \mathbb{Q}(\zeta)$ và $\zeta = e^{2\pi i/5}$.
:::

::: exercise exr:ftgt-a4-fields {level=2}
Cho $L/K$ là Galois với nhóm $A_4$. Có bao nhiêu trường trung gian với mỗi bậc trên $K$? Những trường nào trong số đó là Galois trên $K$? Chứng minh rằng không có trường nào bậc 2 trên $K$ nằm trong $L$.
:::

::: exercise exr:ftgt-sylow-subfield {level=2}
Cho $L/K$ là Galois bậc $2^km$ với $m$ lẻ. Chứng minh rằng có một trường trung gian $E$ với $[E : K] = m$. Nếu nhóm là $S_4$ thì một trường $E$ như vậy có bậc bao nhiêu, và nó có Galois trên $K$ không?
:::

::: exercise exr:ftgt-lean-card-aut {level=2 lean=true}
Chứng minh trong Lean rằng một mở rộng Galois bậc 6 có đúng 6 tự đẳng cấu, phép đếm của điều kiện (c) trong @thm:ftgt-galois-equiv. Hãy viết lại bằng `IsGalois.card_aut_eq_finrank`.

```lean
example (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L]
    [IsGalois K L] (h : Module.finrank K L = 6) :
    Nat.card (L ≃ₐ[K] L) = 6 := by
  sorry
```
:::

::: lean exr:ftgt-lean-card-aut
:::

::: exercise exr:ftgt-dedekind-embeddings {level=3}
Cho $L/K$ là một mở rộng hữu hạn, $M$ là một trường, và $\sigma_1, \dots, \sigma_n \colon L \to M$ là các đồng cấu trường phân biệt trùng nhau trên $K$.

1. Chứng minh rằng $\sigma_1, \dots, \sigma_n$ độc lập tuyến tính trên $M$.
2. Suy ra $n \leq [L : K]$, bằng lập luận của nửa đầu chứng minh của @thm:ftgt-artin.
:::

::: exercise exr:ftgt-rational-functions {level=3}
Cho $k$ là một trường và $L = k(t)$ là trường các hàm hữu tỉ. Phép thế $t \mapsto r(t)$ với mỗi
$$ t, \quad 1 - t, \quad \frac{1}{t}, \quad \frac{1}{1 - t}, \quad \frac{t - 1}{t}, \quad \frac{t}{t - 1} $$
cho sáu tự đẳng cấu của $L$ trên $k$, và chúng tạo thành một nhóm $H \cong S_3$. Chứng minh rằng
$$ j = \frac{(t^2 - t + 1)^3}{t^2(t - 1)^2} $$
được $H$ giữ cố định, và $L^H = k(j)$. (Hãy dùng @thm:ftgt-artin, và tìm một đa thức bậc 6 trên $k(j)$ có nghiệm $t$.)
:::

::: exercise exr:ftgt-normal-closure-core {level=3}
Cho $L/K$ hữu hạn và tách được, $M$ là một bao đóng chuẩn tắc của $L/K$, $G = \operatorname{Gal}(M/K)$ và $H = \operatorname{Gal}(M/L)$.

1. Chứng minh rằng $M$ là trường hợp thành của các trường $\sigma(L)$ với $\sigma \in G$.
2. Chứng minh rằng giao của các liên hợp $\sigma H\sigma^{-1}$, $\sigma \in G$, là tầm thường.
3. Kiểm tra cả hai khẳng định với $L = \mathbb{Q}(\sqrt[3]{2})$ trên $\mathbb{Q}$.
:::

::: exercise exr:ftgt-finitely-many-fields {level=3}
1. Chứng minh rằng một mở rộng hữu hạn tách được $L/K$ chỉ có hữu hạn trường trung gian.
2. Chứng minh rằng một không gian vectơ trên một trường vô hạn không là hợp của hữu hạn không gian con thực sự.
3. Suy ra rằng nếu $K$ vô hạn thì $L = K(\alpha)$ với một $\alpha \in L$ nào đó.
:::

::: exercise exr:ftgt-galois1846 {level=4 source=galois1846}
Galois định nghĩa nhóm của một phương trình qua các hệ thức giữa các nghiệm của nó. Cho $f \in K[x]$ tách được với các nghiệm $\alpha_1, \dots, \alpha_n$ trong một trường phân rã $L$. Gọi một hoán vị $\pi$ của $\{1, \dots, n\}$ là chấp nhận được khi mọi đa thức $P \in K[x_1, \dots, x_n]$ với $P(\alpha_1, \dots, \alpha_n) = 0$ cũng có $P(\alpha_{\pi(1)}, \dots, \alpha_{\pi(n)}) = 0$.

1. Chứng minh rằng các hoán vị chấp nhận được đúng là các hoán vị $\pi_\sigma$ của các nghiệm cho bởi $\sigma \in \operatorname{Gal}(f)$.
2. Mệnh đề I của Galois nói thêm rằng một biểu thức hữu tỉ theo các nghiệm có giá trị không đổi dưới mọi hoán vị chấp nhận được thì nằm trong $K$. Hãy chứng minh điều này.
:::

::: exercise exr:ftgt-artin1944 {level=4 source=artin1944}
Artin liệt kê các trường trung gian của một mở rộng Galois bằng các đa thức. Cho $L/K$ là Galois, $L = K(\gamma)$, và $H$ là một nhóm con của $\operatorname{Gal}(L/K)$. Cho
$$ g_H = \prod_{h \in H}\,(x - h(\gamma)) . $$
Chứng minh rằng các hệ số của $g_H$ sinh ra $L^H$ trên $K$. Suy ra $L/K$ có nhiều nhất $2^{[L : K]}$ trường trung gian, vì mỗi trường được sinh bởi các hệ số của một nhân tử monic của $m_\gamma$ trong $L[x]$.
:::
