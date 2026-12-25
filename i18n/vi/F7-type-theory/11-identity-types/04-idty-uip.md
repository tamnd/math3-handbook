---
title: UIP và tiên đề K
source: content/F7-type-theory/11-identity-types/04-idty-uip.md
source_hash: "74a1dd12"
translator: agent
reviewed_by: ""
---

Mục 11.1 đã hỏi liệu hai chứng minh của cùng một đẳng thức có bằng nhau không. Với kiểu đồng nhất của Martin-Löf, câu hỏi này có hai dạng tiêu chuẩn.

::: definition def:idty-uip (UIP và tiên đề K)
**Tính duy nhất của chứng minh đồng nhất** cho một kiểu $A$ là phát biểu
$$ \Pi x\,y{:}A.\,\Pi p\,q{:}\mathrm{Id}_A(x, y).\,\mathrm{Id}_{\mathrm{Id}_A(x, y)}(p, q). $$
**Tiên đề K** cho $A$ là phát biểu rằng với mỗi $x : A$ và mỗi họ $C : \mathrm{Id}_A(x, x) \to \mathrm{Type}$,
$$ C\,\mathrm{refl}_x \to \Pi p{:}\mathrm{Id}_A(x, x).\,C\,p. $$
:::

::: lean def:idty-uip
:::

Tiên đề K, do Streicher đưa ra, là một nguyên lý quy nạp cho các vòng: để chứng minh một tính chất của mọi vòng tại $x$, chỉ cần chứng minh nó cho $\mathrm{refl}_x$. Đó là quy tắc mà @fig:idty-j nói rằng J không cho, vì động cơ của K cố định cả hai đầu mút. UIP nói rằng kiểu đồng nhất của $A$ có nhiều nhất một phần tử sai khác một đường.

::: theorem thm:idty-k-uip (K và UIP tương đương)
Với mỗi kiểu $A$, tiên đề K cho $A$ đúng khi và chỉ khi UIP cho $A$ đúng.
:::

::: proof
Giả sử K đúng. Cố định $x$, ta chứng minh $\Pi p{:}\mathrm{Id}_A(x, y).\,\mathrm{Id}(p, q)$ với mỗi $y$ và $q : \mathrm{Id}_A(x, y)$, bằng quy nạp đường có gốc theo $q$ với điểm gốc $x$. Trường hợp cơ sở là $\Pi p{:}\mathrm{Id}_A(x, x).\,\mathrm{Id}(p, \mathrm{refl}_x)$. Đây là K cho họ $C\,p = \mathrm{Id}(p, \mathrm{refl}_x)$, mà trường hợp $C\,\mathrm{refl}_x$ của nó có hạng thức $\mathrm{refl}_{\mathrm{refl}_x}$.

Giả sử UIP đúng, và cho $C$, $c : C\,\mathrm{refl}_x$ và $p : \mathrm{Id}_A(x, x)$. UIP cho một đường $u : \mathrm{Id}(\mathrm{refl}_x, p)$, và $\mathrm{transport}^C(u, c)$ là một hạng thức của $C\,p$. ∎
:::

::: lean thm:idty-k-uip
:::

Chứng minh của nửa thứ nhất dùng quy nạp đường theo $q$ và giữ cố định vòng $p$, và K làm phần việc mà J không làm được. Hedberg đã chứng minh rằng một kiểu có đẳng thức quyết định được thì thỏa mãn UIP, chỉ bằng các quy tắc của kiểu đồng nhất mà không thêm tiên đề nào [@hedberg1998]. Vậy `Nat` và `Bool` thỏa mãn UIP mà không cần tiên đề nào. Câu hỏi là về các kiểu khác, và đặc biệt là về một vũ trụ các kiểu.

Nhân kiểm tra cho thấy chỗ vướng. Hãy thử chứng minh UIP cho các vòng bằng quy nạp đường có gốc, với động cơ $\lambda z\,q.\,\mathrm{Id}(q, \mathrm{refl}_x)$. Trong động cơ này, $q : \mathrm{Id}_A(x, z)$ và $\mathrm{refl}_x : \mathrm{Id}_A(x, x)$ có các kiểu khác nhau khi $z$ là một biến, nên động cơ không đúng kiểu. Lệnh `idty -laws` kết thúc bằng câu trả lời của nhân kiểm tra:

```text
UIP by based path induction refused: in Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x z) q (Id.refl α x)): in Id (Id α x z) q (Id.refl α x): Id α x x ≢ Id α x z
```

Một chứng minh thất bại không phải là một chứng minh cho sự thất bại. Hofmann và Streicher đã đưa ra một chứng minh như vậy bằng một mô hình [@hofmann1998]. Một mô hình của một lý thuyết kiểu diễn giải mỗi kiểu như một đối tượng toán học và mỗi hạng thức như một phần tử của đối tượng đó, sao cho mọi quy tắc đều đúng. Một khẳng định sai trong một mô hình thì không có chứng minh nào bằng các quy tắc. **Mô hình grupoit** của họ diễn giải một kiểu như một grupoit, một hạng thức như một vật của grupoit đó, và $\mathrm{Id}_A(a, b)$ như tập các mũi tên từ $a$ tới $b$.

