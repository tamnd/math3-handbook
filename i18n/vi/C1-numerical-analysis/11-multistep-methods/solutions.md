---
title: "Lời giải"
source: content/C1-numerical-analysis/11-multistep-methods/solutions.md
source_hash: "7bc129e6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lmm-adams
1. Tổng các hàm cơ sở Lagrange bằng 1, vì chúng nội suy đúng hằng số 1. Lấy tích phân $\sum_j \ell_j = 1$ trên bước cuối: theo đơn vị $h$, tổng các trọng số bằng độ dài 1 của bước.
2. $y_2 = e^{-0.1} + 0.1 \, (-\frac{3}{2} e^{-0.1} + \frac{1}{2}) = 0.819112$, so với $e^{-0.2} = 0.818731$. Sai số là $-3.8 \cdot 10^{-4}$.
3. Theo @eq:lmm-milne với thừa số $-\frac{1}{6}$: $-\frac{1}{6} (1.2316 - 1.2340) = 4 \cdot 10^{-4}$.
:::

::: answer chk:lmm-general
1. AB3: $\rho(\zeta) = \zeta^{3} - \zeta^{2}$, $\sigma(\zeta) = \frac{1}{12} (23 \zeta^{2} - 16 \zeta + 5)$. BDF2: $\rho(\zeta) = \zeta^{2} - \frac{4}{3} \zeta + \frac{1}{3}$, $\sigma(\zeta) = \frac{2}{3} \zeta^{2}$.
2. Với $\alpha = (0, -1, 1)$ và $\beta = (-\frac{1}{2}, \frac{3}{2}, 0)$: $C_0 = 0$, $C_1 = 1 - 1 = 0$, $C_2 = \frac{3}{2} - \frac{3}{2} = 0$ và $C_3 = \frac{7}{6} - \frac{3}{4} = \frac{5}{12}$. Vì $\sigma(1) = 1$ nên hằng số sai số là $\frac{5}{12}$.
3. $C_0 = a - (1 + a) + 1 = 0$ với mọi $a$, và $C_1 = a + 2 - 2 = a$. Vậy $a = 0$.
:::

::: answer chk:lmm-consistency
1. AB3: $\rho'(1) = 3 - 2 = 1 = \sigma(1)$. BDF2: $\rho'(1) = 2 - \frac{4}{3} = \frac{2}{3} = \sigma(1)$. Milne-Simpson: $\rho'(1) = 2$ và $\sigma(1) = \frac{1}{3} (1 + 4 + 1) = 2$. Trong cả ba, $\rho(1) = 0$.
2. Có: $\rho(1) = 0$ và $\rho'(1) = 1 = \sigma(1)$. Nhưng $C_2 = \frac{3}{2} - 2 = -\frac{1}{2}$, nên bậc là 1.
3. $\rho'(1) = 2$ và $\sigma(1) = 1 + \beta_0$, nên $\beta_0 = 1$. Đây là công thức hình thang trên hai bước.
:::

::: answer chk:lmm-zero-stability
1. Các nghiệm của $\zeta^{2} - \zeta - 1$ là $\phi = \frac{1}{2} (1 + \sqrt{5})$ và $\psi = \frac{1}{2} (1 - \sqrt{5})$, và $x_n = (\phi^{n} - \psi^{n})/\sqrt{5}$, tức các số Fibonacci.
2. $\zeta^{3} - \zeta = \zeta (\zeta - 1)(\zeta + 1)$ có các nghiệm đơn $0, \pm 1$, nên có. $\zeta^{3} - \zeta^{2} - \zeta + 1 = (\zeta - 1)^{2} (\zeta + 1)$ có nghiệm kép 1 trên đường tròn, nên không.
3. $A = \begin{bmatrix} 0 & 1 \\ -\frac{1}{3} & \frac{4}{3} \end{bmatrix}$, với các trị riêng 1 và $\frac{1}{3}$, là các nghiệm của $\rho$.
:::

