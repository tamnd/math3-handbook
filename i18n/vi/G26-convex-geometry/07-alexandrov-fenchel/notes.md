---
title: "Ghi chú"
source: content/G26-convex-geometry/07-alexandrov-fenchel/notes.md
source_hash: "e3aaf102"
translator: agent
reviewed_by: ""
---

## Lịch sử

Minkowski chứng minh bất đẳng thức cho $n = 3$ năm 1903, và Alexandrov chứng minh nó trong trường hợp tổng quát năm 1937. Fenchel thông báo có một chứng minh, nhưng chứng minh đó không bao giờ được xuất bản [@shenfeldvanhandel2023, Section 1]. Alexandrov đưa ra hai chứng minh, một chứng minh dùng đa diện lồi và một chứng minh dùng các vật thể trơn [@shenfeldvanhandel2019, Section 5]. Chứng minh bằng đa diện lồi của @sec:alfe-proof theo phác thảo của Shenfeld và van Handel. Họ thay một phần dài trong lập luận của Alexandrov bằng bất đẳng thức $\lambda^2 \ge \lambda$ và Bổ đề Perron [@shenfeldvanhandel2019, Sections 1 and 5]. Bài báo của họ chứng minh @thm:alfe-mixed-discriminants theo cùng cách đó [@shenfeldvanhandel2019, Section 4].

Stanley tìm ra mối liên hệ với các mở rộng tuyến tính năm 1981 [@stanley1981]. Cùng năm đó, Egorychev dùng bất đẳng thức cho vĩnh thức để chứng minh giả thuyết của van der Waerden, mà Falikman đã chứng minh trước đó [@chanpak2024, Section 10.6]. Năm 2023, Shenfeld và van Handel mô tả các trường hợp dấu bằng xảy ra cho đa diện lồi và cho nhiều vật thể khác [@shenfeldvanhandel2023]. Chan và Pak chỉ ra rằng có lẽ không tồn tại một phép thử ngắn cho dấu bằng [@chanpak2024].

## Đi tiếp từ đây

Mathlib có `Matrix.permanent`, `Matrix.PosDef`, các dạng toàn phương và kiểu `LinearExtension` của một thứ tự bộ phận, nhưng không có thể tích hỗn hợp, không có biệt thức hỗn hợp và không có định lý Perron-Frobenius. Vậy mối liên hệ với Lean của chương này chỉ có @exr:alfe-lean-reversed.

Tập về matroid nghiên cứu tính lõm loga của số các tập độc lập, một kết quả cũng bắt nguồn từ bài báo của Stanley. Tập về lý thuyết Hodge tổ hợp nghiên cứu các đa thức Lorentz, một khung chung cho chương này và các kết quả đó. Định lý chỉ số Hodge cho các mặt đại số là một họ hàng của @lem:alfe-hyperbolic: ở đó dạng giao trên các đường cong có một hướng dương. Brauner và Ortega-Moreno mở rộng bất đẳng thức cho trường hợp một vật thể được thay bằng một hàm có ma trận Hesse thỏa mãn một điều kiện cân bằng [@brauner2026]. Bài báo của họ là một bản tiền ấn phẩm, và nó chưa được phản biện khi chúng tôi đọc nó.

## Sách khác

Bài giảng mở của Hug và Weil [@hugweil2011] nghiên cứu thể tích hỗn hợp, nhưng không nghiên cứu bất đẳng thức này. Các phần tổng quan của [@shenfeldvanhandel2023, Sections 1 and 2] và [@chanpak2024, Sections 3 and 10] là tài liệu truy cập mở, và chúng đưa ra nhiều ứng dụng và tài liệu tham khảo hơn nữa.
