---
title: "Topos trong Mathlib"
source: content/F10-topos-theory/12-topos-mathlib/index.md
source_hash: "ba7f0ac1"
translator: agent
reviewed_by: ""
---

Mathlib là thư viện toán học của trình chứng minh Lean. Thư viện này chứa các sàng, các tôpô và các bó của Chương 2 và 3, phép bó hóa cùng phép liên hợp của nó, và bộ phân loại của các bó. Chương này đọc các tệp đó. Với mỗi định nghĩa của thư viện, chương này tìm định nghĩa của tập sách này mà thư viện mã hóa. Chương này cũng chỉ ra chỗ mà các kích thước của Chương 3 trở thành các cấp vũ trụ. Sau đó chương này liệt kê những gì phép tìm kiếm của chúng tôi không tìm thấy. Vào cuối năm 2026, phép tìm kiếm không tìm thấy định lý Giraud, không tìm thấy cấu xạ hình học và không tìm thấy topos phân loại. Mọi sự kiện trong chương này là về Mathlib tại commit `fc4f59e5`, ngày 16 tháng 11 năm 2026, với Lean 4.36.0. Máy thử nghiệm của chúng tôi đã biên dịch mỗi đoạn mã thử Lean của chương với commit đó. @fig:tmlb-opening so sánh một sàng trên giấy với chính sàng đó trong Lean.

::: figure fig:tmlb-opening {fig=f10-tmlb-opening width=0.92}
Một sàng trên giấy và trong Lean. Bên trái: các mũi tên $g \colon e \to d$, $f \colon d \to c$ và $h \colon b \to c$. Sàng $S$ trên $c$ sinh bởi $f$ chứa $f$ và hợp thành $fg$, nhưng không chứa $h$. Bên phải: cấu trúc `Sieve` của Mathlib. Trường `downward_closed` của nó nói rằng từ $f \in S$ suy ra $fg \in S$, và nó viết hợp thành $fg$ của sách này là `g ≫ f`.
:::

Mục 12.1 cố định các quy ước và các tệp, và đọc các sàng. Mục 12.2 đọc các tôpô và các bó, và các bó nhận giá trị trong một phạm trù. Mục 12.3 đọc phép bó hóa và chỉ ra vai trò của kích thước. Mục 12.4 đọc bộ phân loại vật con. Mục 12.5 đọc các điểm của một site. Mục 12.6 đọc các hàm tử giữa các site, và đề xuất một cấu trúc cho các cấu xạ hình học. Mục 12.7 so sánh các định lý chính của tập sách với thư viện. Mục 12.8 xem xét các kết quả gần đây.

## Mục tiêu

Sau chương này bạn có thể:

- đối chiếu các sàng, các tôpô và các bó của Mathlib với các định nghĩa của tập sách này;
- phát biểu điều kiện bó cho giá trị trong một phạm trù, và nhận biết khi nào điều kiện cho các nhóm chính là điều kiện cho các tập hợp;
- đoán trước, từ các cấp vũ trụ của một site, những thể hiện nào Lean tìm thấy, và sửa một thể hiện bị thiếu;
- dùng bộ phân loại vật con và các điểm của một site trong Lean;
- tìm một định lý của tập sách này trong Mathlib, hoặc báo cáo một phép tìm kiếm không tìm thấy nó, kèm theo commit và ngày.

## Kiến thức cần có

Từ F6 bạn cần ký hiệu của Mathlib cho phạm trù, vũ trụ và giới hạn (@sec:ctml-categories, @sec:ctml-limits), bổ đề Yoneda (@thm:yon-unique) và các đối giới hạn lọc (@thm:lim-filtered-commute). Từ Chương 1 và 2 bạn cần các sàng, các tôpô và các bó (@def:pshf-sieve, @def:gtop-topology, @def:gtop-matching, @def:gtop-sheaf). Từ Chương 3 bạn cần phép bó hóa, bộ phân loại của các bó và bổ đề so sánh (@thm:shfs-sheafification, @thm:shfs-classifier, @thm:shfs-comparison). Từ Chương 5 bạn cần định nghĩa của một topos (@def:etop-topos). Từ Chương 7 bạn cần các hàm tử phẳng và các điểm (@def:gmor-flat, @thm:gmor-filtering, @thm:gmor-continuous, @def:gmor-point). Bạn có thể đọc các đoạn mã mà không cần máy tính. Để chạy chúng, bạn cần Lean và Mathlib tại commit nói trên.
