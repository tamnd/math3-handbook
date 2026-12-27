---
title: "Dạng toàn phương của các vectơ chuẩn"
source: content/P2-statistics/12-normal-linear-model/05-nlm-quadratic-forms.md
source_hash: "4022b34b"
translator: agent
reviewed_by: ""
---

Một tổng bình phương trong thống kê là một [[quadratic-form|dạng toàn phương]] $\mathbf{Y}^{\mathsf T}A\mathbf{Y}$ của dữ liệu. Tổng bình phương phần dư có $A = I - H$, tổng bình phương của một mô hình đã khớp có $A = H$, và tử số của thống kê $F$ có $A = H - P_0$. Ở đây $P_0$ là ma trận mũ của một mô hình nhỏ hơn. Chương 2 đã tìm phân phối của $\mathbf{Z}^{\mathsf T}P\mathbf{Z}$ với một phép chiếu $P$ (@thm:sdist-projection-chi-squared). Mục này chỉ ra rằng các phép chiếu là những ma trận duy nhất cho một phân phối khi bình phương, tìm khi nào hai dạng độc lập, và tìm phân phối khi kỳ vọng khác không.

## Những dạng nào có phân phối khi bình phương

Gọi $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$, và $A$ là một ma trận đối xứng $n \times n$. Theo định lý phổ (@thm:spectral-real), $A = U\Lambda U^{\mathsf T}$ với $U$ trực giao và $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Vectơ $\mathbf{W} = U^{\mathsf T}\mathbf{Z}$ là chuẩn tắc (@prop:sdist-orthogonal-invariance), nên
$$ \mathbf{Z}^{\mathsf T}A\mathbf{Z} = \mathbf{W}^{\mathsf T}\Lambda\mathbf{W} = \sum_{j=1}^n \lambda_j W_j^2 . $$ {#eq:nlm-weighted-sum}
Mọi dạng toàn phương của một vectơ chuẩn tắc là một tổng có trọng số của các biến $\chi^2(1)$ độc lập, với các trị riêng của $A$ làm trọng số. Kỳ vọng của nó là $\sum_j \lambda_j = \operatorname{tr} A$, và phương sai là $2\sum_j \lambda_j^2$. [[moment-generating-function|Hàm sinh mômen]] của $W_j^2$ là $(1 - 2t)^{-1/2}$ với $t < \frac12$ (@prop:sdist-chi-squared-mgf), nên với $t$ gần 0,
$$ E\,e^{t\mathbf{Z}^{\mathsf T}A\mathbf{Z}} = \prod_{j=1}^n (1 - 2\lambda_j t)^{-1/2} . $$ {#eq:nlm-qf-mgf}

::: theorem thm:nlm-idempotent-chi-squared (Các dạng toàn phương có phân phối khi bình phương)
Gọi $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$, và $A$ là một ma trận đối xứng $n \times n$. Khi đó $\mathbf{Z}^{\mathsf T}A\mathbf{Z} \sim \chi^2(r)$ khi và chỉ khi $A^2 = A$ và $\operatorname{rank} A = r$.
:::

::: proof
Giả sử $A^2 = A$ với hạng $r$. Mỗi trị riêng thỏa $\lambda^2 = \lambda$, nên nó bằng 0 hoặc 1, và số trị riêng bằng 1 là hạng $r$. Theo @eq:nlm-weighted-sum, $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ là tổng của $r$ biến $\chi^2(1)$ độc lập, tổng này có phân phối $\chi^2(r)$.

Ngược lại, giả sử $\mathbf{Z}^{\mathsf T}A\mathbf{Z} \sim \chi^2(r)$. Hai hàm sinh mômen trùng nhau gần 0, nên theo @eq:nlm-qf-mgf, sau khi bình phương và lấy nghịch đảo,
$$ \prod_{j=1}^n (1 - 2\lambda_j t) = (1 - 2t)^r $$
với mọi $t$ trong một khoảng quanh 0. Cả hai vế là đa thức theo $t$, và hai đa thức trùng nhau trên một khoảng thì bằng nhau. Vế phải có nghiệm duy nhất $t = \frac12$, bội $r$, và bậc $r$. Vế trái có một nghiệm $\frac{1}{2\lambda_j}$ với mỗi $\lambda_j \ne 0$, và bậc của nó là số các $\lambda_j$ khác không. Vậy có đúng $r$ trị riêng khác không, và mỗi trị riêng đó bằng 1. Khi đó $\Lambda^2 = \Lambda$, nên $A^2 = U\Lambda^2U^{\mathsf T} = A$, và $\operatorname{rank} A = r$.
:::

::: lean thm:nlm-idempotent-chi-squared
:::

Một ma trận đối xứng với $A^2 = A$ là một [[projection-matrix|ma trận chiếu]] trực giao (@prop:orth-projection-matrix), nên định lý nói: một dạng toàn phương của một vectơ chuẩn tắc có phân phối khi bình phương đúng khi ma trận của nó là một phép chiếu. Khi đó số bậc tự do của nó là hạng, và hạng bằng vết.

@fig:nlm-quadratic-form cho thấy định lý trong một mô phỏng. Riêng kỳ vọng $\operatorname{tr} A$ không xác định được phân phối. Một ma trận có vết đúng nhưng có trị riêng khác 0 và 1 cho một hình dạng khác.

::: figure fig:nlm-quadratic-form {fig=p2-nlm-quadratic-form width=1}
Biểu đồ tần số ghép nhóm của $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ cho 20000 vectơ chuẩn tắc $\mathbf{Z}$ trong $\mathbb{R}^6$ (hạt giống 5), cùng mật độ $\chi^2(3)$. Hình (a): $A$ là phép chiếu lên một không gian con ngẫu nhiên có số chiều 3, và biểu đồ khớp với mật độ. Hình (b): $A = \operatorname{diag}(2, 0.5, 0.5, 0, 0, 0)$ có cùng vết 3, nên cùng kỳ vọng, nhưng phương sai là $2(4 + 0.25 + 0.25) = 9$ thay vì 6, và biểu đồ có đuôi dài hơn.
:::

## Các dạng độc lập

::: proposition prop:nlm-craig (Các dạng toàn phương độc lập)
Gọi $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$, và $A$, $B$ là các ma trận đối xứng $n \times n$ với $AB = 0$. Khi đó $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ và $\mathbf{Z}^{\mathsf T}B\mathbf{Z}$ độc lập. Nếu $\mathbf{b} \in \mathbb{R}^n$ thỏa $A\mathbf{b} = \mathbf{0}$, thì $\mathbf{b}^{\mathsf T}\mathbf{Z}$ và $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ độc lập.
:::

::: proof
Gọi $L_A$ và $L_B$ là các không gian cột của $A$ và $B$, và $P_A$, $P_B$ là các phép chiếu lên chúng. Vì $A$ đối xứng, không gian null của nó là phần bù trực giao của $L_A$. Điều kiện $AB = 0$ nói rằng mọi cột của $B$ nằm trong không gian null của $A$, nên $L_B$ trực giao với $L_A$. Ngoài ra $A = P_AAP_A$, vì $AP_A = A$ (các cột của $A$ nằm trong $L_A$) và $P_AA = (AP_A)^{\mathsf T} = A$. Vậy
$$ \mathbf{Z}^{\mathsf T}A\mathbf{Z} = (P_A\mathbf{Z})^{\mathsf T}A(P_A\mathbf{Z}) , \qquad \mathbf{Z}^{\mathsf T}B\mathbf{Z} = (P_B\mathbf{Z})^{\mathsf T}B(P_B\mathbf{Z}) . $$
Dạng thứ nhất là một hàm của $P_A\mathbf{Z}$ và dạng thứ hai là một hàm của $P_B\mathbf{Z}$. Hai vectơ này độc lập theo @cor:sdist-independent-projections, nên hai dạng độc lập. Với khẳng định thứ hai, $A\mathbf{b} = \mathbf{0}$ đặt $\mathbf{b}$ vào phần bù trực giao của $L_A$, và $\mathbf{b}^{\mathsf T}\mathbf{Z} = \mathbf{b}^{\mathsf T}P\mathbf{Z}$, trong đó $P$ là phép chiếu lên đường thẳng của $\mathbf{b}$. Lập luận tương tự áp dụng được.
:::

::: lean prop:nlm-craig
:::

Với mô hình tuyến tính, lấy $A = I - H$ và $B = H$. Khi đó $AB = H - H^2 = 0$, và mệnh đề một lần nữa cho tính độc lập của tổng bình phương phần dư và phép khớp.

## Phân phối khi bình phương không trung tâm

Dưới một giả thuyết đối, các vectơ tham gia vào một thống kê kiểm định có kỳ vọng khác không. Gọi $\mathbf{Y} \sim \mathcal{N}_r(\boldsymbol{\mu}, I_r)$. Chọn một ma trận trực giao $Q$ với $Q\boldsymbol{\mu} = \lVert\boldsymbol{\mu}\rVert\mathbf{e}_1$. Khi đó $Q\mathbf{Y} \sim \mathcal{N}_r(\lVert\boldsymbol{\mu}\rVert\mathbf{e}_1, I_r)$ theo @prop:sdist-orthogonal-invariance, và $\lVert Q\mathbf{Y} \rVert = \lVert \mathbf{Y} \rVert$. Vậy phân phối của $\lVert\mathbf{Y}\rVert^2$ chỉ phụ thuộc vào $\boldsymbol{\mu}$ qua $\lVert\boldsymbol{\mu}\rVert^2$.

::: definition def:nlm-noncentral-chi-squared (Phân phối khi bình phương và phân phối F không trung tâm)
Gọi $\mathbf{Y} \sim \mathcal{N}_r(\boldsymbol{\mu}, I_r)$ và $\lambda = \lVert\boldsymbol{\mu}\rVert^2$. Phân phối của $\lVert\mathbf{Y}\rVert^2$ là **phân phối khi bình phương không trung tâm** với $r$ bậc tự do và tham số không trung tâm $\lambda$, ký hiệu $\chi^2(r, \lambda)$. Nếu $U \sim \chi^2(q, \lambda)$ và $W \sim \chi^2(m)$ độc lập, phân phối của $\frac{U/q}{W/m}$ là **phân phối F không trung tâm** $F(q, m, \lambda)$.
:::

::: lean def:nlm-noncentral-chi-squared
:::

Với $\lambda = 0$ đây là các phân phối $\chi^2(r)$ và $F(q, m)$ của Chương 2.

::: proposition prop:nlm-noncentral-mean (Các tính chất của phân phối khi bình phương không trung tâm)
Gọi $U \sim \chi^2(r, \lambda)$.

1. $E\,U = r + \lambda$ và $\operatorname{Var}U = 2r + 4\lambda$.
2. $E\,e^{tU} = (1 - 2t)^{-r/2}\exp\big(\frac{\lambda t}{1 - 2t}\big)$ với $t < \frac12$.
3. $U$ có phân phối của một hỗn hợp Poisson: nếu $J \sim \operatorname{Poisson}(\frac{\lambda}{2})$ và, với điều kiện $J = j$, $U' \sim \chi^2(r + 2j)$, thì $U'$ có cùng phân phối với $U$.
4. Nếu $\mathbf{Y} \sim \mathcal{N}_n(\boldsymbol{\mu}, I_n)$ và $A$ đối xứng với $A^2 = A$ và hạng $r$, thì $\mathbf{Y}^{\mathsf T}A\mathbf{Y} \sim \chi^2(r, \boldsymbol{\mu}^{\mathsf T}A\boldsymbol{\mu})$.
:::

::: proof
*Phần 2.* Lấy $\boldsymbol{\mu} = \sqrt\lambda\,\mathbf{e}_1$. Khi đó $U = (\sqrt\lambda + Z_1)^2 + Z_2^2 + \dots + Z_r^2$ với các $Z_j$ chuẩn tắc độc lập. Hoàn thành bình phương trong tích phân cho, với $t < \frac12$,
$$ E\,e^{t(a + Z)^2} = \int_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi}} e^{t(a + z)^2 - z^2/2}\,dz = (1 - 2t)^{-1/2}\exp\Big(\frac{a^2t}{1 - 2t}\Big) . $$
Nhân với $(1 - 2t)^{-(r-1)/2}$ cho $r - 1$ số hạng còn lại.

