---
title: "Lời giải"
source: content/C1-numerical-analysis/08-iterative-methods/solutions.md
source_hash: "f1219e10"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itm-model
1. $n = 100^{2} = 10^{4}$ ẩn. Mỗi cặp trong $2 \cdot 100 \cdot 99 = 19{,}800$ cặp điểm lân cận cho hai phần tử $-1/h^{2}$, nên có $10^{4} + 39{,}600 = 49{,}600$ phần tử khác không, ít hơn $5n$ một chút.
2. Với $h = \frac{1}{2}$, $A_1 = (8)$ và $A_2 = (16)$, các ma trận cấp 1. Các trị riêng của chúng là 8 và 16, khớp với $\frac{4}{h^{2}} \sin^{2} \frac{\pi}{4} = 8$ và gấp đôi số này.
3. Khoảng $10^{2} = 100$ lần, vì $\kappa_2 \approx 4/(\pi^{2} h^{2})$.
:::

::: answer chk:itm-splitting
1. $M = \tau^{-1} I$, $N = \tau^{-1} I - A$ và $G = I - \tau A$.
2. Khoảng $6 \ln 10 / (-\ln 0.9) \approx 13.8 / 0.105 \approx 131$ bước.
3. $G = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ có $\rho(G) = 0$ và $G^{2} = 0$. Vậy $e_2 = G^{2} e_0 = 0$: phép lặp kết thúc sau hai bước với mọi điểm xuất phát.
:::

::: answer chk:itm-jacobi-gs
1. Jacobi: $x_1 = (\frac{3}{2}, \frac{3}{2})$. Gauss-Seidel: $(x_1)_1 = \frac{3}{2}$ rồi $(x_1)_2 = (3 - \frac{3}{2})/2 = \frac{3}{4}$. Nghiệm là $(1, 1)$.
2. Mỗi phép cập nhật Jacobi chỉ đọc vectơ cũ, nên mọi phép cập nhật độc lập với nhau. Trong Gauss-Seidel, phép cập nhật một điểm cần giá trị mới của điểm lân cận bên trái nó, giá trị này lại cần giá trị mới của điểm lân cận bên trái của chính nó, và cứ thế: các phép cập nhật tạo thành một chuỗi.
3. Với $1 - \cos^{2} \pi h \approx \pi^{2} h^{2}$, tám chữ số cần khoảng $18.4 / (\pi^{2} h^{2}) = 18.4 \cdot 101^{2} / \pi^{2} \approx 19{,}000$ bước.
:::

::: answer chk:itm-sor
1. $\det G_\omega = (1 - 1.5)^{4} = 0.0625$. Tích của bốn trị riêng có độ lớn $0.5^{4}$, nên ít nhất một trị riêng có độ lớn ít nhất $0.5$, và $\rho(G_\omega) \ge 0.5$.
2. $\sin(\pi/100) \approx 0.0314$, nên $\omega_{\mathrm{opt}} \approx 1.939$ và $\rho \approx 0.939$. Tám chữ số cần khoảng $18.4 / 0.063 \approx 293$ bước.
3. Khi đó $h \approx 10^{-4}$ và $n = 10^{8}$. SOR cần khoảng $18.4 / (2\pi \cdot 10^{-4}) \approx 29{,}000$ bước, mỗi bước $8n$ flop, tổng cộng khoảng $2 \cdot 10^{13}$ flop. Con số này lớn hơn rất nhiều so với một phương pháp có số bước không tăng theo $m$, chẳng hạn phương pháp đa lưới.
:::

::: answer chk:itm-descent
1. $f(x) = x_1^{2} + 2 x_2^{2} - 2 x_1 - 4 x_2$, $x^{*} = (1, 1)$ và $f(x^{*}) = -3$.
2. $r_{k + 1}^{\mathsf T} r_k = r_k^{\mathsf T} r_k - \alpha_k r_k^{\mathsf T} A r_k = 0$ theo cách chọn $\alpha_k$.
3. Hệ số mỗi bước khoảng $1 - 2/\kappa = 1 - 2 \cdot 10^{-4}$, nên cần khoảng $6 \ln 10 / (2 \cdot 10^{-4}) \approx 69{,}000$ bước.
:::

