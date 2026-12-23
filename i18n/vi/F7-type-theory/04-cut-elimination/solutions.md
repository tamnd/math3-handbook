---
title: Lời giải
source: content/F7-type-theory/04-cut-elimination/solutions.md
source_hash: "8159276b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cutel-sequents
1. $\mathrm{R}{\to}$ hai lần trên tiên đề: $p, q \Rightarrow p$ bằng $\mathrm{Ax}$, rồi $p \Rightarrow q \to p$ và $\Rightarrow p \to (q \to p)$ bằng $\mathrm{R}{\to}$.
2. $\mathrm{L}{\vee}$ trên $p \vee q$, $\mathrm{R}{\vee}_1$ và $\mathrm{R}{\vee}_2$. Chỉ có $\mathrm{L}{\vee}$ dẫn tới một phép suy dẫn: các tiền đề $p \Rightarrow q \vee p$ và $q \Rightarrow q \vee p$ của nó suy ra bằng $\mathrm{R}{\vee}_2$ và $\mathrm{R}{\vee}_1$ trên các tiên đề. Tiền đề $p \vee q \Rightarrow q$ của $\mathrm{R}{\vee}_1$ không suy dẫn được, vì quy tắc duy nhất của nó là $\mathrm{L}{\vee}$ cần $p \Rightarrow q$, và $p \vee q \Rightarrow p$ thất bại theo cùng cách.
3. Không: các vế trái là các đa tập khác nhau, một đa tập có hai bản sao của $p$. Không dãy suy diễn nào suy dẫn được, vì mỗi dãy cần $\Rightarrow q$ khi bên trái chỉ có các bản sao của $p$, và không quy tắc nào kết thúc bằng $p, \ldots, p \Rightarrow q$.
:::

::: answer chk:cutel-structural
1. Mọi dãy suy diễn của phép suy dẫn nhận thêm $r$ ở bên trái; các quy tắc và chiều cao giữ nguyên: $p \wedge q, r \Rightarrow q \wedge p$ bằng $\mathrm{L}{\wedge}$ từ $p, q, r \Rightarrow q \wedge p$, bằng $\mathrm{R}{\wedge}$ từ các tiên đề $p, q, r \Rightarrow q$ và $p, q, r \Rightarrow p$.
2. Phép suy dẫn là $\mathrm{L}{\to}$ trên $p \to q$ với các tiền đề $p \to q, p \Rightarrow p$ và $p, q \Rightarrow q$, cả hai đều là tiên đề. Phần 3 thay $p \to q$ bằng $q$ và cho $p, q \Rightarrow q$, chính là tiền đề phải.
3. Trong trường hợp $A = B \to D$ của phép co, tiền đề phải $\Gamma, A, D \Rightarrow C$ có một bản sao của $A$ cần được thay bằng $D$, và phần 3 làm việc này. Tiền đề trái giữ cả hai bản sao của $A$, nên giả thiết quy nạp áp dụng trực tiếp cho nó. Một dạng của phần 3 cho tiền đề trái sẽ nói rằng $\Gamma, A \to B \Rightarrow C$ cho $\Gamma, A \to B \Rightarrow A$, điều này sai: $p \to q \Rightarrow p \to q$ suy dẫn được còn $p \to q \Rightarrow p$ thì không.
:::

::: answer chk:cutel-translation
1. Không có cắt nào. Mọi phép loại bỏ trong hạng thức đều có một biến làm phần chính: $x$ trong $x z$ và $y$ trong $y (x z)$. Đối số $x z$ không phải là một phần chính.
2. $\mathrm{L}{\wedge}$ trên $x_1$ với hạng thức tiền đề $\langle x_3, x_2 \rangle$ trong ngữ cảnh $x_2 : p, x_3 : q$, với phép thế $\operatorname{fst} x_1$ cho $x_2$ và $\operatorname{snd} x_1$ cho $x_3$: hạng thức là $\langle \operatorname{snd} x_1, \operatorname{fst} x_1 \rangle$.
3. Nếu tiền đề trái có hạng thức đóng $N$ và tiền đề phải có hạng thức $P$ trong $x : p \to p$ thì redex là $(\lambda x{:}p \to p.P) N$.
:::

::: answer chk:cutel-hauptsatz
1. Trường hợp 1, vì $d_1$ kết thúc bằng một tiên đề. Khi đó công thức cắt $p$ nằm trong $\Gamma$, và phép cắt trở thành một phép co của $p$ trong tiền đề phải.
2. Một phép cắt trên $q$ giữa tiền đề $\Gamma \Rightarrow q$ của $\mathrm{R}{\vee}_2$ và tiền đề phải $\Gamma, q \Rightarrow C$ của $\mathrm{L}{\vee}$.
3. $10 \cdot 2^{11} - 9 = 20471$, giá trị mà `seq -growth 11` in ra.
:::

