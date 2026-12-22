---
title: Bài tập
source: content/F7-type-theory/11-identity-types/exercises.md
source_hash: "eb2ee2ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:idty-j-type {level=1}
Hãy viết kiểu của hằng J của @def:idty-j với $A = \mathbb{N}$ và động cơ $C\,x\,y\,p = \mathrm{Id}_{\mathbb{N}}(y, x)$. Trường hợp cơ sở $c$ phải là một hạng thức của kiểu nào?
:::

::: exercise exr:idty-sym {level=1}
Hãy chứng minh tính đối xứng bằng quy nạp đường một lần nữa, với dạng có gốc của J và điểm gốc $x$. Hãy cho động cơ và trường hợp cơ sở, và kiểm tra rằng $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$ cũng đúng với định nghĩa này.
:::

::: exercise exr:idty-transport-refl {level=1}
Hãy chứng minh rằng $\mathrm{transport}^P(\mathrm{refl}_a, u) \equiv u$ với mỗi họ $P$ và mỗi $u : P\,a$. Bước này dùng quy tắc nào của Mục 11.2?
:::

::: exercise exr:idty-ap-refl {level=1}
Hãy chứng minh rằng $\mathrm{ap}_{\mathrm{id}}(p) = p$ với mỗi đường $p : \mathrm{Id}_A(x, y)$, bằng quy nạp đường. Phương trình này có đúng theo $\equiv$ khi $p$ là một biến không?
:::

::: exercise exr:idty-assoc {level=2}
Hãy định nghĩa $\mathrm{trans}$ bằng quy nạp trên đường thứ nhất của nó, sao cho $\mathrm{trans}(\mathrm{refl}_x, q) \equiv q$, và chứng minh tính kết hợp cho định nghĩa này.
:::

::: exercise exr:idty-ap-trans {level=2}
Hãy chứng minh $\mathrm{ap}_f(\mathrm{trans}(p, q)) = \mathrm{trans}(\mathrm{ap}_f(p), \mathrm{ap}_f(q))$ bằng quy nạp trên $p$ thay cho $q$, với $\mathrm{trans}$ như trong @prop:idty-trans. Điều gì sai trong trường hợp cơ sở, và bạn sửa nó thế nào?
:::

::: exercise exr:idty-k-uip {level=2}
Hãy chứng minh rằng tiên đề K cho $A$ kéo theo $\mathrm{Id}(p, \mathrm{refl}_x)$ đúng với mỗi vòng $p : \mathrm{Id}_A(x, x)$. Sau đó hãy suy ra UIP cho $A$ từ sự kiện này, không dùng K.
:::

::: exercise exr:idty-contr-prop {level=2}
Hãy chứng minh rằng một kiểu co rút được là một mệnh đề: từ $\mathrm{isContr}(A)$, hãy dựng một hạng thức của $\mathrm{isProp}(A)$.
:::

::: exercise exr:idty-groupoid-left {level=3}
Cho $\mathrm{trans}'$ là phép bắc cầu của @exr:idty-assoc, định nghĩa bằng quy nạp trên đường thứ nhất. Hãy chứng minh mọi luật của @thm:idty-groupoid cho $\mathrm{trans}'$. Giờ luật nào đúng theo $\equiv$? Sau đó hãy chứng minh $\mathrm{trans}(p, q) = \mathrm{trans}'(p, q)$ với mọi $p$ và $q$.
:::

::: exercise exr:idty-loops {level=3}
Hãy chứng minh @thm:idty-k-uip ở dạng tại một điểm: với $x : A$, tiên đề K đúng tại $x$ với mọi họ khi và chỉ khi mỗi vòng tại $x$ bằng $\mathrm{refl}_x$. Hãy chứng minh thêm rằng UIP cho $A$ suy ra được nếu điều này đúng tại mọi điểm.
:::

::: exercise exr:idty-bool-equivs-tt {level=3}
Hãy chứng minh @prop:idty-bool-equivs trong lý thuyết kiểu, với $\mathrm{Bool} \simeq \mathrm{Bool}$ như trong @def:idty-equivalence và với tính ngoại diên của hàm. Hãy nói bạn dùng ở đâu sự kiện $\mathrm{biinv}(f)$ là một mệnh đề.
:::

