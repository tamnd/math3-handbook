---
title: "Sai số giảm nhanh đến đâu"
source: content/N24-integral-equations/12-numerical-methods/04-nyst-rates.md
source_hash: "9a04e6db"
translator: agent
reviewed_by: ""
---

Theo @thm:nyst-anselone, sai số của $u_n$ không vượt quá một hằng số nhân với sai số của công thức cầu phương đối với các hàm $y \mapsto k(x, y) u(y)$. Nhân $k$ đã cho, nhưng $u$ thì chưa biết. Vậy ta phải chỉ ra rằng $u$ cũng trơn như các dữ kiện. Việc này đơn giản, vì $u = g + Ku$, và biến $x$ chỉ có mặt trong $g$ và trong nhân.

Ta dùng nhiều lần nhận xét sau. Sai số của một công thức cầu phương là một hàm tuyến tính của $f$. Nếu $f$ nhận giá trị phức, ta nhân $f$ với một số phức $\omega$ có $|\omega| = 1$ sao cho sai số trở thành số thực. Khi đó sai số này là sai số ứng với phần thực. Vậy các cận $\frac{(b-a) h^2}{12} \max |f''|$ của @thm:trapezoidal-error và $\frac{(b-a) h^4}{180} \max |f^{(4)}|$ của @thm:simpson-error cũng đúng với các hàm phức, và cận của @prop:num-trapezoid-expansion cũng vậy.

Với các công thức Gauss, ta cần hai kết quả. Gọi $P_n$ là đa thức Legendre bậc $n$ trên $[a, b]$. Các nút là các không điểm của $P_n$, và các trọng số là tích phân của $n$ đa thức $\ell_j$ bậc $n - 1$ có $\ell_j(x_i) = \delta_{ij}$. Một đa thức $f$ có bậc nhỏ hơn $2n$ viết được thành $f = q P_n + r$, với $q$ và $r$ có bậc nhỏ hơn $n$. Tích phân của $q P_n$ bằng 0, nên công thức tính đúng tích phân của $f$. Cách chọn $f = \ell_j^2$ cho thấy $w_j = \int_a^b \ell_j^2 > 0$. C1 trình bày đầy đủ các công thức này (@def:qdr-gauss).

## Nghiệm

Như trong @sec:hske-analytic, $E_\rho$ với $\rho > 1$ là miền mở nằm bên trong elip có các tiêu điểm $\pm 1$ và có tổng các bán trục bằng $\rho$. Với một đoạn $[a, b]$, ta chuyển miền này sang bằng ánh xạ tuyến tính đưa $-1$ thành $a$ và đưa 1 thành $b$, và ta viết $E$ cho ảnh.

::: theorem thm:nyst-rates (Các tốc độ hội tụ) {lean="none: thư viện không có công thức cầu phương cho phương trình tích phân"}
Cho $k$ liên tục trên $[a, b]^2$, và giả sử $u - Ku = 0$ chỉ có nghiệm $u = 0$ trong $C[a, b]$. Cho $g \in C[a, b]$, cho $u = g + Ku$, và cho $u_n$ là nghiệm của phương pháp Nyström. Các cận sau đúng với mọi $n \ge n_0$, với các số $n_0$ và $C$ không phụ thuộc vào $n$.

