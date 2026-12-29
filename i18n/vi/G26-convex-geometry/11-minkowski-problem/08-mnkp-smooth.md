---
title: "Các vật thể trơn và những bài toán mới"
source: content/G26-convex-geometry/11-minkowski-problem/08-mnkp-smooth.md
source_hash: "2c414bde"
translator: agent
reviewed_by: ""
---

Với một vật thể trơn, độ đo diện tích mặt có mật độ, và mật độ này là nghịch đảo của độ cong Gauss. Ta chứng minh điều đó, phát biểu các kết quả chính về phương trình suy ra từ nó, rồi kể về ba bài toán nảy sinh từ bài toán Minkowski.

## Độ cong xem như một mật độ

Trong mục này, $K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$, sao cho $h_K$ thuộc lớp $C^2$ trên $\mathbb{R}^n \setminus \{0\}$ và $H_K(u)$ xác định dương trên $u^\perp$ với mỗi vectơ đơn vị $u$. Ở đây $H_K(u)$ là thu hẹp của $D^2 h_K(u)$ lên $u^\perp$, như trong @sec:mixv-smooth. Các vật thể thuộc lớp $C^\infty_+$ (@def:cbod-smooth-body) có những tính chất này. Ta đặt $G(u) = \nabla h_K(u)$ với $u \in S^{n-1}$.

::: proposition prop:mnkp-gauss-curvature (Độ đo diện tích mặt và độ cong Gauss) {lean="none: Mathlib không có hàm tựa của vật thể lồi và không có độ cong Gauss"}
Cho $K$ như trên.

1. Ánh xạ $G$ là một song ánh từ $S^{n-1}$ lên $\partial K$. Mỗi điểm biên $x$ có đúng một pháp tuyến ngoài đơn vị $\nu(x)$, và $\nu = G^{-1}$.
2. Cho $x = G(u)$. Có một ánh xạ $\Psi$ thuộc lớp $C^1$ trên một lân cận mở $U$ của $x$ sao cho $\Psi = \nu$ trên $U \cap \partial K$. Đạo hàm $D\Psi(x)$ biến $u^\perp$ thành $u^\perp$, và trên đó nó bằng $H_K(u)^{-1}$. Thu hẹp này không phụ thuộc vào cách chọn $\Psi$.
3. Đặt $\kappa(x) = 1 / \det H_K(\nu(x))$, định thức của ánh xạ trong phần 2. Khi đó $S_K$ có mật độ $u \mapsto 1/\kappa(G(u))$ đối với $\sigma$.
:::

Ở đây $H_K(u)^{-1}$ là ánh xạ Weingarten của $\partial K$ tại $x$. Các trị riêng của nó là các độ cong chính, và $\kappa(x)$ là độ cong Gauss. Tập G3 định nghĩa những từ này cho mọi mặt.

::: proof
*Phần 1.* Bước 1 trong chứng minh của @thm:mixv-smooth cho thấy điều sau với một vật thể có $H(u)$ xác định dương với mỗi $u$. Mỗi điểm biên là $G(u)$ của một vectơ đơn vị $u$, và $u$ là pháp tuyến ngoài đơn vị duy nhất tại đó. Theo @cor:cbod-gradient, tập $F(K, u)$ chỉ gồm một điểm $G(u)$. Vậy $G$ là toàn ánh từ $S^{n-1}$ lên $\partial K$, nó là đơn ánh, và $\nu(G(u)) = u$.

*Phần 2.* Trên $\mathbb{R}^n \setminus \{0\}$, đặt $F(y) = \nabla h_K(y) + (|y| - 1) \, y / |y|$. Ánh xạ này thuộc lớp $C^1$, và $F = G$ trên $S^{n-1}$. Số hạng thứ hai có đạo hàm $u u^{\mathsf T}$ tại vectơ đơn vị $u$, vì thừa số thứ nhất của nó bằng $0$ tại đó. Vậy $DF(u) = D^2 h_K(u) + u u^{\mathsf T}$. Ánh xạ này là $H_K(u)$ trên $u^\perp$ và biến $u$ thành $u$, vì $D^2 h_K(u) u = 0$. Vậy nó khả nghịch.

