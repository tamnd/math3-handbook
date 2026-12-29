---
title: "Bài tập"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/exercises.md
source_hash: "eca731ef"
translator: agent
reviewed_by: ""
---

::: exercise exr:scir-wind-example {level=1 compute=true}
Viết $3 := \mathrm{pos}(2)$ và $-5 := \mathrm{neg}(4)$. Tính $\mathrm{wind}(\mathrm{loop}^{3} \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop})$ bằng phần 3 của @prop:scir-winding và @eq:scir-add. Sau đó kiểm tra kết quả của bạn bằng chuyến đi của phần 4 của @prop:scir-winding, và bằng chương trình trong `examples/F11/winding`.
:::

::: exercise exr:scir-product-groups {level=2}
Cho $(A, a)$ và $(B, b)$ là các kiểu có điểm gốc và $k \ge 1$.

1. Chứng minh $\lVert X \times Y \rVert_0 \simeq \lVert X \rVert_0 \times \lVert Y \rVert_0$ với mọi kiểu $X$ và $Y$.
2. Chứng minh $\pi_k(A \times B, (a, b)) \cong \pi_k(A, a) \times \pi_k(B, b)$ dưới dạng các nhóm. Hãy dùng hai phép chiếu, phần 5 của @prop:scir-groups và @exr:pths-loop-product.
3. Tính các nhóm đồng luân của $S^1 \times S^1$ tại $(\mathrm{base}, \mathrm{base})$, và so sánh với @cor:fgrp-torus của G5.
:::

::: exercise exr:scir-set-groups {level=1}
Cho $A$ là một tập hợp và $a : A$. Chứng minh từ @def:scir-homotopy-group rằng $\pi_k(A, a)$ tầm thường với mỗi $k \ge 1$. Sau đó chứng minh rằng $\pi_1(\mathcal{U}_0, \mathbf{2})$ có hai phần tử khác nhau. Giả thiết nào của phần thứ nhất không đúng với $\mathcal{U}_0$?
:::

::: exercise exr:scir-degree-product {level=2}
Định nghĩa số đối của một số nguyên bằng $-\mathrm{zero} := \mathrm{zero}$, $-\mathrm{pos}(n) := \mathrm{neg}(n)$ và $-\mathrm{neg}(n) := \mathrm{pos}(n)$. Định nghĩa tích bằng đệ quy theo đối số thứ hai:
$$ \begin{aligned} z \cdot \mathrm{zero} &:= \mathrm{zero}, & z \cdot \mathrm{pos}(0) &:= z, & z \cdot \mathrm{pos}(n+1) &:= z \cdot \mathrm{pos}(n) + z, \\ & & z \cdot \mathrm{neg}(0) &:= -z, & z \cdot \mathrm{neg}(n+1) &:= z \cdot \mathrm{neg}(n) + (-z) . \end{aligned} $$

1. Với một vòng $p$, chứng minh $p^{-z} = (p^z)^{-1}$ và $(p^z)^w = p^{z \cdot w}$.
2. Cho $f, g : S^1 \to S^1$ với $f(\mathrm{base}) \equiv \mathrm{base}$ và $g(\mathrm{base}) \equiv \mathrm{base}$. Chứng minh $\deg(g \circ f) = \deg(g) \cdot \deg(f)$.
3. Tính $\deg(m_3 \circ m_2)$ cho các ánh xạ của @ex:scir-degrees.
:::

::: exercise exr:scir-double-circle {level=2}
Cho $\mathrm{exch} : \mathbf{2} \to \mathbf{2}$ là phép đổi chỗ. Chứng minh $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch}) \simeq S^1$. Hãy so sánh các ánh xạ đi ra từ hai vế bằng @cor:hits-yoneda-data, và dùng @thm:hits-circle-suspension. Điều này hoàn tất @ex:scir-double.
:::

::: exercise exr:scir-cyclic {level=2}
Cho $n \ge 1$, và cho $c : \mathrm{Fin}(n) \simeq \mathrm{Fin}(n)$ là phép dịch vòng, đưa mỗi phần tử tới phần tử tiếp theo và đưa phần tử cuối cùng tới phần tử đầu tiên. Chứng minh rằng không gian toàn phần của $P_{(\mathrm{Fin}(n), c)}$ tương đương với $S^1$. Vẽ không gian toàn phần với $n = 4$. Điều gì thay đổi nếu $c$ là một hoán vị có hai chu trình?
:::

