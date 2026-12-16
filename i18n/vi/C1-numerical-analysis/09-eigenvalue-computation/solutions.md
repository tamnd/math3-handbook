---
title: "Lời giải"
source: content/C1-numerical-analysis/09-eigenvalue-computation/solutions.md
source_hash: "32ab4beb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:evc-conditioning
1. Với $\lambda = 1$: $x = (1, 0)^{\mathsf T}$ và $y = (1, -100)^{\mathsf T}$, nên $\kappa = \sqrt{10001} \approx 100$. Với $\lambda = 1.1$: $x = (100, 1)^{\mathsf T}$ và $y = (0, 1)^{\mathsf T}$, với cùng $\kappa \approx 100$.
2. Vì $A^{\mathsf T} = A$, một vectơ riêng phải $x$ cũng là một vectơ riêng trái, nên $y = x$ và $\kappa = \lVert x \rVert^{2} / \lvert x^{\mathsf T} x \rvert = 1$.
3. Theo @prop:evc-jordan-perturbation, nhiều nhất $(4 \cdot 10^{-12})^{1/4} \approx 1.4 \cdot 10^{-3}$.
:::

::: answer chk:evc-power
1. Tỉ số là $3.9/4 = 0.975$, nên một chữ số cần $\ln 10 / (-\ln 0.975) \approx 91$ bước.
2. $\tan \theta_{10} \le 2^{-10} \approx 10^{-3}$, nên góc nhỏ hơn $10^{-3}$ radian.
3. Các giá trị riêng của nó là $\pm i$, có cùng độ lớn, nên không có giá trị riêng trội. Mỗi bước quay vectơ một góc $90°$, và hướng không bao giờ ổn định.
:::

::: answer chk:evc-inverse
1. Vectơ riêng của 2, giá trị riêng gần nhất. Giá trị gần thứ nhì là 1, nên tốc độ là $0.2/1.2 = \frac{1}{6}$.
2. Sai số lớn của phép giải nằm theo vectơ riêng cần tìm, nên nó thay đổi độ dài của vectơ chứ không thay đổi hướng. Tính ổn định ngược làm cho bước tính được là một bước chính xác với một ma trận gần đó.
3. $M \tan^{2} \theta_0 = 10^{-3} < 1$, nên $\tan \theta_1 \le 10 \cdot 10^{-6} = 10^{-5}$ và $\tan \theta_2 \le 10 \cdot 10^{-15} = 10^{-14}$.
:::

::: answer chk:evc-qr
1. Từ $A_{k - 1} = Q_k R_k$ ta có $R_k = Q_k^{\mathsf T} A_{k - 1}$, nên $A_k = R_k Q_k = Q_k^{\mathsf T} A_{k - 1} Q_k$.
2. Các tỉ số $4/8$, $2/4$ và $1/2$ đều bằng $\frac{1}{2}$, nên mỗi phần tử dưới đường chéo giảm một nửa sau mỗi bước.
3. Ở đây $\delta = 0$, nên $s = 2 - 1 = 1$. Khối có các giá trị riêng 1 và 3, cả hai cách $d = 2$ một khoảng bằng 1, và quy ước $\operatorname{sign}(0) = 1$ chọn 1.
:::

::: answer chk:evc-sturm
1. $d_1 = 1$, $d_2 = -2 - 1 = -3$ và $d_3 = 1 + \frac{1}{3} = \frac{4}{3}$. Có một phần tử trụ âm, nên có một giá trị riêng âm.
2. Ta cần $8 \cdot 2^{-m} \le 10^{-10}$, tức là $2^{m} \ge 8 \cdot 10^{10}$, nên cần $m = 37$ bước.
3. $6 - 2 \cdot 2 = 2$.
:::

::: answer chk:evc-uses
1. $C = \begin{pmatrix} 0 & -2 \\ 1 & 3 \end{pmatrix}$, và $(1, 2) C = (2, 4) = 2 \, (1, 2)$, ứng với nghiệm 2.
2. Một $E$ tổng quát phá hủy dạng đồng hành. Đa thức đặc trưng của $C + E$ có các hệ số thay đổi một lượng bằng $\lVert E \rVert$ nhân với các thừa số có thể lớn, nên một $E$ nhỏ không lập tức là một thay đổi tương đối nhỏ trong mỗi hệ số.
3. Các giá trị riêng là $\pm 1/\sqrt{3}$, với các vectơ riêng đơn vị $(1, \pm 1)^{\mathsf T}/\sqrt{2}$. Cả hai trọng số bằng $2 \cdot \frac{1}{2} = 1$.
:::

