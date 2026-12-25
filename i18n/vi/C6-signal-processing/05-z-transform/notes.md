---
title: "Ghi chú"
source: content/C6-signal-processing/05-z-transform/notes.md
source_hash: "00810ef5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1916 của Fejér tập hợp những gì định lý của Mục 5.6 cho biết về các tổng lượng giác không âm [@fejer1916]. Ông viết rằng ông đã có phần đại số từ năm 1910, chỉ thiếu sự tồn tại của một thừa số, và rằng chứng minh là của F. Riesz. Bài báo của chính Riesz nằm tiếp theo trong cùng tập và áp dụng định lý cho các chuỗi lũy thừa có phần thực dương [@riesz1916].

Schur nghiên cứu các chuỗi lũy thừa bị chặn bởi $1$ trong hình tròn đơn vị [@schur1917b]. Thuật toán của ông lấy ra một số từ chuỗi trong mỗi bước, như trong @exr:ztrf-schur-algorithm. Bài báo năm 1922 của A. Cohn nói về số nghiệm của một phương trình trong một hình tròn [@cohn1922].

Bài báo năm 1930 của Butterworth có sáu trang [@butterworth1930]. Ông phân tích $1 + y^{2m}$ với $y = x^4$ thành các thừa số bậc hai theo $y$ và dựng cho mỗi thừa số một tầng của bộ khuếch đại, với một đèn điện tử giữa các tầng. Đây là ý tưởng về các khâu của Mục 5.8.

## Đi tiếp từ đây

Chương 7 dùng @thm:ztrf-fejer-riesz để dựng các sóng con.

## Sách khác

[@oppenheimschafer2010, Chapters 3, 5, 6 and 7] trình bày nội dung của chương này cho kỹ sư.

Mathlib [@mathlib2026] có chuỗi hình học dưới tên `hasSum_geometric_of_norm_lt_one`, và tích của hai chuỗi dưới tên `tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm`. Các cực điểm nằm trong `MeromorphicAt` và `meromorphicOrderAt`. Chúng tôi không tìm thấy ở đó cả @thm:ztrf-schur-cohn lẫn @thm:ztrf-fejer-riesz. Một mô-đun Lean cho chương này sẽ là `Math3/C6/Ch05ZTransform.lean`.
