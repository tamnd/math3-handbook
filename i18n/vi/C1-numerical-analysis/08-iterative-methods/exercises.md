---
title: "Bài tập"
source: content/C1-numerical-analysis/08-iterative-methods/exercises.md
source_hash: "472b405e"
translator: agent
reviewed_by: ""
---

::: exercise exr:itm-jacobi-gs-steps {level=1}
Cho $A = \begin{pmatrix} 4 & -1 & 0 \\ -1 & 4 & -1 \\ 0 & -1 & 4 \end{pmatrix}$ và $b = (2, 4, 10)^{\mathsf T}$.

1. Kiểm tra rằng $x^{*} = (1, 2, 3)^{\mathsf T}$.
2. Làm hai bước Jacobi và hai bước Gauss-Seidel từ $x_0 = 0$, và cho sai số $\lVert x^{*} - x_2 \rVert_\infty$ của mỗi phương pháp.
3. Tìm $\rho(G_J)$ và $\rho(G_{GS})$.
:::

::: exercise exr:itm-laplacian-n3 {level=1}
Cho $m = 3$, nên $h = \frac{1}{4}$.

1. Viết $A_1$ và tính các giá trị riêng của nó từ @prop:itm-laplacian-eigen, với ba chữ số.
2. Kiểm tra trực tiếp rằng $(\sin\frac{\pi}{4}, \sin\frac{\pi}{2}, \sin\frac{3\pi}{4})^{\mathsf T}$ là một vectơ riêng.
3. Tính $\kappa_2(A_1)$ và so sánh nó với $\cot^{2}(\pi/8)$ và với ước lượng $4/(\pi^{2} h^{2})$.
:::

::: exercise exr:itm-cg-step {level=1}
Cho $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ và $b = (1, 1)^{\mathsf T}$.

1. Làm bằng tay hai bước của phương pháp gradient liên hợp từ $x_0 = 0$, với các phân số. Viết $\alpha_0$, $x_1$, $r_1$, $\beta_0$, $p_1$, $\alpha_1$ và $x_2$.
2. Kiểm tra rằng $x_2$ là nghiệm của hệ, như @cor:itm-cg-distinct đã hứa.
3. Kiểm tra rằng $r_1^{\mathsf T} r_0 = 0$ và $p_1^{\mathsf T} A p_0 = 0$.
:::

::: exercise exr:itm-jacobi-spd-diverges {level=2}
Cho $A$ là ma trận $3 \times 3$ có 1 trên đường chéo và số $a$ ở mọi phần tử còn lại.

1. Tìm các giá trị riêng của $A$, và chứng minh rằng $A$ xác định dương đúng khi $-\frac{1}{2} < a < 1$.
2. Tìm các giá trị riêng của $G_J$. Chứng minh rằng phép lặp Jacobi phân kỳ với một điểm xuất phát nào đó khi $\frac{1}{2} \le a < 1$, mặc dù $A$ xác định dương.
3. @prop:itm-gauss-seidel-spd nói gì về các ma trận này?
:::

::: exercise exr:itm-gs-1d {level=2}
Cho $A = \operatorname{tridiag}(-1, 2, -1)$ cấp 3.

1. Tính tường minh $G_{GS} = (D - L)^{-1} U$.
2. Tìm các giá trị riêng của nó, và so sánh chúng với bình phương các giá trị riêng $\cos(k\pi/4)$ của $G_J$.
3. Vì sao giá trị riêng không của $G_J$ không cho giá trị riêng nào của $G_{GS}$ trong hệ thức của @prop:itm-model-rates, và hai giá trị riêng không của $G_{GS}$ đến từ đâu?
:::

::: exercise exr:itm-sor-two {level=2}
Cho $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ và $\omega = 2$.

1. Chứng minh rằng $G_2 = \begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}$.
2. Tìm các giá trị riêng của nó và chứng minh rằng $G_2^{3} = I$.
3. Mô tả SOR với $\omega = 2$ làm gì trên hệ này từ một điểm xuất phát $x_0 \ne x^{*}$, và liên hệ điều đó với @prop:itm-kahan-bound.
:::

::: exercise exr:itm-descent-identity {level=2}
Cho $A$ đối xứng xác định dương.

