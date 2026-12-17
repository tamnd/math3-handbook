---
title: "Tọa độ cực và đường cong trong tọa độ cực"
source: content/S24-precalculus/07-polar-curves/index.md
source_hash: "bb629577"
translator: agent
reviewed_by: ""
---

Một đĩa than quay $33\frac{1}{3}$ vòng mỗi phút, và một mặt đĩa phát trong 20 phút. Kim đọc bắt đầu ở rãnh cách tâm 146 mm và kết thúc ở rãnh cách tâm 60 mm. Rãnh đĩa là đường cong gì? Các vòng kề nhau của nó cách nhau bao xa? Và nó dài bao nhiêu, nếu ta có thể kéo thẳng nó ra?

@fig:plr-opening gợi ý một cách mô tả rãnh đĩa. Các điểm của nó không dễ cho bằng $x$ và $y$, nhưng mỗi điểm ở một khoảng cách nào đó tới tâm theo một hướng nào đó, và khoảng cách thay đổi đều đặn khi hướng quay. Khoảng cách và hướng là tọa độ cực của một điểm. Trong tọa độ cực, rãnh đĩa có phương trình $r = a\theta$, và nhiều đường cong khác có phương trình ngắn gọn: các đường tròn đi qua tâm, các hình trái tim, các bông hoa ba cánh hay tám cánh, và quỹ đạo của các hành tinh. Ở cuối @sec:plr-curves ta trả lời cả ba câu hỏi về đĩa than. Các vòng cách nhau khoảng 0.13 mm, và rãnh dài khoảng 431 mét.

::: figure fig:plr-opening {fig=s24-plr-opening width=0.45}
Một rãnh quay quanh tâm $O$ trong khi đi vào trong với tốc độ đều, chỉ vẽ năm vòng. Điểm $P$ được cho bởi khoảng cách $r$ tới $O$ và góc $\theta$ của tia $OP$. Trên mỗi tia xuất phát từ $O$, các vòng cách đều nhau.
:::

::: note {for=teachers}
@sec:plr-coordinates chuyển đổi tọa độ bằng acgumen của S23. @sec:plr-negative-radius cho phép bán kính âm và đặt quy tắc: một điểm nằm trên một đường cong khi một trong các tên của nó thỏa mãn phương trình. @sec:plr-roses đếm số cánh của một đường hoa hồng và tìm diện tích của chúng từ tổng các hình quạt. @sec:plr-conics đặt tiêu điểm của một đường cônic tại cực. Các lỗi thường gặp là biểu diễn một bán kính âm trên tia ứng với $\theta$, và lấy $\theta = \arctan\frac{y}{x}$ trong mọi góc phần tư.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. chuyển đổi giữa tọa độ cực và tọa độ Descartes, và tìm khoảng cách giữa hai điểm cho bằng tọa độ cực;
2. liệt kê mọi tên cực của một điểm, kể cả với bán kính âm, và xác định một điểm có nằm trên một đường cong trong tọa độ cực hay không;
3. viết lại phương trình của đường tròn và đường thẳng dưới dạng cực và ngược lại, và quay một đường cong trong tọa độ cực quanh cực;
4. phác họa các đường xoắn ốc, đường hình tim, đường ốc sên và đường hoa hồng từ một bảng giá trị và từ các tính đối xứng của chúng, và đếm số cánh của một đường hoa hồng;
5. tính diện tích của một cánh hoa từ tổng các hình quạt mỏng;
6. viết một đường cônic có một tiêu điểm tại cực dưới dạng $r = \frac{ep}{1 - e\cos\theta}$, đọc ra loại và các đỉnh của nó, và áp dụng vào quỹ đạo.

## Kiến thức cần có

Từ S12, bạn cần [[distance-formula|công thức khoảng cách]] và [[equation-of-circle|phương trình đường tròn]]. Từ S19, bạn cần [[radian|radian]], [[unit-circle|đường tròn đơn vị]], [[trigonometric-function|sin và côsin của một số thực]], [[pythagorean-identity|hằng đẳng thức Pythagore]], [[addition-formulas|công thức cộng]], [[double-angle-formulas|công thức nhân đôi]] và [[law-of-cosines|định lý côsin]]. Bạn cũng cần @prop:uci-point về tọa độ của một điểm ở một khoảng cách và một góc cho trước, và @prop:rad-arc-sector về diện tích hình quạt. Từ S23, bạn cần [[modulus|môđun]], [[argument|acgumen]] và [[polar-form|dạng lượng giác]] của một số phức, phép thử bằng tích vô hướng @cor:dot-perpendicular, và các tổng côsin của @thm:moivre-cos-sum. Từ sách này, bạn cần [[parametric-curve|đường cong tham số]] của @sec:pmc-motion và đường hình tim của @exr:pmc-cardioid, đường elip và đường hypebol của @sec:con-ellipse và @sec:con-hyperbola, cùng tiêu điểm, đường chuẩn và tâm sai của @sec:fdx-eccentricity.
