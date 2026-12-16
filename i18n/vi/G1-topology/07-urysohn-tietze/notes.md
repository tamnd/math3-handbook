---
title: Ghi chú
source: content/G1-topology/07-urysohn-tietze/notes.md
source_hash: "cfd865e5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Pavel Urysohn chứng minh bổ đề của ông trong một chuyên khảo dài về lực lượng của các tập liên thông [@urysohn1925]. Ông chết đuối vào tháng 8 năm 1924, ở tuổi 26, khi đang bơi ngoài khơi bờ biển Bretagne, và chuyên khảo được công bố năm 1925, sau khi ông mất. Ông dùng bổ đề để chứng minh rằng một không gian chuẩn tắc liên thông có hai điểm thì có ít nhất $\mathfrak{c}$ điểm, như trong @exr:ury-urysohn-paper. Ông cũng đưa ra một không gian Hausdorff liên thông đếm được để chứng tỏ rằng tính chất Hausdorff không thể thay cho tính chuẩn tắc. Bổ đề này cũng là nền tảng cho định lý mêtric hóa của ông ở Chương 10.

Heinrich Tietze chứng minh định lý mở rộng cho các tập đóng của không gian mêtric năm 1915 [@tietze1915]. Brouwer và Lebesgue đã chứng minh các trường hợp riêng trong không gian Euclid. Bổ đề Urysohn làm cho chứng minh đúng trong không gian chuẩn tắc, và @exr:ury-tietze-normal chứng tỏ rằng định lý cần tính chuẩn tắc. Andrey Tychonoff đặt tên cho các không gian chính quy hoàn toàn năm 1930 và nhúng chúng vào các tích của các khoảng [@tychonoff1930], đó là nội dung của @thm:ury-cube-embedding. Năm 1946 Edwin Hewitt trả lời một câu hỏi của Urysohn bằng một không gian chính quy trên đó mỗi hàm thực liên tục đều là hằng [@hewitt1946], và như vậy chứng tỏ rằng không gian chính quy không nhất thiết chính quy hoàn toàn.

## Đi tiếp từ đây

Chương 9 chứng minh rằng khối lập phương $[0, 1]^J$ compact, nên các không gian chính quy hoàn toàn là các không gian con của các không gian Hausdorff compact, và chương đó dựng compact hóa Stone-Čech từ ánh xạ $e$ của @thm:ury-cube-embedding. Chương 10 nhúng một không gian chính quy đếm được thứ hai vào khối lập phương Hilbert và như vậy chứng minh định lý mêtric hóa Urysohn, và nó mở rộng phân hoạch đơn vị cho các phủ vô hạn trên các không gian paracompact. Trong G4, phân hoạch đơn vị dán các đối tượng địa phương trên đa tạp, như mêtric và tích phân, và phép nhúng của @thm:ury-manifold-embedding trở thành định lý nhúng Whitney. Trong N6, bổ đề Urysohn trên một không gian Hausdorff compact địa phương cho các hàm mà định lý biểu diễn Riesz cần để dựng một độ đo từ một phiếm hàm tuyến tính dương.

## Sách khác

[@munkres2000, Chapter 4] trình bày bổ đề Urysohn, định lý Tietze, phân hoạch đơn vị và phép nhúng các đa tạp compact, và Chương 5 trình bày không gian chính quy hoàn toàn. [@engelking1989, Chapters 1 and 2] trình bày bổ đề, định lý và không gian Tychonoff cùng phép nhúng của chúng vào các khối lập phương. [@steen1978] có không gian Hewitt và nhiều không gian chính quy khác không chính quy hoàn toàn. Trong Mathlib bổ đề Urysohn là `exists_continuous_zero_one_of_isClosed`, định lý Tietze là `ContinuousMap.exists_restrict_eq` với lớp `TietzeExtension`, và không gian chính quy hoàn toàn là `CompletelyRegularSpace` và, cùng với $T_1$, là `T35Space` [@mathlib2026]. Giá của một hàm là `tsupport`, các phân hoạch đơn vị hữu hạn và hữu hạn địa phương là `PartitionOfUnity`, và sự tồn tại của chúng cho một phủ của một tập đóng của một không gian paracompact chuẩn tắc là `PartitionOfUnity.exists_isSubordinate`. Mathlib xây dựng đa tạp trên `ChartedSpace`, và dạng trơn của @thm:ury-manifold-embedding trong Mathlib là `exists_embedding_euclidean_of_compact`.
