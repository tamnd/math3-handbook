---
title: Đường tròn bất biến
source: content/N10-dynamical-systems/12-area-preserving/05-apm-kam.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

@fig:apm-birkhoff phóng to một dải của mặt trụ với ánh xạ chuẩn tại $K = 0.8$. Hai đường cong cắt ngang dải từ bên này sang bên kia, và ánh xạ quay chúng những lượng khác nhau. Giữa chúng là một chuỗi ba đảo quanh một quỹ đạo tuần hoàn, với một quỹ đạo tuần hoàn thứ hai nằm ở các khe của chuỗi.

::: figure fig:apm-birkhoff {fig=n10-apm-birkhoff panels=1 width=1.0}
Ánh xạ chuẩn tại $K = 0.8$ trên dải $1.2 \le r \le 3.2$. Các quỹ đạo xuất phát từ $(\pi, r)$ với $13$ giá trị của $r$ từ $2.1$ tới $2.7$, theo dõi trong $3000$ bước. Các quỹ đạo từ $r = 2.1$ và $r = 2.7$ (màu nhấn) lấp đầy các đường tròn bất biến với số quay $0.291$ và $0.425$. Các chấm là quỹ đạo kiểu $1/3$ qua $\theta = \pi$, với thặng dư $0.15$, tại tâm của ba đảo. Các chấm rỗng là quỹ đạo kiểu $1/3$ qua $\theta = 0$, với thặng dư $-0.15$, nơi các đảo gặp nhau.
:::

Một **đường tròn bất biến** của một ánh xạ của mặt trụ là một đường cong đóng đi một vòng quanh mặt trụ và được ánh xạ biến lên chính nó. Các đường $r = c$ là các đường tròn bất biến của $T_0$. Birkhoff đã chứng minh rằng một đường tròn bất biến của một ánh xạ xoắn là đồ thị $r = g(\theta)$ của một hàm liên tục [@meiss1992]. Hạn chế của ánh xạ lên nó là một phép đồng phôi của đường tròn, nên nó có một số quay $\rho$ (@def:rotn-rotation-number), đo bằng số vòng.

## Định lý Poincaré-Birkhoff

Giữa hai đường tròn bất biến, ánh xạ quay một đường ít hơn $1/3$ vòng mỗi bước, và đường kia nhiều hơn. Năm 1912 Poincaré phát biểu rằng điều này buộc phải có các quỹ đạo tuần hoàn kiểu $1/3$ giữa chúng [@poincare1912], và Birkhoff chứng minh điều đó một năm sau [@birkhoff1913a].

::: remark rem:apm-poincare-birkhoff (Định lý Poincaré-Birkhoff)
Cho $F$ là một phép đồng phôi bảo toàn diện tích của hình vành khăn $\mathbb{S} \times [a, b]$, biến mỗi đường tròn biên lên chính nó. Giả sử một phép nâng dời các điểm của $r = a$ theo chiều $\theta$ giảm và các điểm của $r = b$ theo chiều $\theta$ tăng. Khi đó $F$ có ít nhất hai điểm bất động.
:::

Ta phác thảo chứng minh cho một ánh xạ xoắn. Trên mỗi đoạn theo phương bán kính $\theta = c$, độ dời $\theta' - \theta$ tăng theo $r$, từ một giá trị âm tới một giá trị dương, nên nó bằng không tại đúng một điểm $(c, g(c))$. Đường cong $C$ gồm các điểm này đi vòng quanh hình vành khăn, và $F$ dời mỗi điểm của nó theo phương bán kính. Vậy $F(C)$ cũng là một đồ thị $r = \tilde g(\theta)$. Miền giữa $r = a$ và $C$ đi tới miền giữa $r = a$ và $F(C)$, với cùng diện tích, nên $g - \tilde g$ có tích phân bằng $0$ trên một vòng. Nếu nó không đồng nhất bằng không thì nó đổi dấu, nên nó có ít nhất hai không điểm, và mỗi không điểm là một điểm bất động.

Áp dụng cho $F^q$ dịch đi $-2\pi p$, định lý cho các quỹ đạo kiểu $p/q$ trong mọi dải giữa hai đường tròn bất biến có số quay nằm ở hai phía của $p/q$. Với ánh xạ xoắn, Birkhoff tìm được ít nhất hai quỹ đạo như vậy [@katok1995]. Trong @fig:apm-birkhoff, chúng là các quỹ đạo tìm được như một điểm cực tiểu và một điểm yên ngựa của $W$ trong @sec:apm-twist. Vậy các đường tròn bất biến có số quay hữu tỉ là hiếm: chúng vỡ thành các chuỗi đảo. Các đường tròn có số quay vô tỉ tồn tại tiếp khi số đó được xấp xỉ kém bởi các phân số.

## Định lý Kolmogorov, Arnold và Moser

