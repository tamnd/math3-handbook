---
title: "Lời giải"
source: content/C13-monte-carlo-methods/03-variance-reduction/solutions.md
source_hash: "50ea0d17"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vred-opening

1. Ước lượng thô với $n$ giá trị có phương sai $0.242036/n$. Để có $0.000985$, ta cần $n = 0.242036/0.000985 = 245.7$, tức là khoảng 246 giá trị của $f$.
2. Với mọi $X, Y$ trong $L^2$, $\operatorname{Var}\frac{1}{2}(X + Y) = \frac{1}{4}(\operatorname{Var} X + 2\operatorname{Cov}(X, Y) + \operatorname{Var} Y)$. Ở đây $\operatorname{Var} e^{1 - U} = \operatorname{Var} e^U = \sigma^2$, vì $1 - U$ có cùng phân phối với $U$.
3. $\sigma^2 - 2c + \frac{1}{12} = 0.242036 - 0.281718 + 0.083333 = 0.043651$.
:::

::: answer chk:vred-antithetic

1. Có. $\mathbb{E}[U^2(1 - U)^2] = \frac{1}{30}$ và $\mathbb{E} U^2 = \frac{1}{3}$, nên hiệp phương sai là $\frac{1}{30} - \frac{1}{9} = -\frac{7}{90} = -0.0778$.
2. Mọi kỳ vọng đều tồn tại. Định lý Tonelli áp dụng được cho $f + M \ge 0$, nên $F$, $G$ và $H$ là các hàm Borel, và định lý Fubini áp dụng được cho $fg$, $f$ và $g$.
3. Phương sai của $m$ cặp là $0.1443/(2m)$, còn phương sai của 1000 giá trị thô là $0.4828/1000$. Vậy $m = 0.1443 \cdot 1000/(2 \cdot 0.4828) = 149.4$, khoảng 150 cặp.
:::

::: answer chk:vred-control

1. $\rho^2 = 12c^2/\sigma^2 = 0.98372$, nên biến điều khiển loại bỏ 98.4% phương sai.
2. Với một $\beta$ cố định, nó là ước lượng thô của $f - \beta(h - \mu_h)$, hàm có kỳ vọng $\theta$. Hệ số $\hat{\beta}$ phụ thuộc vào cùng mẫu với $\bar{h}$, nên $\mathbb{E}[\hat{\beta}(\bar{h} - \mu_h)]$ không nhất thiết bằng 0.
3. Khi đó $S_{fh} = S_{hh}$, nên $\hat{\beta} = 1$ khi $S_{hh} > 0$, và giá trị ước lượng là $\bar{f} - (\bar{f} - \mu_h) = \mu_h = \theta$, không có sai số. Nhưng để dùng biến điều khiển này, ta cần biết $\mu_h = \theta$, nên ta đã biết đáp số từ trước.
:::

::: answer chk:vred-stratified

1. $n_k$ tỉ lệ với $p_k \sigma_k$, nên $n_1 = 25$ và $n_2 = 75$. Phương sai là $(\frac{1}{2} + \frac{3}{2})^2/100 = 0.04$. Phân bổ tỉ lệ cho $(\frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 9)/100 = 0.05$.
2. Với $n_k = 0$, kỳ vọng $\mu_k$ không được ước lượng, và ước lượng bỏ sót $p_k \mu_k$, nên nó bị chệch.
3. Không, khi mọi $p_k n$ là số nguyên, theo @prop:vred-proportional. Sau khi làm tròn, phân bổ chỉ gần tỉ lệ, và nó có thể thua một chút.
:::

::: answer chk:vred-cube

1. Với $d = 3$ và $L = 1$, cận là $\frac{\sqrt{3}}{\sqrt{12}} n^{-5/6} = \frac{1}{2} k^{-5/2}$. Nó bằng $1.01 \cdot 10^{-4}$ tại $k = 30$ và $9.34 \cdot 10^{-5}$ tại $k = 31$. Vậy $k = 31$ và $n = 29\,791$.
2. $\mathbb{E}(Y - c)^2 = \operatorname{Var} Y + (\mathbb{E} Y - c)^2 \ge \operatorname{Var} Y$.
3. Có. Chứng minh tính không chệch chỉ dùng việc $f$ khả tích.
:::

