---
title: Lời giải
source: content/F7-type-theory/11-identity-types/solutions.md
source_hash: "d0a57805"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:idty-why
1. Đẳng thức $n + 0 = n$. Phép cộng đệ quy theo đối số thứ hai của nó, nên $n + 0$ rút gọn về $n$ bằng một bước ι, và hai vế chuyển đổi được. Hạng thức $0 + n$ bị kẹt khi $n$ là một biến.
2. Động cơ `fun x _ => P x`, động cơ bỏ qua chứng minh và cho ra kiểu của thớ tại `x`.
:::

::: answer chk:idty-rules
1. $C\,x\,y\,p = \mathrm{Id}_A(y, x)$, với trường hợp cơ sở $\lambda x.\,\mathrm{refl}_x$, như trong @prop:idty-symm.
2. Trong `Prop`, hai chứng minh của một đẳng thức sẽ bằng nhau nhờ tính không phân biệt chứng minh trong Lean, và phép khử vào `Type` sẽ cần đến quy tắc của Chương 10. Trong `Type`, hai hạng thức của `Id α x y` có thể khác nhau, như các đường của chương này cần, và `Id.rec.{1}` khử vào `Type` mà không cần quy tắc đặc biệt nào.
:::

::: answer chk:idty-groupoid
1. $\mathrm{trans}(p, \mathrm{refl})$ rút gọn về $p$ nhờ quy tắc tính toán. Hạng thức $\mathrm{trans}(\mathrm{refl}, p)$ bị kẹt, vì hàm khử chờ $p$.
2. Đó là $u$. Bằng quy nạp đường theo $p$, $\mathrm{transport}^{\lambda x.\,B}(p, u) = u$, vì tại $\mathrm{refl}$ cả hai vế đều là $u$.
:::

::: answer chk:idty-uip
1. $\lambda w\,q.\,\Pi p{:}\mathrm{Id}_A(x, w).\,\mathrm{Id}(p, q)$, với điểm gốc $x$.
2. Sáu, một cho mỗi song ánh của một tập có ba phần tử.
:::

::: answer chk:idty-homotopy
1. Tâm là $\star$, hàm tạo duy nhất của $\mathrm{Unit}$. Với mỗi $x : \mathrm{Unit}$, quy nạp theo $x$ đưa đường về $\mathrm{Id}(\star, \star)$, kiểu có hạng thức $\mathrm{refl}_\star$.
2. Tới `true`. Thành phần thứ nhất của nó là $\mathrm{transport}^{\lambda X.\,X}(\mathrm{refl}_{\mathrm{Bool}}, \cdot)$, chính là ánh xạ đồng nhất nhờ quy tắc tính toán.
:::

::: answer chk:idty-lean
1. Giả thiết tại `Equiv.refl Bool` có dạng `Equiv.cast rfl = Equiv.refl Bool`, điều này đúng bằng `rfl`. Không có mâu thuẫn nào suy ra, vì hai vế trùng nhau.
2. Có. Tính đơn trị cũng cho hai phần tử của $\mathrm{Bool} \simeq \mathrm{Bool}$, và làm cho $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ cũng có hai phần tử. Sự xung đột với Lean đến từ `Bool = Bool` nằm trong `Prop`, chứ không đến từ số đếm.
:::

## Lời giải

::: solution exr:idty-j-type
Kiểu đó là
$$ \Pi C{:}(\Pi x\,y{:}\mathbb{N}.\,\mathrm{Id}_{\mathbb{N}}(x, y) \to \mathrm{Type}).\,(\Pi x{:}\mathbb{N}.\,C\,x\,x\,\mathrm{refl}_x) \to \Pi x\,y{:}\mathbb{N}.\,\Pi p{:}\mathrm{Id}_{\mathbb{N}}(x, y).\,C\,x\,y\,p, $$
với $A$ được đặt bằng $\mathbb{N}$. Với động cơ đã cho, $c$ phải là một hạng thức của $\Pi x{:}\mathbb{N}.\,\mathrm{Id}_{\mathbb{N}}(x, x)$, và $\lambda x.\,\mathrm{refl}_x$ là một hạng thức như vậy. Kết quả có kiểu $\Pi x\,y\,p.\,\mathrm{Id}_{\mathbb{N}}(y, x)$, tính đối xứng trên $\mathbb{N}$.
:::

