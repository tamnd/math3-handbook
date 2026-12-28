---
title: "Các nhân chuyển động"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/09-otex-variation.md
source_hash: "9201829a"
translator: agent
reviewed_by: ""
---

Nhân Bergman thay đổi như thế nào nếu miền chuyển động theo một tham số phức $t$? Cho $\Omega \subseteq \mathbb{C}^n \times \mathbb{C}$ là một tập mở giả lồi và $\varphi \in \operatorname{PSH}(\Omega)$. Với $t \in \mathbb{C}$, đặt
$$ \Omega_t = \{ z \in \mathbb{C}^n : (z, t) \in \Omega \} , \qquad \varphi_t(z) = \varphi(z, t) , $$
và gọi $K_t$ là nhân tái sinh của $A^2(\Omega_t, \varphi_t)$, nếu $\Omega_t$ không rỗng.

::: theorem thm:otex-berndtsson (Sự biến thiên của các nhân Bergman) {lean="none: thư viện không có định lý này"}
Hàm $k(z, t) = \log K_t(z, z)$, với $\log 0 = -\infty$, là đa điều hòa dưới trên $\Omega$.
:::

Phần 4 của @prop:berg-weight là trường hợp $t$ cố định. Berndtsson chứng minh định lý này vào năm 2006 [@berndtsson2006] mà không dùng định lý thác triển. Guan và Zhou nhận ra rằng định lý này cũng suy ra được từ hằng số tốt nhất $\pi r^2$ [@guanzhou2015], và ta đi theo con đường này. Các đánh giá của ta cho các trung bình trên các đĩa, nên ta cần một tiêu chuẩn với những trung bình như vậy.

::: lemma lem:otex-area-means (Trung bình trên các đĩa) {lean="none: thư viện không có bổ đề này"}
Cho $U \subseteq \mathbb{C}$ là một tập mở và $v \colon U \to [-\infty, \infty)$ là một hàm nửa liên tục trên. Giả sử mỗi $b \in U$ có một số $r_b > 0$ sao cho
$$ v(b) \le \frac{1}{\pi r^2} \int_{D(b, r)} v \, d\lambda \qquad \text{với } 0 < r < r_b . $$
Khi đó $v$ là điều hòa dưới.
:::

::: proof
Cho $\overline{D}(a, R) \subset U$, và cho $h$ là một hàm liên tục trên đĩa này, điều hòa ở bên trong, và $h \ge v$ trên đường tròn. Ta khẳng định rằng $v \le h$. Nếu không, hàm nửa liên tục trên $v - h$ có giá trị lớn nhất $m > 0$ trên đĩa đóng. Hàm này nhận giá trị $m$ trên một tập compact $E$ ở bên trong đĩa mở. Cho $b \in E$ là điểm có khoảng cách lớn nhất đến $a$. Với $r$ nhỏ, trung bình của $v - h$ trên $D(b, r)$ không nhỏ hơn $m$, nên $v - h = m$ hầu khắp nơi trên $D(b, r)$. Theo tính nửa liên tục trên, $D(b, r) \subseteq E$. Đĩa này chứa những điểm xa $a$ hơn $b$, và đó là một mâu thuẫn.

Theo @eq:plsh-regular và @thm:harm-dirichlet-disc, có các hàm $h_k$ như vậy với các giá trị trên đường tròn giảm dần về $v$. Vậy $v(a) \le h_k(a) = M_{h_k}(a, R) \to M_v(a, R)$.
:::

