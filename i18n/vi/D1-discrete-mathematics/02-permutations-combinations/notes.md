---
title: Ghi chú
source: content/D1-discrete-mathematics/02-permutations-combinations/notes.md
source_hash: "e941c3c8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các phép đếm cách chọn nằm trong số những kết quả lâu đời nhất của tổ hợp. Các tác giả ở Ấn Độ đã đếm số cách pha trộn các vị, các loại hương liệu, và các âm tiết dài và ngắn của một câu thơ, nhiều thế kỷ trước châu Âu. Vào thế kỷ thứ mười hai, Bhaskara II đưa ra các quy tắc về chỉnh hợp và tổ hợp mà chương này chứng minh. Năm 1321, Levi ben Gerson chứng minh các công thức cho $n!$, $n^{\underline{k}}$ và $\binom{n}{k}$ bằng một lập luận gần với quy nạp. [@knuth2011, Section 7.2.1.7] kể chi tiết lịch sử này.

Quy tắc của @alg:next-permutation tìm hoán vị kế tiếp theo thứ tự từ điển có từ thời Narayana Pandita ở Ấn Độ thế kỷ mười bốn, và nó đã được tìm lại nhiều lần [@knuth2011, Section 7.2.1.2]. B. R. Heap công bố phương pháp của ông năm 1963 [@heap1963], dành cho các chương trình cần mọi hoán vị với càng ít công việc càng tốt giữa hoán vị này và hoán vị kế tiếp.

Bảng các quả bóng và các hộp ở Mục 6 là của G.-C. Rota, trong các bài giảng của ông vào những năm 1960, và [@stanley2012, Section 1.9] làm cho nó được biết đến với tên gọi “twelvefold way” (mười hai cách đếm). Bảng này là một tấm bản đồ của nửa đầu tổ hợp liệt kê: mỗi ô dẫn tới một lý thuyết.

Công thức của @exr:sel-burnside được gọi là bổ đề Burnside, theo cuốn sách năm 1897 của W. Burnside [@burnside1897]. Burnside ghi công nó cho G. Frobenius, và A. Cauchy đã biết nó từ trước đó. Chứng minh của nó trong bài tập là một phép đếm bằng hai cách các cặp, như ở Chương 1. Bổ đề đếm các đối tượng sai khác một nhóm đối xứng bất kỳ, không chỉ các phép xoay, và lý thuyết đếm của Polya được xây dựng trên nó.

## Đi tiếp từ đây

Chương 3 so sánh hai nghĩa của $\binom{n}{k}$ và chứng minh các đẳng thức bằng phép đếm, nhiều đẳng thức trong số đó dùng các đường đi trên lưới của Mục 2. Chương 5 đếm các toàn ánh và điền một ô của mười hai cách đếm, còn Chương 8 điền các ô bằng số Stirling và phân hoạch. Chương 7 tìm lại phương pháp sao và vạch dưới dạng các hệ số của $1/(1 - x)^n$. P1 Xác suất dùng các phép đếm của chương này trong mọi bài toán về lá bài, xúc xắc hay ủy ban. D2 Tổ hợp mở rộng quy tắc chia của Mục 5 thành lý thuyết đếm của Polya dưới tác động của các phép đối xứng, và A2 nghiên cứu các hoán vị của một tập như một nhóm.

## Sách khác

[@lovasz2003, Chapters 1 and 3] trình bày cùng các phép đếm này với cùng nhịp độ, kèm các câu đố. [@levin2019, Chapter 1] có miễn phí trên mạng và có nhiều bài tập về sao và vạch và về đường đi trên lưới. [@graham1994, Chapter 5] trình bày hệ số nhị thức và hệ số đa thức với ký hiệu giai thừa giảm của chương này. [@stanley2012, Chapter 1] trình bày đầy đủ mười hai cách đếm. [@knuth2011, Section 7.2.1] là tài liệu tham khảo cho các chương trình liệt kê hoán vị và tổ hợp.
