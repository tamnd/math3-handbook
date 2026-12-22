---
title: "Các kiểu Σ"
source: content/F7-type-theory/07-dependent-types/03-dept-sigma.md
source_hash: "b2d2d09a"
translator: agent
reviewed_by: ""
---

Một vectơ có độ dài nào đó là một cặp gồm một số $n$ và một vectơ kiểu $\mathrm{Vec}\,n$. Tích $A \times B$ không diễn đạt được điều này, vì kiểu thứ hai của nó cố định. Kiểu Σ là tích với một phần thứ hai phụ thuộc.

::: definition def:dept-sigma (Kiểu Σ)
Cho $\Gamma \vdash A : \mathrm{Type}$ và $\Gamma, x : A \vdash B : \mathrm{Type}$. **Kiểu Σ** $\Sigma x{:}A.B$ là kiểu của các cặp $(a, b)$ với $a : A$ và $b : B[x := a]$. Các quy tắc của nó là
$$ \dfrac{\Gamma \vdash A : \mathrm{Type} \quad \Gamma, x : A \vdash B : \mathrm{Type}}{\Gamma \vdash \Sigma x{:}A.B : \mathrm{Type}}\ \Sigma\mathrm{F} \qquad \dfrac{\Gamma \vdash a : A \quad \Gamma \vdash b : B[x := a]}{\Gamma \vdash (a, b) : \Sigma x{:}A.B}\ \Sigma\mathrm{I} $$
$$ \dfrac{\Gamma \vdash p : \Sigma x{:}A.B}{\Gamma \vdash \mathrm{fst}\,p : A}\ \Sigma\mathrm{E}_1 \qquad \dfrac{\Gamma \vdash p : \Sigma x{:}A.B}{\Gamma \vdash \mathrm{snd}\,p : B[x := \mathrm{fst}\,p]}\ \Sigma\mathrm{E}_2 $$
với các quy tắc tính toán $\mathrm{fst}\,(a, b) \to a$ và $\mathrm{snd}\,(a, b) \to b$. Hàm khử phụ thuộc là quy tắc
$$ \dfrac{\Gamma, z : \Sigma x{:}A.B \vdash C : \mathrm{Type} \quad \Gamma, x : A, y : B \vdash c : C[z := (x, y)] \quad \Gamma \vdash p : \Sigma x{:}A.B}{\Gamma \vdash \mathrm{rec}_{z.C}(x.y.c,\ p) : C[z := p]}\ \Sigma\mathrm{E} $$
với quy tắc tính toán $\mathrm{rec}_{z.C}(x.y.c,\ (a, b)) \to c[x := a, y := b]$. Trong $\mathrm{rec}_{z.C}(x.y.c,\ p)$ biến $z$ bị buộc trong $C$, còn $x, y$ bị buộc trong $c$.
:::

::: lean def:dept-sigma
:::

Khi $x$ không tự do trong $B$, kiểu Σ là tích $A \times B$. Kiểu của phép chiếu thứ hai dùng phép chiếu thứ nhất. Với $p : \Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$, ta có $\mathrm{snd}\,p : \mathrm{Vec}\,(\mathrm{fst}\,p)$. @fig:dept-sigma vẽ một kiểu Σ như một họ kiểu.

::: figure fig:dept-sigma {fig=f7-dept-sigma width=1.0}
Kiểu Σ $(n : \mathrm{Nat}) \times \mathrm{Fin}\,(n + 1)$ như một họ các thớ trên $\mathrm{Nat}$. Trên mỗi $n$ là kiểu $\mathrm{Fin}\,(n + 1)$, vẽ thành một cột gồm $n + 1$ hạng thức của nó. Một hạng thức của kiểu Σ là một điểm của một cột: cặp $(3, 2)$ nằm trong cột trên $3$, và $\mathrm{fst}$ đi xuống điểm gốc của nó.
:::

Hàm khử $\Sigma\mathrm{E}$ định nghĩa một hàm trên mọi cặp bằng giá trị của nó tại $(x, y)$, với một kiểu $C$ có thể phụ thuộc vào cặp.

::: proposition prop:dept-projections (Các phép chiếu từ hàm khử)
Trong một hệ có $\Sigma\mathrm{F}$, $\Sigma\mathrm{I}$ và $\Sigma\mathrm{E}$, định nghĩa
$$ \mathrm{fst}\,p := \mathrm{rec}_{z.A}(x.y.x,\ p), \qquad \mathrm{snd}\,p := \mathrm{rec}_{z.B[x := \mathrm{fst}\,z]}(x.y.y,\ p). $$
Khi đó các quy tắc $\Sigma\mathrm{E}_1$ và $\Sigma\mathrm{E}_2$ đúng, và các quy tắc tính toán của chúng cũng vậy.
:::

