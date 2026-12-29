---
title: "Vật thể lồi và hàm tựa"
source: content/G26-convex-geometry/02-convex-bodies/index.md
source_hash: "9f53c420"
translator: agent
reviewed_by: ""
---

Một vật thể lồi là một tập lồi compact, chẳng hạn một hình tròn, một tam giác, một hình lập phương hay một đoạn thẳng. Chương này mô tả một vật thể bằng một hàm của hướng. Với mỗi hướng $u$, vật thể có hai đường thẳng tựa hoặc hai mặt phẳng tựa song song, và hàm tựa $h_K(u)$ cho biết đường (hoặc mặt phẳng) thứ nhất cách gốc tọa độ bao xa. Vật thể là tập các điểm nằm phía sau mọi mặt phẳng này. Vậy hàm này chứa toàn bộ vật thể.

Bề rộng theo một hướng $u$ là khoảng cách giữa hai đường thẳng tựa. Một vật thể có thể có cùng một bề rộng theo mọi hướng mà vẫn không phải là một hình tròn. Tam giác Reuleaux trong @fig:cbod-reuleaux là một vật thể như vậy.

::: figure fig:cbod-reuleaux {fig=g26-cbod-reuleaux width=0.9}
Tam giác Reuleaux có bề rộng $1$ ở ba vị trí, lần lượt quay các góc $0^\circ$, $20^\circ$ và $45^\circ$. Ở mỗi vị trí nó nằm giữa hai đường thẳng $y = 0$ và $y = 1$ và chạm vào cả hai. Một đường thẳng chạm vào một đỉnh, và đường thẳng kia chạm vào cung tròn có tâm tại đỉnh này.
:::

Tổng của hai vật thể có hàm tựa là tổng của hai hàm tựa. Khoảng cách giữa hai vật thể là hiệu lớn nhất giữa các hàm tựa của chúng. Với khoảng cách này, các vật thể nằm trong một hình cầu lập thành một không gian compact, và đây là định lý chọn Blaschke. Định lý này cho ta các vật thể có tính chất cực trị, chẳng hạn một vật thể có diện tích nhỏ nhất trong mọi vật thể có một bề rộng cho trước.

Hàm tựa là một hàm lồi, và phần đầu của chương nghiên cứu các hàm lồi trên $\mathbb{R}^n$. Các đạo hàm của một hàm tựa mô tả các mặt của vật thể. Cuối chương ta nghiên cứu các vật thể có bề rộng không đổi. Trong mặt phẳng, chu vi của chúng chỉ phụ thuộc vào bề rộng. Trong mỗi số chiều, chúng chính là các tập không thể lớn thêm mà không có đường kính lớn hơn.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một hàm lồi trên một tập mở là Lipschitz địa phương và có đạo hàm hầu khắp nơi;
- tính hàm tựa của một đa giác, một hình cầu, một ellipsoid, một tổng các vật thể và một ảnh tuyến tính của một vật thể;
- quyết định xem một hàm trên $\mathbb{R}^n$ có phải là hàm tựa của một vật thể hay không;
- tính khoảng cách Hausdorff giữa hai vật thể từ các hàm tựa của chúng;
- dùng định lý chọn Blaschke để chứng minh rằng tồn tại một vật thể có một tính chất cực trị;
- xấp xỉ một vật thể bằng các đa diện lồi và bằng các vật thể có hàm tựa trơn;
- tìm các mặt, các nón pháp tuyến và các điểm lộ của một vật thể;
- tính chu vi của một vật thể phẳng từ hàm tựa của nó, và làm việc với các vật thể có bề rộng không đổi.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần các tổ hợp lồi (@prop:cvxh-combinations), phần trong tương đối (@prop:cvxh-relative-interior), các điểm cực biên (@sec:cvxh-extreme), định lý Carathéodory cho nón (@cor:cvxh-caratheodory-cone) và bao lồi của một tập compact (@cor:cvxh-hull-compact). Bạn cũng cần sự tách (@thm:cvxh-separation), các siêu phẳng tựa (@thm:cvxh-support), các tập lồi đóng xem như giao của các nửa không gian (@cor:cvxh-halfspaces) và định lý Jung (@thm:cvxh-jung).

Từ N1 bạn cần các hàm lồi một biến (@def:convex-function, @lem:mvt-three-chords, @prop:convex-second-derivative) và các hàm trơn bằng $0$ trên một nửa đường thẳng (@ex:tay-flat, @exr:tay-bump). Từ N2 bạn cần định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass-rn), định lý giá trị cực trị (@thm:extreme-value-rn) và định lý Schwarz (@thm:schwarz). Bạn cũng cần các hàm lồi trên $\mathbb{R}^n$ (@def:convex-function-rn), phép thử bằng đạo hàm cấp hai (@prop:ext-convex-hessian) và đồng nhất thức Euler (@prop:euler-homogeneous).

Từ N3 bạn cần các dạng của tính compact (@thm:cpt-sequential-equivalence), khoảng cách Hausdorff (@def:cmap-hausdorff-distance, @prop:cmap-hausdorff-metric) và tính đầy đủ của nó (@thm:cmap-hausdorff-complete). Bạn cũng cần các họ có chung một hằng số Lipschitz (@prop:asc-lipschitz-family) và định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli).

Từ N6 bạn cần độ đo Lebesgue, định lý hội tụ bị trội (@thm:mct-dominated), định lý Tonelli (@thm:fub-tonelli) và đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Bạn cũng cần các phép đổi biến (@thm:cvar-linear, @thm:cvar-change-of-variables), tọa độ cực (@thm:cvar-polar), độ đo trên mặt cầu (@def:cvar-surface-measure) và diện tích của mặt cầu (@prop:cvar-sphere-area).
