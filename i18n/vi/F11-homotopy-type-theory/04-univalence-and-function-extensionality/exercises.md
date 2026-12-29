---
title: "Bài tập"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/exercises.md
source_hash: "72425117"
translator: agent
reviewed_by: ""
---

::: exercise exr:uafe-ua-id {level=1}
Gọi $((g, \eta), (h, \varepsilon))$ là dữ liệu mà tiên đề cung cấp cho $\mathrm{idtoeqv} : (A = A) \to (A \simeq A)$. Giả sử ta đã định nghĩa $\mathrm{ua}$ là nghịch đảo phải $h$ chứ không phải là $g$. Hãy đưa ra một đường $h(\mathrm{id}_A) = \mathrm{refl}_A$. Dùng đồng luân $\gamma : g \sim h$ của @lem:eqvt-biinv-inverse.
:::

::: exercise exr:uafe-ua-inverse {level=1}
Với $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$, gọi $(g, \eta, \varepsilon')$ là nghịch đảo của phần 1 của @lem:eqvt-biinv-inverse, và đặt $e^{-1} := (g, ((f, \varepsilon'), (f, \eta))) : B \simeq A$.

1. Hãy đưa ra một đường $\mathrm{id}_A^{-1} = \mathrm{id}_A$ trong $A \simeq A$.
2. Hãy đưa ra một đường $\mathrm{idtoeqv}(p^{-1}) = \mathrm{idtoeqv}(p)^{-1}$ với mỗi $p : A = B$.
3. Hãy đưa ra một đường $\mathrm{ua}(e^{-1}) = \mathrm{ua}(e)^{-1}$.
:::

::: exercise exr:uafe-transport-maps {level=1}
Cho $f : \mathbf{2} \to \mathbf{2}$. Chứng minh rằng $\mathrm{transport}^{X \mapsto (X \to X)}(\mathrm{ua}(\mathrm{exch}), f)$ bằng $\mathrm{exch} \circ f \circ \mathrm{exch}$. Hãy tính kết quả cho mỗi ánh xạ trong bốn ánh xạ $\mathbf{2} \to \mathbf{2}$.
:::

::: exercise exr:uafe-zero-one {level=1}
1. Cho $C$ là một họ trên $\mathbf{0}$. Chứng minh rằng $\prod_{x : \mathbf{0}} C(x)$ co rút được.
2. Cho $A$ là một kiểu. Chứng minh rằng $A \to \mathbf{1}$ co rút được.
:::

::: exercise exr:uafe-two-maps {level=1}
Cho $A$ là một kiểu. Chứng minh $(\mathbf{2} \to A) \simeq A \times A$. Hãy nói rõ hợp thành nào cần @thm:uafe-funext.
:::

::: exercise exr:uafe-fin3-loops {level=2}
Chứng minh rằng mỗi $p : \mathrm{Fin}(3) = \mathrm{Fin}(3)$ trong $\mathcal{U}_0$ bằng $\mathrm{ua}(\sigma)$ với một trong sáu hoán vị $\sigma$ của @ex:uafe-fin3. Cùng với ví dụ đó, điều này chỉ ra rằng $\mathrm{Fin}(3) = \mathrm{Fin}(3)$ có đúng sáu phần tử, sai khác các đường.
:::

::: exercise exr:uafe-weak-from-pointwise {level=2}
Giả sử với mọi $A$, mọi họ $P$ trên $A$ và mọi $f, g : \prod_{x : A} P(x)$, ta có một ánh xạ $(f \sim g) \to (f = g)$, không kèm luật nào. Chứng minh tính ngoại diên yếu của hàm, tức là phát biểu của @thm:uafe-weak-funext. Sau đó dùng chứng minh của @thm:uafe-funext để giải thích vì sao ánh xạ này cho tính ngoại diên của hàm ở dạng đầy đủ.
:::

::: exercise exr:uafe-function-types {level=2}
Cho $A \simeq A'$ và $B \simeq B'$, với cả bốn kiểu trong $\mathcal{U}$. Chứng minh $(A \to B) \simeq (A' \to B')$ hai lần: một lần bằng quy nạp tương đương, và một lần với tính ngoại diên của hàm mà không dùng $\mathrm{ua}$.
:::

::: exercise exr:uafe-w-nat {level=2}
Hãy thêm các kiểu W của F7 (@def:indt-w-type) vào các quy tắc. Cho $W$ là kiểu W với các nhãn $\mathbf{2}$ và các kiểu nhánh $B(0_{\mathbf{2}}) := \mathbf{0}$ và $B(1_{\mathbf{2}}) := \mathbf{1}$. Chứng minh $W \simeq \mathbb{N}$. Hãy nói rõ bạn dùng tính ngoại diên của hàm ở bước nào, và so sánh với @prop:indt-nat-w.
:::

::: exercise exr:uafe-sigma-to-a {level=2}
Cho $A : \mathcal{U}$. Chứng minh rằng $\sum_{X : \mathcal{U}} (X \simeq A)$ co rút được.
:::

::: exercise exr:uafe-natural-endo {level=2}
Cho $g : \prod_{X : \mathcal{U}_0} (X \to X)$. Chứng minh rằng $g(\mathbf{2})(\mathrm{exch}(b)) = \mathrm{exch}(g(\mathbf{2})(b))$ với mỗi $b : \mathbf{2}$. Từ đó kết luận rằng $g(\mathbf{2})$ bằng $\mathrm{id}_{\mathbf{2}}$ hoặc bằng $\mathrm{exch}$.
:::