::: answer chk:lmm-equivalence
1. Sự hội tụ chỉ đòi hỏi những giá trị khởi đầu tiến đến các giá trị đúng khi $h \to 0$. Các giá trị $x_n$ không tiến về 0, còn các giá trị $\sqrt{h} \, x_n$ thì có. Sự tăng của $x_n$ theo $n = (T - t_0)/h$ vẫn nhanh hơn $1/\sqrt{h}$, nên sai số không tiến về 0.
2. Tính ổn định không cho chuẩn mà trong đó $\lVert A \rVert \le 1$, nên sự lan truyền của các sai số cũ luôn bị chặn. Tính nhất quán cho các sai số địa phương $\tau_{n + k} = o(h)$ theo @eq:lmm-tau-small, nên tổng của chúng trên mọi bước tiến về 0.
3. Sai số là $O(h^{3})$, nên nó giảm 8 lần, còn khoảng $10^{-6}$.
:::

::: answer chk:lmm-first-barrier
1. Phương pháp hiện có bậc không quá 3, và phương pháp ẩn có bậc không quá 4, vì 3 là số lẻ.
2. Phương pháp Adams-Moulton hai bước có $\rho(\zeta) = \zeta^{2} - \zeta$, nên $a = 0$. Khi đó $\beta = (-\frac{1}{12}, \frac{2}{3}, \frac{5}{12})$, các hệ số của AM3.
3. Không. Với $k = 3$, rào cản là $k + 1 = 4$.
:::

::: answer chk:lmm-practice
1. AB4 tính một lần mỗi bước: 4000 lần, cộng thêm vài lần cho các giá trị khởi đầu. Cặp PECE tính hai lần: 8000 lần.
2. Một phương pháp một bước chỉ dùng $y_n$, nên mọi $h$ đều dùng được cho bước tiếp theo. Một phương pháp đa bước dùng các giá trị trước đó trên một lưới với bước $h$, và một bước mới cần các giá trị trước đó mới.
3. Theo @thm:lmm-order-convergence, các sai số khởi đầu phải là $O(h^{6})$. Nếu không, chúng giới hạn sai số toàn cục, và phương pháp hoạt động như một phương pháp bậc thấp hơn.
:::

## Bài tập

::: solution exr:lmm-ab2
Với $t = t_n + sh$, cơ sở của các nút $s = 0, 1$ là $\ell_0(s) = 1 - s$ và $\ell_1(s) = s$. Trên bước từ $s = 1$ đến $s = 2$,
$$ \int_1^2 (1 - s) \, ds = -\tfrac{1}{2} , \qquad \int_1^2 s \, ds = \tfrac{3}{2} , $$
nên $y_{n + 2} = y_{n + 1} + h (\frac{3}{2} f_{n + 1} - \frac{1}{2} f_n)$. Theo @prop:lmm-adams-coefficients, $\gamma_2 = \frac{1}{2} \int_1^2 s (s - 1) \, ds = \frac{1}{2} \big( \frac{7}{3} - \frac{3}{2} \big) = \frac{5}{12}$.
:::

::: solution exr:lmm-am-polys
AM2 là phương pháp hình thang: $\rho(\zeta) = \zeta - 1$ và $\sigma(\zeta) = \frac{1}{2} (\zeta + 1)$, với $\rho'(1) = 1 = \sigma(1)$. AM3 có $\rho(\zeta) = \zeta^{2} - \zeta$ và $\sigma(\zeta) = \frac{1}{12} (5 \zeta^{2} + 8 \zeta - 1)$, với $\rho'(1) = 1$ và $\sigma(1) = \frac{12}{12} = 1$. Trong cả hai, $\rho(1) = 0$.
:::

