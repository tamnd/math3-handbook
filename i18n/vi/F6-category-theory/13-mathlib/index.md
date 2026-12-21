---
title: Lý thuyết phạm trù trong Mathlib
source: content/F6-category-theory/13-mathlib/index.md
source_hash: "8002aafc"
translator: agent
reviewed_by: ""
---

Mathlib, thư viện toán học của trợ lý chứng minh Lean, có một thư viện lớn về lý thuyết phạm trù. Nó định nghĩa phạm trù, hàm tử, phép biến đổi tự nhiên, giới hạn, phép liên hợp, đơn tử, phạm trù abel, phạm trù monoidal, mở rộng Kan và bó. Mỗi chương của sách này có các định nghĩa của nó ở đó, và @fig:ctml-map cho thấy chúng nằm ở đâu. Các định nghĩa này khớp với định nghĩa của sách về thực chất, nhưng khác về hình thức. Lean viết các hợp thành theo thứ tự của các mũi tên, nó theo dõi các cấp vũ trụ, và nó gói một nhóm cùng các phép toán của nhóm thành một vật của một phạm trù.

::: figure fig:ctml-map {fig=f6-ctml-map width=0.95}
Mỗi chương của sách đặt cạnh các tệp và thư mục của Mathlib chứa các định nghĩa chính của chương đó. Các đường dẫn là tương đối so với thư mục Mathlib/CategoryTheory, trừ Chương 12, vì các bó trên một không gian của chương này nằm trong Mathlib/Topology/Sheaves. Một đường dẫn kết thúc bằng dấu gạch chéo là một thư mục. Chương 5 và các chương 8 đến 12 mỗi chương chiếm một hoặc hai thư mục, còn mỗi chương khác nằm gọn trong một hoặc hai tệp.
:::

Chương này đọc thư viện đó. Nó cho thấy Mathlib phát biểu các định nghĩa của Chương 1 đến 12 như thế nào và chứng minh các tiên đề bằng tự động hóa ra sao. Nó cũng chỉ cách tìm một tên trong thư viện. Mục cuối dựng một dự án nhỏ: phạm trù của một tập sắp thứ tự bộ phận hữu hạn, một ánh xạ đơn điệu như một hàm tử, và một liên thông Galois như một phép liên hợp.

Mọi tên Mathlib trong chương đã được đối chiếu với phiên bản Mathlib mà sách cố định, Mathlib v4.36.0 tại commit `fc4f59e5` [@mathlib2026]. Tên trong Mathlib thay đổi từ phiên bản này sang phiên bản khác, nên một phiên bản sau có thể đổi tên một vài tên trong số đó.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc lớp `Category` và các cấp vũ trụ của nó, cùng các ký hiệu `⟶`, `≫` và `𝟙`;
- dùng trong Lean các phạm trù của một vũ trụ kiểu, của một tiền thứ tự, của một vị nhóm và phạm trù đối;
- làm việc với các phạm trù đóng gói như `GrpCat`, `RingCat` và `TopCat`, cùng các cấu xạ của chúng;
- định nghĩa hàm tử và phép biến đổi tự nhiên, và để tự động hóa chứng minh các tiên đề của chúng;
- phân biệt dữ liệu `IsLimit` với mệnh đề `HasLimit`, và dùng `limit.lift` và `limit.hom_ext`;
- phát biểu trong Lean các phép liên hợp, phép liên hợp nhóm tự do và bổ đề Yoneda;
- tìm một tên trong thư viện bằng `#check` và `exact?`;
- biến một liên thông Galois giữa các tập sắp thứ tự bộ phận hữu hạn thành một phép liên hợp và kiểm tra các đẳng thức tam giác của nó.

## Kiến thức cần có

Chương này dùng [[universe-level|các cấp vũ trụ]] và kiểu `Type u` của F3 (@def:stl-universe-level), cùng cách đọc Lean từ F1. Nó dùng [[category|các phạm trù]] và [[opposite-category|các phạm trù đối]] (@def:cat-category, @def:cat-opposite), cùng [[functor|các hàm tử]] và [[natural-transformation|các phép biến đổi tự nhiên]] (@def:fnt-functor, @def:fnt-natural). Nó cũng dùng [[yoneda-lemma|bổ đề Yoneda]] (@thm:yon-lemma) và giới hạn (@def:lim-limit). Từ Chương 6 và 7, nó dùng [[adjunction|các phép liên hợp]] và [[galois-connection|các liên thông Galois]] (@def:adj-adjunction, @def:adj-galois), cùng định lý hàm tử liên hợp tổng quát (@thm:aft-general).
