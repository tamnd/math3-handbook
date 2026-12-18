---
title: Những ánh xạ nào là ổn định
source: content/N10-dynamical-systems/04-structural-stability/01-sst-idea.md
source_hash: "3bcf5041"
translator: agent
reviewed_by: ""
---

Một mô hình không bao giờ chính xác. Các hệ số của một phương trình vi phân là các giá trị đo được, và bản thân phương trình bỏ qua các hiệu ứng nhỏ. Một kết luận rút ra từ mô hình chỉ có ích nếu nó còn đúng sau một thay đổi nhỏ của mô hình. Mục này làm chính xác các ý “thay đổi nhỏ” và “còn đúng” cho các ánh xạ, và chỉ ra rằng độ lớn của một thay đổi phải được đo cùng với các đạo hàm.

## Khoảng cách C^1

Ta làm việc với các ánh xạ của một khoảng đóng, của đường tròn $S^1 = \mathbb{R}/\mathbb{Z}$, của mặt xuyến $T^2 = \mathbb{R}^2/\mathbb{Z}^2$, và của các tập mở của $\mathbb{R}^n$. Trên đường tròn và mặt xuyến, một ánh xạ được mô tả bằng một phép nâng (@def:orb-lift), và hai ánh xạ cùng bậc có các phép nâng với hiệu tuần hoàn.