::: answer chk:vred-latin

1. Đúng một điểm. Khoảng $[0.2, 0.4)$ là khoảng $[1/5, 2/5)$ của lưới, và mỗi khoảng chứa một điểm.
2. Theo @prop:vred-latin-additive với $L_1 = 1$ và $L_2 = 2$, phương sai không quá $5/(12 \cdot 1000) = 4.17 \cdot 10^{-4}$. Với các $f_j$ tuyến tính, cận này là một đẳng thức.
3. $\tau_1(1) + \tau_1(2) = 1$, nên $X_{11} + X_{21} = (1 + V_{11} + V_{21})/2$. Chúng không độc lập: xác suất để cả hai tọa độ thứ nhất nằm trong $[0, \frac{1}{2})$ là 0, không phải $\frac{1}{4}$.
:::

::: answer chk:vred-conditional

1. Hàm chỉ thị là một hàm của $X + Y'$, nên kỳ vọng có điều kiện của nó theo $X + Y'$ chính là hàm chỉ thị đó, và không phần phương sai nào bị loại bỏ.
2. $f(U) - g(U) = 2U - 1$ có phương sai $\frac{1}{3}$. Với các số độc lập, phương sai là $\frac{1}{12} + \frac{1}{12} = \frac{1}{6}$. Hàm $g$ không tăng, nên $f$ và $g$ thay đổi theo hai hướng ngược nhau.
3. Không, với cùng số mẫu, theo @prop:vred-conditional. Với cùng chi phí thì có thể tệ hơn, nếu việc tính $\psi$ tốn hơn nhiều so với một giá trị của $Y$.
:::

::: answer chk:vred-compare

1. Một điểm trong mỗi hình lập phương cần $n = k^{20}$, và $k = 2$ đã cho khoảng $10^6$, nên phương pháp này bị loại. Lấy mẫu siêu lập phương Latin dùng được với mọi $n$. Cặp đối nghịch có ích nếu $f$ đơn điệu, một biến điều khiển có ích nếu ta biết một hàm có kỳ vọng đã biết, và việc lấy điều kiện có ích nếu một phần của mô hình có thể được tích phân chính xác.
2. Ở ba chỗ: $\lvert e_i b_i \rvert \le E_\infty B$ chặn $\mathbb{E}(\frac{1}{n}\sum_i e_i b_i)^2$; $\operatorname{Var} b_1^2 \le B^4$ được dùng trong bất đẳng thức Chebyshev; và $\lvert \beta^* b_i \rvert \le MB/\sqrt{v}$ được dùng trong $E_\infty$.
3. Không. Khoản chi trả và giá cổ phiếu không bị chặn. Nhưng chúng có mômen bậc hai hữu hạn và $\operatorname{Var} h > 0$, nên @thm:vred-control-estimated cho phân phối giới hạn $N(0, 31.479)$ của $\sqrt{n}(\hat{\theta}_{\hat{\beta}} - \theta)$.
:::

::: answer chk:vred-next

1. Phân tầng rút các điểm từ các phân phối $\pi_k$ của các tầng, và các trọng số $p_k = \pi(A_k)$ hiệu chỉnh điều này. Chương 4 dùng một phân phối $q$ bất kỳ và trọng số $\pi/q$.
2. Nếu ta biết miền nhỏ $R$ và tính được $\pi(R)$, hãy lấy $R$ làm một tầng và cho nó nhiều điểm. Nếu biến cố nằm trong $R$, thì $\sigma_k = 0$ bên ngoài $R$, và phân bổ Neyman đặt tất cả các điểm vào $R$. Nếu ta không biết $R$, ta không thể chọn các tầng như vậy.
:::

