---
title: "Lời giải"
source: content/A20-kac-moody-algebras/08-macdonald-identities/solutions.md
source_hash: "7cca9707"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:macd-opening

1. Các phân hoạch của $8$ thành các phần phân biệt là $8$; $7 + 1$, $6 + 2$, $5 + 3$; $5 + 2 + 1$ và $4 + 3 + 1$. Ba phân hoạch có số phần chẵn và ba phân hoạch có số phần lẻ. Vậy hệ số của $q^8$ trong $\varphi(q)$ là $3 - 3 = 0$, đúng như @eq:macd-euler-expansion.
2. Ở đây $c_0, \dots, c_4 = 1, -1, -1, 0, 0$. Các bộ ba có thứ tự có tổng $4$ và không có giá trị bằng không là $3$ thứ tự của $(2, 2, 0)$, với giá trị $c_2^2 = 1$, và $3$ thứ tự của $(2, 1, 1)$, với giá trị $c_2 c_1^2 = -1$. Vậy hệ số là $3 - 3 = 0$, đúng như @eq:macd-cube-expansion.
:::

::: answer chk:macd-triple

1. Bắt đầu với $j(1) = 0$. Nhân tử $r_0$ ở bên phải tác động trước: $\sigma_0(0) = 1$. Sau đó $\sigma_1(1) = -2$ và $\sigma_0(-2) = 3$. Vậy $j(r_0r_1r_0) = 3$, và điểm tương ứng là $E(3) = (T_3, T_2) = (6, 3)$. Dấu $(-1)^3 = -1$ khớp với $\varepsilon(r_0r_1r_0) = (-1)^3$.
2. Độ cao của $E(j)$ là $T_j + T_{j-1} = j^2$. Vậy độ cao $16$ cho $j = 4$ và $j = -4$, với các điểm $E(4) = (10, 6)$ và $E(-4) = (T_{-4}, T_{-5}) = (6, 10)$. Đường đi $0, -1, 2, -3, 4$ dùng $\sigma_1, \sigma_0, \sigma_1, \sigma_0$ theo thứ tự này, nên $j = 4$ thuộc về $w = r_0r_1r_0r_1$. Đường đi $0, 1, -2, 3, -4$ cho $w = r_1r_0r_1r_0$ ứng với $j = -4$. Cả hai đều có dấu $+$.
:::

::: answer chk:macd-classical

1. Lấy $u = q$ và $v = q^4$. Số hạng của $j$ nhận số mũ $T_j + 4T_{j-1} = \frac{j(j+1)}{2} + 2j(j - 1) = \frac{j(5j - 3)}{2}$. Các nhân tử trở thành $1 - q^{5n-4}$, $1 - q^{5n-1}$ và $1 - q^{5n}$, nên
$$ \prod_{n \ge 1} (1 - q^{5n-4})(1 - q^{5n-1})(1 - q^{5n}) = \sum_{j \in \mathbb{Z}} (-1)^j q^{j(5j-3)/2} . $$
2. Bổ đề cần $a, b \in qS[\![q]\!]$, và $1$ không thuộc $qS[\![q]\!]$. Với $u = v = 1$, mọi đơn thức $u^iv^j$ đều đi tới $1$, nên hệ số của $q^0$ sẽ là một tổng vô hạn. Ở vế trái, nhân tử của $n = 1$ trong họ ở giữa sẽ trở thành $1 - 1 = 0$.
:::

::: answer chk:macd-affine

1. Với $\mathfrak{sl}_2$ ta có $|\alpha|^2 = 2$, $h^\vee = 2$ và $\dot\rho = \alpha/2$. Với $\lambda = -2\alpha$, $\lambda + \dot\rho = -\frac32\alpha$. Phép phản xạ $r$ biến nó thành $\frac32\alpha = \alpha + \dot\rho$, nên $\dot w = r$ và $\mu = \alpha$. Vậy $\dot\chi(-2\alpha) = -\operatorname{ch} L(\alpha) = -(e^\alpha + 1 + e^{-\alpha})$. Ngoài ra $n(-\alpha) = (\dot\rho \mid -\alpha) + |\alpha|^2 = -1 + 2 = 1$. Ở vế trái của @eq:macd-identity, hệ số của $q$ là $-1 - e^\alpha - e^{-\alpha}$, và đó là cùng một phần tử.
2. Ánh xạ $e^\alpha \mapsto e^{\dot w\alpha}$ hoán vị các nhân tử $1 - q^ne^\alpha$, $\alpha \in \dot\Delta$, vì $\dot w$ hoán vị $\dot\Delta$. Các nhân tử $(1 - q^n)^\ell$ không đổi. Vậy hệ số của mỗi lũy thừa của $q$ ở vế phải là một phần tử $\dot W$-bất biến của $\mathbb{Z}[\dot Q]$. Điều này khớp với @def:macd-chi: mỗi $\dot\chi(h^\vee\beta)$ bằng $0$ hoặc bằng $\pm$ một đặc trưng, và các đặc trưng là $\dot W$-bất biến.
:::

