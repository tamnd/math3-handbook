---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/notes.md
source_hash: "978dfb58"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hofmann và Streicher dựng mô hình grupoit trong những năm 1990, và mô hình đó cho thấy các quy tắc của lý thuyết kiểu không chứng minh được tiên đề K [@hofmann1998]. Voevodsky tìm ra mô hình trong các tập đơn hình, ở đó một vũ trụ là đơn trị. Kapulkin và Lumsdaine đã viết ra mô hình đó đầy đủ [@kapulkin2021]. Vậy quy tắc của @sec:hlea-sets là một lựa chọn của Lean, và các quy tắc của cuốn sách này để ngỏ nó.

Chính Lean đã đứng về cả hai phía. Phiên bản thứ hai của nó có một chế độ cho lý thuyết kiểu đồng luân, với một nhân kiểm tra không có vũ trụ nào có tính không phân biệt chứng minh, và một thư viện lớn đã được viết trong chế độ đó [@vandoornvonraumerbuchholtz2017]. Trong Lean 3 và Lean 4, tính không phân biệt chứng minh là một phần của nhân kiểm tra. Các thư viện ra đời sau đó phải kiểm tra từng chứng minh để tìm phép khử bị cấm [@hott3lean2020; @groundzero2026].

Thần kinh và các sừng có trước lý thuyết kiểu và thuộc về lý thuyết đồng luân của các tập đơn hình. Dạng của @thm:hlea-nerve-kan với đúng một phần lấp đầy có một điều ngược lại, mà @exr:hlea-segal chứng minh trong các chiều thấp: một tập đơn hình có đúng một phần lấp đầy cho các sừng này thì mang một grupoit.

## Đi tiếp từ đây

Cuốn sách F23 dự kiến chứng minh những gì chương này phát biểu về các mô hình: mô hình đơn hình, các mô hình của kiểu quy nạp bậc cao, và lý thuyết kiểu lập phương. Cuốn sách G10 dự kiến trình bày lý thuyết đồng luân của các không gian bằng các công cụ cổ điển mà Mathlib hiện đang thu thập. F10 Lý thuyết topos nghiên cứu các phạm trù hoạt động giống như phạm trù các tập hợp, thấp hơn một bậc so với các $\infty$-topos của @sec:hlea-known.

Để làm việc với máy tính, một thư viện có nhân kiểm tra cho lý thuyết kiểu này là điểm khởi đầu tốt nhất. Với Rocq và Agda, các thư viện của @sec:hlea-known đi theo thứ tự của chủ đề, và nhiều định lý của cuốn sách này có thể được tìm thấy ở đó dưới các tên tương tự.

## Sách khác

[@hottbook2013] dùng từ “tập hợp” như chương này, và Mục 7.2 của nó chứng minh định lý Hedberg. [@rijke2025] xây dựng cùng lý thuyết kiểu này một cách chậm rãi, với nhiều bài tập, và agda-unimath có nhiều phần của nội dung này dưới một dạng mà máy tính kiểm tra được [@agdaunimath2026]. Về nhân kiểm tra của Lean và tính không phân biệt chứng minh của nó, xem chương về nhân kiểm tra trong F7 Lý thuyết kiểu.
