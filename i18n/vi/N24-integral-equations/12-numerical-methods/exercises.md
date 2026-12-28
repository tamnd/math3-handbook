---
title: "Bài tập"
source: content/N24-integral-equations/12-numerical-methods/exercises.md
source_hash: "c3417d3f"
translator: agent
reviewed_by: ""
---

::: exercise exr:nyst-two-nodes {level=1}
Giải phương trình của @sec:nyst-opening bằng công thức hình thang với một bước. Các nút là 0 và 1, và cả hai trọng số đều là $\frac12$.

1. Viết hệ hai phương trình với các số đúng và giải hệ đó.
2. So sánh nghiệm với 1 và $e$, và tính $u_1(\frac12)$ từ @eq:nyst-interpolation.
:::

::: exercise exr:nyst-degenerate {level=1}
Cho $k(x, y) = \sum_{i=1}^m a_i(x) b_i(y)$ với các hàm liên tục $a_i$ và $b_i$. Với một công thức cầu phương có các nút $x_j$ và các trọng số $w_j$, đặt $Q_n f = \sum_j w_j f(x_j)$.

1. Chỉ ra rằng $K_n u = \sum_i Q_n(b_i u) \, a_i$. Chỉ ra rằng $I - K_n$ là một song ánh của $C[a, b]$ khi và chỉ khi ma trận $\big( \delta_{ij} - Q_n(b_i a_j) \big)$ cỡ $m \times m$ khả nghịch.
2. Giả sử $I - K$ là một song ánh và công thức tính đúng tích phân của mọi hàm $b_i a_j$ và $b_i g$. Chỉ ra rằng $u_n = u$.
3. Cho $k(x, y) = 1 + xy$ và $g = 1$ trên $[0, 1]$. Tìm $u$. Công thức Gauss nào cho nghiệm đúng?
:::

::: exercise exr:nyst-three-charges {level=1}
Các điện tích 2, $-1$ và 3 nằm tại các điểm $\frac12$, $\frac i2$ và $-\frac12$.

1. Tìm $Q$, $a_1$, $a_2$ và $a_3$ của @eq:nyst-multipole-coefficients.
2. Tính thế vị $\sum_j q_j \log |4 - z_j|$ một cách trực tiếp và bằng khai triển với $p = 3$. So sánh hiệu với cận của @thm:nyst-multipole.
:::

::: exercise exr:nyst-cosines {level=1}
Cho $T_N$ là công thức @eq:nyst-equal với $N$ bước bằng nhau.

1. Dùng một cấp số nhân, chỉ ra trực tiếp rằng $T_N$ tính đúng tích phân của $\cos kt$ và $\sin kt$ với $0 \le k < N$.
2. Công thức $T_N$ cho kết quả nào đối với $\cos Nt$ và đối với $\sin Nt$?
3. Chỉ ra rằng không có công thức nào với $N$ nút trong $[0, 2\pi)$ tính đúng tích phân của mọi đa thức lượng giác bậc $N$, dù các trọng số của nó là gì. Hãy tìm một đa thức bằng 0 tại mọi nút.
:::

::: exercise exr:nyst-positive {level=2}
Cho $k \ge 0$ liên tục trên $[a, b]^2$, và cho công thức cầu phương có các trọng số $w_j \ge 0$.

1. Chỉ ra rằng $\lVert K_n - K \rVert = \max_x \big( (K_n 1)(x) + (K1)(x) \big)$. Ở đây 1 là hàm hằng.
2. Tính số này với $k(x, y) = \frac12 e^{xy}$ trên $[0, 1]$ và công thức hình thang với 2 bước, rồi so sánh với bảng của @ex:nyst-bound.
3. Tìm giới hạn của $\lVert K_n - K \rVert$ đối với một dãy công thức cầu phương hội tụ có các trọng số dương.
:::

::: exercise exr:nyst-weights-four {level=2}
1. Tính bốn trọng số $R_j(0)$ của @eq:nyst-log-weights với $n = 2$.
2. Dùng chúng cho $f(s) = \cos s$ và so sánh với @eq:nyst-log-modes.
3. Dùng chúng cho $f(s) = \cos 2s$ và cho $f(s) = \cos 3s$. Kết quả nào là giá trị đúng?
:::