## Bài tập

::: solution exr:vred-exp-antithetic
$\mathbb{E} f(U)^2 = \int_0^1 (1 + x)^{-2} dx = \frac{1}{2}$, nên $\operatorname{Var} f(U) = \frac{1}{2} - (\ln 2)^2 = 0.019547$. Tiếp theo, $\frac{1}{(1 + x)(2 - x)} = \frac{1}{3}\big(\frac{1}{1 + x} + \frac{1}{2 - x}\big)$, nên $\mathbb{E}[f(U)f(1 - U)] = \frac{2}{3}\ln 2$. Hiệp phương sai là $\frac{2}{3}\ln 2 - (\ln 2)^2 = -0.018355$, và cặp đối nghịch có phương sai $(0.019547 - 0.018355)/2 = 0.000596$. Hệ số lợi cho mỗi giá trị của $f$ là $0.019547/(2 \cdot 0.000596) = 16.4$.
:::

::: solution exr:vred-exp-beta
$\mathbb{E}[U e^U] = 1$, nên $c = \operatorname{Cov}(e^U, U) = 1 - \frac{1}{2}(e - 1) = \frac{3 - e}{2}$, và $\beta^* = c/\operatorname{Var} U = 12c = 6(3 - e) = 1.690309$. Với $\beta = 1.5$, phương sai là $\sigma^2 - 3c + \frac{2.25}{12} = 0.006958$, so với $0.003940$ tại $\beta^*$.
:::

::: solution exr:vred-two-strata
Trong mỗi tầng, $f$ có phân phối đều trên một khoảng có độ dài $1/K$, nên $\sigma_k^2 = 1/(12K^2)$. Theo @prop:vred-proportional, phương sai là $\frac{1}{n}\sum_k \frac{1}{K} \cdot \frac{1}{12K^2} = \frac{1}{12K^2 n}$. Phương sai thô là $\frac{1}{12n}$, nên hệ số lợi là $K^2$.
:::

::: solution exr:vred-latin-hand
Các điểm là $(\frac{5}{8}, \frac{3}{8})$, $(\frac{1}{8}, \frac{7}{8})$, $(\frac{7}{8}, \frac{1}{8})$ và $(\frac{3}{8}, \frac{5}{8})$. Các tọa độ thứ nhất là $\frac{1}{8}, \frac{3}{8}, \frac{5}{8}, \frac{7}{8}$ theo một thứ tự nào đó, và các tọa độ thứ hai cũng vậy, nên mỗi cột và mỗi hàng chứa một điểm. Giá trị ước lượng là $\frac{1}{4} \cdot \frac{15 + 7 + 7 + 15}{64} = \frac{11}{64} = 0.171875$. Các điểm nằm gần đường chéo đi xuống, nơi $x_1 x_2$ nhỏ. Hàm này không cộng tính, nên cách ghép các tọa độ có ảnh hưởng.
:::

::: solution exr:vred-antithetic-worse
$f(1 - x) = f(x)$, nên trung bình của cặp là $f(U)$, với phương sai $\sigma^2 = \frac{1}{80} - \frac{1}{144} = \frac{1}{180}$. Hai giá trị độc lập cho $\frac{1}{360}$. Với phần thứ hai, lấy $g(x) = (x - \frac{1}{2})^3 - (x - \frac{1}{2})/8$. Khi đó $g(1 - x) = -g(x)$, nên trung bình của cặp là 0, đúng bằng giá trị chính xác. Và $g'(x) = 3(x - \frac{1}{2})^2 - \frac{1}{8} < 0$ tại $x = \frac{1}{2}$ và $> 0$ tại $x = 0$, nên $g$ không đơn điệu.
:::

