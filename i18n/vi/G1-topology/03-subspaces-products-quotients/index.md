---
title: Không gian con, tích và thương
source: content/G1-topology/03-subspaces-products-quotients/index.md
source_hash: "8c01b675"
translator: agent
reviewed_by: ""
---

Lấy một tờ giấy hình vuông và dán cạnh trên của nó vào cạnh dưới: ta được một cái ống. Rồi uốn cong cái ống và dán hai đường tròn ở hai đầu của nó: ta được mặt của một chiếc nhẫn, tức mặt xuyến. Tôpô học làm cho điều này chính xác. Hình vuông đã dán là một tập các lớp điểm, và nó nhận tôpô mịn nhất để ánh xạ gửi mỗi điểm vào lớp của nó là liên tục. @fig:spq-opening vẽ hình vuông và mặt xuyến.

::: figure fig:spq-opening {fig=g1-spq-opening width=1}
(a) Một hình vuông với các cạnh được đánh dấu: hai cạnh $a$ được dán sao cho các mũi tên của chúng khớp nhau, và hai cạnh $b$ cũng vậy. (b) Kết quả là mặt xuyến. Cạnh $a$ trở thành một đường tròn quanh lỗ, và cạnh $b$ trở thành một đường tròn quanh ống.
:::

Chương này dựng các không gian mới từ các không gian cũ theo ba cách. Một tập con của một không gian là một không gian, với các vết của các tập mở. Một tích của các không gian là một không gian, với tôpô thô nhất làm cho các phép chiếu liên tục. Một thương của một không gian theo một quan hệ tương đương là một không gian, với tôpô mịn nhất làm cho ánh xạ thương liên tục. Đây là các tôpô đầu và tôpô cuối của Chương 2, và mỗi tôpô có một tính chất phổ dụng cho biết ánh xạ nào vào nó hay ra khỏi nó là liên tục.

Với các thương, ta dán các không gian. Mặt xuyến, dải Möbius, chai Klein và mặt phẳng xạ ảnh đều đến từ một hình vuông. Một hình tròn có biên bị co về một điểm là một mặt cầu, và hai đường tròn nối với nhau tại một điểm tạo thành hình số tám. Chương kết thúc với các nhóm tôpô, tác động lên các không gian, và với các không gian quỹ đạo của các tác động này.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các tập mở và các tập đóng của một không gian con, và dùng tính chất phổ dụng của tôpô con;
- mô tả tôpô tích và tôpô hộp bằng cơ sở, và quyết định khi nào một ánh xạ vào một tích là liên tục;
- mô tả tôpô thương, chứng minh rằng một ánh xạ là ánh xạ thương, và dùng tính chất phổ dụng của thương;
- dựng mặt xuyến, dải Möbius, chai Klein, mặt phẳng xạ ảnh, tổng nêm, nón và phép treo bằng cách dán;
- đưa ra các ví dụ về nhóm tôpô và về không gian quỹ đạo.

## Kiến thức cần có

Từ Chương 1 bạn cần tôpô, tập đóng, bao đóng, lân cận, sự hội tụ và cơ sở (@def:tsp-topology, @def:tsp-closed, @def:tsp-closure, @def:tsp-neighbourhood, @def:tsp-convergence, @def:tsp-basis, @thm:tsp-basis-criterion). Từ Chương 2 bạn cần ánh xạ liên tục, phép đồng phôi, phép nhúng, ánh xạ mở và ánh xạ đóng, và tôpô đầu và tôpô cuối (@def:tmap-continuous, @def:tmap-homeomorphism, @def:tmap-embedding, @def:tmap-open-map, @thm:tmap-initial-universal, @thm:tmap-final-universal). Từ F1 bạn cần quan hệ tương đương và tập thương (@def:quotient-set). Từ N3 bạn cần các tập mở của một không gian con mêtric, các mêtric tích và các tập compact của $\mathbb{R}^n$ (@prop:mtop-relatively-open, @def:ms-product-metric, @thm:cpt-heine-borel).
