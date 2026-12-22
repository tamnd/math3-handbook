---
title: "Lời giải"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/solutions.md
source_hash: "d391d190"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cdiv-opening
1. Với $k = \mathbb{C}$ có một không điểm cấp $1$ tại mỗi nghiệm trong ba nghiệm của $t^3 = 1$ và một cực điểm cấp $5$ tại $0$. Cấp tại $\infty$ là $5 - 3 = 2$. Trong đặc số $3$ ta có $t^3 - 1 = (t - 1)^3$. Vậy chỉ có các không điểm là $1$, với cấp $3$, và $\infty$, với cấp $2$.
2. Đó là các hàm $c \, t(t - 1)/(t - 2)^2$ với $c \ne 0$. Cấp tại $\infty$ là $2 - 2 = 0$.
3. Hai cấp đầu là $-4$ và $-5$. Trên đường cong $x^3 - y^2 = x$, nên cấp cuối là $-2$. Hai số hạng $x^3$ và $y^2$ có cấp $-6$ và triệt tiêu nhau một phần.
:::

::: answer chk:cdiv-curves
1. Tại $(0, 0)$ các cấp của $y$ và $x$ là $1$ và $2$, nên $y - x$ có cấp $1$. Tại $(1, 0)$ giá trị của nó là $-1$, nên cấp là $0$. Tại $O$ các cấp là $-3$ và $-2$, nên cấp là $-3$.
2. Gần $p$ ánh xạ là $[x : y]$. Cả hai tọa độ đều chính quy và $x(p) = 1$. Giá trị là $[1 : 0] = \infty$, và $x/y$ có một cực điểm cấp $1$.
3. Ở đây $m = 2$ và $\tilde h(u) = 1 + u^6$. Vậy có hai điểm, với $u = 0$ và $c = 1$ hoặc $c = -1$.
:::

::: answer chk:cdiv-degree
1. Các cực điểm của $x^2$ là $4 \, O$, nên bậc là $4$. Điểm duy nhất nằm trên $0$ là $(0, 0)$, với chỉ số $4$.
2. Các không điểm của $x - a$ là $p$ và $q$, với $p = q$ nếu $b = 0$, và cực điểm của nó là $2 \, O$. Vậy $p + q - 2 \, O = \operatorname{div}(x - a)$.
3. Có. Hàm $x$ trên $y^2 = x^3 - x$ có cực điểm $2 \, O$, và đường cong này không đẳng cấu với $\mathbb{P}^1$.
:::

::: answer chk:cdiv-spaces
1. Các hàm là $(t - 1)P(t)/t^2$ với một đa thức $P$. Cấp tại $\infty$ là $2 - 1 - \deg P \ge -1$, nên $\deg P \le 2$. Một cơ sở là $(t - 1)/t^2$, $(t - 1)/t$, $t - 1$.
2. Không gian $L(3 \, O)$ gồm các hàm $a + bx + cy$. Giá trị tại $(0, 0)$ là $a$, nên $L(3 \, O - (0, 0))$ có cơ sở $x, y$. Trong $a + bx + cy + ex^2$ các cấp tại $(0, 0)$ là $0, 2, 1, 4$. Cấp ít nhất $2$ có nghĩa là $a = c = 0$, và một cơ sở là $x, x^2$.
3. Ta có $l(O) = l(0) = 1$, nên $O$ là một điểm cơ sở của $|O|$. Thật ra $|O| = \{ O \}$. Với $|3 \, O|$ các hàm $1, x, y$ không có không điểm chung ngoài $O$, và $l(2 \, O) = l(3 \, O) - 1$. Vậy không có điểm cơ sở.
:::

::: answer chk:cdiv-riemann
1. Ta có $4 \le l(D) \le 6$. (Mục 8.7 cho thấy giá trị đó là $4$.)
2. Ta có $l(D) \ge \deg D + 1 - g \ge 1$. Vậy có một hàm khác không $f \in L(D)$, và $\operatorname{div} f + D$ hữu hiệu và tương đương với $D$.
3. Không. Các đa thức chỉ có nghiệm đơn, nên các giống là $3$ và $2$. Giống chỉ phụ thuộc vào trường hàm trên $k$.
:::

::: answer chk:cdiv-repartitions
1. Đó là các hàm $t^2 + 3/t + c$ với $c \in k$. Không còn hàm nào khác, vì hiệu của hai hàm như thế không có cực điểm.
2. Có: hàm $x$. Nó có cực điểm $2 \, O$, và số hạng đầu của nó là $1/w^2$.
3. Trong chứng minh của @lem:cdiv-form-divisor ta đã thấy $\mathcal{R}(\max(D, E)) = \mathcal{R}(D) + \mathcal{R}(E)$. Vậy $\omega$ là một phần tử khác không của $\Omega(\max(D, E))$, và số chiều của không gian này là $i(\max(D, E))$.
:::

::: answer chk:cdiv-riemann-roch
1. Ta có $l(D) = 2 + l(K - D)$, và $\deg(K - D) = 0$. Vậy $l(K - D) = 1$ nếu $D \sim K$, và nó bằng $0$ trong trường hợp còn lại. Do đó $l(D) = 3$ với $D$ chính tắc, và $l(D) = 2$ với mọi ước khác.
2. Nếu $2p$ chính tắc thì $l(2p) = g = 2$. Nếu $l(2p) = 2$ thì $2p$ chính tắc theo @lem:cdiv-canonical-test, vì $\deg 2p = 2 = 2g - 2$.
3. Nếu $\deg D > 0$ thì $l(D) = \deg D$. Nếu $\deg D < 0$ thì $l(D) = 0$. Với $\deg D = 0$ ta có $l(D) = 1$ nếu $D \sim 0$, và $l(D) = 0$ trong trường hợp còn lại.
:::