*Phần 1.* Lôgarit của hàm trong phần 2 là $K(t) = -\frac r2\ln(1 - 2t) + \frac{\lambda t}{1 - 2t}$. Khi đó $K'(0) = r + \lambda$ và $K''(0) = 2r + 4\lambda$, và đây là kỳ vọng và phương sai (@thm:mgf-moments).

*Phần 3.* Hỗn hợp có hàm sinh
$$ \sum_{j=0}^\infty e^{-\lambda/2}\frac{(\lambda/2)^j}{j!}(1 - 2t)^{-r/2 - j} = (1 - 2t)^{-r/2}\exp\Big(-\frac\lambda2 + \frac{\lambda/2}{1 - 2t}\Big) , $$
và $-\frac\lambda2 + \frac{\lambda/2}{1 - 2t} = \frac{\lambda t}{1 - 2t}$. Hai hàm trùng nhau với $t < \frac12$, nên hai phân phối trùng nhau theo @thm:mgf-uniqueness.

*Phần 4.* Viết $A = \sum_{j=1}^r \mathbf{u}_j\mathbf{u}_j^{\mathsf T}$ với các $\mathbf{u}_j$ trực chuẩn, theo @thm:spectral-real. Khi đó $\mathbf{Y}^{\mathsf T}A\mathbf{Y} = \sum_{j=1}^r (\mathbf{u}_j^{\mathsf T}\mathbf{Y})^2$. Vectơ $(\mathbf{u}_1^{\mathsf T}\mathbf{Y}, \dots, \mathbf{u}_r^{\mathsf T}\mathbf{Y})$ có phân phối chuẩn với ma trận hiệp phương sai $I_r$ và kỳ vọng $(\mathbf{u}_j^{\mathsf T}\boldsymbol{\mu})_j$, có độ dài bình phương là $\sum_j (\mathbf{u}_j^{\mathsf T}\boldsymbol{\mu})^2 = \boldsymbol{\mu}^{\mathsf T}A\boldsymbol{\mu}$.
:::

