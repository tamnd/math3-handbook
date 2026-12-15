---
title: Ghi chú
source: content/F2-logic/05-first-order-languages/notes.md
source_hash: "62c13be1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn *Begriffsschrift* năm 1879 của G. Frege đưa ra ngôn ngữ hình thức đầu tiên cho logic có lượng từ, cùng với phép kéo theo, phép phủ định và các quy tắc chứng minh [@frege1879]. Ký pháp của nó là hai chiều, và lượng từ chạy trên mọi đối tượng của nó chính là $\forall$ của chương này.

C. S. Peirce, trong một bài báo năm 1885 về đại số của logic, đưa ra từ “lượng từ” (quantifier) [@peirce1885]. Ông viết hai lượng từ như một tổng và một tích chạy trên mọi đối tượng: $\exists x \, \varphi$ như một phép “hoặc” dài của các thể hiện của $\varphi$, và $\forall x \, \varphi$ như một phép “và” dài. Trên một miền hữu hạn, đây chính là điều mà @alg:fol-eval tính.

Bài báo của A. Tarski về khái niệm chân lý trong các ngôn ngữ hình thức hóa định nghĩa sự thỏa mãn của một công thức bằng đệ quy theo công thức, và từ đó định nghĩa chân lý của một câu [@tarski1971]. @def:fol-satisfaction là một dạng của định nghĩa này, và @exr:fol-tarski-sequences so sánh nó với định nghĩa bằng dãy.

## Đi tiếp từ đây

Chương 6 thêm các quy tắc suy diễn tự nhiên cho $\forall$, $\exists$ và $=$ vào các quy tắc của Chương 3. Các quy tắc loại bỏ $\forall$ và đưa vào $\exists$ là @cor:fol-instance được đọc như các quy tắc, và các điều kiện phụ của chúng là tính thế được của @def:fol-substitutable. Tính đúng đắn được chứng minh bằng quy nạp theo phép suy dẫn với @thm:fol-substitution và @thm:fol-coincidence. Chương 7 chứng minh rằng các quy tắc suy dẫn được mỗi hệ quả $\Gamma \models \varphi$, theo kế hoạch của Chương 4 và với các ký hiệu hằng mới làm nhân chứng. Chương 8 chứng minh tính compact và các định lý của Löwenheim và Skolem về kích thước của các mô hình; với tính compact, không tập câu nào có các mô hình đúng là các cấu trúc hữu hạn. Chương 9 chứng minh rằng $(\mathbb{Q}, <)$ và $(\mathbb{R}, <)$ thỏa mãn cùng các câu, và nghiên cứu các tập mà các công thức định nghĩa. Tập F8, Lý thuyết mô hình, bắt đầu từ các chương này.

## Sách khác

*A Mathematical Introduction to Logic* của H. Enderton [@enderton2001] định nghĩa các hạng thức và các công thức nguyên tử ở dạng Ba Lan như chương này, chứng minh tính đọc duy nhất bằng cách đếm, và xử lý phép thế với cùng khái niệm hạng thức thế được. *Mathematical Logic* của H.-D. Ebbinghaus, J. Flum và W. Thomas [@ebbinghaus2021] định nghĩa sự thỏa mãn bằng các phép gán, và chứng minh các bổ đề trùng khớp, bổ đề thế và bổ đề đẳng cấu. *Logic and Structure* của D. van Dalen [@vandalen2013] giới thiệu các cấu trúc trước cú pháp của hạng thức và công thức, và cũng xử lý các dạng tiền tố.
