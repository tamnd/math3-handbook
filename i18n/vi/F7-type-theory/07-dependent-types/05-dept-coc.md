---
title: "Phép tính các cấu trúc"
source: content/F7-type-theory/07-dependent-types/05-dept-coc.md
source_hash: "bd0b0993"
translator: agent
reviewed_by: ""
---

Đỉnh trên cùng của khối lập phương có cả ba dạng phụ thuộc. Coquand và Huet đưa nó ra như một hệ duy nhất cho chương trình, mệnh đề và chứng minh [@coquand1988], và logic của Lean bắt nguồn từ nó.

::: definition def:dept-coc (Phép tính các cấu trúc)
**Phép tính các cấu trúc** $\lambda C$ là hệ kiểu thuần với các loại $*$ và $\square$, tiên đề $* : \square$, và bốn quy tắc $(*, *)$, $(\square, *)$, $(*, \square)$ và $(\square, \square)$.
:::

::: lean def:dept-coc
:::

Trong $\lambda C$ loại $*$ đóng vai trò của `Prop`, và các kiểu dữ liệu như $\mathrm{Nat}$ cũng nằm trong $*$. Quy tắc $(\square, *)$ làm cho $*$ phi vị từ (@sec:sysf-impredicative): $\Pi P{:}*.\,P \to P$ lượng hóa trên mọi mệnh đề, kể cả chính nó, và lại là một mệnh đề. `Prop` của Lean phi vị từ nhờ quy tắc $(s, \mathrm{Prop}, \mathrm{Prop})$ của @fig:dept-pts, còn các vũ trụ `Type u` của nó là vị từ. Các loại `LeanSorts` của `examples/F7/dept` cho thấy sự khác biệt:

```text
Π(P : Prop). P → P : Prop
Π(A : Type0). A → A : Type1
Π(A : Type0). Prop : Type1
```

Hệ F nằm bên trong $\lambda C$ (@prop:dept-system-f), và logic bậc cao cũng vậy. Một vị từ trên $A$ là một hạng thức $P : A \to *$, nhờ $(*, \square)$, một vị từ trên các vị từ có kind $(A \to *) \to *$, nhờ $(\square, \square)$, và một lượng từ trên các vị từ dùng $(\square, *)$. Các phép nối có các cách mã hóa của Hệ F (@sec:sysf-logic):
$$ \begin{gathered} \bot := \Pi C{:}*.\,C, \qquad A \wedge B := \Pi C{:}*.\,(A \to B \to C) \to C, \\ \exists x{:}A.\,P\,x := \Pi C{:}*.\,(\Pi x{:}A.\,P\,x \to C) \to C. \end{gathered} $$ {#eq:dept-hol}

Leibniz gọi hai vật là bằng nhau khi mọi tính chất của vật này là một tính chất của vật kia. Trong $\lambda C$ đây là một định nghĩa:
$$ \mathrm{Eq} := \lambda A{:}*.\,\lambda x{:}A.\,\lambda y{:}A.\,\Pi P{:}A \to *.\,P\,x \to P\,y, \qquad \mathrm{refl} := \lambda A{:}*.\,\lambda x{:}A.\,\lambda P{:}A \to *.\,\lambda h{:}P\,x.\,h. $$ {#eq:dept-leibniz}
Bộ kiểm tra định kiểu cả hai, kèm các đỉnh của chúng:

```text
λ(A : *). λ(x : A). λ(y : A). Π(P : A → *). P x → P y
  : Π(A : *). A → A → *
  in λC
λ(A : *). λ(x : A). λ(P : A → *). λ(h : P x). h
  : Π(A : *). Π(x : A). Π(P : A → *). P x → P x
  in λP2, λC
```

Đẳng thức này cần cả bốn quy tắc: $A \to *$ dùng $(*, \square)$, lượng từ trên $P$ dùng $(\square, *)$, và kind $\Pi A{:}*.\,A \to A \to *$ dùng $(\square, \square)$. Tính phản xạ là một chứng minh, nên nó không cần $(\square, \square)$. Trong Lean, với `Prop` thay cho $*$:

```lean
namespace Dept
def Leibniz {A : Type} (x y : A) : Prop := ∀ P : A → Prop, P x → P y
theorem Leibniz.refl {A : Type} (x : A) : Leibniz x x := fun _ h => h
theorem Leibniz.trans {A : Type} {x y z : A} (h : Leibniz x y) (k : Leibniz y z) :
    Leibniz x z :=
  fun P px => k P (h P px)
end Dept
```

Tính đối xứng cần một tính chất được chọn riêng cho mục đích đó (@exr:dept-leibniz).

::: theorem thm:dept-coc-sn (Tính chuẩn hóa mạnh của phép tính các cấu trúc) {lean="none: chứng minh tính chuẩn hóa mạnh cho phép tính các cấu trúc là dài"}
Mọi hạng thức có kiểu trong $\lambda C$ đều chuẩn hóa mạnh.
:::

Ta phát biểu định lý mà không chứng minh. Chứng minh của Coquand và Huet mở rộng các ứng viên khả quy của Chương 6 (@thm:girsn-girard) [@coquand1988]. Theo phần 1 của @thm:dept-cube, định lý bao quát cả tám đỉnh. Nó làm cho $\lambda C$ phi mâu thuẫn, vì không có hạng thức chuẩn tắc đóng nào có kiểu $\bot$ (@exr:dept-coquand1988), và nó làm cho phép chuyển đổi quyết định được (@sec:dept-checking).

::: check chk:dept-coc
1. Trong $\lambda C$, $\Pi P{:}*.\,P$ là một hạng thức có loại $*$ hay có loại $\square$?
2. Hãy viết $A \vee B$ theo kiểu của @eq:dept-hol.
3. Quy tắc nào của $\lambda C$ được dùng cho kind của $\mathrm{Eq}\,A$?
:::
