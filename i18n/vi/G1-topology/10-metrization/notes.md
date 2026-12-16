---
title: Ghi chú
source: content/G1-topology/10-metrization/notes.md
source_hash: "0d00613d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1924, Pavel Urysohn chứng minh rằng một không gian chuẩn tắc có cơ sở đếm được nhúng được vào khối lập phương Hilbert, và bài báo xuất hiện năm 1925, sau khi ông mất [@urysohn1925a]. Năm 1926, Andrey Tychonoff nhận xét rằng một không gian chính quy có cơ sở đếm được là chuẩn tắc, nên tính chính quy là đủ [@tychonoff1926]. Jean Dieudonné định nghĩa các không gian paracompact năm 1944 và chứng minh rằng các không gian Hausdorff paracompact là chuẩn tắc [@dieudonne1944]. A. H. Stone chứng minh năm 1948 rằng mọi không gian mêtric là paracompact [@stone1948para]. Chứng minh của ông dài, và Mary Ellen Rudin đưa ra chứng minh ngắn của Mục 4 trong một ghi chú dài một trang năm 1969 [@rudin1969].

Ba nhà toán học đã giải bài toán mêtric hóa tổng quát trong một thời gian ngắn. Jun-iti Nagata năm 1950 [@nagata1950] và Yuri Smirnov năm 1951 [@smirnov1951dokl] mỗi người chứng minh định lý với các cơ sở σ-hữu hạn địa phương, và R. H. Bing chứng minh định lý của ông với các cơ sở σ-rời rạc năm 1951 [@bing1951]. Bài báo của Bing cũng định nghĩa các không gian chuẩn tắc theo họ của @exr:metz-bing-paper. Smirnov chứng minh định lý địa phương trong một bài tổng quan về bài toán mêtric hóa năm 1951 [@smirnov1951].

## Đi tiếp từ đây

Mêtric của @thm:metz-countable-product làm cho $\mathbb{N}^{\mathbb{N}}$ thành một không gian mêtric đầy đủ, không gian Baire của lý thuyết tập mô tả, và Chương 11 nghiên cứu các mêtric đầy đủ. Trong G4 Đa tạp, một đa tạp là khả mêtric theo @exr:metz-manifold, và các phân hoạch đơn vị trên không gian paracompact dán các cách dựng địa phương trên một đa tạp thành các cách dựng toàn cục, như một mêtric Riemann. Đường thẳng dài cho thấy tiên đề đếm được thứ hai trong định nghĩa đa tạp không phải là hình thức. Trong giải tích hàm, tôpô yếu của một không gian Banach vô hạn chiều không khả mêtric. Trên hình cầu đơn vị của đối ngẫu của một không gian khả li, tôpô yếu-$*$ là khả mêtric, nhờ một phép nhúng thuộc loại đã dùng ở Mục 2.

## Sách khác

[@munkres2000, Chapters 4 and 6] chứng minh định lý mêtric hóa Urysohn, định lý Nagata-Smirnov, định lý Stone và định lý Smirnov, với cùng các định nghĩa không gian chính quy và không gian paracompact như ở đây. [@engelking1989, Sections 4.4 and 5.1] có các định lý mêtric hóa của chương này, với chứng minh đầy đủ, và lý thuyết các không gian paracompact; ở đó một không gian paracompact là Hausdorff theo định nghĩa. Trong Mathlib, một không gian khả mêtric là `TopologicalSpace.MetrizableSpace`, định lý mêtric hóa Urysohn là `TopologicalSpace.metrizableSpace_of_t3_secondCountable`, định lý này nhúng không gian vào một không gian các dãy bị chặn, và tính paracompact là `ParacompactSpace` [@mathlib2026]. Định lý Stone là instance `Metric.instParacompactSpace`, tính hữu hạn địa phương là `LocallyFinite`, và @lem:metz-closure-union là `LocallyFinite.closure_iUnion`.
