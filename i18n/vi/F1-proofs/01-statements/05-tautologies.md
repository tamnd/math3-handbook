---
title: Hằng đúng và suy luận hợp lệ
source: content/F1-proofs/01-statements/05-tautologies.md
source_hash: "cc766461"
translator: agent
reviewed_by: ""
---

Có những công thức đúng ở mọi hàng của bảng chân trị, dù các chữ của chúng nói gì. Công thức đơn giản nhất là $p \vee \neg p$: “trời mưa hoặc trời không mưa”. Nó không cho ta biết gì về thời tiết, nhưng nó không bao giờ sai.

| $p$ | $\neg p$ | $p \vee \neg p$ | $p \wedge \neg p$ |
| --- | --- | --- | --- |
| T | F | T | F |
| F | T | T | F |

Cột cuối cho thấy trường hợp ngược lại: $p \wedge \neg p$, “trời mưa và trời không mưa”, sai ở mọi hàng.

::: definition def:tautology (Hằng đúng)
Một công thức là **hằng đúng** khi nó đúng ở mọi hàng của bảng chân trị của nó. Một công thức là **hằng sai** khi nó sai ở mọi hàng của bảng chân trị của nó.
:::

::: lean def:tautology
:::

Vậy $p \vee \neg p$ là một hằng đúng, và $p \wedge \neg p$ là một hằng sai. Phần lớn các công thức không thuộc loại nào: $p \Rightarrow q$ đúng ở ba hàng và sai ở một hàng. Một công thức là hằng đúng khi và chỉ khi phủ định của nó là hằng sai, vì $\neg$ đổi mỗi T ở cột cuối thành F.

Hằng đúng và tương đương là hai cách nhìn của cùng một ý. Theo định nghĩa của $\Leftrightarrow$, công thức $A \Leftrightarrow B$ đúng ở một hàng khi và chỉ khi $A$ và $B$ có cùng giá trị ở hàng đó. Vậy $A \equiv B$ khi và chỉ khi $A \Leftrightarrow B$ là một hằng đúng. Chương trình Go ở @sec:not-and-or kiểm tra một tương đương theo cách này.

::: example ex:stmt-tautologies (Ba hằng đúng)
1. Luật bài trung $p \vee \neg p$: mỗi mệnh đề đều đúng hoặc sai.
2. $(p \wedge q) \Rightarrow p$. Giả thiết của nó chỉ đúng ở hàng thứ nhất, nơi $p$ cũng đúng. Ở các hàng khác giả thiết sai, nên phép kéo theo đúng.
3. $p \Rightarrow (p \vee q)$. Ở các hàng mà $p$ đúng, $p \vee q$ cũng đúng. Ở các hàng khác giả thiết sai.
:::

## Suy luận hợp lệ

Một suy luận bắt đầu từ một số mệnh đề, gọi là các tiền đề, và kết thúc bằng một mệnh đề, gọi là kết luận. Sau đây là một suy luận về số tự nhiên:

> Nếu $n$ chia hết cho 6 thì $n$ là số chẵn. Số $n$ chia hết cho 6. Vậy $n$ là số chẵn.

Ta tin suy luận này mà không cần biết $n$. Dạng của nó là “$p \Rightarrow q$, và $p$, vậy $q$”, và chỉ dạng đó là quan trọng. Với mọi mệnh đề $p$ và $q$, nếu cả hai tiền đề đều đúng thì kết luận cũng đúng. Định nghĩa sau làm cho điều này trở nên chính xác.

::: definition def:stmt-valid-argument (Suy luận hợp lệ)
Một suy luận với các tiền đề $A_1, \dots, A_n$ và kết luận $B$ là một **suy luận hợp lệ** khi $B$ đúng ở mỗi hàng của bảng chân trị mà ở đó mọi tiền đề $A_1, \dots, A_n$ đều đúng. Nói cách khác, công thức $(A_1 \wedge \dots \wedge A_n) \Rightarrow B$ là một hằng đúng.
:::

::: lean def:stmt-valid-argument
:::

Một suy luận hợp lệ không hứa hẹn một kết luận đúng. Nó chỉ hứa hẹn kết luận đúng khi các tiền đề đúng. “Nếu 7 là số chẵn thì 49 là số chẵn; 7 là số chẵn; vậy 49 là số chẵn” là hợp lệ, và kết luận của nó sai, vì tiền đề thứ hai sai. Sự tách bạch này là khung của mọi chứng minh: phần logic phải hợp lệ, và các sự kiện ta xuất phát phải đúng.

