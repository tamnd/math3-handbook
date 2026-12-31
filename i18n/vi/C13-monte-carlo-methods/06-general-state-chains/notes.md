---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/06-general-state-chains/notes.md
source_hash: "d9ac43c1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Roberts và Rosenthal truy phần chung của mọi phân phối chuyển về W. Doeblin năm 1938 [@robertsrosenthal2004, Section 3.3]. Bài báo năm 1938 xét các không gian trạng thái hữu hạn; Meyn và Tweedie truy ý tưởng tập nhỏ về bài báo năm 1940 của ông về các không gian tổng quát [@meyntweedie1993, Section 5.6]. N. Jain và B. Jamison chứng minh năm 1967 rằng mọi xích φ-tối giản trên một không gian sinh đếm được đều có tập nhỏ [@jainjamison1967]. E. Nummelin [@nummelin1978] và K. B. Athreya và P. Ney [@athreyaney1978] đưa ra phép tách của Mục 6.4 năm 1978 [@meyntweedie1993, Section 5.6]. Về tính hồi quy Harris và sự hội tụ từ mọi điểm xuất phát, Roberts và Rosenthal dẫn tới bài giảng của S. Orey năm 1971 [@robertsrosenthal2004, Section 3.2]. Cuốn sách năm 1993 của Meyn và Tweedie [@meyntweedie1993] tập hợp lý thuyết này.

## Đi tiếp từ đây

Chương 7 dựng các hạch Metropolis và Gibbs trên các không gian tổng quát. Chương đó chỉ ra rằng chúng giữ phân phối mục tiêu bất biến và, dưới một số điều kiện, rằng chúng tối giản, nên chương này áp dụng được cho chúng. Chương 8 thay điều kiện Doeblin bằng một điều kiện độ trôi và một điều kiện chặn dưới trên một tập mức của hàm độ trôi. Chương đó thu được các tốc độ cấp số nhân và các định lý giới hạn trung tâm cho các xích mà, giống như AR(1), không thỏa mãn điều kiện Doeblin. Cuốn N16 về lý thuyết ergodic trình bày định lý Birkhoff cho các quá trình dừng, định lý mà chương này nhắc tới trong Mục 6.7.

## Sách khác

[@meyntweedie1993] là lý thuyết đầy đủ: tập nhỏ trong Chương 5, các định lý ergodic trong Chương 13, và các điều kiện độ trôi. [@douc2018] là một giáo trình hiện đại về cùng lý thuyết đó. [@robertsrosenthal2004] là một bài tổng quan cho các phương pháp Monte Carlo, với các chứng minh bằng ghép cặp.

Vào ngày 2026-12-31, Mathlib có các hạch bất biến và khả nghịch dưới tên `ProbabilityTheory.Kernel.Invariant` và `ProbabilityTheory.Kernel.IsReversible`, bước `ProbabilityTheory.Kernel.IsReversible.invariant`, và các hạch tối giản dưới tên `ProbabilityTheory.Kernel.IsIrreducible` [@mathlib2026]. Tập nhỏ, xích tách và các định lý của chương này chưa có trong Mathlib vào ngày đó.
