---
title: "Lời giải"
source: content/N24-integral-equations/05-boundary-integral-equations/solutions.md
source_hash: "3a7fb24d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:layr-opening
1. Hai tham số là 0 và $\pi$, và $\cos(t_i + t_j)$ bằng 1 với $i = j$ và bằng $-1$ với $i \ne j$. Vậy hệ gồm phương trình $-\frac12 \varphi_0 - \frac12 \varphi_0 - \frac18 \varphi_1 = 1$ và phương trình có được khi đổi chỗ $\varphi_0$ và $\varphi_1$. Do tính đối xứng, $\varphi_0 = \varphi_1 = -\frac89$. Với $x = 0$ và $y = (\pm 2, 0)$, tích của nhân với $|\gamma'|$ là $\frac{-2}{2\pi \cdot 4} = -\frac{1}{4\pi}$, và trọng số là $\pi$. Vậy $u(0) = 2 \cdot \big( -\frac14 \big) \cdot \big( -\frac89 \big) = \frac49$. Giá trị đúng là 1.
2. Nhân Poisson với $\rho = \frac13$ là $\frac{1 - \rho^2}{1 - 2\rho \cos\theta + \rho^2} = \frac{4}{5 - 3\cos\theta}$, và tích phân của nhân này trên một chu kỳ là $2\pi$. Vậy tích phân ở đây là $\frac{2\pi}{4} = \frac\pi2$. Với $\varphi$ là hằng, phương trình là $-\frac12 \varphi - \frac1\pi \cdot \frac\pi2 \, \varphi = 1$, nên $\varphi = -1$.
3. Dấu của nhân là dấu của $(x - y) \cdot n(y)$. Dấu này dương với mọi $x$ nằm ở phía ngoài của tiếp tuyến tại $y$. Ở bên trong đường tròn và tại mọi điểm khác của đường tròn, nhân âm.
:::

::: answer chk:layr-green
1. Trên đường tròn đơn vị, $n(y) = y$, nên $\partial_n u = y_1$ và $u = y_1$. Tại $x = 0$, ta có $\Phi(-y) = 0$ và $\frac{\partial\Phi(x - y)}{\partial n(y)} = \frac{(0 - y) \cdot y}{2\pi} = -\frac{1}{2\pi}$. Vế trái là $\frac{1}{2\pi} \int_\Gamma y_1 \, ds = 0$, và $u(0) = 0$.
2. Câu trả lời là “không”. Theo @thm:layr-representation, $\int_\Gamma \partial_n u \, ds = 0$. Nói bằng lời: nếu nhiệt chảy ra ngoài qua mỗi điểm của biên, thì miền không thể giữ nguyên nhiệt độ.
3. Giá trị là $-\frac{\alpha}{2\pi}$, vì từ $x$, ta nhìn đường cong dưới góc $\alpha$.
:::

::: answer chk:layr-double
1. Bước nhảy là $\varphi = 3 - 1 = 2$, và $K\varphi$ là trung bình $\frac{1 + 3}{2} = 2$.
2. Vectơ $x - y$ trực giao với $n(y)$, nên $k(x, y) = 0$. Trên đường chéo, giá trị cũng bằng 0, vì $\kappa = 0$.
3. Với $x$ gần $x_0$, nhân lớn tại các điểm $y$ gần $x_0$. Ở đó $\varphi(y) - \varphi(x_0)$ nhỏ, nên tích của chúng vẫn trong tầm kiểm soát. Còn hiệu $\varphi(y) - \varphi(y_0)$ thì không nhỏ ở gần $x_0$.
:::

::: answer chk:layr-single
1. Ở đây $K'1 = -\frac12$. Từ phía trong, $K'1 + \frac12 = 0$, là đạo hàm của 0. Từ phía ngoài, $K'1 - \frac12 = -1$, và đạo hàm của $-\log r$ tại $r = 1$ là $-1$.
2. Vế trái là $\int_1^\infty \frac{1}{r^2} \, 2\pi r \, dr = \infty$. Vế phải bằng 0, vì $v = 0$ trên đường tròn. Bổ đề đòi hỏi $|v(x)| \le \frac{A}{|x|}$, và $\log|x|$ không thỏa mãn điều kiện này. Tích phân trên đường tròn lớn là $2\pi \log R$, và không tiến tới 0.
3. Câu trả lời là “không”. Hiệu của hai đạo hàm theo pháp tuyến, từ phía trong trừ từ phía ngoài, là $\psi$ với thế vị thứ nhất và là $\chi$ với thế vị thứ hai. Vậy $\psi = \chi$.
:::

::: answer chk:layr-dirichlet
1. Vì $K1 = -\frac12$, hằng số $\varphi = -c$ thỏa mãn $(K - \frac12)\varphi = \frac12 c + \frac12 c = c$. Khi đó $u = D\varphi = -c \cdot (-1) = c$ theo bổ đề Gauss.
2. Trung bình của $f$ bằng 0, nên $\varphi = -2f = -2\cos 2\theta$.
3. Nhân $k$ là thực. Vậy phần ảo của $\varphi$ là một nghiệm của $(K - \frac12)\eta = 0$, và bằng 0 theo định lý. Tương tự, liên hợp phức của $\varphi$ là nghiệm của cùng phương trình ấy.
:::

::: answer chk:layr-neumann
1. Trên đường tròn đơn vị, $K' \cos\theta = 0$. Vậy $\psi = 2\cos\theta$, và theo @ex:layr-single-circle, $S_0\psi = r\cos\theta = x_1$ ở bên trong. Mọi nghiệm có dạng $x_1 + c$.
2. Hàm $1 + \frac{\cos\theta}{r}$ bị chặn và điều hòa với $r > 1$ và có các giá trị biên $f$. Giới hạn của hàm này là 1. Đó là trung bình của $f$, vì $\psi_0 = \frac{1}{2\pi}$ trên đường tròn đơn vị.
3. Vì $K'1 = -\frac12$, nghiệm là $\psi = -1$. Ở miền ngoài, $S_0\psi = \log|x|$, và đạo hàm theo pháp tuyến của hàm này là 1. Hàm này không bị chặn, vì $\int_\Gamma g \, ds = 2\pi \ne 0$.
:::

::: answer chk:layr-capacity
1. Ta có $c(\Gamma) = e^{-2\pi \cdot .1} = e^{-.6283} = .5335$. Vì $V \ne 0$, không có mật độ nào như vậy, theo phần 4 của @thm:layr-equilibrium.
2. Giới hạn là $\int_\Gamma f \psi_0 \, ds$, một trung bình của $f$ với trọng số dương. Vậy giới hạn thuộc $[1, 3]$. Giới hạn bằng 1 chỉ với $f = 1$ và bằng 3 chỉ với $f = 3$, vì $\psi_0 > 0$ tại mọi điểm. Mọi giá trị ở giữa đều có thể đạt được, chẳng hạn với các hằng số.
3. Với $c(\Gamma) \ne 1$, ta có $V \ne 0$, và $\psi = \frac{\psi_0}{V}$ có thế vị bằng 1 trên $\Gamma$. Tổng điện tích của mật độ này là $\frac1V$.
:::