::: answer chk:cdiv-differentials
1. Ta có $dy = \frac{1}{2}(3x^2 - 1) \, dx/y$ và $\operatorname{div}(dx/y) = 0$. Vậy $\operatorname{div}(dy) = \operatorname{div}(3x^2 - 1)$. Đây là tổng của bốn điểm với $3x^2 = 1$, trừ đi $4 \, O$. Bốn điểm này khác nhau, vì $x^3 - x \ne 0$ tại đó.
2. Ta có $\frac{1}{t^2 - 1} = \frac{1}{2}\bigl( \frac{1}{t - 1} - \frac{1}{t + 1} \bigr)$. Các thặng dư là $\frac{1}{2}$ tại $1$ và $-\frac{1}{2}$ tại $-1$. Tại $\infty$ và tại mọi điểm khác $\omega$ chính quy, và thặng dư là $0$.
3. Ước $4p$ là một ước chính tắc, nên $l(4p) = g = 3$. Khi đó $K - 3p \sim p$ và $l(3p) = 3 + 1 - 3 + l(p) = 2$.
:::

::: answer chk:cdiv-hurwitz
1. Với bậc $2$ mỗi điểm phân nhánh có $e_p = 2$. Vậy $2g - 2 = 2 \cdot 0 + 4$ và $g = 3$.
2. Công thức cho $2g - 2 = -2n$. Vì $g \ge 0$ và $n \ge 1$, ta được $g = 0$ và $n = 1$.
3. Các điểm phân nhánh là $1$ và $-1$ với $e_p = 2$, và $\infty$ với $e_p = 3$. Công thức cho $-2 = 3 \cdot (-2) + 1 + 1 + 2$, và điều này đúng.
:::

::: answer chk:cdiv-link-g6
1. Giống bằng $3$. Vậy mặt có $3$ quai, và có $3$ vi phân chỉnh hình độc lập.
2. Ở đây: giá trị $f(p)$ của một hàm chính quy nằm trong $k$, nên thêm một điểm làm $l$ thay đổi nhiều nhất $1$ và $\dim \mathcal{R}(D)$ thay đổi đúng $1$. Định lý thặng dư còn lấy căn của các chuỗi. Trong G6 phương trình Laplace và các tích phân trên các đường và các mặt cần đến $\mathbb{C}$.
:::

## Bài tập

::: solution exr:cdiv-line-function
1. Cho $\operatorname{char} k \ne 2$. Các không điểm là $1$ và $-1$ với cấp $1$, cực điểm là $0$ với cấp $3$, và cấp tại $\infty$ là $3 - 2 = 1$. Vậy $\operatorname{div} f = [1] + [-1] + [\infty] - 3[0]$. Nếu $\operatorname{char} k = 2$ thì $t^2 - 1 = (t - 1)^2$, và $\operatorname{div} f = 2[1] + [\infty] - 3[0]$.
2. Hàm $tf^2 = (t^2 - 1)^2/t^5$ có ước này. Hai hàm có cùng ước thì sai khác một nhân tử hằng. Vậy câu trả lời là $g = c(t^2 - 1)^2/t^5$ với $c \in k$, $c \ne 0$.
:::

::: solution exr:cdiv-line-spaces
Đặt $n = \deg D$, gọi $n_a$ là hệ số của $D$ tại $a \in k$ và $n_\infty$ là hệ số tại $\infty$. Đặt $h = \prod_a(t - a)^{n_a}$. Cho $f \ne 0$ và $P = fh$. Các điều kiện tại các điểm $a \in k$ nói rằng $P$ không có cực điểm trong $k$, nên $P$ là một đa thức. Cấp của $h$ tại $\infty$ là $-\sum_a n_a = n_\infty - n$. Vậy điều kiện tại $\infty$ là $-\deg P - (n_\infty - n) \ge -n_\infty$, tức là $\deg P \le n$. Do đó
$$ L(D) = \{ P/h : P \in k[t], \ \deg P \le n \} . $$
Nếu $n < 0$ thì không gian này bằng $0$. Nếu $n \ge 0$ thì các hàm $t^i/h$ với $0 \le i \le n$ là một cơ sở, và $l(D) = n + 1$.
:::

::: solution exr:cdiv-quintic
1. *Các dạng.* Với $m \ge 0$, bước 1 trong chứng minh của @thm:cdiv-plane-genus cho $l(mH) = \dim S_m - \dim S_{m - 5}$. Với $m = 0, 1, 2, 3, 4, 5$ các số này là $1, 3, 6, 10, 15, 20$. Với $m \ge 3$ chúng bằng $(m + 1)(m + 2)/2 - (m - 4)(m - 3)/2 = 5m - 5$. Với $m < 0$ bậc là số âm và $l(mH) = 0$.

   *Riemann-Roch.* Ở đây $\deg mH = 5m$, $g = 6$ và $K = 2H$. Vậy $l(mH) = 5m - 5 + l((2 - m)H)$. Với $m \ge 3$ số này là $5m - 5$. Với $m = 2$ nó là $5 + l(0) = 6$. Với $m = 0$ nó là $-5 + l(2H) = 1$. Với $m = 1$ định lý nói rằng $l(H) = l(H)$, và ta cần đến phép đếm các dạng.
2. Cho $L$ và $M$ là các dạng tuyến tính có hai đường thẳng không điểm khác nhau đi qua $p$, cả hai đều không tiếp xúc với $C$ tại $p$. Khi đó $\operatorname{div} L = p + E$ và $\operatorname{div} M = p + E'$ với các ước hữu hiệu $E, E'$ bậc $4$. Hai đường thẳng chỉ cắt nhau tại $p$, nên $E$ và $E'$ không có điểm chung. Do đó $\operatorname{div}(L/M) = E - E'$, và bậc của $L/M$ là $4$.
:::