::: solution exr:vred-multiple-r2
Với $a \ne 0$, $\operatorname{Var}(a^{\top} h) = a^{\top}\Sigma_h a > 0$ và $\operatorname{Cov}(f, a^{\top} h) = a^{\top} c$. Vậy bình phương hệ số tương quan là $(a^{\top} c)^2/(\sigma^2 a^{\top}\Sigma_h a)$. Với tích trong $\langle x, y \rangle = x^{\top}\Sigma_h y$, bất đẳng thức Cauchy-Schwarz cho

$$ (a^{\top} c)^2 = \langle a, \Sigma_h^{-1} c \rangle^2 \le (a^{\top}\Sigma_h a)(c^{\top}\Sigma_h^{-1} c) , $$

và dấu bằng xảy ra khi $a$ là một bội của $\Sigma_h^{-1} c = \beta^*$. Vậy giá trị lớn nhất là $c^{\top}\Sigma_h^{-1} c/\sigma^2 = R^2$.
:::

::: solution exr:vred-pilot
Đặt $S = \sum_j p_j s_j$. Khi biết kết quả lần chạy thử, lần chạy chính là một ước lượng phân tầng, và @eq:vred-stratified-variance cho $\sum_k p_k^2\sigma_k^2 S/(n p_k s_k) = \frac{S}{n}\sum_k p_k\sigma_k^2/s_k$. Với $s_k = \sigma_k(1 + e_k)$ và $\lvert e_k \rvert \le \varepsilon$, ta có $S \le (1 + \varepsilon)\sum_k p_k\sigma_k$ và $\sum_k p_k\sigma_k^2/s_k \le \sum_k p_k\sigma_k/(1 - \varepsilon)$. Vậy phương sai không quá $\frac{1 + \varepsilon}{1 - \varepsilon} \cdot \frac{1}{n}(\sum_k p_k\sigma_k)^2$. Nếu $m$ điểm của lần chạy thử không được dùng trong giá trị ước lượng, thì lần chạy thử là đáng giá khi $\frac{1 + \varepsilon}{1 - \varepsilon}(\sum_k p_k\sigma_k)^2/n < \sum_k p_k\sigma_k^2/(n + m)$.
:::

::: solution exr:vred-post-stratification
Gọi $L_i$ là tầng chứa $X_i$. Với các tập Borel $B_i$ và các tầng $l_i$,

$$ \mathbb{P}(X_i \in B_i, L_i = l_i \text{ với mọi } i) = \prod_i \pi(B_i \cap A_{l_i}) = \prod_i p_{l_i} \pi_{l_i}(B_i) . $$

Vậy khi biết các nhãn, các $X_i$ độc lập với $X_i \sim \pi_{L_i}$, và các điểm trong $A_k$ là $N_k$ mẫu độc lập của $\pi_k$. Khi biết các nhãn, $\tilde{\theta}$ là ước lượng phân tầng với phân bổ $N_k$. Nó không chệch, và @eq:vred-stratified-variance cho phương sai. Vậy khi biết $E$, phương sai là $\sum_k p_k^2 \sigma_k^2 \, \mathbb{E}[1/N_k \mid E]$. Hàm $x \mapsto 1/x$ lồi trên $(0, \infty)$, nên $\mathbb{E}[1/N_k \mid E] \ge 1/\mathbb{E}[N_k \mid E]$. Ngoài ra $\mathbb{E}[N_k \mid E] = \mathbb{E}[N_k 1_E]/\mathbb{P}(E) \le n p_k/\mathbb{P}(E)$. Vậy $\mathbb{E}[1/N_k \mid E] \ge \mathbb{P}(E)/(n p_k)$, và $\mathbb{P}(E) \to 1$. Do đó với $n$ lớn, mỗi tầng đóng góp ít nhất khoảng $p_k\sigma_k^2/n$, như với phân bổ tỉ lệ: phép hậu phân tầng không thể làm tốt hơn nhiều.
:::