::: proof thm:otex-berndtsson
**Bước 1: tính nửa liên tục trên.** Cho $(z_j, t_j) \to (z_0, t_0)$ trong $\Omega$ sao cho $K_{t_j}(z_j, z_j) \to L > 0$, trong đó tạm thời ta cho phép $L = \infty$. Theo phần 4 của @thm:berg-kernel, có các hàm $f_j$ có chuẩn không vượt quá 1 trong $A^2(\Omega_{t_j}, \varphi_{t_j})$ thỏa mãn $\lvert f_j(z_j) \rvert^2 = K_{t_j}(z_j, z_j)$. Mỗi tập con compact của $\Omega_{t_0}$ có một lân cận $W$ sao cho với $j$ đủ lớn, $W \times \{t_j\} \subset \Omega$ và $\varphi \le C$ trên tập này. Theo @eq:hsev-l2-bound, các hàm $f_j$ bị chặn ở gần tập compact đó. Vậy $L < \infty$. Theo @thm:hsev-montel, ta có thể giả sử rằng $f_j$ hội tụ đều địa phương đến $f \in \mathcal{O}(\Omega_{t_0})$. Vì $\varphi$ nửa liên tục trên nên $\limsup_j \varphi(z, t_j) \le \varphi(z, t_0)$. Vậy @thm:mct-fatou cho ta
$$ \int_{\Omega_{t_0}} \lvert f \rvert^2 e^{-\varphi_{t_0}} \, d\lambda \le \liminf_{j \to \infty} \int_{\Omega_{t_j}} \lvert f_j \rvert^2 e^{-\varphi_{t_j}} \, d\lambda \le 1 . $$
Do đó $K_{t_0}(z_0, z_0) \ge \lvert f(z_0) \rvert^2 = L$.

