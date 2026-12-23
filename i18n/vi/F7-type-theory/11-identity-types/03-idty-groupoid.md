---
title: Các đường lập thành một grupoit
source: content/F7-type-theory/11-identity-types/03-idty-groupoid.md
source_hash: "e2cc8f23"
translator: agent
reviewed_by: ""
---

Đẳng thức có tính đối xứng và tính bắc cầu, và trong Lean đây là các định lý `Eq.symm` và `Eq.trans`. Với kiểu đồng nhất, chúng là các phép toán trên đường, và các luật của chúng đúng sai khác các đường ở bậc cao hơn. Mỗi điều này có một chứng minh bằng quy nạp đường, và mỗi chứng minh là một hạng thức mà nhân kiểm tra xét được.

::: proposition prop:idty-symm (Tính đối xứng)
Có một hạng thức $\mathrm{sym} : \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_A(y, x)$ với $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$.
:::

::: proof
Bằng quy nạp đường với động cơ $C\,x\,y\,p = \mathrm{Id}_A(y, x)$. Trường hợp $C\,x\,x\,\mathrm{refl}_x = \mathrm{Id}_A(x, x)$ có hạng thức $\mathrm{refl}_x$. Vậy $\mathrm{sym}(p) = \mathrm{J}_C(\lambda x.\,\mathrm{refl}_x, x, y, p)$, và quy tắc tính toán của J cho $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$. ∎
:::

::: lean prop:idty-symm
:::

Từ đây trở đi ta bỏ qua các đầu mút khi có thể đọc chúng từ đường, và viết $\mathrm{sym}(p)$ thay cho $\mathrm{sym}\,x\,y\,p$.