::: solution exr:vred-max-normals
Với một số thực $z$, $\mathbb{E}\max(z, Z_2) = z\Phi(z) + \int_z^\infty t\varphi(t) \, dt = z\Phi(z) + \varphi(z)$, vì $\varphi'(t) = -t\varphi(t)$. Như trong ví dụ với hai biến mũ, định lý Fubini cho phân phối tích biến điều này thành $\mathbb{E}[\max(Z_1, Z_2) \mid Z_1] = Z_1\Phi(Z_1) + \varphi(Z_1)$.

Tiếp theo, $\max^2 + \min^2 = Z_1^2 + Z_2^2$, và $-\min(Z_1, Z_2) = \max(-Z_1, -Z_2)$ có cùng phân phối với $\max(Z_1, Z_2)$. Vậy $\mathbb{E}\max^2 = 1$. Ngoài ra $\max = \frac{1}{2}(Z_1 + Z_2 + \lvert Z_1 - Z_2 \rvert)$, và $Z_1 - Z_2$ có cùng phân phối với $\sqrt{2} Z_1$, với $\mathbb{E}\lvert Z_1 \rvert = 2\varphi(0)$. Vậy $\mathbb{E}\max = \sqrt{2}\varphi(0) = 0.564190$ và $\operatorname{Var}\max = 1 - 2\varphi(0)^2 = 0.681690$. Công thức Simpson với $2 \cdot 10^5$ khoảng trên $[-12, 12]$ cho $\operatorname{Var}(Z_1\Phi(Z_1) + \varphi(Z_1)) = 0.290688$, nên hệ số lợi là $2.345$.
:::

::: solution exr:vred-crn-calls
$\max(s - 100, 0) - \max(s - 105, 0)$ bằng 0 khi $s \le 100$, bằng $s - 100$ khi $100 < s \le 105$, và bằng 5 khi $s > 105$. Vậy $0 \le f - g \le c = 5e^{-rT} = 4.756$. Một biến $W$ nhận giá trị trong $[0, c]$ có $\operatorname{Var} W \le \mathbb{E}(W - \frac{c}{2})^2 \le \frac{c^2}{4} = 5.655$, phù hợp với $5.286$. Các cặp độc lập có phương sai $390.705$ cho mỗi cặp, nên chúng cần $100 \cdot 390.705/5.286 = 7391$ cặp.
:::

::: solution exr:vred-cube-sharp
$f(U_c) = U_{c,1}$ có phân phối đều trên một khoảng có độ dài $1/k$, nên $\operatorname{Var} f(U_c) = 1/(12k^2)$. Khi đó $\operatorname{Var}\hat{\theta}_{\mathrm{cube}} = n \cdot \frac{1}{12k^2}/n^2 = n^{-1-2/d}/12$, và sai số là $n^{-1/2-1/d}/\sqrt{12}$. Ở đây $L = 1$, và cận là $\sqrt{d}\,n^{-1/2-1/d}/\sqrt{12}$. Hai giá trị bằng nhau khi $d = 1$ và nói chung khác nhau một thừa số $\sqrt{d}$, nên $n^{-1/2-1/d}$ là bậc thật của ước lượng này.
:::

::: solution exr:vred-compute-table
Các giá trị chính xác là $0.4828$ cho lấy mẫu thô và $0.1443$ cho cặp đối nghịch, còn bảng cho $0.0713 \pm 0.0015$ với siêu lập phương Latin. Với 4000 giá trị ước lượng, các sai số chuẩn gần với các sai số chuẩn trong bảng, nên một lần chạy với các hạt giống mới sẽ cho kết quả cách bảng không quá ba sai số chuẩn. `ReplicateSE` xem phương sai mẫu $m_2$ như trung bình của $R$ số hạng $(Y_r - \bar{Y})^2$. Phương sai của các số hạng này gần $m_4 - m_2^2$, với $m_4$ là mômen trung tâm mẫu bậc bốn, nên sai số chuẩn của $m_2$ là $\sqrt{(m_4 - m_2^2)/R}$, như với mọi trung bình của $R$ số hạng.
:::

