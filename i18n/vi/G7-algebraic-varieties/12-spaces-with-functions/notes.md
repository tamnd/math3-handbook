---
title: "Ghi chú"
source: content/G7-algebraic-varieties/12-spaces-with-functions/notes.md
source_hash: "f52dae63"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách năm 1946 của André Weil định nghĩa một “đa tạp trừu tượng” bằng các đại diện trong các không gian afin, với các tương ứng song hữu tỉ giữa chúng [@weil1946]. Ông cần các đa tạp như thế để xây dựng đa tạp Jacobi của một đường cong trong mọi đặc số. Năm 1955, Jean-Pierre Serre mô tả một đa tạp bằng các vành các hàm của nó trên các tập mở [@serre1955]. Trong @sec:vspc-spaces ta theo ý tưởng này.

Bổ đề Chow bắt nguồn từ một bài báo năm 1957 của Wei-Liang Chow [@chow1957]. Năm 1962, Masayoshi Nagata chứng tỏ rằng mọi đa tạp là một phần mở của một đa tạp đầy đủ [@nagata1962b]. Trong một bài báo cùng năm, Heisuke Hironaka dùng một đa tạp trơn đầy đủ có số chiều $3$ mà không phải là xạ ảnh [@hironaka1962]. Vành các bất biến của một nhóm hữu hạn là hữu hạn sinh trong mọi đặc số. Chứng minh điều này bằng các phần tử nguyên và các môđun hữu hạn là của Emmy Noether, năm 1926 [@noether1926].

## Đi tiếp từ đây

A11 Nhóm đại số chia một nhóm tuyến tính cho một nhóm con đóng. G13 Lược đồ thay các hàm bằng các phần tử của các vành.

Trong Mathlib [@mathlib2026] các đối tượng của chương này là các lược đồ đặc biệt. Kiểu của các lược đồ là `AlgebraicGeometry.Scheme`, với dữ liệu dán `AlgebraicGeometry.Scheme.GlueData` và tính chất `AlgebraicGeometry.Scheme.IsSeparated`. Tệp `Mathlib/AlgebraicGeometry/Normalization.lean` xử lý phép chuẩn hóa của một lược đồ tương đối với một cấu xạ. Các bất biến của một nhóm là `FixedPoints.subalgebra`, và `Algebra.IsInvariant.isIntegral` nói rằng một vành là nguyên trên các bất biến của một nhóm hữu hạn. Theo như ta biết, Mathlib chưa có định nghĩa của một không gian với các hàm có giá trị trong $k$ theo nghĩa của @def:vspc-space.

## Sách khác

Chương I trong sách của Mumford định nghĩa tiền đa tạp, tích, đa tạp và đa tạp đầy đủ trong các Mục 5, 6 và 9 [@mumford1999]. Shafarevich trình bày các đa tạp chuẩn tắc trong Chương II, Mục 5, và các thương theo các nhóm hữu hạn trong các ví dụ của các Chương I và II [@shafarevich2013]. Hartshorne so sánh các ước và các phân thớ đường trong Mục II.6 [@hartshorne1977]. Cuốn sách của Serre về các nhóm đại số và trường các lớp trình bày các thương của các đa tạp theo các nhóm hữu hạn trong Chương III [@serre1959].
