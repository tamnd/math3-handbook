---
title: "Ghi chú"
source: content/N24-integral-equations/08-riemann-hilbert/notes.md
source_hash: "ee1c8b50"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bernhard Riemann đặt câu hỏi về các hàm biến đổi theo những phép thế tuyến tính cho trước khi ta đi một vòng quanh những điểm cho trước. Năm 1900, David Hilbert đưa một dạng của câu hỏi này vào danh sách các bài toán của ông, với số thứ tự 21 [@hilbert1902b]. Bài toán của chương này bắt nguồn từ câu hỏi đó. Theo [@eomriemannhilbert2026], chính Hilbert là người đầu tiên xét nó ở dạng có một hệ số trên một đường cong, vào năm 1905. Ông đưa nó về một phương trình tích phân. Năm 1908, Josip Plemelj là người đầu tiên dùng các tích phân Cauchy cho bài toán này, và ông cũng đi đến một phương trình tích phân. Trong cùng một tập của một tạp chí, ông công bố các công thức cho các giới hạn [@plemelj1908] và, vài trang sau đó, lời giải của ông cho bài toán Riemann [@plemelj1908a; @oconnor2003pl]. Năm 1913, George Birkhoff xét chung phương trình vi phân và phương trình sai phân [@birkhoff1913b].

Các tác giả này nghĩ đến các hệ gồm nhiều hàm. Câu trả lời đầy đủ cho một hàm, với số $\kappa$, thuộc về lý thuyết các phương trình tích phân kỳ dị. Năm 1920, Fritz Noether đưa ra chỉ số của một phương trình như vậy [@noether1920f; @eomsingular2026]. Các cuốn sách của Muskhelishvili [@muskhelishvili1977] và Gakhov [@gakhov1966] làm cho lý thuyết này được biết đến rộng rãi. Các tên gọi không thống nhất. Bài toán @eq:rhpr-problem được gọi là bài toán liên hợp tuyến tính, bài toán Riemann, bài toán Hilbert và bài toán Riemann-Hilbert [@eomriemannhilbert2026]. Một số tác giả dùng tên cuối cho bài toán của @sec:rhpr-hilbert.

Năm 1992, Athanassios Fokas, Alexander Its và Alexander Kitaev tìm ra bài toán cho các đa thức trực giao, trong một nghiên cứu về hấp dẫn lượng tử hai chiều [@fokas1992]. Năm 1993, Percy Deift và Xin Zhou công bố phương pháp của họ cho các bài toán có một tham số lớn [@deiftzhou1993]. Năm 1999, phương pháp này cho phân phối của độ dài dãy con tăng dài nhất [@baikdeiftjohansson1999].

## Đi tiếp từ đây

Chương 9 phân tích một hàm trên đường thẳng thực thành nhân tử theo cùng cách ấy, mỗi nửa mặt phẳng một nhân tử. Ở đó, chỉ số quyết định một phương trình trên nửa đường thẳng có nghiệm hay không.

Chương 11 tìm lại $\kappa$ một lần nữa, lần này là chỉ số của một toán tử Toeplitz, với dấu trừ mà @sec:rhpr-dominant đã giải thích. Chứng minh ở đó dùng các toán tử và không dùng tích phân Cauchy. Vì vậy chứng minh đó đúng cho cả một hệ số chỉ liên tục. Chương đó cũng dùng các ma trận, và ví dụ của @sec:rhpr-matrix cho thấy điều gì có thể xảy ra: chỉ số bằng 0, nhưng toán tử không khả nghịch.

Tập dự kiến Phương trình vi phân và sai phân trong miền phức trở lại với câu hỏi của Riemann. Tập dự kiến Phương trình Painlevé và bài toán Riemann-Hilbert dùng các ma trận trên các hệ đường cong, và công cụ chính của tập đó là phương pháp có bước cuối là @thm:rhpr-small-norm.

## Sách khác

Cuốn [@muskhelishvili1977] là tài liệu chuẩn cho dữ kiện liên tục Hölder. Cuốn này cũng xét nhiều đường cong, các cung có nhiều đầu mút, và các hệ. Cuốn [@gakhov1966] có bài toán Riemann và bài toán Hilbert là các đề tài chính. Cuốn [@kress2014] trình bày ngắn gọn về các đường cong kín, với mối liên hệ với các phương trình dạng $a\varphi + bS\varphi = f$ và cách giải số các phương trình này.

Trong Mathlib [@mathlib2026], `Differentiable.apply_eq_apply_of_bounded` là định lý Liouville, và định lý này cho tính duy nhất trong chương. Định lý về các điểm kỳ dị bỏ được là `Complex.differentiableOn_update_limUnder_of_bddAbove`, và `isUnit_one_sub_of_norm_lt_one` là chuỗi Neumann. Mathlib không có chỉ số của một hệ số trên một đường cong kín, không có nghiệm chính tắc và không có phân tích thành nhân tử nào cho hàm ma trận.