::: answer chk:macd-eta

1. Với $x = 1 + 3(2a - b)$ và $y = 1 + 3(2b - a)$, ta cần $x^2 + xy + y^2 = 9 \cdot 10 + 3 = 93$. Vì $4(x^2 + xy + y^2) = (2x + y)^2 + 3y^2$, ta được $3y^2 \le 372$, nên $|y| \le 11$, và theo cùng cách đó $|x| \le 11$. Trong hình hộp này có mười hai nghiệm. Chỉ có hai nghiệm với $x \equiv y \equiv 1 \pmod 3$ và $x \equiv y \pmod 9$, đó là $(x, y) = (-11, 7)$ và $(7, -11)$. Chúng đến từ $\beta = (-2, 0)$ và $\beta = (0, -2)$. Với cả hai, $d(3\beta) = \frac{(-11) \cdot 7 \cdot (-4)}{2} = 154$, và $154 + 154 = 308$.
2. Với $\beta = (-1, 0)$, $\lambda + \dot\rho$ có $(x, y) = (-5, 4)$. Trong các tọa độ này $r_1(x, y) = (-x, x + y)$ và $r_2(x, y) = (x + y, -y)$. Vậy $r_1$ cho $(5, -1)$, và sau đó $r_2$ cho $(4, 1)$, tức là $\mu + \dot\rho$ với $\mu$ trội. Vậy $\dot w = r_2r_1$ (với $r_1$ tác động trước), $\varepsilon(\dot w) = 1$ và $\mu$ là trọng có $(x, y) = (3, 0)$, tức là ba lần trọng cơ bản thứ nhất. Với $(x, y) = (4, 1)$ cho $\mu + \dot\rho$, số chiều của nó là $\frac{4 \cdot 1 \cdot 5}{2} = 10$, đúng như trong bảng.
:::

::: answer chk:macd-strange

1. $\dot\rho = \frac12\big((\varepsilon_1 + \varepsilon_2) + (\varepsilon_1 - \varepsilon_2) + \varepsilon_1 + \varepsilon_2\big) = \frac32\varepsilon_1 + \frac12\varepsilon_2$, nên $|\dot\rho|^2 = \frac94 + \frac14 = \frac52$. Với $B_2$, $h^\vee = 3$ và $\dim \dot{\mathfrak{g}} = 10$, và $\frac{3 \cdot 10}{12} = \frac52$. Với @eq:macd-trace: $(a + b)^2 + (a - b)^2 + a^2 + b^2 = 3(a^2 + b^2) = h^\vee|\lambda|^2$.
2. Ánh xạ $\dot w \mapsto \dot w\dot w_0$ là một song ánh của $\dot W$. Vì $\dot w_0\dot\rho = -\dot\rho$, ta được $L_{\dot w\dot w_0\dot\rho} = -L_{\dot w\dot\rho}$, và $\varepsilon(\dot w\dot w_0) = (-1)^N\varepsilon(\dot w)$. Vậy $F_k = (-1)^{N+k}F_k$. Khi $N + k$ lẻ, điều này cho $2F_k = 0$, nên $F_k = 0$.
:::

::: answer chk:macd-more

1. Hệ số bằng $0$ ở cả hai vế. Ở vế phải, $k(3k - 1)/2$ nhận các giá trị $0, 1, 2, 5, 7, \dots$ với $k = 0, 1, -1, 2, -2, \dots$, và không bao giờ nhận giá trị $3$. Ở vế trái, tách nhân tử $1 - z$ ra. Modulo $q^4$, tích của các nhân tử còn lại là
$$ 1 - q\,(z^{-2} + z^{-1} + 1 + z + z^2) + q^2\,(z^{-3} + \dots + z^3) + 0 \cdot q^3 . $$
Nhân với $1 - z$, ta được $(1 - z) + q(z^3 - z^{-2}) + q^2(z^{-3} - z^4)$, và đó là vế phải modulo $q^4$.
2. Các phần $7$ và $8$ là $\equiv 2, 3 \pmod 5$, nên chúng thuộc về $H$, đến từ trọng $3\Lambda_0$. Các phân hoạch của $8$ thành các phần $\equiv 2, 3 \pmod 5$ là $8$, $3 + 3 + 2$ và $2 + 2 + 2 + 2$. Vậy hệ số của $q^8$ trong $H$ là $3$.
:::

## Bài tập

::: solution exr:macd-pentagonal-exponents
Số mũ $g(j) = j(3j - 1)/2$ có dấu $(-1)^j$:

| $j$ | $1$ | $-1$ | $2$ | $-2$ | $3$ | $-3$ | $4$ | $-4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $g(j)$ | $1$ | $2$ | $5$ | $7$ | $12$ | $15$ | $22$ | $26$ |
| dấu | $-$ | $-$ | $+$ | $+$ | $-$ | $-$ | $+$ | $+$ |

Cùng với $g(0) = 0$, đây là các số hạng $1 - q - q^2 + q^5 + q^7 - q^{12} - q^{15} + q^{22} + q^{26}$ của @eq:macd-euler-expansion.
:::

::: solution exr:macd-theta-four
Các đơn thức $u^iv^j$ đi tới $q^{i + 3j}$, nên @lem:macd-substitution áp dụng được. Các nhân tử trở thành $1 - q^n q^{3n-3} = 1 - q^{4n-3}$, $1 - q^{n-1}q^{3n} = 1 - q^{4n-1}$ và $1 - q^{4n}$. Số hạng của $j$ nhận số mũ
$$ T_j + 3T_{j-1} = \frac{j(j + 1)}{2} + \frac{3j(j - 1)}{2} = 2j^2 - j = j(2j - 1) . $$
Với $j = 0, 1, -1, 2, -2, 3$ các số mũ là $0, 1, 3, 6, 10, 15$, và số mũ tiếp theo là $21$. Vậy cả hai vế đều là
$$ 1 - q - q^3 + q^6 + q^{10} - q^{15} + \cdots . $$
Ở vế trái, tích của các $1 - q^m$ với $m \le 15$ và $m \not\equiv 2 \pmod 4$ cho cùng các số hạng đến $q^{15}$. Các số mũ là các số tam giác: $j(2j - 1) = T_{2j-1}$ với $j \ge 1$ và $T_{-2j}$ với $j \le 0$. Các dấu lần lượt là $+, -, -, +, +, -, \dots$.
:::

::: solution exr:macd-partition-numbers
Với mỗi $n$, $1/(1 - q^n) = \sum_{k \ge 0} q^{nk}$. Một phân hoạch chính là một cách chọn số $k_n$ các phần bằng $n$, với chỉ hữu hạn $k_n \ne 0$. Vậy tích của các chuỗi này trên $n \ge 1$ là $\sum_m p(m) q^m$, và $\varphi(q) \sum_m p(m) q^m = 1$.

Theo @eq:macd-euler, hệ số của $q^n$ trong tích này là $\sum_j (-1)^j p(n - g(j))$. Với $n \ge 1$ hệ số này bằng $0$. Số hạng của $j = 0$ là $p(n)$, nên $p(n) = \sum_{j \ne 0} (-1)^{j+1} p(n - g(j))$. Các giá trị $g(j)$ cùng với dấu của chúng là các giá trị của @exr:macd-pentagonal-exponents. Điều này cho

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p(n)$ | $1$ | $1$ | $2$ | $3$ | $5$ | $7$ | $11$ | $15$ | $22$ | $30$ | $42$ | $56$ | $77$ |

Chẳng hạn, $p(12) = p(11) + p(10) - p(7) - p(5) + p(0) = 56 + 42 - 15 - 7 + 1 = 77$.
:::

::: solution exr:macd-rho-sln
Các nghiệm dương là $\varepsilon_i - \varepsilon_j$ với $i < j$. Trong tổng của chúng, $\varepsilon_i$ xuất hiện $n - i$ lần với dấu $+$ và $i - 1$ lần với dấu $-$. Vậy
$$ \dot\rho = \sum_{i=1}^n \frac{n + 1 - 2i}{2}\, \varepsilon_i = \Big( \frac{n - 1}{2}, \frac{n - 3}{2}, \dots, -\frac{n - 1}{2} \Big) , $$
và các tọa độ của nó có tổng bằng $0$. Đặt $c = (n + 1)/2$. Khi đó
$$ |\dot\rho|^2 = \sum_{i=1}^n (i - c)^2 = \frac{n(n + 1)(2n + 1)}{6} - 2c\,\frac{n(n + 1)}{2} + nc^2 = \frac{n(n^2 - 1)}{12} . $$
Các nghiệm có $|\varepsilon_i - \varepsilon_j|^2 = 2$, nên tích trong chuẩn chính là dạng chuẩn hóa. Với $h^\vee = n$ và $\dim \mathfrak{sl}_n = n^2 - 1$, @eq:macd-strange cho cùng giá trị đó.
:::

::: solution exr:macd-triangular-sum
Đồng nhất thức $G = H$ đúng trong $\mathbb{Z}[v][\![u]\!]$. Nhận xét sau @lem:macd-substitution cho phép $v \mapsto -1 \in \mathbb{Z}$ và $u \mapsto -q \in q\mathbb{Z}[\![q]\!]$.

