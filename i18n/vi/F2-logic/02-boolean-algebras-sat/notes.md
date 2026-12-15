---
title: Ghi chú
source: content/F2-logic/02-boolean-algebras-sat/notes.md
source_hash: "7798ee86"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn *Laws of Thought* của G. Boole năm 1854 coi logic là một đại số các lớp, với 1 cho cả lớp và 0 cho lớp rỗng [@boole1854]. E. V. Huntington đưa ra vào năm 1904 một số hệ định đề độc lập cho đại số này, và chứng minh với mỗi hệ rằng không định đề nào suy ra từ các định đề còn lại [@huntington1904]. Tính kết hợp không nằm trong các định đề của hệ thứ nhất của ông (@exr:bool-huntington). M. H. Stone chứng minh vào năm 1936 rằng mỗi đại số Boole đẳng cấu với một đại số tập hợp, với các iđêan tối đại đóng vai trò các điểm [@stone1936] (@exr:bool-stone-ideals).

Năm 1938 C. E. Shannon áp dụng đại số Boole vào các mạch rơle và công tắc, và dùng nó để đơn giản hóa và thiết kế mạch (@exr:bool-shannon) [@shannon1938]. W. V. Quine nghiên cứu bài toán dạng chuẩn ngắn nhất vào năm 1952, bằng các nguyên nhân nguyên tố (@exr:bool-quine) [@quine1952].

M. Davis và H. Putnam đưa ra thủ tục của họ cho các tập mệnh đề tuyển vào năm 1960, như một phần của một phương pháp cho logic bậc nhất [@davis1960]. Quy tắc khử biến của thủ tục này dùng quá nhiều bộ nhớ, và năm 1962 M. Davis, G. Logemann và D. Loveland thay nó bằng phép tách nhánh [@davis1962]; kết quả là thuật toán DPLL của @sec:bool-dpll. S. Cook chứng minh năm 1971 rằng mọi bài toán mà một máy không tất định quyết định được trong thời gian đa thức đều quy về SAT [@cook1971], và A. Haken chứng minh năm 1985 rằng các công thức chuồng bồ câu không có phép bác bỏ ngắn nào bằng phép hợp giải [@haken1985].

## Đi tiếp từ đây

Chương 3 đưa ra một phương pháp thứ hai để chỉ ra một công thức là hằng đúng: một phép suy diễn, có thể ngắn hơn một bảng rất nhiều. Chương 4 chứng minh rằng hai phương pháp này khớp nhau, và chứng minh tính compact của nó dùng một phép liệt kê giống như ở @lem:bool-ultrafilter-exists. Chương 8 xây dựng siêu tích từ các siêu lọc của một tập lũy thừa. F5 định nghĩa máy và lớp NP, và chứng minh định lý Cook.

## Sách khác

S. Givant và P. Halmos, *Introduction to Boolean Algebras* [@givant2009], phát triển lý thuyết của chương này xa hơn nhiều, với tô pô của không gian Stone. Cuốn *A Mathematical Introduction to Logic* của H. Enderton [@enderton2001, Sections 1.5 and 1.6] bàn về các tập phép nối đầy đủ và các mạch chuyển mạch.