::: exercise exr:uafe-monoids {level=2}
Một cấu trúc vị nhóm trên $X$ là một phần tử của
$$ \mathrm{Mon}(X) := \sum_{m : X \to X \to X} \ \sum_{u : X} \mathrm{Laws}(m, u), $$
trong đó $\mathrm{Laws}(m, u)$ là tích của ba kiểu $\prod_{x} (m(u, x) = x)$, $\prod_{x} (m(x, u) = x)$ và $\prod_{x, y, z} (m(m(x, y), z) = m(x, m(y, z)))$. Cho $l$ và $l'$ là các chứng minh của các luật cho $(\mathrm{and}, 1_{\mathbf{2}})$ và cho $(\mathrm{or}, 0_{\mathbf{2}})$. Chứng minh $(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}}, l) = (\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}}, l')$ trong $\sum_{X : \mathcal{U}_0} \mathrm{Mon}(X)$.
:::

::: exercise exr:uafe-count-maps {level=2 compute=true}
Hãy đếm các ánh xạ $f : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ theo cỡ $k$ của thớ trên $1$. Sau đó coi $f$ và $f \circ \sigma$ là cùng loại với mỗi hoán vị $\sigma$ của $\mathrm{Fin}(3)$. Có bao nhiêu lớp? Với mỗi lớp, hãy đếm các hoán vị $\sigma$ với $f \circ \sigma = f$, rồi cộng các nghịch đảo của các số đếm này. So sánh tổng đó với $2^3 / 3!$.
:::

::: exercise exr:uafe-lean-group {level=2 lean=true}
Trong Lean, `Equiv.group` chuyển một cấu trúc nhóm dọc theo một tương đương. Cho `e : α ≃ β` và cho `β` là một nhóm. Chứng minh rằng `e` biến tích trên `α`, có được nhờ phép chuyển này, thành tích trên `β`. Sau đó hãy nói rõ những phát biểu nào về nhóm mới bạn có ngay, và những phát biểu nào bạn phải tự chuyển. Ở đây tiên đề đơn trị sẽ cho điều gì?

```lean
example {α β : Type} [Group β] (e : α ≃ β) :
    letI := e.group
    ∀ x y : α, e (x * y) = e x * e y := by
  sorry
```
:::

::: exercise exr:uafe-induction-gives-ua {level=3}
Cho $\mathcal{U}$ là một vũ trụ, và bỏ tiên đề đơn trị cho nó.

1. Giả sử kết luận của @thm:uafe-equivalence-induction đúng cho $\mathcal{U}$, với mỗi $A$ và mỗi họ $P$. Chứng minh rằng $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ là một tương đương với mọi $A, B : \mathcal{U}$.
2. Chỉ giả sử rằng $\sum_{B : \mathcal{U}} (A \simeq B)$ co rút được với mỗi $A : \mathcal{U}$. Chứng minh cùng kết luận đó.
:::

::: exercise exr:uafe-lem-exch {level=3}
Giả sử $P + \neg P$ có một phần tử với mỗi $P : \mathcal{U}_0$ mà trong đó hai phần tử bất kỳ đều bằng nhau. Hãy dựng $g : \prod_{X : \mathcal{U}_0} (X \to X)$ với $g(\mathbf{2}) = \mathrm{exch}$. Gợi ý: với mỗi $X$, dùng giả thiết để quyết định xem $\sum_{f : X \to X} \prod_{x : X} \neg(f(x) = x)$ có co rút được hay không.
:::

## Cùng trao đổi

- Trong lý thuyết tập hợp, “$\{0, 1\} = \{0, 1\}$” không có nội dung nào ngoài việc nó đúng. Hãy giải thích cho một người bạn hai phần tử của $\mathbf{2} = \mathbf{2}$ là gì, và vì sao các quy tắc của Chương 1 không cho phần tử thứ hai nào.
- @sec:uafe-funext chứng minh tính ngoại diên của hàm mà không dùng chính nó. Hãy thảo luận cách kiểm tra một khẳng định như thế: chứng minh trích dẫn những kết quả nào, và điều gì có thể sai?
- Một tương đương mang dữ liệu, nhưng “$f$ là một tương đương” thì không. Hãy thảo luận vì sao kiểu của các nghịch đảo kèm hai đồng luân không qua được phép thử này, và luật nửa liên hợp thêm điều gì.
- *Dạy lại cho người khác.* Hãy giải thích trên bảng cách phép “và” trở thành phép “hoặc” dọc theo phép đổi chỗ. Viết hai bảng, ánh xạ $T_e$ của @sec:uafe-structure, và phép kiểm tra duy nhất tại ánh xạ đồng nhất.
- Dự án: Mở rộng chương trình trong `examples/F11/univalence` cho các cấu trúc nhóm trên $\mathrm{Fin}(4)$. Chuyển phép cộng của $\mathbb{Z}/4$ dọc theo mỗi hoán vị trong $24$ hoán vị, và đếm các bảng khác nhau mà bạn thu được. So sánh số đếm được với $24$ chia cho số tự đẳng cấu của $\mathbb{Z}/4$.
