---
title: Tập hút lạ
source: content/N10-dynamical-systems/10-chaos/05-chao-attractors.md
source_hash: "6be62aeb"
translator: agent
reviewed_by: ""
---

Các nghiệm của @fig:chao-opening tách xa nhau, nhưng chúng ở lại trên một tập bị chặn. Các tập như vậy được tìm bằng một miền bẫy, như trong N4 (@def:pbt-trapping), giờ với yêu cầu rằng miền được biến vào phần trong của chính nó.

::: definition def:chao-attracting-set (Tập thu hút)
Cho $f$ là một ánh xạ liên tục của $\mathbb{R}^d$. Một tập compact $K$ với $f(K)$ nằm trong phần trong của $K$ là một miền bẫy của $f$, và
$$ \Lambda = \bigcap_{n \ge 0} f^n(K) $$
là **tập thu hút** của $K$. Với một dòng $\varphi_t$, miền bẫy cần $\varphi_t(K)$ nằm trong phần trong của $K$ với mọi $t > 0$, và $\Lambda = \bigcap_{t \ge 0} \varphi_t(K)$.
:::

Các tập $f^n(K)$ compact, khác rỗng và lồng nhau, nên $\Lambda$ compact và khác rỗng. Nó bất biến: ngay lập tức $f(\Lambda) \subseteq \Lambda$, và mỗi $y \in \Lambda$ là $f(x_n)$ với $x_n \in f^n(K)$, nên một điểm giới hạn $x$ của các $x_n$ nằm trong $\Lambda$ với $f(x) = y$. Nó hút mọi quỹ đạo xuất phát từ $K$: một dãy con của $f^n(x)$ luôn cách $\Lambda$ một khoảng $\varepsilon$ sẽ có một điểm giới hạn trong mọi $f^m(K)$, do đó trong $\Lambda$. Một tập thu hút có thể đơn giản như một điểm bất động hút. Nó là một **tập hút lạ** nếu nó chứa một quỹ đạo trù mật với một số mũ Lyapunov dương. Tên gọi này là của Ruelle và Takens [@ruelle1971], những người đã đề xuất các tập như vậy làm mô hình của chảy rối.

**Hệ Lorenz** là
$$ x' = \sigma (y - x) , \qquad y' = \rho x - y - x z , \qquad z' = x y - \beta z , $$
@eq:dep-lorenz của N4, với $\sigma = 10$, $\rho = 28$ và $\beta = \frac83$ trừ khi ta nói khác.

::: proposition prop:chao-lorenz-trapping (Một miền bẫy của hệ Lorenz)
Cho $\sigma, \rho, \beta > 0$, và đặt $V(x, y, z) = x^2 + y^2 + (z - \sigma - \rho)^2$. Có một $c > 0$ sao cho $U = \{ V \le c \}$ là một miền bẫy của hệ Lorenz. Tập thu hút $\Lambda$ của nó có thể tích $0$.
:::

::: proof
Theo @prop:dep-lorenz-bounded,
$$ \frac{d}{dt} V = -2 \bigl( \sigma x^2 + y^2 + \beta z^2 - \beta (\sigma + \rho) z \bigr) , $$
đại lượng này âm bên ngoài ellipsoid $E = \{ \sigma x^2 + y^2 + \beta (z - \frac{\sigma + \rho}{2})^2 \le \frac{\beta}{4} (\sigma + \rho)^2 \}$. Chọn $c$ lớn hơn giá trị lớn nhất của $V$ trên $E$. Trên mặt $V = c$, nằm ngoài $E$, đạo hàm của $V$ âm. Vậy một nghiệm bắt đầu trong $U$ không thể đạt tới $V = c$ tại một thời điểm $t > 0$, vì $V$ sẽ phải tăng cho tới thời điểm đó. Do đó $\varphi_t(U)$ nằm trong phần trong $\{ V < c \}$ với $t > 0$. Độ phân kỳ của trường vectơ là $-(\sigma + 1 + \beta)$, nên công thức Liouville cho $\operatorname{vol} \varphi_t(U) = e^{-(\sigma + 1 + \beta) t} \operatorname{vol} U$. Tập $\Lambda$ nằm trong mọi $\varphi_t(U)$, nên thể tích của nó bằng $0$.
:::

Với các giá trị chuẩn, thể tích co lại theo hệ số $e^{-41/3}$ trong mỗi đơn vị thời gian, nhưng @fig:chao-opening vẫn cho thấy một số mũ dương trên $\Lambda$. Tập này dẹt theo một hướng và bị kéo giãn theo một hướng khác. Lorenz đã tìm ra một cách để thấy sự kéo giãn bằng một biến. Ông ghi lại các cực đại liên tiếp $z_1, z_2, \ldots$ của $z(t)$ dọc theo một nghiệm và vẽ $z_{n+1}$ theo $z_n$. @fig:chao-lorenz-map chỉ ra kết quả: các điểm nằm trên một đường cong mảnh, đồ thị của một ánh xạ giống ánh xạ lều.