::: answer chk:layr-neumann-poincare
1. Ở đây $q = \frac{3 - 1}{3 + 1} = \frac12$. Ba trị riêng ấy là $-\frac12$, $-\frac14$ và $\frac14$. Trong mỗi bước, sai số được nhân với thừa số $q_\Gamma = 2 \cdot \frac14 = \frac12$.
2. Chỉ có số hạng với $j = 0$, vì $K$ biến các hàm có trung bình 0 thành 0. Vậy $\varphi = -m(f) - 2(f - m(f)) = -2f + m(f)$, như trong @ex:layr-disc-poisson.
3. Chứng minh dùng điều này cho công thức thứ hai của @eq:layr-energy-single. Với một tổng điện tích khác 0, thế vị tăng như $\log|x|$, năng lượng ở miền ngoài là vô hạn, và công thức sai. Hàm $\psi_0$ là một trường hợp như vậy, với $\lambda = -\frac12$.
:::

::: answer chk:layr-surfaces
1. Do tính đối xứng, ta thử một hằng số $\varphi$. Khi đó $(K + \frac12)\varphi = 0$, và $\Phi(x) \int_\Gamma \varphi \, d\sigma = \frac{1}{4\pi} \cdot 4\pi\varphi = \varphi$ trên mặt cầu đơn vị. Vậy $\varphi = 1$. Ở miền ngoài, $D1 = 0$, và $u = \frac{1}{|x|}$.
2. Đó là bước 1, bước chỉ ra rằng tổng điện tích bằng 0. Trong không gian, $S_0\psi$ tiến tới 0 ở vô cực với mỗi $\psi$, nên ta có thể dùng ngay phần 4 của @lem:layr-surface-tube.
3. Ta có $K1 = -\frac{\alpha}{2\pi} = -\frac34$. Theo @eq:layr-corner-operator và các bước nhảy ở đó, giới hạn từ phía trong bị trừ đi $1 - \frac34 = \frac14$ của $\varphi$, và giới hạn từ phía ngoài được cộng thêm $\frac34$ của $\varphi$. Bước nhảy vẫn là $\varphi$.
:::

## Bài tập

::: solution exr:layr-gauss-circle
**Phần 1.** Ở đây $n(y) = y$, nên $(x - y) \cdot n(y) = \rho\cos\theta - 1$ và $|x - y|^2 = 1 - 2\rho\cos\theta + \rho^2$. Biểu thức trong ngoặc ở vế phải của khẳng định là $\frac{2 - 2\rho\cos\theta}{1 - 2\rho\cos\theta + \rho^2}$. Nhân với $-\frac{1}{4\pi}$, ta được $\frac{\rho\cos\theta - 1}{2\pi |x - y|^2}$.

**Phần 2.** Đặt $P_\rho(\theta) = \frac{1 - \rho^2}{1 - 2\rho\cos\theta + \rho^2}$. Với $\rho < 1$, trung bình của $P_\rho$ trên một chu kỳ bằng 1, nên $\int_0^{2\pi} P_\rho \, d\theta = 2\pi$. Tích phân trong bổ đề là $-\frac{1}{4\pi} (2\pi + 2\pi) = -1$. Với $\rho = 1$, số hạng thứ hai bằng 0 với $y \ne x$, và tích phân là $-\frac{1}{4\pi} \cdot 2\pi = -\frac12$. Với $\rho > 1$, ta chia tử số và mẫu số cho $\rho^2$. Ta được $P_\rho = -P_{1/\rho}$, và tích phân là $-\frac{1}{4\pi} (2\pi - 2\pi) = 0$. Một phép quay đưa mỗi điểm $x$ đến một điểm $(\rho, 0)$, còn đường tròn và tích phân đều không thay đổi.
:::

::: solution exr:layr-double-cosine
**Phần 1.** Nhân của $K$ là hằng số $-\frac{1}{4\pi}$, nên $K\varphi = 0$. Theo @eq:layr-double-jump, các giá trị biên của $D\varphi$ là $-\frac12\cos\theta$ từ phía trong và $\frac12\cos\theta$ từ phía ngoài. Hàm $-\frac12 r\cos\theta = -\frac{x_1}{2}$ điều hòa ở miền trong và có các giá trị biên thứ nhất, nên bằng $D\varphi$ ở đó, theo @cor:harm-uniqueness. Ở miền ngoài, $\frac{\cos\theta}{2r}$ bị chặn, điều hòa và có các giá trị biên thứ hai, và $D\varphi$ cũng bị chặn. Theo tính duy nhất trong @thm:layr-exterior,
$$ D\varphi = -\tfrac12 \, r\cos\theta \quad (r < 1) , \qquad D\varphi = \frac{\cos\theta}{2r} \quad (r > 1) . $$

**Phần 2.** Đạo hàm theo $r$ tại $r = 1$ là $-\frac12\cos\theta$ từ phía trong và $-\frac12\cos\theta$ từ phía ngoài. Hàm có bước nhảy, còn đạo hàm theo pháp tuyến của hàm thì không. Với $S_0\psi$ thì ngược lại.
:::

::: solution exr:layr-circle-kernel
**Phần 1.** Một cung có độ dài $\ell$ có góc ở tâm $\frac{\ell}{r}$, và từ mỗi điểm $x$ khác của đường tròn, ta nhìn cung ấy dưới góc $\frac{\ell}{2r}$. Theo @eq:layr-angle, tích phân của $k(x, y)$ trên cung này là $-\frac{1}{2\pi} \cdot \frac{\ell}{2r} = -\frac{\ell}{4\pi r}$. Công thức này đúng với mỗi cung không chứa $x$. Vậy hàm liên tục $k(x, \cdot)$ là hằng số $-\frac{1}{4\pi r}$.

**Phần 2.** Các trọng số là $\frac{2\pi r}{N}$, nên $a_{ij} = -\frac{1}{2N} - \frac12 \delta_{ij}$. Gọi $\bar\varphi$ và $\bar f$ là trung bình của $N$ số tương ứng. Hệ phương trình là $-\frac12\bar\varphi - \frac12\varphi_i = f_i$. Lấy trung bình của mọi phương trình, ta được $-\bar\varphi = \bar f$. Vậy
$$ \varphi_i = -2f_i + \bar f . $$
Đây là công thức của @ex:layr-disc-poisson với một tổng thay cho tích phân.
:::

