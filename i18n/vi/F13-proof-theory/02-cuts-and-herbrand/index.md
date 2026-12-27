---
title: "Khử cắt cho logic bậc nhất và định lý Herbrand"
source: content/F13-proof-theory/02-cuts-and-herbrand/index.md
source_hash: "f84e53a3"
translator: agent
reviewed_by: ""
---

Một chứng minh có thể chỉ ra rằng có một đối tượng nào đó mà không nói đối tượng ấy là gì. Chứng minh trong @fig:focl-opening chỉ ra rằng có các số vô tỉ $a$ và $b$ với lũy thừa $a^b$ hữu tỉ. Nó nêu ra hai cặp số và không nói cặp nào là cặp đúng. Chương này chỉ ra rằng mỗi chứng minh của một mệnh đề như vậy, từ các tiên đề có dạng thích hợp, để lại một danh sách hữu hạn các ứng viên.

::: figure fig:focl-opening {fig=f13-focl-opening width=1.0}
Hai trường hợp của chứng minh. Trường hợp thứ nhất nêu ra cặp $(\sqrt 2, \sqrt 2)$ và trường hợp thứ hai nêu ra cặp $(\sqrt 2^{\sqrt 2}, \sqrt 2)$. Trong hàng của mỗi trường hợp, cặp được đóng khung là một cặp số vô tỉ có lũy thừa hữu tỉ. Trong trường hợp thứ nhất, lũy thừa của cặp thứ hai cũng hữu tỉ, nhưng số thứ nhất của cặp này là số hữu tỉ.
:::

Ta có được danh sách này bằng cách biến đổi chứng minh. Chứng minh trở thành một phép suy dẫn trong một phép tính dãy suy diễn, một chương trình bỏ các đường vòng khỏi phép suy dẫn đó, và khi ấy các ứng viên đứng trong các bước cho lượng từ tồn tại.

F7 đã khử các phép cắt khỏi các phép suy dẫn trong logic mệnh đề. Khi có lượng từ, có ba điểm mới. Một bước cho lượng từ phổ dụng có một điều kiện về biến của nó. Các thành phần của $\forall x \, A$ là các trường hợp riêng $A[t/x]$ của công thức này, và có vô hạn trường hợp riêng như vậy. Hơn nữa, chiều cao của phép suy dẫn có thể tăng lên một hàm mũ cho mỗi mức của các công thức cắt. Phần cuối của chương chỉ ra rằng không phương pháp nào tránh được sự tăng như thế.

## Mục tiêu

Sau chương này bạn có thể:

- viết một công thức ở dạng chuẩn phủ định, và suy dẫn các dãy suy diễn trong một phép tính một phía với sáu quy tắc;
- tính chiều cao và hạng cắt của một phép suy dẫn, và dùng phép nghịch đảo;
- khử một phép cắt bằng tay, và chặn chiều cao của kết quả;
- tìm danh sách hữu hạn các hạng thức mà định lý Herbrand hứa hẹn, bằng tay và bằng một chương trình;
- thay một lượng từ bằng một ký hiệu hàm mới, và nói việc này thay đổi điều gì và không thay đổi điều gì;
- đưa một phép suy dẫn về dạng trong đó mọi bước lượng từ đứng ở cuối;
- đọc một công thức nội suy từ một phép suy dẫn không có cắt;
- đưa ra một dãy các dãy suy diễn có phép suy dẫn ngắn với một phép cắt, sao cho không tháp lũy thừa nào có độ cao cố định chặn được các phép suy dẫn không có cắt của chúng.

## Kiến thức cần có

Từ F2 bạn cần suy diễn tự nhiên với lượng từ và đẳng thức (@def:fnd-derivable), điều kiện biến riêng (@def:fnd-eigenvariable), các công thức dạng tiền tố (@def:fol-prenex) và định lý đầy đủ (@thm:henk-completeness). Từ F7 bạn cần phép tính dãy suy diễn LJ (@def:cutel-lj) và ý tưởng khử cắt cho phép tính này (@thm:cutel-hauptsatz). Từ Chương 1 bạn chỉ cần khái niệm mở rộng bảo toàn (@def:hilp-conservative), dùng trong @sec:focl-skolem.