::: answer chk:cutel-consequences
1. Quy tắc cuối cùng của nó sẽ là một quy tắc phải cho $\vee$, với tiền đề $\Rightarrow p$ hoặc $\Rightarrow q$. Không tiền đề nào suy dẫn được: vế trái rỗng, vế phải là một nguyên tử, và không quy tắc nào của LJ có một kết luận như vậy.
2. $q$. Phần bên trái cho $q$ bằng $\mathrm{L}{\wedge}$, và $q \Rightarrow q \vee r$ bằng $\mathrm{R}{\vee}_1$. Nguyên tử $q$ là nguyên tử chung duy nhất của $p \wedge q$ và $q \vee r$. Chương trình cho cùng kết quả.
3. Các công thức con là $p \to p$ và $p$, nên $s = 2$ và cận là $2 \cdot 2^2 = 8$. Phép suy dẫn có chiều cao nhỏ nhất có chiều cao $2$.
:::

::: answer chk:cutel-g4ip
1. $\mathrm{L}{\wedge}{\to}$, với tiền đề $p \to (q \to r), p, q \Rightarrow r$. Sau đó $\mathrm{L}0{\to}$ hai lần và một tiên đề hoàn tất phép suy dẫn.
2. $w((p \vee q) \to r) = (1 + 1 + 1) + 1 + 1 = 5$, và $w(p \to r) = w(q \to r) = 3$. Cả hai đều nhỏ hơn $5$.
3. Mỗi tiền đề có trọng số nhỏ hơn kết luận của nó theo thứ tự $\prec$, và $\prec$ là một thứ tự ngặt, nên các trọng số trên một nhánh giảm thực sự. Hai dãy suy diễn bằng nhau có cùng trọng số.
:::

::: answer chk:cutel-lk
1. $\mathrm{R}{\vee}$ cho $\Rightarrow p, \neg p$, $\mathrm{R}{\to}$ cho $p \Rightarrow p, \bot$, và đây là một tiên đề.
2. $p = 1$ và $q = 0$. Phép tìm kiếm áp dụng $\mathrm{L}{\to}$ cho $(p \to q) \to p$: tiền đề trái $\Rightarrow q, p \to q$ trở thành $p \Rightarrow q, q$ bằng $\mathrm{R}{\to}$, một dãy suy diễn gồm các nguyên tử không phải là tiên đề, và phép gán làm $p$ đúng và $q$ sai.
3. Chứng minh cần mọi quy tắc đều khả nghịch, để một phép bác bỏ một tiền đề là một phép bác bỏ kết luận và một phép tìm kiếm thất bại cho một phép gán bác bỏ. Trong LJ, các quy tắc $\mathrm{R}{\vee}_1$, $\mathrm{R}{\vee}_2$ và tiền đề trái của $\mathrm{L}{\to}$ không khả nghịch, và một dãy suy diễn có thể đúng dưới mọi phép gán mà vẫn không suy dẫn được, chẳng hạn $\Rightarrow p \vee \neg p$. Một phép tìm kiếm thất bại trong LJ không cho phép gán bác bỏ nào; các phản mô hình cho LJ là các mô hình Kripke của Chương 3.
:::

## Bài tập

::: solution exr:cutel-swap
Quy tắc cuối cùng có thể là $\mathrm{L}{\wedge}$ trên $(p \vee q) \wedge r$ hoặc $\mathrm{R}{\wedge}$; cả hai đều dẫn tới phép suy dẫn. Phép suy dẫn mà `seq -prove "(p ∨ q) ∧ r ⇒ r ∧ (q ∨ p)"` in ra dùng $\mathrm{L}{\wedge}$ trước:

```text
L∧   (p ∨ q) ∧ r ⇒ r ∧ (q ∨ p)
  L∨   p ∨ q, r ⇒ r ∧ (q ∨ p)
    R∧   r, p ⇒ r ∧ (q ∨ p)
      Ax   r, p ⇒ r
      R∨2  r, p ⇒ q ∨ p
        Ax   r, p ⇒ p
    R∧   r, q ⇒ r ∧ (q ∨ p)
      Ax   r, q ⇒ r
      R∨1  r, q ⇒ q ∨ p
        Ax   r, q ⇒ q
rules 10, sequents tried 11
```

Một phép suy dẫn kết thúc bằng $\mathrm{R}{\wedge}$ có các tiền đề $(p \vee q) \wedge r \Rightarrow r$, bằng $\mathrm{L}{\wedge}$ trên một tiên đề, và $(p \vee q) \wedge r \Rightarrow q \vee p$, bằng $\mathrm{L}{\wedge}$ và $\mathrm{L}{\vee}$ như trên.
:::

