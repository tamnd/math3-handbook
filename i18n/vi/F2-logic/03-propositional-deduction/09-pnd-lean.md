---
title: Suy diễn tự nhiên trong Lean
source: content/F2-logic/03-propositional-deduction/09-pnd-lean.md
source_hash: "f6b545a8"
translator: agent
reviewed_by: ""
---

## Các quy tắc dưới dạng hạng thức Lean {#sec:pnd-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của cuốn sách không phụ thuộc vào nó. Trong Lean một mệnh đề là một kiểu, và một chứng minh của nó là một hạng thức của kiểu đó ([[propositions-as-types]], @def:typ-propositions-as-types). Mỗi quy tắc của suy diễn tự nhiên trở thành một cách dựng một hạng thức, và một phép suy dẫn trở thành một chứng minh bằng hạng thức (@def:tac-term-proof). Bảng sau cho các quy tắc của @fig:pnd-rule-chart cùng dạng Lean của chúng, với các giả thiết `hp : p`, `hq : q` và tương tự.

| Quy tắc | Hạng thức Lean |
| --- | --- |
| ${\wedge}\mathrm{I}$ | `And.intro hp hq` |
| ${\wedge}\mathrm{E}$ | `h.left`, `h.right` với `h : p ∧ q` |
| ${\to}\mathrm{I}$ | `fun hp => ...`, một hàm của giả thiết |
| ${\to}\mathrm{E}$ | `h hp` với `h : p → q`, hàm được áp dụng |
| ${\vee}\mathrm{I}$ | `Or.inl hp`, `Or.inr hq` |
| ${\vee}\mathrm{E}$ | `Or.elim h f g` với `f : p → r`, `g : q → r` |
| ${\bot}\mathrm{E}$ | `False.elim h` với `h : False`, hoặc `absurd hp hnp` |
| RAA | `Classical.byContradiction h` với `h : ¬p → False` |

Quy tắc ${\to}\mathrm{I}$ là một hàm: `fun hp => t` nhận một chứng minh `hp` của `p` và trả về chứng minh `t` của `q`. Tên `hp` đóng vai trò của nhãn, và giả thiết được rút bỏ ở chỗ `fun` kết thúc. Trong Lean `¬p` là `p → False`, như trong @sec:pnd-or-negation. Quy tắc ${\vee}\mathrm{E}$ nhận hai trường hợp dưới dạng hai hàm, mỗi hàm rút bỏ giả thiết riêng của nó.

Đây là phép suy dẫn của @fig:pnd-opening dưới dạng một hạng thức. Các tên `h3`, `h2` và `h1` khớp với các nhãn của hình:

```lean
theorem contra (p q : Prop) : (p → q) → (¬q → ¬p) :=
  fun h3 h2 h1 => h2 (h3 h1)
```

Hãy đọc hạng thức từ trong ra. `h3 h1` là ${\to}\mathrm{E}$ từ $p \to q$ và $p$, nên là một chứng minh của $q$. `h2 (h3 h1)` là ${\to}\mathrm{E}$ từ $\neg q$ và $q$, nên là một chứng minh của `False`. Ba `fun` là ba bước ${\to}\mathrm{I}$. Lệnh `#print axioms contra` báo rằng chứng minh không phụ thuộc vào tiên đề nào: nó là trực giác.

Các tactic của F1 (@def:tactic) dựng cùng hạng thức đó từng bước một. Tactic `intro` là ${\to}\mathrm{I}$ đọc từ dưới lên, và `exact` cho phần còn lại của hạng thức:

```lean
example (p q : Prop) : (p → q) → (¬q → ¬p) := by
  intro h3 h2 h1
  exact h2 (h3 h1)
```

Cây bên phải của @fig:pnd-raa là một hạng thức không dùng tiên đề nào, còn luật Peirce cần `Classical.byContradiction`, vốn phụ thuộc vào tiên đề `Classical.choice`:

```lean
example (p : Prop) : ¬¬(p ∨ ¬p) :=
  fun h1 => h1 (Or.inr fun h2 => h1 (Or.inl h2))

example (p q : Prop) : ((p → q) → p) → p :=
  fun h1 => Classical.byContradiction fun h2 => h2 (h1 fun h3 => absurd h3 h2)
```

Trong hạng thức thứ hai, `h2 : ¬p` là giả thiết mà RAA rút bỏ, và `fun h3 => absurd h3 h2` là phép suy dẫn của $p \to q$ từ nó bằng ${\bot}\mathrm{E}$, như trong chứng minh của @prop:pnd-peirce. Sự tương ứng giữa phép suy dẫn và hạng thức này là tương ứng mệnh đề là kiểu của W. A. Howard [@howard1980]. Hạng thức là hạng thức chứng minh của định lý (@def:tac-proof-term), và bộ kiểm tra của Lean đóng vai trò của @alg:pnd-check.