::: exercise exr:scir-auto {level=3}
Chứng minh $(S^1 \simeq S^1) \simeq S^1 + S^1$. Hãy dùng @thm:scir-self-maps, và chỉ ra rằng ánh xạ có dữ liệu $(x, d)$ là một tương đương khi và chỉ khi $d = 1$ hoặc $d = -1$. Bạn được phép dùng sự kiện rằng $d \cdot z = 1$ trong $\mathbb{Z}$ buộc $d = 1$ hoặc $d = -1$.
:::

::: exercise exr:scir-pi-loops {level=2}
Chứng minh $\prod_{x : S^1} (x = x) \simeq \mathbb{Z}$. Mô tả lát cắt ứng với số nguyên $1$.
:::

::: exercise exr:scir-sphere-maps {level=2}
Cho $S^2 := \Sigma S^1$, với điểm gốc $\mathrm{N}$. Chứng minh rằng kiểu $S^2 \to_\bullet (S^1, \mathrm{base})$ của các ánh xạ bảo toàn điểm gốc co rút được. Điều này tính nhóm đồng luân nào của $S^1$?
:::

::: exercise exr:scir-not-retract {level=2}
Cho $A$ là một kiểu với các ánh xạ $s : S^1 \to A$ và $r : A \to S^1$ và một đồng luân $r \circ s \sim \mathrm{id}_{S^1}$.

1. Chứng minh rằng $A$ không co rút được.
2. Chứng minh rằng $A$ không phải là một tập hợp.
3. Chỉ ra rằng $S^1$ là một cái co rút của $S^1 \times S^1$. Vì sao điều này phù hợp với các phần 1 và 2?
:::

::: exercise exr:scir-figure-eight {level=2 compute=true}
Cho $t_a$ và $t_b$ là các chuyển vị của $\mathrm{Fin}(3)$ lần lượt đổi chỗ hai phần tử đầu và đổi chỗ hai phần tử cuối. Dựng một họ trên $W_{\mathbf{2}}$ với thớ $\mathrm{Fin}(3)$ và với các phép vận chuyển $t_a$ dọc theo $\ell_a$ và $t_b$ dọc theo $\ell_b$. Dùng nó để chứng minh $\ell_a \bullet \ell_b \ne \ell_b \bullet \ell_a$, không dùng @thm:scir-bouquet. Kiểm tra các phép vận chuyển bằng chương trình.
:::

::: exercise exr:scir-count-reduced {level=2 compute=true}
Chứng minh rằng có $4 \cdot 3^{n-1}$ từ rút gọn có độ dài $n \ge 1$ theo các chữ cái $a^{\pm 1}$ và $b^{\pm 1}$. Có bao nhiêu từ như vậy với một kiểu $A$ có $k$ phần tử? Kiểm tra các số $1, 4, 12, 36, 108$ cho các độ dài từ $0$ tới $4$ bằng chương trình.
:::

::: exercise exr:scir-bouquet-suspension {level=2}
Cho $A : \mathcal{U}_i$ là một kiểu bất kỳ.

1. Chứng minh $W_A \simeq \Sigma(A + \mathbf{1})$. Hãy so sánh các ánh xạ đi ra bằng @cor:hits-yoneda-data, và đưa ra một đường từ ảnh của $\mathrm{pt}$ tới $\mathrm{N}$.
2. Suy ra rằng $\Omega(\Sigma \mathrm{Fin}(n+1), \mathrm{N})$ tương đương với các từ rút gọn theo $n$ chữ cái.
3. Trường hợp $n = 1$ là kết quả đã biết nào?
:::

::: exercise exr:scir-random-words {level=2 compute=true}
Ta có thể vẽ một từ theo $\mathrm{loop}$ và $\mathrm{loop}^{-1}$ trong mặt phẳng. Mỗi chữ cái đi một lượt quanh đường tròn đơn vị, ngược chiều hoặc cùng chiều kim đồng hồ, bằng $7$ bước thẳng. Viết một chương trình vẽ $200$ từ ngẫu nhiên theo cách này. Với mỗi từ, so sánh tổng góc quay quanh $0$, chia cho $2\pi$, với số vòng quấn của phần 4 của @prop:scir-winding. Giải thích vì sao chúng trùng nhau.
:::