Để kiểm tra một suy luận, hãy viết một bảng với các cột cho mọi tiền đề và cho kết luận. Đánh dấu các hàng mà mọi tiền đề đều đúng. Suy luận hợp lệ khi kết luận đúng ở mỗi hàng được đánh dấu. Sau đây là bảng của “$p \Rightarrow q$, và $p$, vậy $q$”:

| $p$ | $q$ | tiền đề $p \Rightarrow q$ | tiền đề $p$ | kết luận $q$ |
| --- | --- | --- | --- | --- |
| T | T | T | T | T |
| T | F | F | T | F |
| F | T | T | F | T |
| F | F | T | F | F |

Cả hai tiền đề chỉ cùng đúng ở hàng thứ nhất, và ở đó kết luận đúng. Vậy suy luận này hợp lệ.

::: proposition prop:stmt-argument-forms (Ba dạng suy luận hợp lệ)
Cho $p$, $q$ và $r$ là các mệnh đề. Ba dạng suy luận sau là hợp lệ.

1. **Modus ponens**: từ $p \Rightarrow q$ và $p$, suy ra $q$.
2. **Modus tollens**: từ $p \Rightarrow q$ và $\neg q$, suy ra $\neg p$.
3. Quy tắc bắc cầu: từ $p \Rightarrow q$ và $q \Rightarrow r$, suy ra $p \Rightarrow r$.
:::

::: proof
1. Bảng ở trên chứng minh điều này.
2. Tiền đề $\neg q$ chỉ đúng ở các hàng mà $q$ là F, tức là hàng thứ hai và hàng thứ tư của bảng ở trên. Ở hàng thứ hai, $p \Rightarrow q$ là F. Vậy cả hai tiền đề chỉ cùng đúng ở hàng thứ tư, nơi $p$ là F và kết luận $\neg p$ đúng.
3. Giả sử có một hàng làm kết luận $p \Rightarrow r$ sai. Khi đó ở hàng đó $p$ là T và $r$ là F. Nếu ở hàng đó $q$ là T thì tiền đề $q \Rightarrow r$ là F. Nếu $q$ là F thì tiền đề $p \Rightarrow q$ là F. Vậy không có hàng nào làm cả hai tiền đề đúng mà kết luận sai, và suy luận hợp lệ.
:::

::: lean prop:stmt-argument-forms
:::

Chứng minh của phần 3 không xét hết tám hàng. Nó tìm một hàng có thể cho thấy suy luận không hợp lệ, và chỉ ra rằng không có hàng như vậy. Chương 3 dùng ý tưởng này cho các chứng minh về số. @fig:stmt-argument-forms vẽ hai dạng đầu.

::: figure fig:stmt-argument-forms {fig=f1-argument-forms width=1}
Modus ponens (a) và modus tollens (b). Trong cả hai, mũi tên là tiền đề $p \Rightarrow q$. Ở (a), ta biết điểm đầu của mũi tên và có được điểm cuối của nó. Ở (b), ta biết điểm cuối không xảy ra, và vì thế điểm đầu cũng không xảy ra.
:::

Các tên gọi này là tiếng Latin. Modus ponens là “cách khẳng định”: ta khẳng định $p$, và ta có $q$. Modus tollens là “cách bác bỏ”: ta bác bỏ $q$, và $p$ cũng bị bác bỏ theo. Modus tollens là modus ponens áp dụng cho mệnh đề phản đảo $\neg q \Rightarrow \neg p$ ở @prop:contrapositive.

::: example ex:stmt-valid-numbers (Suy luận về các số)
1. “Nếu $x > 3$ thì $x^2 > 9$. Ta biết $x^2 \le 9$. Vậy $x \le 3$.” Đây là modus tollens, với $p$ là “$x > 3$” và $q$ là “$x^2 > 9$”. Suy luận này hợp lệ.
2. “Nếu $n$ chia hết cho 4 thì $n$ chia hết cho 2. Nếu $n$ chia hết cho 2 thì $n^2$ chia hết cho 4. Vậy nếu $n$ chia hết cho 4 thì $n^2$ chia hết cho 4.” Đây là quy tắc bắc cầu. Suy luận này hợp lệ.
:::

