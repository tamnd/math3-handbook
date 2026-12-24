---
title: "Nhóm lớp ánh xạ"
source: content/G17-geometric-group-theory/10-mapping-class-groups/index.md
source_hash: "a9be1aa0"
translator: agent
reviewed_by: ""
---

Hãy cắt một chiếc đai dọc theo đường giữa của nó, xoay một nửa đúng một vòng, rồi dán lại. Mỗi điểm của các mép trở về chỗ cũ, nhưng một đường vẽ ngang qua chiếc đai bây giờ chạy một vòng quanh nó (@fig:mcgs-opening). Bạn có thể đưa đường này về như cũ bằng cách trượt các điểm của chiếc đai, trong khi các mép vẫn cố định không?

::: figure fig:mcgs-opening {fig=g17-mcgs-opening width=1.0}
Một hình vành khăn với ba đoạn thẳng từ đường tròn trong đến đường tròn ngoài, và ảnh của chúng dưới một phép xoắn. Ai đi dọc theo một đoạn thẳng thì rẽ trái tại đường tròn tô màu ở giữa, đi một vòng, rồi đi tiếp.
:::

Câu trả lời là không, và một số nguyên chứng tỏ điều đó. Với một mặt bất kỳ, các phép đồng phôi tạo thành một nhóm nếu ta coi hai phép đồng phôi là bằng nhau khi có thể di chuyển phép này thành phép kia. Đây là nhóm lớp ánh xạ. Với mặt xuyến, nó là $\mathrm{SL}(2, \mathbb{Z})$. Với giống lớn hơn, ta nghiên cứu các phần tử qua tác động của chúng lên các đường cong.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm số giao điểm mà hai đường cong trên một mặt không thể tránh;
- tính toán với các phép xoắn Dehn, dưới dạng ánh xạ, từ và ma trận;
- chứng minh rằng hữu hạn phép xoắn sinh ra nhóm này;
- chứng tỏ rằng một đồ thị gồm các cung là hyperbolic;
- quyết định qua vết xem một lớp ánh xạ của mặt xuyến làm gì.

## Kiến thức cần có

Từ Chương 1, bạn cần các nhóm ma trận nguyên (@prop:wmet-integer-matrices). Từ Chương 4, bạn cần các không gian hyperbolic (@def:hypg-hyperbolic), bổ đề bóng bàn (@lem:hypg-ping-pong) và @cor:hypg-no-plane. Từ Chương 6, bạn cần cấu trúc của $\mathrm{SL}(2, \mathbb{Z})$ (@thm:bsth-sl2). Từ G5, ta dùng các không gian phủ (@thm:covr-lifting-criterion, @thm:covr-universal), phân loại các mặt đóng (@cor:cw-distinct-surfaces) và đồng điều bậc nhất (@thm:shom-hurewicz).

Tích của các ánh xạ được đọc từ phải sang trái: $fg$ nghĩa là trước hết $g$, sau đó $f$. Mọi mặt đều có định hướng, và trong các hình vẽ, định hướng là định hướng của trang giấy. Các đường cong đều thuần (tame): gần mỗi điểm của nó, một đường cong trông như một đường thẳng, và gần một giao điểm, hai đường cong trông như hai đường thẳng.