Một số vô tỉ $\omega$ thỏa mãn điều kiện Diophantus với các hằng số $c > 0$ và $\nu \ge 2$ nếu
$$ \Big| \omega - \frac{p}{q} \Big| \ge \frac{c}{q^\nu} \qquad \text{for all integers } p \text{ and } q \ge 1 . $$ {#eq:apm-diophantine}
Tỉ số vàng $\omega = (\sqrt5 - 1)/2$ thỏa mãn nó với $\nu = 2$. Trên các $q \le 1000$, giá trị nhỏ nhất của $q^2 |\omega - p/q|$ là $0.381966$, tại $q = 1$. Với các mẫu số Fibonacci $q = 2, 3, 5, 8, 13$, các giá trị là $0.472136$, $0.437694$, $0.450850$, $0.445825$ và $0.447744$, và chúng tiến tới $1/\sqrt5 = 0.447214$.

::: theorem thm:apm-kam (Định lý KAM cho ánh xạ chuẩn)
Cho $\omega \in (0, 1)$ thỏa mãn điều kiện Diophantus. Tồn tại một $K_0 > 0$ sao cho với $|K| < K_0$, ánh xạ chuẩn $T_K$ có một đường tròn bất biến $r = g(\theta)$, với $g$ giải tích thực, trên đó $T_K$ liên hợp với phép quay một góc $2\pi\omega$.
:::

Kolmogorov công bố định lý cho các dòng với hàm Hamilton giải tích [@kolmogorov1954], và Arnold chứng minh nó [@arnold1963]. Moser chứng minh phiên bản cho ánh xạ xoắn của một hình vành khăn [@moser1962]. Khi $K \to 0$, các đường tròn của định lý lấp đầy toàn bộ một dải bị chặn trừ một phần có diện tích tiến tới $0$ [@meiss1992]. Vậy với $K$ nhỏ, hầu hết các quỹ đạo là chính quy, như tại $K = 0.5$ trong @fig:apm-standard.

## Đường tròn bất biến cuối cùng

Greene tìm ra một phép thử cho một đường tròn có số quay $\omega$ mà máy tính có thể áp dụng [@greene1979]. Cho $p/q$ chạy qua các xấp xỉ tốt nhất của $\omega$, tức các tỉ số Fibonacci đối với tỉ số vàng. Quỹ đạo kiểu $p/q$ qua $\theta = \pi$ có thặng dư
$$ R = \frac{2 - \operatorname{tr} M}{4} , \qquad M = DT_K^q \text{ at a point of the orbit} . $$ {#eq:apm-residue}
Theo @prop:apm-trace, quỹ đạo là eliptic khi $0 < R < 1$ và hyperbolic khi $R < 0$ hoặc $R > 1$. Hàm `Residue` của gói `symplectic` tính nó từ quỹ đạo mà `PeriodicOrbit` tìm được:

| $p/q$ | $K = 0.93$ | $K = 0.95$ | $K = 0.9716$ | $K = 1$ |
|---|---|---|---|---|
| $3/5$ | $0.194$ | $0.216$ | $0.242$ | $0.2799$ |
| $8/13$ | $0.1379$ | $0.1829$ | $0.2465$ | $0.3617$ |
| $21/34$ | $0.05366$ | $0.1128$ | $0.2484$ | $0.6875$ |
| $55/89$ | $0.004404$ | $0.03101$ | $0.2487$ | $3.776$ |
| $144/233$ | $6.262 \times 10^{-6}$ | $0.001038$ | $0.2477$ | $388$ |
| $233/377$ | $9 \times 10^{-9}$ | $3.471 \times 10^{-5}$ | $0.2466$ | $4.004 \times 10^{4}$ |

Tiêu chuẩn Greene nói rằng đường tròn tồn tại khi các thặng dư tiến tới $0$, và nó đã vỡ khi các thặng dư tăng không bị chặn. Gần giá trị tới hạn, chúng ở gần $0.25$. Bảng cho thấy cả ba kiểu hành vi, và Greene xác định giá trị tới hạn tại $K \approx 0.9716$. Trong @fig:apm-opening, tại $K = 0.97$, quỹ đạo kiểu $377/610$ có thặng dư $0.08$ và nằm gần đường tròn vàng. Tiêu chuẩn này được nhiều bằng chứng ủng hộ nhưng chưa được chứng minh trong trường hợp tổng quát. MacKay và Percival đã chứng minh rằng $T_K$ không có đường tròn bất biến nào khi $K > 63/64$ [@mackay1985], cải thiện chặn $K > 4/3$ của Mather [@mather1984]. Trên giá trị tới hạn, không đường tròn nào cắt ngang mặt trụ, và một quỹ đạo có thể leo lên theo $r$ không giới hạn.

::: check chk:apm-kam
1. Những đường tròn bất biến nào của $T_0$ có số quay $\frac13$? Chúng có gồm các điểm tuần hoàn không?
2. Giải thích vì sao không số hữu tỉ nào thỏa mãn @eq:apm-diophantine.
3. Tìm thặng dư của điểm bất động $(0, 0)$ của $T_K$, xem như một quỹ đạo kiểu $0/1$.
:::
