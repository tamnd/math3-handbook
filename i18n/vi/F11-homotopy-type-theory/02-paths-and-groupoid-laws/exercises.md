---
title: "Bài tập"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/exercises.md
source_hash: "b3a07495"
translator: agent
reviewed_by: ""
---

::: exercise exr:pths-left-unit {level=1}
Cho $p : x = y$. Chứng minh $\mathrm{refl}_x \bullet p = p$ bằng quy nạp đường có gốc theo $p$, và viết đầy đủ trường hợp cơ sở. Sau đó đưa ra các đường $\mathrm{refl}_x \bullet (p \bullet \mathrm{refl}_y) = p$ và $(\mathrm{refl}_x \bullet p) \bullet \mathrm{refl}_y = \mathrm{refl}_x \bullet p$. Nói rõ những bước nào đúng theo định nghĩa.
:::

::: exercise exr:pths-inverse-concat {level=1}
Cho $p : x = y$ và $q : y = z$. Đưa ra một đường $(p \bullet q)^{-1} = q^{-1} \bullet p^{-1}$ bằng quy nạp đường có gốc theo $q$. Trường hợp cơ sở cần đường hiệu chỉnh nào?
:::

::: exercise exr:pths-ap-const {level=1}
Cho $b : B$, và cho $c_b : A \to B$ là ánh xạ hằng với $c_b(x) := b$. Đưa ra một đường $\mathrm{ap}_{c_b}(p) = \mathrm{refl}_b$ với mỗi đường $p$ trong $A$. Khi $p$ là một biến, có phải $\mathrm{ap}_{c_b}(p) \equiv \mathrm{refl}_b$ không?
:::

::: exercise exr:pths-transport-const {level=1}
Cho $P : A \to \mathcal{U}$ là họ hằng với $P(x) := B$, và cho $p : x = y$.

1. Đưa ra một đường $c_p(b) : \mathrm{transport}^P(p, b) = b$ với mỗi $b : B$.
2. Với $f : A \to B$, đưa ra một đường $\mathrm{apd}_f(p) = c_p(f(x)) \bullet \mathrm{ap}_f(p)$.
:::

::: exercise exr:pths-product {level=1}
Cho $a, a' : A$ và $b, b' : B$. Chứng minh $\bigl((a, b) = (a', b')\bigr) \simeq (a = a') \times (b = b')$. Đưa ra hai ánh xạ, hai họ đường, và dữ liệu của @def:idty-equivalence.
:::

::: exercise exr:pths-transport-fixed-end {level=2}
Cho $f : A \to B$, $b : B$, $p : x = y$ trong $A$ và $u : f(x) = b$. Đưa ra một đường $\mathrm{transport}^{z \mapsto f(z) = b}(p, u) = \mathrm{ap}_f(p)^{-1} \bullet u$ theo hai cách: bằng quy nạp theo $p$, và từ phần 1 của @thm:pths-transport-paths cùng với @exr:pths-ap-const.
:::

::: exercise exr:pths-transport-function-value {level=2}
Cho $P, Q : A \to \mathcal{U}$, $p : x = y$, $f : P(x) \to Q(x)$ và $u : P(x)$. Viết $F := \mathrm{transport}^{z \mapsto P(z) \to Q(z)}(p, f)$. Đưa ra một đường $F(p_*(u)) = p_*(f(u))$ theo hai cách: bằng quy nạp theo $p$, và từ @prop:pths-transport-functions cùng với phần 2 của @prop:pths-transport-laws.
:::

::: exercise exr:pths-over-concat {level=2}
Cho $P : A \to \mathcal{U}$, $p : x = y$, $q : y = z$, $u : P(x)$, $v : P(y)$ và $w : P(z)$. Từ $\alpha : u =^P_p v$ và $\beta : v =^P_q w$, hãy dựng một phần tử của $u =^P_{p \bullet q} w$. Tính phần tử bạn dựng khi $p \equiv q \equiv \mathrm{refl}_x$.
:::

::: exercise exr:pths-loop-product {level=2}
Cho $(A, a)$ và $(B, b)$ là các kiểu có điểm gốc. Chứng minh rằng kiểu các vòng tại $(a, b)$ trong $A \times B$ tương đương với $(a = a) \times (b = b)$. Chỉ ra rằng ánh xạ của bạn chuyển $\mathrm{refl}_{(a, b)}$ thành $(\mathrm{refl}_a, \mathrm{refl}_b)$ theo định nghĩa, và rằng nó chuyển kết quả nối hai vòng thành cặp gồm hai kết quả nối tương ứng, sai khác một đường.
:::

::: exercise exr:pths-list-codes {level=2}
Cho $A : \mathcal{U}$. Kiểu $\mathrm{List}(A)$ có các hàm tạo $\mathrm{nil}$ và $\mathrm{cons} : A \to \mathrm{List}(A) \to \mathrm{List}(A)$, và phép đệ quy trên các danh sách. Định nghĩa $\mathrm{code} : \mathrm{List}(A) \to \mathrm{List}(A) \to \mathcal{U}$ bởi
$$\mathrm{code}(\mathrm{nil}, \mathrm{nil}) := \mathbf{1}, \qquad \mathrm{code}(\mathrm{cons}(a, l), \mathrm{cons}(a', l')) := (a = a') \times \mathrm{code}(l, l'),$$
và $\mathbf{0}$ trong hai trường hợp hỗn hợp. Đi theo sáu bước của @sec:pths-codes để chứng minh $(l = l') \simeq \mathrm{code}(l, l')$. Kết luận rằng $\mathrm{nil} \ne \mathrm{cons}(a, l)$.
:::

::: exercise exr:pths-omega2-map {level=2}
Cho $(f, f_0) : (A, a) \to (B, b)$ là một ánh xạ bảo toàn điểm gốc.