::: answer chk:itm-cg
1. Có ba trị riêng phân biệt, 1, 2 và 5, nên nhiều nhất ba bước.
2. $\frac{10}{2} \ln(2 \cdot 10^{6}) \approx 5 \cdot 14.5 \approx 73$ bước.
3. Cận cần khoảng $\frac{1}{2} 10^{6} \ln(2/\varepsilon)$ bước, nhưng @cor:itm-cg-distinct cho đáp án sau ba bước. Cận chỉ thấy hai đầu của phổ.
:::

::: answer chk:itm-preconditioning
1. Khi đó $M^{-1} A = I$ có một trị riêng, nên một bước là đủ. Nhưng bước đó tính $z_0 = A^{-1} b$, tức là chính bài toán ban đầu.
2. $D^{-1} A = I$, nên $\hat{\kappa} = 1$ và một bước là đủ.
3. Khoảng 51 vectơ độ dài $10^{6}$, nên $51 \cdot 8 \cdot 10^{6}$ byte, khoảng 400 megabyte, so với 8 megabyte cho một vectơ.
:::

## Bài tập

::: solution exr:itm-jacobi-gs-steps
1. $4 - 2 = 2$, $-1 + 8 - 3 = 4$ và $-2 + 12 = 10$.
2. Jacobi: $x_1 = (0.5, 1, 2.5)$ và $x_2 = (0.75, 1.75, 2.75)$, với sai số $0.25$. Gauss-Seidel: $x_1 = (0.5, 1.125, 2.78125)$ và $x_2 = (0.78125, 1.890625, 2.97265625)$, với sai số $0.21875$, ở thành phần thứ nhất.
3. $G_J = \frac{1}{4} \operatorname{tridiag}(1, 0, 1)$ có các trị riêng $\frac{1}{2} \cos \frac{k\pi}{4}$, nên $\rho(G_J) = \sqrt{2}/4 \approx 0.354$. Ma trận là ba đường chéo, nên nó được sắp thứ tự nhất quán, và $\rho(G_{GS}) = \rho(G_J)^{2} = \frac{1}{8}$.
:::

::: solution exr:itm-laplacian-n3
1. $A_1 = 16 \operatorname{tridiag}(-1, 2, -1)$. Các trị riêng của nó là $64 \sin^{2}(\pi/8) \approx 9.37$, $64 \sin^{2}(\pi/4) = 32$ và $64 \sin^{2}(3\pi/8) \approx 54.6$.
2. Với $v = (\frac{\sqrt{2}}{2}, 1, \frac{\sqrt{2}}{2})$: hàng thứ nhất cho $32 \cdot \frac{\sqrt{2}}{2} - 16 = 16\sqrt{2} - 16 \approx 6.63$, và hàng thứ hai cho $-16\sqrt{2} + 32 \approx 9.37$. Cả hai bằng $9.37$ nhân với thành phần tương ứng của $v$, và hàng thứ ba lặp lại hàng thứ nhất.
3. $\kappa_2 = 54.6 / 9.37 \approx 5.83$, bằng $\cot^{2}(\pi/8) = (1 + \sqrt{2})^{2} \approx 5.828$. Ước lượng $4/(\pi^{2} h^{2}) = 64/\pi^{2} \approx 6.5$ lớn hơn 11 phần trăm với $h$ thô này.
:::