## Bài tập

::: solution exr:evc-power-steps
1. $x_1 = (1, \frac{1}{2})$, $x_2 = (1, \frac{4}{5})$ và $x_3 = (1, \frac{13}{14})$. Với $x = (1, t)$, thương là $R = 2 + 2t/(1 + t^{2})$, cho $2.8$, $2.9756$ và $2.99726$.
2. $\tan \angle(x, v_1) = (1 - t)/(1 + t)$, bằng $1$, $\frac{1}{3}$, $\frac{1}{9}$ và $\frac{1}{27}$. Mỗi tỉ số đúng bằng $\lambda_2 / \lambda_1 = \frac{1}{3}$: với một ma trận $2 \times 2$, cận xảy ra dấu bằng.
3. Các sai số là $3 - R = (1 - t)^{2}/(1 + t^{2})$: $0.2$, $0.0244$ và $0.00274$, giảm theo hệ số $\frac{1}{9}$. Chúng bằng $2 \sin^{2} \theta_k$, nên @eq:evc-rayleigh-error xảy ra dấu bằng.
:::

::: solution exr:evc-rayleigh-vector
1. $Ax = (3, 4, 3)^{\mathsf T}$, nên $R(x) = 10/3 \approx 3.3333$, với sai số $2 + \sqrt{2} - \frac{10}{3} = \sqrt{2} - \frac{4}{3} \approx 0.0809$.
2. $\cos^{2} \angle(x, v) = (2 + \sqrt{2})^{2}/12$, nên $\sin^{2} = (6 - 4\sqrt{2})/12 \approx 0.0286$. Cận là $2\sqrt{2} \cdot 0.0286 = \sqrt{2} - \frac{4}{3}$, cùng một số.
3. $x$ trực giao với vectơ riêng $(1, 0, -1)^{\mathsf T}$ của 2. Vậy $x$ nằm trong bao tuyến tính của các vectơ riêng của $\lambda_{\max}$ và $\lambda_{\min}$, và $R(x) = \lambda_{\max} \cos^{2} \theta + \lambda_{\min} \sin^{2} \theta$, có sai số đúng bằng $(\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta$.
:::

::: solution exr:evc-sturm-3x3
1. Tại $x = 0$: $d = (2, \frac{3}{2}, \frac{4}{3})$ và $\nu = 0$. Tại $1.5$: $(\frac{1}{2}, -\frac{3}{2}, \frac{7}{6})$ và $\nu = 1$. Tại $2.5$: $(-\frac{1}{2}, \frac{3}{2}, -\frac{7}{6})$ và $\nu = 2$. Tại $4$: $(-2, -\frac{3}{2}, -\frac{4}{3})$ và $\nu = 3$.
2. Mỗi khoảng $(0, 1.5)$, $(1.5, 2.5)$ và $(2.5, 4)$ chứa một giá trị riêng: $0.586$, $2$ và $3.414$.
3. Tại $x = 1$, $d_1 = 1$ và $d_2 = 1 - 1 = 0$. Điểm 1 là một giá trị riêng của khối đầu $T_2$, nên $q_2(1) = 0$ và @thm:evc-sturm-count không áp dụng được.
:::

::: solution exr:evc-companion-cubic
1. Ở đây $c_0 = -5$, $c_1 = -2$ và $c_2 = 0$, nên $C = \begin{pmatrix} 0 & 0 & 5 \\ 1 & 0 & 2 \\ 0 & 1 & 0 \end{pmatrix}$.
2. Khai triển $\det \begin{pmatrix} x & 0 & -5 \\ -1 & x & -2 \\ 0 & -1 & x \end{pmatrix}$ theo hàng đầu: $x(x^{2} - 2) - 5 \cdot 1 = x^{3} - 2x - 5$.
3. Với $r = 2.09455$, $r^{2} = 4.38714$, và $(1, r, r^{2}) C = (r, r^{2}, 5 + 2r) = (2.09455, 4.38714, 9.18910)$. Vì cũng có $r^{3} = 9.18910$, đây là $r \, (1, r, r^{2})$.
:::

::: solution exr:evc-condition-triangular
1. $x = (1, 0)^{\mathsf T}$ và $y = (\delta, -1)^{\mathsf T}$, nên $y^{\mathsf T} x = \delta$ và $\kappa = \sqrt{1 + \delta^{2}}/\delta \approx 1000$.
2. Các giá trị riêng là $1 + \frac{\delta}{2} \pm \sqrt{\delta^{2}/4 + \varepsilon}$. Với $E = \varepsilon e_2 e_1^{\mathsf T}$, @eq:evc-first-order cho thay đổi $y^{\mathsf T} E x / y^{\mathsf T} x = -\varepsilon/\delta$.
3. Với $\varepsilon = 10^{-8}$, thay đổi chính xác là $-9.90 \cdot 10^{-6}$ so với $-10^{-5}$. Với $\varepsilon = 10^{-5}$, nó là $-2.70 \cdot 10^{-3}$ so với $-10^{-2}$. Khai triển của căn bậc hai chỉ đúng với $\varepsilon$ nhỏ so với $\delta^{2}/4 = 2.5 \cdot 10^{-7}$; vượt quá mức đó, hai giá trị riêng tương tác với nhau, và lý thuyết bậc một không nói được gì.
:::

::: solution exr:evc-inverse-exact
1. $A - 2I = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, nên $\ell_{21} = 1$ và $u_{22} = 1 - 1 = 0$.
2. $Lz = (1, 0)^{\mathsf T}$ cho $z = (1, -1)^{\mathsf T}$, rồi $y_2 = -1/\eta$ và $y_1 = 1 + 1/\eta$. Vậy $y = \eta^{-1} (1, -1)^{\mathsf T} + (1, 0)^{\mathsf T}$. Các thành phần của nó theo $(1, -1)^{\mathsf T}/\sqrt{2}$ và $(1, 1)^{\mathsf T}/\sqrt{2}$ là $(1 + 2/\eta)/\sqrt{2}$ và $1/\sqrt{2}$, nên tang của góc là $1/(1 + 2/\eta) \approx \eta/2$.
3. Phần tử trụ nhỏ nhân thành phần theo vectơ riêng cần tìm với khoảng $1/\eta$, và giữ các thành phần khác ở cỡ bình thường. Sai số lớn, nhưng nó nằm theo vectơ riêng.
:::

::: solution exr:evc-power-opposite
1. $x_k$ là một bội của $(1, (-1)^{k}, 2^{-k})^{\mathsf T}$. Các vectơ lặp chẵn tiến đến $(1, 1, 0)^{\mathsf T}/\sqrt{2}$ và các vectơ lặp lẻ tiến đến $(1, -1, 0)^{\mathsf T}/\sqrt{2}$. Không vectơ nào là vectơ riêng, vì $A$ biến vectơ này thành vectơ kia.
2. $R(x_k) = (1 - 1 + \frac{1}{2} 4^{-k}) / (2 + 4^{-k}) \to 0$.
3. $A + I = \operatorname{diag}(2, 0, \frac{3}{2})$. Phương pháp lũy thừa tìm $e_1$ và giá trị riêng 2, tức là giá trị riêng 1 của $A$, với tốc độ $\frac{3}{4}$.
:::

::: solution exr:evc-jacobi-rotation
1. $\tau = 0$, nên $t = 1$ và $c = s = 1/\sqrt{2}$. Khi đó $A' = \begin{pmatrix} 1 & 0 & -1/\sqrt{2} \\ 0 & 3 & 1/\sqrt{2} \\ -1/\sqrt{2} & 1/\sqrt{2} & 2 \end{pmatrix}$.
2. $\operatorname{off}(A)^{2} = 4$ và $\operatorname{off}(A')^{2} = 4 \cdot \frac{1}{2} = 2 = 4 - 2 \cdot 1$.
3. Phép quay trong mặt phẳng $(1, 3)$ thay hàng 1 bằng một tổ hợp của các hàng 1 và 3, nên phần tử $(1, 2)$ mới là $c \, a'_{12} - s \, a'_{32} = -s/\sqrt{2} \ne 0$.
:::

::: solution exr:evc-qr-by-hand
1. $R = Q^{\mathsf T} A = \frac{1}{\sqrt{5}} \begin{pmatrix} 5 & 4 \\ 0 & 3 \end{pmatrix}$ và $A_1 = RQ = \begin{pmatrix} 2.8 & 0.6 \\ 0.6 & 1.2 \end{pmatrix}$.
2. Phép dịch Rayleigh là $h_{22} = 2$, và $A - 2I$ là ma trận của @ex:evc-qr-stall, nên bước này trả lại $A$. Phép dịch Wilkinson là $1$, một giá trị riêng, và một bước cho $\operatorname{diag}(3, 1)$ sai khác sai số làm tròn.
3. Bước này cho phần tử $0.105$. Tang của góc của cột cuối giảm từ 1 xuống $0.1/1.9 \approx 0.053$, như @prop:evc-inverse-rate nói, và phần tử bằng $2 \sin\theta \cos\theta$ (@exr:evc-qr-two), đi từ 1 xuống $0.105$.
:::

::: solution exr:evc-jordan-3
1. $x^{3} - \varepsilon$, nên các giá trị riêng là $\varepsilon^{1/3}$ nhân với ba căn bậc ba của 1.
2. Chúng có độ lớn $10^{-3}$, và cận là $(3 \cdot 10^{-9})^{1/3} \approx 1.44 \cdot 10^{-3}$.
3. Bây giờ đa thức đặc trưng là $x(x^{2} - \varepsilon)$, nên các giá trị riêng là $0$ và $\pm \sqrt{\varepsilon} \approx \pm 3.2 \cdot 10^{-5}$. Phần tử ở góc là vị trí tệ nhất cho một thay đổi.
:::

::: hint exr:evc-rqi-quadratic
1. Vì $(A - \lambda I) v = 0$, sai số là $\bigl( v^{\mathsf T} (A - \lambda I) e + e^{\mathsf T} (A - \lambda I) e \bigr) / \lVert v + e \rVert^{2}$, và số hạng đầu chỉ triệt tiêu nếu $v$ cũng là một vectơ riêng trái. Thử $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$, $v = e_1$ và $e = (0, \eta)^{\mathsf T}$, khi đó $R - 1 \approx \eta$.
2. Dùng $(A - \lambda I) v = 0$ và $w^{\mathsf T} (A - \lambda I) = 0$.
3. Trong cơ sở vectơ riêng, chứng minh của @thm:evc-rqi-cubic cho $\tan \theta_{k + 1} \le C \lvert \lambda - \sigma_k \rvert \tan \theta_k$, và phần 1 cho $\lvert \lambda - \sigma_k \rvert \le C' \sin \theta_k$.
:::

::: solution exr:evc-qr-two
1. Viết $q_1 = \cos\theta_k \, v_1 + \sin\theta_k \, v_2$ cho cột đầu tiên của $\bar Q_k$. Cột thứ hai là $\pm(-\sin\theta_k \, v_1 + \cos\theta_k \, v_2)$. Theo @eq:evc-qr-power, phần tử $(2, 1)$ của $A_k$ là $q_2^{\mathsf T} A q_1 = \pm(\lambda_2 - \lambda_1) \sin\theta_k \cos\theta_k$.
2. Theo @thm:evc-qr-simultaneous, $q_1$ là $A^{k} e_1$ đã chuẩn hóa, nên $\tan\theta_k = \tan\theta_0 \, (\lambda_2/\lambda_1)^{k}$. Vì $\sin\theta \cos\theta = \tan\theta / (1 + \tan^{2}\theta)$, phần tử giảm theo một hệ số tiến đến $\lambda_2/\lambda_1$.
3. $\tan\theta_0 = 1$, nên $\tan\theta_1 = \frac{1}{3}$ và $\tan\theta_2 = \frac{1}{9}$. Công thức cho $2 \cdot \frac{1/3}{10/9} = 0.6$ và $2 \cdot \frac{1/9}{82/81} \approx 0.2195$, đó là các phần tử của $A_1$ và $A_2$.
:::

::: solution exr:evc-sturm-interlacing
1. Nếu $q_i(x) = q_{i - 1}(x) = 0$, thì @eq:evc-sturm cho $b_{i - 1}^{2} q_{i - 2}(x) = 0$, nên $q_{i - 2}(x) = 0$. Đi xuống dần ta đến $q_0(x) = 0$, nhưng $q_0 = 1$.
2. @cor:man-interlacing cho $\mu_j \le \mu'_j \le \mu_{j + 1}$. Một dấu bằng sẽ là một không điểm chung của $q_{i - 1}$ và $q_i$, điều mà phần 1 loại trừ.
3. Một giá trị riêng kép $\mu_j = \mu_{j + 1}$ của $T_i$ sẽ buộc $\mu'_j = \mu_j$, trái với phần 2. Vậy các giá trị riêng của mọi $T_i$, và của $T$, là đơn.
:::

::: solution exr:evc-gershgorin-sturm
1. $[1, 3]$, $[-3, 1]$, $[1, 5]$, $[-2, 2]$, $[-1, 3]$ và $[3, 5]$, với hợp là $[-3, 5]$.
2. Tại 0, các phần tử trụ là $2, -1.5, 3.67, -0.27, 4.67, 3.79$, nên $\nu(0) = 2$. Tại $2.1$, chúng là $-0.1, 6.9, 0.755, -3.42, -0.81, 3.14$, nên $\nu(2.1) = 3$. Vậy $[0, 2.1]$ chứa một giá trị riêng, đó là $1.2245$.
3. Mỗi giá trị riêng cần $\lceil \log_2 (8 \cdot 10^{12}) \rceil = 43$ bước, nên nhiều nhất là 258 lần đếm. Giữ một danh sách các khoảng cùng với số đếm tại hai đầu của chúng. Một khoảng có $\nu(h) - \nu(\ell) = m \ge 2$ được chia tại trung điểm, và một lần đếm đó phục vụ cả $m$ giá trị riêng bên trong, cho đến khi chúng nằm trong các khoảng riêng biệt.
:::

::: hint exr:evc-francis
Tích $(H - sI)(H - \bar s I) = H^{2} - 2 \operatorname{Re}(s) H + \lvert s \rvert^{2} I$ là thực, và cột đầu tiên của nó chỉ có ba phần tử khác không. Hãy tìm kết quả nói rằng một ma trận trực giao $Q$ với $Q^{\mathsf T} H Q$ là ma trận Hessenberg không suy giảm được xác định bởi cột đầu tiên của nó, ngày nay gọi là định lý Q ẩn.
:::

::: hint exr:evc-mises
Bài báo xử lý các hệ tuyến tính và các giá trị riêng cùng nhau. Hãy chú ý cách vectơ được chuẩn hóa ở mỗi bước và tính chất nào của ma trận được giả thiết.
:::

::: solution exr:evc-roots-compute
1. Cả hai mươi nghiệm nằm cách đường tròn đơn vị không quá $10^{-13}$. Các nghiệm này có điều kiện tốt: $p'(r) = 20 r^{19}$ có độ lớn 20 tại mọi nghiệm.
2. Bài kiểm tra Go tìm thấy sai số trong phần thực đến khoảng $0.33$. LAPACK, qua NumPy, tìm thấy sai số đến khoảng $0.04$.
3. Chương 1 chỉ ra rằng nghiệm 16 có số điều kiện $3.2 \cdot 10^{10}$ đối với hệ số của $x^{19}$, và rằng việc làm tròn các hệ số về độ chính xác kép đã dời nghiệm 14 đến $14.00055$. Một phương pháp ổn định ngược gây sai số vài đơn vị làm tròn trong mỗi hệ số, và tổng các ảnh hưởng này dời các nghiệm ở giữa một lượng đến cỡ đã tìm thấy. Sự khác nhau giữa hai chương trình đến từ các chi tiết của phép cân bằng và các phép dịch. Chính bài toán, chứ không phải `Roots`, gây ra sai số: cùng chương trình đó giải $x^{20} - 1$ với độ chính xác đầy đủ.
:::
