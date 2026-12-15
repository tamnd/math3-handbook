---
title: Ghi chú
source: content/N3-real-analysis/02-open-closed/notes.md
source_hash: "5fcf6d91"
translator: agent
reviewed_by: ""
---

## Lịch sử

Điểm giới hạn có trước tập mở. Năm 1872, Georg Cantor nghiên cứu các điểm tại đó một chuỗi lượng giác có thể không hội tụ mà vẫn không mất tính duy nhất của nó [@cantor1872]. Để làm việc này, ông gọi một điểm là điểm giới hạn của một tập số khi mỗi khoảng quanh nó chứa vô hạn điểm của tập, như trong @prop:mtop-limit-point-sequence. Ông cũng lập tập dẫn xuất $A'$ gồm các điểm giới hạn, và các tập dẫn xuất $A''$, $A'''$, v.v., như trong @exr:mtop-derived-sets. Định lý về tính duy nhất của ông cho phép các tập ngoại lệ có một tập dẫn xuất nào đó là rỗng.

Cantor quay lại các tập này trong một loạt bài báo về các tập điểm. Trong phần năm 1883, ông đặt tên cho các tập hoàn hảo, tức là các tập bằng tập dẫn xuất của chúng [@cantor1883]. Ông cũng phát biểu rằng một tập dẫn xuất tách thành một tập hoàn hảo và một tập đếm được. Ivar Bendixson, trong một bức thư được in cùng năm, chứng minh rằng mỗi tập đóng không đếm được là một tập hoàn hảo cùng với một tập đếm được [@bendixson1883]. Đây là định lý của @exr:mtop-cantor-bendixson. Năm 1884, Cantor định nghĩa một tập đóng là một tập chứa mọi điểm giới hạn của nó [@cantor1884b], và chứng minh rằng một tập hoàn hảo khác rỗng có nhiều điểm như đường thẳng [@cantor1884], đó là @exr:mtop-perfect-uncountable.

Tập mở ra đời muộn hơn. Henri Lebesgue dùng chúng trong luận án năm 1902 của ông [@lebesgue1902], cho độ đo của các tập trên đường thẳng và trong không gian. Maurice Fréchet, trong luận án năm 1906 về các không gian trừu tượng có khoảng cách, định nghĩa điểm giới hạn và tập đóng ở đó [@frechet1906]. Ông cũng gọi một không gian là khả li khi nó có một tập đếm được mà các điểm giới hạn của nó lấp đầy không gian, gần với @def:mtop-separable. Năm 1914, Felix Hausdorff xây dựng các không gian của ông từ các lân cận [@hausdorff1914]. Ông định nghĩa các tập mở trong các không gian này, và chứng minh rằng một hợp các tập mở và một giao hữu hạn các tập mở là mở, như trong @thm:mtop-open-set-algebra. Các tác giả về sau lấy các quy tắc này làm các tiên đề của một tô pô. Gregory Moore lần theo con đường mà các tập mở trở thành nền tảng của tô pô [@moore2008].

## Đi tiếp từ đây

Chương 3 hỏi khi nào một dãy có các số hạng tiến sát nhau có giới hạn, và dựng bổ sung đầy đủ của một không gian mêtric. Chương 4 nghiên cứu các tập trong đó mỗi dãy có một dãy con hội tụ, và chỉ ra rằng các tập đóng và bị chặn của $\ell^\infty$ và $C[0, 1]$ có thể không có tính chất này. Chương 5 định nghĩa các ánh xạ liên tục bằng tập mở và bằng dãy, và Chương 6 dùng các tập vừa mở vừa đóng trong một không gian con để định nghĩa tính liên thông. Các tập trù mật quay lại trong Chương 9, nơi định lý Baire nói rằng một không gian mêtric đầy đủ không phải là một hợp đếm được các tập đóng có phần trong rỗng. Chương 13 đo các tập mở của đường thẳng như các hợp đếm được các khoảng, như trong @exr:mtop-open-sets-of-r. G1 lấy các quy tắc của @thm:mtop-open-set-algebra làm các tiên đề của một tô pô. Các không gian mêtric đầy đủ khả li, tức là các không gian Ba Lan, là bối cảnh của lý thuyết tập hợp mô tả [@kechris1995].

## Sách khác

[@rudin1976, Chapter 2] định nghĩa điểm giới hạn, tập đóng và tập trù mật trong vài trang, với tập dẫn xuất là công cụ chính. [@pugh2015, Chapter 2] có nhiều hình vẽ về tập mở và tập đóng, và chứng minh các kết quả của chương này bằng dãy. [@tao2016b, Chapter 1] chứng minh cẩn thận từng bước và trình bày đầy đủ về các tập mở tương đối. [@searcoid2006] dành trọn các chương cho tập mở, bao đóng và không gian khả li. [@kechris1995, Chapter 1] chứng minh định lý Cantor-Bendixson và nghiên cứu các không gian Ba Lan. Mathlib phát biểu các kết quả này cho một kiểu với lớp `MetricSpace`, với `IsOpen`, `IsClosed`, `closure`, `interior`, `frontier`, `Dense` và `TopologicalSpace.SeparableSpace` [@mathlib2026].