::: solution exr:itm-cg-step
1. $r_0 = p_0 = (1, 1)$ và $\alpha_0 = 2/7$, nên $x_1 = (\frac{2}{7}, \frac{2}{7})$ và $r_1 = (1, 1) - \frac{2}{7}(4, 3) = (-\frac{1}{7}, \frac{1}{7})$. Khi đó $\beta_0 = \frac{2/49}{2} = \frac{1}{49}$ và $p_1 = (-\frac{6}{49}, \frac{8}{49})$. Bây giờ $A p_1 = (-\frac{10}{49}, \frac{10}{49})$, $p_1^{\mathsf T} A p_1 = \frac{140}{2401}$, và $\alpha_1 = \frac{2/49}{140/2401} = \frac{7}{10}$. Vậy $x_2 = (\frac{2}{7} - \frac{6}{70}, \frac{2}{7} + \frac{8}{70}) = (\frac{1}{5}, \frac{2}{5})$.
2. $3 \cdot \frac{1}{5} + \frac{2}{5} = 1$ và $\frac{1}{5} + 2 \cdot \frac{2}{5} = 1$. Ma trận có hai trị riêng phân biệt, nên hai bước là đủ.
3. $r_1^{\mathsf T} r_0 = -\frac{1}{7} + \frac{1}{7} = 0$ và $p_1^{\mathsf T} A p_0 = -\frac{24}{49} + \frac{24}{49} = 0$.
:::

::: hint exr:itm-jacobi-spd-diverges
$A = (1 - a) I + a J$, trong đó $J$ là ma trận gồm toàn số một, có các trị riêng 3, 0 và 0.
:::

::: solution exr:itm-jacobi-spd-diverges
1. Các trị riêng là $1 + 2a$, với vectơ riêng $(1, 1, 1)$, và $1 - a$ hai lần. Tất cả đều dương đúng khi $-\frac{1}{2} < a < 1$.
2. $G_J = I - A$ có các trị riêng $-2a$, $a$ và $a$, nên $\rho(G_J) = 2\lvert a \rvert$. Với $\frac{1}{2} \le a < 1$, $\rho(G_J) \ge 1$, và theo @thm:itm-splitting-converges, có một điểm xuất phát cho sai số không tiến đến 0. Với $e_0 = (1, 1, 1)$, sai số là $(-2a)^{k} e_0$.
3. Phép lặp Gauss-Seidel hội tụ với mọi $a$ trong $(-\frac{1}{2}, 1)$.
:::

::: solution exr:itm-gs-1d
1. $(D - L)^{-1} = \begin{pmatrix} \frac{1}{2} & 0 & 0 \\ \frac{1}{4} & \frac{1}{2} & 0 \\ \frac{1}{8} & \frac{1}{4} & \frac{1}{2} \end{pmatrix}$ và $G_{GS} = \begin{pmatrix} 0 & \frac{1}{2} & 0 \\ 0 & \frac{1}{4} & \frac{1}{2} \\ 0 & \frac{1}{8} & \frac{1}{4} \end{pmatrix}$.
2. Khai triển theo cột thứ nhất, các trị riêng là 0 và các trị riêng của $\begin{pmatrix} \frac{1}{4} & \frac{1}{2} \\ \frac{1}{8} & \frac{1}{4} \end{pmatrix}$, ma trận có vết $\frac{1}{2}$ và định thức 0. Vậy chúng là 0, 0 và $\frac{1}{2}$. Các trị riêng của $G_J$ là $\frac{\sqrt{2}}{2}$, 0 và $-\frac{\sqrt{2}}{2}$, và $(\pm\frac{\sqrt{2}}{2})^{2} = \frac{1}{2}$.
3. Hệ thức chỉ nói về các $\lambda$ khác không, và $\mu = 0$ sẽ cho $\lambda = 0$. Trị riêng 0 của $G_{GS}$ có bội đại số 2, theo phần 2. Một số 0 đến từ cột thứ nhất, cột này bằng không vì giá trị cũ của $x_1$ không bao giờ được dùng, và số 0 kia đến từ khối $2 \times 2$ có định thức bằng 0. Hạng của $G_{GS}$ là 2, nên không gian riêng của 0 chỉ có chiều 1.
:::