::: solution exr:lmm-consistency-three
1. $\rho(\zeta) = \zeta^{2} - 1$ và $\sigma(\zeta) = 2 \zeta^{2}$: $\rho(1) = 0$ và $\rho'(1) = 2 = \sigma(1)$, nên nó nhất quán. Các nghiệm $\pm 1$ là nghiệm đơn, nên nó có tính ổn định không.
2. $\rho(\zeta) = \zeta^{3} - 1$ và $\sigma(\zeta) = 3 \zeta$: nhất quán, vì $\rho'(1) = 3 = \sigma(1)$. Các nghiệm là ba căn bậc ba của 1, đều là nghiệm đơn và nằm trên đường tròn, nên nó có tính ổn định không. Bậc của nó là 1, vì $C_2 = \frac{9}{2} - 3 \ne 0$.
3. $\rho(\zeta) = (\zeta - 1)^{2}$ và $\sigma(\zeta) = \zeta - 1$: $\rho(1) = 0$ và $\rho'(1) = 0 = \sigma(1)$, nên nó nhất quán. Nghiệm kép 1 vi phạm điều kiện nghiệm, nên nó không có tính ổn định không, và theo @thm:lmm-equivalence, nó không hội tụ.
:::

::: solution exr:lmm-bdf2-roots
$\rho(\zeta) = \zeta^{2} - \frac{4}{3} \zeta + \frac{1}{3} = (\zeta - 1)(\zeta - \frac{1}{3})$. Trên $y' = 0$, $y_n = c_1 + c_2 3^{-n}$, và $c_1 + c_2 = 1$, $c_1 + \frac{1}{3} c_2 = 1 + \varepsilon$ cho $c_2 = -\frac{3}{2} \varepsilon$ và $c_1 = 1 + \frac{3}{2} \varepsilon$. Vậy $y_n \to 1 + \frac{3}{2} \varepsilon$. Sai số khởi đầu luôn bị chặn, và nó tiến về 0 cùng với $\varepsilon$.
:::

::: solution exr:lmm-leapfrog-order
Ở đây $\alpha = (-1, 0, 1)$ và $\beta = (0, 2, 0)$. Khi đó $C_0 = 0$, $C_1 = 2 - 2 = 0$, $C_2 = \frac{4}{2} - 2 = 0$ và $C_3 = \frac{8}{6} - \frac{2}{2} = \frac{1}{3}$. Vậy bậc là 2, và với $\sigma(1) = 2$, hằng số sai số là $\frac{1}{6}$. Các nghiệm $\pm 1$ của $\rho(\zeta) = \zeta^{2} - 1$ là nghiệm đơn, nên phương pháp có tính ổn định không.
:::

::: solution exr:lmm-error-constants
AB2 có $C_3 = \frac{5}{12}$ (@chk:lmm-general) và $\sigma(1) = 1$. AM2 có $\alpha = (-1, 1)$ và $\beta = (\frac{1}{2}, \frac{1}{2})$, nên $C_3 = \frac{1}{6} - \frac{1}{2} \cdot \frac{1}{2} = -\frac{1}{12}$, và $\sigma(1) = 1$. Các sai số địa phương có các số hạng chính $\frac{5}{12} h^{3} y'''$ và $-\frac{1}{12} h^{3} y'''$. Trên cùng một bài toán, sai số toàn cục, đến bậc dẫn đầu, là một hàm tuyến tính của số hạng chính của sai số địa phương. Vậy hai sai số toàn cục khác nhau một thừa số $-5$, và trên thang lôgarit, các đường bậc 2 song song với nhau và cách nhau một thừa số 5.
:::

::: solution exr:lmm-double-root
$\rho(\zeta) = (\zeta - 1)^{2}$ có nghiệm kép 1, nên theo @thm:lmm-difference-equation, $x_n = a + bn$. Từ $x_0 = 1$ và $x_1 = 1.1$, $x_n = 1 + 0.1 n$. Với phương pháp trên $y' = 0$, lấy $y_0 = 0$ và $y_1 = h$. Các giá trị khởi đầu tiến đến giá trị đúng 0, nhưng $y_n = nh$, nên tại $t = T$, giá trị là $T - t_0$ với mọi $h$. Sai số không tiến về 0.
:::

