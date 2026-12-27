---
title: "Ghi chú"
source: content/P7-mathematical-statistics/01-models-sufficiency/notes.md
source_hash: "832b87e3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ronald Fisher đặt tên cho tính đủ vào năm 1922: không thống kê nào khác từ cùng mẫu cho thêm thông tin về tham số [@fisher1922]. Jerzy Neyman công bố một định lý phân tích nhân tử vào năm 1935 [@neyman1935]. Georges Darmois, Edwin Pitman và Bernard Koopman hỏi những họ nào có một thống kê đủ ngắn với mọi cỡ mẫu [@darmois1935; @pitman1936; @koopman1936]. Paul Halmos và Leonard Savage chứng minh dạng tổng quát bằng lý thuyết độ đo [@halmossavage1949]. Erich Lehmann và Henry Scheffé đưa ra khái niệm đầy đủ [@lehmann1950]. Các định lý mang tên Debabrata Basu và Raghu Raj Bahadur gắn với các bài báo năm 1955 và 1957 [@basu1955; @bahadur1957].

## Đi tiếp từ đây

Chương 2 dùng các thống kê đủ trong các bài toán quyết định, Chương 3 dùng các thống kê đầy đủ cho các ước lượng không chệch, và Chương 4 dùng các phân phối có điều kiện của @sec:smod-conditional cho các kiểm định.

## Sách khác

Lehmann và Casella trình bày cùng các chủ đề này với định hướng về ước lượng [@lehmann1998], còn Lehmann và Romano với định hướng về kiểm định [@lehmannromano2022].

## Lean

Mathlib có phân phối có điều kiện chính quy với tên `ProbabilityTheory.condDistrib` và lôgarit hằng số chuẩn hóa cho một tham số với tên `ProbabilityTheory.cgf` [@mathlib2026]. Thư viện này không có thống kê đủ, thống kê đầy đủ hay thống kê phụ trợ.