::: solution exr:vred-dependent-harris
Cho $V$ đều trên $[0, 1]$, $U = (V, 1 - V)$, $f(x) = x_1$ và $g(x) = x_2$. Khi đó $\operatorname{Cov}(f(U), g(U)) = -\operatorname{Var} V = -\frac{1}{12}$. Bước không còn đúng là phép quy nạp: phân phối của $U$ không phải là tích $\mu' \otimes \nu$. Vậy định lý Fubini không tách được $\mathbb{E}[f(U)g(U)]$ thành các tích phân bên trong $F$, $G$ và $H$. Nếu $U_2 = \phi(U_1)$ với $\phi$ không giảm và Borel, thì $u \mapsto f(u, \phi(u))$ và $u \mapsto g(u, \phi(u))$ bị chặn, Borel và không giảm, và trường hợp $d = 1$ áp dụng được cho chúng.
:::

::: solution exr:vred-latin-product
Cặp $(\tau_1(1), \tau_1(2))$ đều trên $n(n - 1)$ cặp có thứ tự $(a, b)$ với $a \ne b$, và nó độc lập với các $V$. Vậy $\mathbb{E}[X_{11}X_{21}] = n^{-2}\,\mathbb{E}[(a + \frac{1}{2})(b + \frac{1}{2})]$. Với $\sum_a (a + \frac{1}{2}) = \frac{n^2}{2}$ và $\sum_a (a + \frac{1}{2})^2 = \frac{n^3}{3} - \frac{n}{12}$,

$$ \mathbb{E}[X_{11}X_{21}] = \frac{n^4/4 - n^3/3 + n/12}{n^3(n - 1)} = \frac{3n^2 - n - 1}{12n^2} = c_n . $$

Các tọa độ độc lập, nên $\mathbb{E}[f(X_1)f(X_2)] = c_n^2$ và $\operatorname{Cov}(f(X_1), f(X_2)) = c_n^2 - \frac{1}{16}$. Các điểm có cùng phân phối và mọi cặp điểm có cùng phân phối đồng thời, nên $\operatorname{Var}\hat{\theta}_{\mathrm{LHS}} = \frac{1}{n}\operatorname{Var} f(U) + \frac{n - 1}{n}\operatorname{Cov}(f(X_1), f(X_2))$, với $\operatorname{Var} f(U) = \frac{1}{9} - \frac{1}{16} = \frac{7}{144}$. Tại $n = 2$, công thức cho $1.063368 \cdot 10^{-2}$, và $10^6$ giá trị ước lượng siêu lập phương Latin với hạt giống $(12, 2)$ có phương sai mẫu $(1.06222 \pm 0.0014) \cdot 10^{-2}$.

Với giới hạn, $c_n^2 - \frac{1}{16} = (c_n - \frac{1}{4})(c_n + \frac{1}{4})$ và $c_n - \frac{1}{4} = -\frac{n + 1}{12n^2}$, nên $(n - 1)(c_n^2 - \frac{1}{16}) \to -\frac{1}{12} \cdot \frac{1}{2} = -\frac{6}{144}$. Vậy $n\operatorname{Var}\hat{\theta}_{\mathrm{LHS}} \to \frac{1}{144}$. Mặt khác, $g_j(t) = \frac{t}{2} - \frac{1}{4}$ có phương sai $\frac{1}{48}$, và @eq:vred-anova cho $\operatorname{Var} r(U) = \frac{7}{144} - \frac{2}{48} = \frac{1}{144}$.
:::

::: solution exr:vred-latin-owen-bound
Đây là chứng minh riêng của chúng tôi; chúng tôi không mở chứng minh trong [@owen1997]. Thay $f$ bằng $f - \theta$, khi đó $\theta = 0$ và $\sigma^2 = \lVert f \rVert^2$ trong $L^2[0, 1]^d$.

