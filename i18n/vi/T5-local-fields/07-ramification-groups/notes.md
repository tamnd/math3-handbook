---
title: "Ghi chú"
source: content/T5-local-fields/07-ramification-groups/notes.md
source_hash: "32a3e841"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1894, trong lý thuyết của ông về các mở rộng Galois, Hilbert đưa ra nhóm quán tính và dãy các nhóm phân nhánh cho các trường số [@hilbert1894a]. Câu hỏi về các nhóm thương còn để ngỏ trong một thời gian dài. Năm 1931, Herbrand trả lời câu hỏi đó bằng hàm mà ngày nay mang tên ông [@herbrand1931]. Ông mất ngay trong năm đó vì một tai nạn trên núi, khi mới $23$ tuổi.

Năm 1930, Hasse nghiên cứu các điểm nhảy của các mở rộng abel để mô tả dẫn tử trong lý thuyết trường các lớp, và tìm ra rằng các điểm nhảy trên là số nguyên [@hasse1930]. Trong luận án công bố năm 1940, Arf bỏ được giả thiết trường thặng dư hữu hạn [@arf1940].

Nếu mở rộng thặng dư không tách được thì có thể không có một phần tử sinh duy nhất cho cả vành, và cách đánh số dưới không còn dùng được. Năm 2002, Abbes và Saito định nghĩa một cách đánh số trên trong trường hợp này, bằng các phương pháp hình học [@abbessaito2002].

## Đi tiếp từ đây

Chương 8 tính số mũ của iđêan sai phân của $L/K$ dưới dạng tổng của các số $\lvert G_i \rvert - 1$. Chương 10 xét các trường địa phương có đặc số $p$, trong đó các điểm nhảy của các mở rộng bậc $p$ không bị chặn. Chương 11 dùng nhóm chuẩn của các mở rộng bậc hai cho ký hiệu Hilbert. Trong T6, ánh xạ thuận nghịch biến nhóm $U_K^{(m)}$ thành nhóm có số thứ tự trên $m$. Điều này giải thích @thm:lrmg-hasse-arf cho các trường địa phương, vì lọc của nhóm các phần tử khả nghịch chỉ được đánh số bằng các số nguyên. Trong T12, các nhóm phân nhánh đo mức độ hoang dã của một biểu diễn của một nhóm Galois.

Mathlib có nhóm phân rã và nhóm quán tính của một vành định giá (`ValuationSubring.decompositionSubgroup`, `ValuationSubring.inertiaSubgroup`). Trong phiên bản ngày 16 tháng 11 năm 2026, tệp của Mathlib về các nhóm phân nhánh ghi rằng các nhóm bậc cao hơn là việc còn để ngỏ [@mathlib2026].

## Sách khác

[@serre1979, Các chương III đến V] là tài liệu chuẩn cho chương này, và có chứng minh định lý Hasse-Arf. [@neukirch1999, Chương II, Các mục 9 và 10] trình bày các nhóm phân nhánh với một con đường hơi khác tới định lý Herbrand.