::: exercise exr:idty-not-lean-general {level=3 lean=true}
Hãy tổng quát hóa @thm:idty-not-lean: cho `α : Type` có một tương đương `e : α ≃ α` với `e ≠ Equiv.refl α`, và cho `ua` thỏa mãn `Equiv.cast (ua e) = e` với mọi `e`. Hãy chứng minh `False`, trên giấy và trong Lean.
:::

::: lean exr:idty-not-lean-general
:::

::: exercise exr:idty-groupoid-interpretation {level=4}
Hãy đọc [@hofmann1998]. Với một kiểu đóng được diễn giải thành một grupoit $G$, hãy viết diễn giải của $\mathrm{Id}$, của $\mathrm{refl}$ và của J, và kiểm tra quy tắc tính toán của J. Sau đó hãy chứng minh rằng UIP không đúng với vũ trụ.
:::

::: exercise exr:idty-hott-paths {level=4}
Cho $p : \mathrm{Id}_A(a, b)$ và $c : A$, và cho $q$ là một đường của $\mathrm{Id}_A(c, a)$, của $\mathrm{Id}_A(a, c)$ và của $\mathrm{Id}_A(a, a)$ trong ba trường hợp. Hãy chứng minh ba đường $\mathrm{transport}^{\lambda x.\,\mathrm{Id}(c, x)}(p, q) = \mathrm{trans}(q, p)$, $\mathrm{transport}^{\lambda x.\,\mathrm{Id}(x, c)}(p, q) = \mathrm{trans}(\mathrm{sym}(p), q)$ và $\mathrm{transport}^{\lambda x.\,\mathrm{Id}(x, x)}(p, q) = \mathrm{trans}(\mathrm{sym}(p), \mathrm{trans}(q, p))$. Hãy so sánh với Mục 2.11 của [@hottbook2013].
:::

::: exercise exr:idty-compute-laws {level=2 compute=true}
Hãy chạy `idty -laws`, và giải thích vì sao vết của `trans_refl` bắt đầu bằng `δ trans` còn các vết khác bắt đầu bằng hai bước β. Sau đó hãy kiểm tra quy tắc tính toán của `sym` như một định lý: kiểm tra hạng thức `λ(α : Type). λ(x : α). Id.refl (Id α x x) (Id.refl α x)` với kiểu `Π(α : Type). Π(x : α). Id (Id α x x) (sym α x x (Id.refl α x)) (Id.refl α x)` bằng `idty -check` và `-type`, và đọc vết.
:::

::: exercise exr:idty-compute-whnf {level=2 compute=true}
Với `idty -whnf`, hãy tính `transport Nat (λ(n : Nat). Id Nat n n) 2 2 (Id.refl Nat 2) (Id.refl Nat 2)`, `trans Nat 1 1 1 (Id.refl Nat 1) (Id.refl Nat 1)` và `ap Nat Bool (λ(n : Nat). Bool.true) 3 3 (Id.refl Nat 3)`. Hãy đếm số bước của mỗi phép tính, và nói vì sao kết quả cuối cùng vẫn chứa một β-redex.
:::

::: exercise exr:idty-lean-transport {level=2 lean=true}
Trong Lean, hãy định nghĩa `transport P h u` bằng `Eq.rec` với động cơ `fun x _ => P x`. Hãy chứng minh `transport P rfl u = u` bằng `rfl`, chứng minh luật thứ hai của @prop:idty-transport, và chứng minh rằng `transport P h u = h ▸ u` đúng bằng `rfl`.
:::

::: lean exr:idty-lean-transport
:::

::: exercise exr:idty-lean-bool {level=2 lean=true}
Trong Lean, hãy dùng `Equiv.ext` và định lý `bool_equivs` của Mục 11.7 để chứng minh `e.trans e = Equiv.refl Bool` với mỗi `e : Bool ≃ Bool`. Điều này nói gì về hai vòng của @fig:idty-bool?
:::

::: lean exr:idty-lean-bool
:::