1. Với mỗi $j$, $(\tau_j(1), \tau_j(2))$ đều trên $n(n - 1)$ cặp ô khác nhau, và khi biết cặp $(a, b)$, điểm $(X_{1j}, X_{2j})$ đều trên một hình vuông có diện tích $n^{-2}$. Vậy $(X_{1j}, X_{2j})$ có mật độ $n^2/(n(n - 1)) = a$ bên ngoài các ô trên đường chéo và bằng 0 trên các ô đó. Các $j$ khác nhau dùng các $\tau_j$ và $V_{ij}$ độc lập, nên mật độ là tích.
2. $P_j$ là kỳ vọng có điều kiện theo các tọa độ khác, còn $A_j$ là kỳ vọng có điều kiện theo các tọa độ khác và ô chứa $x_j$. Cả hai đều là phép chiếu trực giao, và σ-đại số thứ nhất nằm trong σ-đại số thứ hai, nên $A_j P_j = P_j A_j = P_j$. Khi đó $Q_j^2 = A_j - 2P_j + P_j = Q_j$, $Q_j$ tự liên hợp, và $P_j Q_j = P_j - P_j = 0$. Các toán tử với $j$ khác nhau tác động lên các tọa độ khác nhau, và chúng giao hoán theo định lý Fubini.
3. Theo bước 1 và định lý Fubini, $\mathbb{E}[f(X_1)f(X_2)] = \langle f, K_1 \cdots K_d f \rangle$ với $K_j g(x) = \int_0^1 g(x_1, \dots, t, \dots, x_d)\, a(1 - S(x_j, t)) \, dt$. Tích phân theo mọi $t$ là $P_j g$ và tích phân trên ô chứa $x_j$ là $A_j g/n$, nên $K_j = a(P_j - A_j/n) = P_j - Q_j/(n - 1)$. Các tích phân này tồn tại, vì mật độ không quá $a^d$ và $f \in L^1$.
4. Các $\Pi_B$ là tích của các phép chiếu trực giao giao hoán với nhau, nên chúng là các phép chiếu trực giao. Với $B \ne B'$, có một $j$ chỉ nằm trong một trong hai tập, và $\Pi_B \Pi_{B'}$ chứa $P_j Q_j = 0$. Vậy $\sum_B \lVert \Pi_B f \rVert^2 = \lVert \prod_j (P_j + Q_j) f \rVert^2 = \lVert \prod_j A_j f \rVert^2 \le \sigma^2$. Ngoài ra $\Pi_\emptyset f = \int f = 0$. Vậy

$$ \operatorname{Cov}(f(X_1), f(X_2)) = \sum_{B \ne \emptyset} \Big( \frac{-1}{n - 1} \Big)^{\lvert B \rvert} \lVert \Pi_B f \rVert^2 \le \sum_{\lvert B \rvert \ge 2 \text{ chẵn}} \frac{\lVert \Pi_B f \rVert^2}{(n - 1)^{\lvert B \rvert}} \le \frac{\sigma^2}{(n - 1)^2} . $$

Cuối cùng, như trong lời giải trước, $\operatorname{Var}\hat{\theta}_{\mathrm{LHS}} = \frac{\sigma^2}{n} + \frac{n - 1}{n}\operatorname{Cov}(f(X_1), f(X_2)) \le \frac{\sigma^2}{n}\big(1 + \frac{1}{n - 1}\big) = \frac{\sigma^2}{n - 1}$.
:::

::: solution exr:vred-lean-total-variance
Áp dụng `variance_add` cho $Y - G$ và $G$, rút gọn $Y - G + G = Y$, rồi dùng giả thiết. Mã đã được biên dịch bằng Lean 4 và Mathlib.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {Y G : Ω → ℝ} (hY : MemLp Y 2 μ) (hG : MemLp G 2 μ) (horth : cov[Y - G, G; μ] = 0) :
    Var[Y; μ] = Var[Y - G; μ] + Var[G; μ] := by
  have h := variance_add (hY.sub hG) hG
  rw [sub_add_cancel] at h
  rw [h, horth]
  ring
```
:::