::: exercise exr:nyst-simpson {level=2}
Cho $T_n$ và $T_{2n}$ là các toán tử của phương pháp Nyström ứng với công thức hình thang với $n$ và $2n$ bước, và cho $S_{2n}$ là toán tử ứng với công thức Simpson với $2n$ bước. Cho $u_n$, $u_{2n}$ và $s_{2n}$ là ba nghiệm với cùng một vế phải.

1. Chỉ ra rằng $S_{2n} = \frac13 (4T_{2n} - T_n)$.
2. Một sinh viên nói: “Vậy $s_{2n} = \frac13 (4u_{2n} - u_n)$.” Kiểm tra điều này với $k(x, y) = xy$ và $g(x) = x$ trên $[0, 1]$ và $n = 1$.
3. Cả hai hàm đều có sai số cỡ $h^4$ nếu $k$ và $g$ trơn. Vì sao điều này không mâu thuẫn với phần 2?
:::

::: exercise exr:nyst-abs-sine {level=2}
Hàm $|\sin t|$ có chu kỳ $2\pi$ và có tích phân trên một chu kỳ bằng 4.

1. Chỉ ra rằng $T_N |\sin t| = \frac{4\pi}{N} \cot \frac{\pi}{N}$ với $N$ chẵn và $\frac{2\pi}{N} \cot \frac{\pi}{2N}$ với $N$ lẻ.
2. Tìm sai số với $N$ lớn, sai khác các số hạng cỡ $N^{-4}$, với $N$ chẵn và với $N$ lẻ. Vì sao một $N$ lẻ tốt ngang với $2N$?
3. Vì sao sai số chỉ giảm như $N^{-2}$? Mô tả một công thức có cùng số nút mà sai số giảm nhanh hơn mọi lũy thừa của $N$.
:::

::: exercise exr:nyst-shift {level=2}
Cho $Q, a_1, a_2, \dots$ là các hệ số của một đám điện tích đối với tâm $z_0$, và cho $b_1, b_2, \dots$ là các hệ số đối với tâm 0.

1. Tính $b_1$ và $b_2$ từ định nghĩa và so sánh với @eq:nyst-shift.
2. Chỉ ra rằng $a_1$ là như nhau đối với mọi tâm khi và chỉ khi $Q = 0$.
3. Cho $Q \ne 0$. Với tâm nào thì $a_1 = 0$? Tìm tâm đó cho các điện tích của @exr:nyst-three-charges, và tính thế vị tại $z = 4$ từ tâm này chỉ với số hạng $Q \log$.
:::

::: exercise exr:nyst-far-lists {level=2}
Xét tầng $l \ge 2$ của cây các hình vuông, với $2^l$ hình vuông trên mỗi cạnh. Cho $m = 2^{l-1}$ là số hình vuông cha trên mỗi cạnh.

1. Tìm số hình vuông trong danh sách xa của một hình vuông. Câu trả lời phụ thuộc vào vị trí của hình vuông cha và vào vị trí của hình vuông trong hình vuông cha. Khi nào số này bằng 27?
2. Chỉ ra rằng tất cả các danh sách xa của tầng $l$ có tổng cộng $12 (m - 1)(9m - 5)$ phần tử.
3. Cộng các số này với $l = 2, \dots, L$ và so sánh với bảng của @ex:nyst-fast.
:::

::: exercise exr:nyst-step-collocation {level=2}
Xét phương pháp của @ex:nyst-step cho $u(t) = 1 + \int_0^t u(s) \, ds$ trên $[0, 1]$. Đặt $h = \frac1m$, cho $c_i$ là giá trị của $u_m$ trên đoạn thứ $i$, và đặt $\rho = \frac{1 + h/2}{1 - h/2}$.

1. Chỉ ra rằng $\hat u_m(ih) = \rho^i$ và $c_i = \frac{\rho^{i-1}}{1 - h/2}$.
2. Chỉ ra rằng $0 \le \log \rho - h \le \frac{h^3}{9}$ với $h \le 1$. Suy ra rằng các sai số của $\hat u_m$ tại các đầu đoạn và các sai số của $u_m$ tại các trung điểm là $O(h^2)$.
3. Tìm số hạng chính của cả hai sai số tại $t = 1$ và ở gần $t = 1$, và so sánh với bảng của @ex:nyst-step.
:::

