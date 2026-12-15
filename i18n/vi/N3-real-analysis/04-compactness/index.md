---
title: Tính compact
source: content/N3-real-analysis/04-compactness/index.md
source_hash: "781def0e"
translator: agent
reviewed_by: ""
---

Trong N1, một hàm liên tục trên một khoảng đóng bị chặn $[a, b]$ có một giá trị lớn nhất, và nó liên tục đều. Cả hai chứng minh đều lấy một dãy trong $[a, b]$ và chuyển sang một dãy con hội tụ, theo định lý Bolzano và Weierstrass (@thm:bolzano-weierstrass). Trên một khoảng mở, hay trên toàn bộ $\mathbb{R}$, cả hai kết quả đều không còn đúng. Vậy khoảng $[a, b]$ có một tính chất mà $(a, b)$ và $\mathbb{R}$ không có, và chương này đặt tên cho nó và nghiên cứu nó trong mỗi không gian mêtric.

::: figure fig:cpt-opening {fig=n3-cpt-opening width=1}
Một phủ mở của $[0, 1]$ và một phủ con hữu hạn. Mỗi điểm $x$ của $[0, 1]$ được gán một khoảng mở quanh nó, rộng dần về bên phải, và một số khoảng mẫu được vẽ màu xám. Mười hai trong số các khoảng, vẽ có màu, chồng lên nhau và đã phủ $[0, 1]$.
:::

Tính chất này có ba dạng. Một tập là compact khi mỗi họ tập mở phủ nó có một họ con hữu hạn vẫn còn phủ nó, như trong @fig:cpt-opening. Nó là compact theo dãy khi mỗi dãy trong nó có một dãy con hội tụ trong nó. Nó là hoàn toàn bị chặn khi với mỗi $\varepsilon > 0$, hữu hạn hình cầu bán kính $\varepsilon$ phủ nó. Định lý chính của chương nói rằng compact, compact theo dãy, và đầy đủ và hoàn toàn bị chặn là cùng một điều trong một không gian mêtric.

Trong $\mathbb{R}^m$, các tập compact là các tập đóng bị chặn. Đây là định lý Heine và Borel, và chương này chứng minh nó hai lần. Trong các không gian dãy và không gian hàm, các tập đóng bị chặn không nhất thiết compact: các vectơ đơn vị của $\ell^2$ tạo thành một dãy bị chặn không có dãy con hội tụ. Một tập các dãy có các số hạng nhỏ ở xa, chẳng hạn khối lập phương Hilbert, vẫn có thể compact. Tính compact truyền sang các tích hữu hạn và đếm được. Chương kết thúc với tập Cantor, một tập con compact của $[0, 1]$ không đếm được và không chứa khoảng nào.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một tập có compact hay không từ các phủ mở, từ các dãy, hoặc từ các $\varepsilon$-lưới hữu hạn;
- chứng minh rằng một tập compact là đóng và bị chặn, và đưa ra các tập đóng bị chặn không compact;
- tìm một số Lebesgue của một phủ mở của một tập compact, và dùng nó để chuyển từ các dãy sang các phủ;
- chứng minh định lý Heine và Borel, và chỉ ra rằng hình cầu đóng đơn vị của $\ell^2$ không compact;
- dùng tính chất giao hữu hạn, và chứng minh rằng các tích đếm được của các không gian mêtric compact là compact;
- mô tả các điểm của tập Cantor bằng các chữ số tam phân của chúng, và chứng minh rằng tập này compact, hoàn hảo và không đếm được.

## Kiến thức cần có

Từ Chương 1, bạn cần không gian mêtric, hình cầu, tập bị chặn, đường kính, các không gian dãy và các mêtric tích (@def:ms-metric-space, @def:ms-ball, @def:ms-bounded, @def:ms-diameter, @def:ms-sequence-spaces, @def:ms-product-metric). Từ Chương 2, bạn cần tập mở và tập đóng, giới hạn, điểm cô lập, phần trong và không gian khả li (@def:mtop-open-set, @def:mtop-closed-set, @def:mtop-limit, @thm:mtop-closed-sequential, @def:mtop-isolated-point, @def:mtop-interior, @def:mtop-separable). Từ Chương 3, bạn cần dãy Cauchy, không gian đầy đủ và các tập đóng lồng nhau (@def:cmpl-cauchy, @prop:cmpl-cauchy-bounded, @def:cmpl-complete, @thm:cmpl-closed-subspace, @thm:cmpl-cantor-intersection). Từ N1, bạn cần dãy con và định lý Bolzano và Weierstrass (@def:subsequence, @thm:bolzano-weierstrass). Từ F1, bạn cần tập đếm được và tập không đếm được, và lập luận đường chéo (@def:countable, @def:uncountable, @thm:cantor-diagonal).