::: proof
Với $\mathrm{fst}$ lấy $C = A$. Tiền đề cho $c$ là $\Gamma, x : A, y : B \vdash x : A$, kết luận là $\mathrm{fst}\,p : A$, và $\mathrm{fst}\,(a, b) = \mathrm{rec}_{z.A}(x.y.x,\ (a, b)) \to x[x := a, y := b] = a$.

Với $\mathrm{snd}$ lấy $C = B[x := \mathrm{fst}\,z]$. Tiền đề cho $c$ đòi hỏi $y : B[x := \mathrm{fst}\,(x, y)]$, và $\mathrm{fst}\,(x, y)$ tính ra $x$, nên kiểu này bằng $B$ sai khác phép tính toán. Kết luận là $\mathrm{snd}\,p : B[x := \mathrm{fst}\,p]$, và $\mathrm{snd}\,(a, b)$ tính ra $b$ theo cùng cách.
:::

::: lean prop:dept-projections
:::

Chiều ngược lại cần quy tắc η: $p$ bằng $(\mathrm{fst}\,p, \mathrm{snd}\,p)$ sai khác phép tính toán (@exr:dept-elim-from-proj). Một kiểu Σ có các phép chiếu, hoặc có hàm khử phụ thuộc, là tổng mạnh.

Theo mệnh đề là kiểu, một hạng thức của $\Sigma x{:}A.\,P\,x$ là một chứng minh rằng có một $x$ với $P\,x$, và $\mathrm{fst}$ trả về phần tử chứng của nó. Tổng yếu chỉ có hàm khử với một kiểu $C$ mà $z$ không tự do trong đó. Với $C := A$ nó vẫn cho $\mathrm{fst}$, nhưng không cho $\mathrm{snd}$.

Lean có bốn kiểu Σ, khác nhau ở loại của hai phần:

```lean
example : (n : Nat) × Vector Nat n := ⟨2, #v[0, 0]⟩
example : (n : Nat) ×' Vector Nat n := ⟨2, #v[0, 0]⟩
example : { n : Nat // n > 2 } := ⟨3, by decide⟩
example : ∃ n : Nat, n > 2 := ⟨3, by decide⟩
example (h : ∃ n : Nat, n > 2) : ∃ n : Nat, n > 1 :=
  h.elim fun n hn => ⟨n, by omega⟩
```

`Sigma` có các phần nằm trong các vũ trụ kiểu `Type u` và `Type v`, `PSigma` có các phần trong loại bất kỳ, `Subtype` ghép một hạng thức với một chứng minh về nó, và `Exists` tự nó là một mệnh đề. Ba kiểu đầu là các tổng mạnh. `Exists` còn yếu hơn một tổng yếu: `Exists.elim` chỉ cho các chứng minh của mệnh đề, nên ngay cả phần tử chứng cũng không lấy ra được.

::: proposition prop:dept-exists (Exists không có phép chiếu thứ nhất)
Trong Lean không có hàm `w : (∃ n : Nat, True) → Nat` nào sao cho `w ⟨n, trivial⟩ = n` với mỗi `n : Nat`.
:::

::: proof
Trong Lean hai chứng minh bất kỳ của một mệnh đề đều bằng nhau (@prop:typ-proof-irrelevance), nên các chứng minh `⟨0, trivial⟩` và `⟨1, trivial⟩` của `∃ n : Nat, True` bằng nhau. Nếu `w` tồn tại, thì `0 = w ⟨0, trivial⟩ = w ⟨1, trivial⟩ = 1`, nhưng `0 ≠ 1` trong `Nat`.
:::

::: lean prop:dept-exists
:::

Một `match` trả về phần tử chứng như một số sẽ thất bại: hàm đệ quy nguyên thủy `Exists.casesOn` chỉ khử được vào `Prop` (@exr:dept-exists-snd).

::: check chk:dept-sigma
1. Các kiểu của hai phép chiếu của $(\mathrm{zero}, \mathrm{nil})$ trong $\Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$ là gì?
2. Trong `Sigma`, `PSigma`, `Subtype` và `Exists`, những kiểu nào cho phép một mệnh đề làm kiểu của phần thứ nhất?
:::