::: theorem thm:idty-hofmann-streicher (Mô hình grupoit, theo Hofmann và Streicher) {lean="none: Lean không định nghĩa mô hình groupoid của lý thuyết kiểu"}
Lý thuyết kiểu Martin-Löf nội hàm, với các kiểu Π, các kiểu Σ, các kiểu đồng nhất và một vũ trụ, có một mô hình trong đó mỗi kiểu đóng là một grupoit và mỗi hạng thức đóng $a : A$ là một vật của grupoit đó. Các phần tử của $\mathrm{Id}_A(a, b)$ là các mũi tên từ $a$ tới $b$, với $\mathrm{refl}_a$ là mũi tên đồng nhất và J được định nghĩa bởi cấu trúc grupoit. Trong mô hình này có thể lấy vũ trụ là grupoit của các tập hợp và các song ánh, khi đó $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ có hai phần tử khác nhau. Vậy UIP và tiên đề K không chứng minh được từ các quy tắc [@hofmann1998].
:::

Cách diễn giải J là chỗ grupoit đóng vai trò quyết định. Một kiểu phụ thuộc vào một ngữ cảnh $\Gamma$ là một hàm tử từ grupoit của $\Gamma$ tới các grupoit, nên mỗi mũi tên của ngữ cảnh di chuyển các thớ. Kiểu đồng nhất $\mathrm{Id}_A(x, y)$ là họ các tập mũi tên từ $x$ tới $y$ trên các cặp $(x, y)$. Họ này phản biến theo $x$, và các nghịch đảo của grupoit biến nó thành một hàm tử. Với một mũi tên $p : a \to b$, cặp gồm $1_a$ và $p$ là một mũi tên từ $(a, a, 1_a)$ tới $(a, b, p)$ trong grupoit của các bộ ba, và $\mathrm{J}_C(c, a, b, p)$ là ảnh của $c\,a$ qua mũi tên này. @fig:idty-groupoid-model vẽ vũ trụ của mô hình với kiểu `Bool` và hai vòng của nó.

::: figure fig:idty-groupoid-model {fig=f7-idty-groupoid-model width=1.0}
Vũ trụ trong mô hình grupoit, gần vật $\mathrm{Bool}$. Grupoit này có các tập hợp làm vật và các song ánh làm mũi tên. Tại $\mathrm{Bool}$ có hai vòng, phép đồng nhất và phép đổi chỗ hai phần tử, nên $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ có hai phần tử. Phép đổi chỗ hợp với chính nó là phép đồng nhất, như bảng của nhóm cho thấy.
:::

Mô hình này cũng bác bỏ quy tắc ngoại diên của Martin-Löf, quy tắc biến mỗi chứng minh của $\mathrm{Id}_A(a, b)$ thành một phán đoán $a \equiv b$. Quy tắc đó kéo theo UIP và làm cho việc kiểm tra kiểu không quyết định được. Lý thuyết kiểu nội hàm để ngỏ UIP, và hai câu trả lời có thể có cho ra hai lý thuyết. Lý thuyết thứ nhất thêm UIP hoặc K, như Agda làm theo mặc định trong phép so khớp mẫu của nó, trừ khi có tùy chọn `--without-K`. Lý thuyết thứ hai coi trọng các đường và để chúng mang thông tin, như các mục cuối của chương này làm.

Lean đi theo con đường thứ nhất, nhờ quy tắc tính không phân biệt chứng minh của nó.

::: proposition prop:idty-lean-uip (UIP trong Lean)
Trong Lean, hai chứng minh bất kỳ `p q : a = b` đều bằng nhau, nhờ `proof_irrel p q` và thậm chí nhờ `rfl`. Tiên đề K đúng theo định nghĩa: với `C : a = a → Sort v`, `c : C rfl` và `p : a = a`, chính hạng thức `c` có kiểu `C p`.
:::

::: proof
`Eq` nằm trong `Prop`, và `proof_irrel : ∀ {a : Prop} (h₁ h₂ : a), h₁ = h₂` là một định lý của Lean suy ra từ quy tắc tính không phân biệt chứng minh theo định nghĩa: hai hạng thức của cùng một mệnh đề thì bằng nhau theo định nghĩa. Vậy `p ≡ q`, và `rfl : p = p` có kiểu `p = q`. Với K, `p ≡ rfl`, nên `C p ≡ C rfl`, và `c : C rfl` có kiểu `C p` theo quy tắc chuyển đổi. ∎
:::

::: lean prop:idty-lean-uip
:::

Lean 4.36.0 chấp nhận cả hai hạng thức. Nó cũng chấp nhận `@Eq.rec α a (fun x _ => P x) c a h = c` bằng `rfl` với mỗi `c : P a` và `h : a = a`, một phép rút gọn của nhân kiểm tra coi mỗi `h` như vậy là `Eq.refl a`. @fig:idty-lean trong Mục 11.7 cho thấy điều này đặt `Eq` ở đâu.

::: check chk:idty-uip
1. Hãy viết động cơ của phép quy nạp đường có gốc trong chứng minh rằng K kéo theo UIP.
2. Trong mô hình grupoit, với vũ trụ gồm các tập hợp và các song ánh, $\mathrm{Id}(\mathrm{Fin}\,3, \mathrm{Fin}\,3)$ có bao nhiêu phần tử?
:::