1. Chứng minh rằng phương pháp đường dốc nhất đến $x^{*}$ sau một bước khi và chỉ khi sai số ban đầu $e_0$ là một vectơ riêng của $A$.
2. Chứng minh rằng với $A = cI$, $c > 0$, mọi điểm xuất phát đều đến $x^{*}$ sau một bước, và với mọi $A$ khác thì có một điểm xuất phát không như vậy.
3. Tìm một điểm xuất phát cho $A = \operatorname{diag}(1, 4)$ và $b = 0$ mà với nó phương pháp đường dốc nhất không bao giờ kết thúc.
:::

::: exercise exr:itm-jacobi-digits {level=2}
Xét bài toán mẫu với $h = \frac{1}{100}$, nên $n = 99^{2} = 9{,}801$.

1. Dùng @eq:itm-steps và @prop:itm-model-rates để ước lượng số bước của Jacobi, Gauss-Seidel và SOR tối ưu cho sáu chữ số.
2. Ước lượng số bước của phương pháp gradient liên hợp từ @eq:itm-cg-steps với $\varepsilon = 10^{-6}$.
3. Với chi phí $6n$, $6n$, $8n$ và $16n$ flop mỗi bước, so sánh tổng khối lượng tính toán của bốn phương pháp.
:::

::: exercise exr:itm-cg-monotone {level=2}
1. Dùng @thm:nla-cg-optimal để chứng minh rằng phương pháp gradient liên hợp không bao giờ làm tăng chuẩn A của sai số.
2. Cho $A = \operatorname{diag}(1, 100)$ và $b = (1, 0.1)^{\mathsf T}$. Làm một bước gradient liên hợp từ $x_0 = 0$. Tính $\lVert r_1 \rVert_2 / \lVert r_0 \rVert_2$ và $\lVert e_1 \rVert_A / \lVert e_0 \rVert_A$.
3. Phần 2 có ý nghĩa gì đối với một phép thử dừng dựa trên phần dư?
:::

::: exercise exr:itm-gs-dominant {level=3}
Cho $A$ chéo trội ngặt theo hàng, và $\gamma = \lVert G_J \rVert_\infty < 1$.

1. Cho $y = G_{GS} x$ với $\lVert x \rVert_\infty = 1$. Viết phương trình cho $y_i$ dưới dạng của @eq:itm-gauss-seidel với $b = 0$.
2. Chứng minh bằng quy nạp theo $i$ rằng $\lvert y_i \rvert \le \gamma$.
3. Kết luận rằng $\lVert G_{GS} \rVert_\infty \le \lVert G_J \rVert_\infty$ và phép lặp Gauss-Seidel hội tụ.
:::

::: exercise exr:itm-sor-2x2 {level=3}
Cho $A = \begin{pmatrix} 1 & -a \\ -a & 1 \end{pmatrix}$ với $0 < a < 1$.

1. Chứng minh trực tiếp rằng các giá trị riêng $\lambda$ của $G_\omega$ thỏa mãn $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} a^{2}$.
2. Tìm $\omega_{\mathrm{opt}}$ và $\rho(G_{\omega_{\mathrm{opt}}})$ như các hàm của $a$.
3. Với $a = 0.99$, so sánh $\rho$ của Jacobi, Gauss-Seidel và SOR tối ưu, và số bước mỗi phương pháp cần cho tám chữ số.
:::

::: exercise exr:itm-cg-cluster {level=3}
Cho $A$ đối xứng xác định dương với mọi giá trị riêng nằm trong $[a, b]$, trừ $r$ giá trị riêng $\mu_1, \dots, \mu_r > b$.

1. Chứng minh rằng với $k \ge r$, sai số của phương pháp gradient liên hợp thỏa mãn
$$ \lVert e_k \rVert_A \le 2 \left( \frac{\sqrt{b/a} - 1}{\sqrt{b/a} + 1} \right)^{k - r} \lVert e_0 \rVert_A . $$
2. Áp dụng điều này cho ma trận có cụm của @fig:itm-clusters. Chặn này hứa hẹn bao nhiêu bước cho tám chữ số?
3. Vì sao lập luận cho một chặn tồi hơn nhiều khi một giá trị ngoại lai $\mu$ nằm dưới $a$, gần 0?
:::

