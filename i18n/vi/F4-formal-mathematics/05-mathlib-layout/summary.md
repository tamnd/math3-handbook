---
title: Tóm tắt
source: content/F4-formal-mathematics/05-mathlib-layout/summary.md
source_hash: "0f3d062e"
translator: agent
reviewed_by: ""
---

- Mathlib là thư viện toán học duy nhất của Lean 4. Tại phiên bản cố định nó có 8712 tệp, 2,4 triệu dòng và khoảng 273 000 định lý. Nó bắt đầu năm 2017 cho Lean 3, được chuyển sang Lean 4 vào tháng 7 năm 2023, và lớn lên nhờ các pull request được CI kiểm tra, người bảo trì phê duyệt và một bot hợp nhất.
- Các tệp nằm trong 33 thư mục cấp trên cùng theo chủ đề. `Data` chứa các kiểu cơ bản, `Basic` chứa các đối tượng mà mọi lĩnh vực đều dùng, và `Tactic` chứa các chương trình. Tên của một mô-đun là đường dẫn của tệp của nó.
- Đồ thị import có một cạnh từ mỗi tệp tới mỗi tệp mà nó import, và không có chu trình (@def:mlib-import-graph). Độ sâu của một tệp là độ dài của đường đi dài nhất xuất phát từ nó (@prop:mlib-depth), được tính bằng một phép tìm kiếm thăm mỗi tệp một lần (@alg:mlib-count). Tại phiên bản cố định, độ sâu trung bình là 77.7.
- Một import hẹp khởi động nhanh hơn `import Mathlib` nhưng phải với tới các tên mà bạn dùng. Một thay đổi ở một tệp tầng thấp khiến hàng nghìn tệp phải biên dịch lại.
- Một không gian tên là một tiền tố của các tên (@def:mlib-namespace). `open` với các dạng của nó làm ngắn các tên, và một `section` giới hạn `open` và `variable`. Ký hiệu dấu chấm `e.f` thay cho `C.f e`, trong đó `C` là đầu của kiểu của `e` (@def:mlib-dot-notation), nên `h.le` là `le_of_lt h` (@prop:mlib-dot-notation).
- Các quy ước đặt tên tạo ra một tên từ một phát biểu (@def:mlib-naming-convention): kết luận trước, rồi `_of_` và các giả thiết. Định lý ở dạng `snake_case`, kiểu và mệnh đề ở dạng `UpperCamelCase`, dữ liệu ở dạng `lowerCamelCase`.
- Các linter kiểm tra docstring, độ dài dòng, đối số không dùng tới và dạng chuẩn simp. Một tên cũ được giữ lại một thời gian dưới dạng bí danh lỗi thời. Mỗi sự kiện được phát biểu một lần, ở dạng tổng quát nhất của nó, trong tệp thấp nhất mà ở đó nó có nghĩa.