Trong $H$, tổng $1 + v + \dots + v^{2j}$ có $2j + 1$ số hạng, nên nó trở thành $1$. Số hạng của $j$ nhận dấu $(-1)^{j + T_j + T_{j-1}} = (-1)^{j + j^2} = 1$. Vậy $H$ trở thành $\sum_{j \ge 0} q^{T_j}$.

Trong $G$, nhân tử $1 - u^nv^{n-1}$ trở thành $1 - (-1)^{2n-1}q^n = 1 + q^n$. Theo cùng cách đó, $1 - u^nv^{n+1}$ trở thành $1 + q^n$, và $1 - u^nv^n$ trở thành $1 - q^n$. Vậy $G$ trở thành
$$ \prod_{n \ge 1} (1 + q^n)^2(1 - q^n) = \prod_{n \ge 1} (1 - q^{2n}) \cdot \prod_{n \ge 1} (1 + q^n) . $$
Chứng minh của @cor:macd-gauss chỉ ra $\prod_{n \ge 1}(1 + q^n) = 1/\prod_{n \ge 1}(1 - q^{2n-1})$. Điều này cho vế tích.
:::

::: solution exr:macd-cube-derivative
Cho $S = \mathbb{Z}[z, z^{-1}]$. Nhận xét sau @lem:macd-substitution cho phép $u \mapsto q/z \in qS[\![q]\!]$ và $v \mapsto z \in S$ trong $\mathbb{Z}[v][\![u]\!]$. Các nhân tử trở thành $1 - z^{-1}q^n$, $1 - zq^{n-1}$ và $1 - q^n$. Số hạng của $j$ trở thành $(-1)^jq^{T_j}z^{-j}$. Thay $j$ bởi $-j$, và dùng $T_{-j} = T_{j-1}$:
$$ \Theta(z) = \prod_{n \ge 1} (1 - q^n)(1 - zq^{n-1})(1 - z^{-1}q^n) = \sum_{j \in \mathbb{Z}} (-1)^j z^j q^{j(j-1)/2} \quad \text{trong } S[\![q]\!] . $$
Nhân tử với $n = 1$ trong họ ở giữa là $1 - z$. Vậy $\Theta(z) = (1 - z)G(z)$, trong đó $G(z)$ là ảnh của chuỗi $G$ trong chứng minh của @cor:macd-jacobi.

Cho $D$ là đạo hàm $d/dz$ trên $S$, áp dụng cho từng hệ số của một chuỗi trong $S[\![q]\!]$. Nó cộng tính và thỏa mãn quy tắc đạo hàm của tích. Vậy $D\Theta = -G(z) + (1 - z)DG$. Bây giờ đặt $z = 1$ trong từng hệ số. Đây là một đồng cấu vành $S[\![q]\!] \to \mathbb{Z}[\![q]\!]$, và nó triệt tiêu số hạng thứ hai. Nó biến $G(z)$ thành $\varphi(q)^3$, như trong chứng minh của @cor:macd-jacobi. Ở vế tổng, mỗi lũy thừa của $q$ chỉ có hữu hạn số hạng, nên
$$ -\varphi(q)^3 = \sum_{j \in \mathbb{Z}} (-1)^j j\, q^{j(j-1)/2} \quad \text{trong } \mathbb{Z}[\![q]\!] . $$
Ánh xạ $j \mapsto 1 - j$ biến $\{j \ge 1\}$ lên $\{j \le 0\}$ và giữ nguyên $j(j - 1)/2$. Các số hạng của $j$ và $1 - j$ cho $(-1)^j j + (-1)^{1-j}(1 - j) = (-1)^j(2j - 1)$. Vậy $\varphi^3 = \sum_{j \ge 1} (-1)^{j+1}(2j - 1)q^{j(j-1)/2}$. Với $j = k + 1$, đây là @eq:macd-cube.
:::

::: solution exr:macd-phi8-pairs
Với $\beta = a\alpha_1 + b\alpha_2$, $(\dot\rho \mid \beta) = a + b$ và $|\beta|^2 = 2a^2 - 2ab + 2b^2$. Với $h^\vee = 3$, @eq:macd-exponent cho
$$ n(\beta) = a + b + 3(a^2 - ab + b^2) . $$
Vì $M = \dot Q$, tổng chạy trên mọi $(a, b) \in \mathbb{Z}^2$. Theo @sec:macd-eta, hệ số là $d(3\beta) = xy(x + y)/2$ với $x = 1 + 6a - 3b$ và $y = 1 + 6b - 3a$. Vậy
$$ \varphi(q)^8 = \sum_{(a, b) \in \mathbb{Z}^2} \frac{(1 + 6a - 3b)(1 + 6b - 3a)(2 + 3a + 3b)}{2}\, q^{a + b + 3(a^2 - ab + b^2)} . $$
Chẳng hạn, $(a, b) = (-1, -1)$ cho $x = y = -2$, hệ số $-8$ và số mũ $1$.
:::