::: figure fig:chao-lorenz-map {fig=n10-chao-lorenz-map panels=1 width=0.55}
Ánh xạ Lorenz: $400$ cặp đầu tiên trong $800$ cặp $(z_n, z_{n+1})$ gồm các cực đại liên tiếp của $z(t)$ trên nghiệm từ $(1, 1, 1)$ với $20 < t \le 620$. Cả $800$ cặp đều nằm trên một đường cong mảnh có đỉnh gần $(38.6, 46.3)$, giữa các giá trị $31.1$ và $46.3$. Các đường thẳng khớp với hai sườn của nó có hệ số góc $1.48$ và $-1.51$. Đường chéo là nét đứt.
:::

Cả hai sườn của đường cong đều dốc hơn $1$. Vậy, giống như ánh xạ lều, ánh xạ Lorenz kéo giãn mọi khoảng nhỏ, và mọi chu trình của nó đều đẩy. Lorenz dùng điều này để lập luận rằng các nghiệm trên tập hút không tuần hoàn [@lorenz1963]. Lập luận đó không phải là một chứng minh: đường cong có một độ rộng nhỏ, và ánh xạ chỉ được xác định bằng tính toán. Phải mất gần bốn mươi năm để làm cho nó chặt chẽ.

::: theorem thm:chao-tucker (Tucker)
Cho $\sigma = 10$, $\rho = 28$ và $\beta = \frac83$. Hệ Lorenz có một miền bẫy chứa gốc tọa độ nhưng không chứa các điểm cân bằng $C_\pm$. Tập thu hút của nó chứa một quỹ đạo trù mật, và hệ có sự phụ thuộc nhạy cảm vào điều kiện ban đầu trên tập đó. Điều tương tự đúng với mọi tham số gần các giá trị này.
:::

Chứng minh của Tucker [@tucker2002] dùng máy tính để theo dõi các tập nghiệm với các cận chặt chẽ cho mọi sai số, và một dạng chuẩn gần gốc tọa độ, nơi máy tính không thể theo dõi các nghiệm. Nó đã trả lời bài toán thứ mười bốn trong các bài toán mà Smale đặt ra cho thế kỷ mới.

Hénon tìm một ánh xạ của mặt phẳng cho thấy cùng cấu trúc với ít tính toán hơn. Ánh xạ của ông là
$$ H(x, y) = (1 - a x^2 + y, \, b x) , \qquad a = 1.4 , \quad b = 0.3 . $$ {#eq:chao-henon}
Nó gấp mặt phẳng dọc theo một parabol, như ánh xạ logistic gấp khoảng, và nó co diện tích theo hệ số $|\det DH| = b$. Hénon đã kiểm tra rằng $H$ biến tứ giác với các đỉnh $(-1.33, 0.42)$, $(1.32, 0.133)$, $(1.245, -0.14)$ và $(-1.06, -0.5)$ vào phần trong của nó [@henon1976]. Tập thu hút của nó có diện tích $0$. @fig:chao-henon-zoom chỉ ra tập này ở ba tỉ lệ.

::: figure fig:chao-henon-zoom {fig=n10-chao-henon-zoom panels=3 width=1.0}
Tập hút Hénon từ $2 \cdot 10^6$ điểm của một quỹ đạo. (a) Toàn bộ tập hút, trong $[-1.5, 1.5] \times [-0.45, 0.45]$, với một hộp quanh điểm bất động $(0.6314, 0.1894)$. (b) Hộp $[0.55, 0.70] \times [0.15, 0.21]$: sáu sợi trong ba nhóm. (c) Hộp $[0.625, 0.64] \times [0.186, 0.192]$ lấy từ (b): mỗi sợi lại gồm vài sợi.
:::

Theo chiều ngang qua các sợi, tập hút trông như một tập Cantor, và dọc theo chúng thì như một đường cong. Các số mũ Lyapunov $0.4195$ và $-1.6235$ của nó từ @sec:chao-lyapunov gợi ý một tập hút lạ. Chưa biết nó có đúng là một tập hút lạ với các giá trị này của $a$ và $b$ hay không. Chương 9 nghiên cứu ánh xạ Hénon tại các tham số mà ở đó một móng ngựa làm cho động lực của nó rõ ràng như phép dịch.

::: check chk:chao-attractors
1. Tìm tập thu hút của miền bẫy $[-1, 1]$ của $f(x) = x/2$, và của miền bẫy $[-2, 2]$ của $f(x) = 2x/(1 + x^2)$.
2. Chứng minh rằng $H$ là một phép đồng phôi của mặt phẳng, và tìm nghịch đảo của nó.
3. Tại sao một miền bẫy của một ánh xạ cần $f(K)$ nằm trong phần trong của $K$, chứ không chỉ $f(K) \subseteq K$, để tập thu hút hút các điểm gần $K$?
:::
