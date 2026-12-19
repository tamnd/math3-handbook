---
title: Hai ví dụ giải được chính xác
source: content/N10-dynamical-systems/13-julia-sets/02-jul-examples.md
source_hash: "d42d5c79"
translator: agent
reviewed_by: ""
---

Có hai thành viên của họ giải được trọn vẹn, $c = 0$ và $c = -2$. Chúng là hai thái cực của những gì theo sau: với một trường hợp, tập Julia là một đường cong trơn, với trường hợp kia, nó là một đoạn thẳng không có phần trong.

## Đường tròn

::: proposition prop:jul-circle (Ánh xạ bình phương)
Cho $c = 0$, nên $f(z) = z^2$.

1. $K_0$ là đĩa đơn vị đóng và $J_0$ là đường tròn đơn vị.
2. Trên $J_0$, với $z = e^{2\pi i t}$, ánh xạ là $t \mapsto 2t \bmod 1$, tức ánh xạ nhân đôi.
3. Các điểm của $J_0$ có chu kỳ chia hết $n$ là các căn $e^{2\pi i k/(2^n - 1)}$, $0 \le k < 2^n - 1$. Chúng trù mật trong $J_0$, và trên mỗi chu trình chu kỳ $n$, đạo hàm của $f^n$ có môđun $2^n$.
:::

::: proof
1. Ta có $|f^n(z)| = |z|^{2^n}$, đại lượng này dần tới $0$ nếu $|z| < 1$, giữ bằng $1$ nếu $|z| = 1$, và dần tới $\infty$ nếu $|z| > 1$. Vậy $K_0 = D_1$, có biên là đường tròn đơn vị.
2. $(e^{2\pi i t})^2 = e^{2\pi i \cdot 2t}$, và $e^{2\pi i s}$ chỉ phụ thuộc vào $s \bmod 1$.
3. Một điểm $z \ne 0$ thỏa mãn $f^n(z) = z$ khi và chỉ khi $z^{2^n - 1} = 1$. Các căn này cách đều nhau tại các góc $k/(2^n - 1)$ vòng, và chúng trù mật khi $n$ tăng, như trong @prop:orb-doubling-periodic. Theo quy tắc dây chuyền, $(f^n)'(z) = 2^n z^{2^n - 1}$, có môđun $2^n$ trên $J_0$.
:::

Vậy mọi quỹ đạo bên trong đường tròn dần tới điểm bất động $0$, mọi quỹ đạo bên ngoài dần tới $\infty$, và trên đường tròn ánh xạ là ánh xạ nhân đôi, hỗn loạn theo nghĩa của @def:chao-devaney. Đường tròn là nơi hai loại quỹ đạo gặp nhau. Một dịch chuyển nhỏ của $z$ ra khỏi đường tròn quyết định số phận của nó, trong khi các môđun $|f^n(z)|$ tách xa nhau với tốc độ $2^n$. @fig:jul-circle cho thấy các quỹ đạo ở cả hai phía.

Ánh xạ nhân đôi có một mã. Viết $t \in [0, 1)$ trong hệ nhị phân, $t = 0.t_1 t_2 t_3 \ldots$. Khi đó $2t \bmod 1 = 0.t_2 t_3 \ldots$, nên $f$ trên $J_0$ xóa chữ số đầu tiên, và đây là phép dịch của @def:symb-shift trên dãy các chữ số. Mã này không phải là một phép liên hợp: các góc nhị phân hữu hạn có hai khai triển, như $0.1000\ldots = 0.0111\ldots$, và ánh xạ từ các dãy lên đường tròn dán các cặp này lại. Các điểm tuần hoàn là các góc có khai triển tuần hoàn, như $1/7 = 0.001001\ldots$, có quỹ đạo $1/7, 2/7, 4/7$ xuất hiện trong @fig:jul-circle.

::: figure fig:jul-circle {fig=n10-jul-circle panels=1 width=0.7}
Các quỹ đạo của $z \mapsto z^2$. Từ $0.93\,e^{6\pi i/7}$, các môđun co về $0$ trong khi các góc chạy qua $3/7$, $6/7$, $5/7$ vòng; từ $1.04\,e^{0.05 i}$, các môđun tăng trong khi các góc nhân đôi. Trên đường tròn, tam giác nối chu trình các góc $1/7$, $2/7$, $4/7$.
:::

## Đoạn thẳng

Với $c = -2$, quỹ đạo tới hạn là $0, -2, 2, 2, \ldots$, rơi vào điểm bất động $2$. Ánh xạ $f(z) = z^2 - 2$ là ánh xạ Chebyshev, và một phép đổi biến biến nó thành ánh xạ bình phương.

::: theorem thm:jul-chebyshev (Ánh xạ Chebyshev)
Cho $f(z) = z^2 - 2$ và $h(w) = w + 1/w$.

1. $h$ là một song ánh từ $\{ w : |w| > 1 \}$ lên $\mathbb{C} \setminus [-2, 2]$, và $h(w^2) = f(h(w))$.
2. $f(2\cos t) = 2\cos 2t$, nên $[-2, 2]$ bất biến.
3. $K_{-2} = J_{-2} = [-2, 2]$.
:::

