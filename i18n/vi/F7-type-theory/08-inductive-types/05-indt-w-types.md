---
title: "Các kiểu W"
source: content/F7-type-theory/08-inductive-types/05-indt-w-types.md
source_hash: "f5878339"
translator: agent
reviewed_by: ""
---

Martin-Löf tìm ra một kiểu quy nạp chứa được các kiểu khác [@martinlof1984]. Các giá trị của nó là những cây bị chặn dưới tốt: mỗi nút mang một nhãn, và nhãn cho biết có bao nhiêu nhánh rời khỏi nút và chúng được đánh chỉ số thế nào.

::: definition def:indt-w-type (Kiểu W)
Cho $A$ là một kiểu và $B : A \to \mathrm{Type}$. **Kiểu W** $\mathrm{W}_{a : A}\,B\,a$ là kiểu quy nạp với một hàm tạo
$$ \mathrm{sup} : (a : A) \to (B\,a \to \mathrm{W}_{a : A}\,B\,a) \to \mathrm{W}_{a : A}\,B\,a. $$
Một giá trị $\mathrm{sup}\,a\,f$ là một nút có nhãn $a$ và một cây con $f\,b$ cho mỗi $b : B\,a$. Một nhãn $a$ với $B\,a$ rỗng tạo thành một lá.
:::

::: lean def:indt-w-type
:::

Ở đây $(a : A) \to \dots$ là kiểu Π $\Pi a{:}A.\dots$ của @def:dept-pi, viết theo ký hiệu của Lean. Đối số của $\mathrm{sup}$ có kiểu $B\,a \to \mathrm{W}$ là dương ngặt, với kết quả là $\mathrm{W}$, nên công thức của @def:indt-recursor áp dụng được. Viết $\mathrm{W}$ thay cho $\mathrm{W}_{a : A}\,B\,a$, hàm đệ quy nguyên thủy và quy tắc ι của nó là
$$ \begin{aligned} \mathrm{W.rec} : {} & \{\mathrm{motive} : \mathrm{W} \to \mathrm{Sort}\,u\} \\ &\to \big((a : A) \to (f : B\,a \to \mathrm{W}) \to ((b : B\,a) \to \mathrm{motive}\,(f\,b)) \to \mathrm{motive}\,(\mathrm{sup}\,a\,f)\big) \\ &\to (t : \mathrm{W}) \to \mathrm{motive}\,t, \end{aligned} $$
$$ \mathrm{W.rec}\,s\,(\mathrm{sup}\,a\,f) \to s\,a\,f\,(\lambda b.\,\mathrm{W.rec}\,s\,(f\,b)). $$
Đây là quy tắc khử của Martin-Löf. Trong Lean kiểu này là `WType β` với `β : α → Type`, với hàm tạo `WType.mk` thay cho $\mathrm{sup}$.

## Số và cây

Với các số tự nhiên, ta lấy hai nhãn, `zero` không có nhánh nào và `succ` có một nhánh. Mathlib có chúng dưới tên `WType.Natα`, với `WType.Natβ zero = Empty` và `WType.Natβ succ = Unit`. @fig:indt-w-tree vẽ cây của số 2.

::: figure fig:indt-w-tree {fig=f7-indt-w-tree width=1.0}
Hai cây W. Bên trái là số 2 dưới dạng $\mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathrm{sup}\,\mathrm{zero}\,e))$, với $e$ là hàm đi ra từ kiểu rỗng. Bên phải là cây nhị phân có gốc $5$, một lá bên trái và nút $6$ bên phải, với các nhãn trong `Option Nat` và các nhánh được đánh chỉ số bởi `Bool`.
:::

