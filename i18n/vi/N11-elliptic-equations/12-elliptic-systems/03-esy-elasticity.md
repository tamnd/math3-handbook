---
title: "Đàn hồi"
source: content/N11-elliptic-equations/12-elliptic-systems/03-esy-elasticity.md
source_hash: "82d57147"
translator: agent
reviewed_by: ""
---

## Năng lượng chỉ nhìn thấy biến dạng

Theo @ex:esy-elastic-coefficients, mật độ năng lượng đàn hồi là $A \nabla u : \nabla u = 2\mu |e(u)|^2 + \lambda (\operatorname{div} u)^2$. Nó bằng $0$ với mọi ma trận phản đối xứng $\nabla u$. Vậy điều kiện Legendre sai với mọi $\lambda$ và $\mu$, và điều đó là tất yếu: một phép quay nhỏ của vật không tốn năng lượng (@fig:esy-shear). Còn các ma trận hạng $1$ thì sao?

::: figure fig:esy-shear {fig=n11-esy-shear width=0.95}
Ảnh của một hình vuông qua ba độ dời tuyến tính. (a) Phép trượt $u(x) = (s x_2, 0)$ với $s = 0.5$. (b) Phần đối xứng của gradient của nó cho $u(x) = \frac s2 (x_2, x_1)$, làm thay đổi độ dài của các đường chéo. (c) Phần phản đối xứng cho $u(x) = \frac s2 (x_2, -x_1)$, và xét tới cấp một thì đây là một phép quay. Tổng của (b) và (c) là (a).
:::