::: exercise exr:nyst-subtract {level=2}
Cho $u_N$ là tổng với $N$ bước bằng nhau cho thế vị lớp kép của $\varphi$ tại một điểm ở phía trong một đường cong kín. Cho $\hat u_N$ là tổng sau khi trừ đi hằng số $\varphi(\zeta_0)$ trong @eq:nyst-subtract. Cho $e_N$ là sai số của tổng thường đối với mật độ 1.

1. Chỉ ra rằng $\hat u_N = u_N - \varphi(\zeta_0) \, e_N$.
2. Cho $\Gamma$ là đường tròn đơn vị. Chỉ ra rằng $e_N = -\operatorname{Re} \frac{z^N}{1 - z^N}$.
3. Cho $\varphi(e^{it}) = \cos t$ trên đường tròn đơn vị, cho $\zeta_0 = 1$ và $z = x \in (0, 1)$. Tính các sai số của $u_N$ và $\hat u_N$. Phép trừ làm sai số giảm đi bao nhiêu lần? Số lần này phụ thuộc vào $N$ như thế nào?
:::

::: exercise exr:nyst-richardson {level=3}
Cho $k$ và $g$ như trong phần 2 của @thm:nyst-rates, và cho $u_n$ là nghiệm với công thức hình thang và $n$ bước.

1. Chỉ ra rằng $r_n = \frac13 (4u_{2n} - u_n)$ thỏa mãn $\lVert r_n - u \rVert \le Ch^4$ với $h = \frac{b - a}{n}$.
2. Chỉ ra rằng $\frac13 (u_{2n} - u_n)$ bằng $u - u_{2n}$, sai khác $O(h^4)$. Vậy một chương trình có thể ước lượng sai số của nó mà không cần biết nghiệm.
3. Cho $k$ và $g$ có các đạo hàm liên tục đến cấp 6. Chỉ ra rằng $u_n = u + h^2 v_1 + h^4 v_2 + O(h^6)$ với các hàm $v_1$ và $v_2$ không phụ thuộc vào $n$. Được dùng công thức Euler-Maclaurin dưới đây mà không cần chứng minh. Tổ hợp nào của $r_n$ và $r_{2n}$ có sai số $O(h^6)$?
4. Kiểm tra cả ba phần bằng một chương trình cho phương trình của @sec:nyst-opening.

Công thức này nói rằng với $f \in C^6[a, b]$, giá trị của công thức hình thang trừ đi tích phân bằng
$$ \frac{h^2}{12} \big( f'(b) - f'(a) \big) - \frac{h^4}{720} \big( f'''(b) - f'''(a) \big) + O(h^6) . $$
C1 chứng minh công thức này (@thm:qdr-euler-maclaurin).
:::

::: exercise exr:nyst-graded {level=3}
Cho $0 < \beta < 1$, và cho $u \in C[0, 1]$ có hai đạo hàm liên tục trên $(0, 1]$ với $|u(t) - u(0)| \le C t^\beta$ và $|u''(t)| \le C t^{\beta - 2}$. Lấy lưới $t_i = \big( \frac im \big)^r$ của @eq:nyst-graded với $r \ge 1$.

1. Chỉ ra rằng trên đoạn thứ nhất, $|\Pi_m u - u| \le 2C m^{-r\beta}$.
2. Chỉ ra rằng trên đoạn thứ $i \ge 2$,
$$ |\Pi_m u - u| \le C' m^{-2} \Big( \frac im \Big)^{r\beta - 2} , \qquad C' = \frac C8 \, r^2 \, 2^{r(2 - \beta)} . $$
3. Suy ra rằng $\lVert \Pi_m u - u \rVert = O(m^{-2})$ với $r \ge \frac2\beta$ và $O(m^{-r\beta})$ với $r < \frac2\beta$.
4. Chỉ ra rằng $u(t) = e^t \operatorname{erfc} \sqrt t$ thỏa mãn các giả thiết với $\beta = \frac12$. Từ đó suy ra điều gì cho @ex:nyst-graded?
:::

::: exercise exr:nyst-bounded-inverses {level=3}
Cho $K_n$ là các toán tử compact chung trên một không gian Banach với $K_n u \to Ku$ với mỗi $u$.