::: proposition prop:indt-nat-w (ℕ như một kiểu W)
Cho $N = \mathrm{W}_{a : \mathrm{Nat}\alpha}\,\mathrm{Nat}\beta\,a$, và định nghĩa $\mathit{to} : \mathbb{N} \to N$ và $\mathit{from} : N \to \mathbb{N}$ bởi
$$ \begin{gathered} \mathit{to}\,0 = \mathrm{sup}\,\mathrm{zero}\,e, \quad \mathit{to}\,(n + 1) = \mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathit{to}\,n), \\ \mathit{from}\,(\mathrm{sup}\,\mathrm{zero}\,f) = 0, \quad \mathit{from}\,(\mathrm{sup}\,\mathrm{succ}\,f) = \mathit{from}\,(f\,()) + 1, \end{gathered} $$
với $e : \mathrm{Empty} \to N$ là hàm đi ra từ kiểu rỗng. Khi đó $\mathit{from}\,(\mathit{to}\,n) = n$ với mọi $n$, và với tính ngoại diên của hàm, $\mathit{to}\,(\mathit{from}\,w) = w$ với mọi $w$.
:::

::: proof
Ánh xạ $\mathit{to}$ là `Nat.rec`, còn $\mathit{from}$ là `W.rec` cùng một phép phân tích trường hợp theo nhãn, nên các phương trình là các bước ι. Bằng quy nạp theo $n$, $\mathit{from}\,(\mathit{to}\,(n+1)) = \mathit{from}\,(\mathit{to}\,n) + 1 = n + 1$.

Với chiều kia, ta dùng hàm đệ quy nguyên thủy của $N$ vào các mệnh đề. Tại $\mathrm{sup}\,\mathrm{zero}\,f$, ta có $\mathit{to}\,0 = \mathrm{sup}\,\mathrm{zero}\,e$, và $e = f$ theo tính ngoại diên của hàm, vì hai hàm đi ra từ `Empty` trùng nhau tại mọi điểm. Tại $\mathrm{sup}\,\mathrm{succ}\,f$, giả thiết là $\mathit{to}\,(\mathit{from}\,(f\,b)) = f\,b$ với mỗi $b : \mathrm{Unit}$. Khi đó $\mathit{to}\,(\mathit{from}\,(\mathrm{sup}\,\mathrm{succ}\,f)) = \mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathit{to}\,(\mathit{from}\,(f\,())))$, và hàm của nó trùng với $f$ tại điểm duy nhất $()$, nên nó bằng $f$ theo tính ngoại diên của hàm.
:::

::: lean prop:indt-nat-w
:::

Mathlib có các ánh xạ này dưới tên `WType.ofNat` và `WType.toNat`, và phép tương đương dưới tên `WType.equivNat`. Một danh sách là một cây với các nhãn `Option α`, trong đó `none` không có nhánh nào và `some a` có một nhánh cho phần đuôi. Một cây nhị phân có cùng các nhãn đó, với hai nhánh tại `some a`, được đánh chỉ số bởi `Bool`:

```lean
example : WType.toNat (WType.ofNat 3) = 3 := rfl
#check WType.equivNat   -- WType.equivNat : WType WType.Natβ ≃ ℕ

def TreeB (α : Type) : Option α → Type
  | none => Empty
  | some _ => Bool
abbrev WTree (α : Type) := WType (TreeB α)
def WTree.leaf {α : Type} : WTree α := ⟨none, Empty.elim⟩
def WTree.node {α : Type} (l : WTree α) (a : α) (r : WTree α) : WTree α :=
  ⟨some a, fun b : Bool => cond b r l⟩
theorem leaf_eq {α : Type} (f : TreeB α none → WTree α) : (⟨none, f⟩ : WTree α) = WTree.leaf := by
  congr
  funext e
  exact e.elim
#print axioms leaf_eq   -- 'leaf_eq' depends on axioms: [Quot.sound]
```

Định lý `leaf_eq` nói rằng chỉ có một lá, và chứng minh của nó dùng `Quot.sound`, tiên đề mà từ đó Lean chứng minh `funext`.

## Đại số khởi đầu

