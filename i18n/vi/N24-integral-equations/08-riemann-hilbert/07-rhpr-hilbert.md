---
title: "Bài toán Hilbert"
source: content/N24-integral-equations/08-riemann-hilbert/07-rhpr-hilbert.md
source_hash: "0f14cdd5"
translator: agent
reviewed_by: ""
---

Cho đến nay, điều kiện trên đường cong nối hai hàm với nhau, mỗi phía một hàm. Bây giờ chỉ có một hàm chỉnh hình $F$ trong hình tròn, và điều kiện nối phần thực với phần ảo của hàm này. Bài toán Dirichlet thuộc loại này: nó cho trước phần thực của $F$ trên đường tròn. Trong mục này, $\Gamma$ là đường tròn đơn vị.

::: definition def:rhpr-hilbert (Bài toán Hilbert) {lean="none: thư viện không có bài toán biên nào cho một hàm chỉnh hình"}
Cho $\lambda \colon \Gamma \to \mathbb{C} \setminus \{0\}$ và $c \colon \Gamma \to \mathbb{R}$ là hai hàm liên tục. Trong **bài toán biên Hilbert**, ta tìm một hàm $F$ liên tục khi $|z| \le 1$, chỉnh hình khi $|z| < 1$, và thỏa mãn
$$ \operatorname{Re} \big( \overline{\lambda(t)} \, F(t) \big) = c(t) \qquad (|t| = 1) . $$ {#eq:rhpr-hilbert}
:::

Với hai số phức $\lambda$ và $F$, số $\operatorname{Re}(\bar\lambda F)$ là tích vô hướng của hai vectơ trong mặt phẳng. Vậy điều kiện này cho trước thành phần của $F(t)$ theo hướng $\lambda(t)$. Với $c = 0$, vectơ $F(t)$ vuông góc với $\lambda(t)$. Với $\lambda = \lambda_1 + i\lambda_2$ và $F = u + iv$, phương trình là $\lambda_1 u + \lambda_2 v = c$. Tích của một nghiệm của bài toán thuần nhất với một số thực là một nghiệm, nhưng tích của nghiệm đó với $i$ nói chung không phải là nghiệm. Vì vậy ta đếm trên trường số thực.

## Dự đoán bằng phép đối xứng

Ta có thể đưa bài toán này về một bài toán của các mục trước. Với một nghiệm $F$, đặt $\Phi(z) = F(z)$ ở phía trong và $\Phi(z) = \overline{F(1/\bar z)}$ ở phía ngoài. Hàm thứ hai chỉnh hình khi $|z| > 1$ và bị chặn ở vô cực, và trên đường tròn $\Phi^- = \overline F$. Phương trình $\bar\lambda F + \lambda \overline F = 2c$ trở thành
$$ \Phi^+ = -\frac{\lambda}{\bar\lambda} \, \Phi^- + \frac{2c}{\bar\lambda} . $$ {#eq:rhpr-reflected}
Chỉ số của hệ số này là $2\kappa$ với $\kappa = \operatorname{wind} \lambda$. Theo @thm:rhpr-homogeneous, bài toán thuần nhất có $2\kappa + 1$ hằng số phức khi $\kappa \ge 0$. Nhưng chỉ các nghiệm có $\Phi = \Phi_*$ mới đến từ một hàm $F$, trong đó $\Phi_*(z) = \overline{\Phi(1/\bar z)}$. Nếu $\Phi$ là một nghiệm, thì $\Phi_*$ cũng là một nghiệm. Ta có $(\Phi_*)_* = \Phi$ và $(i\Phi)_* = -i\Phi_*$. Vậy với $c = 0$, mỗi nghiệm viết được theo đúng một cách dưới dạng $\Phi_1 + i\Phi_2$ với $\Phi_1$ và $\Phi_2$ đối xứng. Do đó các nghiệm đối xứng chiếm một nửa số chiều thực. Ta dự đoán có $2\kappa + 1$ hằng số thực. Với $\kappa < 0$, ta dự đoán có $-2\kappa - 1$ điều kiện thực, thay vì chừng ấy điều kiện phức.

Định lý dưới đây xác nhận cả hai số. Ta chứng minh trực tiếp, vì chứng minh trực tiếp cho các nghiệm tường minh.

## Định lý

Cho $0 < \alpha < 1$, $\lambda \in C^\alpha(\Gamma)$ và $\kappa = \operatorname{wind} \lambda$. Theo @prop:rhpr-index, có một hàm thực $\omega \in C^\alpha(\Gamma)$ sao cho
$$ \lambda(t) = t^\kappa \, |\lambda(t)| \, e^{i\omega(t)} . $$ {#eq:rhpr-omega}
Với một hàm thực $w \in C^\alpha(\Gamma)$ có các hệ số Fourier $\hat w_k$, đặt
$$ (Hw)(z) = \hat w_0 + 2 \sum_{k=1}^\infty \hat w_k z^k \qquad (|z| < 1) . $$ {#eq:rhpr-schwarz}
Theo @eq:plem-circle, hàm này là $2(Cw)(z) - \hat w_0$. Theo @thm:plem-privalov, nó có một mở rộng liên tục Hölder trên $|z| \le 1$. Trên đường tròn, $\operatorname{Re} Hw = w$, vì $\hat w_{-k} = \overline{\hat w_k}$. Cuối cùng, đặt
$$ q = iH\omega , \qquad c_1(t) = \frac{c(t)}{|\lambda(t)|} \, e^{-\operatorname{Re} q(t)} , \qquad K = Hc_1 . $$ {#eq:rhpr-hilbert-data}
Vậy $\operatorname{Im} q = \omega$ trên đường tròn.

::: theorem thm:rhpr-hilbert (Bài toán Hilbert) {lean="none: dựa trên thm:plem-privalov, mà thư viện không có"}
Cho $0 < \alpha < 1$, $\lambda, c \in C^\alpha(\Gamma)$, $\lambda(t) \ne 0$ với mọi $t$, $c$ nhận giá trị thực, và $\kappa = \operatorname{wind} \lambda$.

1. Nếu $\kappa \ge 0$, thì có nghiệm với mỗi $c$. Các nghiệm là
$$ F(z) = e^{q(z)} \Big( z^\kappa K(z) + \sum_{k=0}^{2\kappa} h_k z^k \Big) \qquad \text{với} \quad h_{2\kappa - k} = -\overline{h_k} \quad (0 \le k \le 2\kappa) . $$ {#eq:rhpr-hilbert-solution}
Chúng có $2\kappa + 1$ tham số thực tự do.
2. Nếu $\kappa < 0$, thì có nghiệm khi và chỉ khi
$$ \int_0^{2\pi} c_1(e^{i\theta}) \, e^{-ik\theta} \, d\theta = 0 \qquad (k = 0, 1, \ldots, -\kappa - 1) . $$ {#eq:rhpr-hilbert-conditions}
Đây là $-2\kappa - 1$ điều kiện thực độc lập. Khi đó $F(z) = z^\kappa e^{q(z)} K(z)$ là nghiệm duy nhất.
:::

Kế hoạch chứng minh: nhân tử $e^q$ khử $\omega$ và $|\lambda|$, nên từ $\lambda$ chỉ còn lại $t^\kappa$. Sau đó ta so sánh các hệ số Fourier.

::: proof
*Đưa về bài toán đơn giản hơn.* Viết $F = e^q V$. Đây là một tương ứng một-một giữa các hàm $F$ và $V$ liên tục khi $|z| \le 1$ và chỉnh hình ở phía trong. Trên đường tròn, $\overline{\lambda} = t^{-\kappa} |\lambda| e^{-i\omega}$ và $e^q = e^{\operatorname{Re} q} e^{i\omega}$. Vậy $\bar\lambda F = |\lambda| e^{\operatorname{Re} q} \, t^{-\kappa} V$, và @eq:rhpr-hilbert tương đương với
$$ \operatorname{Re} \big( t^{-\kappa} V(t) \big) = c_1(t) \qquad (|t| = 1) . $$ {#eq:rhpr-hilbert-reduced}

*Bài toán thuần nhất.* Cho $c_1 = 0$ và $V(z) = \sum_{k \ge 0} h_k z^k$, và đặt $h_k = 0$ với $k < 0$. Vì $V$ liên tục khi $|z| \le 1$, các số $h_k$ là các hệ số Fourier của $V$ trên đường tròn: ta lấy tích phân trên $|z| = r$ rồi cho $r \to 1$. Hàm $t^{-\kappa} V$ có hệ số của $t^n$ là $h_{\kappa + n}$, và hàm liên hợp của nó có hệ số của $t^n$ là $\overline{h_{\kappa - n}}$. Vậy @eq:rhpr-hilbert-reduced nói rằng $h_{\kappa + n} + \overline{h_{\kappa - n}} = 0$ với mọi $n \in \mathbb{Z}$, tức là
$$ h_{2\kappa - k} = -\overline{h_k} \qquad (k \in \mathbb{Z}) . $$ {#eq:rhpr-symmetry}
Với $k > 2\kappa$, vế trái bằng 0, nên $h_k = 0$. Nếu $\kappa < 0$, thì đó là mọi $k \ge 0$, và $V = 0$. Nếu $\kappa \ge 0$, thì $V$ là một đa thức bậc không quá $2\kappa$. Ta có thể chọn $h_0, \ldots, h_{\kappa - 1}$ trong $\mathbb{C}$ và $h_\kappa$ trong $i\mathbb{R}$, và các hệ số còn lại được suy ra. Đây là $2\kappa + 1$ tham số thực. Ngược lại, mỗi đa thức như vậy là một nghiệm của bài toán thuần nhất.

*Trường hợp $\kappa \ge 0$.* Hàm $V = z^\kappa K$ thỏa mãn @eq:rhpr-hilbert-reduced, vì $\operatorname{Re} K = c_1$ trên đường tròn. Từ đó suy ra phần 1.

*Trường hợp $\kappa < 0$.* Cho $V$ là một nghiệm và $W(z) = z^{-\kappa} V(z)$. Khi đó $W$ chỉnh hình ở phía trong, có một không điểm cấp ít nhất $-\kappa$ tại 0, và $\operatorname{Re} W = c_1$ trên đường tròn. Theo trường hợp thuần nhất với chỉ số 0, $W = K + i\beta$ với một số thực $\beta$. Hệ số của $z^0$ là $\hat c_0 + i\beta$ với số thực $\hat c_0 = \frac{1}{2\pi} \int_0^{2\pi} c_1 \, d\theta$. Hệ số này chỉ bằng 0 nếu $\hat c_0 = 0$ và $\beta = 0$. Các hệ số của $z^k$ với $1 \le k \le -\kappa - 1$ là $2\hat c_k$, và chúng phải bằng 0. Vậy các điều kiện @eq:rhpr-hilbert-conditions là cần. Nếu chúng đúng, thì $V = z^\kappa K$ chỉnh hình ở phía trong và là một nghiệm của bài toán.

Điều kiện ứng với $k = 0$ là một điều kiện thực, và mỗi điều kiện còn lại là hai điều kiện thực. Tổng là $1 + 2(-\kappa - 1) = -2\kappa - 1$. Các điều kiện này độc lập, vì $c_1$ có thể là một đa thức lượng giác thực bất kỳ.
:::

Với $\kappa = 0$ và $\lambda = 1$, ta có $q = 0$ và $F = Hc + ia$ với $a \in \mathbb{R}$. Đây là bài toán Dirichlet cho phần thực của $F$, và tham số tự do là hằng số trong hàm liên hợp.

::: example ex:rhpr-hilbert (Trường vectơ dọc theo đường tròn)
Cho $\lambda(t) = t$ và $c = 0$. Khi đó $\kappa = 1$, $q = 0$, và các nghiệm là các đa thức có $h_2 = -\overline{h_0}$ và $h_1 \in i\mathbb{R}$:
$$ F(z) = b + iaz - \bar b z^2 \qquad (a \in \mathbb{R}, \; b \in \mathbb{C}) . $$ {#eq:rhpr-tangent}
Có ba tham số thực. Thật vậy, $\operatorname{Re}(\bar t F(t)) = \operatorname{Re}(b \bar t + ia - \bar b t) = 0$. Hướng $\lambda(t) = t$ là hướng của bán kính, nên vectơ $F(t)$ tiếp xúc với đường tròn (@fig:rhpr-hilbert). Nếu một điểm chuyển động với vận tốc $F(z)$, thì điểm đó ở lại trong hình tròn. Số 3 cũng là số tham số thực trong @thm:conf-disc-automorphisms.
:::

::: figure fig:rhpr-hilbert {fig=n24-rhpr-hilbert width=0.95}
Bên trái: hướng $\lambda(t) = t$ tại 16 điểm của đường tròn, và tại cùng các điểm đó là các vectơ $F(t)$ của nghiệm $F(z) = 1 - z^2$ của bài toán thuần nhất. Các vectơ này vuông góc với $\lambda(t)$ và bằng 0 tại $\pm 1$. Bên phải: trường $F$ trong hình tròn. Mọi vectơ được vẽ với một phần ba độ dài của chúng ở hình bên trái và một phần sáu ở hình bên phải.
:::

## Đạo hàm theo phương xiên

Cho $u$ là một hàm điều hòa trong hình tròn, và cho $\ell(t)$ là một hướng, $|\ell(t)| = 1$, tại mỗi điểm của đường tròn. *Bài toán đạo hàm theo phương xiên* cho trước đạo hàm của $u$ theo hướng $\ell$ trên đường tròn. Hàm $F = u_x - iu_y$ chỉnh hình, và
$$ \frac{\partial u}{\partial \ell} = \ell_1 u_x + \ell_2 u_y = \operatorname{Re}(\ell F) . $$ {#eq:rhpr-oblique}
Đây là bài toán Hilbert với $\lambda = \bar\ell$. Vậy $\kappa = -\operatorname{wind} \ell$. Nếu ta biết $F$, thì $u$ là phần thực của một nguyên hàm của $F$, và có thêm một hằng số thực tự do. Ta xét các hàm $u$ có các đạo hàm cấp một liên tục đến tận đường tròn, và dữ kiện liên tục Hölder.

- Với một hướng $\ell$ cố định, chỉ số bằng 0, và có nghiệm với mỗi $c$. Nghiệm chứa 2 hằng số thực tự do.
- Với hướng pháp tuyến $\ell(t) = t$, chỉ số bằng $-1$. Có một điều kiện thực, $\int_0^{2\pi} c \, d\theta = 0$, và $u$ là duy nhất, sai khác một hằng số cộng. Đây là bài toán Neumann như trong @thm:layr-neumann.
- Với $\ell(t) = \bar t$, chỉ số bằng 1. Có nghiệm với mỗi $c$, và nghiệm chứa 4 hằng số thực tự do.

Phương trình $\Delta u = 0$ giống nhau trong ba trường hợp. Điều kiện trên biên quyết định bài toán có quá nhiều hay quá ít nghiệm. Một toán tử loại này có chỉ số phụ thuộc vào số vòng quay của một trường vectơ trên biên.

::: check chk:rhpr-hilbert
1. Tìm mọi hàm $F$ có $\operatorname{Re} F(t) = \operatorname{Re} t^2$ trên đường tròn.
2. Bài toán thuần nhất với $\lambda(t) = t^2$ có bao nhiêu tham số thực? Hãy viết các tham số đó ra.
3. Hướng $\ell(t) = t^2$ quay hai vòng. Trong bài toán đạo hàm theo phương xiên, $c$ phải thỏa mãn bao nhiêu điều kiện?
:::