::: lean prop:nlm-noncentral-mean
:::

Phần 3 cho một cách tính. Hàm phân phối của $\chi^2(r, \lambda)$ là một trung bình Poisson của các hàm phân phối trung tâm, và hàm `NoncentralChiSquaredCDF` của `linmodel` tính tổng chuỗi này. Phần 1 cho thấy tham số không trung tâm dời kỳ vọng sang phải một lượng $\lambda$ và làm phân phối rộng ra.

::: example ex:nlm-chi-squared-power (Lực của một kiểm định khi bình phương)
Ba dụng cụ đo cùng các đại lượng với sai số có phương sai 1, và các số đo có kỳ vọng $\boldsymbol{\mu} \in \mathbb{R}^3$. Kiểm định $\boldsymbol{\mu} = \mathbf{0}$ ở mức $0.05$ bác bỏ khi $\lVert\mathbf{Y}\rVert^2 > \chi^2_{3, 0.05} = 7.815$. Dưới giả thuyết đối, $\lVert\mathbf{Y}\rVert^2 \sim \chi^2(3, \lVert\boldsymbol{\mu}\rVert^2)$, và @fig:nlm-noncentral cho lực: $0.192$ khi $\lVert\boldsymbol{\mu}\rVert^2 = 2$, $0.441$ khi nó bằng 5, và $0.761$ khi nó bằng 10. Lực chỉ phụ thuộc vào $\boldsymbol{\mu}$ qua độ dài của nó.
:::