Theo định lý hàm ngược (@thm:inverse-function), có các tập mở $V \ni u$ và $U \ni x$ sao cho $F$ là một song ánh từ $V$ lên $U$ với ánh xạ ngược $\Psi$ thuộc lớp $C^1$. Cho $z \in U \cap \partial K$. Ta khẳng định rằng $\Psi(z) = \nu(z)$. Điểm $v = \nu(z)$ thỏa mãn $F(v) = z$, nên chỉ cần chứng minh $v \in V$. Ánh xạ pháp tuyến $\nu = G^{-1}$ liên tục, vì $G$ là một song ánh liên tục từ một không gian compact lên một không gian Hausdorff. Vậy $\nu(z) \in V$ khi $U$ đủ nhỏ, và ta thu nhỏ $U$ và $V$ để có điều này.

Đạo hàm $D\Psi(x) = DF(u)^{-1}$ biến $u^\perp$ thành $u^\perp$, và trên đó nó là $H_K(u)^{-1}$. Cho $\Psi'$ là một ánh xạ thứ hai có cùng tính chất, và cho $w \in u^\perp$. Chọn một đường cong $\gamma$ trên $S^{n-1}$ sao cho $\gamma(0) = u$ và $\gamma'(0) = H_K(u)^{-1} w$. Khi đó $G \circ \gamma$ là một đường cong trong $\partial K$ có vận tốc $w$ tại $0$. Vì $\Psi$ và $\Psi'$ trùng nhau trên $\partial K$, quy tắc hàm hợp cho $D\Psi(x) w = D\Psi'(x) w = \gamma'(0)$.

*Phần 3.* Theo phần 1 của @thm:mixv-smooth, $S_K$ có mật độ $\det H_K(u)$, và $\det H_K(u) = 1/\kappa(G(u))$ theo định nghĩa của $\kappa$.
:::

Trong mặt phẳng, đặt $g(\theta) = h_K(\cos\theta, \sin\theta)$. Sau @thm:mixv-smooth ta đã thấy rằng $\det H_K(u) = g + g''$. Vậy $g + g''$ là bán kính cong của biên tại điểm có góc pháp tuyến $\theta$.

## Phương trình và các nghiệm trơn của nó

Theo phần 3, bài toán cho một độ đo $f \sigma$ với hàm $f$ dương và liên tục đòi hỏi tìm $h_K$ thỏa mãn $\det H_K = f$ trên $S^{n-1}$. Viết theo các đạo hàm hiệp biến cấp hai $h_{ij}$ của G3, điều này trở thành $\det(h_{ij} + h \delta_{ij}) = f$, một phương trình kiểu Monge-Ampère [@loftinwangyang2010, Section 11.6]. Nếu $\int u f(u) \, d\sigma(u) = 0$, thì phương trình có một nghiệm yếu theo @thm:mnkp-general, duy nhất sai khác một phép tịnh tiến theo @thm:mnkp-uniqueness. Nghiệm này có trơn không?

