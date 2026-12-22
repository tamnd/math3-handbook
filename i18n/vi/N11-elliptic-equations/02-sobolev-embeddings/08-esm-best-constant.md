---
title: "Hằng số tốt nhất"
source: content/N11-elliptic-equations/02-sobolev-embeddings/08-esm-best-constant.md
source_hash: "4932da1f"
translator: agent
reviewed_by: ""
---

## Các bong bóng là những hàm tốt nhất

Hằng số $K_{n,p}$ của @thm:esm-sobolev đến từ chứng minh. Hằng số tốt nhất không phụ thuộc vào một chứng minh nào. Với $n \ge 3$ và $p = 2$, nó là
$$ S_n = \sup_{u} \frac{\lVert u \rVert_{L^{2^*}(\mathbb{R}^n)}}{\lVert \nabla u \rVert_{L^2(\mathbb{R}^n)}} = \frac{1}{\sqrt{\pi n (n - 2)}} \Big( \frac{\Gamma(n)}{\Gamma(n/2)} \Big)^{1/n} , $$ {#eq:esm-best-constant}
trong đó $u$ chạy qua mọi hàm thử khác $0$. Giá trị này do Aubin và Talenti tìm ra [@aubin1976; @talenti1976]. Chúng tôi phát biểu nó mà không chứng minh. Không hàm thử nào đạt được nó. Bất đẳng thức với $S_n$ đúng với mọi $u \in L^{2^*}(\mathbb{R}^n)$ có $\nabla u \in L^2(\mathbb{R}^n)$. Trong số này, trừ $u = 0$, dấu bằng xảy ra đúng với các hàm
$$ u(x) = a \, \big( 1 + b^2 |x - x_0|^2 \big)^{-(n-2)/2} , \qquad a \ne 0 , \ b > 0 , \ x_0 \in \mathbb{R}^n . $$ {#eq:esm-extremals}
Đây là các *hàm cực trị*. Sai khác các hằng số nhân, chúng là những bản tịnh tiến và những bản thay đổi tỉ lệ của một bong bóng. Thương này không đổi khi thay đổi tỉ lệ. Vậy một hàm cực trị cho cả một họ hàm tập trung tại một điểm, và ta thấy lại vì sao phép nhúng vào $L^{2^*}$ không compact.

::: example ex:esm-extremal (Giá trị trong không gian)
Cho $n = 3$ và $u = (1 + r^2)^{-1/2}$ với $r = |x|$. Khi đó $|\nabla u|^2 = r^2 (1 + r^2)^{-3}$, và với $r = \tan t$
$$ \int |\nabla u|^2 \, dx = 4\pi \int_0^\infty \frac{r^4 \, dr}{(1 + r^2)^3} = \frac{3\pi^2}{4} , \qquad \int u^6 \, dx = 4\pi \int_0^\infty \frac{r^2 \, dr}{(1 + r^2)^3} = \frac{\pi^2}{4} . $$
Vậy thương là
$$ \Big( \frac{\pi^2}{4} \Big)^{1/6} \Big( \frac{3\pi^2}{4} \Big)^{-1/2} = \frac{2^{2/3}}{\sqrt 3 \, \pi^{2/3}} = 0.42726 . $$
Đây là @eq:esm-best-constant với $n = 3$. Với $n = 4$ và $n = 5$, công thức cho $0.31219$ và $0.25983$.

Hàm $u$ không thuộc $L^2(\mathbb{R}^3)$, nên nó không thuộc $H^1(\mathbb{R}^3)$. Nhưng nó là giới hạn của các hàm thuộc không gian này. Cho $\chi$ là một hàm cắt với $\chi = 1$ trên $B_1$ và $\chi = 0$ ngoài $B_2$. Trong $L^2$, gradient của $u(x) \chi(x/R)$ sai khác gradient của $u$ một lượng không vượt quá chuẩn của $\nabla u$ trên $|x| > R$ cộng với $\frac CR \big( \int_{R < |x| < 2R} u^2 \, dx \big)^{1/2} \le C R^{-1/2}$. Vậy các thương của $u \, \chi(\cdot/R)$ tiến tới $0.42726$.
:::

@fig:esm-extremal so sánh hàm cực trị với những hàm khác có dạng tương tự.

::: figure fig:esm-extremal {fig=n11-esm-extremal width=0.95}
(a) Các hàm $u_a(x) = (1 + |x|^2)^{-a}$ trong $\mathbb{R}^3$ như những hàm của $r = |x|$, với $a = 0.3$, $0.5$ và $1.5$. (b) Thương $\lVert u_a \rVert_{L^6} / \lVert \nabla u_a \rVert_{L^2}$ như một hàm của $a$. Với $a \le \frac14$, cả hai chuẩn đều vô hạn. Giá trị lớn nhất $0.42726$ đạt tại $a = \frac12$, và đường nét đứt đánh dấu hằng số tốt nhất.
:::

Các hàm cực trị không bao giờ bằng $0$. Vậy trên một $U$ bị chặn, bất đẳng thức $\lVert u \rVert_{L^{2^*}} \le S_n \lVert \nabla u \rVert_{L^2}$ trong $H_0^1(U)$ có cùng hằng số tốt nhất, vì ta có thể co một hàm thử lại cho tới khi nó nằm gọn trong $U$. Nhưng không hàm $u \ne 0$ nào trong $H_0^1(U)$ cho dấu bằng: thác triển bằng $0$, nó sẽ là một trong các hàm @eq:esm-extremals, mà các hàm này không bao giờ bằng $0$.

## Trường hợp số mũ một: thể tích và diện tích mặt

Với $p = 1$, bất đẳng thức nói về các tập hợp. Lấy $u$ là hàm bằng $1$ trên một tập $E$ và bằng $0$ ở ngoài. Nó có bước nhảy, và gradient của nó nằm trên $\partial E$. Vậy $\lVert \nabla u \rVert_{L^1}$ hẳn phải là diện tích của $\partial E$.

::: proposition prop:esm-isoperimetric (Một bất đẳng thức đẳng chu)
Cho $n \ge 2$, và cho $E \subset \mathbb{R}^n$ là một miền Lipschitz, chẳng hạn một tập mở bị chặn có biên lớp $C^1$. Gọi $S(\partial E)$ là diện tích của biên. Khi đó
$$ |E|^{(n-1)/n} \le \frac{1}{2 \sqrt n} \, S(\partial E) . $$ {#eq:esm-isoperimetric}
:::

::: proof
Đặt $u_\varepsilon(x) = \int_E \rho_\varepsilon(x - y) \, dy$, một hàm thử trên $\mathbb{R}^n$. Đạo hàm chuyển sang $\rho_\varepsilon(x - y)$, và đạo hàm theo $x$ là số đối của đạo hàm theo $y$. Vậy định lý divergence (@thm:esb-divergence) cho
$$ \nabla u_\varepsilon(x) = -\int_E \nabla_y \, \rho_\varepsilon(x - y) \, dy = -\int_{\partial E} \rho_\varepsilon(x - y) \, \nu(y) \, dS(y) . $$
Vì $\int \rho_\varepsilon = 1$, định lý Tonelli cho $\lVert \nabla u_\varepsilon \rVert_{L^1} \le \int_{\partial E} \int_{\mathbb{R}^n} \rho_\varepsilon(x - y) \, dx \, dS(y) = S(\partial E)$. Theo @thm:esm-sobolev với $p = 1$, ta có $\lVert u_\varepsilon \rVert_{L^{n/(n-1)}} \le \frac{1}{2\sqrt n} S(\partial E)$. Khi $\varepsilon \to 0$, vế trái tiến tới $|E|^{(n-1)/n}$ (@prop:lsp-mollify).
:::

Hằng số tốt nhất ứng với hình cầu. Khi đó $|E| = \omega_n r^n$ và $S(\partial E) = n \omega_n r^{n-1}$, nên thương của hai vế là
$$ \frac{|E|^{(n-1)/n}}{S(\partial E)} = \frac{1}{n \, \omega_n^{1/n}} . $$ {#eq:esm-ball-quotient}
Trong mặt phẳng, số này là $\frac{1}{2\sqrt\pi} = 0.282$, còn @eq:esm-isoperimetric có $\frac{1}{2\sqrt2} = 0.354$. Với các đường cong phẳng, @thm:fwrk-isoperimetric chứng minh hằng số tốt nhất bằng chuỗi Fourier. Với mọi số chiều, số trong @eq:esm-ball-quotient là hằng số tốt nhất cho các tập hợp, và cũng là hằng số tốt nhất cho các hàm trong bất đẳng thức của @thm:esm-sobolev với $p = 1$. Đối với các hàm, không $u \ne 0$ nào trong $W^{1,1}(\mathbb{R}^n)$ cho dấu bằng: hàm tốt nhất sẽ phải bằng $1$ trên một hình cầu và bằng $0$ ở ngoài, và bước nhảy này không thuộc $W^{1,1}$.

::: check chk:esm-best-constant
Tính $S_4$ từ @eq:esm-best-constant. Với $n = 4$, hàm nào trong @eq:esm-extremals với $x_0 = 0$ và $u(0) = 1$ có giá trị $\frac12$ tại $|x| = 1$?
:::
