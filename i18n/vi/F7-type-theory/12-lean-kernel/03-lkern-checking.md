---
title: Suy luận, rút gọn và đẳng thức định nghĩa
source: content/F7-type-theory/12-lean-kernel/03-lkern-checking.md
source_hash: "624ba6fa"
translator: agent
reviewed_by: ""
---

Nhân kiểm tra của Lean có ba hàm gọi lẫn nhau: một hàm suy luận kiểu của một biểu thức, một hàm đưa một biểu thức về dạng chuẩn tắc đầu yếu, và một hàm quyết định đẳng thức định nghĩa. Chúng là ba thuật toán của Chương 9 (@alg:cic-kernel, @alg:cic-whnf, @alg:cic-defeq), với nhiều phép rút gọn hơn, nhiều đẳng thức hơn và một số lối tắt cho các số.

## Suy luận kiểu

Phép suy luận đi theo các hàm tạo của @def:lkern-expression, như trong @alg:cic-kernel. Một hằng có kiểu của khai báo của nó, với các tham số cấp được thay bằng các cấp của nút `const`. Một toán tử ràng buộc được mở bằng một biến tự do mới, và kết quả được đóng lại. Một phép áp dụng `app f a` cần kiểu của `f` ở dạng chuẩn tắc đầu yếu, tức một kiểu Π $\Pi x{:}A.\,B$, và kiểu của `a` phải bằng $A$ theo định nghĩa. Một phép chiếu `proj S i e` cần kiểu của `e` ở dạng chuẩn tắc đầu yếu, tức một phép áp dụng cấu trúc `S` vào các tham số của nó, và lấy kiểu của trường $i$ từ hàm tạo duy nhất của `S`. Mỗi định nghĩa cục bộ `letE x A v b` kiểm tra `v : A` rồi đi tiếp với thân, trong đó $x$ là một biến tự do mới mang giá trị `v`.

Bên trong phép kiểm tra đẳng thức định nghĩa, nhân kiểm tra chỉ cần một kiểu, nên nó tin rằng hạng thức đã định kiểu tốt và bỏ qua phép kiểm tra trên từng đối số.

## Dạng chuẩn tắc đầu yếu

::: definition def:lkern-whnf (Dạng chuẩn tắc đầu yếu trong Lean) {lean="none: các bước cho hàm đệ quy, phép chiếu và hằng số trên Lean.Expr cần toàn bộ môi trường của nhân, một việc dài khi viết"}
Nhân kiểm tra đưa một biểu thức $e$ về dạng chuẩn tắc đầu yếu bằng cách lặp lại bước đầu tiên áp dụng được, cho tới khi không còn bước nào áp dụng được:

1. β: $(\lambda x{:}A.\,b)\,a\,\vec{c} \to b[x := a]\,\vec{c}$;
2. ζ: $(\mathrm{let}\ x : A := v;\ b)\,\vec{c} \to b[x := v]\,\vec{c}$;
3. ι: một hàm đệ quy nguyên thủy áp dụng vào một hàm tạo, như trong @def:indt-recursor, và quy tắc tính toán của `Quot.lift` và `Quot.ind` (@def:lkern-quot);
4. phép chiếu: $\mathrm{proj}\,S\,i\,(S.\mathrm{mk}\,\vec{p}\,\vec{a}) \to a_i$, tức trường số $i$;
5. số học: `Nat.succ`, `Nat.add` và các phép toán khác của @prop:lkern-nat-literals áp dụng vào các literal được thay bằng literal của kết quả;
6. δ: một hằng $c$ có giá trị, được định nghĩa là $c := t$, nằm ở đầu được thay bằng $t$, với các tham số cấp của nó được cụ thể hóa.

Siêu dữ liệu bị bỏ đi ở mỗi bước. Hàm `whnf_core` của nhân kiểm tra chỉ thực hiện các bước 1 đến 4; hàm `whnf` thực hiện cả sáu bước.
:::

Một bước 6 là một **phép δ-rút gọn**, và một bước 2 là một **phép ζ-rút gọn**. Chương 9 có β, δ và ι (@def:cic-judgement). Bước ζ, mới trong Lean, là bước β của $(\lambda x{:}A.\,b)\,v$ với một khác biệt trong việc định kiểu. Trong thân của một `let`, biến $x$ bằng $v$ theo định nghĩa, nên thân có thể cần giá trị của $x$ để định kiểu tốt. Chẳng hạn, `let n := 2; (rfl : n = 2)` định kiểu tốt, nhưng `(fun n => (rfl : n = 2)) 2` thì không, vì trong λ-hạng thức, `n` là một biến không có giá trị.

Ở bước 3, tiền đề chính của một hàm đệ quy nguyên thủy được đưa về dạng chuẩn tắc đầu yếu trước. Một literal ở đó trở thành một hàm tạo: $0$ trở thành `Nat.zero`, và $n + 1$ trở thành `Nat.succ` áp dụng vào literal $n$ (@prop:lkern-nat-literals).

