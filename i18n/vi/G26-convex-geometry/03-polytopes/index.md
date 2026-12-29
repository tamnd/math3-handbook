---
title: "Đa diện lồi và định lý Minkowski-Weyl"
source: content/G26-convex-geometry/03-polytopes/index.md
source_hash: "019f444c"
translator: agent
reviewed_by: ""
---

Một đa diện lồi là bao lồi của hữu hạn điểm, như trong Chương 2. Một hình lập phương là một đa diện lồi, và nó cũng là tập nghiệm của sáu bất đẳng thức tuyến tính. Chương này chứng minh rằng mỗi đa diện lồi có cả hai dạng. Danh sách các điểm làm cho hình chiếu và tổng trở nên dễ, còn danh sách các bất đẳng thức làm cho giao và thiết diện trở nên dễ. Định lý Minkowski-Weyl cho phép ta dùng dạng tốt hơn ở mỗi bước. @fig:pltp-shadow cho thấy một hình lập phương và bóng của nó, và Mục 3.1 tìm bóng này từ mỗi dạng trong hai dạng.

::: figure fig:pltp-shadow {fig=g26-pltp-shadow width=0.85}
(a) Hình lập phương $[-1, 1]^3$ nhìn dọc theo đường chéo $(1, 1, 1)$. Đường viền của nó là một lục giác đều, và hai đỉnh $\pm(1, 1, 1)$ nằm trên đường nhìn đi qua tâm. (b) Ảnh của hình lập phương qua $\pi(x) = (x_1 - x_3, x_2 - x_3)$. Đó là lục giác có các cạnh $|y_1| = 2$, $|y_2| = 2$ và $|y_1 - y_2| = 2$.
:::

Chứng minh dựa trên phép khử Fourier-Motzkin. Phép khử này loại một biến khỏi một hệ bất đẳng thức tuyến tính, và nhờ đó mô tả một bóng. Phép khử và phép lấy cực của nón cho ta toàn bộ định lý và bổ đề Farkas.

Sau đó ta nghiên cứu các mặt. Mỗi mặt là bao lồi của một số đỉnh, và với một đa diện lồi có điểm trong, các mặt tối đa cho danh sách bất đẳng thức ngắn nhất. Phép lấy cực đảo ngược thứ tự của các mặt. Quạt pháp tuyến xếp các hướng theo mặt của chúng, và quạt của một tổng là phép làm mịn chung của hai quạt.

Mục 3.7 chứng minh một công cụ cho các chương sau. Với hữu hạn đa diện lồi $P_i$, có một đa diện đơn $Q$ sao cho mọi $P_i + \varepsilon Q$ với $\varepsilon > 0$ là đa diện đơn và có chung một quạt pháp tuyến. Chương này kết thúc với các zonotope, đa diện hoán vị và đa diện Birkhoff của các ma trận ngẫu nhiên kép.

## Mục tiêu

Sau chương này bạn có thể:

- khử một biến khỏi một hệ bất đẳng thức tuyến tính, và nhờ đó tính một hình chiếu của một tập đa diện;
- đi từ các đỉnh của một đa diện lồi tới các bất đẳng thức của các mặt tối đa và đi ngược lại, có chứng minh;
- phát biểu và dùng bổ đề Farkas;
- tìm các mặt của một đa diện lồi từ một hệ bất đẳng thức, và chứng minh rằng một mặt của một mặt là một mặt;
- tính đa diện cực của một đa diện lồi và ghép các mặt của nó với các mặt của đa diện lồi đó;
- tìm quạt pháp tuyến của một đa giác và của một tổng các đa giác;
- dịch chuyển các mặt tối đa của hữu hạn đa diện lồi để được các đa diện đơn có chung một quạt pháp tuyến;
- đếm các mặt của một zonotope, một đa diện hoán vị và một đa diện Birkhoff.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần các tổ hợp lồi (@prop:cvxh-combinations), bao afin và số chiều (@def:cvxh-affine-hull), phần trong tương đối (@def:cvxh-relative-interior, @prop:cvxh-relative-interior) và nón $\operatorname{pos} A$ (@cor:cvxh-caratheodory-cone). Bạn cũng cần sự tách (@thm:cvxh-separation) và định lý Minkowski về điểm cực biên (@thm:cvxh-minkowski).

Từ Chương 2 bạn cần hàm tựa và các mặt $F(K, u)$ (@def:cbod-support-function), các quy tắc cho hàm tựa (@prop:cbod-support-rules) và khoảng cách Hausdorff (@prop:cbod-metric). Bạn cũng cần các mặt của một tổng (@cor:cbod-face-sum), nón pháp tuyến (@def:cbod-normal-cone) và mặt lộ (@def:cbod-exposed).

Từ A1 bạn cần định lý về hạng và số chiều của hạt nhân (@thm:rank-nullity) và quy tắc Cramer (@cor:cramer).