::: exercise exr:itm-laplacian-kronecker {level=3}
Tích Kronecker của $B$ (cỡ $p \times p$) và $C$ (cỡ $q \times q$) là ma trận $B \otimes C$ cỡ $pq \times pq$ với các khối $b_{ij} C$.

1. Chứng minh rằng theo thứ tự từng hàng, $A_2 = I \otimes A_1 + A_1 \otimes I$, trong đó $I$ là ma trận đơn vị cấp $m$.
2. Chứng minh rằng $(B \otimes C)(v \otimes w) = (Bv) \otimes (Cw)$, và dùng nó để suy ra phần 2 của @prop:itm-laplacian-eigen.
3. Viết toán tử Laplace rời rạc ba chiều theo cùng cách đó, và tìm các giá trị riêng và số điều kiện của nó.
:::

::: exercise exr:itm-young {level=4 source=young1954}
Làm theo bài báo của Young về các ma trận được sắp thứ tự nhất quán. Phát biểu định nghĩa của ông về tính chất A và về một thứ tự nhất quán, và chứng minh hệ thức $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} \mu^{2}$ ở mức tổng quát này. Sau đó hoàn thành chứng minh của @prop:itm-optimal-omega: chứng minh rằng nghiệm thực lớn hơn giảm khi $\omega$ tăng đến $\omega_{\mathrm{opt}}$. Kiểm tra kết quả của bạn với đường cong của @fig:itm-sor-omega.
:::

::: exercise exr:itm-hestenes {level=4 source=hestenes1952}
Làm theo bài báo của Hestenes và Stiefel. Tìm chỗ họ bàn về phương pháp như một phương pháp lặp, và những gì họ nói về sai số làm tròn và về hành vi của chuẩn phần dư. So sánh các khuyến nghị của họ với @pit:itm-cg-rounding và @pit:itm-cg-stopping.
:::

::: exercise exr:itm-counts {level=2 compute=true}
Dùng gói Go của chương này để giải bài toán mẫu với $b$ là vectơ gồm toàn số một đến phần dư tương đối $10^{-8}$.

1. Với $m = 16, 32$ và $64$, ghi lại số bước của Jacobi, Gauss-Seidel, SOR với $\omega_{\mathrm{opt}}$ và phương pháp gradient liên hợp, và so sánh chúng với các dự đoán của @eq:itm-steps và @eq:itm-cg-steps.
2. Với $m = 32$ và $64$, chạy SOR với $\omega_{\mathrm{opt}} - 0.05$ và $\omega_{\mathrm{opt}} + 0.05$. Sai lệch nào tốn kém hơn, và vì sao?
3. Khớp số bước của mỗi phương pháp với $c\,h^{-\alpha}$ và cho $\alpha$.
:::

## Cùng trao đổi

- Một đồng nghiệp nói: "Các phương pháp lặp dành cho những người không có đủ bộ nhớ. Với 1 terabyte bộ nhớ, tôi luôn dùng phân tích Cholesky." Với những bài toán nào thì điều này đúng, và với những bài toán nào thì sai?
- Trên một bộ xử lý, phép lặp Jacobi chậm hơn Gauss-Seidel, nhưng mỗi bước của nó có thể chạy cùng lúc trên mọi bộ xử lý. Bạn sẽ so sánh hai phương pháp thế nào trên một máy có $10^{4}$ bộ xử lý?
- Phương pháp gradient liên hợp được công bố như một phương pháp trực tiếp vào năm 1952 và bị bỏ qua trong hai mươi năm. Điều gì đã thay đổi để biến nó thành một phương pháp tiêu chuẩn? Có bài học nào cho việc đánh giá các thuật toán mới không?
- Dự án nhỏ: viết một chương trình Go giải bài toán mẫu với $f = 1$ bằng phương pháp gradient liên hợp với ba bộ tiền điều kiện: không có, IC(0), và Gauss-Seidel đối xứng (một vòng quét xuôi và một vòng quét ngược). So sánh số bước và thời gian với $m = 32, 64, 128, 256$.
