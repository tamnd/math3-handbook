---
title: "Logic bậc hai xem như kiểu"
source: content/F7-type-theory/05-system-f/04-sysf-logic.md
source_hash: "f5f32559"
translator: agent
reviewed_by: ""
---

Chương 3 đọc các kiểu đơn giản như công thức và các hạng thức như chứng minh. Cùng cách đọc ấy áp dụng cho Hệ F cho ta một logic trong đó một biến kiểu $X$ là một biến chạy trên các mệnh đề, và $\forall X.A$ nói rằng $A$ đúng với mọi mệnh đề $X$.

## Logic

**Logic mệnh đề bậc hai** có các công thức của @def:sysf-types, với $X, Y, \dots$ được đọc như các biến mệnh đề. Các quy tắc của nó trong suy diễn tự nhiên là các quy tắc cho $\to$ của Chương 3 và hai quy tắc cho $\forall$. Từ $A$, với $X$ không tự do trong giả thiết mở nào, suy ra $\forall X.A$; và từ $\forall X.A$ suy ra $A[X := B]$ với mọi công thức $B$. Đây là các quy tắc định kiểu của Hệ F với các hạng thức bị xóa đi. Điều kiện phụ của ${\forall}\mathrm{I}$ là điều kiện biến riêng của F2 (@def:fnd-eigenvariable), áp cho một biến chạy trên các mệnh đề. Chứng minh của @thm:cuho-curry-howard vẫn đi qua với hai quy tắc mới: một công thức $A$ suy diễn được từ các giả thiết $B_1, \dots, B_k$ khi và chỉ khi có một hạng thức $M$ với $x_1 : B_1, \dots, x_k : B_k \vdash M : A$.

Thể hiện $B$ trong ${\forall}\mathrm{E}$ có thể là một công thức bất kỳ, kể cả một công thức chứa chính $\forall X.A$ (@sec:sysf-impredicative).

## Các phép nối

Logic này chỉ có $\to$ và $\forall$. Các phép nối khác là các kiểu của @def:sysf-encoding, được đọc như công thức: $A \wedge B$ là kiểu tích, $A \vee B$ là kiểu tổng và $\bot$ là kiểu rỗng. Lượng từ tồn tại là thêm một phép nữa:
$$ \exists Y.A = \forall X.(\forall Y.A \to X) \to X, \qquad X \text{ không tự do trong } A. $$
Mỗi định nghĩa nói phép nối đó dùng được vào việc gì. Một chứng minh của $A \vee B$ là một cách chứng minh một $X$ bất kỳ từ một chứng minh của $X$ từ $A$ và một chứng minh của $X$ từ $B$. Một chứng minh của $\exists Y.A$ chứng minh mọi $X$ suy ra được từ $A$ với một $Y$ tùy ý.

::: proposition prop:sysf-connectives (Các phép nối được định nghĩa)
Với các định nghĩa này, các quy tắc đưa vào và loại bỏ của $\wedge$, $\vee$, $\bot$ và $\exists$ suy diễn được trong Hệ F. Viết bằng hạng thức:

1. Nếu $\Gamma \vdash M : A$ và $\Gamma \vdash N : B$ thì $\Gamma \vdash \Lambda X.\lambda k{:}A \to B \to X.k\,M\,N : A \wedge B$. Nếu $\Gamma \vdash P : A \wedge B$ thì $\Gamma \vdash P\,[A]\,(\lambda a{:}A.\lambda b{:}B.a) : A$, và với $B$ cũng vậy.
2. Nếu $\Gamma \vdash M : A$ thì $\Gamma \vdash \Lambda X.\lambda f{:}A \to X.\lambda g{:}B \to X.f\,M : A \vee B$, và với $B$ cũng vậy. Nếu $\Gamma \vdash P : A \vee B$, $\Gamma, x : A \vdash N_1 : C$ và $\Gamma, y : B \vdash N_2 : C$ thì $\Gamma \vdash P\,[C]\,(\lambda x{:}A.N_1)\,(\lambda y{:}B.N_2) : C$.
3. Nếu $\Gamma \vdash P : \bot$ thì $\Gamma \vdash P\,[C] : C$.
4. Nếu $\Gamma \vdash M : A[Y := B]$ thì $\Gamma \vdash \Lambda X.\lambda k{:}(\forall Y.A \to X).k\,[B]\,M : \exists Y.A$. Nếu $\Gamma \vdash P : \exists Y.A$ và $\Gamma, y : A \vdash N : C$ với $Y$ không tự do trong $\Gamma$ hay $C$ thì $\Gamma \vdash P\,[C]\,(\Lambda Y.\lambda y{:}A.N) : C$.

Các đường vòng của Chương 3 rút gọn bằng $\beta$ và $\beta\forall$; với $\exists$, phép loại bỏ áp lên một phép đưa vào rút gọn về $N[Y := B][y := M]$.
:::