::: solution exr:itm-sor-two
1. $(D - 2L)^{-1} = \begin{pmatrix} \frac{1}{2} & 0 \\ \frac{1}{2} & \frac{1}{2} \end{pmatrix}$, và tích với $\begin{pmatrix} -2 & 2 \\ 0 & -2 \end{pmatrix}$ là $\begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}$.
2. Đa thức đặc trưng là $\lambda^{2} + \lambda + 1$, với các nghiệm $e^{\pm 2\pi\mathrm{i}/3}$. Chúng phân biệt và thỏa mãn $\lambda^{3} = 1$, nên $G_2$ chéo hóa được với $G_2^{3} = I$.
3. Sai số lặp lại với chu kỳ 3: $e_3 = e_0$. SOR không hội tụ cũng không phân kỳ. Ở đây $\rho(G_2) = 1 = \lvert \omega - 1 \rvert$, nên cận của Kahan xảy ra dấu bằng.
:::

::: solution exr:itm-descent-identity
1. Nếu $e_1 = e_0 - \alpha_0 A e_0 = 0$ thì $A e_0 = \alpha_0^{-1} e_0$. Ngược lại, nếu $A e_0 = \lambda e_0$ thì $r_0 = \lambda e_0$ và $\alpha_0 = \frac{\lambda^{2} e_0^{\mathsf T} e_0}{\lambda^{3} e_0^{\mathsf T} e_0} = \frac{1}{\lambda}$, nên $e_1 = e_0 - e_0 = 0$.
2. Với $A = cI$, mọi vectơ là vectơ riêng. Nếu $A$ không phải là một bội của $I$, nó có hai vectơ riêng $q_1, q_2$ ứng với hai trị riêng khác nhau, và $e_0 = q_1 + q_2$ không phải là một vectơ riêng.
3. Lấy $x_0 = (1, 1)$. Nếu $e_k = (u, v)$ với $u, v \ne 0$ thì $\alpha_k = \frac{u^{2} + 16 v^{2}}{u^{2} + 64 v^{2}}$ nằm ngặt giữa $\frac{1}{4}$ và 1, nên $e_{k + 1} = ((1 - \alpha_k) u, (1 - 4\alpha_k) v)$ lại có hai thành phần khác không. Theo quy nạp, $e_k \ne 0$ với mọi $k$.
:::

::: solution exr:itm-jacobi-digits
1. Jacobi: $13.8 / (1 - \cos(\pi/100)) \approx 28{,}000$ bước. Gauss-Seidel: khoảng $14{,}000$. SOR tối ưu: khoảng $220$.
2. $\kappa \approx 4{,}052$, nên $\frac{1}{2} \sqrt{4{,}052} \ln(2 \cdot 10^{6}) \approx 462$ bước. Số bước quan sát được nhỏ hơn khoảng ba lần.
3. Với $n = 9{,}801$: Jacobi khoảng $1.6 \cdot 10^{9}$ flop, Gauss-Seidel $8 \cdot 10^{8}$, SOR $1.7 \cdot 10^{7}$, và phương pháp gradient liên hợp $7 \cdot 10^{7}$ theo cận, hoặc khoảng $2.5 \cdot 10^{7}$ với số bước quan sát được. SOR rẻ hơn Gauss-Seidel khoảng 50 lần, và phương pháp gradient liên hợp rẻ hơn khoảng 30 lần với số bước quan sát được.
:::