Trong định lý sau ta dùng các lớp Hölder. Cho $0 < \alpha < 1$. Một hàm trên một tập mở của $\mathbb{R}^n$ thuộc lớp $C^{m, \alpha}$ nếu các đạo hàm của nó đến cấp $m$ tồn tại và liên tục. Ngoài ra, mỗi đạo hàm $\phi$ cấp $m$ phải thỏa mãn $|\phi(y) - \phi(y')| \le C |y - y'|^\alpha$ trên mỗi tập con compact. Hằng số $C$ có thể thay đổi theo tập con.

::: theorem thm:mnkp-regularity (Tính chính quy, theo Cheng và Yau) {lean="none: Mathlib không có hàm tựa và không có bài toán Minkowski"}
Cho $K$ như ở đầu mục này, và gọi $f_K$ là hàm trên $\mathbb{R}^n \setminus \{0\}$ thuần nhất bậc $-n-1$ và bằng $\det H_K$ trên $S^{n-1}$. Nếu $k \ge 3$ và $f_K$ thuộc lớp $C^k$, thì $h_K$ thuộc lớp $C^{k+1, \alpha}$ trên $\mathbb{R}^n \setminus \{0\}$ với mỗi $\alpha \in (0, 1)$.
:::

Ta không chứng minh định lý này. Đó là Theorem 1 của [@loftinwangyang2010, Section 12.1], và tài liệu này ghi công cho Cheng và Yau [@chengyau1976]. Cũng ở đó, các tác giả nói rằng Pogorelov đã chứng minh nó một cách độc lập, và các kết quả của Evans và Krylov mở rộng nó cho $k \ge 2$. Phác thảo chứng minh trong Section 12.2 ở đó còn cho sự tồn tại bằng phương pháp liên tục. Mỗi hàm dương $\phi$ thuộc lớp $C^k$, $k \ge 3$, thỏa mãn $\int u \phi \, d\sigma = 0$ là mật độ của một vật thể có $h_K$ thuộc lớp $C^{k+1, \alpha}$.

## Những bài toán mới

*Bài toán $L_p$ và bài toán lôgarit.* Cho $0 \in \operatorname{int} K$ và $p \in \mathbb{R}$. Độ đo diện tích mặt $L_p$, ký hiệu $S_p(K, \cdot)$, là độ đo có mật độ $h_K^{1-p}$ đối với $S_K$. Trong [@boroczkylutwakyangzhang2013, formula (1.3)], nó được viết thành một tích phân trên $\partial K$. Khi $p = 1$, đó là $S_K$. Khi $p = 0$, $V_K = \frac{1}{n} S_0(K, \cdot)$ là độ đo thể tích nón (cone-volume measure). Khối lượng của nó là $\operatorname{vol}(K)$ theo phần 1 của @prop:mnkp-area-measure. Với một đa diện lồi, $V_K$ có nguyên tử $\frac{1}{n} h_K(u_i) \operatorname{vol}_{n-1}(F_i)$ tại pháp tuyến $u_i$ của mặt tối đa $F_i$. Đây là thể tích của hình nón đỉnh $0$ có đáy $F_i$. Bài toán Minkowski $L_p$ hỏi những độ đo nào là $S_p(K, \cdot)$ của một vật thể $K$ nào đó. Lutwak đưa ra các độ đo $L_p$ và giải bài toán cho các độ đo chẵn khi $p > 1$ và $p \ne n$ [@lutwak1993], theo tường thuật của [@boroczkylutwakyangzhang2013, Section 1].

Một độ đo Borel hữu hạn $\mu$ trên $S^{n-1}$ thỏa mãn *điều kiện tập trung trên không gian con* (subspace concentration condition) nếu mỗi không gian con tuyến tính $\xi$ với $0 < \dim \xi < n$ thỏa mãn
$$ \mu(\xi \cap S^{n-1}) \le \frac{\dim \xi}{n} \, \mu(S^{n-1}) , $$
và nếu mỗi khi dấu bằng xảy ra với $\xi$ thì có một không gian con bù $\xi'$ sao cho $\mu$ tập trung trên $S^{n-1} \cap (\xi \cup \xi')$. Böröczky, Lutwak, Yang và Zhang đã chứng minh kết quả sau [@boroczkylutwakyangzhang2013, Theorem 1.1]. Một độ đo Borel hữu hạn, chẵn và khác $0$ trên $S^{n-1}$ là độ đo thể tích nón của một vật thể lồi $K = -K$ khi và chỉ khi nó thỏa mãn điều kiện tập trung trên không gian con. Với hình lập phương $[-1, 1]^n$, mỗi hình nón trong $2n$ hình nón có thể tích $2^n / (2n)$. Đường thẳng qua $e_1$ mang khối lượng $2^n / n = \frac{1}{n} \operatorname{vol}$, nên dấu bằng xảy ra, và độ đo tập trung trên đường thẳng này và phần bù trực giao của nó.

