---
title: Ghi chú
source: content/G1-topology/05-compact-spaces/notes.md
source_hash: "a1413c06"
translator: agent
reviewed_by: ""
---

## Lịch sử

N3 kể lại tính chất phủ của các khoảng đóng bị chặn đã nảy sinh từ công trình của Heine và Borel như thế nào. Maurice Fréchet đặt ra chữ compact trong luận án năm 1906 của ông, cho tính chất mỗi tập con vô hạn có một điểm giới hạn [@frechet1906], tức là tính compact theo điểm tụ theo ngôn ngữ của @sec:tcpt-variants. Với không gian mêtric, tính chất này trùng với dạng qua phủ, nên hai nghĩa đó cùng tồn tại trong một số năm.

Paul Alexandroff và Paul Urysohn viết một bài báo về lý thuyết các không gian tôpô năm 1924 [@alexandroffurysohn1924]. Trong đó họ gọi một không gian là song compact khi mỗi phủ mở có một phủ con hữu hạn. Đây là tính compact của ta, và @exr:tcpt-bicompact so sánh nó với dạng của Fréchet. Chữ song compact được dùng trong nhiều thập kỷ, chủ yếu trong các sách tiếng Nga, và về sau chữ compact đơn thuần mới mang nghĩa này. Trong cùng tập đó của Mathematische Annalen, Alexandroff nghiên cứu sự mêtric hóa các không gian compact địa phương [@alexandroff1924]. Compact hóa một điểm mang tên ông nhờ bài báo này, và nó thường được gọi là compact hóa Alexandroff.

Felix Hausdorff đưa tính chất tách của @def:tcpt-hausdorff vào các tiên đề của ông cho một không gian năm 1914 [@hausdorff1914]. Vì vậy, với ông, các không gian mang tên ông là tất cả các không gian.

## Đi tiếp từ đây

Chương 6 chứng minh rằng mỗi không gian Hausdorff compact là chuẩn tắc, và Chương 7 dựng các hàm liên tục trên nó bằng bổ đề Urysohn. Chương 8 kiểm tra tính compact bằng lưới và bằng siêu lọc, và Chương 9 chứng minh rằng mỗi tích các không gian compact là compact. Ánh xạ riêng trở lại trong G4, nơi chúng là các ánh xạ giữa các đa tạp hành xử tốt ở vô cùng, và compact hóa một điểm của mặt phẳng là mặt cầu Riemann của N5.

## Sách khác

[@munkres2000, Chapter 3] trình bày không gian compact, tính compact theo điểm tụ và tính compact địa phương cùng với compact hóa một điểm. [@engelking1989, Chapter 3] trình bày sâu về không gian compact, với ánh xạ riêng dưới tên ánh xạ hoàn chỉnh (perfect map), và tính compact đếm được. Trong Mathlib, một không gian compact là `CompactSpace` và một tập compact là `IsCompact`, với dạng qua phủ `isCompact_iff_finite_subcover` và dạng qua tập đóng `isCompact_iff_finite_subfamily_closed`. Không gian Hausdorff là `T2Space`. Các sự kiện của @sec:tcpt-hausdorff là `IsClosed.isCompact`, `IsCompact.isClosed`, `IsCompact.image` và `Continuous.homeoOfEquivCompactToT2`, và tích hữu hạn dùng `IsCompact.prod`. Mathlib có `SeqCompactSpace` và `LocallyCompactSpace`, và compact hóa một điểm là `OnePoint`. Ánh xạ riêng của nó là `IsProperMap`. Mathlib định nghĩa chúng là các ánh xạ liên tục vẫn còn đóng sau khi nhân với mỗi không gian, và `isProperMap_iff_isClosedMap_and_compact_fibers` cùng `isProperMap_iff_isCompact_preimage` nối định nghĩa này với định nghĩa của ta [@mathlib2026].
