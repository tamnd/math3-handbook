---
title: "Vật thể cực và bất đẳng thức Blaschke-Santaló"
source: content/G26-convex-geometry/10-polar-bodies/index.md
source_hash: "79e39028"
translator: agent
reviewed_by: ""
---

Mỗi vật thể lồi $K$ có $0$ là điểm trong đều có một vật thể cực $K^\circ$, là tập các điểm $y$ thỏa mãn $\langle x, y \rangle \le 1$ với mọi $x \in K$. Vật thể lớn thì có vật thể cực nhỏ, và tích $\operatorname{vol}(K) \operatorname{vol}(K^\circ)$ không thay đổi qua các ánh xạ tuyến tính. Với đa giác đều $m$ đỉnh, tích này bằng $m^2 \sin^2(\pi/m)$, và nó tăng từ $6.75$ ở tam giác đến $\pi^2$ ở hình tròn, như trong @fig:plbd-polygons.

Tích này phụ thuộc vào vị trí của $0$. Với mỗi vật thể có đúng một điểm, gọi là điểm Santaló, mà tại đó thể tích của vật thể cực là nhỏ nhất, và khi đó vật thể cực có trọng tâm tại điểm này. Giá trị của tích tại điểm này là tích thể tích $\mathcal{P}(K)$.

Bất đẳng thức Blaschke-Santaló nói rằng $\mathcal{P}(K) \le \kappa_n^2$, tức là giá trị của hình cầu, và dấu bằng xảy ra khi và chỉ khi $K$ là một ellipsoid. Chúng tôi chứng minh nó bằng phép đối xứng hóa Steiner của Chương 8. Một phép đối xứng hóa không làm giảm thể tích nhỏ nhất của vật thể cực, và chứng minh của bước này dùng bất đẳng thức Brunn-Minkowski trong số chiều nhỏ hơn một đơn vị. Trường hợp dấu bằng xảy ra đòi hỏi nhiều công sức hơn. Trong mặt phẳng, nó đến từ một phương trình vi phân cho hàm tựa, còn trong số chiều cao hơn, nó đến từ một định lý về các vật thể có mọi thiết diện đối xứng tâm.

Cận dưới là một bài toán nổi tiếng của Mahler. Các giả thuyết mang tên ông nói rằng tích nhỏ nhất thuộc về hình lập phương trong các vật thể có tâm, và thuộc về đơn hình trong mọi vật thể. Chúng tôi chứng minh các cận này cho các vật thể có các phép đối xứng của hình lập phương, cho các đa giác và cho các zonoid. Cận dưới tốt nhất trong số chiều tổng quát được phát biểu cùng với nguồn của nó, và trường hợp số chiều 3 cho các vật thể có tâm cũng vậy.

::: figure fig:plbd-polygons {fig=g26-plbd-polygons width=0.9}
(a) Ngũ giác đều $P_5$ có các đỉnh nằm trên đường tròn đơn vị, và đa giác cực $P_5^\circ$ của nó, có các cạnh chạm đường tròn tại các đỉnh này. (b) Các tích $\operatorname{vol}(P_m) \operatorname{vol}(P_m^\circ) = m^2 \sin^2(\pi/m)$ với $m = 3, \dots, 8$, nằm dưới đường thẳng ở mức $\pi^2$.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tính vật thể cực của các đa giác, hình tròn và hình hộp, và dùng các quy tắc cho vật thể cực của ảnh tuyến tính, của thiết diện và của hình chiếu;
- viết thể tích của một vật thể cực thành tích phân của $h_K^{-n}$ trên mặt cầu;
- chứng minh rằng điểm Santaló tồn tại và duy nhất, và tìm nó cho các tam giác và cho những vật thể khác có tính đối xứng;
- chứng minh bất đẳng thức Blaschke-Santaló bằng phép đối xứng hóa Steiner, và chứng minh rằng chỉ các ellipsoid cho dấu bằng;
- tính tích thể tích của hình lập phương, đơn hình, đa diện chữ thập (cross-polytope) và đa diện Hanner;
- chứng minh cận dưới của Mahler cho các vật thể có các phép đối xứng của hình lập phương, cho các đa giác và cho các zonoid.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần sự tách (@thm:cvxh-separation), bổ đề đoạn thẳng (@lem:cvxh-segment), bao đóng (@prop:cvxh-closure) và định lý Carathéodory (@thm:cvxh-caratheodory). Từ Chương 2 bạn cần vật thể lồi và hàm tựa (@def:cbod-convex-body, @def:cbod-support-function, @prop:cbod-support-rules, @thm:cbod-support), tính Lipschitz địa phương của hàm lồi (@thm:cbod-lipschitz), khoảng cách Hausdorff (@prop:cbod-metric, @prop:cbod-volume) và phép xấp xỉ bằng đa diện lồi (@thm:cbod-polytopes). Từ Chương 3 bạn cần tập cực của đa diện lồi (@def:pltp-polyhedral-cone, @thm:pltp-polar) và zonotope cùng các mặt của nó (@def:pltp-zonotope, @prop:pltp-zonotope).

Từ Chương 5 bạn cần trung bình có trọng số (@lem:brmk-means), bất đẳng thức Brunn-Minkowski cùng với trường hợp dấu bằng xảy ra (@thm:brmk-compact, @cor:brmk-measurable, @thm:brmk-equality) và định lý Brunn về thiết diện (@thm:brmk-sections). Từ Chương 6 bạn cần thể tích của một tổng và các quy tắc cho thể tích hỗn hợp (@thm:mixv-polynomial, @thm:mixv-rules), các độ đo diện tích và công thức Cauchy (@thm:mixv-area-measure, @thm:mixv-cauchy), và thể tích của một zonotope (@thm:mixv-zonotope). Từ Chương 8 bạn cần phép đối xứng hóa Steiner (@prop:isym-steiner, @thm:isym-convergence), và từ Chương 9 bạn cần ellipsoid lớn nhất trong một vật thể cùng các cận của nó (@thm:jhne-ellipsoid, @thm:jhne-bounds).

Từ N6 bạn cần tọa độ cực và phép đổi biến (@thm:cvar-polar, @def:cvar-surface-measure, @thm:cvar-change-of-variables), và tích phân Gauss (@prop:cvar-gaussian). Bạn cần các định lý Fatou, Lebesgue và Tonelli (@thm:mct-fatou, @thm:mct-dominated, @thm:fub-tonelli), công thức bánh nhiều tầng (@prop:fub-layer-cake) và phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Bạn cũng cần bất đẳng thức Hölder (@thm:lsp-holder) và tính duy nhất của độ đo hữu hạn (@thm:salg-uniqueness). Từ N3 bạn cần định lý Stone-Weierstrass (@thm:sw-stone-weierstrass). Từ N2 bạn cần kết quả rằng mỗi điểm tới hạn của một hàm lồi là một điểm cực tiểu toàn cục (@thm:convex-critical-global). Từ N1 bạn cần định lý giá trị trung gian (@thm:intermediate-value), đạo hàm của hàm ngược (@thm:inverse-derivative), hàm gamma (@def:gamma-function) và các nghiệm của $y'' + y = 0$ (@thm:sin-cos-ode).