::: solution exr:cutel-last-rule
1. $\mathrm{L}{\wedge}$ trên $p \wedge q$, $\mathrm{R}{\vee}_1$ và $\mathrm{R}{\vee}_2$. Cả ba đều có thể kết thúc một phép suy dẫn: chẳng hạn $\mathrm{R}{\vee}_1$ trên $\mathrm{L}{\wedge}$ trên tiên đề $p, q \Rightarrow p$.
2. Chỉ có $\mathrm{L}{\to}$ trên $p \to q$; tiên đề cần $q$ ở bên trái. Nó kết thúc một phép suy dẫn, với các tiên đề $p \to q, p \Rightarrow p$ và $p, q \Rightarrow q$ làm tiền đề.
3. $\mathrm{L}{\bot}$ và $\mathrm{R}{\wedge}$. Cả hai đều kết thúc phép suy dẫn: $\mathrm{L}{\bot}$ ngay lập tức, và $\mathrm{R}{\wedge}$ với $\mathrm{L}{\bot}$ cho mỗi tiền đề.
:::

::: solution exr:cutel-cut-formula
Hạng thức là một phép áp dụng mà hàm $\lambda x{:}p \to p.x$ của nó không phải là một biến, nên phép dịch chứng minh kiểu của hàm trước rồi cắt nó vào. Công thức cắt là kiểu đó, $(p \to p) \to p \to p$. Phép suy dẫn có $13$ quy tắc. Việc khử phép cắt tương ứng với bước $(\lambda x{:}p \to p.x)(\lambda y{:}p.y) \to_\beta \lambda y{:}p.y$; chương trình báo `cut on (p → p) → p → p: premises of 5 and 7 rules, 13 steps, 2 rules after`, và phép suy dẫn không có cắt có hạng thức $\lambda x_1{:}p.x_1$, chính là kết quả rút gọn, sai khác tên của biến.
:::

::: solution exr:cutel-translate
Hai phép trừu tượng hóa cho $\mathrm{R}{\to}$ hai lần. Phép áp dụng $x\,(\operatorname{snd} y)$ có biến $x$ làm phần chính, nên nó trở thành $\mathrm{L}{\to}$ trên $q \to r$. Tiền đề trái của nó chứng minh đối số $\operatorname{snd} y$, mà phần chính là biến $y$, nên nó trở thành $\mathrm{L}{\wedge}$ trên $p \wedge q$ trên một tiên đề. Không có cắt nào. `seq -cut` in ra

```text
R→   ⇒ (q → r) → p ∧ q → r
  R→   q → r ⇒ p ∧ q → r
    L→   q → r, p ∧ q ⇒ r
      L∧   q → r, p ∧ q ⇒ q
        Ax   q → r, p, q ⇒ q
      Ax   p ∧ q, r ⇒ r
rules 6, cuts 0
```

và đọc ngược lại hạng thức $\lambda x_1{:}q \to r.\lambda x_2{:}p \wedge q.x_1\,(\operatorname{snd} x_2)$, cùng hạng thức đó, sai khác tên của các biến.
:::

::: solution exr:cutel-eliminate-hand
Bước 1: tiền đề trái kết thúc bằng $\mathrm{R}{\wedge}$ và tiền đề phải kết thúc bằng $\mathrm{L}{\wedge}$ trên $p \wedge p$, nên trường hợp 3 áp dụng được. Phép cắt trở thành một phép cắt trên $p$ giữa $p, p \Rightarrow p$ (tiền đề thứ nhất của $\mathrm{R}{\wedge}$, được làm yếu bằng $p$) và tiền đề $p, p, p \Rightarrow p$ của $\mathrm{L}{\wedge}$. Sau đó là một phép cắt trên $p$ giữa tiền đề thứ hai $p \Rightarrow p$ của $\mathrm{R}{\wedge}$ và kết quả.

Bước 2: phép cắt mới thứ nhất có một tiên đề ở bên trái, trường hợp 1. Nó trở thành một phép co của $p$ trong $p, p, p \Rightarrow p$, cho tiên đề $p, p \Rightarrow p$.

Bước 3: phép cắt thứ hai có tiên đề $p \Rightarrow p$ ở bên trái, lại là trường hợp 1, và phép co cho tiên đề $p \Rightarrow p$.

Ba bước để lại một quy tắc. Cùng với $\mathrm{R}{\to}$ ở dưới nó, phép suy dẫn là $\mathrm{R}{\to}$ trên tiên đề $p \Rightarrow p$, của hạng thức $\lambda x_1{:}p.x_1$. Chương trình in ra `cut on p ∧ p: premises of 3 and 2 rules, 3 steps, 1 rules after`.
:::