::: solution exr:idty-sym
Cố định $x$. Dạng có gốc cần một động cơ $C\,w\,q$ với $w : A$ và $q : \mathrm{Id}_A(x, w)$. Lấy $C\,w\,q = \mathrm{Id}_A(w, x)$. Trường hợp cơ sở $C\,x\,\mathrm{refl}_x = \mathrm{Id}_A(x, x)$ có hạng thức $\mathrm{refl}_x$. Vậy $\mathrm{sym}(q)$ là hàm khử áp dụng vào $\mathrm{refl}_x$ và $q$, và quy tắc tính toán của dạng có gốc cho $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$. Đây là hạng thức `sym` của `examples/F7/idty`, có phần thân là một lần dùng `Id.rec.{1}`.
:::

::: solution exr:idty-transport-refl
Theo @def:idty-transport, $\mathrm{transport}^P(p, u)$ là quy nạp đường có gốc theo $p$ với động cơ $\lambda y\,p.\,P\,y$ và trường hợp cơ sở $u$. Tại $p = \mathrm{refl}_a$, quy tắc tính toán của dạng có gốc (Mục 11.2) cho ra $u$ ngay lập tức. Trong nhân kiểm tra, đây là vết `δ transport, β, β, β, β, β, β, ι Id.rec` của Mục 11.2: bước δ và sáu bước β mở định nghĩa ra, và bước ι là quy tắc tính toán.
:::

::: solution exr:idty-ap-refl
Dùng quy nạp đường với động cơ $C\,x\,y\,p = \mathrm{Id}(\mathrm{ap}_{\mathrm{id}}(p), p)$. Tại $\mathrm{refl}_x$, quy tắc tính toán cho $\mathrm{ap}_{\mathrm{id}}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$, nên trường hợp cơ sở là $\mathrm{refl}_{\mathrm{refl}_x}$. Với một biến $p$, hạng thức $\mathrm{ap}_{\mathrm{id}}(p)$ bị kẹt, vì J chờ tiền đề chính của nó, nên đẳng thức không đúng theo $\equiv$. Nó cần đến đường.
:::