::: proof
Chọn biến ràng buộc $X$ không tự do trong $\Gamma$, $A$, $B$, $C$, $M$ và $N$. Trong phần 1, $k\,M\,N : X$ trong ngữ cảnh $\Gamma, k : A \to B \to X$; khi đó ${\to}\mathrm{I}$ và ${\forall}\mathrm{I}$ cho $A \wedge B$, vì $X \notin \operatorname{FTV}(\Gamma)$. Thể hiện $P\,[A]$ có kiểu $(A \to B \to A) \to A$. Phần 2 làm giống hệt với $A \to X$ và $B \to X$, và thể hiện $P\,[C]$ có kiểu $(A \to C) \to (B \to C) \to C$. Phần 3 là một bước ${\forall}\mathrm{E}$. Trong phần 4, $k\,[B] : A[Y := B] \to X$, nên $k\,[B]\,M : X$. Với phép loại bỏ, $\Gamma \vdash \lambda y{:}A.N : A \to C$, và ${\forall}\mathrm{I}$ áp dụng được vì $Y$ không tự do trong $\Gamma$, cho ta $\Lambda Y.\lambda y{:}A.N : \forall Y.A \to C$, vì $Y$ không tự do trong $C$. Thể hiện $P\,[C]$ có kiểu $(\forall Y.A \to C) \to C$.

Về các phép rút gọn của $\wedge$ và $\vee$, xem @sec:sysf-encodings. Với $\exists$, hạng thức $(\Lambda X.\lambda k.k\,[B]\,M)\,[C]\,(\Lambda Y.\lambda y{:}A.N)$ đi một bước $\beta\forall$ và một bước $\beta$ tới $(\Lambda Y.\lambda y{:}A.N)\,[B]\,M$, rồi một bước $\beta\forall$ và một bước $\beta$ tới $N[Y := B][y := M]$.
:::

::: lean prop:sysf-connectives
:::

Các định nghĩa cho ta các quy tắc và các phép rút gọn đường vòng của chúng, nhưng không cho mọi đẳng thức mà một kiểu tích có thể có. Với một biến $p$ có kiểu $A \wedge B$, cặp gồm $\mathrm{fst}\,p$ và $\mathrm{snd}\,p$ có dạng chuẩn tắc $\Lambda X.\lambda k.k\,(p\,[A]\,(\lambda a.\lambda b.a))\,(p\,[B]\,(\lambda a.\lambda b.b))$, với các kiểu của $k$, $a$ và $b$ được lược đi. Đây không phải là $p$, nên theo @thm:sysf-church-rosser nó không $\beta$-bằng $p$.

Công thức $\bot = \forall X.X$ nói rằng mọi mệnh đề đều đúng. Một hạng thức đóng chuẩn tắc của nó sẽ là $\Lambda X.N$ với $\vdash N : X$ và $N$ đóng và chuẩn tắc, nên $N$ sẽ là một $\lambda$ hoặc một $\Lambda$, và không cái nào có kiểu $X$. Vậy $\bot$ không có hạng thức đóng chuẩn tắc nào. Một khi Chương 6 chỉ ra rằng mọi hạng thức đều có dạng chuẩn tắc, điều này cho ta tính phi mâu thuẫn của logic mệnh đề bậc hai, như @prop:cuho-consistency đã làm cho logic của Chương 3.

## Cùng các định nghĩa trong Lean

Trong Lean, một mệnh đề có thể lượng hóa trên mọi mệnh đề (@sec:sysf-impredicative). Vậy ta có thể viết các định nghĩa trong Lean và chứng minh chúng tương đương với các phép nối của Lean mà không cần tiên đề nào:

```lean
def ImpAnd (A B : Prop) : Prop := ∀ C : Prop, (A → B → C) → C
def ImpFalse : Prop := ∀ C : Prop, C

theorem impAnd_iff (A B : Prop) : ImpAnd A B ↔ A ∧ B :=
  Iff.intro (fun h => h (A ∧ B) (fun a b => ⟨a, b⟩))
    (fun ⟨a, b⟩ _ k => k a b)

theorem impFalse_iff : ImpFalse ↔ False :=
  Iff.intro (fun h => h False) (fun h => h.elim)

#print axioms impAnd_iff  -- does not depend on any axioms
```

Chiều thứ nhất của `impAnd_iff` là thể hiện tại $C = A \wedge B$, với cặp làm đối số.

::: check chk:sysf-logic
1. Hãy viết hạng thức có kiểu $A \wedge B \to B \wedge A$ bằng các định nghĩa ở trên.
2. Hãy cho một hạng thức đóng có kiểu $\exists Y.Y$, và nói vì sao công thức này đúng.
3. Vì sao $Y$ không được tự do trong $C$ trong phép loại bỏ của $\exists$?
:::