::: solution exr:cutel-not-invertible
1. Lấy $(p \to q) \to r \Rightarrow (p \to q) \to r$. Nó suy dẫn được trong G4ip; `seq -prove` cho

```text
R→   (p → q) → r ⇒ (p → q) → r
  L→→  (p → q) → r, p → q ⇒ r
    R→   p → q, q → r ⇒ p → q
      L0→  p → q, q → r, p ⇒ q
        Ax   q → r, p, q ⇒ q
    Ax   p → q, r ⇒ r
rules 6, sequents tried 6
```

Quy tắc $\mathrm{L}{\to}{\to}$ trên $(p \to q) \to r$ áp dụng được cho chính dãy suy diễn cuối, với tiền đề trái $q \to r \Rightarrow p \to q$, và `seq -prove "q → r ⇒ p → q"` không tìm được phép suy dẫn nào, với nhánh thất bại $q \to r \Rightarrow p \to q$, $q \to r, p \Rightarrow q$.

2. Thuật toán áp dụng $\mathrm{R}{\to}$ trước $\mathrm{L}{\to}{\to}$, vì $\mathrm{R}{\to}$ khả nghịch. Sau đó $p \to q$ nằm ở bên trái, và tiền đề trái của $\mathrm{L}{\to}{\to}$ suy dẫn được.
:::

::: solution exr:cutel-interpolant
1. $q$. Phần bên trái cho $p$ và $p \to q$, nên cho $q$; với $q$, phần bên phải cho $r \wedge s$ và do đó cho $r$. Các nguyên tử chung của $p \wedge (p \to q)$ và của $q \to r \wedge s$, $r$ chỉ có $q$.
2. $q$, như trong @chk:cutel-consequences.
3. Dãy suy diễn suy dẫn được, nên định lý cho một công thức nội suy. Các nguyên tử của nó phải xuất hiện trong $p$ và trong $q \to q$, và không có nguyên tử nào như vậy. Công thức $\top$ là một công thức nội suy: $p \Rightarrow \top$ và $\top \Rightarrow q \to q$ suy dẫn được.
:::

::: solution exr:cutel-de-morgan
Bộ chứng minh suy dẫn được ba luật đầu, với $9$, $8$ và $10$ quy tắc, và thất bại trên $\neg(p \wedge q) \to \neg p \vee \neg q$:

```text
no derivation, 8 sequents tried; a failed branch:
0  ⇒ ¬(p ∧ q) → ¬p ∨ ¬q
1  ¬(p ∧ q) ⇒ ¬p ∨ ¬q
2  p → ¬q ⇒ ¬p ∨ ¬q
3  p → ¬q ⇒ ¬p
4  p → ¬q, p ⇒ ⊥
5  p, ¬q ⇒ ⊥
```

Quy tắc $\mathrm{L}{\wedge}{\to}$ biến $\neg(p \wedge q)$ thành $p \to \neg q$, và sau đó phép tìm kiếm phải chọn một vế của phép tuyển. Nhánh cho $\neg p$ cần $\bot$ từ $p$ và $\neg q$, điều không thể khi không có $q$; nhánh cho $\neg q$ thất bại theo cùng cách. Sự thất bại phản ánh tính chất tuyển: một chứng minh sẽ phải quyết định cái nào trong $\neg p$ và $\neg q$ đúng chỉ từ $\neg(p \wedge q)$. Một mô hình Kripke của Chương 3 với một gốc không có gì đúng và hai thế giới ở trên nó, một thế giới có $p$ và một thế giới có $q$, bác bỏ luật này. Trong LK, `seq -lk` suy dẫn được nó:

```text
R→   ⇒ ¬(p ∧ q) → ¬p ∨ ¬q
  L→   ¬(p ∧ q) ⇒ ¬p ∨ ¬q
    R∨   ⇒ ¬p ∨ ¬q, p ∧ q
      R∧   ⇒ p ∧ q, ¬p, ¬q
        R→   ⇒ ¬p, ¬q, p
          Ax   p ⇒ ¬q, p, ⊥
        R→   ⇒ ¬p, ¬q, q
          R→   p ⇒ ¬q, q, ⊥
            Ax   p, q ⇒ q, ⊥, ⊥
    L⊥   ⊥ ⇒ ¬p ∨ ¬q
```

Mỗi dòng cho thấy kết luận của quy tắc của nó, với các công thức theo thứ tự mà chương trình giữ.
:::