::: solution exr:macd-phi8-zeros
Chương trình của @sec:macd-eta cho các hệ số của $q^0, \dots, q^{30}$:
$$ \begin{aligned} &1, -8, 20, 0, -70, 64, 56, 0, -125, -160, 308, 0, 110, 0, -520, 0, \\ &57, 560, 0, 0, 182, -512, -880, 0, 1190, -448, 884, 0, 0, 0, -1400 . \end{aligned} $$
Vậy với $n \le 30$, hệ số bằng $0$ tại đúng các $n = 3, 7, 11, 13, 15, 18, 19, 23, 27, 28, 29$.

Một số hạng với $n(\beta) = n$ cần các số nguyên $x, y$ với $x^2 + xy + y^2 = 9n + 3$. Các $n \equiv 3 \pmod 4$ đã bị loại trừ trong @sec:macd-eta. Các số còn lại là $13$, $18$, $28$ và $29$, với $9n + 3 = 120$, $165$, $255$ và $264$. Ba số đầu tiên trong các số này chia hết cho $5$ nhưng không chia hết cho $25$.

Giả sử $5$ chia hết $x^2 + xy + y^2$. Khi đó $5$ chia hết $4(x^2 + xy + y^2) = (2x + y)^2 + 3y^2$. Nếu $5 \nmid y$, thì $\big((2x + y)/y\big)^2 \equiv -3 \equiv 2 \pmod 5$. Nhưng các số chính phương modulo $5$ là $0$, $1$ và $4$. Vậy $5 \mid y$, khi đó $5 \mid 2x$, và do đó $5 \mid x$. Khi đó $25$ chia hết $x^2 + xy + y^2$. Vậy không số nào trong $120$, $165$, $255$ có dạng này, và không có $\beta$ nào có $n(\beta) = 13$, $18$ hoặc $28$.

Với $n = 29$, giả sử $x^2 + xy + y^2 = 264$. Số này chẵn, nên $x$ và $y$ đều chẵn, như trong @sec:macd-eta. Đặt $x = 2x'$ và $y = 2y'$. Khi đó $x'^2 + x'y' + y'^2 = 66$. Số này lại chẵn, nên nó phải chia hết cho $4$, nhưng $66$ thì không. Vậy không có $\beta$ nào có $n(\beta) = 29$.
:::

::: solution exr:macd-dimensions
Các số chiều là $\ell(\ell + 2)$ với $A_\ell$, $\ell(2\ell + 1)$ với $B_\ell$ và $C_\ell$, $\ell(2\ell - 1)$ với $D_\ell$, và $14$, $52$, $78$, $133$, $248$ với $G_2$, $F_4$, $E_6$, $E_7$, $E_8$. Lấy $B_\ell$ với $\ell \ge 2$, $C_\ell$ với $\ell \ge 3$ và $D_\ell$ với $\ell \ge 4$, để mỗi đại số xuất hiện đúng một lần. Các giá trị không quá $80$ là:

| kiểu | số chiều |
| --- | --- |
| $A_\ell$ | $3, 8, 15, 24, 35, 48, 63, 80$ |
| $B_\ell$ | $10, 21, 36, 55, 78$ |
| $C_\ell$ | $21, 36, 55, 78$ |
| $D_\ell$ | $28, 45, 66$ |
| các kiểu khác | $14, 52, 78$ |

Vậy $m = 3, 8, 10, 14, 15, 21, 24, 28, 35, 36, 45, 48, 52, 55, 63, 66, 78, 80$. Hai kiểu cho $21$ ($B_3$, $C_3$), $36$ ($B_4$, $C_4$) và $55$ ($B_5$, $C_5$). Ba kiểu cho $78$: $B_6$, $C_6$ và $E_6$. Với các $m$ này, @eq:macd-eta cho hai hoặc ba tổng khác nhau cho cùng một $\varphi^m$.
:::

::: solution exr:macd-trace-sln
Với mọi số thực,
$$ \sum_{i < j} (\lambda_i - \lambda_j)^2 = \frac12 \sum_{i, j} (\lambda_i - \lambda_j)^2 = n\sum_i \lambda_i^2 - \Big(\sum_i \lambda_i\Big)^2 . $$
Nếu $\sum_i \lambda_i = 0$, biểu thức này bằng $n|\lambda|^2$. Các nghiệm dương của $\mathfrak{sl}_n$ là các $\varepsilon_i - \varepsilon_j$ với $i < j$, và $(\varepsilon_i - \varepsilon_j \mid \lambda) = \lambda_i - \lambda_j$. Các nghiệm có bình phương độ dài bằng $2$, nên tích trong chuẩn chính là dạng chuẩn hóa, và $h^\vee = n$. Vậy đồng nhất thức này là @eq:macd-trace trên các điểm thực của $\dot{\mathfrak{h}}^*$.
:::

