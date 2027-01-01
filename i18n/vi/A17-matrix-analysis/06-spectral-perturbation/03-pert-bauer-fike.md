---
title: Định lý của Bauer và Fike
source: content/A17-matrix-analysis/06-spectral-perturbation/03-pert-bauer-fike.md
source_hash: "9616cac6"
translator: agent
reviewed_by: ""
---

Cho $A$ chéo hóa được, tức là $A = XDX^{-1}$ với một ma trận khả nghịch $X$ và một ma trận đường chéo $D = \operatorname{diag}(d_1, \dots, d_n)$. Các cột của $X$ là các vectơ riêng của $A$, và $d_1, \dots, d_n$ là các trị riêng. F. L. Bauer và C. T. Fike đã chặn độ dịch chuyển của các trị riêng dưới một thay đổi $E$ bằng số điều kiện $\kappa(X)$. A2 phát biểu cùng cận này cho ba chuẩn toán tử (@prop:man-bauer-fike). Ở đây ta chứng minh nó cho chuẩn toán tử của chương này, và ta xem xét độ lớn của cận.

Ta dùng một tính chất của các ma trận đường chéo. Với $c \in \mathbb{C}^n$ và $x \in \mathbb{C}^n$, vectơ $\operatorname{diag}(c)x$ có các phần tử $c_ix_i$, nên độ dài của nó nhiều nhất là $\max_i |c_i| \, \lVert x \rVert$. Với $x = e_i$ trong đó $|c_i|$ lớn nhất, đẳng thức xảy ra. Do đó
$$ \lVert \operatorname{diag}(c) \rVert = \max_i |c_i| . $$ {#eq:pert-diagonal-norm}

::: theorem thm:pert-bauer-fike (Bauer và Fike) {lean="none: Mathlib không có số điều kiện của một ma trận"}
Cho $A = XDX^{-1}$ với $D = \operatorname{diag}(d_1, \dots, d_n)$, và cho $E \in M_n$. Mỗi trị riêng $\mu$ của $A + E$ thỏa mãn
$$ \min_i |\mu - d_i| \le \lVert X^{-1}EX \rVert \le \kappa(X) \, \lVert E \rVert . $$ {#eq:pert-bauer-fike}
Nếu $A$ chuẩn tắc, thì mỗi trị riêng $\mu$ của $A + E$ thỏa mãn $\min_i |\mu - d_i| \le \lVert E \rVert$.
:::

::: proof
Nếu $\mu$ là một trong các $d_i$, thì vế trái bằng $0$. Nếu không thì $D - \mu I$ khả nghịch. Đặt $F = X^{-1}EX$. Khi đó
$$ A + E - \mu I = X(D - \mu I + F)X^{-1} = X(D - \mu I)\big(I + (D - \mu I)^{-1}F\big)X^{-1} . $$
Vế trái suy biến, vì $\mu$ là một trị riêng của $A + E$. Vậy $I + G$ suy biến, với $G = (D - \mu I)^{-1}F$. Nếu $\lVert G \rVert < 1$, thì @lem:man-near-invertible, áp dụng cho ma trận khả nghịch $I$ và thay đổi $G$, làm cho $I + G$ khả nghịch. Do đó $\lVert G \rVert \ge 1$. Theo @eq:pert-diagonal-norm,
$$ 1 \le \lVert G \rVert \le \lVert (D - \mu I)^{-1} \rVert \, \lVert F \rVert = \frac{\lVert F \rVert}{\min_i |d_i - \mu|} . $$
Đây là bất đẳng thức thứ nhất. Bất đẳng thức thứ hai là $\lVert X^{-1}EX \rVert \le \lVert X^{-1} \rVert \, \lVert E \rVert \, \lVert X \rVert$.

Nếu $A$ chuẩn tắc, thì theo định lý phổ phức (@thm:spec-complex) $\mathbb{C}^n$ có một cơ sở trực chuẩn gồm các vectơ riêng của $A$. Lấy chúng làm các cột của $X$. Khi đó $X$ là ma trận unita, nên $\lVert X \rVert = \lVert X^{-1} \rVert = 1$ và $\kappa(X) = 1$.
:::

Phần đầu của chứng minh dùng ba sự kiện về chuẩn: nó là một chuẩn toán tử, chuẩn của một tích nhiều nhất bằng tích của các chuẩn, và @eq:pert-diagonal-norm đúng. Vậy phần đầu của định lý đúng với mỗi chuẩn toán tử thỏa mãn @eq:pert-diagonal-norm, chẳng hạn với các chuẩn của @prop:man-bauer-fike. Phần về các ma trận chuẩn tắc còn dùng $\lVert X \rVert = \lVert X^{-1} \rVert = 1$ với $X$ unita, và điều này không đúng với các chuẩn khác.

Định lý nói rằng mỗi trị riêng của $A + E$ nằm trong một trong các đĩa có tâm $d_i$ và bán kính $\kappa(X)\lVert E \rVert$. Về mặt này các đĩa giống như các [[gershgorin-disc|đĩa Gershgorin]] của @thm:man-gershgorin, nhưng ở đây các tâm là các trị riêng của $A$.

Với một ma trận chuẩn tắc, cận $\lVert E \rVert$ là tốt nhất có thể. Đặt $E = \varepsilon I$. Khi đó các trị riêng của $A + E$ là $d_i + \varepsilon$, và mỗi trị riêng đó cách $d_i$ một khoảng $\varepsilon = \lVert E \rVert$. Với ma trận đối xứng $S$ của Mục 6.1, định lý lại cho cận $10^{-10}$, mà không cần các bất đẳng thức Weyl. Với ma trận $N$ của Mục 6.1, định lý không nói gì, vì $N$ không chéo hóa được.

## Cận lớn đến đâu?

Cận phụ thuộc vào cách chọn $X$. Nếu các trị riêng của $A$ đôi một khác nhau, thì các vectơ riêng được xác định sai khác các thừa số vô hướng, nên ta có thể thay $X$ bằng $XC$ với một ma trận đường chéo khả nghịch $C$. Điều này làm thay đổi $\kappa(X)$. Định lý đúng với mỗi cách chọn như vậy, và cận tốt nhất đến từ $\kappa(XC)$ nhỏ nhất.

::: example ex:pert-kappa-hundred (Một số điều kiện bằng 100)
Đặt
$$ A = \begin{pmatrix} 1 & 9.9 \\ 0 & 2 \end{pmatrix} , \qquad X = \begin{pmatrix} 1 & 9.9 \\ 0 & 1 \end{pmatrix} , \qquad D = \operatorname{diag}(1, 2) . $$
Các cột của $X$ là các vectơ riêng: $Ae_1 = e_1$, và $A(9.9, 1)^{\mathsf T} = (19.8, 2)^{\mathsf T}$. Vậy $A = XDX^{-1}$. Ma trận $X^{\mathsf T}X$ có vết $1 + 9.9^2 + 1 = 100.01$ và định thức $1$. Các trị riêng của nó là $\sigma_1^2$ và $\sigma_2^2$ với $\sigma_1\sigma_2 = 1$, nên $\sigma_1^2 + \sigma_1^{-2} = 100.01$ và $(\sigma_1 - \sigma_1^{-1})^2 = 98.01 = 9.9^2$. Điều này cho $\sigma_1 = 10$ và $\sigma_2 = 0.1$, nên
$$ \lVert X \rVert = 10 , \qquad \lVert X^{-1} \rVert = \frac{1}{\sigma_2} = 10 , \qquad \kappa(X) = 100 . $$
Định lý nói rằng mỗi trị riêng của $A + E$ cách $1$ hoặc $2$ không quá $100\lVert E \rVert$.

Độ dịch chuyển thật sự là bao nhiêu? Lấy $E = \varepsilon e_2e_1^{\mathsf T}$, ma trận có $\varepsilon$ ở góc dưới bên trái. Khi đó $\det(A + E - \lambda I) = (1 - \lambda)(2 - \lambda) - 9.9\varepsilon$, và
$$ \lambda = \frac{3}{2} \pm \sqrt{\frac14 + 9.9\varepsilon} . $$
Với $\varepsilon > 0$ nhỏ, căn bậc hai xấp xỉ $\frac12 + 9.9\varepsilon$, nên các trị riêng dịch chuyển khoảng $9.9\varepsilon$. Với $\varepsilon = 0.003$ chương trình của chúng tôi cho các trị riêng $0.97113$ và $2.02887$, một độ dịch chuyển $0.0289$, so với cận $0.3$. Trong 20000 ma trận ngẫu nhiên $E$ với $\lVert E \rVert = 0.003$, độ dịch chuyển lớn nhất mà chương trình của chúng tôi tìm được là $0.0304$.
:::

Vậy trong ví dụ này cận lớn gấp khoảng mười lần. Độ dịch chuyển thật sự với $E$ nhỏ được quyết định bởi một số khác. Mục 6.8 chỉ ra rằng một trị riêng đơn $\lambda$ với vectơ riêng phải $x$ và vectơ riêng trái $y$ (tức là $y^*A = \lambda y^*$) dịch chuyển khoảng $y^*Ex/(y^*x)$. Theo bất đẳng thức Cauchy-Schwarz, số này nhiều nhất là $\lVert y \rVert\lVert x \rVert\lVert E \rVert/|y^*x|$. Số $\lVert y \rVert\lVert x \rVert/|y^*x|$ được gọi là số điều kiện của trị riêng. Với $\lambda = 1$ ta có $x = e_1$ và $y = (1, -9.9)^{\mathsf T}$, nên số này bằng $\sqrt{1 + 9.9^2} \approx 9.95$. @fig:pert-discs cho thấy cả hai bán kính.

::: figure fig:pert-discs {fig=a17-pert-discs width=0.95}
Ma trận $A$ của @ex:pert-kappa-hundred, với $\varepsilon = 0.003$. Bên trái: các đĩa của Bauer và Fike, với các tâm $1$ và $2$ và bán kính $\kappa(X)\varepsilon = 0.3$. Các chấm xanh dương là các trị riêng của $A + E$ với 400 ma trận ngẫu nhiên $E$ thỏa mãn $\lVert E \rVert = \varepsilon$. Bên phải: các chấm gần $1$, phóng to. Đường tròn nét đứt có bán kính $9.95\varepsilon \approx 0.03$, là bán kính mà số điều kiện của trị riêng cho ở bậc nhất. Các chấm lấp đầy đường tròn nhỏ này, và khoảng cách lớn nhất từ một chấm đến tâm của nó là $0.0303$.
:::

Hai trị riêng của $A + \varepsilon e_2e_1^{\mathsf T}$ là thực với $\varepsilon \ge -1/39.6$. Tại $\varepsilon = -1/39.6$ chúng gặp nhau tại $3/2$, và với $\varepsilon$ nhỏ hơn chúng rời khỏi trục thực. Hai đĩa của định lý gặp nhau khi $100\lVert E \rVert \ge 1/2$. Bản thân định lý không đếm các trị riêng trong một đĩa. Khi hai đĩa còn rời nhau, tính liên tục của các trị riêng dọc theo $A + tE$, $0 \le t \le 1$, đặt một trị riêng vào mỗi đĩa, như trong chứng minh của @cor:pert-matching. Khi các đĩa gặp nhau, lập luận này không còn dùng được.

::: check chk:pert-bauer-fike
1. @thm:pert-bauer-fike nói gì với $n = 1$?
2. Cho $A = \operatorname{diag}(1, 2)$ và $\lVert E \rVert = 0.1$. Các trị riêng của $A + E$ nằm trong tập nào?
3. Vì sao định lý cho cùng một cận với $X$ và với $2X$?
:::