::: solution exr:idty-assoc
Dùng quy nạp theo $p$ với động cơ $C\,x\,y\,p = \Pi z{:}A.\,\mathrm{Id}_A(y, z) \to \mathrm{Id}_A(x, z)$ và trường hợp cơ sở $\lambda z\,q.\,q$. Vậy $\mathrm{trans}'(\mathrm{refl}_y, q) \equiv q$. Với tính kết hợp, lại dùng quy nạp theo $p$, với $q : \mathrm{Id}_A(y, w)$ và $r : \mathrm{Id}_A(w, z)$ bị buộc trong động cơ, động cơ phát biểu $\mathrm{trans}'(\mathrm{trans}'(p, q), r) = \mathrm{trans}'(p, \mathrm{trans}'(q, r))$ với mọi $w$, $z$, $q$ và $r$. Tại $p = \mathrm{refl}_y$, cả hai vế đều rút gọn về $\mathrm{trans}'(q, r)$, nên $\lambda w\,z\,q\,r.\,\mathrm{refl}_{\mathrm{trans}'(q, r)}$ chứng minh nó. Chứng minh này là ảnh gương của luật 4 trong @thm:idty-groupoid.
:::

::: solution exr:idty-ap-trans
Trong trường hợp cơ sở $p = \mathrm{refl}_x$, mục tiêu là $\mathrm{ap}_f(\mathrm{trans}(\mathrm{refl}_x, q)) = \mathrm{trans}(\mathrm{refl}_{f\,x}, \mathrm{ap}_f(q))$. Không vế nào rút gọn được, vì $\mathrm{trans}$ chỉ tính toán trên đường thứ hai của nó, nên $\mathrm{refl}$ không phải là một chứng minh. Để sửa điều này, gọi $\lambda_q : \mathrm{trans}(\mathrm{refl}, q) = q$ là luật đơn vị trái của @thm:idty-groupoid. Khi đó $\mathrm{ap}$ của hàm $\mathrm{ap}_f$ trên $\lambda_q$ cho một đường từ vế trái tới $\mathrm{ap}_f(q)$, và $\mathrm{sym}(\lambda_{\mathrm{ap}_f(q)})$ đi tiếp tới vế phải. Hợp thành của chúng chứng minh trường hợp cơ sở. Quy nạp theo $q$, như trong @prop:idty-ap, tránh được phần việc này.
:::

::: solution exr:idty-k-uip
Lấy họ $C\,p = \mathrm{Id}(p, \mathrm{refl}_x)$ trên các vòng tại $x$. Trường hợp $C\,\mathrm{refl}_x$ của nó có hạng thức $\mathrm{refl}_{\mathrm{refl}_x}$, nên K cho $\Pi p.\,\mathrm{Id}(p, \mathrm{refl}_x)$. Với UIP, cho $p, q : \mathrm{Id}_A(x, y)$. Bằng quy nạp có gốc theo $q$ với điểm gốc $x$ và động cơ $\lambda w\,q.\,\Pi p{:}\mathrm{Id}_A(x, w).\,\mathrm{Id}(p, q)$, chỉ cần chứng minh $\Pi p{:}\mathrm{Id}_A(x, x).\,\mathrm{Id}(p, \mathrm{refl}_x)$, chính là sự kiện đã chứng minh trước tiên. K chỉ được dùng cho sự kiện đó.
:::

::: solution exr:idty-contr-prop
Cho $(c, h)$ là một hạng thức của $\mathrm{isContr}(A)$, vậy $h\,x : \mathrm{Id}(c, x)$ với mỗi $x$. Với $x, y : A$, đường $\mathrm{trans}(\mathrm{sym}(h\,x), h\,y)$ đi từ $x$ tới $c$ rồi tiếp tới $y$. Vậy $\lambda x\,y.\,\mathrm{trans}(\mathrm{sym}(h\,x), h\,y)$ là một hạng thức của $\mathrm{isProp}(A)$.
:::

::: solution exr:idty-groupoid-left
Với $\mathrm{trans}'(\mathrm{refl}, q) \equiv q$, luật đơn vị trái đúng theo $\equiv$, và $\mathrm{refl}_q$ chứng minh nó. Luật đơn vị phải $\mathrm{trans}'(p, \mathrm{refl}) = p$ cần quy nạp theo $p$: tại $\mathrm{refl}$ cả hai vế đều là $\mathrm{refl}$. Các luật nghịch đảo và $\mathrm{sym}(\mathrm{sym}(p)) = p$ được chứng minh bằng quy nạp theo $p$, như trong @thm:idty-groupoid, vì $\mathrm{sym}$ và $\mathrm{trans}'$ đều tính toán tại $\mathrm{refl}$. Tính kết hợp là @exr:idty-assoc. Với $\mathrm{trans}(p, q) = \mathrm{trans}'(p, q)$, dùng quy nạp theo $q$ rồi theo $p$: vế trái trở thành $p$, và vế phải trở thành $\mathrm{trans}'(p, \mathrm{refl})$, bằng $\mathrm{refl}$ khi $p$ là $\mathrm{refl}$. Vậy cả hai vế đều là $\mathrm{refl}$ trong trường hợp cơ sở cuối cùng.
:::

::: solution exr:idty-loops
Giả sử K đúng tại $x$ với mọi họ. Với họ $C\,p = \mathrm{Id}(p, \mathrm{refl}_x)$, nó cho một đường từ mỗi vòng tới $\mathrm{refl}_x$, như trong @exr:idty-k-uip. Ngược lại, giả sử có $u_p : \mathrm{Id}(\mathrm{refl}_x, p)$ với mỗi vòng $p$, dạng đối xứng của giả thiết. Với $C$ và $c : C\,\mathrm{refl}_x$, hạng thức $\mathrm{transport}^C(u_p, c)$ có kiểu $C\,p$, nên K đúng tại $x$. Nếu giả thiết đúng tại mọi điểm, nửa sau của @exr:idty-k-uip cho UIP với $A$, vì điểm gốc $x$ của nó là tùy ý.
:::

::: solution exr:idty-bool-equivs-tt
Một tương đương là một cặp $(f, b)$ với $b : \mathrm{biinv}(f)$. Trước hết, $f\,\mathrm{true}$ và $f\,\mathrm{false}$ khác nhau. Một đường $\mathrm{Id}(f\,\mathrm{true}, f\,\mathrm{false})$, qua $\mathrm{ap}_g$ với nghịch đảo trái $g$ và các đường của $b$, cho một đường $\mathrm{Id}(\mathrm{true}, \mathrm{false})$. Phép vận chuyển trong họ gửi `true` tới $\mathrm{Unit}$ và `false` tới $\mathrm{Empty}$ biến đường đó thành một hạng thức của $\mathrm{Empty}$. Tiếp theo, xét các trường hợp của $f\,\mathrm{true}$ và $f\,\mathrm{false}$, còn lại hai trường hợp, và trong mỗi trường hợp $f$ trùng với $\mathrm{id}$ hoặc với $\mathrm{not}$ tại cả hai điểm. Bằng quy nạp trên $\mathrm{Bool}$, nó trùng tại mọi điểm, và tính ngoại diên của hàm cho một đường $\mathrm{Id}(f, \mathrm{id})$ hoặc $\mathrm{Id}(f, \mathrm{not})$. Để có một đường giữa các cặp, hãy vận chuyển $b$ dọc theo đường này và so sánh nó với thành phần thứ hai của tương đương đồng nhất hoặc của phép phủ định. Ở đây sự kiện $\mathrm{biinv}(\mathrm{id})$ và $\mathrm{biinv}(\mathrm{not})$ là các mệnh đề cho ra đường đó. Cuối cùng, hai tương đương khác nhau, vì một đường giữa chúng, qua $\mathrm{ap}$, cho một đường $\mathrm{Id}(\mathrm{true}, \mathrm{false})$, điều đã bị bác bỏ như trên.
:::

::: solution exr:idty-not-lean-general
Nhờ tính không phân biệt chứng minh, `ua e` và `rfl` là cùng một chứng minh của `α = α`, nên giả thiết tại `e` nói rằng `Equiv.cast rfl = e`, tức là `Equiv.refl α = e`, trái với `e ≠ Equiv.refl α`. Lean 4.36.0 với Mathlib kiểm tra:

```lean
theorem not_univalence {α : Type} (e : α ≃ α) (he : e ≠ Equiv.refl α)
    (ua : (α ≃ α) → α = α) (h : ∀ e, Equiv.cast (ua e) = e) : False :=
  he (proof_irrel (ua e) rfl ▸ h e : Equiv.cast rfl = e).symm
```

@thm:idty-not-lean là trường hợp `α = Bool` và `e = notEquiv`, với `refl_ne_not` cho `he`.
:::

::: solution exr:idty-groupoid-interpretation
Một kiểu đóng là một grupoit $G$, một hạng thức đóng là một đối tượng, và $\mathrm{Id}_G(a, b)$ là grupoit rời rạc gồm các mũi tên từ $a$ tới $b$, với $\mathrm{refl}_a = 1_a$. Một động cơ $C$ trên $x, y : G$ và $p : \mathrm{Id}(x, y)$ là một hàm tử trên grupoit của các bộ ba $(x, y, p)$, và $c$ cho một đối tượng $c\,x$ của $C(x, x, 1_x)$ với mỗi $x$. Với một mũi tên $p : a \to b$, cặp $(1_a, p)$ là một mũi tên từ $(a, a, 1_a)$ tới $(a, b, p)$, và $\mathrm{J}_C(c, a, b, p)$ là ảnh của $c\,a$ qua $C(1_a, p)$. Tại $p = 1_a$ mũi tên này là mũi tên đồng nhất, và hàm tử gửi nó tới mũi tên đồng nhất, nên $\mathrm{J}_C(c, a, a, 1_a) = c\,a$: quy tắc tính toán đúng. Với vũ trụ gồm các tập và các song ánh, hai song ánh của một tập có hai phần tử là hai mũi tên từ $\mathrm{Bool}$ tới chính nó. Chúng là hai phần tử của $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$, và grupoit rời rạc không có mũi tên nào giữa chúng, nên UIP không đúng.
:::

::: solution exr:idty-hott-paths
Mỗi đường được chứng minh bằng quy nạp theo $p$, và tại $p = \mathrm{refl}_a$ vế trái rút gọn về $q$ nhờ @prop:idty-transport. Với đường thứ nhất, vế phải $\mathrm{trans}(q, \mathrm{refl}_a)$ rút gọn về $q$, và $\mathrm{refl}_q$ chứng minh nó. Với đường thứ hai, vế phải $\mathrm{trans}(\mathrm{sym}(\mathrm{refl}_a), q)$ rút gọn về $\mathrm{trans}(\mathrm{refl}_a, q)$, vì $\mathrm{sym}(\mathrm{refl}_a) \equiv \mathrm{refl}_a$, và hạng thức này bị kẹt, và luật đơn vị trái của @thm:idty-groupoid cho ra đường. Với đường thứ ba, vế phải rút gọn về $\mathrm{trans}(\mathrm{refl}_a, q)$, và luật đơn vị trái lại hoàn tất chứng minh. Cuốn sách HoTT chứng minh cùng ba đường này trong Bổ đề 2.11.2, với phép hợp thành được viết theo thứ tự của biểu đồ.
:::

::: solution exr:idty-compute-laws
Chứng minh của `trans_refl` là `Id.refl` của đường, không phải một phép quy nạp, nên phép kiểm tra của nó so sánh ngay $\mathrm{trans}(p, \mathrm{refl})$ với $p$, và bước đầu tiên mở `trans` ra. Các chứng minh khác là `Id.rec.{1}` với một động cơ, và trường hợp cơ sở phải khớp với động cơ áp dụng vào điểm gốc và vào `Id.refl α x`, điều này cần hai bước β. Phép kiểm tra quy tắc tính toán của `sym` in ra

```text
Π(α : Type). Π(x : α). Id (Id α x x) (Id.refl α x) (Id.refl α x) ≡ Π(α : Type). Π(x : α). Id (Id α x x) (sym α x x (Id.refl α x)) (Id.refl α x) by δ sym, β, β, β, β, ι Id.rec
```

theo sau là dòng `⊢` với hạng thức và kiểu của nó. Nhân kiểm tra mở `sym` ra, đưa cho nó bốn đối số, và một bước ι của `Id.rec` rút gọn nó về `Id.refl α x`.
:::

::: solution exr:idty-compute-whnf
Ba lệnh in ra

```text
Id.refl Nat 2
δ transport, β, β, β, β, β, β, ι Id.rec
Id.refl Nat 1
δ trans, β, β, β, β, β, β, ι Id.rec
Id.refl Bool ((λ(n : Nat). Bool.true) 3)
δ ap, β, β, β, β, β, β, ι Id.rec
```

Mỗi lệnh dùng một bước δ, sáu bước β cho sáu đối số, và một bước ι, tổng cộng tám bước. Kết quả cuối cùng ở dạng chuẩn tắc đầu yếu, vì đầu của nó là hàm tạo `Id.refl`. Phép rút gọn dừng ở đầu và không rút gọn đối số `(λ(n : Nat). Bool.true) 3`, đối số này bằng $\mathrm{Bool.true}$ sau thêm một bước β.
:::

::: solution exr:idty-lean-transport
Lean 4.36.0 với Mathlib kiểm tra:

```lean
universe u v

def transport {α : Sort u} (P : α → Sort v) {a b : α} (h : a = b) (u : P a) : P b :=
  Eq.rec (motive := fun x _ => P x) u h

example {α : Sort u} (P : α → Sort v) (a : α) (u : P a) : transport P rfl u = u := rfl

theorem transport_trans {α : Sort u} (P : α → Sort v) {a b c : α} (h : a = b) (k : b = c)
    (u : P a) : transport P (h.trans k) u = transport P k (transport P h u) := by
  cases h; cases k; rfl

example {α : Sort u} (P : α → Sort v) {a b : α} (h : a = b) (u : P a) :
    transport P h u = h ▸ u := rfl
```

`rfl` thứ nhất là quy tắc ι của `Eq.rec`. Với luật thứ hai, `cases` thực hiện quy nạp đường theo `h` rồi theo `k`, và sau cả hai bước, hai vế đều là `u`.
:::

::: solution exr:idty-lean-bool
Lean 4.36.0 với Mathlib kiểm tra, với `notEquiv` và `bool_equivs` như trong Mục 11.7:

```lean
theorem trans_self (e : Bool ≃ Bool) : e.trans e = Equiv.refl Bool := by
  rcases bool_equivs e with rfl | rfl <;> exact Equiv.ext fun b => by cases b <;> rfl
```

Vậy mỗi tương đương trong hai tương đương là nghịch đảo của chính nó, và nhóm các tương đương của `Bool` là nhóm có hai phần tử. Trong lý thuyết kiểu đồng luân, nhờ tính đơn trị, điều tương tự đúng với các vòng: $\mathrm{trans}(\mathrm{ua}(\mathrm{not}), \mathrm{ua}(\mathrm{not})) = \mathrm{refl}$, nên vòng $\mathrm{ua}(\mathrm{not})$ của @fig:idty-bool đi quanh hai lần thì thành vòng tầm thường.
:::
