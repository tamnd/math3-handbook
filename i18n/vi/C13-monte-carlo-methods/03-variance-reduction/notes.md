---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/03-variance-reduction/notes.md
source_hash: "5d620184"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Neyman đưa ra lý thuyết lấy mẫu ngẫu nhiên phân tầng, cùng với phân bổ của @prop:vred-neyman, trong một bài báo năm 1934 [@neyman1934]. J. M. Hammersley và K. W. Morton đưa ra biến đối nghịch năm 1956 [@hammersleymorton1956]. T. E. Harris chứng minh bất đẳng thức của @lem:vred-monotone-correlation cho bài toán thấm năm 1960 [@harris1960]. Năm 1967, Esary, Proschan và Walkup chứng minh rằng các biến độc lập có tính liên kết, và điều này cho bổ đề với mọi phân phối [@esary1967]. Năm 1979, McKay, Beckman và Conover so sánh lấy mẫu siêu lập phương Latin với lấy mẫu ngẫu nhiên và lấy mẫu phân tầng [@mckay1979]. Cận của Owen trong @thm:vred-latin-owen đến từ nghiên cứu của ông về lưới xáo trộn năm 1997 [@owen1997].

## Đi tiếp từ đây

Chương 4 thay đổi phân phối của các mẫu, và Chương 5 thay các tầng bằng các điểm có độ lệch thấp. Lưới xáo trộn của Owen nối hai hướng này: chúng ngẫu nhiên, như ở đây, và chúng trải ra đều đặn như các điểm của Chương 5. Chương 11 dùng các mức thô của một ước lượng đa mức làm biến điều khiển cho các mức mịn.

## Sách khác

[@owen2013, Chapters 8 and 10] trình bày giảm phương sai và siêu lập phương Latin với nhiều ví dụ. [@glasserman2003, Chapter 4] trình bày cùng các phương pháp đó cho việc tính giá của các quyền chọn.

Mathlib có phương sai của một tổng dưới tên `ProbabilityTheory.variance_add` và `ProbabilityTheory.IndepFun.variance_add`, cận `ProbabilityTheory.variance_le_expectation_sq`, kỳ vọng có điều kiện `MeasureTheory.condExp` và luật mạnh số lớn `ProbabilityTheory.strong_law_ae` [@mathlib2026]. Bất đẳng thức Harris và các định lý của chương này không có trong Mathlib.