1. Khi $f_0 \equiv \mathrm{refl}_{f(a)}$, đưa ra một đường $\Omega(f)(q) = \mathrm{ap}_f(q)$ với mỗi vòng $q$.
2. Với mọi $f_0$, đưa ra một đường $\Omega(f)(q \bullet q') = \Omega(f)(q) \bullet \Omega(f)(q')$.
3. Viết đầy đủ hàm của ánh xạ bảo toàn điểm gốc $\Omega^2(f) := \Omega(\Omega(f))$. Chỉ ra rằng nó bảo toàn phép nối: $\Omega^2(f)(\alpha \bullet \alpha') = \Omega^2(f)(\alpha) \bullet \Omega^2(f)(\alpha')$.
:::

::: exercise exr:pths-interchange {level=2}
Cho $p, q, q' : a = b$ và $r, s, s' : b = c$, với các 2-đường $\alpha : p = q$, $\alpha' : q = q'$, $\beta : r = s$ và $\beta' : s = s'$. Đưa ra một đường
$$(\alpha \bullet \alpha') \star (\beta \bullet \beta') = (\alpha \star \beta) \bullet (\alpha' \star \beta').$$
Đây là luật hoán đổi của @prop:pths-eckmann-hilton-sets cho các 2-đường, với $\star$ thay cho $\ast$. Dùng quy nạp đường theo cả bốn 2-đường, và tìm dạng tổng quát của phát biểu mà bước cuối cần tới.
:::

::: exercise exr:pths-centralizers {level=2}
Cho một nhóm hữu hạn $G$ tác động lên chính nó bằng phép liên hợp, $g \cdot x := g x g^{-1}$. Chỉ ra rằng nhóm vòng tại $x$ là tâm hóa tử của $x$ (@def:act-centralizer), và liệt kê các nhóm vòng cho $S_3$. Chứng minh rằng tổng của $1 / |C_G(x)|$, với một $x$ lấy từ mỗi lớp liên hợp, bằng $1$. Kiểm tra tổng này cho $S_4$, nhóm có các lớp với số phần tử là $1$, $6$, $3$, $8$ và $6$.
:::

::: exercise exr:pths-interchange-count {level=2 compute=true}
Trên tập $\{0, 1, \ldots, n - 1\}$, đếm các cặp $(\ast, \circ)$ gồm hai phép toán thỏa mãn luật hoán đổi của @prop:pths-eckmann-hilton-sets, trong đó $\ast$ có một đơn vị hai phía và $\circ$ có một đơn vị hai phía. Không giả sử rằng các đơn vị bằng nhau. Tìm số cặp với $n = 2$ bằng tay, và chạy chương trình trong examples/F11/groupoids với $n \le 3$. Giải thích từng số đếm được bằng @prop:pths-eckmann-hilton-sets.
:::

::: exercise exr:pths-pentagon-one {level=3}
Sau phép quy nạp theo $s$, chứng minh của @prop:pths-pentagon có mục tiêu $e = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e)$, với $e := \mathrm{assoc}_{p,q,r}$. Chứng minh mục tiêu này bằng $\mathrm{lu}$ và phần 4 của @prop:pths-ap-laws, không quy nạp theo $r$. Sau đó giải thích vì sao lần quy nạp thứ nhất cần phát biểu cho mọi $z$ và $s : y = z$, chứ không phải cho một $s$ cố định.
:::

::: exercise exr:pths-lean-eckmann-hilton {level=2 lean=true}
Trong Lean, cho hai phép toán $m_1$ và $m_2$ trên một kiểu có các đơn vị $e_1$ và $e_2$, theo nghĩa của `EckmannHilton.IsUnital`, và thỏa mãn luật hoán đổi. Chứng minh rằng $m_2$ có tính giao hoán. Nói rõ các đơn vị cần những giả thiết nào. Vì sao $e_1 = e_2$ không nằm trong số đó, và định lý nào của Mathlib chứng minh nó?

```lean
example {X : Type} (m₁ m₂ : X → X → X) (e₁ e₂ : X)
    (h₁ : EckmannHilton.IsUnital m₁ e₁) (h₂ : EckmannHilton.IsUnital m₂ e₂)
    (distrib : ∀ a b c d, m₁ (m₂ a b) (m₂ c d) = m₂ (m₁ a c) (m₁ b d)) :
    ∀ a b, m₂ a b = m₂ b a := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao ở đây $p \bullet \mathrm{refl} \equiv p$ đúng theo định nghĩa còn $\mathrm{refl} \bullet p \equiv p$ thì không. Lựa chọn nào trong định nghĩa quyết định điều này, và với lựa chọn kia thì điều gì sẽ thay đổi?
- Một đồng luân $f \sim g$ và một đường $f = g$ đều nói rằng hai hàm khớp nhau. Hãy thảo luận xem mỗi thứ cho bạn điều gì, và vì sao chương này tách riêng chúng.
- Lập luận Eckmann-Hilton cần hai chiều. Dùng hai đồng xu trên mặt bàn, giải thích vì sao hai vòng trên một đường thẳng không thể vượt qua nhau, còn hai đĩa trong một hình vuông thì có thể.
- *Dạy lại cho người khác.* Giải thích phương pháp mã hóa và giải mã trên bảng đen với ví dụ $2 \ne 3$. Viết sáu bước, và cho thấy mỗi bước tính toán ở chỗ nào.
- Dự án: Mở rộng chương trình trong examples/F11/groupoids cho tác động của $S_4$ lên sáu tập con có hai phần tử của $\{1, 2, 3, 4\}$. Vẽ grupoit tác động như trong @fig:pths-action, ghi cấp của mỗi nhóm vòng, và kiểm tra tổng trong @prop:pths-action-groupoid phần 4.