::: solution exr:lmm-milne-stable
$\rho(\zeta) = \zeta^{2} - 1$ có các nghiệm đơn $\pm 1$, nên phương pháp có tính ổn định không. Với $\sigma(\zeta) = \frac{1}{3} (\zeta^{2} + 4 \zeta + 1)$, tìm các nghiệm của $\rho - h \lambda \sigma$ gần $\pm 1$. Đặt $\zeta = 1 + \delta$: đến cấp một, $2 \delta = h \lambda \sigma(1) = 2 h \lambda$, nên $\zeta_1 \approx 1 + h \lambda$. Đặt $\zeta = -1 + \delta$: $-2 \delta = h \lambda \sigma(-1) = -\frac{2}{3} h \lambda$, nên $\zeta_2 \approx -1 + \frac{1}{3} h \lambda$. Nghiệm thứ nhất đi theo $e^{h \lambda}$, và nghiệm thứ hai là nghiệm ký sinh của @sec:lmm-first-barrier.
:::

::: solution exr:lmm-pece2
P: $y^{P} = e^{-0.1} + 0.1 \, (-\frac{3}{2} e^{-0.1} + \frac{1}{2}) = 0.8191118$. E: $f^{P} = -0.8191118$. C: $y^{C} = e^{-0.1} + 0.05 \, (f^{P} - e^{-0.1}) = 0.8186400$. Giá trị đúng là $e^{-0.2} = 0.8187308$, nên sai số thật là $9.08 \cdot 10^{-5}$. Ước lượng Milne là $-\frac{1}{6} (y^{C} - y^{P}) = -\frac{1}{6} \cdot (-4.72 \cdot 10^{-4}) = 7.86 \cdot 10^{-5}$, bằng 0.87 lần sai số thật.
:::

::: solution exr:lmm-bdf3
Trên các nút $0, 1, 2, 3$, đạo hàm của các hàm cơ sở tại $s = 3$ là $\ell_0'(3) = -\frac{1}{3}$, $\ell_1'(3) = \frac{3}{2}$, $\ell_2'(3) = -3$ và $\ell_3'(3) = \frac{11}{6}$. Chia cho $\frac{11}{6}$:
$$ y_{n + 3} - \tfrac{18}{11} y_{n + 2} + \tfrac{9}{11} y_{n + 1} - \tfrac{2}{11} y_n = \tfrac{6}{11} h f_{n + 3} . $$
Với @eq:lmm-constants, $C_0 = C_1 = C_2 = C_3 = 0$, và $C_4 = \frac{1}{24} \cdot \frac{612}{11} - \frac{1}{6} \cdot 27 \cdot \frac{6}{11} = \frac{51}{22} - \frac{54}{22} = -\frac{3}{22}$. Với $\sigma(1) = \frac{6}{11}$, hằng số sai số là $-\frac{3}{22} \cdot \frac{11}{6} = -\frac{1}{4}$.
:::

::: solution exr:lmm-barrier-compute
1. `New("3/8", []string{"-1", "0", "0", "1"}, []string{"3/8", "9/8", "9/8", "3/8"})` cho bậc 4 với $C_5 = -\frac{3}{80}$, và hằng số sai số $-\frac{1}{80}$. Các nghiệm của $\zeta^{3} - 1$ là nghiệm đơn nằm trên đường tròn, nên phương pháp có tính ổn định không, và nó nằm trên rào cản $k + 1 = 4$.
2. Các điều kiện $C_0 = \dots = C_p = 0$ với $\alpha_k = 1$ là một hệ tuyến tính, vuông trong cả hai trường hợp. Giải nó bằng `big.Rat`. Phương pháp ẩn ba bước bậc 6 là
$$ \alpha = (-1, -\tfrac{27}{11}, \tfrac{27}{11}, 1) , \qquad \beta = \tfrac{1}{11} (3, 27, 27, 3) , $$
với $C_7 = -\frac{3}{1540}$; các nghiệm của $\rho$ là $1$, $-0.319$ và $-3.136$. Phương pháp hiện bốn bước bậc 7 là $\alpha = (-\frac{47}{3}, -64, 36, \frac{128}{3}, 1)$, $\beta = (4, 48, 72, 16, 0)$, với $C_8 = \frac{1}{70}$; các nghiệm của $\rho$ là $1$, $-0.224$, $-1.674$ và $-41.77$. `RootCondition` trả về false cho cả hai, như rào cản đòi hỏi.
3. `AdamsMoulton(5)` có 4 bước, bậc 5 và hằng số sai số $-\frac{3}{160}$; rào cản với $k = 4$ là 6. `BDF(4)` có bậc 4 và hằng số sai số $-\frac{1}{5}$, và các nghiệm của $\rho$ là $1$, $0.381$ và $0.269 \pm 0.492 i$, có độ lớn $0.561$. Cả hai đều có tính ổn định không và nằm dưới rào cản.
:::