1. Giả sử có một số $C$ sao cho với vô hạn $n$, toán tử $I - K_n$ là một song ánh với $\lVert (I - K_n)^{-1} \rVert \le C$. Chỉ ra rằng $I - K$ là một song ánh.
2. Cho 1 là một trị riêng của $K$. Ta viết $\lVert (I - K_n)^{-1} \rVert = \infty$ nếu $I - K_n$ không phải là song ánh. Chỉ ra rằng các chuẩn này tiến ra vô cùng.
3. Cho $k(x, y) = \frac{\pi^2}{4} \min(x, y)$ trên $[0, 1]$. Chỉ ra rằng $\sin \frac{\pi x}{2}$ là một hàm riêng của $K$ với trị riêng 1. Với công thức hình thang có $n$ bước độ dài $h = \frac1n$, chỉ ra rằng các giá trị của hàm này tại các nút là một vectơ riêng của ma trận $A$ với trị riêng $\mu_n = \big( \frac{y}{\sin y} \big)^2$, $y = \frac{\pi h}{4}$. Các chuẩn phải tăng nhanh ít nhất đến đâu?
:::

::: exercise exr:nyst-eigenvalue {level=3}
Cho $K_n$ là các toán tử compact chung trên một không gian Banach phức $X$ với $K_n v \to Kv$ với mỗi $v$. Cho $\mu \ne 0$ là một trị riêng của $K$ với $\ker(\mu - K) = \operatorname{span}\{u\}$ và $u \notin (\mu - K)X$. Cho $\ell$ là một phiếm hàm tuyến tính bị chặn với $\ell(u) = 1$. Trên $X \times \mathbb{C}$, đặt
$$ \mathcal{A}(v, s) = \big( \mu v - Kv + su , \; \ell(v) \big) , \qquad \mathcal{A}_n(z)(v, s) = \big( zv - K_n v + su , \; \ell(v) \big) . $$

1. Chỉ ra rằng $\mathcal{A}$ là một song ánh.
2. Chỉ ra rằng tồn tại $r > 0$, $n_0$ và $C$ sao cho $\mathcal{A}_n(z)$ là một song ánh và ánh xạ ngược của nó có chuẩn không vượt quá $C$, với mọi $n \ge n_0$ và mọi $z$ với $|z - \mu| \le r$.
3. Cho $\mathcal{A}_n(z)(v_n, s_n) = (0, 1)$. Chỉ ra rằng $z$ là một trị riêng của $K_n$ khi và chỉ khi $s_n(z) = 0$. Chỉ ra rằng $|s_n(z) - (\mu - z)| \le C \, \lVert K_n u - Ku \rVert$.
4. Suy ra rằng với $n$ đủ lớn, toán tử $K_n$ có đúng một trị riêng $\mu_n$ với $|\mu_n - \mu| < r$, và $|\mu_n - \mu| \le C \lVert K_n u - Ku \rVert$.
5. So sánh với nhân $\min(x, y)$ trên $[0, 1]$, trị riêng $\frac{4}{\pi^2}$ của nó và công thức hình thang.
:::

::: exercise exr:nyst-two-discs {level=4}
Hai hình tròn bán kính 1 có các tâm $c_1 = (-1 - \frac\delta2, 0)$ và $c_2 = (1 + \frac\delta2, 0)$. Khe giữa hai hình có độ rộng $\delta$, với $0 < \delta \le 1$. Cho $\Gamma_1$ và $\Gamma_2$ là các đường tròn của chúng, $\Gamma = \Gamma_1 \cup \Gamma_2$, và cho $\Omega'$ là tập hợp các điểm ở ngoài cả hai hình tròn đóng. Ta tìm hàm điều hòa bị chặn $u$ trong $\Omega'$ với $u = f$ trên $\Gamma$, dưới dạng
$$ u = D\varphi + \int_\Gamma \varphi \, ds + \Big( \int_{\Gamma_1} \varphi \, ds - \int_{\Gamma_2} \varphi \, ds \Big) \log \frac{|x - c_1|}{|x - c_2|} . $$

