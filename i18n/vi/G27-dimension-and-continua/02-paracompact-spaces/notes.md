---
title: "Ghi chú"
source: content/G27-dimension-and-continua/02-paracompact-spaces/notes.md
source_hash: "8a170624"
translator: agent
reviewed_by: ""
---

## Lịch sử

Alexandroff định nghĩa thần kinh của một phủ hữu hạn năm 1928, và ông dùng các thần kinh để xấp xỉ một không gian mêtric compact bởi các đa diện [@alexandroff1928]. Dieudonné định nghĩa các không gian paracompact năm 1944 và chứng minh rằng một không gian Hausdorff paracompact là chuẩn tắc [@dieudonne1944]. Năm 1948, A. H. Stone chứng minh rằng mỗi không gian mêtric là paracompact, và một không gian Hausdorff là paracompact khi và chỉ khi mỗi phủ mở có một phủ mịn hơn hình sao mở [@stone1948para]. Michael đưa ra các điều kiện của Mục 2.3 năm 1953 [@michael1953], và định lý chọn của Mục 2.8 năm 1956 [@michael1956]. Năm 1951, Dowker nghiên cứu các không gian paracompact đếm được và chứng minh định lý của @exr:pcpt-dowker [@dowker1951, Theorem 4].

## Đi tiếp từ đây

Chương 4 định nghĩa chiều phủ nhờ cấp của các phủ mở hữu hạn. Với một không gian paracompact, chương đó dùng các phủ mịn hơn hữu hạn địa phương và các phủ co để chuyển sang mọi phủ mở. Chương 7 xấp xỉ một ánh xạ trên một compactum bằng một ánh xạ đi qua thần kinh của một phủ có các tập đủ nhỏ, và nhờ đó nhúng compactum vào một không gian Euclid. Chương 8 dựng đối đồng điều Čech từ thần kinh của các phủ hữu hạn. Chương 9 dùng các thần kinh vô hạn với tôpô mêtric của Mục 2.6.

Trong Mathlib [@mathlib2026], tệp `Mathlib/Topology/Compactness/Paracompact.lean` định nghĩa `ParacompactSpace` không kèm điều kiện Hausdorff, giống như G1. Tệp này chứng minh rằng một không gian compact là paracompact (`paracompact_of_compact`), một không gian con đóng là paracompact (`Topology.IsClosedEmbedding.paracompactSpace`), tích với một không gian compact là paracompact, và một dạng của định lý Dieudonné cho các không gian $R_1$ (`NormalSpace.of_paracompactSpace_r1Space`). Tệp `Mathlib/Topology/PartitionOfUnity.lean` cho `PartitionOfUnity`, `BumpCovering` và `PartitionOfUnity.exists_isSubordinate`.

## Sách khác

Engelking [@engelking1989, Chapter 5] chứng minh các định lý của Michael và Stone, với nhiều điều kiện hơn nữa, và trình bày tính paracompact đếm được. Munkres [@munkres2000, Section 41] trình bày định lý Michael và phân hoạch đơn vị ở mức một giáo trình nhập môn. Hatcher [@hatcher2002, Section 4.G] dùng thần kinh và phân hoạch đơn vị để chứng minh rằng một không gian Hausdorff paracompact tương đương đồng luân với thần kinh của một phủ mở có mọi giao hữu hạn hoặc rỗng hoặc co rút được.
