---
title: "Ghi chú"
source: content/G26-convex-geometry/12-valuations/notes.md
source_hash: "bf03f48c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ludwig đưa ra các sự kiện của đoạn này trong bài tổng quan của bà [@ludwig2023, Sections 1 and 3]. Bà hiểu bài toán thứ ba của Hilbert là câu hỏi liệu mỗi hàm định giá đơn trên các đa diện lồi bất biến qua các phép dời hình có phải là một bội của thể tích hay không. Dehn trả lời là không, bằng bất biến của @sec:vltn-dehn. Sau đó Blaschke hỏi về các hàm định giá bất biến. Hadwiger chứng minh định lý của ông cho $n = 3$ và sau đó cho mọi $n$, trong một bài báo năm 1952. Ludwig nêu tên một chứng minh thứ hai của Klain [@klain1995], người đã dùng kết quả của mình về các hàm định giá đơn. Mục 12.4 đến Mục 12.6 đi theo con đường này. Chúng tôi chưa mở các bài báo của Blaschke và Hadwiger, nên chương này không nói các bài báo đó chứa gì.

Jessen đưa định lý Sydler [@sydler1965] về một phát biểu modulo các lăng trụ [@jessen1968, Section 4], như @exr:vltn-sydler mô tả.

## Đi tiếp từ đây

Mục 12.8 giới thiệu phân tích McMullen, định lý trù mật Alesker, và hai bản thảo năm 2025 và năm 2026. Bài tổng quan của Ludwig cũng bàn về các hàm định giá nhận giá trị là tensor và là vật thể lồi, và các hàm định giá bất biến dưới nhóm tuyến tính đặc biệt [@ludwig2023].

Tìm trong phiên bản Mathlib được ghim (commit fc4f59e577f) các từ "Dehn invariant", "intrinsic volumes", "scissors congruence" và "Hadwiger", ta không thấy từ nào. Vì vậy @exr:vltn-lean-interval chỉ chứng minh trong Lean tính cộng của một hàm định giá trên các khoảng.

## Sách khác

Hug và Weil trình bày hình học tích phân của chương này trong bộ bài giảng mở của họ [@hugweil2011]. Chúng tôi đã mở bản sửa đổi ngày 24 tháng 1 năm 2011. Mục 4.1 dựng các độ đo bất biến trên các không gian con afin, Định lý 4.3.1 là công thức Crofton cho các vật thể lồi, và Định lý 4.3.2 mở rộng các thể tích nội tại cho các hợp hữu hạn. Định lý Hadwiger là Bài tập 8 trong Mục 3.3 của họ.