::: solution exr:cutel-growth-g4ip
`seq -growth 12` cho cột $1$, $9$, $27$, $75$, $195$, $483$, $1155$, $2691$, $6147$, $13827$, $30723$, $67587$, $147459$. Các thương $(g_n - 3)/2^n = 3n$ gợi ý
$$ g_n = 3n \cdot 2^n + 3 \qquad (n \geq 1), $$
và công thức đúng với mọi $n$ từ $1$ đến $12$: chẳng hạn $g_{12} = 36 \cdot 4096 + 3 = 147459$. Nó không đúng với $n = 0$, khi phép suy dẫn chỉ là một tiên đề. Tỉ số $g_n / (10 \cdot 2^n - 9)$ tiến ra vô cực như $3n/10$, nên các phép suy dẫn của bộ chứng minh lớn hơn các phép suy dẫn không có cắt của @prop:cutel-growth một thừa số tăng theo $n$. Đây là một phép đo của một bộ chứng minh trên một họ; ta không chứng minh công thức này.
:::

::: solution exr:cutel-lean-term
```lean
import Mathlib.Tactic.ITauto

theorem f16 (A : Prop) : ¬¬(¬¬A → A) := by itauto
#print axioms f16  -- does not depend on any axioms

theorem f16term (A : Prop) : ¬¬(¬¬A → A) :=
  fun h => h (fun nna => (nna (fun a => h (fun _ => a))).elim)
#print axioms f16term  -- does not depend on any axioms
```

Trong hạng thức, $h$ bác bỏ $\neg\neg A \to A$. Để đạt tới $\bot$, áp dụng $h$ cho một hàm đưa $nna : \neg\neg A$ tới một chứng minh của $A$. Chứng minh đó áp dụng $nna$ cho một phép bác bỏ $A$: cho $a : A$, hàm hằng bằng $a$ là một chứng minh của $\neg\neg A \to A$, và $h$ bác bỏ nó. Kết quả là một chứng minh của $\bot$, và `.elim` biến nó thành một chứng minh của $A$.

Trên công thức 20, `itauto` thất bại với thông báo `itauto failed` và mục tiêu `h0 : (A → B) → B, h1 : B → A ⊢ A`. Công thức này không có chứng minh trực giác: @prop:cutel-g4ip-equivalent cùng với bảng của @sec:cutel-g4ip, hoặc một phản mô hình Kripke của Chương 3, cho thấy điều đó. Nó là một hằng đúng cổ điển, và `seq -lk` suy dẫn được nó.
:::

::: solution exr:cutel-lk-tautology
1. $\mathrm{R}{\vee}$ cho $\Rightarrow p \to q, q \to p$. $\mathrm{R}{\to}$ trên $p \to q$ cho $p \Rightarrow q, q \to p$, và $\mathrm{R}{\to}$ trên $q \to p$ cho $p, q \Rightarrow q, p$, một tiên đề. `seq -lk` in ra cùng bốn quy tắc đó.
2. Nếu LJ suy dẫn được $\Rightarrow (p \to q) \vee (q \to p)$ thì theo @prop:cutel-disjunction, nó sẽ suy dẫn được $\Rightarrow p \to q$ hoặc $\Rightarrow q \to p$. Phép gán $p = 1$, $q = 0$ bác bỏ dãy thứ nhất, và $p = 0$, $q = 1$ bác bỏ dãy thứ hai. Nhưng LJ chỉ suy dẫn các dãy suy diễn đúng dưới mọi phép gán, vì mỗi quy tắc của LJ đưa các tiền đề đúng dưới một phép gán tới một kết luận đúng dưới phép gán đó. Vậy LJ không suy dẫn được công thức này. `seq -prove` thất bại trên nó với nhánh $\Rightarrow (p \to q) \vee (q \to p)$, $\Rightarrow p \to q$, $p \Rightarrow q$.
:::

