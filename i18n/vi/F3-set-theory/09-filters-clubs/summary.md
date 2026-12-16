---
title: Tóm tắt
source: content/F3-set-theory/09-filters-clubs/summary.md
source_hash: "ea4e253c"
translator: agent
reviewed_by: ""
---

- Một bộ lọc trên $S$ là một họ các tập con chứa $S$, không chứa $\emptyset$, và đóng với phép lấy tập chứa nó và với các giao hữu hạn (@def:club-filter). Các bộ lọc chính $\langle A \rangle$ (@def:club-principal) là mọi bộ lọc trên một tập hữu hạn, nên $n$ điểm mang $2^n - 1$ bộ lọc. Các tập có phần bù hữu hạn tạo thành bộ lọc Fréchet (@def:club-frechet). Các iđêan là đối ngẫu của các bộ lọc (@def:club-ideal).
- Một siêu lọc chứa mỗi tập hoặc phần bù của nó (@def:club-ultrafilter). Nó cũng là một bộ lọc tối đại, hay một bộ lọc chứa một phần của mỗi hợp mà nó chứa (@prop:club-ultrafilter-char). Một siêu lọc là bộ lọc chính khi và chỉ khi nó chứa một tập hữu hạn (@prop:club-finite-principal).
- Với tiên đề chọn, mỗi bộ lọc mở rộng được thành một siêu lọc, nhờ bổ đề Zorn (@thm:club-ultrafilter-exists). Vậy các siêu lọc không chính trên $\omega$ tồn tại, và chứng minh không nói chúng chứa những tập nào.
- Theo một siêu lọc trên $\omega$, mỗi dãy bị chặn có đúng một giới hạn (@ex:club-ultralimit). Một siêu lọc không chính cho một chứng minh ngắn của định lý Ramsey cho các cặp (@thm:club-ramsey), và siêu lọc dựng nên các siêu tích (Mục 9.3).
- Trong một $\kappa$ chính quy không đếm được, một tập club là một tập đóng không bị chặn (@def:club-club). Ít hơn $\kappa$ tập club giao nhau thành một tập club, và các tập chứa một tập club tạo thành bộ lọc club (@thm:club-club-filter). Tập giá trị và tập các điểm bất động của một hàm chuẩn tắc là các tập club (@prop:club-fixed-points).
- Giao chéo của $\kappa$ tập club là một tập club (@def:club-diagonal-intersection, @prop:club-diagonal). Một tập dừng giao với mỗi tập club (@def:club-stationary). Các số thứ tự có độ đồng cuối $\omega$ tạo thành một tập dừng trong $\omega_2$ không phải là tập club (@prop:club-cof-omega-stationary).
- Bổ đề Fodor: một hàm lùi trên một tập dừng là hằng trên một tập con dừng (@def:club-regressive, @thm:club-fodor).
- Định lý Ulam: không có siêu lọc không chính nào trên $\omega_1$ đóng với các giao đếm được, nên không có độ đo nào nhận giá trị $0$ và $1$ trên mọi tập con của $\omega_1$ mà triệt tiêu tại các điểm (@thm:club-ulam). Chứng minh dùng ma trận Ulam.
- Mathlib có `Filter`, `Ultrafilter`, `Filter.cofinite`, `Filter.hyperfilter`, `IsClub` và `IsStationary`, và bổ đề Fodor là `exists_isStationary_preimage_singleton`.
