---
title: Những gì logic bậc nhất không nói được
source: content/F2-logic/08-compactness-lowenheim-skolem/07-lsk-limits.md
source_hash: "b79d03ef"
translator: agent
reviewed_by: ""
---

Tính compact và các định lý Löwenheim-Skolem là những sự kiện về logic bậc nhất, và chúng đặt ra giới hạn cho nó. Một tính chất của cấu trúc là *tiên đề hóa được bậc nhất* khi có một tập câu mà các mô hình của nó đúng là các cấu trúc có tính chất đó. Mục này gom lại các tính chất không tiên đề hóa được bậc nhất, rồi xem xét một logic phát biểu được chúng và phải trả giá cho điều đó.

## Bốn tính chất

Tính hữu hạn không tiên đề hóa được bậc nhất (@prop:lsk-finite-not-axiomatizable). Chứng minh đã thêm các câu $\lambda_n$ và dùng tính compact. Cùng khuôn đó dùng được cho thứ tự. Một thứ tự tuyến tính $<$ trên một tập là một *thứ tự tốt* khi mỗi tập con không rỗng có một phần tử nhỏ nhất. Thứ tự của $\mathbb{N}$ là một thứ tự tốt. Thứ tự của $\mathbb{Z}$ thì không, vì $\mathbb{Z}$ không có phần tử nhỏ nhất.

::: proposition prop:lsk-well-order-not-axiomatizable (Tính thứ tự tốt không phải bậc nhất)
Cho $\mathcal{L} = \{ < \}$. Không có tập câu $T$ nào của $\mathcal{L}$ mà các mô hình của nó đúng là các tập được sắp thứ tự tốt.
:::

::: proof
Giả sử các mô hình của $T$ là các thứ tự tốt. Thêm các ký hiệu hằng mới $c_0, c_1, c_2, \dots$ và đặt $T' = T \cup \{ c_{n + 1} < c_n : n \in \mathbb{N} \}$. Một tập con hữu hạn của $T'$ nhắc tới $c_0, \dots, c_m$ với một $m$ nào đó. Diễn giải $c_k$ là $m - k$ trong $(\mathbb{N}, <)$, một mô hình của $T$, với $k \leq m$, và các hằng còn lại là $0$. Khi đó $c_{k + 1} < c_k$ đúng với $k < m$, nên cấu trúc này là một mô hình của tập con hữu hạn đó. Theo @thm:lsk-compactness, $T'$ có một mô hình $\mathfrak{A}$. Bỏ các hằng đi, $\mathfrak{A}$ là một mô hình của $T$, nên nó là một thứ tự tốt. Nhưng tập $\{ c_n^{\mathfrak{A}} : n \in \mathbb{N} \}$ không rỗng và không có phần tử nhỏ nhất, vì $c_{n + 1}^{\mathfrak{A}} < c_n^{\mathfrak{A}}$ với mỗi $n$. Đây là một mâu thuẫn.
:::

Các số tự nhiên chuẩn cũng không cố định được. Theo @prop:lsk-nonstandard-n, mỗi tập câu bậc nhất đúng trong $\mathfrak{N}$ cũng đúng trong một cấu trúc đếm được không đẳng cấu với $\mathfrak{N}$. Vậy không lý thuyết bậc nhất nào mô tả $\mathfrak{N}$ sai khác một đẳng cấu, kể cả lý thuyết gồm mọi câu đúng. Tính chất thứ tư là tính liên thông: trong ngôn ngữ có một ký hiệu quan hệ hai ngôi cho các cạnh, không tập câu nào có các mô hình đúng là các đồ thị liên thông. @exr:lsk-connected chứng minh điều này, với các câu nói “không có đường đi độ dài $n$ từ $c$ tới $d$”. @fig:lsk-limits gom bốn lập luận lại.

::: figure fig:lsk-limits {fig=f2-lsk-limits width=0.95}
Bốn tính chất không tiên đề hóa được bậc nhất, mỗi tính chất đi cùng các câu mới mà lập luận compact thêm vào. Mỗi phần hữu hạn của tập mới có một mô hình có tính chất đó, còn một mô hình của cả tập thì không có.
:::