Ta có $|\operatorname{sym}(p \otimes q)|^2 = \frac12 |p|^2 |q|^2 + \frac12 (p \cdot q)^2$ và $\operatorname{tr}(p \otimes q) = p \cdot q$, do đó
$$ A (p \otimes q) : (p \otimes q) = \mu \, |p|^2 |q|^2 + (\lambda + \mu) (p \cdot q)^2 . $$ {#eq:esy-lame-hadamard}
Đặt $s = (p \cdot q)^2 / (|p|^2 |q|^2) \in [0, 1]$. Khi $|p| = |q| = 1$, giá trị nhỏ nhất đạt được tại $s = 0$ hoặc tại $s = 1$. Vậy điều kiện Legendre-Hadamard đúng khi và chỉ khi $\mu > 0$ và $\lambda + 2\mu > 0$, với hằng số $a_0 = \min(\mu, \lambda + 2\mu)$. Chia cho khối lượng riêng của vật liệu, $\mu$ và $\lambda + 2\mu$ là bình phương vận tốc của hai loại sóng trong vật. Trong loại thứ nhất, các điểm chuyển động vuông góc với hướng truyền sóng, trong loại thứ hai, chúng chuyển động dọc theo hướng đó.

Với $\lambda$ và $\mu$ hằng, sự tồn tại của nghiệm bây giờ suy ra từ @cor:esy-existence. Nhưng một chi tiết máy gồm nhiều vật liệu, và khi đó $\lambda$ và $\mu$ có bước nhảy. Cả @cor:esy-existence lẫn bất đẳng thức Gårding đều không áp dụng được. Năng lượng chặn biến dạng, và ta cần một cận của gradient theo biến dạng.

## Bất đẳng thức Korn

::: theorem thm:esy-korn (Bất đẳng thức Korn)
Cho $U \subset \mathbb{R}^n$ là một tập mở. Khi đó với mọi $u \in H_0^1(U; \mathbb{R}^n)$
$$ \int_U |\nabla u|^2 \, dx \le 2 \int_U |e(u)|^2 \, dx . $$ {#eq:esy-korn}
Đẳng thức xảy ra khi và chỉ khi $\operatorname{div} u = 0$.
:::

::: proof
Trước hết lấy $u \in C_c^\infty(U; \mathbb{R}^n)$. Theo @eq:esy-strain
$$ |e(u)|^2 = \tfrac14 \sum_{i,j} ( \partial_i u^j + \partial_j u^i )^2 = \tfrac12 |\nabla u|^2 + \tfrac12 \sum_{i,j} \partial_i u^j \, \partial_j u^i . $$
Trong tổng cuối, ta lấy tích phân từng phần hai lần, và hai đạo hàm đổi chỗ cho nhau:
$$ \int_U \partial_i u^j \, \partial_j u^i \, dx = - \int_U u^j \, \partial_i \partial_j u^i \, dx = \int_U \partial_j u^j \, \partial_i u^i \, dx . $$
Tổng theo $i$ và $j$ của vế phải là $\int (\operatorname{div} u)^2 \, dx$. Vậy
$$ \int_U |e(u)|^2 \, dx = \tfrac12 \int_U |\nabla u|^2 \, dx + \tfrac12 \int_U (\operatorname{div} u)^2 \, dx . $$ {#eq:esy-korn-identity}
Hai vế liên tục theo chuẩn của $H^1$. Do đó đồng nhất thức đúng với mọi $u \in H_0^1(U; \mathbb{R}^n)$, và nó chứa cả hai khẳng định.
:::

Đây là **bất đẳng thức Korn** cho giá trị biên bằng $0$. Tại một điểm, $\nabla u$ có thể lớn trong khi $e(u) = 0$. Tích phân trên cả vật loại trừ điều này, vì vật không thể quay nếu biên của nó bị giữ. Hằng số $2$ là tốt nhất (@exr:esy-korn-sharp).

::: corollary cor:esy-elasticity (Vật bị ngàm)
Cho $U \subset \mathbb{R}^n$ bị chặn với đường kính $d$. Cho $\lambda$ và $\mu$ là các hàm đo được và bị chặn trên $U$ với $2\mu \ge m_0$ và $2\mu + n\lambda \ge m_0$, trong đó $m_0 > 0$ là một hằng số. Khi đó với mỗi $f \in L^2(U; \mathbb{R}^n)$ có đúng một độ dời $u \in H_0^1(U; \mathbb{R}^n)$ sao cho
$$ \int_U \big( 2\mu \, e(u) : e(\varphi) + \lambda \operatorname{div} u \, \operatorname{div} \varphi \big) \, dx = \int_U f \cdot \varphi \, dx \qquad \text{với mọi } \varphi \in H_0^1(U; \mathbb{R}^n) , $$ {#eq:esy-elastic-weak}
và $\lVert \nabla u \rVert \le \frac{2d}{\pi m_0} \lVert f \rVert$. Độ dời này là hàm cực tiểu duy nhất của $\int_U \big( \mu |e(v)|^2 + \frac\lambda2 (\operatorname{div} v)^2 - f \cdot v \big) \, dx$ trên $v \in H_0^1(U; \mathbb{R}^n)$.
:::

::: proof
Với một ma trận đối xứng $e$, bất đẳng thức Cauchy-Schwarz cho $(\operatorname{tr} e)^2 \le n |e|^2$. Vậy $2\mu |e|^2 + \lambda (\operatorname{tr} e)^2$ ít nhất là $2\mu |e|^2$ nếu $\lambda \ge 0$, và ít nhất là $(2\mu + n\lambda) |e|^2$ nếu $\lambda < 0$. Trong cả hai trường hợp, nó ít nhất là $m_0 |e|^2$. Gọi $a(u, \varphi)$ là vế trái của @eq:esy-elastic-weak. Theo @thm:esy-korn
$$ a(u, u) \ge m_0 \int_U |e(u)|^2 \, dx \ge \frac{m_0}{2} \, \lVert \nabla u \rVert^2 . $$
Kết hợp với $\lVert u \rVert \le \frac d\pi \lVert \nabla u \rVert$ (@prop:psv-poincare), ta thấy dạng này cưỡng bức, và @thm:hilb-lax-milgram cho $u$. Lấy $u$ làm hàm thử, ta được cận. Dạng này đối xứng. Với $v = u + w$, năng lượng bằng năng lượng của $u$ cộng với $\frac12 a(w, w)$, và số hạng này dương khi $w \ne 0$.
:::

Điều kiện Legendre-Hadamard cho phép $\lambda > -2\mu$, còn hệ quả cần $\lambda > -\frac2n \mu$. Ở giữa hai điều kiện này, mật độ năng lượng của $u(x) = x$ là âm. Khi đó một vật bị ngàm có $\lambda$ và $\mu$ hằng thì ổn định, nhưng một mảnh tự do của nó thì không.

## Một thanh bị kéo

::: example ex:esy-bar (Một vật bị kéo ở một đầu)
Một thanh $0 < x_1 < \ell$ có mặt cắt ngang bất kỳ theo các biến $x_2$, $x_3$. Thanh được giữ ở $x_1 = 0$ sao cho các điểm của nó có thể trượt trong mặt phẳng này, và bị kéo ở $x_1 = \ell$ với lực $T$ trên một đơn vị diện tích. Không có lực nào tác dụng lên các mặt khác. Ta thử $u = (\varepsilon x_1, -\nu \varepsilon x_2, -\nu \varepsilon x_3)$: thanh dài ra $1 + \varepsilon$ lần, còn bề ngang của nó được nhân với $1 - \nu\varepsilon$.

Biến dạng là $\varepsilon \operatorname{diag}(1, -\nu, -\nu)$, và ứng suất là một ma trận đường chéo hằng, nên $\operatorname{div} \sigma = 0$. Các mặt bên tự do nếu $\sigma_{22} = \sigma_{33} = 0$, tức là $\lambda (1 - 2\nu) = 2\mu\nu$. Vậy
$$ \nu = \frac{\lambda}{2 (\lambda + \mu)} , \qquad T = \sigma_{11} = E \varepsilon , \quad E = \lambda (1 - 2\nu) + 2\mu = \frac{\mu (3\lambda + 2\mu)}{\lambda + \mu} . $$ {#eq:esy-young}
Số $E$ là *môđun Young*, và $\nu$ là *tỉ số Poisson*.

Với một loại thép có $\lambda = 121$ GPa và $\mu = 81$ GPa, ta được $\nu = 0.2995$ và $E = 210.5$ GPa. Một lực kéo $0.1$ GPa, bằng trọng lượng của khoảng một tấn trên mỗi centimét vuông, làm một thanh $1$ m dài thêm $0.1 / 210.5$ m, tức là $0.475$ mm. Một thanh dày $1$ cm mỏng đi $1.4$ phần triệu mét.
:::

Các điều kiện của hệ quả với $n = 3$ là $\mu > 0$ và $3\lambda + 2\mu > 0$. Chúng đúng khi và chỉ khi $E > 0$ và $-1 < \nu < \frac12$. Khi $\nu \to \frac12$, ta có $\lambda \to \infty$, và ở giới hạn thì vật giữ nguyên thể tích, gần giống như cao su.

Thanh này không bị ngàm trên toàn bộ biên. Với những bài toán như vậy, bất đẳng thức Korn cần một dạng khác.

::: remark rem:esy-korn-second (Bất đẳng thức Korn không cần giá trị biên)
Cho $U$ là một miền Lipschitz bị chặn và liên thông. Tồn tại một hằng số $C$ chỉ phụ thuộc vào $U$ sao cho với mọi $u \in H^1(U; \mathbb{R}^n)$
$$ \int_U |\nabla u - W|^2 \, dx \le C \int_U |e(u)|^2 \, dx , $$ {#eq:esy-korn-second}
trong đó $W$ là phần phản đối xứng của giá trị trung bình của $\nabla u$ trên $U$. Vậy một vật có biến dạng nhỏ chuyển động gần như một vật rắn: một phép tịnh tiến và phép quay $W$. Chứng minh khó hơn chứng minh ở trên, và ta không trình bày nó. Nitsche có một chứng minh ngắn [@nitsche1981], còn bài tổng quan của Horgan [@horgan1995] có các ứng dụng và các giá trị của $C$. Nếu $u = 0$ trên một phần của $\partial U$ có diện tích dương, thì @eq:esy-korn-second và tính compact của $H^1(U) \to L^2(U)$ cho một cận không có $W$. Vậy một vật chỉ được giữ ở một đầu, như trong @fig:esy-opening, có đúng một độ dời.
:::

::: check chk:esy-elasticity
1. Tính hai vế của @eq:esy-korn-identity với $u = \nabla \psi$, trong đó $\psi \in C_c^\infty(U)$. Thương $\int |\nabla u|^2 / \int |e(u)|^2$ bằng bao nhiêu?
2. Cho $u(x) = Wx$ với một ma trận phản đối xứng $W \ne 0$. Giả thiết nào của @thm:esy-korn không được thỏa mãn?
3. Tính $\nu$ và $E$ khi $\lambda = \mu$ và khi $\lambda = 0$.
:::