::: definition def:sst-c1-distance (Khoảng cách C^1)
Cho $f$ và $g$ là các ánh xạ $C^1$ của một khoảng đóng hoặc của một tập mở $U \subseteq \mathbb{R}^n$. **Khoảng cách C^1** của chúng là
$$ d_1(f, g) = \sup_x \lVert f(x) - g(x) \rVert + \sup_x \lVert Df(x) - Dg(x) \rVert , $$ {#eq:sst-c1-distance}
với cận trên đúng lấy trên miền xác định, và nó có thể bằng vô cùng. Với các ánh xạ của $S^1$ hoặc $T^2$, $d_1(f, g)$ là giá trị nhỏ nhất của @eq:sst-c1-distance trên các phép nâng $F$ của $f$ và $G$ của $g$ với $F - G$ tuần hoàn. Nếu không có các phép nâng như vậy thì $d_1(f, g) = \infty$.
:::

Số hạng thứ nhất đo các giá trị dịch chuyển bao xa và số hạng thứ hai đo các đạo hàm dịch chuyển bao xa. Với các ánh xạ của một khoảng với $f(x) = \frac x2$ và $g(x) = \frac x2 + 0.01 \sin 10x$, số hạng thứ nhất là $0.01$ và số hạng thứ hai là $0.1$ (@exr:sst-c1-distance). Số hạng thứ hai thường chiếm ưu thế khi thay đổi dao động nhanh. Với đường tròn, điều kiện trên các phép nâng nói rằng $f$ và $g$ có cùng bậc, và việc lấy giá trị nhỏ nhất trên các phép nâng loại bỏ sự lựa chọn một số nguyên.

## Ổn định cấu trúc

Theo @thm:orb-conjugacy-keeps, một phép liên hợp mang quỹ đạo thành quỹ đạo và điểm tuần hoàn thành điểm tuần hoàn cùng chu kỳ, và nó giữ tính trù mật và sự hội tụ. Hai ánh xạ liên hợp có cùng một động lực, đọc trong các tọa độ khác nhau. Một ánh xạ là ổn định khi mọi ánh xạ gần nó có cùng động lực theo nghĩa này.

::: definition def:sst-structurally-stable (Ổn định cấu trúc)
Cho $M$ là một khoảng đóng, $S^1$ hoặc $T^2$. Một ánh xạ $C^1$ $f$ của $M$ là **ổn định cấu trúc** nếu có một $\varepsilon > 0$ sao cho mọi ánh xạ $C^1$ $g$ của $M$ với $d_1(f, g) < \varepsilon$ đều liên hợp với $f$ qua một phép đồng phôi của $M$ (@def:orb-conjugacy). Với các vi phôi, $g$ chạy trên các vi phôi của $M$.
:::

Một số tác giả còn đòi hỏi phép liên hợp gần ánh xạ đồng nhất khi $g$ gần $f$. Các phép liên hợp dựng trong chương này có tính chất đó, nhưng định nghĩa không cần đến nó. Phép liên hợp là một phép đồng phôi chứ không phải một vi phôi. Một phép liên hợp trơn sẽ giữ các nhân tử của mọi điểm tuần hoàn, và một thay đổi nhỏ của $f$ làm thay đổi chúng, nên phép liên hợp trơn là quá chặt để có tính ổn định.

Một phép quay đường tròn không ổn định cấu trúc. Nếu $\alpha$ hữu tỉ thì mọi điểm của $R_\alpha$ đều tuần hoàn, và nếu $\alpha$ vô tỉ thì không điểm nào tuần hoàn (@thm:orb-irrational-rotation). Mọi phép quay $R_\alpha$ đều có các phép quay $R_\beta$ với $\beta$ thuộc loại kia ở gần nó tùy ý, với khoảng cách $d_1(R_\alpha, R_\beta) = |\alpha - \beta|$ khi $|\alpha - \beta| \le \frac12$. Ánh xạ đồng nhất của $[0, 1]$ cũng không ổn định: mọi điểm đều bất động, còn $x \mapsto x + \varepsilon x(1 - x)$ chỉ có $0$ và $1$ là các điểm bất động.

## Vì sao đạo hàm phải gần

Có thể đo thay đổi của $f$ chỉ bằng số hạng thứ nhất của @eq:sst-c1-distance không? Ví dụ tiếp theo cho thấy khoảng cách này, khoảng cách $C^0$, cho phép những thay đổi mà không khái niệm ổn định hợp lý nào có thể hấp thụ.

::: example ex:sst-c0-too-weak (Giá trị gần, nhiều điểm bất động)
Cho $f(x) = \frac x2$ trên $\mathbb{R}$, và với $0 < \varepsilon < 1$ cho
$$ g_\varepsilon(x) = \frac x2 + \varepsilon \sin \frac{x}{\varepsilon^2} . $$
Khi đó $\sup |g_\varepsilon - f| = \varepsilon$, nên $g_\varepsilon \to f$ theo khoảng cách $C^0$. Ánh xạ $f$ có một điểm bất động, điểm hút $0$. Một điểm bất động của $g_\varepsilon$ là nghiệm của $\frac x2 = \varepsilon \sin(x/\varepsilon^2)$, nên nó nằm trong $[-2\varepsilon, 2\varepsilon]$. Trên khoảng này hàm sin chạy qua khoảng $4\varepsilon / (2\pi\varepsilon^2) = 2/(\pi\varepsilon)$ chu kỳ. Đường thẳng $\frac x2$ cắt mỗi chu kỳ hai lần, trừ các chu kỳ ở hai đầu, nên $g_\varepsilon$ có khoảng $4/(\pi\varepsilon)$ điểm bất động. Một phép liên hợp giữ số điểm bất động, nên $g_\varepsilon$ không liên hợp với $f$. Đạo hàm $g_\varepsilon'(x) = \frac12 + \varepsilon^{-1} \cos(x/\varepsilon^2)$ lớn tới $\varepsilon^{-1}$, và $d_1(f, g_\varepsilon) = \varepsilon + \varepsilon^{-1}$ là lớn.
:::

Vậy khoảng cách $C^0$ quá yếu cho tính ổn định: gần mọi ánh xạ có một điểm bất động, cùng cách dựng đó cho các ánh xạ có bao nhiêu điểm bất động mới tùy ý. Khoảng cách $C^1$ ngăn điều này, vì một thay đổi nhỏ của đạo hàm không thể biến một ánh xạ với $|f'| \le \frac12$ thành một ánh xạ có hệ số góc $\pm\varepsilon^{-1}$.

## Kế hoạch của chương

Bước đầu tiên mang tính địa phương. @sec:sst-persistence chỉ ra rằng một điểm bất động hyperbolic còn tồn tại qua một thay đổi $C^1$ nhỏ của ánh xạ, và chỉ dịch chuyển một chút. Điều này cho tính ổn định cấu trúc trên một khoảng, nơi động lực được quyết định bởi các điểm bất động. Hai mục tiếp theo đưa ra hai ánh xạ có vô hạn điểm tuần hoàn mà vẫn ổn định. Ánh xạ con mèo của mặt xuyến (@sec:sst-cat-map) là hyperbolic tại mọi điểm, và tính ổn định của nó suy ra từ ánh xạ co đã chứng minh định lý Hartman-Grobman trong Chương 2. Các ánh xạ giãn của đường tròn (@sec:sst-expanding) liên hợp với $x \mapsto dx$. Hai mục cuối chuyển sang các dòng trong mặt phẳng và trên các mặt, nơi các điều kiện cho tính ổn định được biết đầy đủ (@sec:sst-peixoto), và sang các hệ Morse-Smale, mở rộng các điều kiện này cho mọi số chiều (@sec:sst-morse-smale).

::: check chk:sst-idea
1. Tìm $d_1(f, g)$ với $f(x) = x^2$ và $g(x) = x^2 + 0.1x$ trên $[0, 1]$.
2. Ánh xạ $x \mapsto 2x$ trên $\mathbb{R}$ có liên hợp với $x \mapsto 3x$ không? Điều này có mâu thuẫn với nhận xét rằng một phép liên hợp trơn giữ các nhân tử không?
3. Chứng tỏ rằng mọi phép quay đường tròn đều có các phép quay gần nó tùy ý, theo khoảng cách $C^1$, mà không liên hợp với nó.
:::