::: solution exr:itm-cg-monotone
1. $x_{k + 1}$ cực tiểu hóa sai số theo chuẩn A trên $\mathcal{K}_{k + 1}$, không gian chứa $x_k$. Vậy $\lVert e_{k + 1} \rVert_A \le \lVert e_k \rVert_A$.
2. $r_0 = p_0 = (1, 0.1)$, $r_0^{\mathsf T} r_0 = 1.01$ và $p_0^{\mathsf T} A p_0 = 2$, nên $\alpha_0 = 0.505$ và $r_1 = (0.495, -4.95)$. Khi đó $\lVert r_1 \rVert_2 / \lVert r_0 \rVert_2 \approx 4.975 / 1.005 \approx 4.95$. Với $e_0 = x^{*} = (1, 0.001)$ và $e_1 = (0.495, -0.0495)$, $\lVert e_0 \rVert_A^{2} = 1.0001$ và $\lVert e_1 \rVert_A^{2} = 0.49$, nên sai số theo chuẩn A giảm với hệ số $0.70$.
3. Phần dư có thể tăng trong khi sai số giảm. Một phép thử dựa trên phần dư có thể làm phương pháp chạy lâu hơn mức cần thiết, và một phần dư tăng trong vài bước không phải là dấu hiệu thất bại.
:::

::: hint exr:itm-gs-dominant
Cho $\ell_i = \sum_{j < i} \lvert a_{ij} \rvert / \lvert a_{ii} \rvert$ và $u_i = \sum_{j > i} \lvert a_{ij} \rvert / \lvert a_{ii} \rvert$. Khi đó $\ell_i + u_i \le \gamma$.
:::

::: solution exr:itm-gs-dominant
1. $(D - L) y = U x$ cho $y_i = -\frac{1}{a_{ii}} \bigl( \sum_{j < i} a_{ij} y_j + \sum_{j > i} a_{ij} x_j \bigr)$.
2. Giả sử $\lvert y_j \rvert \le \gamma$ với $j < i$. Khi đó $\lvert y_i \rvert \le \ell_i \gamma + u_i \le \ell_i + u_i \le \gamma$, vì $\gamma < 1$. Trường hợp $i = 1$ có $\ell_1 = 0$ và đã được bao gồm.
3. Vậy $\lVert G_{GS} x \rVert_\infty \le \gamma$ với mọi $x$ có $\lVert x \rVert_\infty = 1$, tức là $\lVert G_{GS} \rVert_\infty \le \gamma < 1$, và phép lặp Gauss-Seidel hội tụ theo lập luận của @thm:itm-jacobi-dominant.
:::

::: hint exr:itm-sor-2x2
$\det\bigl( \lambda (I - \omega L) - (1 - \omega) I - \omega U \bigr) = 0$ với $L = \begin{pmatrix} 0 & 0 \\ a & 0 \end{pmatrix}$ và $U = \begin{pmatrix} 0 & a \\ 0 & 0 \end{pmatrix}$.
:::

::: solution exr:itm-sor-2x2
1. Định thức là $\det \begin{pmatrix} \lambda + \omega - 1 & -\omega a \\ -\lambda\omega a & \lambda + \omega - 1 \end{pmatrix} = (\lambda + \omega - 1)^{2} - \lambda\omega^{2} a^{2}$.
2. Đây là hệ thức Young với $\mu = a$, trị riêng không âm duy nhất của $G_J$. Như trong @prop:itm-optimal-omega, $\omega_{\mathrm{opt}} = 2/(1 + \sqrt{1 - a^{2}})$ và $\rho = \omega_{\mathrm{opt}} - 1 = (1 - \sqrt{1 - a^{2}})/(1 + \sqrt{1 - a^{2}})$.
3. Với $a = 0.99$: $\rho(G_J) = 0.99$, $\rho(G_{GS}) = 0.9801$, $\omega_{\mathrm{opt}} \approx 1.753$ và $\rho \approx 0.753$. Tám chữ số cần khoảng 1,833, 916 và 65 bước.
:::

::: hint exr:itm-cg-cluster
Dùng đa thức trong bài, và chặn mỗi thừa số trong hai thừa số của nó trên $[a, b]$ và tại các giá trị ngoại lai.
:::