::: solution exr:cdiv-line-differentials
1. Tại $a \in k$ hàm $t - a$ là một phần tử đơn trị hóa và $dt = d(t - a)$, nên cấp là $0$. Tại $\infty$ hàm $u = 1/t$ là một phần tử đơn trị hóa, và $dt = d(u^{-1}) = -u^{-2}du$. Vậy $\operatorname{div}(dt) = -2[\infty]$. Mỗi vi phân khác không có dạng $f \, dt$, và ước của nó có bậc $0 - 2 = -2$. Vậy nó có một cực điểm.
2. Cho $\omega = f \, dt$. Điều kiện là $\operatorname{div} f \ge [\infty] - [0] - [1]$. Vậy $f = P/(t(t - 1))$ với một đa thức $P$ và $2 - \deg P \ge 1$. Do đó $P = \alpha + \beta t$. Các nghiệm lập thành một không gian có số chiều $2$ với cơ sở
$$ \frac{dt}{t} , \qquad \frac{dt}{t - 1} , $$
vì hai vi phân này có nhiều nhất các cực điểm đơn tại $0$, $1$, $\infty$ và độc lập tuyến tính.
:::

::: solution exr:cdiv-inequivalent
1. Cho $\operatorname{div} f = p + q - 2r$. Ba điểm này khác nhau, nên cực điểm duy nhất của $f$ là $r$, với cấp $2$. Theo @cor:cdiv-degree-zero, $[k(C) : k(f)] = 2$. Thớ của $f$ trên $\infty$ là điểm $r$, và $e_r = 2$ theo @thm:cdiv-degree.
2. Nếu $n = 1$ thì $p \sim q$, điều này sai khi $g \ge 1$. Vậy $n \ge 2$. Cực điểm duy nhất của $f$ là $q$, với cấp $n$, nên $\deg f = n$ theo @cor:cdiv-degree-zero. Không điểm duy nhất là $p$, với cấp $n$. Vậy $e_p = e_q = n$. Cho $s$ chạy qua các điểm $s \ne p, q$. Theo @eq:cdiv-hurwitz
$$ 2g - 2 = -2n + 2(n - 1) + \sum_s(e_s - 1) , \qquad \text{nên} \quad \sum_s(e_s - 1) = 2g . $$
:::

::: solution exr:cdiv-two-projections
1. Các cực điểm của $y$ là $3 \, O$, nên bậc là $3$, và $O$ có $e = 3$. Cho $(a, b)$ là một điểm afin. Chỉ số phân nhánh là cấp của $y - b$ tại $(a, b)$. Đường tiếp tuyến là $2b(y - b) = (3a^2 - 1)(x - a)$. Nếu $3a^2 \ne 1$ thì đường thẳng $y = b$ không phải là tiếp tuyến, và $e = 1$.

   Cho $\operatorname{char} k = 3$. Khi đó $3a^2 - 1 = -1$, và $\infty$ là điểm rẽ nhánh duy nhất.

   Cho $\operatorname{char} k \ne 2, 3$. Có hai số $a$ với $3a^2 = 1$. Với chúng $b^2 = a(a^2 - 1) = -\frac{2}{3}a \ne 0$. Vậy có bốn điểm với $e > 1$, với bốn giá trị khác nhau của $b$. Các nghiệm của $x^3 - x - b^2$ có tổng $0$, nên nghiệm kép $a$ đi cùng nghiệm $-2a \ne a$, và $e = 2$. Các điểm rẽ nhánh là bốn giá trị này của $b$ và $\infty$.
2. Giống của $C$ là $1$, nên vế trái là $0$. Trong đặc số $0$ vế phải là $3 \cdot (-2) + 4 + 2 = 0$. Trong đặc số $3$ nó sẽ là $3 \cdot (-2) + 2 = -4$. Vậy ở đó công thức sai.
:::

::: solution exr:cdiv-bound
Đặt $n = \deg D \ge -1$, và cho $p \in C$. Ước $D - (n + 1)p$ có bậc $-1$, nên $l(D - (n + 1)p) = 0$. Ta cộng lại $p$ đúng $n + 1$ lần. Theo @lem:cdiv-one-step mỗi bước làm $l$ tăng nhiều nhất $1$. Vậy $l(D) \le n + 1$. Nếu $\deg D < -1$ thì $l(D) = 0$. Vậy $l(D)$ luôn hữu hạn.