::: solution exr:cutel-admissible-proof
1. Mỗi phần chứng minh bằng quy nạp theo chiều cao $h$ của phép suy dẫn $d$ đã cho, như phần 1. Giả sử quy tắc cuối cùng của $d$ không tác động lên công thức đang xét. Khi đó mỗi tiền đề chứa công thức đó ở cùng chỗ (một quy tắc trái chỉ bỏ đi công thức chính của nó, và tiền đề trái của $\mathrm{L}{\to}$ không bỏ gì; một quy tắc phải không làm thay đổi vế trái). Vậy giả thiết quy nạp áp dụng được cho các tiền đề, và cùng quy tắc đó hoàn tất. Một tiên đề hoặc $\mathrm{L}{\bot}$ mà nguyên tử hoặc $\bot$ của nó không phải là công thức đang xét vẫn là một tiên đề hoặc $\mathrm{L}{\bot}$. Các trường hợp mới:

   - Phần 2: nếu quy tắc cuối cùng là $\mathrm{L}{\vee}$ trên $A \vee B$ thì các tiền đề của nó là hai dãy suy diễn cần tìm.
   - Phần 3: nếu quy tắc cuối cùng là $\mathrm{L}{\to}$ trên $A \to B$ thì tiền đề phải của nó là $\Gamma, B \Rightarrow C$.
   - Phần 4: nếu quy tắc cuối cùng là $\mathrm{R}{\to}$ thì tiền đề của nó là $\Gamma, A \Rightarrow B$. Nếu nó là một quy tắc trái, hãy dùng giả thiết quy nạp cho các tiền đề có $A \to B$ ở bên phải. Với tiền đề trái của $\mathrm{L}{\to}$, thay vào đó hãy làm yếu nó bằng $A$ (@lem:cutel-weaken). Nó không thể là một tiên đề, và với $\mathrm{L}{\bot}$, lấy $\mathrm{L}{\bot}$ với dãy suy diễn mới.
   - Phần 5: nếu quy tắc cuối cùng là $\mathrm{R}{\wedge}$ thì các tiền đề của nó là hai dãy suy diễn đó. Một quy tắc trái được xử lý như ở phần 4, không cần phép làm yếu. Nó không thể là một tiên đề; với $\mathrm{L}{\bot}$, lấy $\mathrm{L}{\bot}$ với vế phải mới.

   Trong mỗi trường hợp, phép suy dẫn mới không cao hơn $d$.
2. Nếu quy tắc cuối cùng là $\mathrm{L}{\to}$ trên một công thức $E \to F$ của $\Gamma$, với $\Gamma = \Gamma', E \to F$, thì các tiền đề của nó là $\Gamma, A, A \Rightarrow E$ và $\Gamma', F, A, A \Rightarrow C$, cả hai có chiều cao nhỏ hơn $h$. Giả thiết quy nạp cho $\Gamma, A \Rightarrow E$ và $\Gamma', F, A \Rightarrow C$, và $\mathrm{L}{\to}$ cho $\Gamma, A \Rightarrow C$. Nếu nó là $\mathrm{R}{\to}$ với $C = E \to F$ thì tiền đề của nó là $\Gamma, A, A, E \Rightarrow F$; giả thiết quy nạp cho $\Gamma, A, E \Rightarrow F$, và $\mathrm{R}{\to}$ cho $\Gamma, A \Rightarrow C$.
3. Vế phải của một dãy suy diễn của LJ là một công thức. Phép làm yếu ở bên phải sẽ tạo ra hai công thức, và một phép co ở bên phải không có hai bản sao nào để co.
:::

::: solution exr:cutel-hauptsatz-cases
1. $d_1$ kết thúc bằng $\mathrm{L}{\to}$ trên $A \to B$, với $\Gamma = \Gamma', A \to B$, nên các tiền đề của nó suy dẫn $\Gamma \Rightarrow A$ và $\Gamma', B \Rightarrow D$. Phần 3 của @prop:cutel-inversion biến $d_2$, một phép suy dẫn của $\Gamma', A \to B, D \Rightarrow C$, thành một phép suy dẫn $d_2'$ của $\Gamma', B, D \Rightarrow C$ không cao hơn. Một phép cắt trên $D$ giữa tiền đề phải của $d_1$ và $d_2'$ cho $\Gamma', B \Rightarrow C$. Công thức cắt như cũ, và tổng các chiều cao nhỏ hơn, vì tiền đề thấp hơn $d_1$ và $d_2'$ không cao hơn $d_2$. Sau đó $\mathrm{L}{\to}$ với tiền đề trái $\Gamma \Rightarrow A$ của $d_1$, không đổi, cho $\Gamma \Rightarrow C$.
2. $d_1$ kết thúc bằng một quy tắc phải cho $D$, và $d_2$ kết thúc bằng $\mathrm{L}{\to}$ trên $E \to F$ trong $\Gamma = \Gamma', E \to F$. Các tiền đề của nó suy dẫn $\Gamma, D \Rightarrow E$ và $\Gamma', F, D \Rightarrow C$. Một phép cắt trên $D$ giữa $d_1$ và tiền đề thứ nhất cho $\Gamma \Rightarrow E$. Phần 3 của @prop:cutel-inversion biến $d_1$ thành một phép suy dẫn của $\Gamma', F \Rightarrow D$ không cao hơn, và một phép cắt trên $D$ với tiền đề thứ hai cho $\Gamma', F \Rightarrow C$. Trong cả hai phép cắt, công thức là $D$ và tiền đề phải thấp hơn $d_2$. Sau đó $\mathrm{L}{\to}$ trên $E \to F$ cho $\Gamma \Rightarrow C$.
3. $d_1$ kết thúc bằng $\mathrm{R}{\vee}_1$ hoặc $\mathrm{R}{\vee}_2$ từ $\Gamma \Rightarrow A$ hoặc $\Gamma \Rightarrow B$, và $d_2$ kết thúc bằng $\mathrm{L}{\vee}$ trên $A \vee B$, với các tiền đề $\Gamma, A \Rightarrow C$ và $\Gamma, B \Rightarrow C$. Với $\mathrm{R}{\vee}_1$, một phép cắt trên $A$ giữa $\Gamma \Rightarrow A$ và $\Gamma, A \Rightarrow C$ cho $\Gamma \Rightarrow C$, và $|A| < |A \vee B|$. Tiền đề $\Gamma, B \Rightarrow C$ không được dùng. $\mathrm{R}{\vee}_2$ cũng vậy với $B$.
:::

