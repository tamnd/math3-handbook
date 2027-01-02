---
title: "Mặt phẳng không Desargues"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/index.md
source_hash: "7d6504a8"
translator: agent
reviewed_by: ""
---

Lấy chín phần tử của trường $\mathbb{F}_9$ và giữ nguyên phép cộng của chúng. Thay đổi phép nhân tại một chỗ: nếu $a$ không phải là bình phương, đặt $a \circ b = a b^3$. Phép nhân mới vẫn có phần tử đơn vị và các phần tử nghịch đảo, và vẫn phân phối từ bên trái. Khi đó các đường thẳng $y = m \circ x + b$ cho một mặt phẳng xạ ảnh có $91$ điểm. Trong @fig:ndpl-nine, hai tam giác của mặt phẳng này phối cảnh từ một điểm, và ba điểm chung của các cạnh của hai tam giác không cùng nằm trên một đường thẳng.

::: figure fig:ndpl-nine {fig=g25-ndpl-nine width=0.9}
Một hình Desargues trong mặt phẳng cấp $9$ của Mục 6.1. Các tam giác $A_0 A_1 A_2$ và $B_0 B_1 B_2$ phối cảnh từ $C = (0, 0)$. Các cạnh cắt nhau tại $X$, $Y$ và $Z$. Đường thẳng $XZ$ là $y = i \circ x + 1$, và đường thẳng này không đi qua $Y = (2 + i, 1)$. Hình vẽ là một sơ đồ: một đường thẳng của mặt phẳng này là một tập gồm $10$ điểm, và tọa độ của mọi điểm có trong Mục 6.1.
:::

Chương 2 đã chứng minh rằng một mặt phẳng trong đó hình này luôn khép lại là mặt phẳng trên một vành chia. Chương này xét các mặt phẳng khác. Có rất nhiều mặt phẳng như vậy, và các ví dụ đầu tiên là hữu hạn. Mỗi mặt phẳng có tọa độ theo một nghĩa yếu hơn: một tập $R$ với một phép toán $T$ ba biến, trong đó đường thẳng $y = m x + b$ trở thành $y = T(m, x, b)$. Các luật mà $T$ thỏa mô tả mặt phẳng có những phép cộng tuyến có tâm nào.

Ta dựng bốn loại mặt phẳng. Các mặt phẳng tịnh tiến đến từ một phép nhân chỉ phân phối từ một phía, hoặc từ một tập các không gian con của một không gian vectơ. Các mặt phẳng Hall xuất hiện từ một mặt phẳng trên một trường khi ta lật một regulus. Các mặt phẳng Hughes cấp $q^2$ chứa $\mathbf{P}^2(\mathbb{F}_q)$ làm một mặt phẳng con Baer, và các mặt phẳng này dùng gần trường theo một cách khác. Mặt phẳng trên các số octonion có mọi phép elation, nhưng định lý Desargues vẫn không đúng trong mặt phẳng đó. Cuối chương, một bản đồ xếp các mặt phẳng theo các phép cộng tuyến có tâm của từng mặt phẳng.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm phép toán tam phân $T$ của một mặt phẳng từ bốn điểm, và dựng một mặt phẳng từ mỗi vành tam phân phẳng;
- quyết định từ các luật của một tựa thể xem mặt phẳng của tựa thể đó có các phép tịnh tiến, các phép trượt, các phép vị tự xạ ảnh có tâm là gốc tọa độ, và hình Desargues hay không;
- chuyển qua lại giữa các mặt phẳng tịnh tiến và các khung trải của một không gian vectơ, và tính hạt nhân;
- lật một regulus của khung trải của trường và chứng minh rằng mặt phẳng mới cấp $q^2$ không phải là mặt phẳng Desargues với $q \ge 3$;
- dựng mặt phẳng Hughes cấp $9$ và tìm trong mặt phẳng đó một hình Desargues không khép lại;
- nhân các số octonion, và chứng minh rằng mặt phẳng trên một vành chia thay phiên có mọi phép elation;
- đặt một mặt phẳng vào bản đồ của Lenz và Barlotti theo các phép cộng tuyến có tâm của mặt phẳng đó.

## Kiến thức cần có

Từ Chương 1, chương này dùng các tiên đề P1 đến P3, các phép cộng tuyến có tâm (@def:plax-central, @thm:plax-axis-centre, @prop:plax-determined), các mặt phẳng con và các mặt phẳng con Baer (@def:plax-subplane, @def:plax-baer) và mặt phẳng Moulton (@thm:plax-moulton). Từ Chương 2, chương dùng tính $(C, l)$-bắc cầu (@def:dsrg-transitive, @thm:dsrg-baer, @cor:dsrg-all), [[kernel-of-translations|hạt nhân của nhóm phép tịnh tiến]] (@lem:dsrg-translations, @def:dsrg-kernel, @lem:dsrg-kernel) và tọa độ của một mặt phẳng Desargues (@thm:dsrg-coordinates, @thm:dsrg-desargues, @prop:dsrg-fano). Từ Chương 3, chương dùng các khung trải (@def:vebl-spread, @ex:vebl-f4-spread). Từ Chương 5, chương dùng định lý Singer (@thm:fnpl-singer) và số điểm bất động và số đường thẳng bất động (@cor:fnpl-orbits). Từ G2, chương dùng bổ sung xạ ảnh của một mặt phẳng afin (@thm:rpp-affine-completion). Từ A5, chương dùng nhóm cyclic $\mathbb{F}_q^\times$ và các trường con của một trường hữu hạn (@prop:ffld-generators, @thm:ffld-subfields). Từ A6, chương dùng các đại số quaternion (@def:csa-quaternion-algebra, @prop:csa-quaternion-norm) và định lý Wedderburn về các vành chia hữu hạn (@thm:csa-little-wedderburn).