Với một động cơ không phụ thuộc vào cây, hàm đệ quy nguyên thủy của một kiểu W là một phép gấp. Nó biến một cách dựng một giá trị từ một nhãn và các giá trị của các nhánh thành một hàm trên mọi cây, hàm duy nhất tuân theo phương trình gấp. Dưới đây, $\Sigma_{a : A}\,X$ là kiểu Σ $\Sigma a{:}A.X$ của @def:dept-sigma, và ta viết các cặp của nó là $\langle a, r \rangle$.

::: theorem thm:indt-w-initial (Các kiểu W là khởi đầu)
Cho $C$ là một kiểu và $c : (\Sigma_{a : A}\,(B\,a \to C)) \to C$. Khi đó $h = \mathrm{W.rec}\,(\lambda a\,f\,r.\,c\,\langle a, r \rangle) : \mathrm{W} \to C$ thỏa mãn
$$ h\,(\mathrm{sup}\,a\,f) = c\,\langle a, h \circ f \rangle $$
với mọi $a$ và $f$, như một đẳng thức định nghĩa. Với tính ngoại diên của hàm, mọi $k : \mathrm{W} \to C$ thỏa mãn cùng phương trình đó đều bằng $h$ tại mọi cây.
:::

::: proof
Theo quy tắc ι, $h\,(\mathrm{sup}\,a\,f) \to c\,\langle a, \lambda b.\,h\,(f\,b) \rangle$, và $\lambda b.\,h\,(f\,b)$ chính là $h \circ f$. Với tính duy nhất, ta chứng minh $k\,t = h\,t$ bằng quy nạp theo $t$. Tại $\mathrm{sup}\,a\,f$, giả thiết cho $k\,(f\,b) = h\,(f\,b)$ với mỗi $b : B\,a$, nên $k \circ f = h \circ f$ theo tính ngoại diên của hàm, và
$$ k\,(\mathrm{sup}\,a\,f) = c\,\langle a, k \circ f \rangle = c\,\langle a, h \circ f \rangle = h\,(\mathrm{sup}\,a\,f). $$
:::

::: lean thm:indt-w-initial
:::

Vậy $\mathrm{sup}$ làm cho $\mathrm{W}$ trở thành đại số khởi đầu của hàm tử $X \mapsto \Sigma_{a : A}\,(B\,a \to X)$. Lean có $h$ dưới tên `WType.elim C c`, và `WType.equivSigma` cho $\mathrm{W} \simeq \Sigma_{a : A}\,(B\,a \to \mathrm{W})$, với $\mathrm{sup}$ là nghịch đảo của nó.

## Những kiểu nào là kiểu W

Xét một khai báo không có chỉ số, trong đó mỗi đối số đệ quy có kiểu $(\vec{y} : \vec{B}) \to T\,\vec{p}$ và không kiểu đối số nào dùng một đối số đệ quy. Một nhãn là một hàm tạo $c_j$ cùng các giá trị cho các đối số không đệ quy của nó, và các nhánh tại nhãn đó là một đối số đệ quy $l$ cùng các giá trị cho các $\vec{y}$ của nó, với $\mathrm{Unit}$ khi $r = 0$.

Hàm đệ quy nguyên thủy của kiểu W cho một phép gấp trên $T$ mà các quy tắc ι của nó đúng theo định nghĩa, nhưng nguyên lý quy nạp cần tính ngoại diên của hàm, tính chất làm cho mọi cây $\mathrm{sup}\,\mathrm{zero}\,f$ bằng số không đã mã hóa. Với nó, phép mã hóa là một phép tương đương, như trong @prop:indt-nat-w. Các họ cần các kiểu W có chỉ số, với các nhãn tại mỗi chỉ số. Vì những lý do này, Lean, Coq và Agda lấy các khai báo quy nạp làm cơ sở và giữ `WType` như một kiểu quy nạp giữa các kiểu khác.

::: check chk:indt-w
1. Những nhãn nào và những kiểu nhánh nào làm cho các danh sách trên `α` thành một kiểu W?
2. `WType.ofNat 0` là cây nào?
:::