Cũng các tác giả này nêu giả thuyết về *bất đẳng thức Brunn-Minkowski lôgarit*. Với một hàm dương liên tục $f$ trên $S^{n-1}$, gọi $W[f]$ là giao của các nửa không gian $\{x : \langle x, u \rangle \le f(u)\}$, $u \in S^{n-1}$. Giả thuyết nói rằng các vật thể $K = -K$ và $L = -L$ có điểm trong thỏa mãn
$$ \operatorname{vol}\big( W[h_K^{1-\lambda} h_L^\lambda] \big) \ge \operatorname{vol}(K)^{1-\lambda} \operatorname{vol}(L)^\lambda, \qquad 0 \le \lambda \le 1 . $$
Một bản thảo của OpenAI ngày 23 tháng 9 năm 2026 tuyên bố có chứng minh cho mọi số chiều [@openai2026logbm, Theorem 1.1]. Phần mở đầu của bản thảo ghi công giả thuyết này cho Böröczky, Lutwak, Yang và Zhang, cùng với chứng minh của họ cho trường hợp phẳng. Chúng tôi chưa kiểm tra bản thảo này. Kho mã của bản thảo còn nêu một chứng minh hình thức trong Lean, và chúng tôi chưa chạy nó. Trong cuốn sách này, phát biểu trên vẫn là một giả thuyết.

*Các bất đẳng thức của Petty.* Petty đã chứng minh rằng mọi vật thể lồi $K$ có điểm trong thỏa mãn
$$ \operatorname{vol}(K)^{n-1} \operatorname{vol}\big( (\Pi K)^\circ \big) \le \Big( \frac{\kappa_n}{\kappa_{n-1}} \Big)^n , $$
và dấu bằng xảy ra khi và chỉ khi $K$ là một ellipsoid. Ở đây $(\Pi K)^\circ$ là vật thể cực của @sec:plbd-polar. Trong [@lutwakyangzhang2000, Section 1], bất đẳng thức này được phát biểu với một vật thể hình chiếu nhỏ hơn theo thừa số $\kappa_{n-1}$, nên vế phải ở đó là $\kappa_n^n$. Cũng ở đó, các tác giả ghi công chứng minh này cho Petty, và ghi công cận dưới tốt nhất, đạt được ở các đơn hình, cho Zhang. Giả thuyết Petty của @sec:mnkp-projections là một cận dưới cho $\operatorname{vol}(\Pi K) / \operatorname{vol}(K)^{n-1}$, cụ thể là giá trị $\kappa_{n-1}^n \kappa_n^{2-n}$ của tỉ số này tại các ellipsoid [@petty1972]. Nó mạnh hơn bất đẳng thức ở trên: bất đẳng thức Blaschke-Santaló (@thm:plbd-blaschke-santalo) cho vật thể đối xứng $\Pi K$ nói rằng $\operatorname{vol}((\Pi K)^\circ) \le \kappa_n^2 / \operatorname{vol}(\Pi K)$, và nhân hai cận này với nhau ta được $(\kappa_n / \kappa_{n-1})^n$.

::: check chk:mnkp-smooth

1. Tìm mật độ của $S_{rB}$ và độ cong Gauss của mặt cầu bán kính $r$.
2. Tìm bán kính cong của elip $x^2/9 + y^2/4 \le 1$ tại điểm $(0, 2)$.
3. Với những $\alpha, \beta > 0$ nào thì $\alpha(\delta_{e_1} + \delta_{-e_1}) + \beta(\delta_{e_2} + \delta_{-e_2})$ là độ đo thể tích nón của một vật thể đối xứng trong mặt phẳng? Đó là vật thể nào?
:::