::: solution exr:layr-single-constant
**Phần 1.** Vì $K1 = -\frac12$ và $K' = K$ trên một đường tròn, $\partial_n^{\mathrm{in}} S_0 1 = 0$. Vậy $S_0 1$ là hằng ở miền trong, theo @lem:layr-parallel. Giá trị của hàm này tại 0 là $2\pi r \cdot \frac{1}{2\pi} \log\frac1r = -r\log r$. Ở miền ngoài, $S_0 1$ không thay đổi qua các phép quay. Một hàm điều hòa chỉ phụ thuộc vào $|x|$ có dạng $a + b\log|x|$. Theo @eq:layr-single-infinity, $b = -\frac{1}{2\pi} \cdot 2\pi r = -r$ và $a = 0$. Vậy
$$ S_0 1(x) = -r\log r \quad (|x| \le r) , \qquad S_0 1(x) = -r\log|x| \quad (|x| \ge r) . $$
Hai công thức trùng nhau trên $\Gamma$.

**Phần 2.** Chỉ với $r = 1$. Đây là trường hợp $c(\Gamma) = 1$ của @pit:layr-capacity-one.

**Phần 3.** Đạo hàm theo pháp tuyến bằng 0 từ phía trong và bằng $-r \cdot \frac1r = -1$ từ phía ngoài. Bước nhảy là $-1 = -\psi$.
:::

