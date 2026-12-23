---
title: "Một dạng song tuyến tính với một giá trị lớn nhất"
source: content/T3-analytic-number-theory/10-large-sieve/08-anls-bilinear.md
source_hash: "0c617d3d"
translator: agent
reviewed_by: ""
---

Chương 11 cần các tổng theo các tích $mn$ với một điều kiện $mn \le u$, và với $u$ xấu nhất cho mỗi đặc trưng. Ta chứng tỏ rằng điều kiện này chỉ tốn một lôgarit.

## Khi không có điều kiện

Cho $a_1, \dots, a_M$ và $b_1, \dots, b_N$ là các số phức, và đặt $A^2 = \sum_m |a_m|^2$ và $B^2 = \sum_n |b_n|^2$ với $A, B \ge 0$. Vì $\chi(mn) = \chi(m) \chi(n)$, một tổng trên mọi cặp là một tích. Theo bất đẳng thức Cauchy-Schwarz và hai lần dùng @thm:anls-multiplicative, ta có
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, \Big| \sum_{m \le M} \sum_{n \le N} a_m b_n \chi(mn) \Big| \le \sqrt{M + Q^2} \, \sqrt{N + Q^2} \, A B . $$ {#eq:anls-product}
Khi $M$ và $N$ gần $Q^2$, vế phải vào khoảng $Q^2 A B$. Cận tầm thường vào khoảng $Q^2 \sqrt{MN} \, A B$. Vậy mỗi biến trong hai biến tiết kiệm được một căn bậc hai.

## Tách các biến

Tích phân Dirichlet viết điều kiện $mn \le u$ thành một tích phân của một tích (@prop:res-dirichlet-integral).

::: lemma lem:anls-separation
Cho $T > 0$, $\beta > 0$ và cho $\alpha \ne \pm\beta$ là số thực. Đặt $\kappa = 1$ nếu $|\alpha| < \beta$ và $\kappa = 0$ nếu $|\alpha| > \beta$. Khi đó
$$ \Big| \frac1\pi \int_{-T}^T e^{i\alpha t} \, \frac{\sin \beta t}t \, dt - \kappa \Big| \le \frac2{T \, \big| |\alpha| - \beta \big|} . $$
:::

::: proof
Chỉ có phần chẵn $\cos \alpha t$ của $e^{i\alpha t}$ đóng góp, nên ta có thể lấy $\alpha \ge 0$. Với $2 \cos \alpha t \, \sin \beta t = \sin (\beta + \alpha)t + \sin (\beta - \alpha)t$, số hạng thứ nhất là
$$ \frac1\pi \int_0^T \frac{\sin (\beta + \alpha)t}t \, dt + \frac1\pi \int_0^T \frac{\sin (\beta - \alpha)t}t \, dt . $$
Với $c > 0$ ta có $\int_0^T \frac{\sin ct}t \, dt = \frac\pi2 - \int_{cT}^\infty \frac{\sin t}t \, dt$. Một lần tích phân từng phần chặn tích phân cuối bởi $\frac2{cT}$. Với $c < 0$ thì dấu đổi. Vậy hai số hạng là $\frac12$ và $\pm\frac12$ với tổng sai số không vượt quá $\frac1\pi \cdot \frac4{T|\beta - \alpha|}$, và $\frac4\pi < 2$.
:::

Ta dùng bổ đề này với $\alpha = \log mn$ và $\beta = \log u$. Khi đó $e^{i\alpha t} = m^{it} n^{it}$ là một tích, và $|m^{it}| = |n^{it}| = 1$. Vậy các hệ số thay đổi, nhưng giá trị tuyệt đối của chúng thì không.

::: theorem thm:anls-bilinear (Sàng lớn song tuyến tính với một giá trị lớn nhất)
Tồn tại một hằng số tuyệt đối $C$ sao cho với mọi số nguyên $M, N, Q \ge 1$ và mọi số phức $a_m$ và $b_n$
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, \max_u \Big| \sum_{\substack{m \le M, \, n \le N \\ mn \le u}} a_m b_n \chi(mn) \Big| \le C \sqrt{M + Q^2} \, \sqrt{N + Q^2} \, A B \log(2MN) . $$ {#eq:anls-bilinear}
Giá trị lớn nhất được lấy trên mọi số thực $u$, và nó nằm bên trong tổng theo các đặc trưng.
:::

::: proof
*Các giá trị của $u$.* Tổng bên trong bằng 0 với $u < 1$. Nó chỉ thay đổi khi $u$ đi qua một số nguyên không vượt quá $MN$. Vậy ta có thể lấy $u = k + \frac12$ với một số nguyên $1 \le k \le MN$. Khi đó với mọi số nguyên $j$ với $1 \le j \le MN$ ta có $j \ne u$ và
$$ \Big| \log \frac ju \Big| \ge \log \frac{k + 1}{k + \frac12} \ge \frac{1/2}{k + 1} \ge \frac1{4MN} , $$
vì $\log \frac{k + 1/2}k$, giá trị ứng với $j = k$, lớn hơn $\log \frac{k + 1}{k + 1/2}$.

*Tích phân.* Đặt $T = (MN)^{3/2}$, và với một đặc trưng $\chi$ đặt
$$ F(t) = \sum_{m \le M} a_m m^{it} \chi(m) , \qquad G(t) = \sum_{n \le N} b_n n^{it} \chi(n) . $$
Dùng @lem:anls-separation với $\alpha = \log mn \ge 0$ và $\beta = \log u > 0$, nhân với $a_m b_n \chi(mn)$ rồi lấy tổng, ta được
$$ \sum_{mn \le u} a_m b_n \chi(mn) = \frac1\pi \int_{-T}^T F(t) \, G(t) \, \frac{\sin(t \log u)}t \, dt + E , $$
$$ |E| \le \sum_{m, n} |a_m b_n| \, \frac{8MN}T \le \sqrt M A \cdot \sqrt N B \cdot \frac{8MN}T = 8AB . $$

*Giá trị lớn nhất biến mất.* Đặt $\ell = \log(2MN)$. Vì $1 < u \le 2MN$, ta có $\big| \frac{\sin(t \log u)}t \big| \le \min\big(\ell, \frac1{|t|}\big)$ với mọi $u$ này. Vậy với mỗi đặc trưng, giá trị lớn nhất theo $u$ không vượt quá
$$ \frac1\pi \int_{-T}^T |F(t) \, G(t)| \min\Big(\ell, \frac1{|t|}\Big) \, dt + 8AB . $$
Vế trái của @eq:anls-bilinear là một tổng hữu hạn của các số này, và ta có thể lấy tổng dưới dấu tích phân. Với mỗi $t$, tổng của $\frac q{\varphi(q)} |F(t) G(t)|$ không vượt quá $\sqrt{M + Q^2} \sqrt{N + Q^2} \, AB$, theo @eq:anls-product cho các hệ số $a_m m^{it}$ và $b_n n^{it}$. Tích phân của giá trị nhỏ nhất không vượt quá
$$ 2 \int_0^1 \ell \, dt + 2 \int_1^T \frac{dt}t = 2\ell + 3 \log(MN) \le 5\ell . $$
Có nhiều nhất $\varphi(q)$ đặc trưng nguyên thủy modulo $q$, nên các số hạng $8AB$ cộng lại không vượt quá $8AB \sum_{q \le Q} q \le 8Q^2 AB$. Số này không vượt quá $8 \sqrt{M + Q^2} \sqrt{N + Q^2} \, AB$, và $8 \le 12\ell$. Gộp lại, ta có thể lấy $C = \frac5\pi + 12 < 14$.
:::

Lôgarit đến từ tích phân của $\frac1{|t|}$. Để thử, hãy lấy các dấu ngẫu nhiên $a_m$ và $b_n$ với $M = 30$, $N = 50$ và $Q = 10$. Tổng trong @eq:anls-product là 392.9, và khi có giá trị lớn nhất thì nó là 610.2. Vế phải của @eq:anls-product là $\sqrt{130 \cdot 150 \cdot 30 \cdot 50} = 5408.3$.

::: check chk:anls-bilinear
1. Giá trị lớn nhất theo $u$ có thể đứng bên ngoài tổng theo $\chi$. Khẳng định nào trong hai khẳng định mạnh hơn?
2. Cho $N = 1$. @thm:anls-bilinear nói gì về các tổng $\sum_{m \le u} a_m \chi(m)$?
:::