## Đẳng thức định nghĩa

::: definition def:lkern-defeq (Phép kiểm tra đẳng thức định nghĩa của Lean) {lean="none: thư viện này chỉ có bảy ví dụ về các đẳng thức đúng bằng rfl, chưa có thuật toán kiểm tra"}
Nhân kiểm tra quyết định $t \equiv s$ bằng bước đầu tiên trong các bước sau cho ra một câu trả lời:

1. một phép kiểm tra nhanh: cùng một biểu thức, hoặc hai loại, hai λ-hạng thức, hai kiểu Π hay hai literal, được so sánh từng phần;
2. nếu $s$ là `Bool.true` và $t$ không có biến tự do, trả lời có nếu dạng chuẩn tắc đầu yếu của $t$ là `Bool.true`, và đi tiếp trong trường hợp ngược lại;
3. rút gọn cả hai vế bằng `whnf_core`, không có δ, và lặp lại phép kiểm tra nhanh;
4. tính không phân biệt chứng minh: nếu kiểu của $t$ là một mệnh đề, trả lời xem các kiểu của $t$ và $s$ có bằng nhau không;
5. δ lười: mở các định nghĩa ở hai vế theo thứ tự của @fig:lkern-lazy, cho tới khi các đầu khớp nhau, với số học trên các literal được thử trước;
6. cùng một hằng với các cấp bằng nhau, cùng một biến tự do, hoặc hai phép chiếu của cùng một trường mà các cấu trúc của chúng bằng nhau;
7. hai phép áp dụng có đầu bằng nhau và các đối số bằng nhau;
8. η cho hàm: so sánh $\lambda x{:}A.\,b$ với $f$ bằng cách so sánh $b$ với $f\,x$;
9. η cho cấu trúc (@prop:lkern-eta-structure);
10. khai triển một literal chuỗi và so sánh;
11. nếu kiểu của $t$ là một cấu trúc không có trường nào, trả lời có khi các kiểu bằng nhau.
:::

Đây là các bước của hàm `is_def_eq_core` trong tệp `type_checker.cpp` của Lean 4.36.0, theo đúng thứ tự của hàm đó. Bước 2 là lối đi dành cho `decide`: hạng thức chứng minh của nó cho `Eq.refl true` kiểu `decide p = true`, và bước 2 tính `decide p` đến cùng. Các bước 1, 3 và 5 đến 8 làm công việc của @alg:cic-defeq, nhưng nhanh hơn. Các bước 4, 9 và 11 là mới: chúng là các đẳng thức mà không phép rút gọn nào cho ra. Trong Lean, tất cả các đẳng thức sau được chứng minh bằng `rfl`:

```lean
example : (fun x : Nat => x) 3 = 3 := rfl                -- β
example : (let y := 5; y + y) = 10 := rfl              -- ζ, then arithmetic
example : 2 + 2 = 4 := by decide                       -- step 2
example (p : Nat × Nat) : p = (p.1, p.2) := rfl        -- η for structures
example (u v : Unit) : u = v := rfl                    -- a structure with no fields
example (f : Nat → Nat) : f = fun x => f x := rfl      -- η for functions
example (p : Prop) (h1 h2 : p) : h1 = h2 := rfl        -- proof irrelevance
```

Lean 4.36.0 chấp nhận từng dòng. @fig:lkern-defeq theo dõi phép kiểm tra trên một cặp hạng thức.

::: figure fig:lkern-defeq {fig=f7-lkern-defeq width=1.0}
Phép kiểm tra `(fun p : Nat × Nat => (p.1, p.2)) q ≡ q`, với `q` là một biến. Bước β cho `(q.1, q.2)`, một hàm tạo áp dụng vào hai phép chiếu, trong khi `q` đã ở dạng chuẩn tắc đầu yếu. Không bước δ nào áp dụng được, và các đầu khác nhau, nên phép kiểm tra đi tới η cho cấu trúc, bước này so sánh `q.1` với `q.1` và `q.2` với `q.2`.
:::