::: solution exr:cutel-interpolation-proof
1. $\mathrm{L}{\vee}$ trên $A \vee B$ thuộc phần 2: các tiền đề, với $A$ và $B$ thuộc phần 2, cho $I_1$ và $I_2$ với các nguyên tử nằm trong $\Gamma_1$ và trong $\Gamma_2', A, C$, và trong $\Gamma_1$ và trong $\Gamma_2', B, C$. Vậy các nguyên tử của $I_1 \wedge I_2$ xuất hiện trong $\Gamma_1$ và trong $\Gamma_2', A \vee B, C$. $\mathrm{L}{\to}$ trên $A \to B$ thuộc phần 2: $J$ có các nguyên tử nằm trong $\Gamma_1$ và trong $\Gamma_2, A$, và $A$ xuất hiện trong $A \to B$, vốn nằm trong $\Gamma_2$. Công thức $K$ có các nguyên tử nằm trong $\Gamma_1$ và trong $\Gamma_2', B, C$, và $B$ xuất hiện trong $A \to B$. Vậy các nguyên tử của $J \wedge K$ xuất hiện trong $\Gamma_1$ và trong $\Gamma_2, C$.
2. Với cùng cách chia, tiền đề trái sẽ cho $J$ với $\Gamma_1 \Rightarrow J$ và $\Gamma_2, J \Rightarrow A$. Các nguyên tử của $J$ sẽ xuất hiện trong $\Gamma_2, A$, nhưng $A$ đến từ phần 1, nên $J$ có thể có các nguyên tử không nằm trong $\Gamma_2, C$. Hơn nữa, công thức $A \to B$ thuộc phần 1, nên $\Gamma_2, J \Rightarrow A$ không có ích gì ở phía phần 2, phía không thể áp dụng $\mathrm{L}{\to}$ cho $A \to B$.
3. Cho $I$ là một công thức nội suy của $A \mid \; \Rightarrow B$. Nó không có nguyên tử nào. Bằng quy nạp theo $I$, mọi công thức dựng từ $\bot$ bằng $\wedge$, $\vee$ và $\to$ đều tương đương trong LJ với $\bot$ hoặc với $\top$: chẳng hạn $\top \to \bot$ tương đương với $\bot$ và $\bot \to D$ tương đương với $\top$. Nếu $I$ tương đương với $\bot$ thì $A \Rightarrow I$ và một phép cắt cho $A \Rightarrow \bot$. Nếu $I$ tương đương với $\top$ thì $\Rightarrow I$ và một phép cắt với $I \Rightarrow B$ cho $\Rightarrow B$. Theo @thm:cutel-hauptsatz, các cắt có thể được khử.
:::

::: solution exr:cutel-g4ip-terminates
1. $\mathrm{L}{\wedge}{\to}$. Với trọng số mới, $w((A \wedge B) \to E) = w(A) + w(B) + w(E) + 2 = w(A \to (B \to E))$, nên tiền đề có cùng trọng số với kết luận. Các quy tắc khác vẫn giảm.
2. Dưới $\mathrm{L}{\vee}{\to}$, tổng thay đổi từ $w(A) + w(B) + w(E) + 2$ thành $w(A) + w(B) + 2w(E) + 2$, lớn hơn, vì $w(E) \geq 1$. Vậy tổng không phải là một độ đo giảm dần, nhưng mỗi công thức mới nhẹ hơn công thức bị bỏ, và thứ tự đa tập thấy được điều này.
3. Quy tắc $\mathrm{L}{\to}$ trên $(p \to q) \to p$ có tiền đề trái $(p \to q) \to p \Rightarrow p \to q$ khi nó được áp dụng cho chính dãy suy diễn đó, nên tiền đề và kết luận bằng nhau, và trọng số của chúng cũng vậy.
:::

