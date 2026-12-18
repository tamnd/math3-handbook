---
title: Bài tập
source: content/N10-dynamical-systems/04-structural-stability/exercises.md
source_hash: "4d32ecf3"
translator: agent
reviewed_by: ""
---

::: exercise exr:sst-c1-distance {level=1}
1. Tìm $d_1(f, g)$ trên $[0, 1]$ với $f(x) = \frac x2$ và $g(x) = \frac x2 + 0.01 \sin 10x$.
2. Tìm $d_1(f, g)$ trên $[0, 1]$ với $f(x) = x^2$ và $g(x) = x^2 + \delta x^2(1 - x)$ với $\delta > 0$.
3. Với các ánh xạ đường tròn có các phép nâng $F(x) = 2x$ và $G(x) = 2x + 0.05 \sin 2\pi x + 1$, tìm $d_1(f, g)$.
:::

::: exercise exr:sst-cat-fixed {level=1}
Chứng tỏ rằng $0$ là điểm bất động duy nhất của ánh xạ con mèo, bằng cách giải $(A - I)x \in \mathbb{Z}^2$ với $x \in [0, 1)^2$. So sánh với $|\det(A - I)|$.
:::

::: exercise exr:sst-cat-fifth {level=1}
Tính quỹ đạo của $(\frac15, 0)$ dưới ánh xạ con mèo, và tìm chu kỳ nguyên tố của nó. Có bao nhiêu điểm của lưới $G_5$ nằm trên quỹ đạo này?
:::

::: exercise exr:sst-linear-line {level=1}
Cho $f(x) = x + a x(1 - x)$ trên $[0, 1]$ với $0 < |a| < 1$.

1. Chứng tỏ rằng $f$ là một vi phôi tăng của $[0, 1]$, và tìm các điểm bất động của nó cùng các nhân tử của chúng.
2. Suy ra từ @thm:sst-interval rằng $f$ là ổn định cấu trúc. Đầu mút nào hút các quỹ đạo khi $a > 0$?
3. Vì sao trường hợp $a = 0$ bị loại trừ?
:::

::: exercise exr:sst-cat-period-two {level=2}
1. Tính $A^2 - I$ với ánh xạ con mèo và định thức của nó.
2. Tìm năm nghiệm của $(A^2 - I)x \in \mathbb{Z}^2$ trong $[0, 1)^2$.
3. Chứng tỏ rằng bốn nghiệm khác $0$ tạo thành hai quỹ đạo có chu kỳ nguyên tố $2$.
:::

::: exercise exr:sst-cubic {level=2}
Điểm bất động $0$ của $f(x) = x + x^3$ không hyperbolic. Với $\varepsilon \in \mathbb{R}$ cho $g_\varepsilon(x) = x + x^3 - \varepsilon x$.

1. Chứng tỏ rằng $d_1(f, g_\varepsilon) = 2|\varepsilon|$ trên $[-1, 1]$.
2. Với $0 < \varepsilon < 1$, tìm các điểm bất động của $g_\varepsilon$ trong $[-1, 1]$, và chứng tỏ rằng chúng là hyperbolic. Những điểm nào hút?
3. Với $\varepsilon < 0$, chứng tỏ rằng $0$ là điểm bất động duy nhất của $g_\varepsilon$ trong $[-1, 1]$. Kết luận rằng kết luận của @thm:sst-persistence không đúng tại $0$: số điểm bất động gần $0$ không ổn định.
:::

::: exercise exr:sst-pendulum-connection {level=2}
Cho $x' = y$, $y' = -\sin x - \varepsilon y$ với $\varepsilon \ge 0$, và $E(x, y) = \frac12 y^2 - \cos x$.

1. Với $\varepsilon = 0$, chứng tỏ rằng các đường cong $y = \pm 2\cos(x/2)$, $-\pi < x < \pi$, là bất biến, và rằng chúng là các đường nối yên ngựa giữa các điểm yên ngựa $(-\pi, 0)$ và $(\pi, 0)$.
2. Với $\varepsilon > 0$, chứng tỏ rằng $\frac{d}{dt} E = -\varepsilon y^2$, và rằng không có quỹ đạo nào đi từ $(-\pi, 0)$ tới $(\pi, 0)$ hoặc theo chiều ngược lại.
3. Con lắc không tắt dần có ổn định cấu trúc trên một miền chứa $[-\pi, \pi] \times [-2, 2]$ không?
:::