Bây giờ cho $l(D) = n + 1$ và $n \ge 1$. Khi đó mỗi bước trong $n + 1$ bước làm $l$ tăng đúng $1$. Vậy ước $D' = D - (n - 1)p$, có bậc $1$, có $l(D') = 2$. Lấy một hàm khác không $f \in L(D')$. Ước $\operatorname{div} f + D'$ hữu hiệu và có bậc $1$, nên nó là một điểm $q$, và $l(q) = l(D') = 2$. Vậy có một hàm khác hằng trong $L(q)$. Hàm này có đúng một cực điểm, với cấp $1$, và $C \cong \mathbb{P}^1$ theo @cor:cdiv-one-pole.
:::

::: solution exr:cdiv-third-point
1. Đường thẳng là $y = mx$ với $m = b/a$. Ta thế nó vào phương trình: $x^3 - m^2x^2 - x = 0$. Các nghiệm là $0$, $a$ và tọa độ $x$ của $r$. Sau khi chia cho $x$, đa thức là $x^2 - m^2x - 1$, và tích các nghiệm của nó là $-1$. Vậy $x(r) = -1/a$ và
$$ r = \Bigl( -\frac{1}{a} , \ -\frac{b}{a^2} \Bigr) . $$
   Ta có $r = q$ khi và chỉ khi $a^2 = -1$, vì khi đó $-b/a^2 = b$. Với các $q$ này đường thẳng là tiếp tuyến tại $q$. Với $b^2 = a^3 - a = -2a \ne 0$ có bốn điểm như thế.
2. Cho $p' + q' + r$ là một thiết diện đường thẳng. Mọi thiết diện đường thẳng đều tương đương, nên $p' + q' + r \sim p + q + r$ và $p' + q' \sim p + q$. Ngược lại, cho $E = p' + q'$ là một ước hữu hiệu với $E \sim p + q$. Khi đó $E + r \sim H$ với thiết diện đường thẳng $H = p + q + r$. Vậy $E + r = \operatorname{div} f + H$ với $f \in L(H)$. Gọi $L_0$ là dạng tuyến tính với $\operatorname{div} L_0 = H$. Theo bước 1 trong chứng minh của @thm:cdiv-plane-genus, $f = L/L_0$ với một dạng tuyến tính $L$. Vậy $E + r = \operatorname{div} L$.
:::

::: solution exr:cdiv-genus-two
1. Ta có $l(K) = 2$ và $\deg K = 2$. Một phần tử khác không của $L(K)$ cho một ước chính tắc hữu hiệu, nên ta có thể giả sử $K \ge 0$. Khi đó $1 \in L(K)$, và có một hàm khác hằng $f \in L(K)$. Ước các cực điểm của nó nhiều nhất là $K$, nên bậc của nó là $1$ hoặc $2$. Bậc $1$ sẽ cho $C \cong \mathbb{P}^1$, là đường cong có giống $0$. Vậy bậc là $2$.
2. Cho $f_j$ có bậc $2$, và gọi $D_j$ là ước các cực điểm của nó. Khi đó $\deg D_j = 2 = 2g - 2$, và $1, f_j \in L(D_j)$ cho $l(D_j) \ge 2 = g$. Theo @lem:cdiv-canonical-test cả hai $D_j$ đều chính tắc. Vậy $l(D_j) = 2$, các hàm $1, f_j$ là một cơ sở của $L(D_j)$, và $D_1 - D_2 = \operatorname{div} h$ với một $h$ nào đó. Ánh xạ $f \mapsto fh$ là một đẳng cấu $L(D_1) \to L(D_2)$. Vậy $1 = h(c + df_1)$ và $f_2 = h(a + bf_1)$ với $a, b, c, d \in k$. Thương của hai đẳng thức này là điều cần chứng minh.
3. Theo @thm:cdiv-hurwitz ta có $2 = 2 \cdot (-2) + \sum(e_p - 1)$, và $e_p \le 2$. Vậy có $6$ điểm phân nhánh. Không có hai điểm nào trong số đó nằm trong cùng một thớ, vì tổng các chỉ số trong một thớ là $2$. Vậy có $6$ điểm rẽ nhánh.
:::

::: solution exr:cdiv-embedding
*Không có điểm cơ sở.* Theo @lem:cdiv-one-step mỗi điểm làm $l$ giảm nhiều nhất $1$. Vì $l(D - p - q) = l(D) - 2$, ta có $l(D - p) = l(D) - 1$ với mọi $p$, và
$$ L(D - p - q) \ne L(D - p) \ne L(D) \qquad \text{với mọi } p, q \in C . $$
Hơn nữa $l(D) \ge 2$, nên $r \ge 1$. Gọi $f_0, \dots, f_r$ là cơ sở của $L(D)$ xác định $\varphi = \varphi_D$. Với một dạng tuyến tính $\Lambda = \sum a_iX_i$, đặt $f_\Lambda = \sum a_if_i$. Theo @eq:cdiv-hyperplanes ta có $\Lambda(\varphi(p)) = 0$ khi và chỉ khi $\operatorname{ord}_pf_\Lambda > -n_p(D)$, tức là khi và chỉ khi $f_\Lambda \in L(D - p)$.

*Các điểm.* Cho $p \ne q$. Chọn $f_\Lambda \in L(D - p)$ không nằm trong $L(D - p - q)$. Khi đó nó không nằm trong $L(D - q)$. Vậy siêu phẳng $\Lambda = 0$ chứa $\varphi(p)$ và không chứa $\varphi(q)$. Do đó $\varphi$ là đơn ánh.

*Các phương.* Chọn $f_\Lambda \in L(D - p)$ không nằm trong $L(D - 2p)$, và $f_M \in L(D)$ không nằm trong $L(D - p)$. Khi đó các cấp tại $p$ là $-n_p(D) + 1$ và $-n_p(D)$. Hàm hữu tỉ $g = \Lambda/M$ trên $\mathbb{P}^r$ chính quy tại $\varphi(p)$, và $\varphi^*g = f_\Lambda/f_M$ có cấp $1$ tại $p$.

Theo @lem:cdiv-closed-embedding, $\varphi$ là một đẳng cấu lên một đường cong xạ ảnh trơn $C'$. Đường cong này không nằm trong một siêu phẳng nào. Theo @eq:cdiv-hyperplanes ước của $\Lambda$ trên $C'$ ứng với $\operatorname{div} f_\Lambda + D$ trên $C$, và bậc của nó là $\deg D$.
:::

::: solution exr:cdiv-genus-one-cubic
1. Theo @cor:cdiv-canonical-degree, $l(nO) = n$ với $n \ge 1$. Vậy có $x \in L(2O)$ không nằm trong $L(O) = k$, và $y \in L(3O)$ không nằm trong $L(2O)$. Các cấp cực điểm của chúng là $2$ và $3$. Các hàm $1, x, y, x^2, xy, x^3$ có các cấp cực điểm $0, 2, 3, 4, 5, 6$. Chúng độc lập tuyến tính, nên chúng là một cơ sở của $L(6O)$. Hàm $y^2$ nằm trong $L(6O)$ và không nằm trong $L(5O)$. Vậy
$$ y^2 = c \, x^3 + \text{một tổ hợp của } xy, x^2, y, x, 1 \qquad \text{với } c \ne 0 . $$
   Ta nhân với $c^2$ và dùng $cx$ và $cy$ thay cho $x$ và $y$. Khi đó các hệ số của $y^2$ và $x^3$ bằng $1$, và phương trình có dạng @eq:cdiv-weierstrass.
2. Các hàm $1, x, y$ là một cơ sở của $L(3O)$, và $3 = 2g + 1$. Theo @prop:cdiv-large-degree, $\varphi = [1 : x : y]$ là một đẳng cấu lên một đường cong trơn $C' \subseteq \mathbb{P}^2$. Chứng minh của @prop:cdiv-low-genus cho thấy $C' = V(F)$ với một dạng bất khả quy trơn $F$ bậc $3$. Dạng thuần nhất $G$ của @eq:cdiv-weierstrass triệt tiêu trên $C'$. Vậy $F$ chia hết $G$, và cả hai có bậc $3$. Do đó $G$ là một hằng số nhân với $F$, và $C'$ là đường bậc ba $G = 0$.
3. Đặt $Y = y + \frac{1}{2}(a_1x + a_3)$. Phương trình trở thành $Y^2 = h(x)$ với một đa thức $h$ bậc $3$. Phép đổi tọa độ là một phép biến đổi xạ ảnh, nên đường bậc ba này cũng trơn. Nếu $h$ có một nghiệm kép $a$ thì cả hai đạo hàm riêng $2Y$ và $-h'(x)$ của $Y^2 - h(x)$ sẽ bằng $0$ tại điểm $(a, 0)$ của đường cong. Vậy $h$ chỉ có nghiệm đơn.
:::

::: solution exr:cdiv-cubic-classes
1. *Đơn ánh.* Nếu $p - O \sim q - O$ thì $p \sim q$, và $p = q$ theo @cor:cdiv-one-pole, vì $C$ có giống $1$. *Toàn ánh.* Cho $E$ có bậc $0$. Bậc của $E + O$ là $1 \ge 2g - 1$, nên $l(E + O) = 1$. Vậy $E + O$ tương đương với một ước hữu hiệu bậc $1$, tức là một điểm $p$, và $E \sim p - O$. Song ánh này chuyển cấu trúc nhóm của $\operatorname{Cl}^0(C)$ sang $C$, và $O$ ứng với lớp $0$.
2. Ta có $p + q + r = 0$ trong nhóm khi và chỉ khi $p + q + r - 3O \sim 0$ như các ước. Điều này có nghĩa là ước $E = p + q + r$ tương đương với $H = 3O$. Một thiết diện đường thẳng tương đương với $H$. Ngược lại, cho $E \sim H$. Khi đó $E = \operatorname{div} f + H$ với $f \in L(H)$. Theo bước 1 trong chứng minh của @thm:cdiv-plane-genus, $f = L/L_0$ với các dạng tuyến tính $L$ và $L_0$, trong đó $\operatorname{div} L_0 = H$. Vậy $E = \operatorname{div} L$ là một thiết diện đường thẳng.
3. Đường thẳng ở vô cực cho $3O$, nên phần 2 áp dụng được. Với $p = (a, b)$ đường thẳng đứng $x = a$ cho $\operatorname{div}(x - az) = (a, b) + (a, -b) + O$. Vậy $-(a, b) = (a, -b)$. Đẳng thức $p + p = 0$ có nghĩa là $p = -p$. Điều này đúng với $p = O$ và với $b = 0$. Bốn điểm đó là $O$, $(0, 0)$, $(1, 0)$ và $(-1, 0)$.
:::

::: solution exr:cdiv-lueroth
1. Nếu bậc là $1$ thì $\varphi^* : k(t) \to k(C)$ là một đẳng cấu, và $C \cong \mathbb{P}^1$ theo @cor:cdiv-fields. Vậy $g = 0$.
2. Gọi $n \ge 1$ là bậc. Nếu $g' = 0$ thì không có gì phải chứng minh. Cho $g' \ge 1$. Khi đó $2g' - 2 \ge 0$, và @thm:cdiv-hurwitz cho
$$ 2g - 2 = n(2g' - 2) + \sum_p(e_p - 1) \ge 2g' - 2 . $$
   Vậy $g \ge g'$. Với $C = \mathbb{P}^1$ điều này nói rằng $g' = 0$.
3. Lấy $z \in M$ với $z \notin k$. Khi đó $k(t)$ hữu hạn trên $k(z)$ (@cor:cdiv-degree-zero), và $M$ cũng vậy. Vậy $M$ hữu hạn sinh trên $k$ với bậc siêu việt $1$. Theo @thm:cdiv-model có một đường cong xạ ảnh trơn $C'$ với $k(C') \cong M$. Phép bao hàm $M \subseteq k(t)$ cho một cấu xạ toàn ánh $\mathbb{P}^1 \to C'$ (@cor:cdiv-fields). Theo phần 2, $C'$ có giống $0$, nên $C' \cong \mathbb{P}^1$ theo @prop:cdiv-low-genus. Do đó $M \cong k(\mathbb{P}^1)$, và $M = k(s)$, trong đó $s$ là ảnh của tọa độ.
:::

::: solution exr:cdiv-gaps
1. Số $n$ là một khoảng trống khi và chỉ khi $l(np) = l((n - 1)p)$. Trong trường hợp còn lại $l(np) = l((n - 1)p) + 1$. Nếu $n - 1 \ge 2g - 1$ thì cả hai giá trị suy ra từ @cor:cdiv-canonical-degree, và chúng khác nhau. Vậy mọi khoảng trống đều nhiều nhất là $2g - 1$. Với $g = 0$ không có khoảng trống. Cho $g \ge 1$. Ta có $l(0) = 1$ và $l((2g - 1)p) = g$. Vậy trong $2g - 1$ bước từ $0$ đến $2g - 1$, có đúng $g - 1$ bước làm $l$ tăng. Còn lại $g$ bước là các khoảng trống.
2. Ở đây $g = 3$ và $K = H$, nên $l(np) = n - 2 + l(H - np)$, và mọi khoảng trống đều nhiều nhất là $5$. Theo bước 1 trong chứng minh của @thm:cdiv-plane-genus, $l(H - np)$ là số chiều của không gian các dạng tuyến tính $L$ với $\operatorname{ord}_pL \ge n$. Số này là $2$ với $n = 1$ và $1$ với $n = 2$. Với $n \ge 3$ nó là $1$ nếu $n \le m$, và $0$ nếu $n > m$.

   | $m$ | $l(np)$ với $n = 0, 1, 2, 3, 4, 5$ | Các khoảng trống |
   | --- | --- | --- |
   | $2$ | $1, 1, 1, 1, 2, 3$ | $1, 2, 3$ |
   | $3$ | $1, 1, 1, 2, 2, 3$ | $1, 2, 4$ |
   | $4$ | $1, 1, 1, 2, 3, 3$ | $1, 2, 5$ |
:::

::: solution exr:cdiv-clifford
1. Nếu $f \in L(D)$ và $f' \in L(K - D)$ khác $0$ thì $\operatorname{div}(ff') + K = (\operatorname{div} f + D) + (\operatorname{div} f' + K - D) \ge 0$. Vậy $ff'$ là một phần tử khác không của $L(K)$, và $\dim L(K) = g$. Trong tọa độ, ánh xạ này được cho bởi các dạng song tuyến tính không có không điểm chung. Vậy nó là hợp thành của ánh xạ Segre (@prop:mrat-segre) với một ánh xạ cho bởi các dạng tuyến tính, và nó là một cấu xạ (@prop:mrat-forms). Viết $E = \operatorname{div} f + D$ và $E' = \operatorname{div} f' + K - D$. Các ước hữu hiệu này xác định $[f]$ và $[f']$. Điểm ảnh xác định ước hữu hiệu $E + E'$. Một ước hữu hiệu là tổng của hai ước hữu hiệu chỉ theo hữu hạn cách. Vậy các thớ hữu hạn.
2. Đa tạp $X = \mathbb{P}^r \times \mathbb{P}^s$ bất khả quy và có số chiều $r + s$ (@prop:vdim-product). Ảnh $Y$ của nó trong $\mathbb{P}^{g - 1}$ là đóng (@cor:mrat-image) và bất khả quy. Vì các thớ hữu hạn, $\dim Y = r + s$ (@thm:vdim-fibres). Vậy $r + s \le g - 1$, tức là $l(D) + l(K - D) \le g + 1$. Ta cộng bất đẳng thức này với định lý Riemann-Roch $l(D) - l(K - D) = \deg D + 1 - g$, và được $2 \, l(D) \le \deg D + 2$.
3. Giống là $m$ và $K = (2m - 2)O$. Vậy $K - D = (2m - 2 - 2j)O$ hữu hiệu, và các giả thiết được thỏa mãn. Không gian $L(2jO)$ có cơ sở $1, x, \dots, x^j$, vì $y$ có một cực điểm cấp $2m + 1 > 2j$. Vậy $l(D) = j + 1 = \frac{1}{2}\deg D + 1$.
:::

::: solution exr:cdiv-tate
Ta nói rằng một ánh xạ tuyến tính có *hạng hữu hạn* nếu ảnh của nó có số chiều hữu hạn. Vết là tuyến tính trên các ánh xạ $A \to A$ có hạng hữu hạn. Nếu $X : U \to U'$ và $Y : U' \to U$ tuyến tính và một trong hai có hạng hữu hạn thì $\operatorname{Tr}(XY) = \operatorname{Tr}(YX)$. Chỉ cần kiểm tra điều này cho một ánh xạ hạng $1$, và khi đó cả hai vế là cùng một giá trị của một dạng tuyến tính.

1. Hạt nhân của $1 - \pi$ là $A$. Vậy ảnh của ánh xạ $(1 - \pi)g : A \to V$ đẳng cấu với $(gA + A)/A$, và ánh xạ này có hạng hữu hạn với mọi $g \in k(C)$. Với $a \in A$ ta có $T_fT_g(a) = \pi f\pi g a = \pi fga - \pi f(1 - \pi)ga$. Vì $fg = gf$,
$$ [T_f, T_g] = \pi g(1 - \pi)f - \pi f(1 - \pi)g \qquad \text{trên } A , $$
   và cả hai số hạng đều có hạng hữu hạn.

   *Tính độc lập với $\pi$.* Cho $\pi'$ là một phép chiếu khác và $T'_f = T_f + X_f$, nên $X_f = (\pi' - \pi)f$ trên $A$. Ánh xạ $\pi' - \pi$ bằng $0$ trên $A$, và $(fA + A)/A$ có số chiều hữu hạn. Vậy $X_f$ có hạng hữu hạn. Khi đó $[T'_f, T'_g] - [T_f, T_g] = [X_f, T_g] + [T_f, X_g] + [X_f, X_g]$, và mỗi giao hoán tử với một ánh xạ có hạng hữu hạn đều có vết $0$.

   *Thay đổi hữu hạn.* Cho $\pi' : V \to A'$ và $\rho : A' \to A$ là các phép chiếu, và lấy $\pi = \rho\pi'$ cho $A$. Cho $T'_f$ là ánh xạ ứng với $A'$. Ánh xạ $T_f\rho$ trên $A'$ sai khác $T'_f$ bởi một ánh xạ có hạng hữu hạn: trên $A$ hiệu là $(1 - \rho)\pi'f$, và $1 - \rho$ có hạng hữu hạn trên $A'$. Hạt nhân của $\rho$ có số chiều hữu hạn. Như trước, $\operatorname{Tr}[T'_f, T'_g] = \operatorname{Tr}[T_f\rho, T_g\rho]$. Vì $\rho$ là ánh xạ đồng nhất trên $A$, $[T_f\rho, T_g\rho] = [T_f, T_g]\rho$, và vết của nó là $R_A(f, g)$.

2. Chọn các phần bù: $V = V_1 \oplus V_2 \oplus V_3 \oplus V_4$ với $A \cap B = V_1$, $A = V_1 \oplus V_2$ và $B = V_1 \oplus V_3$. Khi đó $A + B = V_1 \oplus V_2 \oplus V_3$. Gọi $e_i$ là phép chiếu lên $V_i$. Với một tập chỉ số $I$, gọi $V_I$ là tổng của các $V_i$ với $i \in I$. Nó ổn định khi và chỉ khi $e_jfe_i$ có hạng hữu hạn với mọi $f$ và mọi $i \in I$, $j \notin I$. Với $A$ đó là các cặp $(i, j) = (1, 3), (1, 4), (2, 3), (2, 4)$, và với $B$ là các cặp $(1, 2), (1, 4), (3, 2), (3, 4)$. Các cặp cho $A \cap B$ là $(1, 2), (1, 3), (1, 4)$, và các cặp cho $A + B$ là $(1, 4), (2, 4), (3, 4)$. Tất cả chúng đều có mặt trong hai danh sách đầu. Vậy $A \cap B$ và $A + B$ ổn định. Với mỗi cặp trong các danh sách, đặt
$$ c_{ij} = \operatorname{Tr}(e_ige_jfe_i) - \operatorname{Tr}(e_ife_jge_i) . $$
   Theo công thức của $[T_f, T_g]$ trong phần 1, $R_{V_I}(f, g)$ là tổng của các $c_{ij}$ với $i \in I$ và $j \notin I$. Vậy
$$ R_A + R_B - R_{A \cap B} - R_{A + B} = c_{23} + c_{32} . $$
   Với các cặp $(2, 3)$ và $(3, 2)$ cả bốn khối đều có hạng hữu hạn. Ta có $\operatorname{Tr}(e_2ge_3 \cdot e_3fe_2) = \operatorname{Tr}(e_3fe_2 \cdot e_2ge_3)$, và điều tương tự khi đổi chỗ $f$ và $g$. Vậy $c_{23} + c_{32} = 0$.

3. Viết $\mathcal{O} = \mathcal{O}_{C,p}$. Nó ổn định, vì $f\mathcal{O} = t^n\mathcal{O}$ với $n = \operatorname{ord}_pf$. Mỗi phần tử của $k(C)$ là tổng của một phần tử của $\mathcal{O}$ và một tổ hợp của $t^{-1}, t^{-2}, \dots$ theo đúng một cách. Gọi $\pi$ là phép chiếu lên phần thứ nhất.

   *Các lũy thừa của $t$.* Cho $f = t^i$, $g = t^j$, và xét $Z = \pi g(1 - \pi)f$ trên $\mathcal{O}$. Nếu $i \ge 0$ thì $Z = 0$. Cho $i < 0$. Khi đó $Z$ bằng $0$ trên $t^{-i}\mathcal{O}$. Với $0 \le n < -i$ nó gửi $t^n$ tới $t^{n + i + j}$ hoặc tới $0$. Vậy vết của nó là $0$ nếu $i + j \ne 0$, và là $-i$ nếu $i + j = 0$. Theo cùng cách đó ta tìm được vết của $\pi f(1 - \pi)g$. Vậy $R(t^i, t^j) = 0$ nếu $i + j \ne 0$. Nếu $i + j = 0$ thì $R(t^i, t^j) = \max(-i, 0) - \max(-j, 0) = j$. Hệ số của $t^{-1}$ trong $t^i \cdot jt^{j - 1}$ cũng là số đó.

   *Các số hạng nhỏ.* Cho $\operatorname{ord}_pf + \operatorname{ord}_pg \ge 1$. Ta chứng minh $R(f, g) = 0$. Nếu cả hai cấp ít nhất là $0$ thì $T_f$ và $T_g$ là các phép nhân, và chúng giao hoán. Vì $R(f, g) = -R(g, f)$, bây giờ ta có thể giả sử $\operatorname{ord}_pf = M > 0$ và $\operatorname{ord}_pg = -m < 0$ với $M > m$. Khi đó $(1 - \pi)f = 0$ trên $\mathcal{O}$. Đặt $Y = \pi f(1 - \pi)g$. Với $n \ge m$ nó bằng $0$ trên $t^n\mathcal{O}$. Với $0 \le n < m$ ánh xạ $(1 - \pi)g$ gửi $t^n\mathcal{O}$ vào $t^{n - m}\mathcal{O}$, và $Y$ gửi nó vào $t^{n - m + M}\mathcal{O} \subseteq t^{n + 1}\mathcal{O}$. Vậy $Y$ lũy linh và có vết $0$. Hệ số của $t^{-1}$ trong $f \, dg/dt$ cũng là $0$, vì hàm này có cấp ít nhất $\operatorname{ord}_pf + \operatorname{ord}_pg - 1 \ge 0$.

   *Mọi hàm.* Cả hai vế đều song tuyến tính theo $f$ và $g$. Ta tách ra hữu hạn số hạng của chuỗi Laurent của $f$ và của $g$. Theo trường hợp thứ hai, phần còn lại không ảnh hưởng gì, và trường hợp thứ nhất kết thúc chứng minh.

4. Cho $\omega = h \, dt = h_1 \, ds$ với hai phần tử đơn trị hóa $t$ và $s$. Khi đó $h_1 = h \, dt/ds$. Ta áp dụng phần 3 cho $f = h$ và $g = t$, một lần với phần tử đơn trị hóa $t$ và một lần với $s$. Số $R_{\mathcal{O}}(h, t)$ là hệ số của $t^{-1}$ trong $h$, và nó là hệ số của $s^{-1}$ trong $h \, dt/ds = h_1$. Vậy hai thặng dư bằng nhau. Cùng lập luận đó cho $\operatorname{Res}_p(f \, dg) = R_{\mathcal{O}}(f, g)$ với mọi $f, g \in k(C)$.

5. *Các phần địa phương.* Không gian $A = \mathcal{R}(0)$ ổn định, vì $f\mathcal{R}(0) = \mathcal{R}(-\operatorname{div} f)$ và $\dim_k \mathcal{R}(E)/\mathcal{R}(D)$ hữu hạn với $D \le E$. Ta dùng một phép chiếu $\pi_p : k(C) \to \mathcal{O}_{C,p}$ tại mỗi điểm, và chúng lập thành một phép chiếu $\pi : \mathcal{R} \to \mathcal{R}(0)$. Khi đó $T_f$ và $T_g$ tác động tại từng điểm một cách riêng biệt. Nếu $f$ và $g$ chính quy tại $p$ thì các phần của chúng tại $p$ giao hoán. Điều này đúng với mọi $p$ trừ hữu hạn điểm. Vậy
$$ R_{\mathcal{R}(0)}(f, g) = \sum_{p \in C} R_{\mathcal{O}_{C,p}}(f, g) = \sum_{p \in C}\operatorname{Res}_p(f \, dg) . $$

   *Phần toàn cục.* Trên $B = k(C)$ và trên $V = \mathcal{R}$ các ánh xạ $T_f$ là các phép nhân. Vậy $R_B = R_V = 0$. Không gian $A \cap B = L(0) = k$ có số chiều hữu hạn, và theo phép thay đổi hữu hạn từ không gian $0$ ta được $R_{A \cap B} = 0$. Không gian $A + B = \mathcal{R}(0) + k(C)$ có đối chiều $i(0) = g$ trong $\mathcal{R}$ theo @prop:cdiv-index, nên $R_{A + B} = R_V = 0$. Theo phần 2, $R_A = 0$. Theo công thức cho các phần địa phương, tổng các thặng dư của $f \, dg$ bằng $0$. Mỗi vi phân hữu tỉ có dạng $f \, dx$ với một $x$ cố định có $dx \ne 0$.
:::

::: solution exr:cdiv-count-points
1. Với mỗi $x$, số các $y$ với $y^2 = x^3 + ax + b$ là $0$, $1$ hoặc $2$.

```go file=examples/G7/divisors/divisors.go region=count
// Counts returns, for all smooth cubics y^2 = x^3 + ax + b over F_p with
// p > 3, how often each number of points occurs. The point O is counted.
func Counts(p int) map[int]int {
    r := map[int]int{}
    for a := 0; a < p; a++ {
        for b := 0; b < p; b++ {
            if (4*a*a*a+27*b*b)%p == 0 {
                continue // x^3 + ax + b has a double root
            }
            c, n := Curve{p, Poly{b, a, 0, 1}}, 1
            for x := 0; x < p; x++ {
                n += len(c.Over(x))
            }
            r[n]++
        }
    }
    return r
}
```

   Với $p = 13$ có $156$ đường bậc ba trơn.

   | $n$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ | $17$ | $18$ | $19$ | $20$ | $21$ |
   | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | đường bậc ba | $2$ | $9$ | $8$ | $15$ | $6$ | $20$ | $12$ | $12$ | $12$ | $20$ | $6$ | $15$ | $8$ | $9$ | $2$ |

   Mọi $n$ thỏa mãn $\lvert n - 14 \rvert \le 7 < 2\sqrt{13}$.
2. Đường bậc ba trơn khi và chỉ khi $h = x^3 + ax + b$ chỉ có nghiệm đơn. Một đa thức $h$ với một nghiệm bội $c$ là $(x - c)^2(x + 2c)$, vì tổng các nghiệm là $0$. Vậy $a = -3c^2$ và $b = 2c^3$. Nghiệm $c$ nằm trong $\mathbb{F}_p$: nếu $a \ne 0$ thì $c = -3b/(2a)$, và nếu $a = 0$ thì $c = 0$. Các $c$ khác nhau cho các cặp khác nhau, theo cùng công thức đó. Vậy có $p$ cặp với một nghiệm bội, và $p^2 - p$ cặp còn lại. Với $p = 13$ số này là $156$, như trong phần 1.
3. Với $x \in \mathbb{F}_p$, đặt $h(x) = x^3 + ax + b$ và $h_c(x) = x^3 + c^2ax + c^3b$. Khi đó $h_c(cx) = c^3h(x)$, và $c^3$ không là bình phương. Nếu $h(x) = 0$ thì cả hai đường cong có một điểm nằm trên $x$ và trên $cx$. Nếu $h(x) \ne 0$ thì đúng một trong hai số $h(x)$ và $c^3h(x)$ là bình phương. Vậy một đường cong có hai điểm và đường cong kia không có điểm nào. Trong mọi trường hợp tổng là $2$. Cùng với hai điểm $O$, tổng số là $2p + 2$.

   Ánh xạ $(a, b) \mapsto (c^2a, c^3b)$ là một song ánh của tập các đường bậc ba trơn. Vậy các số $n$ và $28 - n$ xuất hiện với số lần bằng nhau trong bảng, và giá trị trung bình là $14$.
:::

::: solution exr:cdiv-lean
Viết $f = a/b$ với $a, b \in R$ khác không. Theo cấu trúc của các iđêan của $R$ ta có $a = ut^m$ và $b = vt^n$ với các phần tử khả nghịch $u, v$ và $m, n \ge 0$. Vậy $f = uv^{-1}t^{m - n}$.

```lean
import Mathlib.RingTheory.DiscreteValuationRing.Basic

example {R M : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    [Field M] [Algebra R M] [IsFractionRing R M] {t : R} (ht : Irreducible t)
    {f : M} (hf : f ≠ 0) :
    ∃ (n : ℤ) (u : Rˣ), f = algebraMap R M u * algebraMap R M t ^ n := by
  obtain ⟨a, b, hb, rfl⟩ := IsFractionRing.div_surjective (A := R) f
  have ha : a ≠ 0 := by
    rintro rfl
    simp at hf
  have hb0 : b ≠ 0 := nonZeroDivisors.ne_zero hb
  obtain ⟨m, u, rfl⟩ := IsDiscreteValuationRing.eq_unit_mul_pow_irreducible ha ht
  obtain ⟨n, v, rfl⟩ := IsDiscreteValuationRing.eq_unit_mul_pow_irreducible hb0 ht
  have htM : algebraMap R M t ≠ 0 := by
    simpa using ht.ne_zero
  have hv : algebraMap R M v ≠ 0 := by
    simp
  have hinv : algebraMap R M ((v⁻¹ : Rˣ) : R) * algebraMap R M v = 1 := by
    rw [← map_mul, ← Units.val_mul, inv_mul_cancel, Units.val_one, map_one]
  refine ⟨m - n, u * v⁻¹, ?_⟩
  rw [zpow_sub₀ htM, zpow_natCast, zpow_natCast, Units.val_mul, map_mul, map_mul,
    map_mul, map_pow, map_pow, div_eq_iff (mul_ne_zero hv (pow_ne_zero n htM))]
  field_simp
  linear_combination -hinv
```

Các dòng đầu viết $f = a/b$ và thay $a$ và $b$ bằng một phần tử khả nghịch nhân với một lũy thừa. Phần còn lại là phép tính với $v^{-1}v = 1$ trong $M$.
:::