::: solution exr:layr-graph
**Phần 1.** Pháp tuyến hướng lên trên, ra khỏi $\Omega$, là $n(y) = \frac{(-q'(t), 1)}{\sqrt{1 + q'(t)^2}}$. Vậy
$$ (x - y) \cdot n(y) \, \sqrt{1 + q'(t)^2} = -q'(t)(s - t) + q(s) - q(t) . $$
Ta chia cho $2\pi|x - y|^2 = 2\pi \big( (s - t)^2 + (q(s) - q(t))^2 \big)$.

**Phần 2.** Theo công thức Taylor tại $t$, tử số bằng $\frac12 q''(t)(s - t)^2$, sai khác một số hạng $o((s - t)^2)$. Tổng ở mẫu số bằng $(1 + q'(t)^2)(s - t)^2$, sai khác một số hạng như vậy. Vậy giới hạn là
$$ \frac{q''(t)}{4\pi \, (1 + q'(t)^2)} . $$
Ta chia cho $\sqrt{1 + q'^2}$ và được $k(x, x) = \frac{q''}{4\pi(1 + q'^2)^{3/2}}$. Độ cong của đồ thị có môđun $\frac{|q''|}{(1 + q'^2)^{3/2}}$. Với $q'' < 0$, miền phía dưới đồ thị cong như một hình tròn tại điểm cao nhất của nó, nên $\kappa > 0$. Do đó $\kappa = -\frac{q''}{(1 + q'^2)^{3/2}}$, và giới hạn phù hợp với $-\frac{\kappa}{4\pi}$.

**Phần 3.** Tử số là $s^2 - t^2 - 2t(s - t) = (s - t)^2$, và $q(s) - q(t) = (s - t)(s + t)$. Thừa số $(s - t)^2$ được giản ước, và hàm cần tìm là
$$ \frac{1}{2\pi \, \big( 1 + (s + t)^2 \big)} . $$
Hàm này trơn với mọi $s$ và $t$. Ở đây đường cong $q$ là một parabol. Trên một elip, nhân cũng là một hàm của $s + t$.
:::

::: solution exr:layr-limit-infinity
**Phần 1.** Cho $\Gamma$ là đường tròn $|x| = R$ với $R > \rho$. Hàm $v$ bị chặn, điều hòa với $|x| > R$ và liên tục với $|x| \ge R$. Theo @thm:layr-exterior, chỉ có một hàm như vậy với các giá trị này trên $\Gamma$, nên $v = D\varphi + c$ với một mật độ $\varphi \in C(\Gamma)$ và $c = \int_\Gamma \varphi \, ds$. Hai cận là @eq:layr-double-decay.

**Phần 2.** Theo @eq:layr-exterior-limit, $c = \int_\Gamma v\psi_0 \, ds$, và $\psi_0 = \frac{1}{2\pi R}$ trên đường tròn, theo @ex:layr-capacity-disc.

**Phần 3.** Hàm $\log|x|$ là một ví dụ. Hàm này có giới hạn $\infty$, không có giới hạn hữu hạn, và $\frac{\log|x|}{|x|} \to 0$.
:::

::: solution exr:layr-total-charge
**Phần 1.** Chia công thức thứ nhất của @eq:layr-single-infinity cho $\log|x|$. Số hạng $O(\frac{1}{|x|})$ biến mất khi qua giới hạn.

**Phần 2.** Theo @prop:green-flux-form cho miền nằm giữa hai đường tròn, tích phân là như nhau với mọi $R$ sao cho $\Gamma$ nằm bên trong đường tròn, vì $\operatorname{div} \nabla S_0\psi = 0$ bên ngoài $\Gamma$. Theo công thức thứ hai của @eq:layr-single-infinity, $\nabla S_0\psi \cdot \frac xR = -\frac{Q}{2\pi R} + O(R^{-2})$ trên đường tròn. Vậy tích phân là $-Q + O(R^{-1})$. Vì tích phân không phụ thuộc vào $R$, giá trị của tích phân là $-Q$.

**Phần 3.** Cho $|y| \le \rho$ trên $\Gamma$ và $|x| \ge 2\rho$. Công thức Taylor theo $y$ cho $\Phi(x - y) = \Phi(x) - y \cdot \nabla\Phi(x) + \eta$. Ở đây $\eta$ có môđun không vượt quá $\frac12|y|^2$ nhân với giá trị lớn nhất của các đạo hàm cấp hai của $\Phi$ trên đoạn thẳng từ $x$ đến $x - y$. Các đạo hàm này không vượt quá $\frac{1}{2\pi|z|^2}$ tại $z$, và $|z| \ge \frac12|x|$. Vậy $|\eta| \le \frac{\rho^2}{\pi|x|^2}$. Nhân với $\psi(y)$ và lấy tích phân. Số hạng thứ nhất là $\Phi(x) Q = 0$. Số hạng thứ hai là $-p \cdot \nabla\Phi(x) = \frac{p \cdot x}{2\pi|x|^2}$.

Với $\psi = \cos\theta$ trên đường tròn đơn vị, $p = \int_0^{2\pi} (\cos\theta, \sin\theta)\cos\theta \, d\theta = (\pi, 0)$. Số hạng chính là $\frac{x_1}{2|x|^2} = \frac{\cos\theta}{2r}$. Theo @ex:layr-single-circle, đây chính là thế vị chính xác.
:::

::: solution exr:layr-circle-fourier
**Phần 1.** Nhân của $K$ là $-\frac{1}{4\pi r}$. Vậy $K1 = -\frac12$ và $Ke^{in\theta} = 0$ với $n \ne 0$. Gọi $d_n$ là các hệ số Fourier của $\varphi$. Các hệ số của $(K - \frac12)\varphi$ là $-d_0$ với $n = 0$ và $-\frac12 d_n$ với $n \ne 0$. Vậy $d_0 = -c_0$ và $d_n = -2c_n$. Chuỗi $\sum |d_n|$ hội tụ, và nghiệm là $\varphi = -c_0 - 2\sum_{n \ne 0} c_n e^{in\theta} = c_0 - 2f$.

**Phần 2.** Từ phía trong, các giá trị biên của $De^{in\theta}$ là $Ke^{in\theta} - \frac12 e^{in\theta} = -\frac12 e^{in\theta}$. Hàm $\rho^{|n|}e^{in\theta}$ là $z^n$ hoặc $\bar z^{|n|}$ với $z = \rho e^{i\theta}$, nên điều hòa. Khẳng định suy ra từ @cor:harm-uniqueness. Chuỗi của $\varphi$ hội tụ đều trên $\Gamma$, nên ta có thể áp dụng $D$ cho từng số hạng tại một điểm $x$ cố định. Với $D1 = -1$, ta được
$$ u = D\varphi = \sum_{n \in \mathbb{Z}} c_n \Big( \frac\rho r \Big)^{|n|} e^{in\theta} . $$

**Phần 3.** Trên một đường tròn, $K' = K$. Phương trình $(K' + \frac12)\psi = f$ cho $\frac12 d_n = c_n$ với $n \ne 0$, còn $d_0$ tùy ý. Ta lấy $d_0 = 0$, nên $\psi = 2f$. Với $n \ne 0$, hàm $\frac{r}{2|n|} \big( \frac\rho r \big)^{|n|} e^{in\theta}$ điều hòa, bằng 0 tại tâm, và đạo hàm theo pháp tuyến của hàm này trên $\Gamma$ là $\frac12 e^{in\theta}$. Hàm $S_0e^{in\theta}$ có cùng đạo hàm theo pháp tuyến $K'e^{in\theta} + \frac12 e^{in\theta}$ từ phía trong, nên hai hàm sai khác nhau một hằng số. Giá trị của $S_0e^{in\theta}$ tại tâm là $\frac{1}{2\pi}\log\frac1r \int_\Gamma e^{in\theta} \, ds = 0$. Vậy hai hàm bằng nhau trong $\Omega$. Mọi nghiệm của bài toán Neumann là
$$ u = \sum_{n \ne 0} \frac{r}{|n|} \, c_n \Big( \frac\rho r \Big)^{|n|} e^{in\theta} + c . $$
:::

::: solution exr:layr-outer-representation
**Phần 1.** Đặt $G(y) = \Phi(x - y)\nabla u(y) - u(y)\nabla_y\Phi(x - y)$, như trong chứng minh của @thm:layr-representation. Cho $s > 0$ nhỏ và $R$ lớn. Ta dùng @prop:green-flux-form cho miền nằm giữa $\Gamma_s$ và đường tròn $|y| = R$.

Trước hết cho $x \in \Omega'$. Ta bỏ khỏi miền này một hình tròn nhỏ quanh $x$. Chứng minh của @thm:layr-representation cho thấy thông lượng của $G$ ra khỏi hình tròn này là $u(x)$. Trong phần còn lại, độ phân kỳ của $G$ bằng 0. Vậy thông lượng của $G$ ra ngoài qua $|y| = R$ bằng thông lượng qua $\Gamma_s$ theo hướng $n$, cộng với $u(x)$.

Trên đường tròn lớn, $u = c + O(\frac1R)$ và $|\nabla u| = O(R^{-2})$. Số hạng thứ nhất của $G$ cho nhiều nhất một hằng số nhân với $R \cdot \log R \cdot R^{-2}$, và đại lượng này tiến tới 0. Với số hạng thứ hai, bổ đề Gauss cho đường tròn nói rằng $\int_{|y| = R} \frac{\partial\Phi(x - y)}{\partial n(y)} \, ds(y) = -1$. Ở đó nhân là $O(\frac1R)$. Vậy số hạng thứ hai cho $c + O(\frac1R)$. Qua các giới hạn $R \to \infty$ và $s \to 0$, ta được
$$ c = \int_\Gamma \Big( \Phi(x - y) \, \partial_n u(y) - u(y) \, \frac{\partial\Phi(x - y)}{\partial n(y)} \Big) \, ds(y) + u(x) . $$
Đây là khẳng định cần chứng minh. Với $x \in \Omega$, không có hình tròn nào phải bỏ đi, và không có số hạng $u(x)$.

**Phần 2.** Cho $x \in \Omega$. Theo @thm:layr-representation, $w(x) = \int_\Gamma \big( \Phi \, \partial_n^{\mathrm{in}} w - w \, \frac{\partial\Phi}{\partial n} \big) \, ds$. Theo phần 1 với $c = 0$, ta có $0 = \int_\Gamma \big( u \, \frac{\partial\Phi}{\partial n} - \Phi \, \partial_n^{\mathrm{ex}} u \big) \, ds$. Ta cộng hai công thức. Vì $u = w$ trên $\Gamma$, các số hạng chứa $\frac{\partial\Phi}{\partial n}$ triệt tiêu, và $w(x) = S_0\psi(x)$. Với $x \in \Omega'$, vế trái của hai công thức là 0 và $u(x)$, và tổng là $u(x) = S_0\psi(x)$. Trên $\Gamma$, khẳng định suy ra từ tính liên tục.
:::

::: solution exr:layr-ellipse-operator
**Phần 1.** Đặt $z = \zeta + \frac q\zeta$. Khi đó $P_1(z) = z$. Từ $\zeta^2 + \frac{q^2}{\zeta^2} = z^2 - 2q$, ta được $P_2(z) = z^2 - 2q$. Với $n \ge 1$, và với $P_0 = 2$,
$$ z \Big( \zeta^n + \frac{q^n}{\zeta^n} \Big) = \zeta^{n+1} + \frac{q^{n+1}}{\zeta^{n+1}} + q \Big( \zeta^{n-1} + \frac{q^{n-1}}{\zeta^{n-1}} \Big) . $$
Vậy $P_{n+1}(z) = zP_n(z) - qP_{n-1}(z)$, và theo quy nạp, mọi $P_n$ là đa thức. Chẳng hạn $P_3(z) = z^3 - 3qz$.

**Phần 2.** Trên $\Gamma$, ta có $\zeta = e^{it}$, và $P_n = e^{int} + q^n e^{-int}$. Vậy $\operatorname{Re} P_n = (1 + q^n)\cos nt$ và $\operatorname{Im} P_n = (1 - q^n)\sin nt$ trên $\Gamma$. Các bán trục $a = 1 + q$ và $b = 1 - q$ thỏa mãn $\frac{a - b}{a + b} = q$. Theo @prop:layr-ellipse, các giá trị biên của $D\cos nt$ từ phía trong là $K\cos nt - \frac12\cos nt = -\frac12(1 + q^n)\cos nt$, và các giá trị biên của $D\sin nt$ là $\frac12 q^n\sin nt - \frac12\sin nt = -\frac12(1 - q^n)\sin nt$. Các hàm $\operatorname{Re} P_n$ và $\operatorname{Im} P_n$ điều hòa, nên khẳng định suy ra từ @cor:harm-uniqueness.

**Phần 3.** Các điểm của elip này là $z = \frac32 \big( e^{it} + \frac13 e^{-it} \big) = \frac32 e^{it} + \frac12 e^{-it}$, và $f = \operatorname{Re} e^z$. Mật độ cân bằng thỏa mãn $\psi_0 \, ds = \frac{dt}{2\pi}$, nên $m(f)$ là phần thực của trung bình của
$$ e^z = \sum_{k, l \ge 0} \frac{(3/2)^k}{k!} \, \frac{(1/2)^l}{l!} \, e^{i(k - l)t} . $$
Chuỗi này hội tụ đều. Chỉ các số hạng với $k = l$ có trung bình khác 0, và chúng cho $\sum_k \frac{(3/4)^k}{(k!)^2}$. Các số hạng đầu tiên là $1 + .75 + .140625 + .011719 + .000549 + .000016 = 1.902909$, và tổng của chuỗi là $m(f) = 1.9029099$. Theo @thm:layr-exterior, đây là giới hạn ở vô cực của nghiệm bị chặn ở miền ngoài với cùng hàm $f$ ấy. Giới hạn này không phải là $u(0) = 1$.
:::

::: solution exr:layr-dilation
**Phần 1.** Tại các điểm $rx$ và $ry$, pháp tuyến giống như tại $x$ và $y$. Vậy $k(rx, ry) = \frac{r(x - y) \cdot n(y)}{2\pi r^2|x - y|^2} = \frac1r k(x, y)$. Phần tử độ dài là $r \, ds$. Hai thừa số triệt tiêu nhau trong tích phân.

**Phần 2.** Điều tương tự đúng với $K'$. Vậy $\psi_0(\frac xr)$ là một nghiệm của $K'\psi = -\frac12\psi$ trên $r\Gamma$. Tích phân của hàm này là $r$, nên mật độ cân bằng của $r\Gamma$ là $\frac1r \psi_0(\frac xr)$. Giá trị của thế vị của mật độ này là
$$ V_r = \int_\Gamma \frac{1}{2\pi}\log\frac{1}{r|x - y|} \, \psi_0(y) \, ds(y) = V - \frac{\log r}{2\pi} . $$
Do đó $c(r\Gamma) = e^{-2\pi V_r} = r \, e^{-2\pi V} = r \, c(\Gamma)$.

**Phần 3.** Với đơn vị bằng $L$ mét, mọi số đo được nhân với $\frac1L$, nên dung lượng là $\frac{.5}{L}$. Dung lượng này bằng 1 với $L = .5$. Vậy phương trình không có nghiệm nếu ta đo bằng đơn vị nửa mét.
:::

::: solution exr:layr-two-circles
**Phần 1.** Các mật độ là $\frac{Q}{2\pi r}$ và $-\frac{Q}{2\pi R}$. Theo @exr:layr-single-constant, thế vị của tổng điện tích $Q$ trên đường tròn bán kính $r$ là $\frac{Q}{2\pi}\log\frac1r$ với $|x| \le r$ và là $\frac{Q}{2\pi}\log\frac{1}{|x|}$ với $|x| \ge r$. Ta cộng thêm cùng công thức ấy cho $-Q$ và $R$:
$$ v(x) = \begin{cases} \frac{Q}{2\pi}\log\frac Rr & \text{với } |x| \le r , \\ \frac{Q}{2\pi}\log\frac{R}{|x|} & \text{với } r \le |x| \le R , \\ 0 & \text{với } |x| \ge R . \end{cases} $$

**Phần 2.** Chỉ miền nằm giữa hai đường tròn đóng góp, và $|\nabla v| = \frac{|Q|}{2\pi\rho}$ tại các điểm cách 0 một khoảng $\rho$. Vậy năng lượng là
$$ \int_r^R \frac{Q^2}{4\pi^2\rho^2} \, 2\pi\rho \, d\rho = \frac{Q^2}{2\pi}\log\frac Rr . $$
Trên đường tròn trong, $\int \psi v \, ds = Q \cdot \frac{Q}{2\pi}\log\frac Rr$, và trên đường tròn ngoài, $v = 0$. Hai kết quả phù hợp với nhau. Bên ngoài dây cáp hoàn toàn không có điện trường.
:::

::: solution exr:layr-positive
**Phần 1.** Đặt $a = \int_\Gamma \psi \, ds$ và $\chi = \psi - a\psi_0$. Khi đó $\int_\Gamma \chi \, ds = 0$. Trên $\Gamma$, ta có $S_0\psi_0 = V$. Vậy $\int_\Gamma \chi \, \overline{S_0\psi_0} \, ds = V\int_\Gamma \chi \, ds = 0$. Nhân của $S_0$ là thực và đối xứng, nên ta cũng có $\int_\Gamma \psi_0 \, \overline{S_0\chi} \, ds = \int_\Gamma S_0\psi_0 \, \bar\chi \, ds = 0$. Do đó
$$ \int_\Gamma \psi \, \overline{S_0\psi} \, ds = |a|^2 V + E(\chi) , \qquad E(\chi) = \int_{\mathbb{R}^2} |\nabla S_0\chi|^2 \, dx , $$
theo @eq:layr-energy. Với $c(\Gamma) < 1$, ta có $V > 0$. Cả hai số hạng không âm. Nếu tổng bằng 0, thì $a = 0$ và $E(\chi) = 0$. Đẳng thức thứ hai cho $\chi = 0$ theo @thm:layr-symmetrization, nên $\psi = 0$.

**Phần 2.** Với $c(\Gamma) = 1$, tích phân là $E(\chi) \ge 0$, và chỉ bằng 0 với các bội của $\psi_0$. Với $c(\Gamma) > 1$, tích phân bằng $V < 0$ với $\psi = \psi_0$. Tích phân vẫn dương với mọi $\psi \ne 0$ có tổng điện tích bằng 0.

**Phần 3.** Cho $c(\Gamma) < 1$. Nếu $S_0\psi = \lambda\psi$ với $\lambda < 0$ và $\psi \ne 0$, thì $\int_\Gamma \psi \, \overline{S_0\psi} \, ds = \lambda\int_\Gamma |\psi|^2 \, ds < 0$, trái với phần 1. Vậy không có trị riêng âm nào.

Cho $c(\Gamma) > 1$. Có ít nhất một trị riêng âm: nếu không, tích phân sẽ không âm với mọi $\psi$ theo định lý phổ cho các toán tử tự liên hợp compact, nhưng tích phân này âm với $\psi_0$. Giả sử có hai trị riêng âm, tính cả bội. Khi đó có hai hàm riêng trực chuẩn $\psi_1$ và $\psi_2$ với các trị riêng $\lambda_1, \lambda_2 < 0$. Với $\psi = a_1\psi_1 + a_2\psi_2$, tích phân là $\lambda_1|a_1|^2 + \lambda_2|a_2|^2$, và âm với $(a_1, a_2) \ne 0$. Nhưng ta có thể chọn $(a_1, a_2) \ne 0$ sao cho tổng điện tích của $\psi$ bằng 0, và khi đó tích phân dương. Vậy có đúng một trị riêng âm, và trị riêng này là đơn.
:::

::: solution exr:layr-robin
**Phần 1.** Gọi $v$ là hiệu của hai nghiệm. Khi đó $\partial_n^{\mathrm{in}} v = -hv$. Theo @eq:layr-energy-inside,
$$ \int_\Omega |\nabla v|^2 \, dx = -\int_\Gamma h|v|^2 \, ds . $$
Vế trái không âm và vế phải không dương. Vậy cả hai vế bằng 0, và $v = 0$ trên $\Gamma$ vì $h > 0$. Theo @cor:harm-uniqueness, $v = 0$ trong $\Omega$.

**Phần 2.** Theo @eq:layr-single-jump, điều kiện biên cho $u = S_0\psi$ là
$$ \big( K' + \tfrac12 \big) \psi + h \, S_0\psi = g . $$
Ta nhân với 2. Đây là một phương trình $\psi - L\psi = 2g$ có nhân $-2k(y, x) - 2h(x)\Phi(x - y)$ với kỳ dị yếu. Theo @thm:fdet-alternative, chỉ cần chỉ ra tính duy nhất. Cho $\psi$ là một nghiệm với $g = 0$. Khi đó $S_0\psi$ giải bài toán Robin với $g = 0$, nên $S_0\psi = 0$ trong $\Omega$ theo phần 1, và trên $\Gamma$ do tính liên tục. Với $c(\Gamma) \ne 1$, từ đó ta được $\psi = 0$ theo phần 4 của @thm:layr-equilibrium.

**Phần 3.** Bây giờ $u = S_0\psi + b$ với $b = \int_\Gamma \psi \, ds$. Phương trình là $(K' + \frac12)\psi + h\big( S_0\psi + \int_\Gamma \psi \, ds \big) = g$. Nhân của phương trình có thêm một số hạng $-2h(x)$, và số hạng này liên tục. Một lần nữa, ta chỉ cần tính duy nhất. Với $g = 0$, phần 1 cho $S_0\psi + b = 0$ trên $\Gamma$. Vậy $S_0\psi$ là hằng trên $\Gamma$, và $\psi = a\psi_0$ theo phần 2 của @thm:layr-equilibrium. Với $c(\Gamma) = 1$, ta có $S_0\psi_0 = 0$, nên $b = 0$. Nhưng $b = a\int_\Gamma \psi_0 \, ds = a$. Vậy $a = 0$ và $\psi = 0$.
:::

::: solution exr:layr-hole
**Phần 1.** Pháp tuyến của $\Gamma_2$ hướng ra khỏi lỗ là $-n$. Vậy bổ đề Gauss cho $\Gamma_2$ nói rằng $D\varphi$ bằng $+1$ trong lỗ và bằng 0 bên ngoài $\Gamma_2$. Vì vậy giới hạn từ $\Omega$ bằng 0 trên $\Gamma_2$ và trên $\Gamma_1$. Mặt khác, theo hệ thức bước nhảy, giới hạn này là $K\varphi - \frac12\varphi$. Vậy $(K - \frac12)\varphi = 0$.

**Phần 2.** Nhân $k$ liên tục trên $\Gamma \times \Gamma$: với $x$ và $y$ trên cùng một đường cong thì theo @lem:layr-kernel, và với các đường cong khác nhau thì vì $x \ne y$. Theo @thm:fdet-alternative, hai hạt nhân có cùng số chiều. Theo phần 1, số chiều này ít nhất là 1.

Cho $(K' - \frac12)\psi = 0$ và $v = S_0\psi$. Phương trình này nói rằng đạo hàm theo pháp tuyến của $v$ trên $\Gamma$, từ phía không phải là $\Omega$, bằng 0. Ta dùng tính chất này trên cả hai đường cong.

1. Trong lỗ, $v$ là một hằng số $a$, theo phần 1 của @lem:layr-parallel cho $\Gamma_2$.
2. Bên ngoài $\Gamma_1$, thông lượng của $\nabla v$ qua một đường song song ở gần $\Gamma_1$ tiến tới 0. Theo @prop:green-flux-form, thông lượng này bằng thông lượng qua một đường tròn lớn, tức là bằng số đối của tổng điện tích (@exr:layr-total-charge). Vậy tổng điện tích bằng 0, và $v$ và $\nabla v$ giảm như phần 2 của @lem:layr-parallel đòi hỏi. Áp dụng phần này của bổ đề cho $\Gamma_1$, ta được $v = 0$ bên ngoài $\Gamma_1$.
3. Trong $\Omega$, hàm $v$ điều hòa với các giá trị 0 trên $\Gamma_1$ và $a$ trên $\Gamma_2$. Nếu $a = 0$, thì $v = 0$ trong $\Omega$ theo @thm:harm-maximum. Khi đó $v = 0$ tại mọi điểm, và $\psi = 0$, vì $\psi$ là bước nhảy của đạo hàm theo pháp tuyến.

Vậy ánh xạ tuyến tính $\psi \mapsto a$ là đơn ánh trên hạt nhân của $K' - \frac12$. Số chiều không vượt quá 1.

**Phần 3.** Nhân được thêm vào là $\log|x - z|$ với $y \in \Gamma_2$ và là 0 với $y \in \Gamma_1$. Nhân này liên tục trên $\Gamma \times \Gamma$, vì hai đường cong cách nhau một khoảng dương. Theo @thm:fdet-alternative, chỉ cần chỉ ra tính duy nhất. Cho $\varphi$ là một nghiệm với $f = 0$ và đặt $b = \int_{\Gamma_2} \varphi \, ds$. Hàm
$$ u = D\varphi + b\log|x - z| $$
điều hòa trong $\Omega$ và liên tục đến tận $\Gamma$ với các giá trị biên bằng 0, nên $u = 0$ trong $\Omega$.

Cho $\sigma$ là một đường song song của $\Gamma_2$ trong $\Omega$. Với $y$ cố định không nằm trên $\sigma$, thông lượng của $\nabla\Phi(\cdot - y)$ ra ngoài qua $\sigma$ là $-1$ nếu $y$ nằm bên trong $\sigma$ và là 0 nếu $y$ nằm bên ngoài. Xem như một hàm của $y$, thông lượng này là hằng ở gần mỗi điểm của $\Gamma$. Vậy đạo hàm của thông lượng theo hướng $n(y)$ bằng 0, tức là thông lượng của $\frac{\partial\Phi(x - y)}{\partial n(y)}$ qua $\sigma$ bằng 0. Ta lấy tích phân theo $y$ và thấy rằng thông lượng của $D\varphi$ qua $\sigma$ bằng 0. Thông lượng của $b\nabla\log|x - z|$ là $2\pi b$. Vì $u = 0$, ta được $b = 0$.

Bây giờ $(K - \frac12)\varphi = 0$. Theo các phần 1 và 2, hàm $\varphi$ là một hằng số $a$ trên $\Gamma_2$ và bằng 0 trên $\Gamma_1$. Vậy $0 = b = a|\Gamma_2|$, và $\varphi = 0$.

Với $f$ tổng quát, gọi $\varphi$ là nghiệm và đặt $b = \int_{\Gamma_2} \varphi \, ds$. Khi đó $u = D\varphi + b\log|x - z|$ điều hòa trong $\Omega$ và có các giá trị biên $f$.
:::

::: solution exr:layr-circle-spectrum
**Phần 1.** Nhân của $K$ và của $K'$ là $-\frac{1}{4\pi r}$, nên $K\varphi = K'\varphi = -\frac{1}{4\pi r}\int_\Gamma \varphi \, ds$. Đây là một hàm hằng. Cho $K\varphi = \lambda\varphi$ với $\varphi \ne 0$. Nếu $\lambda \ne 0$, thì $\varphi$ là hằng, và $\lambda = -\frac12$. Nếu $\lambda = 0$, thì $\int_\Gamma \varphi \, ds = 0$, và mọi hàm như vậy là hàm riêng.

**Phần 2.** Viết $g(x) = x^* = \frac{r^2 x}{|x|^2}$. Viết bằng số phức, $g(z) = r^2/\bar z$. Vậy $v \circ g$ điều hòa với $0 < |x| < r$. Hàm này bị chặn ở gần 0, vì $v \to 0$ ở vô cực, nên theo @exr:harm-harnack-removable, hàm này mở rộng được thành một hàm điều hòa trong hình tròn. Trên $\Gamma$, ta có $g(x) = x$. Vậy $v \circ g$ và $v$ có cùng các giá trị biên, và $v \circ g = v$ trong hình tròn theo @cor:harm-uniqueness. Ánh xạ $g$ là ánh xạ ngược của chính nó, nên $v \circ g = v$ cả ở bên ngoài.

Hàm $\bar g$ chỉnh hình với $z \ne 0$. Vậy tại mỗi điểm, đạo hàm của $g$ nhân mọi độ dài với cùng một số $\mu = \frac{r^2}{|z|^2}$. Theo quy tắc dây chuyền, $|\nabla(v \circ g)|^2 = \mu^2 \, |\nabla v|^2 \circ g$, và $\mu^2$ là môđun của định thức Jacobi của $g$. Phép đổi biến (@thm:cvar-change-of-variables) cho
$$ \int_{|x| > r} |\nabla v|^2 \, dx = \int_{|x| < r} \mu^2 \, |\nabla v|^2 \circ g \, dx = \int_{|x| < r} |\nabla(v \circ g)|^2 \, dx = \int_{|x| < r} |\nabla v|^2 \, dx . $$
Ta trừ vế theo vế hai công thức của @eq:layr-energy-single. Ta được $2\int_\Gamma \bar v \, K'\psi \, ds = 0$, tức là $\langle K'\psi, \psi \rangle = 0$ đối với tích vô hướng của @thm:layr-symmetrization, với mọi $\psi$ có tổng điện tích bằng 0. Nếu $K'\psi = \lambda\psi$ với $\psi \ne 0$ và $\lambda \ne -\frac12$, thì tổng điện tích bằng 0, và $\lambda\langle\psi, \psi\rangle = 0$. Vậy $\lambda = 0$.

**Phần 3.** Theo @prop:layr-ellipse, elip có trị riêng $-\frac12 q$ với $q = \frac{a - b}{a + b}$. Trị riêng này chỉ bằng 0 với $a = b$. Với $0 < q < 1$, trị riêng này khác $-\frac12$ và khác 0. Vậy trong mọi elip, chỉ các đường tròn có tính chất này.
:::

::: solution exr:layr-rank-one
Kế hoạch là chỉ ra rằng $k(x, y)$ không phụ thuộc vào $x$, rồi từ đó đọc ra đường cong với một điểm $y$.

*Nhân.* Ảnh của $K$ chứa $K1 = -\frac12$. Vì có số chiều 1, ảnh này gồm các hằng số. Vậy với mọi $x, x' \in \Gamma$ và mọi $\varphi \in C(\Gamma)$
$$ \int_\Gamma \big( k(x, y) - k(x', y) \big) \, \varphi(y) \, ds(y) = 0 . $$
Ta lấy $\varphi$ là liên hợp phức của biểu thức trong ngoặc, vốn liên tục theo @lem:layr-kernel. Suy ra $k(x, y) = k(x', y)$ với mọi $y$. Vậy có một hàm $h$ trên $\Gamma$ sao cho $k(x, y) = h(y)$.

*Đường cong.* Cố định một điểm $y \in \Gamma$ và đặt $\beta = 2\pi h(y)$ và $n = n(y)$. Khi đó
$$ (x - y) \cdot n = \beta \, |x - y|^2 \qquad \text{với mọi } x \in \Gamma . $$
Cho $\beta \ne 0$. Phương trình trở thành $\big| x - y - \frac{n}{2\beta} \big|^2 = \frac{1}{4\beta^2}$. Vậy $\Gamma$ là tập con của đường tròn có tâm $y + \frac{n}{2\beta}$ và bán kính $\frac{1}{2|\beta|}$. Nếu $\beta = 0$, thì $\Gamma$ là tập con của tiếp tuyến tại $y$.

*Cả đường tròn.* Tập $\Gamma$ compact và liên thông. Nếu $\Gamma$ là một phần của một đường thẳng, thì $\Gamma$ là một đoạn thẳng. Nếu $\Gamma$ là một phần của một đường tròn mà không phải là cả đường tròn, thì $\Gamma$ là một cung. Phần bù của một đoạn thẳng hoặc của một cung tròn là liên thông. Nhưng phần bù của $\Gamma$ không liên thông, theo @thm:jordan-curve. Vậy $\Gamma$ là cả đường tròn.
:::

::: solution exr:layr-star
**Phần 1.** Với gói `examples/N24/layers`, đường cong là `Star(.3, 5)`. Phép kiểm thử `TestStar` kiểm tra các giá trị của bảng. Các giá trị chính xác là 1.5751 và 3.3201 tại hai điểm ấy, và 1 tại $(0, 0)$.

| $N$ | sai số tại $(.5, .3)$ | sai số tại $(1.2, 0)$ | sai số tại $(0, 0)$ |
| --- | --- | --- | --- |
| 16 | .33 | 1.1 | $5.0 \cdot 10^{-3}$ |
| 32 | .069 | .11 | $1.9 \cdot 10^{-3}$ |
| 64 | $1.7 \cdot 10^{-3}$ | $1.7 \cdot 10^{-3}$ | $2.1 \cdot 10^{-6}$ |
| 128 | $9.9 \cdot 10^{-7}$ | $5.0 \cdot 10^{-7}$ | $6.3 \cdot 10^{-11}$ |
| 256 | $2.9 \cdot 10^{-13}$ | $4.0 \cdot 10^{-14}$ | nhỏ hơn $10^{-15}$ |

**Phần 2.** Cần khoảng 200 nút, vì $N = 200$ cho sai số $1.2 \cdot 10^{-10}$. Có hai lý do. Điểm $(.5, .3)$ cách đường cong này một khoảng $.13$ và cách elip một khoảng $.66$, nên đỉnh nhọn của nhân trong tổng cuối cùng ở đây cao hơn nhiều. Ngoài ra, đường cong này uốn mạnh hơn. Độ cong của nó nằm giữa $-13.9$ và $5.2$, còn trên elip, độ cong nằm giữa $.25$ và 2. Vậy nhân và mật độ $\varphi$ biến thiên nhanh hơn, và công thức cầu phương cần nhiều nút hơn cho chúng.

**Phần 3.** Khoảng cách từ 0 đến đường cong là $.7$. Vậy nhân trong tổng cuối cùng không có đỉnh nhọn, và phần sai số còn lại chủ yếu là sai số của các số $\varphi_j$.
:::

::: solution exr:layr-lean
Với $z \ne 0$, ta có $e^{i\arg z} = \frac{z}{|z|}$. Tích của mọi thương $\frac{w_{j+1}}{w_j}$ là $\frac{w_n}{w_0} = 1$, bằng quy nạp theo số thừa số. Vậy $e^{i\alpha} = 1$ với tổng $\alpha$ của mọi góc, và $\alpha = 2\pi k$. Với tam giác, $0 < \alpha \le 3\pi$, vì mỗi góc không vượt quá $\pi$. Khi đó $k = 1$. Các đỉnh là các giá trị của một hàm `w` trên các số tự nhiên với `w n = w 0`.

```lean
import Mathlib.Analysis.SpecialFunctions.Complex.Log

open Complex Finset

theorem exp_arg {z : ℂ} (hz : z ≠ 0) : exp (arg z * I) = z / ‖z‖ := by
  have h : (‖z‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr hz
  rw [eq_div_iff h, mul_comm]
  exact norm_mul_exp_arg_mul_I z

theorem angle_sum (n : ℕ) (w : ℕ → ℂ) (h : ∀ j, w j ≠ 0) (hc : w n = w 0) :
    ∃ k : ℤ, ∑ j ∈ range n, arg (w (j + 1) / w j) = 2 * Real.pi * k := by
  have total : exp ((∑ j ∈ range n, arg (w (j + 1) / w j) : ℝ) * I) = 1 := by
    have h0 : ∀ m, ∏ j ∈ range m, w (j + 1) / w j = w m / w 0 := by
      intro m
      induction m with
      | zero => simp [h 0]
      | succ m ih => rw [prod_range_succ, ih, mul_comm, div_mul_div_cancel₀ (h m)]
    have h1 : ∏ j ∈ range n, w (j + 1) / w j = 1 := by
      rw [h0, hc, div_self (h 0)]
    push_cast
    rw [sum_mul, exp_sum, prod_congr rfl fun j _ => exp_arg (div_ne_zero (h (j + 1)) (h j)),
      prod_div_distrib, h1, ← ofReal_prod, ← norm_prod, h1]
    simp
  obtain ⟨k, hk⟩ := exp_eq_one_iff.mp total
  refine ⟨k, ?_⟩
  have h2 : ((∑ j ∈ range n, arg (w (j + 1) / w j) : ℝ) : ℂ) = (2 * Real.pi * k : ℝ) := by
    apply mul_right_cancel₀ I_ne_zero
    rw [hk]
    push_cast
    ring
  exact_mod_cast h2

theorem triangle (w : ℕ → ℂ) (h : ∀ j, w j ≠ 0) (hc : w 3 = w 0)
    (pos : ∀ j < 3, 0 < arg (w (j + 1) / w j)) :
    ∑ j ∈ range 3, arg (w (j + 1) / w j) = 2 * Real.pi := by
  obtain ⟨k, hk⟩ := angle_sum 3 w h hc
  have lower : 0 < ∑ j ∈ range 3, arg (w (j + 1) / w j) :=
    sum_pos (fun j hj => pos j (mem_range.mp hj)) ⟨0, by simp⟩
  have upper : ∑ j ∈ range 3, arg (w (j + 1) / w j) ≤ 3 * Real.pi := by
    have := sum_le_card_nsmul (range 3) (fun j => arg (w (j + 1) / w j)) Real.pi
      fun j _ => arg_le_pi _
    simpa using this
  rw [hk] at lower upper
  have hp := Real.pi_pos
  have h1 : (0 : ℝ) < k := by
    by_contra h0
    nlinarith
  have h2 : (k : ℝ) < 2 := by
    by_contra h0
    nlinarith
  have h3 : k = 1 := by
    have a : 0 < k := by exact_mod_cast h1
    have b : k < 2 := by exact_mod_cast h2
    omega
  rw [hk, h3]
  simp
```
:::