::: exercise exr:sst-doubling-first-order {level=2}
Cho $F_\varepsilon(x) = 2x + \varepsilon \sin 2\pi x$ với $\varepsilon$ nhỏ, và cho $H_\varepsilon = I + u_\varepsilon$ là phép liên hợp của @thm:sst-expanding.

1. Viết $u_\varepsilon = \varepsilon u_1 + O(\varepsilon^2)$, và chứng tỏ từ @eq:sst-expanding-equation rằng $2u_1(x) - u_1(2x) = \sin 2\pi x$.
2. Giải phương trình này bằng chuỗi $u_1(x) = \sum_{k \ge 0} 2^{-k-1} \sin(2^{k+1} \pi x)$, và chứng tỏ rằng chuỗi hội tụ đều.
3. Giá trị lớn nhất của $u_1$ vào khoảng $0.665$. So sánh $0.12 \cdot 0.665$ với giá trị lớn nhất $0.0635$ của $h(x) - x$ trong @fig:sst-expanding, và giải thích sự khác biệt.
:::

::: exercise exr:sst-gradient-torus {level=2}
Cho $V(x, y) = \cos 2\pi x + \cos 4\pi y$ trên mặt xuyến.

1. Tìm tám điểm tới hạn của $V$, và phân loại chúng thành các điểm cực đại, cực tiểu và yên ngựa.
2. Tìm các đa tạp ổn định và không ổn định của các điểm yên ngựa của dòng gradient.
3. Chứng tỏ rằng dòng gradient là một hệ Morse-Smale.
:::

::: exercise exr:sst-persistence-family {level=2}
Với họ $f_\mu(x) = x + 0.2(\mu + x - x^3)$ của @ex:sst-fold-family:

1. Suy ra $p'(\mu) = 1/(3p^2 - 1)$ từ @eq:sst-branch, và một lần nữa bằng cách lấy đạo hàm $\mu = p^3 - p$.
2. Tại $\mu = 0$, điểm bất động $p = 1$ có $L = (f'(1) - 1)^{-1}$. Dùng @eq:sst-move để chặn khoảng dịch chuyển của nó với $\mu = 0.01$, và so sánh với $p'(0) \cdot 0.01$.
3. Chứng tỏ rằng một điểm bất động $p$ của $f_\mu$ là hút đúng khi $1/\sqrt3 < |p| < \sqrt{11/3}$.
:::

::: exercise exr:sst-periodic-persistence {level=3}
Cho $f$ là một ánh xạ $C^1$ của một tập mở $U \subseteq \mathbb{R}^n$ có một điểm tuần hoàn hyperbolic $p$ với chu kỳ nguyên tố $k$.

1. Cho $K \subseteq U$ compact với $f^j(K) \subseteq U$ khi $j < k$. Chứng tỏ rằng với mọi $\eta > 0$ có một $\varepsilon > 0$ sao cho $d_1(f, g) < \varepsilon$ trên một lân cận của $K \cup f(K) \cup \cdots \cup f^{k-1}(K)$ kéo theo $d_1(f^k, g^k) < \eta$ trên $K$. Dùng quy tắc dây chuyền và tính liên tục đều của $Df$ trên các tập compact.
2. Suy ra rằng mọi $g$ đủ gần $f$ theo nghĩa $C^1$ gần quỹ đạo của $p$ đều có một điểm tuần hoàn hyperbolic với chu kỳ nguyên tố $k$ gần $p$.
:::

::: exercise exr:sst-homoclinic-dense {level=3}
Với ánh xạ con mèo, viết mỗi $m \in \mathbb{Z}^2$ dưới dạng $m = a(m) e_u + b(m) e_s$.

1. Chứng tỏ rằng điểm $a(m) e_u$ của đường không ổn định, modulo $\mathbb{Z}^2$, cũng là một điểm của đường ổn định qua $0$. Vậy nó là một điểm đồng luân của $0$, trừ khi nó là $0$ trong $T^2$.
2. Chứng tỏ rằng $a(m) = \alpha m_1 + \beta m_2$ với $\alpha/\beta$ vô tỉ, và suy ra rằng các số $a(m)$ trù mật trong $\mathbb{R}$.
3. Dùng @prop:sst-cat-dense-lines, chứng tỏ rằng các điểm đồng luân của $0$ trù mật trong $T^2$.
:::

::: exercise exr:sst-expanding-reversing {level=3}
Cho $f$ là một ánh xạ $C^1$ của đường tròn với $f' < -1$, có bậc $d \le -2$.

1. Chứng tỏ rằng toán tử $S$ trong chứng minh của @thm:sst-expanding vẫn là một ánh xạ co.
2. Chứng tỏ rằng $H_n = F^n/d^n$ tăng với mọi $n$, và hoàn tất chứng minh rằng $f$ liên hợp với $E_d$.
3. Với $d = -2$ và $F(0) = 0$, tìm hai cung đóng vai trò của $[0, c)$ và $[c, 1)$ trong @eq:sst-coding.
:::

::: exercise exr:sst-upright-torus {level=3}
Dựng đứng một mặt xuyến, với độ cao $V(\theta, \varphi) = (R + r\cos\varphi) \sin\theta$, $R > r > 0$, trên mặt xuyến của các góc $(\theta, \varphi)$. Xét dòng gradient $\theta' = -\partial_\theta V$, $\varphi' = -\partial_\varphi V$ trong các tọa độ này.

1. Tìm bốn điểm tới hạn của $V$, các giá trị của chúng và loại của chúng.
2. Chứng tỏ rằng đường tròn $\varphi = \pi$ là bất biến, và rằng nó gồm hai điểm yên ngựa và hai đường nối yên ngựa.
3. Với $\delta \ne 0$ nhỏ, cho $V_\delta = V + \delta \sin\varphi$, một độ cao hơi nghiêng. Chứng tỏ rằng $V_\delta$ vẫn có bốn điểm tới hạn không suy biến, và giải thích vì sao lập luận của phần 2 không còn áp dụng được.
:::

::: exercise exr:sst-anosov {level=4 source=anosov1967}
Chuyên khảo của Anosov [@anosov1967] chứng minh tính ổn định cấu trúc của các hệ mà ngày nay mang tên ông.

1. Phát biểu định nghĩa của Anosov về một hệ U cho một vi phôi và cho một dòng, và kiểm tra rằng ánh xạ con mèo là một hệ như vậy.
2. Tìm định lý của ông về các dòng trắc địa. Ông đòi hỏi điều kiện nào về độ cong, và vì sao điều kiện đó cho một hệ U?
3. So sánh chứng minh tính ổn định cấu trúc của ông với chứng minh của @thm:sst-cat-map. Bước nào thay thế cho tính tuần hoàn của phép nâng?
:::

::: exercise exr:sst-peixoto-paper {level=4 source=peixoto1962}
Bài báo của Peixoto [@peixoto1962] chứng minh định lý được phát biểu ở @thm:sst-peixoto.

1. Phát biểu định lý chính của ông. Ông đặt những điều kiện nào lên các điểm kỳ dị, các quỹ đạo đóng và các đường phân lưu?
2. Ông dùng tô pô nào trên không gian các trường vectơ, và nó so với khoảng cách $C^1$ như thế nào?
3. Peixoto chứng minh tính trù mật bằng các thay đổi nhỏ của trường. Mô tả thay đổi loại bỏ một đường nối yên ngựa, và so sánh nó với @prop:sst-saddle-connection.
:::

::: exercise exr:sst-compute-periods {level=2 compute=true}
Dùng gói `torus`, hoặc chương trình của riêng bạn cho @alg:sst-cat-period, cho các việc sau.

1. Tính chu kỳ của ánh xạ con mèo trên lưới $N \times N$ với $2 \le N \le 200$. Kiểm tra rằng nó bằng một nửa chu kỳ Pisano $\pi(N)$ với $N \ge 3$, và tìm chu kỳ lớn nhất cùng giá trị $N$ tại đó nó xảy ra.
2. Chứng tỏ rằng $F_{m-1}^2 \equiv (-1)^m$ modulo $F_m$, từ đẳng thức Cassini $F_{m+1}F_{m-1} - F_m^2 = (-1)^m$. Suy ra rằng $M^m \equiv F_{m-1} I$ modulo $F_m$, và rằng chu kỳ trên lưới $F_m \times F_m$ chia hết $m$ nếu $m$ chẵn và chia hết $2m$ nếu $m$ lẻ.
3. Tính các chu kỳ với $N = 55$, $89$, $144$, $233$ và $377$, và so sánh với phần 2.
:::

::: exercise exr:sst-lean {level=2 lean=true}
Định nghĩa ma trận con mèo trong Lean dưới dạng `!![2, 1; 1, 1]` có kiểu `Matrix (Fin 2) (Fin 2) ℤ`. Chứng minh rằng định thức của nó bằng $1$ bằng `Matrix.det_fin_two_of`, rằng bình phương của nó là `!![5, 3; 3, 2]` bằng `Matrix.mul_fin_two`, và rằng $\det(A^2 - I) = -5$.
:::
