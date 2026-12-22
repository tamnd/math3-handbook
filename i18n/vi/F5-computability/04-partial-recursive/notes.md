---
title: Ghi chú
source: content/F5-computability/04-partial-recursive/notes.md
source_hash: "c37b1aef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931, trong một lá thư gửi Gödel, Herbrand đề xuất định nghĩa các hàm tính được bằng các hệ phương trình. Gödel làm cho đề xuất đó chính xác trong các bài giảng ở Princeton năm 1934, với các quy tắc để suy ra các giá trị của một hàm từ các phương trình của nó [@godel1934]. Năm 1936, Kleene chứng minh rằng các hàm đệ quy tổng quát này được cho bởi các quy tắc của Chương 3 cùng với toán tử số nhỏ nhất $\mu$. Chứng minh của ông mã hóa các phép suy diễn từ một hệ phương trình bằng các số, như @sec:murec-from-machines mã hóa các lần chạy của một chương trình, và đưa ra định lý dạng chuẩn đầu tiên [@kleene1936]. Các hàm bộ phận, và cùng với chúng là hình thức của lý thuyết trong chương này, xuất hiện hai năm sau, khi Kleene để cho phép tìm kiếm chạy mãi.

Năm 1936, Church đề xuất rằng các hàm có thể được tính bằng một phương pháp hiệu quả đúng là các hàm λ-định nghĩa được, hay tương đương là các hàm đệ quy tổng quát [@church1936a]. Cùng năm đó, Turing, làm việc riêng ở Cambridge, đưa ra các máy của ông và phân tích của ông về một người tính toán [@turing1937], và Post mô tả một mô hình gần với mô hình của Turing [@post1936]. Năm 1943, Kleene gọi khẳng định này là *luận đề Church*, và trong cuốn sách năm 1952 ông cũng viết về *luận đề Turing*, cho khẳng định rằng các hàm tính được bằng máy Turing là các hàm tính được [@kleene1952]. Tên gọi chung xuất hiện về sau.

Các máy thanh ghi của Chương 1 được định nghĩa bởi Minsky và bởi Shepherdson và Sturgis, những người đã chứng minh rằng chúng tính đúng các hàm đệ quy bộ phận [@minsky1961; @shepherdson1963]. Năm 1980, Gandy phát biểu các nguyên lý của ông cho các cơ chế, để bao trùm các máy làm việc song song [@gandy1980]. Wolfram phỏng đoán rằng quy tắc 110 có thể mô phỏng mọi máy Turing, và Cook đã chứng minh điều đó [@cook2004].

Năm 1996, Soare lập luận rằng chủ đề này nên được gọi là lý thuyết tính được thay vì lý thuyết đệ quy, vì đối tượng của nó là những gì có thể tính được. Ông kể lịch sử của luận đề từ góc nhìn đó [@soare1996]. Tập sách này theo cách dùng của ông.

## Đi tiếp từ đây

Chương 5 thêm phép tính λ vào vòng của @fig:murec-opening. Chương 6 viết ra chương trình phổ dụng mà dạng chuẩn hứa hẹn, và chứng minh rằng bài toán dừng không quyết định được. Chương 7 quy các bài toán khác về chương trình về bài toán đó, và chứng minh định lý Rice. Chương 8 nghiên cứu các tập của @exr:murec-graph, các miền xác định của các hàm đệ quy bộ phận, dưới dạng các tập liệt kê được bằng máy tính, và chứng minh định lý đệ quy của Kleene. Chương 9 định nghĩa đồ thị của mọi hàm đệ quy bộ phận bằng một công thức số học, đi theo hạng thức của hàm và dùng dạng chuẩn. Nó chứng minh tính biểu diễn được mà F2 đã phát biểu ở @prop:inc-representability, và rút ra định lý Gödel từ tính không quyết định được của bài toán dừng. Chương 14 hỏi một phép tính kéo dài bao lâu, và thay luận đề của chương này bằng một luận đề về thời gian đa thức.

## Sách khác

[@cutland1980] chứng minh rằng các máy thanh ghi không giới hạn của nó tính đúng các hàm đệ quy bộ phận, với các chương trình cho phép hợp, phép đệ quy và phép cực tiểu hóa ở một chiều và một phép mã hóa các lần chạy ở chiều kia, như chương này làm. Cuốn sách bàn về luận đề Church ở Chương 3 của nó. [@kleene1952] chứng minh định lý dạng chuẩn cho các hệ phương trình và cho các máy Turing, và phát biểu hai luận đề. Mathlib định nghĩa `Nat.Partrec`, các mã `Nat.Partrec.Code` với các trình thông dịch `eval` và `evaln`, và `Computable` cho các hàm toàn phần giữa các kiểu có một phép mã hóa [@mathlib2026]. Tệp `Mathlib/Computability/TuringMachine/ToPartrec.lean` dịch các hàm đệ quy bộ phận thành các máy Turing, qua một mô hình riêng của nó, và @sec:murec-mathlib đọc các định nghĩa này.