::: solution exr:macd-triangular
Theo @eq:macd-cube, hệ số của $q^{T_j}$ nhận số hạng $(-1)^j(2j + 1)$ với mỗi $j \ge 0$. Các số $T_j$ với $j \ge 0$ tăng ngặt, nên không có hai số hạng nào rơi vào cùng một lũy thừa của $q$. Vậy hệ số của $q^n$ là $(-1)^j(2j + 1) \ne 0$ nếu $n = T_j$, và là $0$ nếu $n$ không phải là số tam giác.
:::

::: solution exr:macd-eta-check
Với mỗi kiểu, làm việc trong cơ sở gồm các nghiệm đơn với dạng chuẩn hóa. Tính $\dot\rho$, $h^\vee$, các nghiệm dương và cơ sở $2\alpha_i/|\alpha_i|^2$ của $M$ (@lem:macd-lattice).

Theo @eq:macd-exponent và bất đẳng thức Cauchy-Schwarz, $n(\beta) \ge \frac{h^\vee}{2}|\beta|^2 - |\dot\rho|\,|\beta|$. Vậy $n(\beta) \le N$ cho
$$ |\beta| \le R = \frac{|\dot\rho| + \sqrt{|\dot\rho|^2 + 2h^\vee N}}{h^\vee} . $$
Khi đó các tọa độ của $\beta$ trong cơ sở của $M$ bị chặn, vì dạng là xác định dương. Duyệt qua hình hộp này với $N = 20$. Với mỗi $\beta$ có $n(\beta) \le 20$, cộng $d(h^\vee\beta)$ vào hệ số của $q^{n(\beta)}$, với số học hữu tỉ chính xác cho @eq:macd-d. So sánh với $\varphi^{\dim \dot{\mathfrak{g}}}$, tính từ @eq:macd-euler modulo $q^{21}$.

Các kiểu có hạng không quá $4$ là $A_1, \dots, A_4$, $B_2, B_3, B_4$, $C_3$, $C_4$, $D_4$, $G_2$ và $F_4$. Với tất cả các kiểu này, hai vế bằng nhau. Trong gói, đây là `NewFinite(...).EtaSum(20)`, được so sánh với `Euler(20).Pow(f.Dim)`, như trong `TestEta`. Cận $R$ chính là cận mà `Terms` dùng.
:::

::: solution exr:macd-b2
Các nghiệm dương là $\varepsilon_1 \pm \varepsilon_2$, $\varepsilon_1$ và $\varepsilon_2$. Theo @chk:macd-strange, $\dot\rho = (\frac32, \frac12)$, $|\dot\rho|^2 = \frac52$ và $h^\vee = 3$. Các nghiệm đơn là $\varepsilon_1 - \varepsilon_2$, có bình phương độ dài bằng $2$, và $\varepsilon_2$, có bình phương độ dài bằng $1$. Theo @lem:macd-lattice, $M$ là dàn sinh bởi $\varepsilon_1 - \varepsilon_2$ và $2\varepsilon_2$, nên $M = \{a\varepsilon_1 + b\varepsilon_2 : a + b \text{ chẵn}\}$.

Với $\beta = (a, b) \in M$, đặt $\mu = \dot\rho + 3\beta = (X/2, Y/2)$. @eq:macd-exponent cho
$$ n(\beta) = \frac{|\mu|^2 - |\dot\rho|^2}{6} = \frac{(X^2 + Y^2)/4 - 5/2}{6} = \frac{X^2 + Y^2 - 10}{24} . $$
Các giá trị $(\mu \mid \alpha)$ tại các nghiệm dương là $(X + Y)/2$, $(X - Y)/2$, $X/2$ và $Y/2$. Tích của chúng là $XY(X^2 - Y^2)/16$. Tại $\dot\rho$, với $X = 3$ và $Y = 1$, tích này bằng $\frac32$. Vậy $d(3\beta) = XY(X^2 - Y^2)/24$, và @eq:macd-eta với $\dim B_2 = 10$ cho công thức cần chứng minh.

Với $n(\beta) \le 4$ ta cần $X^2 + Y^2 \le 106$. Vậy $|X| \le 10$ và $|Y| \le 10$, và $a \in \{-2, -1, 0, 1\}$, $b \in \{-1, 0, 1\}$. Các cặp với $a + b$ chẵn và $n(\beta) \le 4$ là:

| $(a, b)$ | $(X, Y)$ | $n(\beta)$ | $d(3\beta)$ |
| --- | --- | --- | --- |
| $(0, 0)$ | $(3, 1)$ | $0$ | $1$ |
| $(-1, -1)$ | $(-3, -5)$ | $1$ | $-10$ |
| $(-1, 1)$ | $(-3, 7)$ | $2$ | $35$ |
| $(-2, 0)$ | $(-9, 1)$ | $3$ | $-30$ |
| $(1, -1)$ | $(9, -5)$ | $4$ | $-105$ |

Vậy $\varphi^{10} = 1 - 10q + 35q^2 - 30q^3 - 105q^4 + \cdots$. Số hạng $-10q$ khớp với vế trái, nơi hệ số của $q$ là $-10$.
:::

::: solution exr:macd-cube-root
*Đồng cấu.* Với dạng chuẩn hóa, $\dot\rho = \alpha_1 + \alpha_2$ và $(\lambda \mid \dot\rho) = \langle \lambda, \alpha_1^\vee \rangle + \langle \lambda, \alpha_2^\vee \rangle \in \mathbb{Z}$ với $\lambda \in \dot\Lambda$. Vậy $\psi(e^\lambda) = \omega^{(\lambda \mid \dot\rho)}$ xác định một đồng cấu vành $\psi : \mathbb{Z}[\dot\Lambda] \to \mathbb{Z}[\omega]$. Áp dụng cho từng hệ số, nó biến một tích vô hạn các nhân tử $1 + O(q^n)$ thành tích của các ảnh, như $\operatorname{ev}$ làm trong @sec:macd-eta.

*Vế trái.* Giá trị $(\alpha \mid \dot\rho)$ là độ cao của $\alpha$. Các nghiệm $\alpha_1$, $\alpha_2$, $-(\alpha_1 + \alpha_2)$ cho $\omega$, và $-\alpha_1$, $-\alpha_2$, $\alpha_1 + \alpha_2$ cho $\omega^2$. Vì $(1 - \omega x)(1 - \omega^2x) = (1 - x^3)/(1 - x)$, nhân tử của $n$ trở thành
$$ (1 - q^n)^2 (1 - \omega q^n)^3 (1 - \omega^2q^n)^3 = \frac{(1 - q^{3n})^3}{1 - q^n} . $$
Vậy vế trái trở thành $\varphi(q^3)^3/\varphi(q)$.

*Vế phải.* Theo @def:macd-chi và @lem:macd-chi, $J(\dot\rho)\,\dot\chi(\lambda) = J(\lambda + \dot\rho)$. Với $\nu \in \dot Q$ ta có $(\dot w\nu \mid \dot\rho) = (\nu \mid \dot w^{-1}\dot\rho)$. Vậy $\psi(J(\nu)) = \psi_\nu(J(\dot\rho))$, trong đó $\psi_\nu(e^\lambda) = \omega^{(\lambda \mid \nu)}$. Đồng nhất thức mẫu thức @prop:wchf-denominator, dưới dạng @eq:wchf-denominator, cho
$$ \psi(J(\nu)) = \omega^{(\dot\rho \mid \nu)} \prod_{\alpha \in \dot\Delta_+} \big(1 - \omega^{-(\alpha \mid \nu)}\big) . $$
Với $\nu = \dot\rho + 3\beta$ và $\beta \in \dot Q$, mọi số mũ đều đồng dư modulo $3$ với các số mũ ứng với $\nu = \dot\rho$. Vậy $\psi(J(\dot\rho + 3\beta)) = \psi(J(\dot\rho))$. Giá trị này là $\omega^2(1 - \omega^2)^2(1 - \omega) \ne 0$, và $\mathbb{Z}[\omega]$ là một miền nguyên. Vậy $\psi(\dot\chi(3\beta)) = 1$ với mọi $\beta$.

Với $M = \dot Q$ và $n(\beta)$ lấy từ @exr:macd-phi8-pairs, vế phải trở thành $\sum_{a, b} q^{3(a^2 - ab + b^2) + a + b}$. Các hệ số đầu tiên của nó là $1, 1, 2, 0, 2, 1, 2, 0, 1, 2, 2, 0$.
:::

::: solution exr:macd-quintuple-triple
Cho $Q$ là vế trái của @eq:macd-quintuple, trong $\mathbb{Z}[z, z^{-1}][\![q]\!]$. Đặt $u = q/z$ và $v = z$ trong @eq:macd-triple, và thay $j$ bởi $-j$, như trong @exr:macd-cube-derivative:
$$ \Theta_1 = \prod_{n \ge 1} (1 - q^n)(1 - zq^{n-1})(1 - z^{-1}q^n) = \sum_{j \in \mathbb{Z}} (-1)^j z^j q^{j(j-1)/2} . $$
Đặt $x = z^2$ trong @eq:macd-jacobi-form:
$$ \Theta_2 = \prod_{n \ge 1} (1 - q^{2n})(1 - z^2q^{2n-1})(1 - z^{-2}q^{2n-1}) = \sum_{k \in \mathbb{Z}} (-1)^k z^{2k} q^{k^2} . $$
Khi đó $\prod_{n \ge 1}(1 - q^{2n}) \cdot Q = \Theta_1\Theta_2$.

