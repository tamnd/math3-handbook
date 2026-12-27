---
title: Định lý Gauss-Bonnet địa phương
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/03-lgb-theorem.md
source_hash: "99d73f8b"
translator: agent
reviewed_by: ""
---

Bây giờ ta ghép các mảnh lại với nhau. Dọc theo biên của một miền đơn, độ cong trắc địa là góc quay của tiếp tuyến so với hệ khung cộng với số hạng $a u' + b v'$ (@eq:lgb-kappa-g). Tổng góc quay bằng $2\pi$ trừ các góc ngoài (@thm:lgb-turning-tangents-patch), và định lý Green biến tích phân của $a\,du + b\,dv$ thành tích phân của độ cong Gauss (@eq:lgb-frame-curvature).

## Định lý

::: theorem thm:lgb-gauss-bonnet (Định lý Gauss-Bonnet địa phương)
Cho $R$ là một miền đơn của một mặt định hướng $S$, và cho $\boldsymbol{\alpha}$ là biên định hướng dương của nó, với các cạnh $\boldsymbol{\alpha}_i$ trên $[s_{i-1}, s_i]$, độ cong trắc địa $\kappa_g$ và các góc ngoài $\theta_1, \dots, \theta_k$. Khi đó
$$ \sum_{i=1}^{k} \int_{s_{i-1}}^{s_i} \kappa_g(s)\,ds + \iint_R K\,dA + \sum_{i=1}^{k} \theta_i = 2\pi . $$ {#eq:lgb-gauss-bonnet}
:::

::: proof
Cho $\mathbf{x} \colon U \to S$ là bản đồ dương và $D \subseteq U$ là miền của @def:lgb-simple-region, với $R = \mathbf{x}(D)$ và $\boldsymbol{\alpha}(s) = \mathbf{x}(u(s), v(s))$. Trên cạnh $i$ cho $\varphi_i$ là một góc của $\boldsymbol{\alpha}_i'$ so với $\mathbf{e}_1$. Theo @eq:lgb-kappa-g,
$$ \int_{s_{i-1}}^{s_i} \kappa_g\,ds = \varphi_i(s_i) - \varphi_i(s_{i-1}) + \int_{s_{i-1}}^{s_i} \Big( a\frac{du}{ds} + b\frac{dv}{ds} \Big) ds . $$
Tổng các tích phân cuối trên mọi cạnh là tích phân đường của trường $(a, b)$ dọc theo đường cong đóng $\boldsymbol{\beta} = (u, v)$, chạy ngược chiều kim đồng hồ quanh $D$. Các hàm $a$ và $b$ trơn trên $U$, tập chứa $D$, nên định lý Green (@thm:green-general) và @eq:lgb-frame-curvature cho
$$ \oint_{\boldsymbol{\beta}} a\,du + b\,dv = \iint_D (b_u - a_v)\,du\,dv = -\iint_D K\sqrt{EG - F^2}\,du\,dv = -\iint_R K\,dA , $$
trong đó bước cuối là định nghĩa của tích phân trên một miền của một mặt (@def:ffm-area). Vậy
$$ \sum_{i=1}^{k} \int_{s_{i-1}}^{s_i} \kappa_g\,ds = \sum_{i=1}^{k} \big( \varphi_i(s_i) - \varphi_i(s_{i-1}) \big) - \iint_R K\,dA , $$
và @thm:lgb-turning-tangents-patch thay tổng thứ nhất ở vế phải bằng $2\pi - \sum \theta_i$.
:::

Phát biểu @eq:lgb-gauss-bonnet là **định lý Gauss-Bonnet địa phương**. Mỗi số hạng trong ba số hạng của nó chỉ phụ thuộc vào dạng cơ bản thứ nhất: độ cong trắc địa (Chương 8), độ cong Gauss (Theorema Egregium) và các góc. Vậy định lý là nội tại, và nó vẫn đúng nguyên vẹn cho một mảnh mặt bị uốn mà không bị kéo giãn. Với một biên trơn không có đỉnh, nó đọc là
$$ \oint \kappa_g\,ds + \iint_R K\,dA = 2\pi . $$
Trong mặt phẳng $K = 0$ và $\kappa_g$ là độ cong có dấu, và định lý chính là định lý quay tiếp tuyến có góc (@thm:gpc-hopf-piecewise) cho các đường cong lớp $C^2$. Trên một mặt, biên của một miền quay ít hơn trong mặt phẳng khi $K > 0$ trong miền, và nhiều hơn khi $K < 0$. Độ cong Gauss trong miền bù vào phần chênh lệch.

Có hai điều trong chứng minh đáng xem lại. Hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$ và các hàm $a$ và $b$ phụ thuộc vào bản đồ, nhưng chúng triệt tiêu nhau: chúng xuất hiện trong tổng thứ nhất và trong tích phân đường với dấu ngược nhau. Và số vòng quay $2\pi$ đến từ mặt phẳng, nơi định lý Hopf (@thm:gpc-hopf) cho nó, rồi được mang sang mặt bằng phép biến dạng của @thm:lgb-turning-tangents-patch. Điều kiện $R$ nằm trong một bản đồ được dùng hai lần: cho hệ khung và cho định lý Green. Chương 10 bỏ điều kiện đó.

## Bán cầu

::: proposition prop:lgb-hemisphere (Bán cầu) {lean="none: Lean chỉ kiểm tra rằng độ cong trắc địa của xích đạo bằng 0, chứ không chứng minh miền x(D), góc quay của tiếp tuyến, tích phân đường hay tích phân của K trên bán cầu"}
Cho $R$ là nửa trên $z \ge 0$ của mặt cầu đơn vị $S^2$ với pháp tuyến hướng ra ngoài, và cho $\mathbf{x}(u, v) = (2u, \ 2v, \ 1 - u^2 - v^2)/(1 + u^2 + v^2)$, bản đồ từ cực nam của @prop:rsf-stereographic. Khi đó $R$ là miền đơn $\mathbf{x}(D)$ với $D$ là đĩa đơn vị, và dọc theo biên của nó, xích đạo chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống:

1. góc của tiếp tuyến so với $\mathbf{e}_1$ quay được $2\pi$, và $\oint a\,du + b\,dv = -2\pi$;
2. độ cong trắc địa bằng $0$, và $\iint_R K\,dA = 2\pi$.

Vậy ba số hạng của @eq:lgb-gauss-bonnet là $0$, $2\pi$ và $0$.
:::

::: proof
Pháp tuyến bản đồ tại $\mathbf{x}(0, 0) = (0, 0, 1)$ là $(0, 0, 1)$, pháp tuyến hướng ra ngoài, nên bản đồ là dương, vì nó liên thông. Tọa độ thứ ba $\ge 0$ đúng khi $u^2 + v^2 \le 1$, nên $R = \mathbf{x}(D)$, và đường tròn đơn vị được biến lên xích đạo. Theo @eq:rsf-stereo-metric bản đồ là đẳng nhiệt với $\lambda = 2/(1 + r^2)$, trong đó $r^2 = u^2 + v^2$. Vậy $\mathbf{e}_1 = \mathbf{x}_u/\lambda$ và $d\mathbf{x}$ là $\lambda$ nhân một phép quay, giữ nguyên góc giữa các vectơ của mặt phẳng. Góc của tiếp tuyến so với $\mathbf{e}_1$ là góc của tiếp tuyến của đường tròn đơn vị so với $(1, 0)$, và nó quay được $2\pi$.

Theo nhận xét trước @eq:lgb-isothermal, $a\,du + b\,dv = -(\log\lambda)_v\,du + (\log\lambda)_u\,dv$. Trên đường tròn đơn vị, với $u = \cos t$, $v = \sin t$, đây là đạo hàm của $\log\lambda$ theo bán kính hướng ra ngoài nhân $dt$. Vì $\log\lambda = \log 2 - \log(1 + r^2)$, đạo hàm này bằng $-2r/(1 + r^2) = -1$ tại $r = 1$. Vậy $\oint a\,du + b\,dv = -2\pi$.

Theo @eq:lgb-kappa-g tích phân của $\kappa_g$ là $2\pi - 2\pi = 0$. Xích đạo là một đường tròn lớn, nên nó là một đường trắc địa, và thật vậy $\kappa_g = 0$ tại mọi điểm nhờ phép đối xứng qua mặt phẳng $z = 0$, phép biến $R$ thành nửa dưới và giữ nguyên xích đạo. Trên mặt cầu đơn vị $K = 1$, và $\iint_R K\,dA$ là diện tích $2\pi$ của bán cầu.
:::

Cùng phép tính đó áp dụng cho mọi chỏm cầu $z \ge \sin v_0$. Biên của nó có độ cong trắc địa hằng $\tan v_0$ của @ex:lgb-latitude và độ dài $2\pi\cos v_0$, nên $\oint \kappa_g\,ds = 2\pi\sin v_0$, và chỏm cầu có diện tích $2\pi(1 - \sin v_0)$. Tổng bằng $2\pi$. @exr:lgb-latitude-region yêu cầu các chi tiết. @fig:lgb-opening cho thấy một miền có ba góc, và mục tiếp theo xét những miền như vậy.

::: check chk:lgb-theorem
1. Một miền đơn của mặt cầu đơn vị có biên trơn với $\oint \kappa_g\,ds = \pi$. Diện tích của nó là bao nhiêu?
2. Một đĩa bán kính $r$ trong mặt phẳng có biên với độ cong hằng $1/r$. Kiểm tra @eq:lgb-gauss-bonnet.
3. Một miền đơn có biên trơn nằm trên một mặt với $K \le 0$. Chứng minh rằng $\oint \kappa_g\,ds \ge 2\pi$.
:::
