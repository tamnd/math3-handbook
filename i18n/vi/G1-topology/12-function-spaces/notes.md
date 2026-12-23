---
title: Ghi chú
source: content/G1-topology/12-function-spaces/notes.md
source_hash: "c7a72ac7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Giulio Ascoli năm 1884 và Cesare Arzelà năm 1895 nghiên cứu các họ đường cong trên một khoảng, và tìm ra điều kiện về sau trở thành tính đồng liên tục [@ascoli1884; @arzela1895]. Định lý của họ là một phát biểu về dãy, còn các tôpô của chương này ra đời muộn hơn. Luận án năm 1899 của René Baire nghiên cứu giới hạn từng điểm của các hàm liên tục [@baire1899]. Đó là dấu hiệu đầu tiên cho thấy hội tụ điểm cần nhiều hơn dãy.

Ralph Fox đưa ra tôpô compact-mở trong một bài báo ngắn năm 1945 [@fox1945]. Ông tìm một tôpô trên không gian ánh xạ sao cho đồng luân và đường đi là một, như trong @prop:fsp-homotopy-paths. Tôpô compact-mở dùng được khi miền xác định compact địa phương, và Witold Hurewicz đã hỏi ông về các miền xác định khác. Fox chứng minh rằng khi miền xác định là một không gian mêtric khả li, không tôpô nào dùng được trừ khi miền đó compact địa phương. Năm 1946, Richard Arens nghiên cứu cùng tôpô này dưới tên $k$-tôpô [@arens1946]. Ông chứng minh rằng với một không gian compact địa phương, đó là tôpô thô nhất làm cho phép lấy giá trị liên tục (@exr:fsp-arens-paper). Từ “curry” đến từ tên nhà lôgic học Haskell Curry, người dùng các ánh xạ mỗi lần một biến trong lôgic tổ hợp.

## Đi tiếp từ đây

G5 xây dựng nhóm cơ bản từ các lớp đồng luân của các vòng, và @prop:fsp-homotopy-paths cho phép xem một đồng luân giữa các vòng như một đường đi trong một không gian vòng. Luật mũ không đúng với một số không gian không compact địa phương. Vì thế tôpô đại số thường làm việc với các không gian sinh bởi tập compact. Với các không gian này, một tích cải biên và một tôpô compact-mở cải biên làm cho luật mũ đúng với mọi không gian. N7 dùng $C(K)$ với chuẩn sup làm ví dụ đầu tiên của không gian Banach, và định lý Ascoli cho các tập compact của nó và các toán tử compact của phương trình tích phân. F6 đọc luật mũ $C(X \times Y, Z) \cong C(X, C(Y, Z))$ như một cặp hàm tử liên hợp, và một phạm trù mà luật này đúng với mọi vật là một phạm trù đóng Descartes.

## Sách khác

Munkres trình bày hội tụ điểm và hội tụ compact, tôpô compact-mở và định lý Ascoli trong các Mục 45 đến 47 của Chương 7 [@munkres2000]. Engelking trình bày tôpô hội tụ điểm ở Mục 2.6 và tôpô compact-mở ở Mục 3.4, cùng với luật mũ và định lý Ascoli [@engelking1989]. Trong Mathlib, kiểu `C(X, Y)` có tôpô compact-mở `ContinuousMap.compactOpen`, và khi không gian đích là không gian mêtric, tôpô hội tụ compact là `ContinuousMap.compactConvergenceUniformSpace` [@mathlib2026]. Phép lấy giá trị là `continuous_eval`, hai nửa của luật mũ là `ContinuousMap.curry` và `ContinuousMap.uncurry`, và `Homeomorph.curry` là phép đồng phôi của luật mũ khi cả $X$ và $Y$ đều compact địa phương. Đồng luân là `ContinuousMap.Homotopy`, và định lý của Mục 5 có dạng `ArzelaAscoli.isCompact_closure_of_isClosedEmbedding` và `BoundedContinuousFunction.arzela_ascoli`.
