---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/07-total-unimodularity/notes.md
source_hash: "e55a2f23"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1954, Dantzig, Fulkerson và Johnson dùng các bài toán quy hoạch tuyến tính với các bất đẳng thức thêm vào để giải một thể hiện lớn của bài toán người du lịch [@dantzigfulkersonjohnson1954]. Hai bài báo trong cùng một tập năm 1956 viết về những ma trận mà các bài toán quy hoạch của chúng có góc nguyên. Hoffman và Kruskal chứng minh định lý của Mục 7.3 [@hoffmankruskal1956], còn Heller và Tompkins nghiên cứu một điều kiện với hai lớp hàng [@hellertompkins1956]. Phép thử tô màu cho mọi tập các hàng lấy từ một bài viết ngắn của Ghouila-Houri năm 1962 [@ghouilahouri1962]. Camion đưa ra các đặc trưng khác năm 1965 [@camion1965]. Seymour công bố phép phân tích của ông năm 1980 [@seymour1980].

Gomory thông báo thuật toán của ông năm 1958 [@gomory1958]. Bài báo năm 1973 của Chvátal cũng xét các nhát cắt này, như một cách chứng minh các bất đẳng thức, và có định lý về các vòng [@chvatal1973a]. Trước đó, năm 1960, Land và Doig đã mô tả phép phân nhánh [@land1960]. Bài báo của Geoffrion về nới lỏng Lagrange có từ năm 1974 [@geoffrion1974]. Crowder, Johnson và Padberg giải các bài toán quy hoạch 0/1 lớn bằng các bất đẳng thức phủ năm 1983 [@crowderjohnsonpadberg1983]. Năm 1991, Padberg và Rinaldi dùng tên gọi nhánh và cắt cho chương trình của họ giải bài toán người du lịch [@padbergrinaldi1991].

## Đi tiếp từ đây

C33 đi tiếp với lý thuyết về các nhát cắt và các vòng, và với phương pháp nhánh và cắt. Tập sách đó cũng có các dàn và thuật toán của Lenstra cho số ẩn cố định. D24 nghiên cứu các mặt phẳng cắt như các chứng minh: một chứng minh bằng các bất đẳng thức đã làm tròn phải dài bao nhiêu? Trong tập sách này, Chương 8 dùng ma trận của hai xích tập hợp cho giao của hai matroid. Mục 12.6 áp dụng các giá Lagrange cho các lộ trình: bài toán dễ là một cây khung có thêm một cạnh, và mỗi đỉnh có một giá. Mục 12.9 giải bài toán về lộ trình bằng nhánh và cắt.

## Sách khác

[@schrijver1986] trình bày tính unimodular hoàn toàn trong các Chương 19 đến 21, các mặt phẳng cắt trong Chương 23, và nhánh và cận cùng nới lỏng Lagrange trong Chương 24. [@kortevygen2018] có tính unimodular hoàn toàn, các mặt phẳng cắt và nới lỏng Lagrange trong Chương 5. Cuốn sách của Wolsey trình bày nhánh và cận, các mặt phẳng cắt, các bất đẳng thức mạnh và đối ngẫu Lagrange trong các Chương 7 đến 10, với nhiều mô hình lấy từ thực tế [@wolsey2020].

Mathlib có định nghĩa `Matrix.IsTotallyUnimodular` và các phép biến đổi của @lem:tuni-operations, chẳng hạn `Matrix.IsTotallyUnimodular.transpose` và `Matrix.fromRows_one_isTotallyUnimodular_iff` [@mathlib2026]. Theo những gì chúng tôi tìm thấy, nó không có định lý Hoffman và Kruskal, cũng không có định lý Ghouila-Houri.