::: solution exr:itm-cg-cluster
1. Đa thức $p$ trong bài thuộc $\mathcal{P}_k$ và triệt tiêu tại mọi $\mu_j$. Trên $[a, b]$, tích có độ lớn không quá 1, và theo chứng minh của @thm:itm-cg-chebyshev với $b/a$ thay cho $\kappa$, thừa số Chebyshev có độ lớn không quá $2 q^{k - r}$, $q = (\sqrt{b/a} - 1)/(\sqrt{b/a} + 1)$. Sau đó dùng @eq:itm-cg-minmax.
2. $b/a = 1.2$ và $r = 10$ cho $q \approx 0.0455$. Cận đạt $10^{-8}$ khi $k - 10 \ge \ln(2 \cdot 10^{8}) / \ln(1/q) \approx 6.2$, tức là tại $k = 17$. Sai số được tính trong @fig:itm-clusters đạt $10^{-8}$ ở khoảng cùng bước đó.
3. Với $\mu < a$, thừa số $\lvert 1 - t/\mu \rvert$ lớn đến $b/\mu - 1$ trên $[a, b]$, một số rất lớn khi $\mu$ gần 0. Các giá trị ngoại lai nhỏ tốn kém hơn nhiều so với các giá trị ngoại lai lớn.
:::

::: hint exr:itm-laplacian-kronecker
Theo thứ tự từng hàng, $I \otimes A_1$ tác động bên trong mỗi hàng lưới, và $A_1 \otimes I$ nối các vị trí bằng nhau trên các hàng kề nhau.
:::

::: solution exr:itm-laplacian-kronecker
1. $I \otimes A_1$ là ma trận chéo khối với các khối $A_1$: nó cho các sai phân dọc mỗi hàng lưới. $A_1 \otimes I$ có các khối $(A_1)_{ii'} I$: nó cho $h^{-2}(2u_{ij} - u_{i - 1, j} - u_{i + 1, j})$. Tổng là @eq:itm-five-point.
2. Khối $i$ của $(B \otimes C)(v \otimes w)$ là $\sum_j b_{ij} C (v_j w) = (Bv)_i \, Cw$. Vậy $A_2 (v_l \otimes v_k) = v_l \otimes \lambda_k v_k + \lambda_l v_l \otimes v_k = (\lambda_k + \lambda_l)(v_l \otimes v_k)$, và $v_l \otimes v_k$ có phần tử $\sin(il\pi h) \sin(jk\pi h)$ tại điểm $(i, j)$.
3. $A_3 = I \otimes I \otimes A_1 + I \otimes A_1 \otimes I + A_1 \otimes I \otimes I$, cấp $m^{3}$. Các trị riêng của nó là $\lambda_k + \lambda_l + \lambda_p$, và $\kappa_2 = 3\lambda_m / 3\lambda_1 = \cot^{2}(\pi h/2)$, giống như trong một và hai chiều.
:::

::: solution exr:itm-counts
1. Một lần chạy cho các số bước sau với $m = 16, 32, 64$, với dự đoán trong ngoặc. Jacobi: 1,064, 4,020 và 15,599 (1,073, 4,059 và 15,765). Gauss-Seidel: 533, 2,011 và 7,801 (536, 2,029 và 7,882). SOR: 64, 124 và 248 (50, 97 và 190). Phương pháp gradient liên hợp: 28, 59 và 119 (cận 103, 200 và 395). SOR chậm hơn dự đoán vì khối Jordan của nó (@pit:itm-sor-count), và phương pháp gradient liên hợp tốt hơn cận ba hoặc bốn lần.
2. Với $m = 32$: 219 bước với $\omega_{\mathrm{opt}} - 0.05$ và 160 bước với $\omega_{\mathrm{opt}} + 0.05$, so với 124. Với $m = 64$: 545 và 500 so với 248. Một giá trị quá nhỏ tốn kém hơn, vì đường cong của @fig:itm-sor-omega dốc hơn ở bên trái.
3. Giữa $m = 32$ và $m = 64$: Jacobi và Gauss-Seidel có $\alpha \approx 1.96$, SOR có $\alpha \approx 1.0$, và phương pháp gradient liên hợp có $\alpha \approx 1.01$.
:::