::: hint exr:lmm-repeated-root
Nếu $\zeta$ là một nghiệm bội $m$ thì $\rho(\zeta) = \rho'(\zeta) = \dots = \rho^{(m - 1)}(\zeta) = 0$. Áp dụng toán tử $(\zeta \frac{d}{d\zeta})^{l}$ cho $\zeta^{n} \rho(\zeta) = \sum_j \alpha_j \zeta^{n + j}$. Với tính độc lập, hãy chứng minh rằng một tổ hợp $\sum_i q_i(n) \zeta_i^{n}$ với các đa thức $q_i$ chỉ triệt tiêu với mọi $n$ khi mọi $q_i = 0$.
:::

::: hint exr:lmm-explicit-two
Dùng họ phương pháp của @sec:lmm-first-barrier với $\rho(\zeta) = (\zeta - 1)(\zeta - a)$. Bậc 3 cần $\beta_2 = \frac{5 + a}{12} = 0$, nên $a = -5$, và khi đó $\beta_1 = 4$ và $\beta_0 = 2$. Với mỗi $a$, các điều kiện $C_1 = C_2 = 0$ với $\beta_2 = 0$ xác định $\beta_0$ và $\beta_1$, nên có một phương pháp hiện bậc ít nhất 2. Bậc của nó là 3 chỉ khi $a = -5$, và điều kiện nghiệm cần $-1 \le a < 1$.
:::

::: hint exr:lmm-wrong-equation
Viết $\sigma(\zeta) = K \tilde{\sigma}(\zeta)$ với $K = \sigma(1)/\rho'(1)$. Phương pháp $(\rho, \tilde{\sigma})$ là nhất quán và có tính ổn định không. Áp dụng cho $y' = K f$, nó cho cùng các giá trị như $(\rho, \sigma)$ áp dụng cho $y' = f$. Sau đó dùng @thm:lmm-equivalence. Với ví dụ, $K = \frac{1}{2}$.
:::

::: hint exr:lmm-leapfrog
Phương pháp trên $y' = -y$ là $y_{n + 2} + 2h y_{n + 1} - y_n = 0$, nên $y_n = c_1 \zeta_1^{n} + c_2 \zeta_2^{n}$ với $\zeta_{1, 2} = -h \pm \sqrt{1 + h^{2}}$. Khai triển: $\zeta_1 = 1 - h + \frac{1}{2} h^{2} + O(h^{3}) = e^{-h} + O(h^{3})$ và $\zeta_2 = -(1 + h + \frac{1}{2} h^{2}) + O(h^{3})$. Các giá trị khởi đầu làm cho $c_2$ nhỏ nhưng khác 0. Với $h = 0.01$ và $y_1 = e^{-h}$, giá trị tính được tại $t = 20$ vào khoảng 40, so với $e^{-20} \approx 2 \cdot 10^{-9}$.
:::

::: hint exr:lmm-dahlquist
Bài báo của Dahlquist dài. Hãy theo phiên bản trong [@hairer1993, Section III.3]. Trước hết chứng minh rằng các hệ số của $r$ có cùng một dấu. Sau đó tính chuỗi của $z / \log \frac{1 + z}{1 - z}$ từ $\log \frac{1 + z}{1 - z} = 2 (z + z^{3}/3 + z^{5}/5 + \dots)$, và chứng minh dấu của các hệ số của nó bằng một công thức tích phân cho chúng.
:::

::: hint exr:lmm-adams-history
Hãy tìm các bảng sai phân trong [@bashforth1883]: Adams viết các công thức của ông bằng các sai phân lùi $\nabla^{j} f_n$, chứ không bằng các giá trị $f_{n + j}$. Để so sánh, hãy khai triển $\nabla^{j} f_n$ theo các giá trị, và so sánh các trọng số với bảng trong @sec:lmm-adams.
:::