*Hệ số của $z^N$.* Hệ số này đến từ các cặp với $j = N - 2k$. Dấu là $(-1)^{N - 2k + k} = (-1)^{N + k}$, và số mũ là
$$ \frac{(N - 2k)(N - 2k - 1)}{2} + k^2 = 3k^2 - (2N - 1)k + \frac{N(N - 1)}{2} . $$
Viết $N = 3m + r$ với $r \in \{0, 1, 2\}$ và $k = m + t$. Một phép tính ngắn cho số mũ $3t^2 + (1 - 2r)t + C$, trong đó $C = \frac{N(N - 1)}{2} - 3m^2 - (2r - 1)m$. Vậy hệ số của $z^N$ là
$$ (-1)^{N + m} q^C \sum_{t \in \mathbb{Z}} (-1)^t q^{3t^2 + (1 - 2r)t} . $$

*Các tổng bên trong.* Với $r = 2$, số mũ là $3t^2 - 3t$. Ánh xạ $t \mapsto 1 - t$ giữ nguyên số mũ này và đổi dấu, và nó không có điểm bất động. Vậy tổng bằng $0$.

Với $r = 0$, đặt $u = q^4$ và $v = q^2$ trong @eq:macd-triple. Số hạng của $t$ nhận số mũ $4T_t + 2T_{t-1} = 3t^2 + t$. Các nhân tử trở thành $1 - q^{6n-2}$, $1 - q^{6n-4}$ và $1 - q^{6n}$, nên tích là $\prod_{n \ge 1}(1 - q^{2n})$. Với $r = 1$, đặt $u = q^2$ và $v = q^4$. Số mũ là $3t^2 - t$, và tích vẫn như vậy.

*Kết quả.* Chuỗi $\prod_{n \ge 1}(1 - q^{2n})$ có số hạng tự do $1$, nên nó khả nghịch, và ta có thể chia cho nó. Vậy trong $Q$ chỉ có các lũy thừa $z^{3m}$ và $z^{3m+1}$. Với $N = 3m$, $C = m(3m - 1)/2$ và dấu là $+$. Với $N = 3m + 1$, $C = m(3m + 1)/2$ và dấu là $-$. Vậy
$$ Q = \sum_{m \in \mathbb{Z}} \Big( q^{m(3m-1)/2} z^{3m} - q^{m(3m+1)/2} z^{3m+1} \Big) . $$
Với $k = m$ ở số hạng thứ nhất và $k = -m$ ở số hạng thứ hai, đây là vế phải của @eq:macd-quintuple.
:::

::: solution exr:macd-lean-euler
Tích $\prod_{n \ge 1}(1 - X^n)$ được viết là `∏' n : ℕ, (1 - X ^ (n + 1))`. Viết lại nó bằng `tprod_one_sub_X_pow`, viết $5$ thành `pentagonal 2` và $2$ thành `pentagonal (-1)`, rồi dùng bổ đề về hệ số. Các dấu đến từ `Int.negOnePow_even` và `Int.negOnePow_odd`.

```lean
import Mathlib.Combinatorics.Enumerative.Pentagonal.PowerSeries

open PowerSeries PowerSeries.WithPiTopology

variable {R : Type*} [CommRing R] [TopologicalSpace R] [T2Space R]

/-- The coefficient of `X ^ 5` in Euler's product is `1` (the case `j = 2`). -/
example : (∏' n : ℕ, (1 - X ^ (n + 1) : R⟦X⟧)).coeff 5 = 1 := by
  rw [tprod_one_sub_X_pow, show (5 : ℕ) = pentagonal 2 by decide,
    coeff_pentagonalSeries_pentagonal, Int.negOnePow_even 2 ⟨1, rfl⟩]
  simp

/-- The coefficient of `X ^ 2` is `-1` (the case `j = -1`). -/
example : (∏' n : ℕ, (1 - X ^ (n + 1) : R⟦X⟧)).coeff 2 = -1 := by
  rw [tprod_one_sub_X_pow, show (2 : ℕ) = pentagonal (-1) by decide,
    coeff_pentagonalSeries_pentagonal, Int.negOnePow_odd (-1) ⟨-1, rfl⟩]
  simp
```

Ở đây `pentagonal 2 = 5` và `pentagonal (-1) = 2` là các phép tính với số nguyên, mà `decide` thực hiện, còn `Even 2` và `Odd (-1)` có các chứng cứ $2 = 1 + 1$ và $-1 = 2 \cdot (-1) + 1$.
:::
