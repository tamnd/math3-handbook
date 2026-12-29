---
title: "Bài tập"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/exercises.md
source_hash: "97ae9302"
translator: agent
reviewed_by: ""
---

::: exercise exr:hfib-constant-map {level=1}
Cho $(A, a_0)$ và $(B, b_0)$ là các kiểu có điểm gốc, và cho $c : A \to B$ là ánh xạ hằng với giá trị $b_0$. Chứng minh $\mathrm{fib}_c(b_0) \simeq A \times \Omega(B, b_0)$.
:::

::: exercise exr:hfib-point-fibre {level=1}
Cho $(A, a_0)$ là một kiểu có điểm gốc và $\hat a_0 : \mathbf{1} \to A$ là ánh xạ với giá trị $a_0$. Chứng minh $\mathrm{fib}_{\hat a_0}(a_0) \simeq \Omega(A, a_0)$. @thm:hfib-long-exact nói gì về ánh xạ này?
:::

::: exercise exr:hfib-circle-route {level=1}
Dùng @thm:hfib-coverings và $\pi_1(S^1) \cong \mathbb{Z}$. Chứng minh rằng một tác động của $\mathbb{Z}$ lên một tập hợp $X$ cũng chính là một tương đương $X \simeq X$, đó là tác động của $1$. Từ đó tìm lại ba lớp của @ex:hfib-circle-three.
:::

::: exercise exr:hfib-loop-h-space {level=1}
Cho $(A, a_0)$ là một kiểu có điểm gốc. Chứng minh rằng $\Omega(A, a_0)$ với $\mu(p, q) := p \bullet q$ và phần tử đơn vị $\mathrm{refl}$ là một H-không gian. Các phép tịnh tiến của nó có là tương đương không?
:::

::: exercise exr:hfib-and {level=2}
Chứng minh rằng $\mathbf{2}$ với $\mu(x, y) := x \wedge y$ và phần tử đơn vị $1_{\mathbf{2}}$ là một H-không gian, và rằng phép tịnh tiến bởi $0_{\mathbf{2}}$ không phải là một tương đương. Giả thiết nào của @prop:hfib-translations không đúng ở đây?
:::

::: exercise exr:hfib-xor-double {level=2}
Cho $H$ là họ của @ex:hfib-xor trên $\Sigma \mathbf{2}$, và cho $\varphi : S^1 \simeq \Sigma \mathbf{2}$ là tương đương của @thm:hits-circle-suspension. Chứng minh $H \circ \varphi = \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$, họ của @ex:scir-double. Sau đó chứng minh $\mathbf{2} * \mathbf{2} \simeq S^1$ theo hai cách: bằng @ex:scir-double, và bằng @prop:hits-join-two.
:::

::: exercise exr:hfib-commutative {level=2}
Cho $(A, e, \mu, l, r)$ là một H-không gian. Chứng minh rằng $\pi_1(A, e)$ giao hoán. Gợi ý: với các vòng $p$ và $q$ tại $e$, so sánh vòng $\mathrm{ap}_\mu(\mathrm{pair}^=(p, q))$ với $p \bullet q$ và với $q \bullet p$, nhờ $l$ và $r$.
:::

::: exercise exr:hfib-surjective {level=2}
Cho $f : E \to B$ là một ánh xạ bảo toàn điểm gốc có thớ trên điểm gốc là $0$-liên thông. Chứng minh rằng $\pi_1(f)$ là toàn ánh.
:::

::: exercise exr:hfib-connecting {level=2}
Chỉ dùng dãy khớp dài của $S^1 \to E \to S^2$ và sự kiện $E$ là $2$-liên thông (@thm:hfib-hopf, các phần 1 và 2). Chứng minh rằng $\pi_1(S^2)$ tầm thường và rằng $\partial_1 : \pi_2(S^2) \to \pi_1(\mathrm{fib}_p(\mathrm{N}))$ là một đẳng cấu. Vì sao ở đây ánh xạ $\partial_0$ không cho thông tin nào?
:::

::: exercise exr:hfib-truncated-product {level=2}
Chứng minh rằng $\pi_n(S^2, \mathrm{N})$ và $\pi_n(S^3 \times \lVert S^2 \rVert_2)$ đẳng cấu với mỗi $n \ge 1$, với điểm gốc $(\mathrm{N}, \lvert \mathrm{N} \rvert_2)$. Dùng @cor:trnc-homotopy-groups, @cor:hfib-sphere-groups và @exr:scir-product-groups.
:::