1. Viết phương trình cho $\varphi$ trên $\Gamma$, và chỉ ra rằng phương trình này có đúng một nghiệm $\varphi \in C(\Gamma)$ với mỗi $f \in C(\Gamma)$.
2. Dùng góc trên mỗi đường tròn làm tham số. Tìm các nhân, và tìm một dải cho góc mà trong đó các nhân này chỉnh hình. Độ rộng của dải phụ thuộc vào $\delta$ như thế nào?
3. Giả sử trên cả hai đường tròn, $f$ thác triển được thành một hàm chỉnh hình trong dải này, với cận $F$. Cho $\Lambda \ge 1$ là một cận của chuẩn toán tử ngược của phương trình. Bao nhiêu nút trên mỗi đường tròn là đủ để $\varphi$ có sai số không vượt quá $\varepsilon F$?
4. Viết một chương trình và kiểm tra câu trả lời với một vài giá trị của $\delta$. Sai số của $u$ tại điểm $(0, 2)$, một điểm không ở gần khe, lớn đến đâu? Bạn sẽ thay đổi gì trong phương pháp với $\delta = 10^{-6}$?

Các phần 3 và 4 có nhiều hơn một câu trả lời tốt.
:::

::: exercise exr:nyst-fast-ellipse {level=3 compute=true}
Ta cần tính các tổng $\sum_j \frac{m_j}{z_i - z_j}$ bằng phương pháp đa cực nhanh.

1. Trong tình huống của phần 2 của @lem:nyst-translations, chỉ ra rằng với $|z| \le R$, đạo hàm của $\sum_j q_j \log(z - z_j) - \sum_{l \le p} b_l z^l$ có giá trị tuyệt đối không vượt quá $\frac{2A c^{-p}}{(c - 1)R}$. Suy ra rằng các sai số của phương pháp đối với các tổng này không vượt quá $\frac{2A c^{-p}}{(c - 1)R}$, trong đó $R$ là bán kính của các hình vuông nhỏ nhất và $A = \sum_j |m_j|$.
2. Giải bài toán Dirichlet của @sec:layr-opening trên elip với $N = 10000$ nút. Dùng GMRES và tính mỗi tích với ma trận bằng phương pháp nhanh. Tìm các sai số tại $(.5, .3)$ và $(1.9, 0)$, số bước, và thời gian với một vài giá trị của $L$.
3. Chương trình đạt được sai số nào với $p = 20$ và với $p = 30$? So sánh với cận của phần 1.
:::

::: exercise exr:nyst-lean-unit {level=2 lean=true}
Cho $R$ là một vành định chuẩn đầy đủ, và cho $a, b \in R$ thỏa mãn $\lVert ab - 1 \rVert < 1$ và $\lVert ba - 1 \rVert < 1$. Chứng minh trong Lean rằng $a$ khả nghịch. Dùng `isUnit_one_sub_of_norm_lt_one`. Sau đó lấy $a = I - K_n$ và $b = I + LK_n$ như trong chứng minh của @thm:nyst-anselone, và chỉ ra rằng $\lVert ab - I \rVert$ và $\lVert ba - I \rVert$ tiến đến 0. Chứng minh đó được lợi gì khi dùng định lý luân phiên Fredholm thay cho tích $ab$?
:::

## Cùng trao đổi

1. Các toán tử của Nyström không hội tụ theo chuẩn, vậy mà các nghiệm vẫn hội tụ. Tính chất nào của các toán tử thay cho sự hội tụ theo chuẩn? Bạn có tìm được cùng ý tưởng này ở một chỗ khác của giải tích, nơi sự hội tụ tại mỗi điểm trở thành hội tụ đều trên một tập compact không?
2. Bạn nhận được từ một đồng nghiệp một chương trình cho bài toán Dirichlet, và bạn không biết nghiệm đúng của bài toán của mình. Những phép thử nào với các nghiệm đã biết, và những phép so sánh nào giữa hai lần chạy, sẽ làm bạn tin rằng các kết quả có mười chữ số đúng?
3. Phương pháp đa cực nhanh cần một công thức cho nhân, còn phép khử chỉ cần các giá trị của nhân. Một ma trận có được từ các phép đo thì không có công thức. Bạn sẽ tìm kiếm điều gì trong ma trận trước khi kết luận rằng không thể nhân ma trận này một cách nhanh chóng?
