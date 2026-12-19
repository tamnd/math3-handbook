---
title: Hỗn loạn trong các hệ bảo toàn
source: content/N10-dynamical-systems/12-area-preserving/07-apm-chaos.md
source_hash: "4b07eff7"
translator: agent
reviewed_by: ""
---

Con lắc cưỡng bức $\theta'' + \sin\theta = 0.2\cos t$ của @fig:stm-homoclinic có hàm Hamilton $H = \frac12 v^2 - \cos\theta - 0.2\,\theta\cos t$, với $v = \theta'$, tuần hoàn chu kỳ $2\pi$ theo $t$. Theo @sec:apm-liouville, ánh xạ Poincaré của nó bảo toàn diện tích. Điểm yên ngựa của nó gần $(\pi, 0)$ có các nhân tử xấp xỉ $531$ và $1/531$, với tích bằng $1$ như @thm:apm-eigenvalues đòi hỏi. Các đường cong ổn định và không ổn định của điểm yên ngựa cắt nhau hoành (@thm:stm-melnikov), và định lý Smale-Birkhoff (@thm:hors-smale-birkhoff) đặt một móng ngựa gần mỗi điểm đồng luân. Trong @fig:stm-tangle, các thùy giữa các giao điểm liên tiếp bị kéo giãn và gấp lại, và vì ánh xạ bảo toàn diện tích, mỗi thùy có cùng diện tích với ảnh của nó.

Vậy một ánh xạ bảo toàn diện tích có thể có cả hai loại quỹ đạo nằm cạnh nhau. Gần một điểm eliptic ổn định, các đường tròn bất biến bao quanh những đảo chuyển động chính quy. Quanh chúng, các mớ rối đồng luân của các quỹ đạo hyperbolic lấp đầy một biển hỗn loạn, trong đó các quỹ đạo lang thang và các quỹ đạo gần nhau tách xa nhau theo hàm mũ. @fig:apm-standard cho thấy sự pha trộn này với ánh xạ chuẩn: tại $K = 0.5$ phần lớn mặt trụ là chính quy, tại $K = 0.97$ các đảo và biển chia nhau mặt trụ, và tại $K = 2$ biển phủ hơn một nửa mặt trụ.

## Hệ Hénon-Heiles

Hénon và Heiles nghiên cứu chuyển động của một ngôi sao trong mặt phẳng của một thiên hà với hàm Hamilton [@henon1964]
$$ H = \tfrac12 (p_x^2 + p_y^2) + \tfrac12 (x^2 + y^2) + x^2 y - \tfrac13 y^3 . $$ {#eq:apm-henon-heiles}
Họ hỏi liệu nó có một tích phân đầu thứ hai, ngoài $H$, như hai bộ dao động của @ex:apm-oscillators hay không. Trên tập mức $H = E$, mặt phẳng $x = 0$ với $p_x > 0$ là một lát cắt, và tại đó $p_x$ được xác định bởi $y$ và $p_y$. Theo @thm:apm-poincare-section, ánh xạ Poincaré của nó bảo toàn diện tích $dy \, dp_y$. Một tích phân thứ hai sẽ buộc mọi quỹ đạo nằm trên một đường cong. Với $E$ nhỏ, họ tìm thấy các đường cong ở mọi nơi họ quan sát. Tại $E = 1/8$, @fig:apm-henon-heiles cho thấy các đường cong quanh các đảo và một biển mà các quỹ đạo hỗn loạn lấp đầy. Hình vẽ là bằng chứng rằng không có tích phân thứ hai nào.

::: figure fig:apm-henon-heiles {fig=n10-apm-henon-heiles panels=1 width=1.0}
Lát cắt $x = 0$, $p_x > 0$ của hệ Hénon-Heiles tại mức năng lượng $1/8$, với tọa độ $(y, p_y)$. $29$ quỹ đạo, mỗi quỹ đạo $1500$ lần cắt, tính bằng phương pháp Runge-Kutta với bước $0.04$, năng lượng được giữ tới sai số $10^{-5}$. Đậm: $19$ quỹ đạo chính quy, trên các đường cong bất biến quanh các đảo. Nhạt: $10$ quỹ đạo hỗn loạn, phủ hơn $0.45$ số ô bên trong đường cong biên.
:::

Ánh xạ Hénon của @def:hors-henon-map có định thức $-b$, và bảo toàn diện tích khi $b = -1$. Khi đó nó là một ánh xạ bậc hai bảo toàn diện tích của mặt phẳng, một mô hình của một ánh xạ Poincaré như ánh xạ trên, và với $a$ phù hợp nó cũng cho thấy các đảo và một biển.

## Khuếch tán Arnold

Với hai bậc tự do, mức năng lượng có số chiều $3$, và các xuyến bất biến của định lý KAM, mà lát cắt của chúng là các đường cong như các đường cong của @thm:apm-kam, có số chiều $2$. Chúng chia cắt mức năng lượng, nên một quỹ đạo nằm giữa hai xuyến ở đó mãi mãi. Với $n \ge 3$ bậc tự do, mức năng lượng có số chiều $2n - 1$ và các xuyến có số chiều $n$, quá nhỏ để chia cắt nó. Năm 1964 Arnold đưa ra một ví dụ trong đó các quỹ đạo trôi đi rất xa qua các khe giữa các xuyến, ngày nay gọi là khuếch tán Arnold [@meiss1992]. Đây là bối cảnh của bài toán ổn định của hệ Mặt Trời, chủ đề của C20 Toán học của Trái Đất và bầu trời.

::: check chk:apm-chaos
1. Vì sao một ánh xạ Poincaré của một hệ Hamilton hai bậc tự do không thể có một điểm bất động hyperbolic với các nhân tử $2$ và $3$?
2. Chứng minh rằng ánh xạ Hénon với $b = -1$ bảo toàn diện tích và định hướng.
3. Những quỹ đạo nào của @fig:apm-billiard-phase là hỗn loạn?
:::