::: exercise exr:hfib-torus {level=2}
Cho $T := S^1 \times S^1$, với điểm gốc $t_0 := (\mathrm{base}, \mathrm{base})$, và cho $U$ là phủ phổ dụng của nó trong @prop:hfib-universal. Chứng minh $U(t_0) \simeq \mathbb{Z} \times \mathbb{Z}$, và chứng minh rằng $\sum_t U(t)$ co rút được.
:::

::: exercise exr:hfib-count {level=2 compute=true}
Dùng @thm:act-burnside, tính bằng tay số lớp liên hợp của $S_3$, và số quỹ đạo của $S_3$ trên các cặp $(\sigma, \tau)$ dưới tác động $f \cdot (\sigma, \tau) := (f \sigma f^{-1}, f \tau f^{-1})$. Sau đó đếm các cặp sinh ra một nhóm con bắc cầu. So sánh với các số $3$, $11$ và $26$ của chương trình trong `examples/F11/coverings`.
:::

::: exercise exr:hfib-hopf-identity {level=2 compute=true}
Kiểm tra @eq:hfib-hopf-identity bằng tay. Tìm mọi điểm của $S^3$ trên $(0, 1)$, và trên $(1, 0)$. Sau đó chạy bài kiểm thử của chương trình trong `examples/F11/coverings` kiểm tra đẳng thức này tại các điểm ngẫu nhiên.
:::

::: exercise exr:hfib-lean-identity {level=2 lean=true}
Chứng minh đẳng thức này trong Lean, và nói vì sao nó chỉ ra rằng ánh xạ đưa $S^3$ tới $S^2$.

```lean
import Mathlib.Analysis.Complex.Basic

open Complex ComplexConjugate

theorem hopf_identity (z w : ℂ) :
    normSq (2 * z * conj w) + (normSq z - normSq w) ^ 2 =
      (normSq z + normSq w) ^ 2 := by
  sorry
```
:::

::: exercise exr:hfib-not-equivalent {level=3}
Bài tập này nói về các không gian, với các công cụ của G5. Trong tôpô, $\mathbb{C}P^\infty$ có $\pi_2 \cong \mathbb{Z}$ và không có nhóm đồng luân không tầm thường nào khác, giống như kiểu $\lVert S^2 \rVert_2$. Vậy các không gian $S^2$ và $S^3 \times \mathbb{C}P^\infty$ có các nhóm đồng luân đẳng cấu. Chứng minh rằng chúng không tương đương đồng luân, bằng đồng điều của chúng ở bậc $4$.
:::

::: exercise exr:hfib-two-torsors {level=3}
Cho $B := \sum_{X : \mathcal{U}_0} \lVert X \simeq \mathbf{2} \rVert_{-1}$, với điểm gốc $(\mathbf{2}, \lvert \mathrm{id} \rvert_{-1})$. Chứng minh rằng $B$ là $0$-liên thông và rằng $\Omega(B) \simeq \mathbf{2}$. Sau đó chứng minh rằng họ $(X, s) \mapsto X$ có không gian toàn phần co rút được. Đó là phủ nào trong @prop:hfib-universal?
:::

::: exercise exr:hfib-subgroups {level=3 compute=true}
Chứng minh rằng nhóm tự do trên hai chữ cái có đúng $13$ nhóm con có chỉ số $3$. Dùng các phủ ba lá của hình số tám với một điểm đã chọn trong thớ, và $26$ cặp của @exr:hfib-count. So sánh với phép đếm của @prop:covr-hall-count và với chương trình.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một họ tập hợp trên đường tròn là một tập hợp với một song ánh. Dùng @fig:hfib-coverings.
- Sự phân loại cổ điển các phủ cần các điều kiện địa phương trên không gian, còn @thm:hfib-coverings không cần điều kiện nào. Hãy thảo luận xem các điều kiện đó làm gì trong tôpô.
- *Dạy lại cho người khác.* Hãy cho xem @fig:hfib-rings và giải thích vì sao hai vòng tròn bất kỳ móc vào nhau một lần. Sau đó nói lý thuyết kiểu chứng minh điều gì và không chứng minh điều gì về các vòng tròn này.
- Dự án: Mở rộng chương trình trong `examples/F11/coverings` cho bốn lá. Hãy đếm các phủ bốn lá của hình số tám, và các nhóm con có chỉ số $4$ của nhóm tự do.
