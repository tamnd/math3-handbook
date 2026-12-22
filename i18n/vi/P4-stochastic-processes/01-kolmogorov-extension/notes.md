---
title: Ghi chú
source: content/P4-stochastic-processes/01-kolmogorov-extension/notes.md
source_hash: "7293ca71"
translator: agent
reviewed_by: ""
---

## Lịch sử

Percy John Daniell dựng các tích phân trong vô hạn chiều từ các tích phân tương thích trong hữu hạn chiều, vào các năm 1918 và 1919 [@daniell1918; @daniell1919]. Andrey Kolmogorov chứng minh định lý mở rộng cho các tọa độ thực và một tập chỉ số bất kỳ trong cuốn sách năm 1933 của ông. Cuốn sách này đã biến xác suất thành một phần của lý thuyết độ đo [@kolmogorov1933]. Năm 1949, Cassius Ionescu Tulcea chứng minh rằng các hạch xác định một phân phối trên các dãy, không cần tôpô nào [@ionescutulcea1949]. Cuốn sách năm 1953 của Joseph Doob trình bày lý thuyết các quá trình trong thời gian liên tục trên nền tảng này. Nó gặp vấn đề của @sec:kext-countable và giải quyết vấn đề đó bằng các phiên bản khả li [@doob1953]. Bruno de Finetti đưa ra định lý của ông trong bài báo năm 1937 [@definetti1937]. Bổ đề Ulam, nói rằng mỗi phân phối trên một không gian Ba Lan là chặt, có trong sách của Billingsley [@billingsley1999, Chapter 1].

## Đi tiếp từ đây

Chương 2 dựng các xích Markov bằng định lý Ionescu-Tulcea, và Chương 9 nghiên cứu các quá trình Gauss. Chương 10 vượt qua @prop:kext-continuous-not-measurable bằng các bản sửa đổi liên tục.

## Sách khác

Patrick Billingsley (1995) chứng minh định lý mở rộng và nghiên cứu những gì σ-đại số tích không thấy được [@billingsley1995, Sections 36 to 38]. Rick Durrett (2019) chứng minh định lý cho các dãy thực và xét các dãy hoán đổi được bằng martingale ngược [@durrett2019, Appendix A and Chapter 4].

## Lean

Mathlib có các họ xạ ảnh dưới tên `MeasureTheory.IsProjectiveMeasureFamily`, ứng với @def:kext-projective-family. @thm:kext-extension là `MeasureTheory.projectiveLimit`, cùng với `isProjectiveLimit_projectiveLimit`, và tính duy nhất của nó là `IsProjectiveLimit.unique`, và @exr:kext-lean-unique dùng nó. Tích của các phân phối là `Measure.infinitePi`, cùng với `isProjectiveLimit_infinitePi`. Khẳng định rằng các phân phối hữu hạn chiều xác định một phân phối là `ProbabilityTheory.map_eq_iff_forall_finset_map_restrict_eq`, cùng với `isProjectiveLimit_map`, ứng với @prop:kext-fdd-determine. Định lý Ionescu-Tulcea là `ProbabilityTheory.Kernel.traj`, cùng với `Kernel.isProjectiveLimit_trajFun` và `Kernel.condExp_traj`, ứng với @thm:kext-ionescu-tulcea. Mathlib chưa có @thm:kext-countable-coordinates, @prop:kext-continuous-not-measurable và định lý de Finetti.
