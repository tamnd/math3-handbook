---
title: Vì sao cần một hệ chứng minh
source: content/F2-logic/03-propositional-deduction/01-pnd-why.md
source_hash: "7193ae81"
translator: agent
reviewed_by: ""
---

Một bảng chân trị quyết định một công thức có là hằng đúng hay không, và Chương 2 làm cho việc quyết định này nhanh hơn trong nhiều trường hợp. Vậy tại sao ta lại cần chứng minh? Mục này đưa ra ba lý do, rồi nêu những gì một hệ chứng minh phải cung cấp.

## Ba giới hạn của bảng

Giới hạn thứ nhất là kích thước. Một công thức với $n$ biến có một bảng với $2^n$ hàng (@alg:plf-truth-table). Cho $\varphi$ là một công thức bất kỳ với 40 biến. Bảng của $\varphi \to \varphi$ có $2^{40}$ hàng, khoảng $10^{12}$, nhưng lý do nó là một hằng đúng gói gọn trong một dòng: nếu $\varphi$ đúng thì $\varphi$ đúng. Một chứng minh có thể dùng dạng của công thức, còn bảng thì không.

Giới hạn thứ hai là các lượng từ. Chương 5 thêm vào các công thức như $\forall x\, (P(x) \to P(x))$, mà biến $x$ của nó chạy trên một tập có thể vô hạn. Một công thức như vậy không có bảng hữu hạn. Nhưng lập luận “lấy $x$ bất kỳ; nếu $P(x)$ thì $P(x)$” vẫn là một chứng minh ngắn. Các phương pháp chỉ tính toán không với tới logic bậc nhất, còn các phương pháp chứng minh thì có. Chương 6 mở rộng các quy tắc của chương này cho các lượng từ.

Giới hạn thứ ba là sự tin cậy. Một bảng trả lời “hằng đúng” hoặc “không phải hằng đúng”, và nó không đưa ra lý do nào mà người đọc có thể theo dõi. Một chứng minh là một chuỗi các bước, và mỗi bước có thể được kiểm tra riêng. F1 định nghĩa một chứng minh là một dãy các mệnh đề trong đó mỗi mệnh đề là một giả thiết, một sự kiện đã biết, hoặc suy ra từ các mệnh đề trước đó bằng một quy tắc logic (@def:proof). Định nghĩa đó để ngỏ câu hỏi “một quy tắc logic” là gì. Người đọc F1 chấp nhận modus ponens, chứng minh chia trường hợp và chứng minh bằng phản chứng vì chúng khớp với các bảng chân trị của F1, Chương 1. Chương này làm cho danh sách các quy tắc trở nên tường minh và hữu hạn.

## Một hệ chứng minh cung cấp gì

Một hệ chứng minh cho logic mệnh đề cố định một tập các đối tượng, các chứng minh, và nói với mỗi chứng minh rằng nó chứng minh công thức nào và từ những giả thiết nào. Ta đòi hỏi bốn điều ở nó.

1. Mỗi chứng minh là một đối tượng hữu hạn, được dựng từ các công thức bằng một danh sách cố định các quy tắc.
2. Việc một đối tượng có là một chứng minh của $\varphi$ từ các giả thiết cho trước hay không có thể được kiểm tra bằng một thuật toán, trong thời gian tăng chậm theo kích thước của đối tượng.
3. Hệ là đúng đắn: mỗi công thức mà nó chứng minh được từ $\Gamma$ là một hệ quả ngữ nghĩa của $\Gamma$ (@def:plf-consequence).
4. Hệ là đầy đủ: mỗi hệ quả ngữ nghĩa của $\Gamma$ có một chứng minh từ $\Gamma$.

Suy diễn tự nhiên, mà @sec:pnd-trees định nghĩa, có cả bốn tính chất. @sec:pnd-checking đưa ra thuật toán cho tính chất 2, và Chương 4 chứng minh các tính chất 3 và 4. Tính chất 2 là điều một trợ lý chứng minh như Lean cần: F4 phát biểu các định lý toán học trong Lean, và Lean kiểm tra mỗi chứng minh bằng một chương trình loại này.

Các tính chất 1 và 2 không nói gì về cách tìm một chứng minh. Một phép suy dẫn của một hằng đúng có thể ngắn hơn nhiều so với bảng của nó, như với $\varphi \to \varphi$ ở trên. Nhưng chưa ai biết một phương pháp tìm được một chứng minh ngắn cho mọi hằng đúng, và các câu hỏi của Chương 2 về SAT trở lại ở đây dưới một dạng mới. Cuốn sách này không bàn thêm về chúng.

## Hai ngôn ngữ

Một phép suy dẫn là một đối tượng toán học, một cây các công thức, và ta chứng minh các định lý về các phép suy dẫn. Vậy có hai ngôn ngữ cùng hoạt động, như trong @fig:plf-object-meta. Các công thức của phép suy dẫn thuộc ngôn ngữ đối tượng. Các khẳng định về phép suy dẫn, như “cây này là một phép suy dẫn của $\varphi$ từ $\Gamma$” hay “mỗi phép suy dẫn có hữu hạn giả thiết”, thuộc siêu ngôn ngữ, tức là ngôn ngữ thường ngày và toán học của F1. Ký hiệu $\vdash$ của @sec:pnd-trees thuộc siêu ngôn ngữ, giống như $\models$ của Chương 1. Phép nối $\to$ thuộc ngôn ngữ đối tượng. Một phần lớn của chương này liên hệ hai ngôn ngữ: quy tắc ${\to}\mathrm{I}$ của @sec:pnd-and-implies biến một phép suy dẫn của $\psi$ từ $\varphi$, một sự kiện của siêu ngôn ngữ, thành một phép suy dẫn của công thức $\varphi \to \psi$.

::: check chk:pnd-why
1. Bảng của $(p_1 \wedge \dots \wedge p_{30}) \to p_1$ có bao nhiêu hàng? Hãy đưa ra một lý do gói trong một dòng vì sao nó là một hằng đúng.
2. Những cái nào sau đây thuộc ngôn ngữ đối tượng: $p \to q$, “$p \to q$ là một hằng đúng”, $\{p\} \models q$?
3. Một hệ chứng minh được mọi công thức. Tính chất nào trong bốn tính chất không thỏa?
:::
