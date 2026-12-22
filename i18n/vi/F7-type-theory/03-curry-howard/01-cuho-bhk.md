---
title: Chứng minh là phép dựng
source: content/F7-type-theory/03-curry-howard/01-cuho-bhk.md
source_hash: "bd76a65f"
translator: agent
reviewed_by: ""
---

Mục này cho cách đọc mà cả chương dựa vào: một chứng minh là một phép dựng. Theo cách đọc này luật bài trung không có chứng minh, và logic còn lại là logic trực giác của F2.

## Cách đọc của Brouwer, Heyting và Kolmogorov

Trong logic cổ điển một công thức là đúng hoặc sai, và một chứng minh chỉ ra là cái nào. Brouwer không chấp nhận điều này cho các phát biểu về các tập vô hạn: để khẳng định rằng tồn tại một số có một tính chất, ông đòi một cách để tìm ra nó. Heyting và Kolmogorov viết ra một chứng minh là gì theo quan điểm này, mỗi lần một phép nối [@kolmogorov1932].

::: definition def:cuho-bhk (Diễn giải BHK)
**Diễn giải BHK** nói một chứng minh của một công thức là gì, bằng quy nạp theo công thức.

1. Một chứng minh của $A \wedge B$ là một cặp gồm một chứng minh của $A$ và một chứng minh của $B$.
2. Một chứng minh của $A \vee B$ là một chứng minh của $A$ hoặc một chứng minh của $B$, cùng với thông tin cho biết đó là cái nào trong hai cái.
3. Một chứng minh của $A \to B$ là một phương pháp biến mỗi chứng minh của $A$ thành một chứng minh của $B$.
4. Không có chứng minh nào của $\bot$.

Một chứng minh của một công thức nguyên tử được để ngỏ; nó phụ thuộc vào điều mà nguyên tử nói. Vì $\neg A$ là $A \to \bot$, một chứng minh của $\neg A$ là một phương pháp biến mỗi chứng minh của $A$ thành một chứng minh của $\bot$, và vì thế chỉ ra rằng $A$ không có chứng minh.
:::

::: lean def:cuho-bhk
:::

Từ “phương pháp” trong mệnh đề 3 không được làm cho chính xác, nên định nghĩa là một chỉ dẫn chứ không phải một định nghĩa toán học thuộc loại mà F2 cho đối với chân lý. Phần còn lại của chương làm cho nó chính xác theo một cách. Một phương pháp là một hạng thức λ có kiểu, và một chứng minh của $A \wedge B$ là một cặp $\langle M, N \rangle$. Một chứng minh của $A \vee B$ là một hạng thức $\operatorname{inl}_B M$ hoặc $\operatorname{inr}_A N$ mang thông tin cho biết vế nào đúng. Các hạng thức này được định nghĩa trong @sec:cuho-correspondence.

## Một vài công thức theo cách đọc này

Lấy $A \to (B \to A)$. Một chứng minh là một phương pháp nhận một chứng minh $a$ của $A$ và trả về một chứng minh của $B \to A$, tức là một phương pháp nhận một chứng minh của $B$ và trả về một chứng minh của $A$. Phương pháp bỏ qua đầu vào của nó và trả về $a$ là đủ. Theo ký hiệu của Chương 2 nó là $\lambda a{:}A.\lambda b{:}B.a$, tổ hợp tử $K$ có kiểu.

Lấy $A \to \neg \neg A$, tức là $A \to ((A \to \bot) \to \bot)$. Cho một chứng minh $a$ của $A$, ta cần một phương pháp biến một chứng minh $k$ của $A \to \bot$ thành một chứng minh của $\bot$; hãy áp dụng $k$ cho $a$. Vậy phương pháp là $\lambda a{:}A.\lambda k{:}\neg A.k\,a$.

Bây giờ lấy $A \vee \neg A$. Một chứng minh là một chứng minh của $A$ hoặc một chứng minh của $\neg A$, kèm thông tin cho biết là cái nào. Với một $A$ tổng quát ta không biết cái nào cả. Giả sử $A$ nói rằng một số nào đó có một tính chất kiểm tra được với mỗi số. Khi đó một chứng minh của $A$ là một số có tính chất đó, và một chứng minh của $\neg A$ là một phương pháp bác bỏ mỗi ứng viên. Một chứng minh của $A \vee \neg A$ cho mọi $A$ như thế sẽ quyết định mỗi câu hỏi như thế, và không có phương pháp nào được biết làm được điều này. Vậy cách đọc BHK không cho chứng minh nào của luật bài trung. Nó cũng không cho chứng minh nào của $\neg \neg A \to A$. Một phương pháp biến một bác bỏ của $\neg A$ thành một chứng minh của $A$ sẽ phải tạo ra một vật chứng từ hiểu biết rằng việc thiếu một vật chứng dẫn tới một mâu thuẫn.

Công thức $\neg \neg (A \vee \neg A)$ thì khác. Cho một chứng minh $k$ của $\neg (A \vee \neg A)$, ta cần một chứng minh của $\bot$. Một phương pháp biến một chứng minh $a$ của $A$ thành $k(\operatorname{inl} a)$, một chứng minh của $\bot$, là một chứng minh của $\neg A$. Khi đó $\operatorname{inr}$ của phương pháp này là một chứng minh của $A \vee \neg A$, và $k$ áp dụng cho nó là một chứng minh của $\bot$. Vậy phủ định kép của luật bài trung có một chứng minh, dù luật bài trung không có. Hạng thức là $\lambda k{:}\neg(A \vee \neg A).k(\operatorname{inr}_A(\lambda a{:}A.k(\operatorname{inl}_{\neg A} a)))$.

## Logic trực giác

F2 định nghĩa logic trực giác bằng các quy tắc: một phép suy dẫn là trực giác nếu nó không dùng quy tắc RAA, và $\Gamma \vdash_{\mathrm{i}} A$ nói rằng một phép suy dẫn trực giác của $A$ có các giả thiết mở của nó nằm trong $\Gamma$ (@def:pnd-intuitionistic). Chín quy tắc còn lại là các quy tắc của @fig:pnd-rule-chart trừ RAA. RAA không phù hợp với cách đọc BHK, vì lý do đã nêu ở trên cho $\neg \neg A \to A$.

F2 đã chứng minh bằng ba giá trị chân lý rằng $\nvdash_{\mathrm{i}} p \vee \neg p$, $\nvdash_{\mathrm{i}} \neg\neg p \to p$ và $\nvdash_{\mathrm{i}} ((p \to q) \to p) \to p$ (@prop:psc-peirce-not-intuitionistic). Một bảng như thế không dùng được cho mọi công thức không có phép suy dẫn. Chương này cho hai phương pháp dùng được: một cuộc tìm kiếm hạng thức chứng minh trong @sec:cuho-inhabitation, cho các công thức không có $\vee$, và các mô hình Kripke trong @sec:cuho-kripke, cho mọi công thức.

Trong chương này các công thức là các công thức của F2 dựng từ các biến $p$, $q$, $r$, ... và $\bot$ bằng $\wedge$, $\vee$ và $\to$, và $\neg A$ là $A \to \bot$. Ta viết các công thức bằng các chữ cái $A$, $B$, $C$, như Chương 2 viết các kiểu, vì chúng sẽ là các kiểu. $\to$ kết hợp về bên phải, $\wedge$ gắn chặt hơn $\vee$, và cả hai gắn chặt hơn $\to$, nên $p \wedge q \to q \wedge p$ là $(p \wedge q) \to (q \wedge p)$.
