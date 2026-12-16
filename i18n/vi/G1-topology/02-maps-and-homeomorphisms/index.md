---
title: Ánh xạ liên tục và phép đồng phôi
source: content/G1-topology/02-maps-and-homeomorphisms/index.md
source_hash: "fb8d9fe0"
translator: agent
reviewed_by: ""
---

Trong N3, một ánh xạ giữa hai không gian mêtric là liên tục khi các điểm gần $x$ đi tới các điểm gần $f(x)$. Chương 5 của N3 chứng minh rằng điều này xảy ra đúng khi nghịch ảnh của mỗi tập mở là tập mở (@thm:mcont-open-preimage). Dạng thứ hai chỉ dùng các tập mở. Vì vậy nó có nghĩa trong mọi không gian tôpô, và chương này lấy nó làm định nghĩa, như trong @fig:tmap-opening.

::: figure fig:tmap-opening {fig=g1-tmap-opening width=1}
Ánh xạ $f(x, y) = x^2 + y^2$ từ mặt phẳng vào $\mathbb{R}$. Nghịch ảnh của khoảng mở $V = (1, 2.25)$ là hình vành khăn mở được tô màu. Mỗi điểm $p$ của hình vành khăn có một hình tròn $B$ nằm trong hình vành khăn, và $f(B)$ là một khoảng nằm trong $V$.
:::

Trước hết chương chứng minh rằng định nghĩa này có cùng các dạng như trong N3: qua các tập đóng, qua các lân cận tại mỗi điểm, và qua một cơ sở. Sau đó chương dựng các ánh xạ liên tục từ những ánh xạ nhỏ hơn, bằng phép hợp, bằng phép thu hẹp và bằng cách dán các ánh xạ trên những mảnh đóng. Hai không gian là như nhau về mặt tôpô khi có một phép đồng phôi nối chúng, và chương tìm các phép đồng phôi giữa đường tròn bỏ đi một điểm và đường thẳng, và giữa đường thẳng và một khoảng. Chương cũng tìm một song ánh liên tục có ánh xạ ngược không liên tục.

Ánh xạ mở và ánh xạ đóng biến các tập mở hay các tập đóng thành những tập cùng loại. Một họ ánh xạ cho ta một tôpô thô nhất trên miền xác định, hay một tôpô mịn nhất trên tập đích, làm cho mọi ánh xạ của họ đều liên tục. Chương 3 dựng các không gian con, các tích và các thương theo cách này. Chương kết thúc với các dãy: ánh xạ liên tục giữ nguyên giới hạn, nhưng nói chung chiều ngược lại không đúng.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một ánh xạ giữa hai không gian tôpô là liên tục, qua các tập mở, các tập đóng, các lân cận, một cơ sở hay một tiền cơ sở;
- dựng các ánh xạ liên tục bằng phép hợp, phép thu hẹp và phép dán;
- chứng minh rằng hai không gian đồng phôi trong những trường hợp đơn giản, và tìm các ánh xạ là song ánh liên tục nhưng không phải phép đồng phôi;
- xác định một ánh xạ có mở hay đóng không;
- mô tả tôpô đầu và tôpô cuối của một họ ánh xạ, và dùng các tính chất phổ dụng của chúng;
- giải thích vì sao trong một không gian tổng quát, giới hạn của các dãy không quyết định được tính liên tục.

## Kiến thức cần có

Từ Chương 1 bạn cần các tôpô, các tập đóng, bao đóng, các lân cận, các dãy hội tụ, các cơ sở, các tiền cơ sở và phép so sánh các tôpô (@def:tsp-topology, @def:tsp-closed, @def:tsp-closure, @def:tsp-neighbourhood, @def:tsp-convergence, @def:tsp-basis, @def:tsp-subbasis, @prop:tsp-subbasis-generates, @def:tsp-finer, @prop:tsp-cocountable-sequences). Từ N3 bạn cần các ánh xạ liên tục và các phép đồng phôi giữa các không gian mêtric (@def:mcont-continuous, @thm:mcont-open-preimage, @def:mcont-homeomorphism, @prop:mcont-sequential), và các tập con liên thông của $\mathbb{R}$ cho hai bài tập.
