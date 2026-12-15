---
title: Ghi chú
source: content/N2-multivariable-calculus/09-lagrange/notes.md
source_hash: "2680e093"
translator: agent
reviewed_by: ""
---

## Lịch sử

Joseph-Louis Lagrange đưa ra các nhân tử trong cuốn Méchanique analitique năm 1788, một cuốn sách về cơ học không có lấy một hình vẽ [@lagrange1788]. Một hệ vật có ràng buộc, chẳng hạn các thanh có độ dài cố định hay một hạt cườm trên một sợi dây, ở trạng thái cân bằng khi các lực không sinh công trong mỗi chuyển động mà các ràng buộc cho phép. Lagrange viết mỗi ràng buộc thành một phương trình $g = 0$, cộng mỗi $g$ nhân với một thừa số chưa biết vào công của các lực, rồi coi mọi tọa độ là tự do. Các thừa số chưa biết hóa ra chính là các lực mà các ràng buộc tác dụng, cùng cách hiểu với tốc độ trong @prop:lag-multiplier-rate. Về sau ông dùng cùng phương pháp đó cho giá trị lớn nhất và nhỏ nhất của hàm số.

Phương pháp này đã được dùng hơn một thế kỷ trước khi các điều kiện của nó được làm chính xác. Chứng minh trong @sec:lag-theorem cần định lý hàm ẩn, định lý chỉ được phát biểu và chứng minh chặt chẽ vào thế kỷ mười chín. Các ràng buộc bất đẳng thức xuất hiện cùng các bài toán quy hoạch của thế kỷ hai mươi. William Karush phát biểu các điều kiện của @rem:lag-kkt trong luận văn thạc sĩ của ông tại Chicago năm 1939 [@karush1939]. Fritz John chứng minh dạng yếu của @exr:lag-degenerate, với một thừa số cả trên $\nabla f$, năm 1948, và Harold Kuhn và Albert Tucker công bố các điều kiện năm 1951 [@kuhn1951]. Trong nhiều năm, các điều kiện chỉ mang tên Kuhn và Tucker, cho đến khi luận văn của Karush được biết đến.

## Đi tiếp từ đây

Chương 10 bắt đầu lý thuyết tích phân nhiều biến, và Chương 11 cần định thức Jacobi, thuộc cùng vòng ý tưởng với chương này. Các tập về hình học mô tả tập $\{\mathbf{g} = \mathbf{c}\}$ với các gradient độc lập như một đa tạp, và điều kiện của @thm:lagrange-several-constraints nói rằng $df$ triệt tiêu trên không gian tiếp xúc của nó. Phép tính biến phân dùng các nhân tử là hàm, không phải số, cho các bài toán như tìm đường cong có độ dài cho trước bao diện tích lớn nhất. Tập C4 Tối ưu hóa chứng minh các điều kiện Karush, Kuhn và Tucker, nghiên cứu đối ngẫu, trong đó các nhân tử trở thành ẩn của một bài toán thứ hai, và biến các phương trình của chương này thành thuật toán.

## Sách khác

[@spivak1965, Chapter 5] chứng minh định lý với nhiều ràng buộc như một bài tập về đa tạp. [@lebl2023, Chapter 8] chứng minh định lý hàm ẩn mà chứng minh của chúng ta dựa vào. Mathlib phát biểu định lý ở dạng của @exr:lag-degenerate: tại một cực trị địa phương trên một tập mức, một tổ hợp khác không của các đạo hàm của $f$ và của các ràng buộc bằng không, dưới tên `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt` [@mathlib2026].
