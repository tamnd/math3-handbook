---
title: "Đối ngẫu Priestley dẫn tới đâu"
source: content/A14-lattices-universal-algebra/04-priestley-duality/09-prd-next.md
source_hash: "a4d36c3c"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả và các mối liên hệ mà không chứng minh.

Các ánh xạ $L \mapsto X(L)$ và $h \mapsto h^*$ biến các dàn thành các không gian Priestley và đảo ngược phép hợp thành. Các ánh xạ $X \mapsto \operatorname{ClopUp} X$ và $f \mapsto f^{-1}$ đi theo chiều ngược lại. Theo @thm:prd-recover và @thm:prd-maps, mỗi vòng đi và về đều cho lại một đối tượng đẳng cấu với đối tượng ban đầu. Trong ngôn ngữ của F6, đối ngẫu Priestley là một tương đương đối ngẫu giữa hai phạm trù này.

Mathlib có lớp `PriestleySpace` ở commit fc4f59e577f. Lớp này chỉ giả thiết một tiền thứ tự, chứa tính chất tách của @def:prd-priestley-space và để tính compact cho một lớp riêng. Bổ đề `exists_isClopen_upper_of_not_le` cho tập trên vừa mở vừa đóng. Mathlib cũng có `SpectralSpace`, một instance làm cho `PrimeSpectrum R` là không gian phổ, lớp `HeytingAlgebra`, và cấu trúc `Order.PFilter` của các lọc. Các phạm trù `BddDistLat` và `HeytAlg` của nó chứa các dàn phân phối bị chặn và các đại số Heyting. Cấu trúc `ContinuousOrderHom` chứa các ánh xạ của @thm:prd-maps, và `EsakiaHom` chứa các ánh xạ của @thm:prd-esakia (2). Cuốn sách này không tìm thấy dạng nào của @thm:prd-recover hay @thm:prd-maps trong Mathlib vào ngày 2026-12-29 [@mathlib2026].

Gehrke và van Gool xây dựng lý thuyết đối ngẫu cho các dàn phân phối có thêm các phép toán. Họ áp dụng lý thuyết đó cho các logic tình thái và logic trực giác, cho lý thuyết miền và cho lý thuyết ôtômat [@gehrkevangool2024, Introduction].

::: check chk:prd-next

1. Lớp `PriestleySpace` bỏ đi giả thiết nào của @def:prd-priestley-space?
2. Kết quả nào của chương này cho thấy $X \mapsto \operatorname{ClopUp} X$ không làm mất thông tin nào về một không gian Priestley?
:::