**Bước 2: các hướng.** Trên các đường thẳng phức có $t$ cố định, khẳng định là phần 4 của @prop:berg-weight. Mỗi đường thẳng khác đi qua $(z_0, t_0)$ gồm các điểm $(z_0 + (t - t_0) b, t)$ với một $b \in \mathbb{C}^n$ nào đó. Ánh xạ $(z, t) \mapsto (z + (t - t_0) b, t)$ là song chỉnh hình trên $\mathbb{C}^{n+1}$ và dịch chuyển mỗi mặt cắt bằng một phép tịnh tiến. Vậy ta có thể thay $\Omega$ và $\varphi$ bằng các nghịch ảnh của chúng và giả sử $b = 0$. Ta cũng có thể giả sử $t_0 = 0$. Theo @lem:otex-area-means, ta chỉ cần chứng minh rằng
$$ k(z_0, 0) \le \frac{1}{\pi r^2} \int_{D(0, r)} k(z_0, t) \, d\lambda(t) $$ {#eq:otex-area}
với mọi $r$ nhỏ. Giả sử $\{z_0\} \times \overline{D}(0, r) \subset \Omega$ và $K_0(z_0, z_0) > 0$.

**Bước 3: thác triển.** Cho $f \in A^2(\Omega_0, \varphi_0)$ có chuẩn 1 và $\lvert f(z_0) \rvert^2 = K_0(z_0, z_0)$. Ta áp dụng @thm:otex-extension cho $\Omega \cap (\mathbb{C}^n \times D(0, r))$, với $t$ là tọa độ cuối. Theo @ex:otex-disc, có một hàm chỉnh hình $F$ thỏa mãn $F(z, 0) = f(z)$ và
$$ \int_{D(0, r)} N(t) \, d\lambda(t) \le \pi r^2 , \qquad N(t) = \int_{\Omega_t} \lvert F(z, t) \rvert^2 e^{-\varphi_t(z)} \, d\lambda(z) . $$ {#eq:otex-mean-norm}

**Bước 4: các lôgarit.** Tập $\{z_0\} \times \overline{D}(0, r)$ là compact. Vậy có một đa đĩa $P$ tâm $z_0$ và một số $C$ sao cho $P \times \overline{D}(0, r) \subset \Omega$ và $\varphi \le C$ trên tập này. Áp dụng @eq:hsev-l2-mean trên $P$, ta được
$$ \lvert F(z_0, t) \rvert^2 \le C' \, N(t) \quad \text{với } \lvert t \rvert < r , \qquad C' = \frac{e^C}{\lambda(P)} . $$ {#eq:otex-point-norm}
Đặt $u(t) = \log \lvert F(z_0, t) \rvert^2$. Hàm này điều hòa dưới trên $D(0, r)$, và $u(0) = k(z_0, 0)$ hữu hạn. Theo @eq:plsh-area-mean, $\pi \varrho^2 u(0) \le \int_{D(0, \varrho)} u \, d\lambda$ với $0 < \varrho < r$. Phần dương của $u$ không vượt quá $\lvert F(z_0, t) \rvert^2$, và hàm này khả tích theo @eq:otex-point-norm và @eq:otex-mean-norm. Vậy các tích phân của $\lvert u \rvert$ trên $D(0, \varrho)$ bị chặn. Do đó $u$ khả tích trên $D(0, r)$, và khi cho $\varrho \to r$ ta thấy rằng trung bình của $u$ trên $D(0, r)$ không nhỏ hơn $u(0)$.

Hàm $\log N$ cũng khả tích, vì $u - \log C' \le \log N \le N$. Với hầu hết mọi $t$, ta có $0 < N(t) < \infty$, và khi đó
$$ k(z_0, t) \ge u(t) - \log N(t) . $$
Ta lấy trung bình trên $D(0, r)$. Trung bình của $u$ không nhỏ hơn $k(z_0, 0)$. Theo bất đẳng thức Jensen, trung bình của $\log N$ không vượt quá lôgarit của trung bình của $N$, và số này không vượt quá $\log 1 = 0$. Vậy @eq:otex-area được chứng minh.
:::

::: example ex:otex-slices (Các mặt cắt của một hình cầu)
Cho $\Omega = B_2$ và $\varphi = 0$. Mặt cắt $\Omega_t$ là đĩa có bán kính $\sqrt{1 - \lvert t \rvert^2}$. Vậy
$$ \log K_{\Omega_t}(0, 0) = - \log \bigl( \pi (1 - \lvert t \rvert^2) \bigr) , $$
và hàm này điều hòa dưới với $\lvert t \rvert < 1$. Một miền có các mặt cắt $\lvert z \rvert^2 < e^{-\lvert t \rvert^2}$ được vẽ trong @fig:otex-slices, ở đó $\log K_{\Omega_t}(0, 0) = \lvert t \rvert^2 - \log \pi$.
:::

::: figure fig:otex-slices {fig=n15-otex-slices width=0.95 panels=2}
Bên trái: miền $\lvert z \rvert^2 < e^{-\lvert t \rvert^2}$ trong mặt phẳng của $\lvert t \rvert$ và $\lvert z \rvert$, với ba mặt cắt. Bên phải: $\log K_{\Omega_t}(0, 0)$ theo $\lvert t \rvert$ đối với miền này (nét liền) và đối với hình cầu (nét đứt).
:::

## Một phân thớ vectơ

Cho $\Omega = \Omega_0 \times U$ với một tập mở giả lồi bị chặn $\Omega_0 \subset \mathbb{C}^n$ và một tập mở $U \subseteq \mathbb{C}^m$, và cho $\varphi$ là một hàm đa điều hòa dưới và trơn đến tận biên. Khi đó các không gian $A^2(\Omega_0, \varphi_t)$ là cùng một tập hợp, và chỉ có chuẩn phụ thuộc vào $t$. Berndtsson đã chứng minh rằng phân thớ các không gian Hilbert này trên $U$ có độ cong không nhỏ hơn 0 theo nghĩa Nakano, và có độ cong dương nếu $\varphi$ là đa điều hòa dưới ngặt [@berndtsson2009]. Có một hệ quả không cần đến độ cong: nếu các phiếm hàm $\xi_t$ trên $A^2(\Omega_0, \varphi_t)$ phụ thuộc chỉnh hình vào $t$ thì $\log \lVert \xi_t \rVert$ là đa điều hòa dưới. Với $f \mapsto f(z)$, đây là định lý của ta, vì bình phương của chuẩn là $K_t(z, z)$.

Cũng có con đường ngược lại. Berndtsson và Lempert đã chứng minh định lý thác triển với hằng số tốt nhất từ các kết quả về sự biến thiên [@berndtssonlempert2016]. Trong @exr:otex-sublevel, ta dùng ý tưởng của họ cho một bất đẳng thức.

::: check chk:otex-variation
1. Vì sao chứng minh của @thm:otex-berndtsson cần hằng số $\pi r^2$ chứ không chỉ một hằng số $C r^2$ nào đó?
2. Cho $\Omega = \{ (z, t) \in \mathbb{C}^2 : \lvert z \rvert < \lvert e^{t} \rvert \}$. Tính $\log K_{\Omega_t}(0, 0)$. Hàm này có điều hòa không?
3. Cho $\Omega = \{ (z, t) \in \mathbb{C}^2 : \lvert z \rvert^2 < 1 + \lvert t \rvert^2 \}$. Hàm $\log K_{\Omega_t}(0, 0)$ có điều hòa dưới không? Điều này nói lên điều gì về $\Omega$?
:::