::: solution exr:cutel-gentzen1935
1. Cho $d_2$ kết thúc bằng một phép co từ $\Gamma, D, D \Rightarrow C$ tới $\Gamma, D \Rightarrow C$. Để đẩy phép cắt lên, hãy cắt $d_1$ (được làm yếu bằng $D$) với tiền đề; điều này cho $\Gamma, D \Rightarrow C$ với một tiền đề phải thấp hơn. Nhưng vẫn còn một bản sao của $D$, và cần một phép cắt thứ hai giữa $d_1$ và kết quả này. Tiền đề phải của nó là đầu ra của lần khử cắt thứ nhất, mà chiều cao không bị chặn bởi chiều cao của $d_2$. Vậy cặp $(|D|, h(d_1) + h(d_2))$ không nhất thiết giảm.
2. Một phép trộn bỏ đi mọi bản sao của $D$ khỏi tiền đề phải cùng một lúc. Một phép trộn của $d_1$ với $\Gamma, D, D \Rightarrow C$ cho cùng kết luận như một phép trộn với $\Gamma, D \Rightarrow C$, và tiền đề phải thấp hơn. Không cần bước thứ hai.
3. Một phép cắt là một phép trộn theo sau bởi các phép làm yếu đặt lại các bản sao của $D$ mà phép trộn đã bỏ đi, ngoài bản sao mà phép cắt bỏ đi. Một phép trộn là một chuỗi các phép co rút các bản sao của $D$ về còn một, theo sau bởi một phép cắt.
4. Phép co bảo toàn chiều cao, @thm:cutel-admissible. LJ của ta không có quy tắc co, nên trường hợp của mục 1 không xảy ra. Ở chỗ chứng minh của @lem:cutel-cut gặp hai bản sao của $D$, trong trường hợp 1 với một tiên đề, nó co chúng lại bằng định lý đó.
:::

::: solution exr:cutel-dyckhoff1992
1. Đếm các phép nối của một dãy suy diễn, ở cả hai vế. Mỗi quy tắc của LJ$^-$ có các tiền đề với ít phép nối hơn kết luận. Các quy tắc phải và $\mathrm{L}{\wedge}$, $\mathrm{L}{\vee}$ bỏ đi một phép nối, và quy tắc mới thay $A \to B$ và $C$ bằng $A$ trong tiền đề trái và thay $A \to B$ bằng $B$ trong tiền đề phải. Vậy độ dài của mọi nhánh không vượt quá số phép nối của dãy suy diễn cuối, và phép tìm kiếm dừng.
2. Một phép suy dẫn của $\Rightarrow \neg\neg(p \vee \neg p)$ phải kết thúc bằng $\mathrm{R}{\to}$, vì vế trái rỗng, nên nó cần $\neg(p \vee \neg p) \Rightarrow \bot$. Quy tắc duy nhất cho dãy này là quy tắc mới trên $(p \vee \neg p) \to \bot$, với tiền đề trái $\Rightarrow p \vee \neg p$. Dãy đó cần $\Rightarrow p$, mà không quy tắc nào cho, hoặc $\Rightarrow \neg p$, cần $p \Rightarrow \bot$, mà cũng không quy tắc nào cho. Vậy LJ$^-$ không suy dẫn được dãy suy diễn này. LJ suy dẫn được nó, vì công thức có hạng thức đóng của Chương 3 và @thm:cutel-translation áp dụng được.
3. `seq -prove "¬¬(p ∨ ¬p)"` cho

```text
R→   ⇒ ¬¬(p ∨ ¬p)
  L∨→  ¬(p ∨ ¬p) ⇒ ⊥
    L→→  ¬p, ¬¬p ⇒ ⊥
      R→   ¬p, ⊥ → ⊥ ⇒ ¬p
        L0→  ¬p, ⊥ → ⊥, p ⇒ ⊥
          L⊥   ⊥ → ⊥, p, ⊥ ⇒ ⊥
      L⊥   ¬p, ⊥ ⇒ ⊥
rules 7, sequents tried 7
```

Trong LJ, chứng minh dùng $\neg(p \vee \neg p)$ hai lần: một lần để bác bỏ $\neg p$, và một lần ở bên trong, trên $p$. Trong G4ip, quy tắc $\mathrm{L}{\vee}{\to}$ tách $\neg(p \vee \neg p)$ thành $\neg p$ và $\neg\neg p$, và mỗi công thức được dùng một lần: $\mathrm{L}{\to}{\to}$ dùng $\neg\neg p$, và $\mathrm{L}0{\to}$ dùng $\neg p$ trên $p$. Vậy $\mathrm{L}{\vee}{\to}$ làm công việc của lần dùng thứ hai.
:::