::: proposition prop:lkern-eta-structure (η cho cấu trúc)
Cho $S$ là một cấu trúc: một kiểu quy nạp có một hàm tạo $S.\mathrm{mk}$, không có chỉ số và không có đối số đệ quy, với $n$ trường. Nếu $t : S\,\vec{p}$ thì
$$ t \equiv S.\mathrm{mk}\,\vec{p}\,(\mathrm{proj}\,S\,0\,t) \dots (\mathrm{proj}\,S\,(n-1)\,t), $$ {#eq:lkern-eta-structure}
và phép kiểm tra của @def:lkern-defeq chứng minh điều đó. Nếu $n = 0$ thì hai hạng thức bất kỳ của $S\,\vec{p}$ đều bằng nhau theo định nghĩa.
:::

::: proof
Gọi vế phải là $s$. Cho $t$ ở dạng chuẩn tắc đầu yếu, không có định nghĩa ở đầu và không phải là một phép áp dụng hàm tạo, chẳng hạn như một biến; @exr:lkern-eta-structure-proof xét các trường hợp còn lại. Khi đó nhân kiểm tra đi tới bước 9 trên $t$ và $s$: $s$ là một hàm tạo áp dụng vào $n$ trường còn $t$ thì không, và các bước trước đó so sánh các đầu khác nhau. Bước 9 kiểm tra rằng $s$ là hàm tạo áp dụng vào tất cả các tham số và các trường của nó, rằng $S$ có một hàm tạo, không có chỉ số và không có trường đệ quy, và rằng $t$ và $s$ có các kiểu bằng nhau. Cả hai đều có kiểu $S\,\vec{p}$. Sau đó nó so sánh trường $i$ của $s$, tức hạng thức $\mathrm{proj}\,S\,i\,t$, với $\mathrm{proj}\,S\,i\,t$, vốn là cùng một biểu thức. Vậy mọi phép so sánh đều thành công. Nếu $n = 0$, bước 11 áp dụng cho mọi $t, t' : S\,\vec{p}$, vì các kiểu của chúng bằng nhau.
:::

::: lean prop:lkern-eta-structure
:::

Quy tắc **η cho cấu trúc** là đẳng thức @eq:lkern-eta-structure. Nó không phải là một phép rút gọn: không bước nào của @def:lkern-whnf biến $t$ thành $S.\mathrm{mk}\,\vec{p}\,\dots$, và cũng không bước nào làm điều ngược lại. Lean đòi các điều kiện của mệnh đề vì với một kiểu có hai hàm tạo, hoặc có chỉ số, đẳng thức này sẽ sai: một hạng thức `b : Bool` không bằng một hàm tạo cố định nào.

::: proposition prop:lkern-proof-irrelevance (Tính không phân biệt chứng minh trong nhân kiểm tra)
1. Nếu $p$ là một mệnh đề và $h_1, h_2 : p$, phép kiểm tra của @def:lkern-defeq trả lời $h_1 \equiv h_2$ ở bước 4, sau khi suy luận các kiểu của $h_1$ và $h_2$, và không nhìn vào các chứng minh.
2. Nếu $h_1 : p$ và $h_2 : q$ với $p \not\equiv q$, nó trả lời rằng $h_1 \not\equiv h_2$.
:::

::: proof
Bước 4 suy luận kiểu $p$ của $h_1$ và hỏi $p$ có phải là một mệnh đề không, tức là kiểu của $p$ có rút gọn về `Sort 0` không. Nếu có, nó trả lời câu hỏi $p \equiv q$ cho kiểu $q$ của $h_2$, và câu trả lời của phép kiểm tra này là câu trả lời cho $h_1 \equiv h_2$. Trong phần 1, $q$ là $p$, và phép kiểm tra nhanh trả lời có. Trong phần 2, phép kiểm tra trả lời không, và phép kiểm tra dừng với câu trả lời này. Trong cả hai trường hợp, phép kiểm tra đều không so sánh $h_1$ với $h_2$.
:::

::: lean prop:lkern-proof-irrelevance
:::

Phần 1 là @prop:univ-irrelevance, nhìn từ nhân kiểm tra. Cùng với phép khử lớn của `Acc`, quy tắc này làm cho đẳng thức định nghĩa không quyết định được [@carneiro2019], nên phép kiểm tra của Lean đúng đắn nhưng không đầy đủ (@sec:cic-limits).

## Mở ra lười theo độ cao

Khi cả hai vế ở bước 5 đều có một định nghĩa ở đầu, nhân kiểm tra phải chọn mở cái nào. Nó đọc các gợi ý của @def:lkern-environment. Nếu cả hai đều thông thường, nó mở cái có độ cao lớn hơn trước. Nếu các độ cao bằng nhau và hai vế có cùng đầu, trước hết nó so sánh các đối số, và chỉ mở cả hai nếu việc này thất bại. Một định nghĩa có gợi ý `abbrev` được mở trước một định nghĩa thông thường, còn một định nghĩa có gợi ý `opaque`, bao gồm mọi định lý, được mở sau. Đây là quy tắc của @alg:cic-defeq, bước 3.

Quy tắc này là một quy tắc kinh nghiệm: một định nghĩa có độ cao lớn hơn được dựng từ các định nghĩa có độ cao nhỏ hơn, nên mở nó trước làm cho hai vế giống nhau hơn (@fig:lkern-lazy). Một thứ tự khác sẽ cho cùng câu trả lời, vì các bước δ bảo toàn đẳng thức định nghĩa, nhưng có thể cần nhiều bước hơn rất nhiều.

::: figure fig:lkern-lazy {fig=f7-lkern-lazy width=1.0}
Mở ra lười theo độ cao trên hai phép kiểm tra, với `two := twice s z`. Bên trái, `two ≡ s (s z)`: vế phải không có định nghĩa ở đầu, nên nhân kiểm tra mở `two`, rồi `twice`, và thực hiện hai bước β. Bên phải, `two ≡ twice s z`: vế trái có độ cao lớn hơn, nên `two` được mở trước. Khi đó hai vế có cùng đầu, `twice`, và các đối số của chúng bằng nhau, nên `twice` không bao giờ được mở.
:::

## Literal và số học

::: proposition prop:lkern-nat-literals (Literal và số học trong nhân kiểm tra) {lean="none: phát biểu nói về các phép kiểm tra của nhân trên hằng số, điều mà một phát biểu trong Lean không diễn đạt được"}
Đọc literal `natVal n` là $\mathrm{Nat.succ}^n\,\mathrm{Nat.zero}$, và `strVal s` là `String.ofList` của danh sách các `Char.ofNat c` với các điểm mã $c$ của $s$. Khi đó:

1. một literal có kiểu `Nat` hoặc `String`, và nhân kiểm tra biến nó thành hạng thức này khi một hàm đệ quy nguyên thủy hoặc một phép chiếu cần một hàm tạo;
2. trên hai literal $a$ và $b$, nhân kiểm tra thay `Nat.add a b` bằng literal của kết quả, được tính trên các số ở dạng nhị phân. Nó làm tương tự với `Nat.succ a` và với `Nat.sub`, `Nat.mul`, `Nat.div`, `Nat.mod`, `Nat.gcd`, `Nat.beq`, `Nat.ble`, `Nat.land`, `Nat.lor`, `Nat.xor`, `Nat.shiftLeft`, `Nat.shiftRight` và `Nat.pow`;
3. mỗi phép thay thế trong phần 2 cho một hạng thức bằng theo định nghĩa với hạng thức mà nó thay thế, trong các quy tắc không có phép thay thế.
:::

::: proof
Các phần 1 và 2 mô tả các hàm `infer_lit`, `nat_lit_to_constructor`, `string_lit_to_constructor` và `reduce_nat` của nhân kiểm tra. Với phần 3, lấy `Nat.add`, được định nghĩa bằng đệ quy theo đối số thứ hai của nó: $a + 0 = a$ và $a + \mathrm{succ}\,b = \mathrm{succ}\,(a + b)$. Ta chứng minh $\mathrm{Nat.add}\,a\,b \equiv \mathrm{succ}^{a+b}\,\mathrm{zero}$ bằng quy nạp theo $b$. Định nghĩa được biên dịch thành hàm đệ quy nguyên thủy của `Nat` (@prop:indt-compile). Với $b = 0$, các bước δ, β và ι cho $a$. Với $b + 1$, cùng các bước đó cho $\mathrm{succ}\,(\mathrm{Nat.add}\,a\,b)$, và theo giả thiết quy nạp, hạng thức này là $\mathrm{succ}\,(\mathrm{succ}^{a+b}\,\mathrm{zero})$. `Nat.mul`, `Nat.pow` và `Nat.beq` được định nghĩa bằng đệ quy cấu trúc theo cùng cách, và cùng phép quy nạp đó áp dụng được. `Nat.div` và `Nat.mod` đệ quy theo một đối số nhiên liệu lớn hơn số bị chia, và phép quy nạp chạy theo nhiên liệu. `Nat.gcd` được định nghĩa bằng đệ quy có cơ sở, và phép quy nạp chạy theo số đo của nó. Các bước δ đi tới `Acc.rec`, mà tiền đề chính là một chứng minh đóng, rút gọn về `Acc.intro` khi các định lý trong nó được mở ra. Nhân kiểm tra tính cùng các giá trị đó ở dạng nhị phân, nên mỗi phép thay thế khớp với phép rút gọn.
:::

Phần 3 là một định lý về các định nghĩa trong `Init`, và nhân kiểm tra không xét nó: mã của `reduce_nat` được tin cậy là tính đúng những gì các định nghĩa tính. Cái lợi rất lớn: hạng thức dạng đơn phân của một số có 40 chữ số có ít nhất $10^{39}$ ký hiệu. Các phép toán khác, như `Nat.log2`, không có lối tắt và được mở ra.

::: check chk:lkern-checking
1. Bước nào của @def:lkern-defeq chứng minh `(fun x : Nat => x) 3 = 3` bằng `rfl`? Bước nào chứng minh `(p.1, p.2) = p` với `p : Nat × Nat`?
2. Vì sao nhân kiểm tra không so sánh hai chứng minh trong @prop:lkern-proof-irrelevance?
:::
