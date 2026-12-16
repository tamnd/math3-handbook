---
title: Tóm tắt
source: content/F4-formal-mathematics/11-math3-lean/summary.md
source_hash: "83cad12c"
translator: agent
reviewed_by: ""
---

- math3-lean là một gói Lake với một thư viện cho mỗi tập, một thư viện `Math3Core`, và các thư viện `Exercises` và `Solutions`. Tệp `volumes.json` cho đồ thị của các tập, và một tệp chỉ được import các tập mà tập của nó cần, trực tiếp hoặc qua các tập khác.
- Một liên kết sách (@def:m3l-tie) nối một nhãn của sổ tay với một khai báo trong không gian tên `Math3` có thuộc tính `@[book "label"]`. Thuộc tính kiểm tra dạng `kind:slug`. Văn bản chỉ nêu nhãn, nên một lần đổi tên trong Lean không thay đổi gì trong văn bản.
- `bookexport` ghi mỗi liên kết vào `book.json`, với tên, tệp, các dòng, phát biểu, các tiên đề, loại và trạng thái. Trạng thái là `sorry`, `axiom`, `proved`, `stated` hoặc `defined`.
- `checkaxioms` chấp nhận một khai báo của một thư viện chính khi và chỉ khi `#print axioms` chỉ liệt kê ba tiên đề chuẩn (@prop:m3l-axioms-check, những gì checkaxioms chấp nhận). Chỉ các khung không nhãn của `Exercises` mới được dùng `sorry`. `checkimports` đối chiếu các import với `volumes.json`, và một bài kiểm thử chuẩn kiểm tra `bookexport`.
- `scripts/ci.sh` chạy mọi bước kiểm tra theo thứ tự trên mỗi pull request. Các thư viện chính được dựng với `--wfail`, nên một cảnh báo, kể cả một cảnh báo lỗi thời, dừng lần dựng.
- Việc ghim bộ công cụ (@def:m3l-toolchain-pin) cố định Lean và mỗi gói. Trong math3-lean, đó là `lean-toolchain`, tag trong `lakefile.toml` và `lake-manifest.json`. `EDITION` ghim commit của math3-lean cho sổ tay.
- Lean và Mathlib phát hành mỗi tháng. Một lần nâng cấp là một pull request riêng, và phần lớn các chỗ hỏng đến từ các bổ đề bị đổi tên: trước tiên là một bí danh lỗi thời, sau sáu tháng là một tên không xác định. Cách sửa là dùng tên mới.
- Một bài tập có `lean=true` là một phát biểu kiểu `Prop` trong `Exercises` cùng một khung, và một chứng minh trong `Solutions`, tất cả được nối bởi một nhãn.
