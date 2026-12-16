---
title: Ghi chú
source: content/G1-topology/02-maps-and-homeomorphisms/notes.md
source_hash: "be618660"
translator: agent
reviewed_by: ""
---

## Lịch sử

Từ ngữ có trước khái niệm. Henri Poincaré đặt ra chữ “homéomorphisme” trong bài báo Analysis situs năm 1895 [@poincare1895], nhưng các ánh xạ của ông phải có đạo hàm liên tục, nên chúng gần với cái mà ngày nay ta gọi là vi phôi [@moore2007]. Maurice Fréchet định nghĩa tính liên tục trên các không gian trừu tượng của ông trong luận án năm 1906 [@frechet1906], qua các dãy: một ánh xạ là liên tục khi nó giữ nguyên giới hạn, tức là điều kiện của @prop:tmap-sequential. Năm 1910 ông gọi hai tập là đồng phôi khi có một song ánh liên tục theo cả hai chiều nối chúng [@frechet1910], lần đầu tiên khái niệm hiện đại được dùng ra ngoài không gian Euclid.

Felix Hausdorff định nghĩa tính liên tục giữa các không gian tôpô trong cuốn sách năm 1914 của ông [@hausdorff1914]. Các không gian của ông được cho bởi các lân cận, nên định nghĩa của ông là tính liên tục tại một điểm theo dạng của @def:tmap-continuous-at. Sau đó ông chứng minh rằng một ánh xạ liên tục tại mỗi điểm đúng khi nghịch ảnh của mỗi tập mở là tập mở, và đúng khi nghịch ảnh của mỗi tập đóng là tập đóng (@thm:tmap-equivalent-forms). Ông không dùng chữ phép đồng phôi trong cuốn sách đó; chữ này đi vào lần xuất bản thứ hai năm 1927 của ông, cùng với chữ “song liên tục” của Fréchet [@moore2007]. @ex:tmap-cocountable cho thấy vì sao dạng qua dãy phải nhường chỗ cho dạng qua tập mở.

## Đi tiếp từ đây

Chương 3 dựng các không gian con, các tích và các thương như những tôpô đầu và tôpô cuối, và chứng minh rằng một ánh xạ liên tục vào một tích là một họ các ánh xạ liên tục vào các nhân tử. Chương 4 và Chương 5 chứng minh rằng ánh xạ liên tục giữ nguyên tính liên thông và tính compact, và rằng một song ánh liên tục từ một không gian compact lên một không gian Hausdorff là một phép đồng phôi. Chương 6 tìm những không gian mà trong đó các dãy quyết định được tính liên tục, và Chương 8 thay các dãy bằng các lưới và các bộ lọc, những thứ quyết định được tính liên tục trong mọi không gian. Chương 12 đặt một tôpô lên tập các ánh xạ liên tục giữa hai không gian.

## Sách khác

[@munkres2000, Chapter 2] trình bày ánh xạ liên tục, phép đồng phôi và bổ đề dán ở mức của chương này. Mathlib phát biểu tính liên tục là `Continuous`, với `continuous_def` cho dạng qua tập mở, `continuous_iff_isClosed` cho tập đóng và `continuous_iff_continuousAt` cho tính liên tục tại mỗi điểm. Phép đồng phôi là `Homeomorph`, phép nhúng là `Topology.IsEmbedding`, còn ánh xạ mở và ánh xạ đóng là `IsOpenMap` và `IsClosedMap`. Tôpô đầu và tôpô cuối của một ánh xạ là `TopologicalSpace.induced` và `TopologicalSpace.coinduced`, và một họ ánh xạ được xử lý bằng cách lấy infimum hay supremum của các tôpô này trên các ánh xạ [@mathlib2026].