Có hai suy luận trông giống các dạng trên nhưng không hợp lệ. Một hàng của bảng mà mọi tiền đề đều đúng và kết luận sai cho thấy một suy luận không hợp lệ.

::: pitfall pit:stmt-affirm-consequent (Khẳng định kết luận)
“Nếu $n$ chia hết cho 6 thì $n$ là số chẵn. Số $n$ là số chẵn. Vậy $n$ chia hết cho 6.” Dạng của nó là “$p \Rightarrow q$, và $q$, vậy $p$”, và dạng này không hợp lệ. Ở hàng mà $p$ là F và $q$ là T, cả hai tiền đề đều đúng và kết luận sai. Số $n = 4$ là một trường hợp như vậy. Lỗi này nhầm phép kéo theo với mệnh đề đảo của nó.
:::

::: pitfall pit:stmt-deny-antecedent (Phủ định giả thiết)
“Nếu $n$ chia hết cho 6 thì $n$ là số chẵn. Số $n$ không chia hết cho 6. Vậy $n$ không phải là số chẵn.” Dạng của nó là “$p \Rightarrow q$, và $\neg p$, vậy $\neg q$”, và cùng hàng đó, $p$ là F và $q$ là T, cho thấy dạng này không hợp lệ. Một lần nữa $n = 4$ là một trường hợp như vậy. Lỗi này nhầm phép kéo theo với mệnh đề phản của nó.
:::

## Lời giải của câu đố bốn tấm thẻ

Bây giờ ta có thể giải câu đố mở đầu chương. Với mỗi thẻ, gọi $p$ là “thẻ có nguyên âm ở một mặt” và $q$ là “mặt kia của thẻ là một số chẵn”. Quy tắc khẳng định $p \Rightarrow q$ với mỗi thẻ, và nó sai với một thẻ khi và chỉ khi thẻ đó có $p$ đúng và $q$ sai: một nguyên âm đi với một số lẻ.

1. Thẻ E cho thấy một nguyên âm, nên $p$ đúng. Nếu số bị che của nó là số lẻ, quy tắc sai. Bạn phải lật thẻ này.
2. Thẻ K cho thấy một phụ âm, nên $p$ sai, và $p \Rightarrow q$ đúng dù số bị che là số nào. Bạn có thể để yên thẻ này.
3. Thẻ 4 cho thấy một số chẵn, nên $q$ đúng, và $p \Rightarrow q$ đúng dù chữ bị che là chữ nào. Bạn có thể để yên thẻ này. Lật nó lên chính là lỗi ở @pit:stmt-affirm-consequent.
4. Thẻ 7 cho thấy một số lẻ, nên $q$ sai. Nếu chữ bị che của nó là một nguyên âm, quy tắc sai. Bạn phải lật thẻ này. Đây là modus tollens: nếu quy tắc đúng thì thẻ 7 không có nguyên âm.

Vậy câu trả lời là hai thẻ E và 7. Wason nhận thấy rất ít người lật thẻ 7 [@wason1968]. Họ kiểm tra rằng quy tắc đúng ở nơi nó nói tới, nhưng họ không tìm trường hợp duy nhất có thể phá vỡ nó. Trong toán học, thói quen thứ hai này quan trọng nhất: để kiểm tra một khẳng định “nếu $p$ thì $q$”, hãy tìm một trường hợp có $p$ đúng và $q$ sai.

::: check chk:stmt-tautologies
1. $(p \Rightarrow q) \vee (q \Rightarrow p)$ là một hằng đúng, một hằng sai hay không phải cả hai?
2. Suy luận “$p \vee q$, và $\neg p$, vậy $q$” có hợp lệ không?
3. “Nếu hàm số là một đa thức thì nó liên tục. Hàm số không liên tục. Vậy nó không phải là một đa thức.” Hãy gọi tên dạng của suy luận này.
4. Một quy định nói rằng “nếu một người uống bia thì người đó ít nhất 18 tuổi”. Ở một bàn, bạn thấy bốn người: một người uống bia, một người uống nước trái cây, một người 25 tuổi, và một người 16 tuổi. Bạn phải kiểm tra đồ uống hoặc tuổi của những ai?
:::
