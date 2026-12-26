---
title: "Phương pháp siêu bội"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/04-dsun-hypergeometric.md
source_hash: "b265dbc2"
translator: agent
reviewed_by: ""
---

Với một số phương trình Thue, một ý tưởng cũ hơn của Thue cho nhiều hơn hẳn các dạng tuyến tính của các lôgarit. Tại một điểm hữu tỉ $z$ gần $0$, các xấp xỉ Padé của $(1-z)^{1/3}$ cho các phân số gần một căn bậc ba, và cùng với chúng là một số mũ nhỏ hơn $3$ với các hằng số tường minh. Đó là **phương pháp siêu bội**, mang tên chuỗi của Gauss, từ đó ta có các xấp xỉ này.

## Các xấp xỉ của căn bậc ba

Viết $\binom{x}{k} = x(x-1)\cdots(x-k+1)/k!$ với $x$ thực. Với $r \geq 0$, đặt
$$ X_r(z) = \sum_{k=0}^{r}\binom{r+\frac13}{k}\binom{2r-k}{r}(-z)^k , $$ {#eq:dsun-pade-x}
và gọi $U_r(z)$ là tổng các số hạng có bậc không quá $r$ trong chuỗi lũy thừa của $(1-z)^{-1/3}X_r(z)$.

::: proposition prop:dsun-pade-root (Các xấp xỉ Padé của căn bậc ba) {lean="none: Mathlib has no approximants of Padé"}
Cho $r \geq 0$ và $E_r(z) = X_r(z) - (1-z)^{1/3}U_r(z)$ với $\lvert z\rvert < 1$.

1. Chuỗi lũy thừa của $E_r$ bắt đầu bằng số hạng $e_rz^{2r+1}$, trong đó $e_r = \frac{1}{(2r+1)!}\prod_{i=0}^{r}(i+\frac13)\prod_{i=1}^{r}(i-\frac13) > 0$.
2. Với $0 < z < 1$, ta có
$$ E_r(z) = \frac{(2r+1)!\,e_r}{(r!)^2}\,z^{2r+1}\int_0^1 t^r(1-t)^r(1-zt)^{-r-2/3}\,dt . $$ {#eq:dsun-pade-integral}
3. Ta có $X_rU_{r+1} - X_{r+1}U_r = e_r\binom{2r+2}{r+1}z^{2r+1}$.
4. Với $0 \leq k \leq r$, các hệ số của $z^k$ trong $X_r$ và trong $U_r$ trở thành số nguyên khi ta nhân chúng với $3^{k+v_3(k!)}$.
:::

Kế hoạch chứng minh: trong (1), một tổng các hệ số nhị thức rút gọn được. Trong (2), một phép đếm số chiều cho thấy tích phân và $E_r$ tỉ lệ với nhau. Phần (3) suy ra từ (1), và phần (4) đếm các thừa số nguyên tố.

::: proof
(1) Hệ số của $z^m$ trong $(1-z)^{-1/3}X_r$ là
$$ c_m = (-1)^m\sum_{k=0}^{\min(r,m)}\binom{a}{k}\binom{b}{m-k}p(k), \qquad a = r + \tfrac13,\quad b = -\tfrac13,\quad p(k) = \binom{2r-k}{r} . $$
Ở đây $p$ là một đa thức bậc $r$ triệt tiêu tại $k = r+1, \dots, 2r$. Viết $p(k) = \sum_{j\leq r}p_j\,k(k-1)\cdots(k-j+1)$. Với $k(k-1)\cdots(k-j+1)\binom{a}{k} = a(a-1)\cdots(a-j+1)\binom{a-j}{k-j}$, đồng nhất thức Vandermonde cho
$$ \sum_{k=0}^{m}\binom{a}{k}\binom{b}{m-k}p(k) = \sum_{j\leq r}p_j\,a(a-1)\cdots(a-j+1)\binom{r-j}{m-j} , $$ {#eq:dsun-vandermonde}
vì $a + b = r$. Với $m > r$, vế phải bằng $0$. Với $r < m \leq 2r$, các số hạng có $k > r$ ở vế trái bằng $0$, nên $c_m = 0$. Với $m = 2r+1$, vế trái có thêm một số hạng, tại $k = 2r+1$, và $p(2r+1) = (-1)^r$. Vậy $c_{2r+1} = (-1)^r\binom{r+1/3}{2r+1} = e_r$. Vì $E_r = (1-z)^{1/3}\bigl((1-z)^{-1/3}X_r - U_r\bigr) = (1-z)^{1/3}\sum_{m>2r}c_mz^m$, đây là (1).

(2) Gọi $V$ là không gian các cặp $(A, B)$ gồm các đa thức có bậc không quá $r$ sao cho chuỗi của $A - (1-z)^{1/3}B$ bắt đầu từ $z^{2r+1}$ hoặc muộn hơn. Ta chứng tỏ rằng $\dim V \leq 1$. Cho $(A, B) \in V$ với $A(0) = 0$. Khi đó $B(0) = 0$, nên $A = zA_1$ và $B = zB_1$ với các bậc không quá $r - 1$, và $G = A_1 - (1-z)^{1/3}B_1$ bắt đầu từ $z^{2r}$. Theo quy tắc Leibniz, $G^{(r)} = -(1-z)^{1/3-r}Q$ với một đa thức $Q$ có bậc không quá $r - 1$. Vì $G^{(r)}$ bắt đầu từ $z^r$, ta có $Q = 0$. Vậy $(1-z)^{1/3}B_1$ là một đa thức. Vì $(1-z)^{1/3}$ không phải là một hàm hữu tỉ (các bậc trong $(1-z)R^3 = P^3$ khác nhau theo môđun $3$), ta có $B_1 = 0$, và khi đó $A_1 = 0$. Vậy $A(0)$ xác định cặp, và $\dim V \leq 1$.

Gọi $I(z)$ là tích phân trong @eq:dsun-pade-integral. Đây là một chuỗi lũy thừa của $z$ với $\lvert z\rvert < 1$, và $I(0) = \int_0^1t^r(1-t)^r\,dt = (r!)^2/(2r+1)!$. Đạo hàm cấp $r$ của $(1-zt)^{-2/3}$ theo $t$ là $\frac23\cdot\frac53\cdots\frac{3r-1}{3}\,z^r(1-zt)^{-r-2/3}$. Vậy $r$ lần tích phân từng phần, không có số hạng ở biên, biến $I(z)$ thành một hằng số nhân với $z^{-r}\int_0^1P(t)(1-zt)^{-2/3}\,dt$, trong đó $P$ là một đa thức bậc $r$. Với $u = 1 - zt$, ta có $\int_0^1t^k(1-zt)^{-2/3}\,dt = z^{-k-1}\bigl(\alpha_k - (1-z)^{1/3}\beta_k(z)\bigr)$ với một số $\alpha_k$ và một đa thức $\beta_k$ bậc $k$. Do đó $z^{2r+1}I(z) = A - (1-z)^{1/3}B$ với $(A, B) \in V$. Vì $(X_r, U_r) \in V$ theo (1), hai cặp này tỉ lệ với nhau, và phép so sánh các hệ số của $z^{2r+1}$ cho @eq:dsun-pade-integral.

(3) Vế trái bằng $E_rU_{r+1} - E_{r+1}U_r$. Đây là một đa thức có bậc không quá $2r+1$ và, theo (1), nó bắt đầu từ $z^{2r+1}$. Hệ số của $z^{2r+1}$ trong nó là $e_rU_{r+1}(0) = e_r\binom{2r+2}{r+1}$.

(4) Số $3^kk!\binom{r+1/3}{k} = \prod_{i=0}^{k-1}(3r+1-3i)$ là tích của $k$ số hạng của một cấp số cộng có công sai $-3$. Với một số nguyên tố $p \neq 3$, cứ $p^e$ số hạng liên tiếp thì có một bội của $p^e$, nên số thừa số $p$ của tích này ít nhất bằng số thừa số $p$ của $k!$. Vậy $3^{k+v_3(k!)}\binom{r+1/3}{k}$ là một số nguyên, và tương tự với $3^{j+v_3(j!)}\binom{-1/3}{j}$. Điều này cho khẳng định, vì $v_3(k!) + v_3(j!) \leq v_3((k+j)!)$.
:::

## Cận của Baker cho căn bậc ba của 2

Lấy $z = \frac{3}{128}$. Khi đó $4\sqrt[3]{2}\,(1-z)^{1/3} = 5$. Đặt $N_r = 128^r\,3^{v_3(r!)}$, $a_r = 4N_rX_r(\frac{3}{128})$ và $b_r = 5N_rU_r(\frac{3}{128})$. Theo phần (4) của @prop:dsun-pade-root và $v_3(k!) \leq v_3(r!)$, các số $a_r$ và $b_r$ là số nguyên, và
$$ a_r\sqrt[3]{2} - b_r = 4\sqrt[3]{2}\,N_rE_r(\tfrac{3}{128}) . $$ {#eq:dsun-pade-form}
Các cặp đầu tiên là $(4, 5)$, $(1008, 1270)$ và $(382520, 481945)$ (@fig:dsun-pade).

::: figure fig:dsun-pade {fig=t8-dsun-pade width=0.85}
Các xấp xỉ đầu tiên của $\sqrt[3]{2}$ theo thang lôgarit. Các điểm cho $\log_{10}a_r$ và $\log_{10}\lvert a_r\sqrt[3]{2} - b_r\rvert$ với $r = 0, \dots, 12$, và các đường thẳng là các cận $k_0Q^r$ và $l_0E^r$ trong chứng minh của @thm:dsun-cube-root.
:::

::: theorem thm:dsun-cube-root (Cận của Baker cho căn bậc ba của 2) {lean="none: rests on Padé approximants, which Mathlib does not have"}
Với mọi số nguyên $p$ và $q$ có $q \geq 1$,
$$ \Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert > \frac{10^{-5}}{q^{2.95}} . $$
:::

Kế hoạch chứng minh: ta chặn $a_r$ và sai số trong @eq:dsun-pade-form bằng các cấp số nhân. Với $p/q$ cho trước, ta chọn $r$ sao cho sai số tại $r$ nhỏ hơn $\frac{1}{2q}$. Theo phần (3), một trong hai số $r$ và $r+1$ cho một phân số khác $p/q$. Khoảng cách giữa hai phân số giữ $\sqrt[3]{2}$ ở xa $p/q$.

::: proof
Cho $z = \frac{3}{128}$ và $s = \sqrt{1-z} = 0.98821\ldots$. Trên $[0, 1]$, hàm $t(1-t)/(1-zt)$ đạt giá trị lớn nhất $(1+s)^{-2}$ tại $t = 1/(1+s)$. Trong @eq:dsun-pade-integral, thừa số đứng trước tích phân là $\frac13\prod_{i=1}^{r}(1 - \frac{1}{9i^2}) \leq \frac13$, và hàm dưới dấu tích phân là $\bigl(t(1-t)/(1-zt)\bigr)^r(1-zt)^{-2/3}$. Vậy $0 < E_r(z) \leq \frac13z^{2r+1}(1+s)^{-2r}(1-z)^{-2/3}$. Tiếp theo, $\binom{2r-k}{r}$ là hệ số của $w^{r-k}$ trong $(1-w)^{-r-1}$, nên $X_r(z)$ là hệ số của $w^r$ trong $(1-zw)^{r+1/3}(1-w)^{-r-1}$. Trên đường tròn $\lvert w\rvert = \rho = 1/(1+s)$, ta có $\lvert 1-zw\rvert/\lvert 1-w\rvert = \lvert z + (1-z)/(1-w)\rvert \leq (1-z\rho)/(1-\rho)$. Ước lượng Cauchy cho $\lvert X_r(z)\rvert \leq (1-z\rho)^{r+1/3}(1-\rho)^{-r-1}\rho^{-r} = s^{-2/3}(1+s)^{2r+1}$. Với $3^{v_3(r!)} \leq 3^{r/2}$, ta được $\lvert a_r\rvert \leq k_0Q^r$ và $\lvert a_r\sqrt[3]{2} - b_r\rvert \leq l_0E^r$, trong đó $k_0 = 4s^{-2/3}(1+s) = 8.016\ldots$, $Q = 877 > 128\sqrt3\,(1+s)^2 = 876.39\ldots$, $l_0 = \frac43\sqrt[3]{2}\,z(1-z)^{-2/3} = \frac{1}{25}$ và $E = 9\sqrt3/(128(1+s)^2) = 0.030808\ldots$.

Đặt $\kappa = 1 + \log Q/\log(1/E) = 2.9472\ldots$. Cho trước $p/q$, và gọi $r \geq 0$ là số nguyên nhỏ nhất với $l_0E^r < \frac{1}{2q}$. Theo phần (3), $a_rb_{r+1} - a_{r+1}b_r = 20N_rN_{r+1}e_r\binom{2r+2}{r+1}z^{2r+1} \neq 0$. Vậy $a_jp - b_jq \neq 0$ với $j = r$ hoặc $j = r+1$. Với $j$ này,
$$ \frac1q \leq \Bigl\lvert a_j\frac pq - b_j\Bigr\rvert \leq \lvert a_j\rvert\Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert + \lvert a_j\sqrt[3]{2} - b_j\rvert < \lvert a_j\rvert\Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert + \frac{1}{2q} , $$
nên $\lvert\sqrt[3]{2} - p/q\rvert > 1/(2q\lvert a_j\rvert) \geq 1/(2qk_0Q^{r+1})$. Nếu $r \geq 1$ thì $l_0E^{r-1} \geq \frac{1}{2q}$ theo cách chọn $r$, nên $Q^{r-1} = E^{-(r-1)(\kappa-1)} \leq (2l_0q)^{\kappa-1}$. Nếu $r = 0$, cận này vẫn đúng vì $Q(2l_0)^{\kappa-1} = 6.41\ldots \geq 1$. Trong cả hai trường hợp, ta có
$$ \Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert > \frac{1}{2k_0Q^2(2l_0)^{\kappa-1}q^{\kappa}} = \frac{1.109\ldots\cdot10^{-5}}{q^{\kappa}} \geq \frac{10^{-5}}{q^{2.95}} . $$
:::

Cận này hữu hiệu. Năm 1964, Baker có số mũ $2.955$ và hằng số $10^{-6}$ [@baker1964]. Về sau, Bennett chứng minh $\lvert\sqrt[3]{2} - p/q\rvert \geq 1/(4q^{5/2})$ bằng cùng phương pháp và một cách chọn xấp xỉ tốt hơn [@bennett1997].

::: example ex:dsun-cube-two (Phương trình x³ - 2y³ = 1)
Các nghiệm nguyên của nó là $(1, 0)$ và $(-1, -1)$.

Cho $(x, y)$ là một nghiệm với $y \neq 0$, và $\alpha = \sqrt[3]{2}$. Khi đó $x - \alpha y = 1/(x^2 + \alpha xy + \alpha^2y^2)$ với mẫu số $\geq \frac34\alpha^2y^2$. Vậy $\lvert x/y - \alpha\rvert \leq 4/(3\alpha^2\lvert y\rvert^3) < 0.84\,\lvert y\rvert^{-3}$. Cùng với @thm:dsun-cube-root, $10^{-5}\lvert y\rvert^{-2.95} < 0.84\,\lvert y\rvert^{-3}$, nên $\lvert y\rvert^{0.05} < 84000$ và $\lvert y\rvert < 84000^{20} < 10^{99}$.

Nếu $\lvert y\rvert \geq 2$ thì $0.84\,\lvert y\rvert^{-3} < 1/(2y^2)$, và $x/y$ ở dạng tối giản. Vậy $x/y = p/q$ với $q = \lvert y\rvert$ là một phân số hội tụ của $\alpha$ theo tiêu chuẩn Legendre (@thm:cfr-legendre-criterion), và $p^3 - 2q^3 = \pm1$. Chương trình tính $181$ phân số hội tụ có mẫu số nhỏ hơn $10^{99}$ từ $\alpha$ với $400$ chữ số đúng. Chỉ $1/1$ cho $\pm1$. Với $\lvert y\rvert = 1$ ta cần $x^3 = 1 \pm 2$, nên $(x, y) = (-1, -1)$, còn $y = 0$ cho $(1, 0)$.
:::

Với họ $ax^n - by^n$, phương pháp này cho nhiều hơn.

::: theorem thm:dsun-bennett (Bennett, phát biểu mà không chứng minh) {lean="none: rests on the hypergeometric method and a large computation, which Mathlib does not have"}
Cho $a$, $b$ và $n$ là các số nguyên dương với $n \geq 3$. Khi đó $\lvert ax^n - by^n\rvert = 1$ có nhiều nhất một nghiệm nguyên dương $x$ và $y$.
:::

Bennett kết hợp phương pháp siêu bội với các dạng tuyến tính của các lôgarit và một phép tính lớn [@bennett2001]. Với $x^3 - 2y^3 = \pm1$, nghiệm dương duy nhất là $(1, 1)$.

::: check chk:dsun-hypergeometric
1. Tính $X_1$ và $U_1$, và kiểm tra rằng $a_1 = 1008$ và $b_1 = 1270$.
2. Vì sao không cận nào có dạng của @thm:dsun-cube-root có thể đúng với một số mũ nhỏ hơn $2$?
3. Chứng minh của @thm:dsun-cube-root dùng phần (3) của @prop:dsun-pade-root ở đâu?
:::