Trong mỗi trường hợp, tính chất nói về mọi tập con của miền hoặc về mọi độ dài hữu hạn cùng một lúc. Một thứ tự tốt đòi hỏi một phần tử nhỏ nhất trong mỗi tập con không rỗng. Các số chuẩn là tập nhỏ nhất chứa $0$ và đóng với $S$. Một công thức bậc nhất chỉ lượng hóa trên các phần tử, và tính compact cho phép các câu mới đẩy mô hình vượt qua mỗi cận hữu hạn.

## Logic bậc hai

Trong *logic bậc hai* còn có các biến $X, Y, \dots$ cho các quan hệ trên miền, và các lượng từ trên chúng. Một cấu trúc diễn giải chúng bằng mọi quan hệ có số ngôi phù hợp. Logic bậc hai nói được mỗi tính chất trong bốn tính chất trên. Chẳng hạn, tiên đề quy nạp của Peano,
$$ \forall X \, \bigl( (X(0) \wedge \forall x \, (X(x) \to X(S(x)))) \to \forall x \, X(x) \bigr) , $$
nói rằng mỗi tập chứa $0$ và đóng với $S$ là toàn bộ miền. Cùng với các tiên đề nói $S$ là đơn ánh và $0$ không phải là một giá trị của $S$, mỗi mô hình của câu này đẳng cấu với $(\mathbb{N}, 0, S)$. Tính hữu hạn là câu nói rằng mỗi hàm đơn ánh từ miền vào chính nó là toàn ánh, với một biến $F$ cho một quan hệ hai ngôi là đồ thị của một hàm.

Cái giá là tính compact. Gọi $\mathrm{Fin}$ là câu bậc hai cho tính hữu hạn. Mỗi tập con hữu hạn của $\{ \mathrm{Fin} \} \cup \{ \lambda_n : n \geq 1 \}$ có một mô hình, còn cả tập thì không có. Vậy tính compact không đúng với logic bậc hai. Khi đó tính đầy đủ cũng không đúng. Giả sử có một hệ chứng minh với các phép suy dẫn hữu hạn sao cho $T \models \sigma$ kéo theo $T \vdash \sigma$ với các câu bậc hai. Chứng minh của @thm:lsk-compactness sẽ đi qua được, vì nó chỉ dùng tính đầy đủ và tính hữu hạn của phép suy dẫn. Vậy không có hệ chứng minh nào như thế. Định lý Löwenheim-Skolem đi xuống cũng không đúng, vì tính chất cận trên nhỏ nhất của $\mathfrak{R}$ là một câu bậc hai, và @ex:lsk-countable-reals cho thấy các mô hình của nó không đếm được.

## Định lý Lindström

Logic bậc nhất là một thế cân bằng: nó nói được ít hơn logic bậc hai, và bù lại nó có tính compact và các định lý Löwenheim-Skolem. Lindström đã chỉ ra rằng thế cân bằng này là chính xác [@lindstrom1969]. Ông định nghĩa, theo nghĩa tổng quát, một logic là một lớp câu cùng với một quan hệ thỏa mãn tôn trọng đẳng cấu. Giả sử một logic nói được mọi điều logic bậc nhất nói được. Giả sử nó cũng có định lý compact và định lý Löwenheim-Skolem đi xuống, ở dạng mỗi câu có một mô hình vô hạn thì có một mô hình đếm được. Định lý của ông nói rằng một logic như vậy không nói được gì hơn logic bậc nhất. Phát biểu chính xác và một chứng minh có trong [@ebbinghaus2021].

::: check chk:lsk-limits
1. Trong chứng minh của @prop:lsk-well-order-not-axiomatizable, hãy viết ra cách diễn giải $c_0$, $c_1$, $c_2$ và $c_3$ cho tập con hữu hạn nhắc tới $c_0, \dots, c_3$.
2. Lớp các thứ tự tuyến tính có phần tử nhỏ nhất có tiên đề hóa được bậc nhất không? Cho một câu, hoặc giải thích tại sao không.
3. Bước nào của chứng minh @thm:lsk-compactness hỏng với logic bậc hai?
:::
