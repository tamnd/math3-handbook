---
title: "Ghi chú"
source: content/D9-boolean-functions/03-degree-and-sensitivity/notes.md
source_hash: "3a07ba88"
translator: agent
reviewed_by: ""
---

## Lịch sử

S. Cook, C. Dwork và R. Reischuk đưa ra độ nhạy, dưới tên độ phức tạp tới hạn, và N. Nisan đưa ra độ nhạy theo khối năm 1989 [@nisan1991]; chúng tôi dựa theo phần trình bày trong [@buhrmandewolf2002]. N. Nisan và M. Szegedy chứng minh các cận của @thm:dsen-nisan-szegedy và @thm:dsen-degree-bs trong một bài báo xuất bản năm 1994 [@nisanszegedy1994]. Họ hỏi liệu $\mathrm{bs}(f)$ có không quá một lũy thừa của $s(f)$ hay không. F. Chung, Z. Füredi, R. Graham và P. Seymour nghiên cứu các đồ thị con cảm sinh lớn của hình lập phương năm 1988 [@chungetal1988]. C. Gotsman và N. Linial nối hai câu hỏi với nhau năm 1992 [@gotsmanlinial1992]. P. Hatami, R. Kulkarni và D. Pankratov tổng quan nhiều dạng tương đương của câu hỏi năm 2011 [@hatamikulkarnipankratov2011]. Trước năm 2019, các cận đã biết đều là hàm mũ, ví dụ $\mathrm{bs}(f) = O(e^{s(f)} \sqrt{s(f)})$ của C. Kenyon và S. Kutin, theo lời Huang. H. Huang trả lời câu hỏi năm 2019, sau gần ba mươi năm [@huang2019]. Bất đẳng thức của @thm:dsen-markov là của A. Markov; em trai ông là V. Markov xét các đạo hàm cấp cao hơn. Buhrman và de Wolf chứng minh bước của @thm:dsen-degree-bs bằng một định lý của H. Ehlich và K. Zeller và của T. Rivlin và E. Cheney về các đa thức bị chặn tại các số nguyên [@buhrmandewolf2002].

## Đi tiếp từ đây

Chương 4 thêm nhiễu vào các đầu vào và hỏi $f$ ổn định đến mức nào. Chương 5 bàn về việc học các hàm có trọng lượng Fourier nằm ở bậc thấp. Chương 7 chỉ ra rằng một hàm có tổng độ ảnh hưởng nhỏ thì gần với một junta, tức là một hàm chỉ phụ thuộc vào ít tọa độ. Các số đo của chương này cũng có các dạng lượng tử và ngẫu nhiên, và [@buhrmandewolf2002] so sánh chúng với bậc.

## Sách khác

[@odonnell2014] chứng minh tính rời rạc của các hệ số trong Bài tập 1.11 và cận $d 2^{d-1}$ trong Định lý 3.4, và phần ghi chú của Chương 3 trong sách đó bàn về bậc và độ sâu. Bài tổng quan [@buhrmandewolf2002] bao quát mọi số đo của chương này và các dạng lượng tử của chúng, với các ví dụ của bảng trong @sec:dsen-equivalence. Trong Mathlib, tệp Archive/Sensitivity.lean của Archive chứng minh định lý Huang dưới tên huang_degree_theorem. Thư viện có Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one cho cận Chebyshev tại các điểm $x \ge 1$, và Matrix.IsHermitian.eigenvalues cùng với Matrix.IsHermitian.trace_eq_sum_eigenvalues cho phổ của một ma trận đối xứng [@mathlib2026].
