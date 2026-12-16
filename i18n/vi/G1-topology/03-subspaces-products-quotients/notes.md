---
title: Ghi chú
source: content/G1-topology/03-subspaces-products-quotients/notes.md
source_hash: "8139f375"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dải Möbius có trước tôpô đại cương. Johann Benedict Listing mô tả một dải chỉ có một mặt trong một bài báo năm 1862 về việc kiểm kê các phức hợp không gian [@listing1862]. August Ferdinand Möbius mô tả cùng mặt đó trong một bài báo năm 1865 về thể tích của các khối đa diện [@mobius1865]. Cả hai đều tìm ra nó bằng cách dán hai đầu của một dải băng sau khi xoắn nửa vòng, cách dán của @fig:spq-gluing-words (d).

Tích của vô hạn không gian đến muộn hơn. Năm 1930, Andrey Tychonoff lấy tích của một họ bất kỳ các bản sao của đoạn đóng $[0, 1]$. Ông cho nó tôpô trong đó một tập mở cơ sở ràng buộc hữu hạn tọa độ, và chứng minh rằng một tích như thế là compact [@tychonoff1930]. Ông dùng các khối lập phương này để chứng tỏ rằng mỗi không gian chính quy hoàn toàn nhúng được vào một không gian compact. Đây là tôpô tích của @def:spq-product, và @exr:spq-tychonoff cho thấy vì sao tôpô hộp không dùng được. Chương 9 chứng minh định lý của ông cho một tích bất kỳ của các không gian compact.

## Đi tiếp từ đây

Các Chương 4 và 5 hỏi những tính chất nào truyền sang không gian con, tích và thương. Tính liên thông truyền sang tích và thương, và tính compact truyền sang không gian con đóng, tích và thương. Tính Hausdorff truyền sang không gian con và tích nhưng không truyền sang thương, như đường thẳng có hai gốc cho thấy. Chương 6 so sánh các tính chất này cho mặt phẳng Sorgenfrey, tích của hai đường thẳng Sorgenfrey. Chương 7 nhúng các không gian vào các khối lập phương $[0, 1]^S$, như Tychonoff đã làm, và Chương 9 chứng minh rằng các khối lập phương này compact. Chương 10 xác định những tích nào của các không gian mêtric là khả mêtric.

## Sách khác

[@munkres2000, Chapters 2 and 3] trình bày tôpô con, tôpô tích, tôpô hộp và tôpô thương ở mức của chương này, với nhiều ví dụ về ánh xạ thương và nhóm tôpô. Mathlib cho một kiểu con tôpô con, `instTopologicalSpaceSubtype`, và cho một kiểu tích `∀ i, X i` tôpô tích, với `continuous_pi_iff` cho tính chất phổ dụng của nó và `isOpenMap_eval` cho các phép chiếu. Một thương `Quot r` hay `Quotient s` có tôpô thương, với `continuous_quot_mk`, và các ánh xạ thương là `Topology.IsQuotientMap`. Các nhóm tôpô là `IsTopologicalGroup`, và không gian quỹ đạo của một tác động là `MulAction.orbitRel.Quotient` [@mathlib2026].
