---
title: "Một vật thể và vật thể cực của nó"
source: content/G26-convex-geometry/10-polar-bodies/01-plbd-opening.md
source_hash: "e1d07165"
translator: agent
reviewed_by: ""
---

## Các đa giác đều

Trong chương này $\operatorname{vol}$ là độ đo Lebesgue trên $\mathbb{R}^n$, $B$ là hình cầu đơn vị đóng, $\kappa_n = \operatorname{vol}(B)$ và $S^{n-1}$ là mặt cầu đơn vị. Trên $S^{n-1}$, độ đo $\sigma$ là độ đo mặt của @def:cvar-surface-measure, với $\sigma(S^{n-1}) = n \kappa_n$. Một vật thể lồi là một tập lồi compact khác rỗng (@def:cbod-convex-body), và $h_K$ là hàm tựa của nó (@def:cbod-support-function). Tập cực của một tập $A \subseteq \mathbb{R}^n$ là tập $A^\circ$ gồm các $y$ thỏa mãn $\langle x, y \rangle \le 1$ với mọi $x \in A$ (@def:pltp-polyhedral-cone). Một đa diện lồi là bao lồi của hữu hạn điểm.

Ta bắt đầu với mặt phẳng. Gọi $P_m$ là đa giác đều có $m \ge 3$ đỉnh $v_k = (\cos(2\pi k/m), \sin(2\pi k/m))$. Theo phần 1 của @thm:pltp-polar, tập cực của nó là
$$ P_m^\circ = \{ y \in \mathbb{R}^2 : \langle v_k, y \rangle \le 1 \text{ với } k = 1, \dots, m \} . $$
Đây cũng là một đa giác đều có $m$ đỉnh. Các cạnh của nó chạm đường tròn đơn vị tại các điểm $v_k$, như trong @fig:plbd-polygons.

