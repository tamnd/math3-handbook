---
title: "Tương đẳng dẫn đến đâu"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/09-alc-next.md
source_hash: "de50cbbf"
translator: agent
reviewed_by: ""
---

Mục này nêu các kết quả và các liên hệ mà không chứng minh.

Chương 7 hỏi một tập các đồng nhất thức định nghĩa những lớp đại số nào. Chương đó xây dựng các đại số tự do và chứng minh định lý của Birkhoff về các lớp đóng với ảnh đồng cấu, đại số con và tích. Tích trực tiếp con và @thm:alc-birkhoff-subdirect là một số công cụ của chương đó.

Hobby và McKenzie đã phát triển lý thuyết tương đẳng thuần (tame congruence theory), một lý thuyết cấu trúc của các đại số hữu hạn [@kiss1997, Section 2]. Lý thuyết này chia cấu trúc địa phương của một đại số đơn hữu hạn thành năm kiểu [@kiss1997, p. 3]. Lý thuyết hoán tử định nghĩa một hoán tử của hai tương đẳng, theo mẫu của hoán tử của hai nhóm con chuẩn tắc. Smith xây dựng lý thuyết này cho các đa tạp mà trong mỗi đại số của chúng các tương đẳng giao hoán với nhau, vào năm 1976. Hagemann và Herrmann mở rộng nó cho các đa tạp có dàn tương đẳng môđula vào năm 1979. Freese và McKenzie cho một định nghĩa khác vào năm 1987 [@burrissankappanavar1981, Recent Developments and Open Problems, Section 1, p. 249].

Kearnes và Kiss nghiên cứu những đồng nhất thức dàn nào đúng trong mọi dàn tương đẳng của một đa tạp. Họ chứng minh kết quả sau. Một đa tạp thỏa mãn một đồng nhất thức tương đẳng không tầm thường khi và chỉ khi nó thỏa mãn một điều kiện Mal'cev lũy đẳng không đúng trong đa tạp các nửa dàn [@kearneskiss2013, Abstract].

Bài toán biểu diễn dàn hữu hạn của @rem:alc-flrp vẫn còn mở trong các tài liệu đã được phản biện, theo những gì sách này tìm thấy ngày 29 tháng 12 năm 2026. DeMeo trình bày tổng quan về việc quy bài toán về các nhóm hữu hạn [@demeo2012, Section 1.3, pp. 8-9]. A15 trình bày các nhóm hữu hạn, và D13 cũng ghi lại tình trạng của bài toán.

Tại commit fc4f59e577f, Mathlib có `Con` cho một kiểu có phép nhân, cùng với `Con.ker`, `Con.quotientKerEquivRange` và `Con.correspondence`. Với một cấu trúc tổng quát, Mathlib có lớp setoid `FirstOrder.Language.Prestructure` và thương `FirstOrder.Language.quotientStructure`. Ngày 29 tháng 12 năm 2026, sách này không tìm thấy dàn tương đẳng nào hay định lý đẳng cấu nào cho một cấu trúc tổng quát trong Mathlib [@mathlib2026].

::: check chk:alc-next

1. Đối tượng nào của Mathlib cho thương của một cấu trúc tổng quát theo một tương đẳng?
2. @thm:alc-palfy-pudlak cho phép ta nghiên cứu cái gì thay cho các đại số hữu hạn?
:::
