---
title: Ghi chú
source: content/F2-logic/01-propositional-formulas/notes.md
source_hash: "0a464d81"
translator: agent
reviewed_by: ""
---

## Lịch sử

*Begriffsschrift* năm 1879 của Gottlob Frege là ngôn ngữ hình thức đầu tiên cho logic [@frege1879]. Nó có một cú pháp chính xác, với phép kéo theo và phép phủ định làm các phép nối và có các lượng từ, cùng các quy tắc chứng minh chỉ nhìn vào hình thức của các công thức. Ký pháp hai chiều của nó (@exr:plf-frege) không tồn tại được, nhưng ý tưởng của nó thì còn: một công thức là một đối tượng mà ta có thể viết ra và kiểm tra. Một bản dịch tiếng Anh có trong tuyển tập tư liệu của van Heijenoort [@vanheijenoort1967].

Bài báo năm 1921 của Emil Post [@post1921] biến bảng chân trị thành một phương pháp của toán học. Ông chứng minh rằng phần mệnh đề của *Principia Mathematica* suy dẫn được đúng các hằng đúng: mỗi định lý có giá trị 1 ở mỗi dòng của bảng của nó, và mỗi công thức như vậy là một định lý (@exr:plf-post). Cùng bài báo đó nghiên cứu những tập phép nối nào biểu diễn được mọi hàm chân trị, chủ đề của Chương 2.

Ký pháp không dấu ngoặc của @sec:plf-unique-readability là của Jan Łukasiewicz, và được gọi là ký pháp Ba Lan theo tên đất nước của ông. Một số máy tính bỏ túi và ngôn ngữ lập trình dùng ảnh gương của nó, với phép nối đứng sau các phần của nó, vì một cái máy có thể tính giá trị các xâu như vậy bằng một ngăn xếp.

## Đi tiếp từ đây

Chương 2 nhóm $2^{2^n}$ hàm chân trị thành các dạng chuẩn và các đại số Boole, và tấn công cái giá của bảng chân trị bằng thuật toán DPLL. Chương 3 định nghĩa các phép suy dẫn, tức các cây công thức được dựng bằng các quy tắc, và Chương 4 chứng minh rằng một công thức có một phép suy dẫn từ $\Gamma$ đúng khi $\Gamma \models \varphi$. Chương 5 lặp lại công việc của chương này cho logic bậc nhất: hạng thức và công thức có lượng từ, tính đọc duy nhất, quy nạp và đệ quy theo công thức, và định nghĩa chân lý bằng đệ quy. Chương 11 mã hóa các công thức bằng các số, để số học có thể nói về chính các công thức của nó; sự phân biệt giữa ngôn ngữ đối tượng và siêu ngôn ngữ là điều mà lập luận đó dựa vào.

Trong F4, các công thức là một kiểu quy nạp của Lean, và đệ quy theo công thức là đệ quy cấu trúc, được máy kiểm tra. F5 nghiên cứu những câu hỏi nào về các xâu mà một chương trình có thể quyết định được.

## Sách khác

Cuốn *A Mathematical Introduction to Logic* của H. Enderton [@enderton2001, Chapter 1] trình bày nội dung của chương này với cùng chứng minh tính đọc duy nhất bằng cách đếm dấu ngoặc, và với dãy cấu tạo làm định nghĩa của công thức. Cuốn *Logic and Structure* của D. van Dalen [@vandalen2013, Chapter 2] định nghĩa công thức là tập đóng nhỏ nhất và chứng minh cùng các nguyên lý quy nạp và đệ quy, trước khi đến với suy diễn tự nhiên.