::: figure fig:nlm-noncentral {fig=p2-nlm-noncentral width=1}
Các mật độ của $\chi^2(3, \lambda)$ với $\lambda = 0, 2, 5, 10$, cùng các kỳ vọng $3 + \lambda$ được đánh dấu trên trục. Đường nét đứt là điểm 5 phần trăm trên $7.815$ của $\chi^2(3)$. Diện tích bên phải nó là $0.05$, $0.192$, $0.441$ và $0.761$.
:::

::: pitfall pit:nlm-noncentrality (Ba quy ước cho tham số không trung tâm)
Cuốn sách này dùng $\lambda = \lVert\boldsymbol{\mu}\rVert^2$, để kỳ vọng là $r + \lambda$. Một số sách và chương trình gọi $\frac{\lambda}{2}$ là tham số không trung tâm, đó là kỳ vọng của biến Poisson $J$ trong phần 3, và một số khác gọi $\sqrt\lambda = \lVert\boldsymbol{\mu}\rVert$ bằng tên đó. Lực tính với quy ước sai sẽ lệch xa. Trước khi dùng một bảng hay một hàm thư viện, hãy đối chiếu nó với kỳ vọng $r + \lambda$.
:::

::: check chk:nlm-quadratic-forms
1. Với $(Z_1, Z_2)$ chuẩn tắc, $Z_1^2 + Z_1Z_2 + Z_2^2$ có phân phối khi bình phương không? Hãy dùng các trị riêng của ma trận của nó.
2. Hãy tìm kỳ vọng và phương sai của $\chi^2(4, 6)$.
3. Gọi $\mathbf{Z}$ là vectơ chuẩn tắc trong $\mathbb{R}^n$. Vì sao $\bar Z$ và $\sum_i (Z_i - \bar Z)^2$ độc lập, theo @prop:nlm-craig?
:::
