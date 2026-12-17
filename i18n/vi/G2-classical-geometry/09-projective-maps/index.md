---
title: Ánh xạ xạ ảnh, tỉ số kép và định lý cơ bản
source: content/G2-classical-geometry/09-projective-maps/index.md
source_hash: "007f2904"
translator: agent
reviewed_by: ""
---

Hãy chụp ảnh một sàn nhà lát gạch, như trong @fig:pmap-opening. Các viên gạch vuông trở thành những hình bốn cạnh có kích thước khác nhau, và không độ dài hay góc nào của sàn còn được giữ lại. Tuy vậy, đường thẳng vẫn là đường thẳng, và một điểm nằm trên một đường thẳng vẫn nằm trên đường thẳng đó. Một ánh xạ của mặt phẳng xạ ảnh mang sàn nhà lên bức ảnh. Nó được xác định bởi ảnh của bốn góc, nên bốn điểm trong bức ảnh là đủ để khôi phục toàn bộ sàn nhà.

::: figure fig:pmap-opening {fig=g2-pmap-opening width=0.9}
Một bức ảnh chụp sàn nhà gồm $4 \times 3$ viên gạch vuông, và chính sàn nhà. Một ánh xạ xạ ảnh mang sàn nhà lên bức ảnh. Nó được xác định bởi bốn góc, và nó biến viên gạch tô đậm thành viên gạch tô đậm.
:::

Chương này nghiên cứu các ánh xạ đó. Chúng đến từ các ma trận khả nghịch, và chúng tạo thành nhóm tuyến tính xạ ảnh. Bốn điểm ở vị trí tổng quát xác định một ánh xạ của mặt phẳng, và trên các số thực mọi song ánh giữ nguyên đường thẳng đều là một ánh xạ như vậy. Độ dài và tỉ số độ dài bị mất, nhưng một số của bốn điểm trên một đường thẳng vẫn còn: tỉ số kép. Nhờ nó, ta so sánh các điểm trên những đường thẳng khác nhau, và ta dựng các đường cônic từ các đường thẳng. Mục cuối chứng minh định lý Pascal về sáu điểm của một đường cônic, và định lý đối ngẫu của nó, định lý Brianchon.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm ma trận của ánh xạ xạ ảnh biến bốn điểm cho trước thành bốn điểm cho trước;
- giải thích vì sao một ma trận và các bội khác không của nó cho cùng một ánh xạ, và mô tả $\mathrm{PGL}_3(F)$;
- phát biểu và dùng định lý cơ bản cho các song ánh của $\mathbb{RP}^2$ giữ nguyên đường thẳng;
- tính một tỉ số kép, liệt kê sáu giá trị của nó dưới các hoán vị, và dựng điểm điều hòa thứ tư bằng thước kẻ;
- viết một ánh xạ xạ ảnh giữa hai đường thẳng thành tích của các phép phối cảnh;
- đưa một đường cônic thực có một điểm về dạng chuẩn $xz = y^2$, và tham số hóa nó bằng một đường thẳng;
- tìm đường đối cực của một điểm, và chứng minh các định lý Pascal và Brianchon;
- nắn thẳng một mặt phẳng được chụp ảnh bằng chương trình, và kiểm tra định lý Pascal trên mọi lục giác của một đường cônic nhỏ.

## Kiến thức cần có

Từ Chương 8, bạn cần mặt phẳng xạ ảnh $\mathbf{P}^2(F)$, tọa độ thuần nhất, đường thẳng nối và giao điểm bằng tích có hướng (@thm:rpp-join-meet), bản đồ afin (@def:rpp-affine-chart) và đối ngẫu (@sec:rpp-duality). Từ Chương 5, bạn cần ánh xạ afin và định lý cơ bản của hình học afin (@thm:afg-fundamental). Từ A2, bạn cần dạng toàn phương và luật quán tính Sylvester (@thm:form-sylvester). Từ A3, bạn cần tác động nhóm (@def:act-action) và định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism).
