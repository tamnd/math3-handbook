---
title: "Ghi chú"
source: content/C6-signal-processing/01-lti-systems/notes.md
source_hash: "1a77bdcd"
translator: agent
reviewed_by: ""
---

## Lịch sử

N. Wiener viết cuốn sách của ông về ngoại suy, nội suy và làm trơn các chuỗi thời gian dừng trong Thế chiến thứ hai. Cuốn sách được lưu hành năm 1942 dưới dạng một bản ghi nhớ mật và được in ra năm 1949 [@wiener1949]. Bộ lọc tốt nhất để loại bỏ nhiễu mang tên ông, và Chương 4 dẫn ra nó.

Bộ lọc phối hợp cũng ra đời từ công việc về radar trong những năm ấy. Bài hướng dẫn năm 1960 của G. Turin [@turin1960] định nghĩa bộ lọc này, chỉ ra nó xuất hiện ở đâu, và dẫn một báo cáo năm 1943 của D. O. North về tỉ số giữa tín hiệu và nhiễu trong radar.

R. H. Barker mô tả các mã của ông tại một hội nghị chuyên đề về lý thuyết truyền thông ở London năm 1952, và bài báo ra mắt năm 1953 [@barker1953]. Năm 1961, R. Turyn và J. Storer chứng minh rằng một mã Barker có độ dài lẻ có nhiều nhất 13 dấu [@turyn1961]. Người ta chỉ biết các mã có độ dài 2, 3, 4, 5, 7, 11 và 13, không kể độ dài 1. Năm 2014, P. Borwein và M. Mossinghoff [@borwein2014] chứng tỏ rằng một mã dài hơn sẽ cần hơn $3.9 \cdot 10^{33}$ dấu. Người ta phỏng đoán rằng không có mã nào dài hơn. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố một chứng minh [@openai2026w]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

## Đi tiếp từ đây

Chương 2 hỏi điều gì bị mất giữa các mẫu. Chương 3 tính biến đổi của một bản ghi hữu hạn. Chương 4 thiết kế các bộ lọc có đáp ứng tần số cho trước, với phần vọt lố của @fig:ltis-hilbert là trở ngại đầu tiên, và nghiên cứu nhiễu không trắng. Chương 5 thay $e^{i\omega}$ bằng một số phức $z$ và đọc tính ổn định từ các cực điểm của một bộ lọc. Các Chương 6 và 7 thay các âm bằng những bó sóng ngắn và bằng sóng con, vốn còn biết một sự việc xảy ra khi nào.

@thm:ltis-multiplier có các phiên bản cho $\ell^p$ với các $p$ khác. Ở đó, với $1 < p < \infty$ và $p \ne 2$, người ta chưa biết điều kiện đơn giản nào trên $m$.

## Sách khác

A. V. Oppenheim và R. W. Schafer [@oppenheimschafer2010, Chapters 2 and 5] trình bày nội dung của chương này với nhiều bài tập từ kỹ thuật. S. Mallat [@mallat2009, Chapters 2 and 3] bắt đầu từ giải tích Fourier và cho các chứng minh gần với các chứng minh ở đây.

Mathlib [@mathlib2026] có các phần của chương này thuộc về giải tích. Các không gian $\ell^p$ là `lp`, và xung đơn vị là `lp.single`, với giá trị tại chính chỉ số của nó trong `lp.single_apply_self`. Tổng của đáp ứng hình học là `hasSum_geometric_of_norm_lt_one`, và `summable_geometric_iff_norm_lt_one` nói khi nào nó tồn tại. Bất đẳng thức Cauchy-Schwarz là `norm_inner_le_norm`.
