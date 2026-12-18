---
title: Ghi chú
source: content/G4-manifolds/04-partitions-whitney/notes.md
source_hash: "74e8a670"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bài báo của Whitney trong thập niên 1930 đã biến đa tạp trừu tượng thành một đối tượng nghiên cứu riêng. Năm 1936, ông định nghĩa đa tạp khả vi bằng bản đồ và chứng minh rằng mỗi đa tạp như vậy nhúng được vào một $\mathbb{R}^N$ nào đó, trước hết với $N = 2n + 1$ [@whitney1936]. Trong trường hợp compact, chứng minh phủ đa tạp bằng hữu hạn bản đồ và dựng các hàm trơn bằng $1$ trên một tập và bằng $0$ ngoài một tập khác, đó chính là các hàm bướu của @sec:pou-bumps. Năm 1944, ông hạ số chiều xuống $2n$ bằng cách khử từng điểm kép một của một phép dìm, gọi là thủ thuật Whitney [@whitney1944]. Một năm trước bài báo năm 1936, ông đã dựng một hàm thuộc lớp $C^1$ trên mặt phẳng không là hằng trên một cung liên thông gồm các điểm tới hạn của nó [@whitney1935b]. Ví dụ này cho thấy định lý Sard cần một mức độ trơn nào đó.

Độ đo của tập các giá trị tới hạn được A. P. Morse nghiên cứu cho các hàm, và được Brown nghiên cứu năm 1935, người đã chứng minh rằng các giá trị chính quy của một ánh xạ trơn là trù mật [@brown1935]. Năm 1942, Sard chứng minh rằng chúng có độ đo không, dưới điều kiện tối ưu về độ trơn nêu trong @sec:pou-sard [@sard1942]. Chứng minh của @thm:pou-sard là chứng minh trong cuốn sách năm 1965 của Milnor [@milnor1965], cuốn sách này cũng trình bày bậc modulo $2$ và chứng minh định lý Brouwer của @sec:pou-degree-mod-2.

Brouwer chứng minh định lý điểm bất động của ông năm 1911, bằng bậc của một ánh xạ mà ông định nghĩa trong cùng bài báo đó qua xấp xỉ đơn hình [@brouwer1911]. Cairns tam giác phân các đa tạp trơn năm 1935 [@cairns1935], và năm 1940 Whitehead chứng minh rằng mỗi đa tạp trơn có một phép tam giác phân trơn, duy nhất sai khác một phép chia nhỏ [@whitehead1940]. Boy tìm ra phép dìm của mặt phẳng xạ ảnh vào $\mathbb{R}^3$ trong luận án năm 1901 của ông, công bố năm 1903, khi ông là học trò của Hilbert, người đã giao cho ông chứng minh rằng không tồn tại phép dìm như vậy [@boy1903].

## Đi tiếp từ đây

Phân hoạch đơn vị trở lại trong mỗi chương sau cần dựng một đối tượng toàn cục từ các đối tượng địa phương. Chương 5 mở rộng trường vectơ từ một tập đóng và dùng một hàm vét cạn để xác định khi nào các dòng là đầy đủ. Chương 6 đặt một tích trong trơn lên mỗi phân thớ vectơ, và Chương 7 dựng một mêtric Riemann trên mỗi đa tạp theo cùng cách. Chương 9 định nghĩa tích phân của một dạng vi phân bằng một phân hoạch đơn vị phụ thuộc một tập bản đồ định hướng, và dùng nó để chứng minh định lý Stokes. Phép xấp xỉ bằng ánh xạ trơn và đồng luân trơn của @sec:pou-transversality cho phép Chương 10 định nghĩa đối đồng điều de Rham như một bất biến đồng luân, và định nghĩa bậc nguyên của một ánh xạ. Định lý Sard cho các giá trị chính quy, và do đó cho các tập mức chính quy của Chương 3, với hầu hết mọi giá trị. Trong lý thuyết Morse, nó cho thấy hầu hết mọi hàm chỉ có các điểm tới hạn không suy biến.

## Sách khác

[@lee2013, Chapter 2] trình bày hàm bướu, phân hoạch đơn vị và hàm vét cạn như ở đây, và [@lee2013, Chapter 6] trình bày định lý Sard, các định lý nhúng và xấp xỉ Whitney cùng tính hoành. [@tu2011, Chapter 13] trình bày phân hoạch đơn vị với nhiều tính toán hơn. [@milnor1965] là một cuốn sách ngắn, đi từ định lý Sard tới bậc modulo $2$, bậc nguyên và định lý Hopf, và cần ít kiến thức chuẩn bị. [@guillemin1974] lấy tính hoành làm công cụ chính, với các số giao modulo $2$ của @exr:pou-intersection-mod-2 và nhiều bài tập.

Mathlib có các hàm bướu của @sec:pou-bumps dưới tên `SmoothBumpFunction`, và các phân hoạch đơn vị trơn dưới tên `SmoothPartitionOfUnity`, với `SmoothPartitionOfUnity.exists_isSubordinate` cho sự tồn tại trên một đa tạp có mô hình là một không gian hữu hạn chiều [@mathlib2026]. Bổ đề Urysohn trơn của @prop:pou-cutoff là `exists_contMDiffMap_zero_one_of_isClosed`, chủ đề của @exr:pou-lean. Phép nhúng một đa tạp compact vào một $\mathbb{R}^N$ nào đó, như trong @prop:pou-compact-embedding, là `exists_embedding_euclidean_of_compact`. Về định lý Sard, Mathlib có bước nói rằng một ánh xạ lớp $C^1$ biến một tập có độ đo không thành một tập có độ đo không, `MeasureTheory.addHaar_image_eq_zero_of_differentiableOn_of_addHaar_eq_zero`. Mathlib cũng có trường hợp các ánh xạ có định thức Jacobi triệt tiêu trên một tập, `MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero`, trường hợp này cho định lý Sard khi các số chiều bằng nhau.
