---
title: Bài tập
source: content/F7-type-theory/12-lean-kernel/exercises.md
source_hash: "5d6f7dcc"
translator: agent
reviewed_by: ""
---

::: exercise exr:lkern-expr-succ {level=1}
Hãy viết biểu thức của nhân kiểm tra của `fun x : Nat => x + 1` dưới dạng một cây gồm các hàm tạo của @def:lkern-expression, với các đối số mà bộ tinh chế làm cho tường minh (@sec:lkern-expressions). Những nút nào là `const`, nút nào là `bvar`, và những nút nào là `lit`? Hãy kiểm tra cây của bạn bằng `set_option pp.all true` và `#check`.
:::

::: exercise exr:lkern-beta-rfl {level=1}
Bước nào của @def:lkern-whnf cho `(fun x => x) 3 ≡ 3`, và bước nào cho `(let y := 3; y) ≡ 3`? Nhân kiểm tra dùng nó ở bước nào của @def:lkern-defeq?
:::

::: exercise exr:lkern-print-small {level=1}
Không dùng Lean, hãy đoán xem `#print axioms` in ra gì cho `theorem t1 (p q : Prop) (hp : p) : p ∨ q := Or.inl hp` và cho `theorem t2 (p : Prop) (h : ¬¬p) : p := (Classical.em p).elim id (fun hn => absurd hn h)`. Sau đó hãy kiểm tra trong Lean.
:::

::: exercise exr:lkern-heights {level=1}
Lấy `def a : Nat := 1`, `def b : Nat := a + a` và `def c : Nat := b`. Định nghĩa nào trong ba định nghĩa này có độ cao lớn nhất? Trong phép kiểm tra `c ≡ b`, nhân kiểm tra mở định nghĩa nào ra trước, và nó có bao giờ mở `a` ra không?
:::

::: exercise exr:lkern-eta-pair {level=2}
Với `p : Nat × Nat`, hãy liệt kê các bước của @def:lkern-defeq chứng minh `p ≡ (p.1, p.2)`, và các bước chứng minh `(fun q : Nat × Nat => q) ≡ (fun q => (q.1, q.2))`. Bước nào cần η cho hàm, và bước nào cần η cho cấu trúc?
:::

::: exercise exr:lkern-axioms-std {level=2}
`#print axioms Nat.add_comm` in ra rằng nó không phụ thuộc vào tiên đề nào, còn `#print axioms Classical.em` in ra cả ba tiên đề. Hãy giải thích cả hai câu trả lời từ các chứng minh: `Nat.add_comm` được chứng minh như thế nào, và mỗi tiên đề đi vào `Classical.em` ở đâu?
:::

::: exercise exr:lkern-funext-steps {level=2}
Cho `f := fun n : Nat => 0 + n` và `g := fun n : Nat => n`, và `h : ∀ n, f n = g n` là chứng minh `Nat.zero_add`. `f` và `g` có bằng nhau theo định nghĩa không? Hãy viết hạng thức `funext h` như trong @thm:lkern-funext, và liệt kê các bước mà nhờ đó nhân kiểm tra xét rằng kiểu của nó là `f = g`.
:::

::: exercise exr:lkern-quot-iota {level=2}
Cho `r x y := x % 2 = y % 2` trên `Nat`, và `F := Quot.lift (fun n => n % 2) (fun x y h => h)`. Hãy rút gọn `F (Quot.mk r 7)` từng bước một. Vì sao Lean chấp nhận `F (Quot.mk r 7) = 1` bằng `rfl` nhưng từ chối `F q = 1` bằng `rfl` với một biến `q : Quot r`?
:::

::: exercise exr:lkern-read-export {level=2}
Các dòng dưới đây là một phần của bản xuất của `Tiny.lean` (@sec:lkern-print-axioms), trong đó các biểu thức 4, 5, 10, 16 và 22 là `P`, `z`, `bvar 0`, `s` và `two`. Hãy dựng lại kiểu và giá trị của định lý dưới dạng các cây, và gọi tên định lý đó.

```text
{"app":{"arg":5,"fn":16},"ie":19}
{"app":{"arg":19,"fn":16},"ie":20}
{"app":{"arg":20,"fn":4},"ie":21}
{"app":{"arg":22,"fn":4},"ie":23}
{"forallE":{"binderInfo":"default","body":23,"name":16,"type":21},"ie":24}
{"ie":25,"lam":{"binderInfo":"default","body":10,"name":16,"type":21}}
{"thm":{"all":[15],"levelParams":[],"name":15,"type":24,"value":25}}
```
:::

::: exercise exr:lkern-native-decide {level=2}
Một định lý `nd` được chứng minh bằng `native_decide`. `#print axioms nd` in ra gì trong Lean 4.36.0, và kiểu của tiên đề đó là gì? Vì sao `checkaxioms` của math3-lean từ chối `nd` (@prop:m3l-axioms-check), dù mệnh đề là đúng? Hãy đưa ra một mệnh đề sai mà `native_decide` chứng minh được, và nói thuộc tính nào làm điều đó trở nên có thể.
:::