Đa giác $P_m$ tách thành $m$ tam giác có hai cạnh dài $1$ và góc xen giữa bằng $2\pi/m$. Đa giác $P_m^\circ$ tách thành $2m$ tam giác vuông có hai cạnh góc vuông là $1$ và $\tan(\pi/m)$. Vậy
$$ \operatorname{vol}(P_m) = \frac{m}{2} \sin \frac{2\pi}{m} , \qquad \operatorname{vol}(P_m^\circ) = m \tan \frac{\pi}{m} , \qquad \operatorname{vol}(P_m) \operatorname{vol}(P_m^\circ) = m^2 \sin^2 \frac{\pi}{m} . $$ {#eq:plbd-polygons}
Để có công thức cuối, viết $\sin(2\pi/m) = 2 \sin(\pi/m) \cos(\pi/m)$. Bảng sau cho các giá trị đầu tiên.

| $m$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $m^2 \sin^2(\pi/m)$ | $6.75$ | $8$ | $8.6373$ | $9$ | $9.2245$ | $9.3726$ |

Các tích tăng theo $m$. Vì $m \sin(\pi/m) \to \pi$, chúng dần tới $\pi^2 \approx 9.8696$, và đây là giá trị $\operatorname{vol}(B) \operatorname{vol}(B^\circ) = \pi \cdot \pi$ của hình tròn. Tam giác có tích nhỏ nhất trong bảng, và hình tròn có tích lớn nhất.

## Ánh xạ tuyến tính và phép tịnh tiến

Một ánh xạ tuyến tính không làm thay đổi tích. Nếu $T$ là một ánh xạ tuyến tính khả nghịch, thì $(TK)^\circ = (T^{\mathsf T})^{-1} K^\circ$, như ta sẽ chứng minh trong @prop:plbd-polar-rules. Thể tích của $TK$ là $|\det T| \operatorname{vol}(K)$ và thể tích của $(TK)^\circ$ là $|\det T|^{-1} \operatorname{vol}(K^\circ)$, nên hai hệ số triệt tiêu nhau. Mỗi hình elip có tích $\pi^2$, và mỗi ảnh afin của một đa giác đều, lấy tại tâm của nó, có tích cho trong @eq:plbd-polygons.

Một phép tịnh tiến làm thay đổi tích, vì tập cực phụ thuộc vào vị trí của $0$. Cho $Q = [-1, 1]^2$ và $z = (a, b)$ với $|a|, |b| < 1$. Khi đó $Q - z$ là hình chữ nhật
$$ \{ x : x_1 \le q_1, \ -x_1 \le p_1, \ x_2 \le q_2, \ -x_2 \le p_2 \} , \qquad p_1 = 1 + a, \ q_1 = 1 - a, \ p_2 = 1 + b, \ q_2 = 1 - b . $$
Theo phần 3 của @thm:pltp-polar, tập cực của nó là bao lồi của $(1/q_1, 0)$, $(-1/p_1, 0)$, $(0, 1/q_2)$ và $(0, -1/p_2)$. Tứ giác này có hai đường chéo nằm trên hai trục tọa độ, nên diện tích của nó bằng nửa tích hai độ dài của chúng. Vì $1/p_1 + 1/q_1 = 2/(1 - a^2)$ và $1/p_2 + 1/q_2 = 2/(1 - b^2)$, ta được
$$ \operatorname{vol}(Q - z) \operatorname{vol}((Q - z)^\circ) = 4 \cdot \frac12 \cdot \frac{2}{1 - a^2} \cdot \frac{2}{1 - b^2} = \frac{8}{(1 - a^2)(1 - b^2)} . $$ {#eq:plbd-square}
Tại $z = (0.5, 0)$ tích bằng $32/3 \approx 10.6667$, và tại $z = (0.3, 0.4)$ nó bằng $8/0.7644 \approx 10.4657$. Tích nhỏ nhất tại tâm, với giá trị $8$, và nó dần tới vô cực khi $z$ tiến ra biên.

Vậy muốn so sánh công bằng ta phải chọn điểm $0$. Với mỗi vật thể $K$ có điểm trong, ta lấy giá trị nhỏ nhất của $\operatorname{vol}((K - z)^\circ)$ khi $z$ chạy trên các điểm trong. Giá trị nhỏ nhất này đạt được tại đúng một điểm, là điểm Santaló của $K$ (@sec:plbd-santalo-point).

## Các câu hỏi của chương này

Các đa giác gợi ra hai câu hỏi. Vật thể nào có tích lớn nhất, và vật thể nào có tích nhỏ nhất? Chương này trả lời như sau.

- Tích không vượt quá $\kappa_n^2$, tích của hình cầu. Đây là bất đẳng thức Blaschke-Santaló (@sec:plbd-inequality), và dấu bằng xảy ra khi và chỉ khi vật thể là một ellipsoid (@sec:plbd-equality).
- Các giả thuyết của Mahler nói rằng tích ít nhất bằng $4^n/n!$ với các vật thể có tâm, đây là giá trị của hình lập phương, và ít nhất bằng $(n + 1)^{n+1}/(n!)^2$ với mọi vật thể, đây là giá trị của đơn hình. Trong mặt phẳng, chúng là giá trị $8$ của hình vuông và giá trị $6.75$ của tam giác. Trong sách này, ở dạng tổng quát chúng vẫn là giả thuyết (@sec:plbd-mahler), và @sec:plbd-lower nêu tên các bản thảo tuyên bố đã có chứng minh.
- Các giả thuyết đúng cho các vật thể có các phép đối xứng của hình lập phương (@sec:plbd-mahler), trong mặt phẳng và cho các zonoid (@sec:plbd-cases). Cận dưới tổng quát tốt nhất được phát biểu trong @sec:plbd-lower.

Các công cụ là vật thể cực và thể tích của nó viết thành tích phân trên mặt cầu (@sec:plbd-polar), phép đối xứng hóa Steiner của Chương 8 và bất đẳng thức Brunn-Minkowski của Chương 5.

::: check chk:plbd-opening

1. Tìm $\operatorname{vol}(P_8)$, $\operatorname{vol}(P_8^\circ)$ và tích của chúng, rồi so sánh tích này với bảng.
2. Tìm các đỉnh của $(Q - z)^\circ$ với $Q = [-1, 1]^2$ và $z = (0.5, 0)$, và kiểm tra rằng diện tích của nó bằng $8/3$.
3. Vì sao $m^2 \sin^2(\pi/m) < \pi^2$ với mỗi $m \ge 3$?
:::