1. Giả sử $k$ và $g$ có các đạo hàm liên tục đến cấp 2. Với công thức hình thang có bước $h = \frac{b - a}{n}$, ta có $\lVert u_n - u \rVert \le C h^2$.
2. Giả sử $k$ và $g$ có các đạo hàm liên tục đến cấp 4. Với công thức Simpson, $\lVert u_n - u \rVert \le C h^4$. Với công thức hình thang,
$$ \lVert u_n - u - h^2 v \rVert \le C h^4 , \qquad v - Kv = w , \qquad w(x) = \frac{1}{12} \Big[ \frac{\partial}{\partial y} \big( k(x, y) u(y) \big) \Big]_{y=a}^{y=b} . $$ {#eq:nyst-expansion}
3. Cho $\rho > 1$. Giả sử $g$ thác triển được thành một hàm chỉnh hình bị chặn trên $E$, và $k$ thác triển được thành một hàm liên tục trên $E \times [a, b]$, chỉnh hình theo biến thứ nhất. Giả sử thêm rằng với mỗi $x \in [a, b]$, hàm $k(x, \cdot)$ thác triển được thành một hàm chỉnh hình trên $E$. Giả sử cả hai thác triển của $k$ đều bị chặn bởi $M$. Khi đó $u$ thác triển được thành một hàm chỉnh hình bị chặn trên $E$, và với công thức Gauss có $n$ nút,
$$ \lVert u_n - u \rVert \le C \rho^{-2n} . $$
:::

::: proof
*Phần 1.* Trong $u(x) = g(x) + \int_a^b k(x, y) u(y) \, dy$, ta có thể lấy đạo hàm hai lần dưới dấu tích phân. Vậy $u \in C^2[a, b]$. Các đạo hàm cấp hai của các hàm $y \mapsto k(x, y) u(y)$ có một cận không phụ thuộc vào $x$. Do đó $\lVert K_n u - Ku \rVert \le C h^2$ theo @thm:trapezoidal-error, và phần 2 của @thm:nyst-anselone cho khẳng định.

*Phần 2.* Tương tự, $u \in C^4[a, b]$, và @thm:simpson-error cho khẳng định đối với công thức Simpson. Với công thức hình thang, @prop:num-trapezoid-expansion cho
$$ K_n u - Ku = h^2 w + r_n , \qquad \lVert r_n \rVert \le C h^4 . $$
Theo @eq:nyst-error-equation, $u_n - u = h^2 (I - K_n)^{-1} w + (I - K_n)^{-1} r_n$. Số hạng cuối là $O(h^4)$, vì các toán tử ngược có một cận chung. Ta còn phải thay $(I - K_n)^{-1} w$ bằng $v = (I - K)^{-1} w$. Ta áp dụng @eq:nyst-error-equation cho phương trình có vế phải $w$:
$$ (I - K_n)^{-1} w - v = (I - K_n)^{-1} (K_n v - Kv) . $$
Hàm $w$ chứa một đạo hàm của $k$ theo $y$, nên hàm này vẫn có hai đạo hàm liên tục theo $x$. Theo phần 1, vế phải là $O(h^2)$, và thừa số $h^2$ làm cho nó trở thành $O(h^4)$.

*Phần 3.* Hàm $u(z) = g(z) + \int_a^b k(z, y) u(y) \, dy$ xác định với $z \in E$. Hàm này liên tục, và tích phân của nó quanh mỗi tam giác trong $E$ bằng 0, như ta thấy khi đổi thứ tự các tích phân. Vậy hàm này chỉnh hình theo định lý Morera (@thm:cif-morera), và nó bị chặn. Trên $[a, b]$, hàm này là $u$. Do đó với mỗi $x \in [a, b]$, hàm $F = k(x, \cdot) u$ chỉnh hình trên $E$, với một cận $B$ không phụ thuộc vào $x$.

Ta chuyển $F$ về đoạn $[-1, 1]$. Ánh xạ $z = \frac12 (w + \frac1w)$ đưa hình vành khăn $\frac1\rho < |w| < \rho$ lên $E_\rho$. Vậy $F(\frac12 (w + \frac1w))$ có một chuỗi Laurent $\sum_m c_m w^m$ ở đó (@thm:laur-laurent), với $|c_m| \le B \rho^{-|m|}$. Hàm này không đổi khi ta thay $w$ bằng $\frac1w$, nên $c_{-m} = c_m$. Tại $w = e^{i\theta}$, ta có điểm $z = \cos \theta$, và ta được $F = c_0 + \sum_{m \ge 1} 2 c_m T_m$ với các đa thức Chebyshev $T_m(\cos \theta) = \cos m\theta$. Đây cũng là khai triển trong @sec:hske-analytic. Công thức Gauss tính đúng tích phân của các số hạng có $m < 2n$. Với $m \ge 2n$, ta có $|T_m| \le 1$, và vì các trọng số dương, cả giá trị của công thức lẫn tích phân đều có môđun không vượt quá $b - a$. Vậy sai số không vượt quá
$$ \sum_{m \ge 2n} 2 B \rho^{-m} \cdot 2 (b - a) = \frac{4 (b - a) B \rho}{\rho - 1} \, \rho^{-2n} . $$ {#eq:nyst-gauss-error}
Đây là một cận của $\lVert K_n u - Ku \rVert$, và @thm:nyst-anselone cho khẳng định.
:::

Với phương trình của Mục 1, một chương trình giải $v - Kv = w$ với $w(x) = \frac{1}{24} (x + 1)(e^{x+1} - 1)$ và cho $v(1) = 1.2660$. Vậy công thức hình thang phải có sai số khoảng $1.2660 \, h^2$ tại $x = 1$, nơi sai số lớn nhất. Từ bảng của Mục 1, ta được các giá trị $1.421$, $1.302$, $1.275$, $1.268$, $1.267$ và $1.266$ của $n^2 \lVert u_n - u \rVert$ với $n = 2, 4, \dots, 64$. Vì đã biết dạng của số hạng chính, ta có thể loại bỏ số hạng này. Từ $u_n$ và $u_{2n}$, ta lập $\frac13 (4 u_{2n} - u_n)$, với sai số là $O(h^4)$ (@exr:nyst-richardson).

Nhân $e^{xy}$ là một hàm nguyên, nên phần 3 đúng với mỗi $\rho$, và sai số của các công thức Gauss giảm nhanh hơn mọi cấp số nhân. Với một nhân có cực điểm, ta nhìn thấy số $\rho$.

::: example ex:nyst-gauss-rate (Một nhân có cực điểm)
Cho $k(x, y) = \frac12 \cdot \frac{1}{1 + (x - y)^2}$ trên $[-1, 1]$ và $g = 1$. Với $y$ thực, các cực điểm của $k(\cdot, y)$ là $y \pm i$. Như trong @ex:hske-pole, mọi $\rho < 1 + \sqrt2$ đều dùng được. Vậy ta chờ đợi rằng cứ thêm một nút thì sai số được chia cho khoảng $\rho^2 = (1 + \sqrt2)^2 = 5.83$. Bảng cho sai số lớn nhất tại 201 điểm, trong đó nghiệm với 40 nút được dùng thay cho $u$.

| số nút $n$ | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sai số | $1.3 \cdot 10^{-1}$ | $6.6 \cdot 10^{-3}$ | $1.6 \cdot 10^{-4}$ | $4.8 \cdot 10^{-6}$ | $1.3 \cdot 10^{-7}$ | $3.9 \cdot 10^{-9}$ | $1.1 \cdot 10^{-10}$ | $3.3 \cdot 10^{-12}$ |

Từ 14 đến 16 nút, sai số được chia cho $34.3$, và $5.83^2 = 34.0$. Công thức hình thang với 32 bước có sai số $2.5 \cdot 10^{-3}$.
:::

## Định thức

Trong @sec:fdet-series, định thức của ma trận $I - \lambda A$ hội tụ tới định thức Fredholm $D(\lambda)$. Ở đó ta chưa có tốc độ. Chuỗi cho ta một tốc độ, vì mỗi số hạng của chuỗi là tích phân của một hàm trơn của $m$ biến. F. Bornemann đã chứng minh những cận như vậy cho mọi công thức cầu phương có trọng số dương, và đã dùng chúng để tính các định thức của lý thuyết ma trận ngẫu nhiên [@bornemann2010].

::: theorem thm:nyst-determinant (Sai số của định thức) {lean="none: thư viện không có định thức Fredholm"}
Cho $k$ liên tục trên $[a, b]^2$, và đặt $D_n(\lambda) = \det \big( I - \lambda \, ( w_j k(x_i, x_j) )_{i,j} \big)$ với một công thức cầu phương có các trọng số dương và có tổng các trọng số bằng $b - a$. Đặt $q = |\lambda| (b - a)$.

1. Giả sử $k$ có các đạo hàm liên tục đến cấp 2, và cho $M_2$ là một cận của $|k|$ và của tất cả các đạo hàm này. Khi đó với công thức hình thang,
$$ |D_n(\lambda) - D(\lambda)| \le \frac{h^2}{3} \sum_{m=1}^\infty \frac{m^{m/2 + 1}}{m!} \, (q M_2)^m . $$
2. Cho $\rho > 1$. Giả sử với mọi $x, y \in [a, b]$, các hàm $k(\cdot, y)$, $k(x, \cdot)$ và $z \mapsto k(z, z)$ thác triển được từ $[a, b]$ thành các hàm chỉnh hình trên $E$ bị chặn bởi $M$. Khi đó với công thức Gauss có $n$ nút,
$$ |D_n(\lambda) - D(\lambda)| \le \frac{4 \rho}{\rho - 1} \, \rho^{-2n} \sum_{m=1}^\infty \frac{m^{m/2 + 1}}{m!} \, (q M)^m . $$

Cả hai chuỗi đều hội tụ với mỗi $\lambda$.
:::

::: proof
Kế hoạch: ta so sánh hai chuỗi theo từng số hạng, và trong mỗi số hạng ta thay các tích phân bằng các tổng, lần lượt từng biến.

*Bước 1: lần lượt từng biến.* Đặt $F_m(t_1, \dots, t_m) = \det \big( k(t_i, t_j) \big)_{i,j \le m}$. Theo @eq:fdet-series và @eq:fdet-minor-sum,
$$ D(\lambda) = \sum_{m \ge 0} \frac{(-\lambda)^m}{m!} \, c_m , \qquad D_n(\lambda) = \sum_{m \ge 0} \frac{(-\lambda)^m}{m!} \, c_{m,n} , $$
trong đó $c_m$ là tích phân của $F_m$, còn $c_{m,n}$ là số ta được khi thay tích phân theo mỗi biến bằng công thức cầu phương. Ta thay lần lượt hết biến này đến biến khác. Như vậy $c_{m,n} - c_m$ được viết thành một tổng của $m$ hiệu. Trong hiệu thứ $l$, các biến đứng trước $t_l$ ứng với các tổng, các biến đứng sau $t_l$ ứng với các tích phân, và ở biến $t_l$ ta có sai số của công thức cầu phương. Tổng và tích phân của một hàm có cận $\varepsilon$ không vượt quá $(b - a) \varepsilon$. Vậy nếu $\varepsilon_m$ là một cận cho sai số của công thức cầu phương đối với $F_m$ xét như hàm của một biến, thì
$$ |c_{m,n} - c_m| \le m \, (b - a)^{m-1} \varepsilon_m . $$ {#eq:nyst-minor-error}

*Bước 2: công thức hình thang.* Biến $t_l$ có mặt trong hàng $l$ và trong cột $l$ của định thức. Phần tử $k(t_l, t_l)$ thuộc cả hai, và ta xem nó là $k(s, t)$ với $s = t = t_l$. Định thức tuyến tính theo mỗi hàng và theo mỗi cột. Vậy đạo hàm cấp hai của $F_m$ theo $t_l$ là tổng của 4 định thức: một định thức có cả hai đạo hàm ở hàng, một định thức có cả hai đạo hàm ở cột, và hai định thức có một đạo hàm ở hàng và một đạo hàm ở cột. Mọi phần tử của các định thức này có môđun không vượt quá $M_2$. Theo bất đẳng thức Hadamard (@thm:fdet-hadamard-inequality), mỗi định thức có môđun không vượt quá $M_2^m m^{m/2}$. Do đó $\varepsilon_m \le \frac{(b - a) h^2}{12} \cdot 4 M_2^m m^{m/2}$ theo @thm:trapezoidal-error. Ta đưa cận này vào @eq:nyst-minor-error rồi lấy tổng theo $m$.

*Bước 3: công thức Gauss.* Xét như một hàm của $t_l$, định thức $F_m$ là một đa thức của các hàm $k(t_l, t_j)$, $k(t_i, t_l)$ và $k(t_l, t_l)$. Vậy định thức này thác triển được thành một hàm chỉnh hình trên $E$, và trên đó môđun của nó không vượt quá $M^m m^{m/2}$ theo bất đẳng thức Hadamard. Như trong @eq:nyst-gauss-error, ta được $\varepsilon_m \le \frac{4 (b - a) \rho}{\rho - 1} \rho^{-2n} M^m m^{m/2}$.

*Bước 4: chuỗi.* Thương của số hạng thứ $m + 1$ và số hạng thứ $m$ là $\frac{q M}{m + 1} \cdot \frac{(m + 1)^{(m+3)/2}}{m^{(m+2)/2}}$. Với $m$ lớn, thương này vào khoảng $qM \sqrt{e / m}$, và số này tiến tới 0.
:::

::: example ex:nyst-determinants (Hai nhân là hàm nguyên)
Cột đầu là định thức của @ex:fdet-exponential, với $k(x, y) = e^{xy}$ trên $[0, 1]$ và $\lambda = \frac12$. Cột thứ hai ứng với *nhân sin* $k(x, y) = \frac{\sin \pi(x - y)}{\pi (x - y)}$ trên $[0, 1]$, có $k(x, x) = 1$, và $\lambda = 1$. Các công thức cầu phương là các công thức Gauss.

| số nút $n$ | $D_n(\frac12)$ với $e^{xy}$ | $D_n(1)$ với nhân sin |
| --- | --- | --- |
| 1 | .3579873 | 0 |
| 2 | .3074237 | .1784087772 |
| 3 | .3058246 | .1698488222 |
| 4 | .3057864193 | .1702271421 |
| 5 | .3057856710 | .1702172441 |
| 6 | .3057856592 | .1702174237 |
| 8 | | .1702174214 |

Cả hai nhân đều thỏa mãn giả thiết của phần 2 với mỗi $\rho$. Với nhân sin, hàm $k(z, z) = 1$ là hàm đơn giản nhất có thể có. Vậy sai số giảm nhanh hơn mọi cấp số nhân. Công thức hình thang với 64 bước cho $.305754$ và $.170254$, với các sai số $3.1 \cdot 10^{-5}$ và $3.7 \cdot 10^{-5}$.

Số $.17021742$ có một ý nghĩa. Lấy một ma trận Hermite ngẫu nhiên lớn có các phần tử Gauss độc lập. Co giãn ma trận sao cho các trị riêng ở giữa phổ cách nhau một khoảng trung bình bằng 1. Số trên là giới hạn của xác suất để một khoảng có độ dài 1 ở giữa phổ không chứa trị riêng nào [@bornemann2010]. Cuốn sách dự kiến P9 *Ma trận ngẫu nhiên* chứng minh điều này.
:::

## Các ngọn đèn

Phương trình @eq:volt-lamps cho các ngọn đèn là $u(t) = g(t) + \int_0^t k(t, s) u(s) \, ds$. Xét như một phương trình trên $[0, T]$, nhân của nó là $k(t, s)$ với $s \le t$ và là 0 với $s > t$. Nói chung, nhân này có bước nhảy trên đường chéo, và các định lý của mục này không áp dụng được. Với mỗi $t_i$, @alg:volt-trapezoid dùng công thức hình thang trên $[0, t_i]$. Với phương pháp này, ta có một chứng minh trực tiếp và ngắn.

::: proposition prop:nyst-volterra (Công thức hình thang cho một phương trình Volterra) {lean="none: thư viện không có phương trình Volterra"}
Giả sử $k$ có các đạo hàm liên tục đến cấp 2 với $0 \le s \le t \le T$, có $|k| \le M$, và cho $g \in C^2[0, T]$. Cho $u = g + Ku$, đặt $h = \frac Tm$ với $hM \le 1$, đặt $u_0 = g(0)$, và với $i = 1, \dots, m$ cho
$$ u_i = g(ih) + h \Big( \tfrac12 k(ih, 0) \, u_0 + \sum_{j=1}^{i-1} k(ih, jh) \, u_j + \tfrac12 k(ih, ih) \, u_i \Big) . $$
Khi đó
$$ |u_i - u(ih)| \le 2 \tau e^{2MT} , \qquad \tau = \frac{T h^2}{12} \max_{0 \le s \le t \le T} \Big| \frac{\partial^2}{\partial s^2} \big( k(t, s) u(s) \big) \Big| . $$
:::

::: proof
Nghiệm $u$ tồn tại theo @thm:cmap-volterra, với chứng minh cũng đúng cho các hàm phức. Từ $u(t) = g(t) + \int_0^t k(t, s) u(s) \, ds$, trước hết ta được $u \in C^1$, rồi $u \in C^2$. Đặt $e_i = u_i - u(ih)$. Theo @thm:trapezoidal-error, các giá trị đúng thỏa mãn phương trình của $u_i$ với một sai số không vượt quá $\tau$. Vậy $e_0 = 0$, và với $i \ge 1$,
$$ |e_i| \le hM \sum_{j=1}^{i-1} |e_j| + \tfrac12 hM |e_i| + \tau . $$
Vì $hM \le 1$, ta có thể chuyển số hạng chứa $|e_i|$ sang vế trái rồi nhân với 2. Ta được $|e_i| \le 2\tau + 2hM \sum_{j=1}^{i-1} |e_j|$. Bằng quy nạp, $|e_i| \le 2 \tau (1 + 2hM)^{i-1}$: vế phải ứng với $i$ là $2 \tau \big( 1 + 2hM \sum_{j=1}^{i-1} (1 + 2hM)^{j-1} \big)$, và đây chính là khẳng định đối với $i$. Cuối cùng, $(1 + 2hM)^{i-1} \le e^{2Mhi} \le e^{2MT}$.
:::

::: example ex:nyst-lamps (Sai số của bài toán các ngọn đèn)
Với $f(t) = t e^{-t}$ trên $[0, 4]$, nghiệm là $\frac12 (1 - e^{-2t})$. Bảng cho sai số lớn nhất tại các điểm $ih$.

| $h$ | .1 | .05 | .025 | .0125 | .00625 |
| --- | --- | --- | --- | --- | --- |
| sai số | $1.45 \cdot 10^{-3}$ | $3.64 \cdot 10^{-4}$ | $9.11 \cdot 10^{-5}$ | $2.28 \cdot 10^{-5}$ | $5.70 \cdot 10^{-6}$ |

Sai số là $.146 \, h^2$, đúng như mệnh đề nói. Ở đây $M = \frac1e$, và giá trị lớn nhất trong $\tau$ là 2. Vậy cận là $.25$ với $h = .1$. Thừa số $e^{2MT}$ làm cho cận quá lớn, nhưng lũy thừa của $h$ là đúng.
:::

Nếu nhân là $(t - s)^{-1/2}$, hoặc nếu nghiệm có một tiếp tuyến thẳng đứng như trong @ex:volt-erfc, thì không có các đạo hàm cấp hai, và sai số không giảm như $h^2$. @sec:nyst-logarithm trở lại vấn đề này.

::: check chk:nyst-rates
1. Bạn cần bao nhiêu bước của công thức hình thang để được sai số $10^{-6}$ trong phương trình của Mục 1? Dùng $v(1)$.
2. Cho $k(x, y) = \frac{1}{x + y + 1}$ trên $[0, 1]$. Điểm kỳ dị nào của $k(\cdot, y)$ gần đoạn này nhất? Số $\rho$ lớn nhất trong phần 3 của @thm:nyst-rates là bao nhiêu?
3. Với một nút, nhân sin cho $D_1(1) = 0$. Tính số này bằng tay.
:::
