---
title: Công thức mệnh đề và bảng chân trị
source: content/F2-logic/01-propositional-formulas/index.md
source_hash: "97ba6f7b"
translator: agent
reviewed_by: ""
---

Trong F1, bạn đã viết $(p \wedge q) \Rightarrow \neg r$ và điền bảng chân trị của nó, từng dòng một. Bạn coi công thức là tên của một phát biểu, và bạn quan tâm đến giá trị chân lý của nó. Trong chương này, chính công thức là đối tượng. Nó là một xâu gồm mười ký hiệu, và ta đặt câu hỏi về các xâu. Những xâu nào là công thức? Một xâu có thể được đọc theo hai cách không? Một chương trình tính giá trị của một công thức mà nó đọc dưới dạng văn bản như thế nào? @fig:plf-opening cho thấy ba bộ mặt của một công thức mà chương này nối lại với nhau: xâu, cây cấu tạo của nó, và bảng chân trị của nó.

::: figure fig:plf-opening {fig=f2-plf-opening width=0.95}
Công thức $((p \wedge q) \to \neg r)$ được vẽ theo ba cách. Bên trái: xâu gồm mười ký hiệu của nó. Ở giữa: cây cấu tạo của nó, với phép nối chính $\to$ ở gốc. Bên phải: bảng chân trị của nó, với giá trị 0 chỉ ở dòng mà $p$, $q$ và $r$ đều nhận giá trị 1.
:::

Các câu trả lời cần được làm cẩn thận, vì mọi thứ về sau trong cuốn sách dựa trên chúng. Một chứng minh trong Chương 3 là một cây các công thức, và một chương trình kiểm tra nó từng ký hiệu một. Các định lý của Chương 4 và 7 nói rằng mọi công thức có một tính chất, và chứng minh của chúng đi bằng quy nạp theo công thức. Định nghĩa chân lý trong Chương 5 là một phép đệ quy theo công thức. Vì vậy chương này dựng lên ba công cụ mà cuốn sách dùng nhiều nhất. Đó là định lý đọc duy nhất, nói rằng một công thức có đúng một cây cấu tạo, phép chứng minh bằng quy nạp theo công thức, và phép định nghĩa bằng đệ quy theo công thức. Sau đó chương định nghĩa phép gán chân trị, tập thỏa được và hệ quả ngữ nghĩa, tức phía ý nghĩa của logic mệnh đề, và kết thúc bằng cái giá của bảng chân trị, điều dẫn tới Chương 2 và 3.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định một xâu ký hiệu có phải là công thức hay không, và vẽ cây cấu tạo của một công thức;
- chứng minh định lý đọc duy nhất, và dùng nó để đọc một công thức bằng một chương trình;
- chứng minh một sự kiện về mọi công thức bằng quy nạp theo công thức, và định nghĩa một hàm trên các công thức bằng đệ quy;
- tính giá trị của một công thức dưới một phép gán chân trị, và chứng minh rằng giá trị đó chỉ phụ thuộc vào các biến xuất hiện trong công thức;
- quyết định một tập công thức có thỏa được hay không và có $\Gamma \models \varphi$ hay không, và chuyển qua lại giữa hệ quả và tính không thỏa được;
- thay các công thức vào chỗ các biến và thay một công thức con bằng một công thức tương đương, và nói mỗi phép toán giữ lại điều gì;
- đếm các hàm chân trị của $n$ biến, và giải thích vì sao bảng chân trị không mở rộng được cho bài toán lớn.

## Kiến thức cần có

Bạn cần Chương 1 của F1: các phép nối (@def:connective), bảng chân trị và @alg:truth-table, hằng đúng (@def:tautology), tương đương logic (@def:logical-equivalence) và lập luận hợp lệ (@def:stmt-valid-argument). Từ Chương 7 của F1, bạn cần quy nạp, quy nạp mạnh (@thm:strong-induction) và định nghĩa đệ quy, và từ Chương 11, định lý đệ quy (@thm:recursion-theorem). Từ Chương 5 của F1, bạn cần hàm và dãy hữu hạn. Các câu hỏi của @sec:f2-are-you-ready kiểm tra phần kiến thức này.
