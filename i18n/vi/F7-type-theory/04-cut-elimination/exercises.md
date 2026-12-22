---
title: Bài tập
source: content/F7-type-theory/04-cut-elimination/exercises.md
source_hash: "b28b8102"
translator: agent
reviewed_by: ""
---

::: exercise exr:cutel-swap {level=1}
Tìm bằng tay một phép suy dẫn trong LJ của $(p \vee q) \wedge r \Rightarrow r \wedge (q \vee p)$. Những quy tắc nào có thể là quy tắc cuối của một phép suy dẫn của dãy suy diễn này? Kiểm tra phép suy dẫn của bạn bằng `seq -prove`.
:::

::: exercise exr:cutel-last-rule {level=1}
Với mỗi dãy suy diễn, liệt kê các quy tắc của LJ có kết luận dạng này, cùng với công thức chính của mỗi quy tắc, và cho biết quy tắc nào trong số đó có thể kết thúc một phép suy dẫn của nó.

1. $p \wedge q \Rightarrow p \vee q$
2. $p \to q, p \Rightarrow q$
3. $\bot \Rightarrow p \wedge q$
:::

::: exercise exr:cutel-cut-formula {level=1}
Lệnh `seq -cut "(λx:p → p.x) (λy:p.y)"` in ra một phép suy dẫn có một phép cắt. Không chạy lệnh, hãy cho biết công thức cắt là gì và vì sao, theo chứng minh của @thm:cutel-translation. Việc khử phép cắt này ứng với bước rút gọn nào của Chương 2?
:::

::: exercise exr:cutel-translate {level=2}
Dịch hạng thức $\lambda x{:}q \to r.\lambda y{:}p \wedge q.x\,(\operatorname{snd} y)$ thành một phép suy dẫn trong LJ theo chứng minh của @thm:cutel-translation. Nó có bao nhiêu phép cắt? Sau đó đọc lại hạng thức từ phép suy dẫn của bạn. Kiểm tra cả hai bằng `seq -cut`.
:::

::: exercise exr:cutel-eliminate-hand {level=2}
Hạng thức $\lambda x{:}p.\operatorname{fst}\langle x, x \rangle$ được dịch thành một phép suy dẫn có một phép cắt, trên $p \wedge p$, giữa một phép suy dẫn của $p \Rightarrow p \wedge p$ bằng $\mathrm{R}{\wedge}$ trên hai tiên đề và một phép suy dẫn của $p, p \wedge p \Rightarrow p$ bằng $\mathrm{L}{\wedge}$ trên tiên đề $p, p, p \Rightarrow p$. Khử phép cắt bằng tay với các trường hợp của chứng minh @lem:cutel-cut. Gọi tên trường hợp của mỗi bước, đếm số bước, và cho kết quả. So sánh với `seq -cut "λx:p.fst ⟨x, x⟩"`.
:::

::: exercise exr:cutel-not-invertible {level=2}
1. Chứng minh rằng tiền đề trái của $\mathrm{L}{\to}{\to}$ trong G4ip không được xác định bởi kết luận: tìm một dãy suy diễn $\Gamma, (A \to B) \to E \Rightarrow C$ suy dẫn được trong G4ip mà tiền đề trái $\Gamma, B \to E \Rightarrow A \to B$ của nó không suy dẫn được. Dùng `seq -prove` cho cả hai.
2. Vì sao @alg:cutel-g4ip vẫn tìm được một phép suy dẫn của dãy suy diễn của bạn?
:::

::: exercise exr:cutel-interpolant {level=2}
Tìm bằng tay các công thức nội suy, và kiểm tra chúng bằng `seq -interpolate`.

1. $p \wedge (p \to q) \mid q \to r \wedge s \Rightarrow r$.
2. $p \wedge q \mid \; \Rightarrow q \vee r$.
3. Chứng minh rằng $p \Rightarrow q \to q$ có một công thức nội suy, và mọi công thức nội suy của nó đều không có nguyên tử nào. Cho một công thức như vậy.
:::

::: exercise exr:cutel-de-morgan {level=2 compute=true}
Dùng `seq -prove` cho bốn luật De Morgan $\neg(p \vee q) \to \neg p \wedge \neg q$, $\neg p \wedge \neg q \to \neg(p \vee q)$, $\neg p \vee \neg q \to \neg(p \wedge q)$ và $\neg(p \wedge q) \to \neg p \vee \neg q$. Nó suy dẫn được những luật nào? Với luật thất bại, hãy đọc nhánh thất bại, và dùng nó để giải thích vì sao luật đó không có chứng minh trực giác. Sau đó suy dẫn cùng luật đó trong LK bằng `seq -lk`.
:::

::: exercise exr:cutel-growth-g4ip {level=2 compute=true}
Cột cuối của bảng ở @sec:cutel-hauptsatz cho kích thước $g_n$ của các phép suy dẫn mà G4ip tìm được cho $\Gamma_n \Rightarrow q_n$. Chạy `seq -growth 12`, tìm một công thức dạng đóng cho $g_n$ với $n \geq 1$, và kiểm tra nó trên mọi giá trị. So sánh tốc độ tăng của nó với $10 \cdot 2^n - 9$ của @prop:cutel-growth.
:::

::: exercise exr:cutel-lean-term {level=2 lean=true}
Trong Lean với Mathlib, chứng minh $\neg\neg(\neg\neg A \to A)$ (công thức 16 trong hai mươi công thức) bằng `itauto`, và in các tiên đề của nó. Sau đó viết bằng tay một hạng thức chứng minh cho nó, và cũng kiểm tra nó bằng `#print axioms`. Chạy `itauto` trên công thức 20, $((A \to B) \to B) \to (B \to A) \to A$, và cho biết vì sao nó thất bại.
:::