::: exercise exr:scir-total-contractible {level=3}
Cho $X : \mathcal{U}_0$ và $e : X \simeq X$. Chứng minh rằng không gian toàn phần của $P_{(X, e)}$ co rút được khi và chỉ khi tồn tại thuần túy một đường $(X, e) = (\mathbb{Z}, \mathrm{succ})$ trong $\sum_{Y : \mathcal{U}_0} (Y \simeq Y)$. Sau đó chỉ ra rằng không thể bỏ từ “thuần túy”: không có hàm nào cho một đường như vậy với mỗi $(X, e)$ có không gian toàn phần co rút được.
:::

::: exercise exr:scir-free-hom {level=3}
Cho $A$ có đẳng thức quyết định được, với $\mathrm{red}$ và tích $u \cdot v$ trên $\mathrm{Red}(A)$ như trong @sec:scir-bouquet.

1. Với một từ $v$, gọi $\sigma_v$ là ánh xạ lần lượt áp dụng các ánh xạ $\sigma_x$ cho các chữ cái của nó: $\sigma_\varnothing := \mathrm{id}$ và $\sigma_{v x} := \sigma_x \circ \sigma_v$. Chứng minh $\sigma_{\mathrm{red}(v)}(u) = \sigma_v(u)$ với mỗi từ rút gọn $u$. Suy ra rằng tích có tính kết hợp, không dùng các vòng và không dùng @thm:scir-bouquet.
2. Cho $G$ là một nhóm và $h : A \to G$. Chứng minh rằng có đúng một đồng cấu $H : \mathrm{Red}(A) \to G$ sao cho $H(a^{+}) = h(a)$ với mỗi $a : A$.
3. Phần 3 của @thm:scir-bouquet cũng chứng minh rằng tích có tính kết hợp. Trong mỗi chứng minh, phần việc chính nằm ở đâu?
:::

::: exercise exr:scir-lean {level=2 lean=true}
Mathlib có đường tròn tôpô `AddCircle 1`, một vòng `AddCircle.zsmulLoop` đi $n$ lần quanh nó, và một số vòng quấn `AddCircle.windingNumber` trên nhóm cơ bản của nó. Chứng minh rằng vòng đi lùi ba lần có số vòng quấn $-3$. Sau đó chứng minh rằng số vòng quấn biến một tích của các lớp thành một tổng. So sánh với @prop:scir-winding.

```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

instance : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩

example : AddCircle.windingNumber (x := ((0 : ℝ) : AddCircle (1 : ℝ)))
    (.of (.mk (AddCircle.zsmulLoop 1 0 (-3)))) = -3 := by
  sorry

example (γ δ : FundamentalGroup (AddCircle (1 : ℝ)) ((0 : ℝ) : AddCircle (1 : ℝ))) :
    AddCircle.windingNumber (γ * δ) =
      AddCircle.windingNumber γ + AddCircle.windingNumber δ := by
  sorry
```
:::

## Cùng trao đổi

- Hãy kể cho một người bạn nghe cầu thang xoắn của @fig:scir-spiral đếm số vòng của một chuyến đi quanh một cây cột như thế nào. Hãy nói vì sao cầu thang không có tầng cao nhất và không có tầng thấp nhất.
- Chứng minh trong tôpô của @thm:fgrp-circle cắt một hình vuông thành các hình vuông nhỏ, còn chứng minh của @thm:scir-loops không có bước nào như vậy. Hãy thảo luận xem công việc của chứng minh trong tôpô đã chuyển đi đâu.
- *Dạy lại cho người khác.* Hãy giải thích @thm:scir-bouquet với @fig:scir-tree. Để người nghe đưa ra một từ theo $a$ và $b$, rồi cùng nhau đi theo từ đó trên cây.
- Dự án: Mở rộng chương trình trong `examples/F11/winding` cho một bó gồm $k$ đường tròn với một họ hoán vị của $\mathrm{Fin}(m)$. Hãy đếm các thành phần liên thông của không gian toàn phần, và liệt kê các từ có độ dài nhiều nhất $4$ mà phép vận chuyển dọc theo chúng là ánh xạ đồng nhất.
