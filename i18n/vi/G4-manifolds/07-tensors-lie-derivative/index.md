---
title: Tensor, mêtric Riemann và đạo hàm Lie
source: content/G4-manifolds/07-tensors-lie-derivative/index.md
source_hash: "6b20d8f5"
translator: agent
reviewed_by: ""
---

Một đa tạp trơn có các vectơ tiếp xúc, nhưng không có độ dài. Mặt xuyến của Chương 1 có thể là bề mặt của một chiếc nhẫn trong $\mathbb{R}^3$, hoặc là hình vuông với các cạnh đối diện được dán lại, và hai mặt này vi phôi với nhau, nhưng chúng đo độ dài theo những cách khác nhau. Để đo đạc, ta phải chọn một tích trong trên mỗi không gian tiếp xúc, và cho nó thay đổi trơn theo điểm. Lựa chọn này là một mêtric Riemann. @fig:tlie-opening vẽ ba mêtric thông qua các đường tròn đơn vị của chúng: một đường tròn nhỏ có bán kính cố định quanh một điểm, khi nhìn trong một bản đồ, là một elip có hình dạng phụ thuộc vào điểm.

::: figure fig:tlie-opening {fig=g4-tlie-opening width=1.0}
Các đường tròn có cùng bán kính nhỏ $\rho = 0.3$ của ba mêtric, vẽ trong các bản đồ. (a) Mặt cầu tròn trong bản đồ chiếu nổi: các đường tròn lớn dần khi ra xa gốc tọa độ, vì mêtric $4(du^2 + dv^2)/(1 + u^2 + v^2)^2$ co lại ở đó. (b) Xuyến dẹt, tức hình vuông với các cạnh đối diện được dán lại: mọi đường tròn đều bằng nhau. (c) Mặt xuyến tròn xoay với $a = 2$ và $b = 0.75$, theo các góc $(u, v)$: các đường tròn gần với các elip. Chúng rộng nhất theo $u$ ở phía trong của chiếc nhẫn, hàng giữa $v = \pi$, nơi $a + b\cos v$ nhỏ.
:::

Một tích trong trên $T_pM$ là một dạng song tuyến tính, tức một hàm của hai vectơ tiếp xúc. Các dạng song tuyến tính trên các không gian tiếp xúc là các tensor hiệp biến, và chương bắt đầu với chúng. Một trường đối vectơ nhận một vectơ tiếp xúc tại mỗi điểm. Vi phân $df$ của một hàm là ví dụ đầu tiên. Dạng góc $d\theta$ trên mặt phẳng bỏ đi gốc tọa độ là một trường đối vectơ không phải là vi phân của bất kỳ hàm nào trên tập đó. Các $k$-tensor hiệp biến nhận $k$ vectơ, và chúng tạo thành các phân thớ vectơ trên $M$, được dựng từ phân thớ đối tiếp xúc như trong Chương 6.

Một mêtric Riemann là một trường $2$-tensor đối xứng, xác định dương. Với nó, ta đo độ dài của các đường cong, và độ dài ngắn nhất giữa hai điểm là một khoảng cách trên $M$. Khoảng cách này cho lại tôpô của $M$. Mọi đa tạp đều có một mêtric, nhờ một phân hoạch đơn vị, nên mọi đa tạp đều khả mêtric. Một mêtric còn biến vi phân của một hàm thành một trường vectơ, gọi là gradient của hàm đó.

Nửa sau của chương lấy đạo hàm các trường tensor dọc theo một trường vectơ $X$. Dòng của $X$ di chuyển một trường tensor, và tốc độ thay đổi của nó tại thời điểm $0$ là đạo hàm Lie. Trên các trường vectơ, nó là móc Lie của Chương 5. Một trường có dòng giữ nguyên mêtric là một trường Killing. Mặt phẳng có ba trường Killing độc lập, mặt cầu tròn có ba, xuyến dẹt có hai và mặt xuyến tròn xoay có một. Vậy các trường Killing phát hiện một tính đối xứng mà các bản đồ không thấy được.

## Mục tiêu

Sau chương này, bạn có thể:

- làm việc với các trường đối vectơ, tích phân đường và kéo lùi của chúng, và chỉ ra rằng dạng góc không phải là vi phân của một hàm;
- viết các trường tensor hiệp biến trong tọa độ, và đổi các thành phần của chúng từ một bản đồ sang một bản đồ khác;
- tính các mêtric cảm sinh trên các đa tạp con của $\mathbb{R}^N$, chẳng hạn mêtric tròn của $S^2$ trong bản đồ chiếu nổi và các mêtric của hai mặt xuyến;
- chứng minh rằng mọi đa tạp đều có một mêtric Riemann, và khoảng cách Riemann cho lại tôpô của đa tạp;
- nâng và hạ chỉ số bằng một mêtric, và tính gradient trên các đa tạp Riemann;
- tính đạo hàm Lie của các hàm, trường vectơ và trường tensor, từ dòng và từ các công thức;
- tìm các trường Killing của mặt phẳng, mặt cầu và hai mặt xuyến;
- tính độ dài của các đường cong bằng công thức Simpson, và đạo hàm Lie của một mêtric bằng một chương trình.

## Kiến thức cần có

Từ Chương 2, bạn cần vi phân, các không gian đối tiếp xúc và phân thớ đối tiếp xúc (@def:tgt-differential, @def:tgt-cotangent-space, @def:tgt-cotangent-bundle), cùng các công thức @eq:tgt-df-coordinates và @eq:tgt-covector-change. Từ Chương 3, bạn cần đa tạp con nhúng (@def:sie-embedded-submanifold) và phép dìm (@def:sie-immersion). Từ Chương 4, bạn cần phân hoạch đơn vị (@thm:pou-partition-exists). Từ Chương 5, bạn cần trường vectơ, dòng, móc Lie và đạo hàm của một trường dọc theo một dòng (@def:vff-vector-field, @thm:vff-fundamental-flows, @def:vff-lie-bracket, @prop:vff-lie-derivative). Từ Chương 6, bạn cần phân thớ vectơ, lát cắt và các phép dựng của @sec:vbd-constructions (@def:vbd-vector-bundle, @def:vbd-section). Từ A2, bạn cần [[bilinear-form|dạng song tuyến tính]], [[dual-space|không gian đối ngẫu]] và [[tensor-product|tích tensor]] (@def:form-bilinear, @def:tp-tensor-product). Từ N2, bạn cần [[line-integral|tích phân đường]] và [[angle-field|trường góc]] (@def:line-integral-vector, @def:angle-field). Từ G1, bạn cần [[metrizable-space|không gian khả mêtric]] (@def:metz-metrizable).