::: lean exr:cutel-lean-term
:::

::: exercise exr:cutel-lk-tautology {level=2}
1. Suy dẫn bằng tay $(p \to q) \vee (q \to p)$ trong LK, với @alg:cutel-lk. Kiểm tra bằng `seq -lk`.
2. Chứng minh rằng LJ không suy dẫn được nó, bằng `seq -prove` và @prop:cutel-disjunction.
:::

::: exercise exr:cutel-admissible-proof {level=3}
1. Chứng minh các phần 2 đến 5 của @prop:cutel-inversion.
2. Trong chứng minh của @thm:cutel-admissible, trường hợp quy tắc cuối không tác động lên một bản sao của $A$ được xử lý trong một câu. Hãy viết đầy đủ trường hợp đó cho $\mathrm{L}{\to}$ tác động lên một công thức của $\Gamma$, và cho $\mathrm{R}{\to}$.
3. Phép làm yếu và phép co một công thức ở vế phải không có nghĩa trong LJ. Vì sao?
:::

::: exercise exr:cutel-hauptsatz-cases {level=3}
Trong chứng minh của @lem:cutel-cut, hãy viết đầy đủ các trường hợp sau, và trong mỗi phép cắt mới, kiểm tra rằng cặp $(|D|, h(d_1) + h(d_2))$ giảm.

1. Trường hợp 1, với $d_1$ kết thúc bằng $\mathrm{L}{\to}$.
2. Trường hợp 2, với $d_2$ kết thúc bằng $\mathrm{L}{\to}$ trên một công thức của $\Gamma$.
3. Trường hợp 3, với $D = A \vee B$.
:::

::: exercise exr:cutel-interpolation-proof {level=3}
1. Trong chứng minh của @thm:cutel-interpolation, kiểm tra điều kiện về các nguyên tử của $I$ trong các trường hợp $\mathrm{L}{\vee}$ và $\mathrm{L}{\to}$ ở phần 2.
2. Trong trường hợp $\mathrm{L}{\to}$ trên $A \to B$ ở phần 1, chứng minh chia tiền đề trái theo cách ngược lại. Điều gì sai nếu nó giữ nguyên cách chia?
3. Dùng định lý để chứng minh: nếu $A \Rightarrow B$ suy dẫn được trong LJ và $A$ và $B$ không có nguyên tử chung nào, thì $A \Rightarrow \bot$ hoặc $\Rightarrow B$ suy dẫn được.
:::

::: exercise exr:cutel-g4ip-terminates {level=3}
1. Cho $\wedge$ trọng số $w(A \wedge B) = w(A) + w(B) + 1$. Khi đó quy tắc nào của G4ip có một tiền đề không nhỏ hơn kết luận của nó?
2. Chứng minh rằng tổng các trọng số của một dãy suy diễn có thể tăng qua $\mathrm{L}{\vee}{\to}$. Vì sao chứng minh của @thm:cutel-g4ip-terminates dùng các đa tập mà không dùng các tổng?
3. Chứng minh rằng quy tắc $\mathrm{L}{\to}$ của LJ không làm trọng số nhỏ đi, với dãy suy diễn của @fig:cutel-loop.
:::

::: exercise exr:cutel-gentzen1935 {level=4 source=gentzen1935}
LJ của Gentzen có phép co là một quy tắc. Ông không chứng minh trực tiếp tính chấp nhận được của phép cắt, mà của một quy tắc ông gọi là *phép trộn* (mix). Từ $\Gamma \Rightarrow D$ và $\Delta \Rightarrow C$, trong đó $D$ xuất hiện trong $\Delta$, phép trộn cho $\Gamma, \Delta^* \Rightarrow C$, trong đó $\Delta^*$ là $\Delta$ với mọi bản sao của $D$ bị bỏ đi.

1. Trong một phép tính có phép co là một quy tắc, cho tiền đề phải của một phép cắt kết thúc bằng một phép co hai bản sao của $D$. Đẩy phép cắt lên trên phép co, và chứng minh rằng độ đo của @lem:cutel-cut không giảm.
2. Chứng minh rằng phép trộn không gặp vấn đề như vậy: một phép trộn có tiền đề phải kết thúc bằng một phép co của $D$ trở thành một phép trộn với tiền đề phải thấp hơn.
3. Chứng minh rằng phép cắt và phép trộn suy dẫn được lẫn nhau khi có phép làm yếu và phép co.
4. LJ của ta không có quy tắc co. Kết quả nào của @sec:cutel-structural thay thế vai trò của phép trộn trong chứng minh của ta?
:::

::: exercise exr:cutel-dyckhoff1992 {level=4 source=dyckhoff1992}
Quy tắc $\mathrm{L}{\to}$ của LJ lặp vô hạn vì tiền đề trái của nó giữ lại $A \to B$. Cho LJ$^-$ là LJ với $\mathrm{L}{\to}$ được thay bằng
$$ \dfrac{\Gamma \Rightarrow A \qquad \Gamma, B \Rightarrow C}{\Gamma, A \to B \Rightarrow C}. $$

1. Chứng minh rằng mọi quá trình tìm kiếm trong LJ$^-$ đều dừng.
2. Chứng minh rằng LJ$^-$ không suy dẫn được $\Rightarrow \neg\neg(p \vee \neg p)$, trong khi LJ suy dẫn được.
3. Suy dẫn bằng tay $\Rightarrow \neg\neg(p \vee \neg p)$ trong G4ip, và so sánh với `seq -prove`. Quy tắc nào của G4ip làm công việc mà lần dùng thứ hai của $\neg(p \vee \neg p)$ làm trong LJ?
:::