::: proposition prop:idty-trans (Tính bắc cầu)
Có một hạng thức $\mathrm{trans} : \Pi x\,y\,z{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_A(y, z) \to \mathrm{Id}_A(x, z)$ với $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ với mỗi $p : \mathrm{Id}_A(x, y)$.
:::

::: proof
Cố định $x$ và $p : \mathrm{Id}_A(x, y)$, và dùng quy nạp đường có gốc trên đường thứ hai $q$, với điểm gốc $y$ và động cơ $C\,w\,q = \mathrm{Id}_A(x, w)$. Trường hợp $C\,y\,\mathrm{refl}_y = \mathrm{Id}_A(x, y)$ có hạng thức $p$. Vậy $\mathrm{trans}(p, q)$ là $\mathrm{Id.rec}$ áp dụng cho $p$ và $q$, và quy tắc tính toán cho $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$. ∎
:::

::: lean prop:idty-trans
:::

Định nghĩa này chọn quy nạp trên $q$. Quy nạp trên $p$ cho một hạng thức thứ hai, với $\mathrm{trans}(\mathrm{refl}_x, q) \equiv q$ thay vào đó, và quy nạp trên cả hai đường cho một hạng thức thứ ba, chỉ tính toán được khi cả hai đường đều là $\mathrm{refl}$. Ba hạng thức này bằng nhau sai khác một đường, bằng quy nạp đường, nhưng không bằng nhau theo $\equiv$. Với lựa chọn của ta, $\mathrm{trans}(\mathrm{refl}_x, q)$ bị kẹt khi $q$ là một biến, và nhân kiểm tra từ chối chấp nhận $\mathrm{refl}$ như một chứng minh của $\mathrm{Id}(\mathrm{trans}(\mathrm{refl}_x, q), q)$. Phương trình đó cần một chứng minh riêng.

::: theorem thm:idty-groupoid (Các luật grupoit)
Với mọi $p : \mathrm{Id}_A(w, x)$, $q : \mathrm{Id}_A(x, y)$ và $r : \mathrm{Id}_A(y, z)$, có các đường sau, mỗi đường là một hạng thức của kiểu đồng nhất của một kiểu đồng nhất:

1. $\mathrm{trans}(p, \mathrm{refl}_x) = p$ và $\mathrm{trans}(\mathrm{refl}_w, p) = p$;
2. $\mathrm{trans}(p, \mathrm{sym}(p)) = \mathrm{refl}_w$ và $\mathrm{trans}(\mathrm{sym}(p), p) = \mathrm{refl}_x$;
3. $\mathrm{sym}(\mathrm{sym}(p)) = p$;
4. $\mathrm{trans}(p, \mathrm{trans}(q, r)) = \mathrm{trans}(\mathrm{trans}(p, q), r)$.

Ở đây, với hai đường $u, v : \mathrm{Id}_A(a, b)$, $u = v$ là ký hiệu cho kiểu $\mathrm{Id}_{\mathrm{Id}_A(a, b)}(u, v)$.
:::

::: proof
Phương trình thứ nhất của luật 1 đúng theo $\equiv$ (@prop:idty-trans), nên $\mathrm{refl}_p$ chứng minh nó. Mỗi phương trình khác được chứng minh bằng quy nạp đường trên một đường, với các đường khác cố định, và trong mỗi trường hợp các quy tắc tính toán rút gọn trường hợp cơ sở về $\mathrm{refl}$ của một đường.

Với $\mathrm{trans}(\mathrm{refl}_w, p) = p$, dùng quy nạp có gốc trên $p$ với điểm gốc $w$ và động cơ $C\,v\,s = \mathrm{Id}(\mathrm{trans}(\mathrm{refl}_w, s), s)$. Trong trường hợp cơ sở $\mathrm{trans}(\mathrm{refl}_w, \mathrm{refl}_w) \equiv \mathrm{refl}_w$, nên $C\,w\,\mathrm{refl}_w \equiv \mathrm{Id}(\mathrm{refl}_w, \mathrm{refl}_w)$, và kiểu này có hạng thức $\mathrm{refl}_{\mathrm{refl}_w}$.

Với các luật của 2, dùng quy nạp trên $p$ với động cơ phát biểu luật đó cho $p$. Trong trường hợp cơ sở $\mathrm{sym}(\mathrm{refl}_w) \equiv \mathrm{refl}_w$ và $\mathrm{trans}(\mathrm{refl}_w, \mathrm{refl}_w) \equiv \mathrm{refl}_w$, nên cả hai vế đều là $\mathrm{refl}_w$. Luật 3 cũng vậy: $\mathrm{sym}(\mathrm{sym}(\mathrm{refl}_w)) \equiv \mathrm{refl}_w$.

Với luật 4, cố định $p$ và $q$ và dùng quy nạp có gốc trên $r$ với điểm gốc $y$. Trong trường hợp cơ sở, vế trái là $\mathrm{trans}(p, \mathrm{trans}(q, \mathrm{refl}_y)) \equiv \mathrm{trans}(p, q)$, và vế phải là $\mathrm{trans}(\mathrm{trans}(p, q), \mathrm{refl}_y) \equiv \mathrm{trans}(p, q)$. Vậy $\mathrm{refl}_{\mathrm{trans}(p, q)}$ chứng minh nó. ∎
:::

::: lean thm:idty-groupoid
:::

Các luật này là các luật của một grupoit, tức một phạm trù trong đó mỗi mũi tên có một nghịch đảo. Các điểm của $A$ là các vật, các đường là các mũi tên, $\mathrm{trans}$ là phép hợp thành, $\mathrm{refl}$ là mũi tên đồng nhất và $\mathrm{sym}$ là phép lấy nghịch đảo. @fig:idty-groupoid vẽ chúng. Nhưng các luật chỉ đúng sai khác các đường, chứ không phải như các phương trình giữa các hạng thức, và đến lượt mình các đường này thỏa mãn các luật sai khác các đường ở bậc tiếp theo. Các đường giữa các đường, rồi các đường giữa những đường đó, lập thành một tháp không có đỉnh. Cấu trúc này là một grupoit bậc cao, một ∞-grupoit. Lumsdaine, và độc lập với ông là van den Berg và Garner, đã chứng minh rằng mỗi kiểu của lý thuyết kiểu Martin-Löf mang một cấu trúc như vậy [@lumsdaine2010; @vandenberg2011].

::: figure fig:idty-groupoid {fig=f7-idty-groupoid width=1.0}
Các luật grupoit dưới dạng hình vẽ các đường. Bên trái: $p$ từ $w$ tới $x$ và $q$ từ $x$ tới $y$ cho $\mathrm{trans}(p, q)$ từ $w$ tới $y$. Ở giữa: $p$ và $\mathrm{sym}(p)$ đi rồi về, và hợp thành của chúng là một vòng tại $w$, được nối với $\mathrm{refl}_w$ bởi một đường giữa các đường. Bên phải: ba đường $p$, $q$, $r$ nối tiếp nhau, và đường của tính kết hợp giữa hai cách hợp thành chúng.
:::

Một hàm tác động lên các đường. Với $f : A \to B$, ta áp dụng J cho động cơ $\mathrm{Id}_B(f\,x, f\,y)$.

::: proposition prop:idty-ap (Hàm tác động lên các đường)
Với $f : A \to B$, có một hạng thức $\mathrm{ap}_f : \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_B(f\,x, f\,y)$ với $\mathrm{ap}_f(\mathrm{refl}_x) \equiv \mathrm{refl}_{f\,x}$. Với $p : \mathrm{Id}_A(x, y)$ và $q : \mathrm{Id}_A(y, z)$, có các đường $\mathrm{ap}_f(\mathrm{trans}(p, q)) = \mathrm{trans}(\mathrm{ap}_f(p), \mathrm{ap}_f(q))$ và $\mathrm{ap}_f(\mathrm{sym}(p)) = \mathrm{sym}(\mathrm{ap}_f(p))$.
:::

::: proof
Hạng thức đó là $\mathrm{J}$ với động cơ $\mathrm{Id}_B(f\,x, f\,y)$ và trường hợp cơ sở $\mathrm{refl}_{f\,x}$. Với đường thứ nhất, cố định $p$ và dùng quy nạp có gốc trên $q$: trong trường hợp cơ sở cả hai vế rút gọn về $\mathrm{ap}_f(p)$, vì $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ và $\mathrm{ap}_f(\mathrm{refl}_y) \equiv \mathrm{refl}_{f\,y}$. Với đường thứ hai, dùng quy nạp trên $p$: cả hai vế rút gọn về $\mathrm{refl}_{f\,x}$. ∎
:::

::: lean prop:idty-ap
:::

Vậy $f$ là một hàm tử giữa các grupoit, và tên của $\mathrm{ap}_f$ trong Lean là `congrArg f`. Phép toán cuối cùng di chuyển một hạng thức dọc theo một đường, từ thớ trên một điểm của một họ tới thớ trên điểm kia.

::: definition def:idty-transport (Vận chuyển)
Cho $P : A \to \mathrm{Type}$ là một họ. **Vận chuyển dọc một đường** là hạng thức
$$ \mathrm{transport}^P : \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to P\,x \to P\,y, $$
được định nghĩa, với một $u : P\,x$ cố định, bằng quy nạp đường có gốc với động cơ $\lambda y\,p.\,P\,y$ và trường hợp cơ sở $u$. Ta viết $\mathrm{transport}^P(p, u)$.
:::

::: lean def:idty-transport
:::

::: proposition prop:idty-transport (Các luật của phép vận chuyển)
Với $u : P\,x$, $p : \mathrm{Id}_A(x, y)$ và $q : \mathrm{Id}_A(y, z)$:

1. $\mathrm{transport}^P(\mathrm{refl}_x, u) \equiv u$;
2. có một đường $\mathrm{transport}^P(\mathrm{trans}(p, q), u) = \mathrm{transport}^P(q, \mathrm{transport}^P(p, u))$;
3. có các đường
   $$ \begin{aligned} \mathrm{transport}^P(\mathrm{sym}(p), \mathrm{transport}^P(p, u)) &= u, \\ \mathrm{transport}^P(p, \mathrm{transport}^P(\mathrm{sym}(p), v)) &= v \end{aligned} $$
   với $v : P\,y$, nên $\mathrm{transport}^P(p, {-})$ có một nghịch đảo sai khác các đường.
:::

::: proof
Phần 1 là quy tắc tính toán. Với phần 2, cố định $p$ và dùng quy nạp có gốc trên $q$; trong trường hợp cơ sở cả hai vế rút gọn về $\mathrm{transport}^P(p, u)$. Với mỗi đường của phần 3, dùng quy nạp trên $p$ với $u$ hoặc $v$ trong động cơ; trong trường hợp cơ sở cả hai vế rút gọn về $u$ hoặc về $v$. ∎
:::

::: lean prop:idty-transport
:::

@fig:idty-transport vẽ một họ trên $A$ như một cột các thớ. Điểm $u$ trong thớ trên $x$ di chuyển dọc theo $p$ tới thớ trên $y$. Phép vận chuyển là quy tắc Leibniz, rằng có thể thay những cái bằng nhau cho nhau, ở dạng một hàm: một chứng minh rằng $x$ có tính chất $P$ trở thành một chứng minh rằng $y$ có tính chất đó.

::: figure fig:idty-transport {fig=f7-idty-transport width=1.0}
Phép vận chuyển trong một họ. Bên dưới, kiểu cơ sở $A$ với một đường $p$ từ $x$ tới $y$. Bên trên, họ $P$, với thớ $P\,x$ trên $x$ và thớ $P\,y$ trên $y$. Điểm $u$ của $P\,x$ di chuyển dọc theo phép nâng của $p$ tới điểm $\mathrm{transport}^P(p, u)$ của $P\,y$.
:::

## Các luật trong nhân kiểm tra

Các phép toán và các luật là các hạng thức, nên nhân kiểm tra của Chương 9 xét được chúng. Gói `examples/F7/idty` chứa chúng trong ký hiệu của nhân kiểm tra.

::: algorithm alg:idty-paths (Các phép toán grupoit như các hạng thức đã kiểm tra) {lean="none: nhân của Chương 9 không có khai báo quy nạp, nên các hạng thức không kiểm tra được bằng nhân này"}
Đầu vào: môi trường của @alg:idty-j. Đầu ra: các định nghĩa `sym`, `trans`, `ap` và `transport`, cùng một chứng minh đã kiểm tra cho mỗi luật của @thm:idty-groupoid và cho đường thứ nhất của @prop:idty-ap.

1. Định nghĩa mỗi phép toán bằng một lần dùng `Id.rec.{1}`, với động cơ và trường hợp cơ sở trong chứng minh của nó ở trên, và kiểm tra thân với kiểu của nó.
2. Với mỗi luật, viết phát biểu thành một kiểu và chứng minh thành một hạng thức: `Id.refl` của đường cho luật thứ nhất, và `Id.rec.{1}` với động cơ của chứng minh cho các luật khác.
3. Kiểm tra mỗi chứng minh với phát biểu của nó, và in ra các phép chuyển đổi của phép kiểm tra.
:::

Lệnh `idty -laws` chạy thuật toán và in đầy đủ mỗi phép chuyển đổi của mỗi phép kiểm tra. Một chứng minh bằng `Id.rec` cần hai phép chuyển đổi. Trong phép thứ nhất, trường hợp cơ sở của chứng minh, với kiểu `Id (Id α x x) (Id.refl α x) (Id.refl α x)` hoặc tương tự, phải khớp với động cơ tại điểm gốc. Phép thứ hai, bằng hai bước β, làm khớp động cơ tại đầu mút với phát biểu. Phép thử `Example_laws` của gói in ra các bước của phép chuyển đổi thứ nhất của mỗi luật:

```text
trans_refl true: δ trans, β, β, β, β, β, β, ι Id.rec
refl_trans true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec
trans_sym  true: β, β, δ trans, β, β, β, β, β, β, δ sym, β, β, β, β, ι Id.rec, ι Id.rec
sym_trans  true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ sym, β, β, β, β, ι Id.rec
sym_sym    true: β, β, δ sym, β, β, β, β, δ sym, β, β, β, β, ι Id.rec, ι Id.rec
assoc      true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ trans, β, β, β, β, β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ trans, β, β, β, β, β, β
ap_trans   true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ ap, β, β, β, β, β, β, δ trans, β, β, β, β, β, β, δ ap, β, β, β, β, β, β, ι Id.rec, ι Id.rec, δ ap, β, β, β, β, β, β
```

Hãy đọc dòng của `trans_sym`. Hai bước β áp dụng động cơ cho điểm gốc và cho `Id.refl α x`. Sau đó nhân kiểm tra mở `trans` ra và đưa cho nó sáu đối số. Bước ι của `trans` chờ tiền đề chính của nó, `sym α x x (Id.refl α x)`, nên nhân kiểm tra mở `sym` ra, và một bước ι rút gọn nó về `Id.refl α x`. Sau đó bước ι của `trans` được thực hiện. Hai vế giờ là cùng một hạng thức. Với `refl_trans`, nhân kiểm tra cũng từ chối chứng minh ngắn hơn `Id.refl`, với câu trả lời `Id (Id α x y) p p ≢ Id (Id α x y) (trans α x x y (Id.refl α x) p) p` bên dưới các toán tử ràng buộc, như nhận xét sau @prop:idty-trans đã nói.

## Phép vận chuyển trong Lean

Lean có phép vận chuyển dưới ba tên. `cast : α = β → α → β` là phép vận chuyển trong họ của chính các kiểu, $P\,X = X$, và `Eq.mpr : α = β → β → α` là phép vận chuyển đó dọc theo đường đọc theo chiều ngược lại. Cả hai đều là các phép áp dụng của `Eq.rec`. Với một họ `P` và `h : a = b`, hạng thức `h ▸ u` là phép vận chuyển của `u : P a` dọc theo `h`. Lean in ra

```text
@cast : {α β : Sort u_1} → α = β → α → β
@Eq.mpr : {α β : Sort u_1} → α = β → β → α
```

và luật thứ nhất của @prop:idty-transport đúng bằng `rfl` với mỗi phép vận chuyển này.

Phép vận chuyển cũng giải thích `HEq`, đẳng thức không thuần nhất của Lean. Với `a : α` và `b : β`, kiểu `a = b` không hợp lệ trừ khi $\alpha \equiv \beta$, nhưng `HEq a b` thì hợp lệ, với kiểu `@HEq : {α : Sort u_1} → α → {β : Sort u_1} → β → Prop`. Hàm tạo duy nhất của nó là `HEq.refl a : HEq a a`. Với `e : α = β`, định lý `cast_eq_iff_heq` làm cho `cast e a = b` và `HEq a b` tương đương, và `heq_iff_eq` làm cho `HEq a b` và `a = b` tương đương khi hai kiểu là như nhau. Lean 4.36.0 in `HEq a b` thành `a ≍ b`. Trong một lý thuyết kiểu có các đường, người ta viết cùng điều này như một đường nằm trên một đường: một đường từ `transport h a` tới `b` trong thớ trên đầu mút.

::: check chk:idty-groupoid
1. Với $\mathrm{trans}$ được định nghĩa bằng quy nạp trên đường thứ hai của nó, hạng thức nào trong hai hạng thức $\mathrm{trans}(p, \mathrm{refl})$ và $\mathrm{trans}(\mathrm{refl}, p)$ rút gọn về $p$ khi $p$ là một biến?
2. $\mathrm{transport}^P(p, u)$ là gì, sai khác một đường, khi $P$ là họ hằng $\lambda x.\,B$?
:::