::: exercise exr:lkern-compute-axioms {level=2 compute=true}
Hãy viết một tệp Lean có ba định lý: một định lý chứng minh bằng `rfl`, một định lý dùng `funext` và một định lý dùng `Classical.em`. Hãy xuất nó bằng `leanexport` cùng với tên của ba định lý, chạy `lkern -axioms` trên bản xuất, và so sánh mỗi dòng với `#print axioms` trong Lean. Sau đó hãy chạy `lkern -check` và nói nó dừng ở đâu, và vì sao.
:::

::: exercise exr:lkern-diaconescu-lean {level=2 lean=true}
Hãy viết chứng minh của @thm:lkern-diaconescu trong Lean bằng `Classical.choose` và `Classical.choose_spec`, không dùng `Classical.em`, và kiểm tra bằng `#print axioms` rằng nó phụ thuộc vào `propext`, `Classical.choice` và `Quot.sound`.
:::

::: lean exr:lkern-diaconescu-lean
:::

::: exercise exr:lkern-diaconescu-bool {level=3}
Hãy chứng minh @thm:lkern-diaconescu với các vị từ $U\,b := (b = \mathrm{true}) \vee p$ và $V\,b := (b = \mathrm{false}) \vee p$ trên `Bool` thay cho `Prop`. Những bước nào thay đổi? Có còn cần `propext` không?
:::

::: exercise exr:lkern-funext-proof {level=3}
Hãy chứng minh @thm:lkern-funext trong một nhân kiểm tra không có η cho hàm (không có bước 8 của @def:lkern-defeq): hãy chỉ ra rằng khi đó cùng hạng thức ấy chứng minh $(\lambda x.\,f\,x) = (\lambda x.\,g\,x)$. Hãy chỉ ra rằng trong một nhân kiểm tra như vậy, `funext` đúng với mọi $f$ và $g$ khi và chỉ khi $f = \lambda x.\,f\,x$ chứng minh được với mọi $f$.
:::

::: exercise exr:lkern-axiom-closure-go {level=3}
Hãy chứng minh rằng @alg:lkern-axioms cho mỗi khai báo $d$ của một bản xuất tập $D(d)$ của @def:lkern-axiom-dependency. Hãy dùng sự kiện rằng phương pháp của Tarjan hoàn tất mỗi thành phần liên thông mạnh sau các thành phần mà nó có cạnh đi tới.
:::

::: exercise exr:lkern-eta-structure-proof {level=3}
Chứng minh của @prop:lkern-eta-structure giả sử rằng phép kiểm tra đi tới bước 9 với $t$ ở nguyên dạng ban đầu. Hãy chứng minh mệnh đề cho một hạng thức $t$ có đầu là một định nghĩa, bằng quy nạp theo số bước δ mà phép kiểm tra thực hiện trên $t$. Hãy chứng minh nó cả cho một $t$ có dạng chuẩn tắc đầu yếu là một phép áp dụng hàm tạo $S.\mathrm{mk}\,\vec{p}\,\vec{a}$.
:::

::: exercise exr:lkern-diaconescu1975 {level=4 source=diaconescu1975}
Diaconescu đã chứng minh rằng một topos trong đó tiên đề chọn đúng là một topos Boole. Hãy viết lập luận của ông trong lý thuyết tập hợp: với một mệnh đề $p$, đặt $A = \{x \in \{0, 1\} \mid x = 0 \vee p\}$ và $B = \{x \in \{0, 1\} \mid x = 1 \vee p\}$, và lấy một hàm chọn trên $\{A, B\}$. Hãy chứng minh $p \vee \neg p$, và nói tiên đề nào của lý thuyết tập hợp đóng vai trò của `propext` và của `funext`.
:::

::: exercise exr:lkern-carneiro2019 {level=4 source=carneiro2019}
Carneiro chỉ ra rằng phép kiểm tra của nhân kiểm tra, khi được dùng trong quy tắc chuyển đổi thay cho đẳng thức định nghĩa, làm mất tính bảo toàn kiểu qua rút gọn. Cho $\alpha$, $\beta$ và $\gamma$ là các kiểu với $\alpha \Leftrightarrow \beta$ và $\beta \Leftrightarrow \gamma$ trong phép kiểm tra nhưng không có $\alpha \Leftrightarrow \gamma$, như trong @sec:cic-limits, và cho $e : \gamma$. Dùng $\mathrm{id}_\alpha$ và $\mathrm{id}_\beta$, hãy dựng một hạng thức mà phép kiểm tra chấp nhận ở kiểu $\alpha$ và rút gọn về một hạng thức mà nó từ chối ở kiểu $\alpha$.
:::
