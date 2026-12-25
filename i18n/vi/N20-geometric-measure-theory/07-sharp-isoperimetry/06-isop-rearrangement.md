---
title: "Phép sắp xếp lại"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/06-isop-rearrangement.md
source_hash: "d9ea1e97"
translator: agent
reviewed_by: ""
---

Phép đối xứng hóa biến một tập thành một hình cầu. Với một hàm, ta làm điều này cho mỗi tập trên mức. Ta được một hàm có cùng phân bố giá trị, với đồ thị là một ngọn đồi tròn. Tích phân của $|\nabla u|^p$ không trở nên lớn hơn, và điều này chứng minh một khẳng định cũ về những cái trống.

::: definition def:isop-rearrangement (Bản sắp xếp lại giảm đối xứng)
Cho $u \colon \mathbb{R}^n \to \mathbb{R}$ đo được với $|\{|u| > t\}| < \infty$ với mọi $t > 0$. **Bản sắp xếp lại giảm đối xứng** của $u$ là
$$ u^*(x) = \sup \big\{ t > 0 : |\{|u| > t\}| > \omega_n |x|^n \big\} , $$ {#eq:isop-rearrangement}
trong đó cận trên đúng của tập rỗng là $0$. Giá trị $u^*(0) = \infty$ có thể xảy ra.
:::

Với $t \ge 0$, đặt $\mu(t) = |\{|u| > t\}|$, và gọi $r(t)$ là bán kính thỏa mãn $\omega_n r(t)^n = \mu(t)$. Nếu $\mu(0) = \infty$ thì $r(0) = \infty$ và $B(0, \infty) = \mathbb{R}^n$. Hàm $\mu$ giảm và liên tục bên phải. Vậy $u^*(x) > t$ đúng khi và chỉ khi $\mu(t) > \omega_n |x|^n$. Nói cách khác, ta có
$$ \{u^* > t\} = B(0, r(t)) \quad \text{với } t \ge 0 , \qquad |\{u^* > t\}| = |\{|u| > t\}| . $$ {#eq:isop-balls}
Theo công thức bánh nhiều tầng, $\int u^{*p} = \int |u|^p$ với $1 \le p < \infty$. Ta cũng có $\lVert u^* - w^* \rVert_p \le \lVert u - w \rVert_p$, theo @exr:isop-lp. @fig:isop-rearrangement cho thấy một ví dụ.

::: figure fig:isop-rearrangement {fig=n20-isop-rearrangement width=0.95}
Một hàm có hai đỉnh và bản sắp xếp lại của nó. (a) Ba tập trên mức của $u$. (b) Các tập trên mức của $u^*$ là các hình tròn có cùng diện tích. (c) Các đồ thị dọc theo trục hoành.
:::

## Bất đẳng thức Pólya-Szegő

::: theorem thm:isop-polya-szego (Pólya và Szegő)

1. Nếu $u \in BV(\mathbb{R}^n)$ thì $u^* \in BV(\mathbb{R}^n)$ và $|Du^*|(\mathbb{R}^n) \le |Du|(\mathbb{R}^n)$.
2. Cho $1 < p < \infty$. Nếu $u \in W^{1,p}(\mathbb{R}^n)$ thì $u^* \in W^{1,p}(\mathbb{R}^n)$ và
$$ \int_{\mathbb{R}^n} |\nabla u^*|^p \, dx \le \int_{\mathbb{R}^n} |\nabla u|^p \, dx . $$ {#eq:isop-polya-szego}
:::

Đây là **bất đẳng thức Pólya-Szegő**. Phần 1 suy ra từ bất đẳng thức cho các tập ở mỗi mức. Theo @thm:isop-inequality, $P(\{u^* > t\}) \le P(\{|u| > t\})$ với mọi $t > 0$. Lấy tích phân theo $t$, rồi dùng @thm:fper-coarea và @eq:isop-absolute-value.

Với phần 2, trước hết ta xét các hàm Lipschitz.

::: lemma lem:isop-lipschitz (Hằng số Lipschitz)
Cho $u$ là Lipschitz với hằng số $L$ và có giá compact. Khi đó $u^*$ là Lipschitz với hằng số $L$, và nó bằng $0$ ở ngoài hình cầu quanh $0$ có thể tích $|\{u \ne 0\}|$.
:::

::: proof
Cho $0 \le t < s < \max |u|$. Một điểm có khoảng cách đến $\{|u| > s\}$ nhỏ hơn $\frac{s - t}{L}$ thì thuộc $\{|u| > t\}$. Vậy theo @thm:isop-brunn-minkowski, ta có
$$ r(t) \ge r(s) + \frac{s - t}{L} . $$ {#eq:isop-radii}
Cho $u^*(x) > s > t > u^*(y)$ hoặc $u^*(x) > s > t = 0 = u^*(y)$. Khi đó $|x| < r(s)$ và $|y| \ge r(t)$, nên $|x - y| \ge \frac{s - t}{L}$. Cho $s \to u^*(x)$ và $t \to u^*(y)$. Khẳng định cuối cùng là @eq:isop-balls với $t = 0$.
:::

::: proof {of=thm:isop-polya-szego}
*Bước 1: các hàm Lipschitz có giá compact.* Ta có thể lấy $u \ge 0$, vì $|\nabla |u|| = |\nabla u|$ hầu khắp nơi. Đặt $m = \max u > 0$. Với $0 < t < m$, đặt
$$ \Phi(t) = \int_{\{u = t\}} |\nabla u|^{p-1} \, d\mathcal{H}^{n-1} , \qquad G(t) = \int_{\{u = t\}} |\nabla u|^{-1} \, d\mathcal{H}^{n-1} . $$
Theo @prop:arco-level-sets, với hầu hết mọi $t$, gradient tồn tại và khác $0$ tại $\mathcal{H}^{n-1}$-hầu hết mọi điểm của $\{u = t\}$. Theo công thức đối diện tích (@cor:arco-coarea-change), ta có
$$ \int |\nabla u|^p \, dx = \int_0^m \Phi(t) \, dt , \qquad \int_t^s G(\tau) \, d\tau = |\{ t < u \le s, \ \nabla u \ne 0 \}| \le \mu(t) - \mu(s) . $$ {#eq:isop-two-integrals}
Vậy $G(t) \le -\mu'(t)$ với hầu hết mọi $t$. Ta so sánh các tập mức với các chu vi. Với $0 < a < b < m$, dùng @eq:fper-coarea-borel cho tập mở $\{a < u < b\}$. Với $a < t < b$, độ đo $|D1_{\{u > t\}}|$ tập trung trên $\{u = t\}$, còn với $t < a$ và $t > b$ nó không gặp tập mở này. Cùng với @eq:arco-level-sets, ta được
$$ \int_a^b P(\{u > t\}) \, dt = \int_{\{a < u < b\}} |\nabla u| \, dx = \int_a^b \mathcal{H}^{n-1}(\{u = t\}) \, dt . $$ {#eq:isop-level-perimeter}
Vậy $P(\{u > t\}) = \mathcal{H}^{n-1}(\{u = t\})$ với hầu hết mọi $t$. Bất đẳng thức Hölder trên $\{u = t\}$ cho
$$ P(\{u > t\}) \le \Phi(t)^{1/p} \, G(t)^{(p-1)/p} \le \Phi(t)^{1/p} \, |\mu'(t)|^{(p-1)/p} . $$ {#eq:isop-holder-level}
Gọi $\sigma(t) = n \omega_n r(t)^{n-1}$ là chu vi của $B(0, r(t))$. Nó dương với $t < m$, và không quá $P(\{u > t\})$. Vậy $\mu'(t) < 0$ và
$$ \Phi(t) \ge \sigma(t)^p \, |\mu'(t)|^{1-p} \qquad \text{với hầu hết mọi } t \in (0, m) . $$ {#eq:isop-level-bound}

*Bước 2: với $u^*$, đây là một đẳng thức.* Theo @lem:isop-lipschitz, $u^*(x) = \psi(|x|)$ với một hàm Lipschitz $\psi$ giảm. Tập $\{u^* \ge t\}$ là giao của các hình cầu $B(0, r(s))$ với $s < t$. Vậy với mọi $t$ mà tại đó $r$ liên tục, tập $\{u^* = t\}$ là mặt cầu bán kính $r(t)$. Đó là mọi giá trị, trừ ra không quá đếm được giá trị. Ta áp dụng các kết quả của Bước 1 cho $u^*$. Với hầu hết mọi $t$, hàm $u^*$ khả vi tại các điểm của mặt cầu này, và $|\nabla u^*| = |\psi'(r(t))| = c(t) > 0$. Hàm đơn điệu $r$ khả vi tại hầu hết mọi $t$. Lấy đạo hàm của $\psi(r(t)) = t$, ta được $c(t) |r'(t)| = 1$. Bây giờ $\mu = \omega_n r^n$ cho $|\mu'(t)| = \sigma(t) |r'(t)| = \frac{\sigma(t)}{c(t)}$. Do đó
$$ \int |\nabla u^*|^p \, dx = \int_0^m c(t)^{p-1} \sigma(t) \, dt = \int_0^m \sigma(t)^p \, |\mu'(t)|^{1-p} \, dt \le \int_0^m \Phi(t) \, dt = \int |\nabla u|^p \, dx . $$

*Bước 3: $u \in W^{1,p}(\mathbb{R}^n)$ bất kỳ.* Lấy $u_j \in C_c^\infty(\mathbb{R}^n)$ với $u_j \to u$ trong $W^{1,p}(\mathbb{R}^n)$ (@prop:esb-local-approximation). Khi đó $u_j^* \to u^*$ trong $L^p$ theo @exr:isop-lp. Theo Bước 2, dãy $u_j^*$ bị chặn trong $W^{1,p}(\mathbb{R}^n)$. Không gian này phản xạ, nên một dãy con hội tụ yếu trong đó, và giới hạn là $u^*$. Chuẩn của gradient là nửa liên tục dưới yếu (@cor:wtop-lower-semicontinuous). Vậy
$$ \lVert \nabla u^* \rVert_p \le \liminf_{j \to \infty} \lVert \nabla u_j^* \rVert_p \le \lim_{j \to \infty} \lVert \nabla u_j \rVert_p = \lVert \nabla u \rVert_p . $$
:::

Bất đẳng thức với $p = 1$ chỉ cần đến các tập. Với $p > 1$, hàm $\mu'$ xuất hiện. Một phần phẳng của $u$ làm cho $\mu$ có bước nhảy. Điều này không gây hại, vì bất đẳng thức $G \le -\mu'$ đi theo đúng chiều.

## Cái trống tốt nhất

Cho $U \subset \mathbb{R}^n$ bị chặn, mở và khác rỗng. Theo @eq:eei-minmax, trị riêng thứ nhất của $-\Delta$ với giá trị biên bằng không là
$$ \lambda_1(U) = \min \Big\{ \frac{\int_U |\nabla u|^2}{\int_U u^2} : u \in H_0^1(U), \ u \ne 0 \Big\} . $$ {#eq:isop-rayleigh}
Với $n = 2$, trong các đơn vị thích hợp, đó là bình phương của tần số thấp nhất của một màng có hình dạng $U$. N11 phát biểu rằng hình tròn là tốt nhất, xem @eq:eei-faber-krahn. Bây giờ ta có thể chứng minh điều đó.

::: theorem thm:isop-faber-krahn (Faber và Krahn)
Cho $U \subset \mathbb{R}^n$ bị chặn, mở và khác rỗng, và cho $B$ là một hình cầu với $|B| = |U|$. Khi đó $\lambda_1(U) \ge \lambda_1(B)$.
:::

::: proof
Cho $B$ có tâm $0$, và cho $u \in C_c^\infty(U)$ với $u \ne 0$. Giá của $u$ compact, nên $|\{u \ne 0\}| < |U|$. Theo @lem:isop-lipschitz, $u^*$ là Lipschitz và bằng $0$ ở ngoài một hình cầu nhỏ hơn quanh $0$. Vậy $u^* \in H_0^1(B)$ theo @prop:esb-local-approximation. Dùng @thm:isop-polya-szego với $p = 2$, ta có
$$ \lambda_1(B) \le \frac{\int |\nabla u^*|^2}{\int u^{*2}} \le \frac{\int |\nabla u|^2}{\int u^2} . $$
Theo định nghĩa, $C_c^\infty(U)$ trù mật trong $H_0^1(U)$. Vậy bất đẳng thức đúng với mọi $u \in H_0^1(U)$ thỏa mãn $u \ne 0$.
:::

::: example ex:isop-eigenvalues (Ba màng có diện tích $1$)
- Hình vuông đơn vị có hàm riêng $\sin \pi x \sin \pi y$ và $\lambda_1 = 2 \pi^2 = 19.74$.
- Hình tròn diện tích $1$ có $\lambda_1 = \pi j_{0,1}^2 = 18.17$, trong đó $j_{0,1} = 2.4048$ là không điểm đầu tiên của hàm Bessel $J_0$.
- Cho $T$ là tam giác đều diện tích $1$ với chiều cao $H$, nên $H^2 = \sqrt3$. Gọi $d_1, d_2, d_3$ là các khoảng cách từ một điểm đến các cạnh. Tổng của chúng là $H$. Hàm $u = \sin \frac{2\pi d_1}{H} + \sin \frac{2\pi d_2}{H} + \sin \frac{2\pi d_3}{H}$ thỏa mãn $-\Delta u = \frac{4\pi^2}{H^2} u$. Với các góc $\alpha_i$ có tổng $\pi$, ta có $\sum \sin 2\alpha_i = 4 \prod \sin \alpha_i$. Vậy $u = 4 \prod_i \sin \frac{\pi d_i}{H}$, và hàm này dương trong $T$ và bằng $0$ trên $\partial T$.

Một hàm riêng dương ứng với $\lambda_1$. Thật vậy, cho $\varphi$ là một hàm riêng ứng với $\lambda_1$. Khi đó $|\varphi|$ cũng cho giá trị nhỏ nhất trong @eq:isop-rayleigh, nên nó là một hàm riêng ứng với $\lambda_1$. Các hàm riêng ứng với những trị riêng khác nhau thì trực giao, mà $\int u |\varphi| > 0$. Vậy tam giác có $\lambda_1 = \frac{4\pi^2}{\sqrt3} = 22.79$. Thứ tự $18.17 < 19.74 < 22.79$ phù hợp với @thm:isop-faber-krahn.
:::

::: check chk:isop-rearrangement
1. Cho $u = 1_A + 1_B$ với $A \subset B$ và $|B| < \infty$. Mô tả $u^*$.
2. Cho $u$ là một hàm có dạng hình nón, được dời đến tâm $a$. Những bất đẳng thức nào trong Bước 1 của chứng minh là đẳng thức?
3. Với một tập $U$ có diện tích $4$ trong mặt phẳng, @thm:isop-faber-krahn nói gì?
:::
