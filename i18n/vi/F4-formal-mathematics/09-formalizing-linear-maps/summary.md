---
title: Tóm tắt
source: content/F4-formal-mathematics/09-formalizing-linear-maps/summary.md
source_hash: "924fb457"
translator: agent
reviewed_by: ""
---

- Một công việc hình thức hóa (@def:fla-formalization) gồm các định nghĩa, phát biểu hình thức và chứng minh mà trình kiểm tra chấp nhận. Trình kiểm tra tìm ra các chứng minh sai, nhưng chỉ người đọc mới tìm ra một định nghĩa sai hoặc một phát biểu sai, nên mỗi phát biểu hình thức đứng cạnh phát biểu của A1 mà nó hình thức hóa.
- Lập kế hoạch trước: liệt kê các phát biểu, vẽ đồ thị cho biết chứng minh nào dùng phát biểu nào, và chọn cái gì tự xây dựng và cái gì lấy từ Mathlib. Một giả thiết bị thiếu như `[FiniteDimensional K V]` làm một phát biểu thành sai, và một `sorry` cho phép bạn kiểm tra một phát biểu trước khi có chứng minh của nó.
- Một cấu trúc riêng `LinMap` (@def:fla-linmap) chứa một hàm và hai luật. Nó tương đương với `V →ₗ[K] W` của Mathlib qua một `Equiv` có các chứng minh là `rfl`.
- Hạt nhân và ảnh (@def:fla-kernel, @def:fla-image) là các không gian con (@thm:fla-kernel-image-subspaces), và chúng trùng với `LinearMap.ker` và `LinearMap.range`. Một ánh xạ là đơn ánh khi và chỉ khi hạt nhân của nó bằng không (@thm:fla-kernel-injective).
- Một `Matrix` là một hàm của hai chỉ số, và `#eval` tính toán với các ma trận nhỏ. Mỗi ánh xạ tuyến tính từ `Fin n → K` tới `Fin m → K` là một ma trận nhân với một vectơ (@thm:fla-matrix-of-map), và ma trận của một hợp thành là tích.
- Lý thuyết số chiều của A1, Chương 5 đến từ Mathlib: `Module.finrank`, cơ sở, và phần bù của không gian con. `finrank` bằng `0` với một không gian vô hạn chiều.
- Định lý hạng và số khuyết (@thm:fla-rank-nullity) có một chứng minh theo A1, với một phần bù của hạt nhân, và một chứng minh năm dòng với một thương. Nó chỉ dùng các tiên đề `propext`, `Classical.choice` và `Quot.sound`.
- Các hệ quả được suy ra trong vài dòng: một toán tử trên một không gian hữu hạn chiều là đơn ánh khi và chỉ khi nó là toàn ánh (@cor:fla-injective-iff-surjective), và hai không gian đẳng cấu khi và chỉ khi chúng có cùng số chiều (@thm:fla-isomorphic-iff-dimension).