::: proof
1. Đẳng thức là $h(w)^2 - 2 = w^2 + 2 + w^{-2} - 2 = h(w^2)$. Cố định $z$. Phương trình $h(w) = z$ có dạng $w^2 - zw + 1 = 0$, có hai nghiệm với tích bằng $1$. Nếu $z = 2\cos t$ với $t$ thực thì các nghiệm là $e^{\pm it}$, cả hai có môđun $1$. Nếu một nghiệm có môđun $1$, chẳng hạn $e^{it}$, thì $z = e^{it} + e^{-it} = 2\cos t$. Vậy với $z \notin [-2, 2]$, không nghiệm nào có môđun $1$, và vì tích của chúng bằng $1$, đúng một nghiệm có môđun lớn hơn $1$. Đây là song ánh.
2. $4\cos^2 t - 2 = 2\cos 2t$.
3. Theo phần 2, quỹ đạo của các điểm thuộc $[-2, 2]$ ở lại trong $[-2, 2]$. Nếu $z \notin [-2, 2]$, viết $z = h(w)$ với $|w| > 1$. Theo phần 1 và quy nạp, $f^n(z) = h(w^{2^n})$, và $|h(w^{2^n})| \ge |w|^{2^n} - 1 \to \infty$. Vậy $K_{-2} = [-2, 2]$. Tập này không có phần trong trong $\mathbb{C}$, nên nó bằng biên của nó.
:::

Phần 2 cho $f^n(2\cos t) = 2\cos(2^n t)$, nên $f^n(z) = 2T_{2^n}(z/2)$ với đa thức Chebyshev của @def:sw-chebyshev-polynomial, và điều này giải thích tên gọi. Trên đoạn thẳng, góc $t$ nhân đôi, nên ở đó $f$ liên hợp với $t \mapsto 2t$ trên đường tròn, gập lại bởi $t \mapsto -t$. Ở bên ngoài, $h$ là một phép liên hợp từ $w \mapsto w^2$ trên $|w| > 1$ tới $f$ trên $\mathbb{C} \setminus [-2, 2]$, như @fig:jul-chebyshev cho thấy.

Phép liên hợp cũng cho tốc độ thoát của @eq:jul-escape-rate. Nếu $z = h(w)$ với $|w| > 1$ thì $f^n(z) = w^{2^n} + w^{-2^n}$, nên $2^{-n} \log |f^n(z)| \to \log |w|$ và $G_{-2}(z) = \log |w|$. Các đường mức của $G_{-2}$ là các elip của hình. Với $c = 0$, phép liên hợp là ánh xạ đồng nhất, và $G_0(z) = \log |z|$ bên ngoài đĩa đơn vị, với các đường tròn là đường mức. Trong cả hai trường hợp, các đường mức gần $K_c$ đi theo hình dạng của nó, và các hình vẽ thời gian thoát của chương này vẽ những đường cong như vậy.

::: figure fig:jul-chebyshev {fig=n10-jul-chebyshev panels=2 width=1.0}
Ánh xạ $h(w) = w + 1/w$. Bên trái, các đường tròn $|w| = r$ và các tia bên ngoài đường tròn đơn vị. Bên phải, ảnh của chúng: $h$ ánh xạ $|w| = r$ lên elip có các bán trục $r + 1/r$ và $r - 1/r$ và các tiêu điểm $\pm 2$, và ánh xạ đường tròn đơn vị lên $[-2, 2]$, phủ hai lần.
:::

Phép thế $z = 2 - 4x$ cho
$$ f(2 - 4x) = 2 - 16x + 16x^2 = 2 - 4L(x), \qquad L(x) = 4x(1 - x) , $$ {#eq:jul-logistic-chebyshev}
nên trên đoạn thẳng, $f$ là ánh xạ logistic với $\mu = 4$ (@def:logi-logistic-map), có tính hỗn loạn đến từ phép liên hợp của nó với ánh xạ lều (@prop:orb-tent-logistic). Các điểm bất động của $f$ là các nghiệm của $z^2 - z - 2 = 0$, tức $2$ và $-1$, với các đạo hàm $f'(2) = 4$ và $f'(-1) = -2$. Chúng tương ứng với các điểm bất động $x = 0$ và $x = 3/4$ của $L$, với cùng các đạo hàm, như một phép liên hợp đòi hỏi.

Hai ví dụ cho thấy hai hình dạng mà một tập Julia có thể có khi $c \in M$. Với $c = 0$, tập đặc có phần trong và $J_0$ bao quanh nó. Với $c = -2$, tập đặc toàn là biên. Trong cả hai trường hợp, $J_c$ là bao đóng của các điểm tuần hoàn, ánh xạ trên $J_c$ hỗn loạn, và mọi điểm tuần hoàn trong $J_c$ đều đẩy. @sec:jul-basins và @sec:jul-properties cho thấy các đặc điểm này đúng với mọi $c$.

::: check chk:jul-examples
1. Hãy tìm các điểm chu kỳ $2$ của $z \mapsto z^2$ và của $z \mapsto z^2 - 2$.
2. Điểm $w$ nào với $|w| > 1$ được $h$ gửi tới $z = 3$?
3. Chứng minh rằng $f^n(z) \to \infty$ với mọi $z$ nằm ngoài $[-2, 2]$ khi $c = -2$, chỉ dùng $|h(w)| \ge |w| - 1/|w|$.
:::
