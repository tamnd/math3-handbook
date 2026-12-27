---
title: "Định lý chuẩn bị"
source: content/N15-several-complex-variables/07-weierstrass-preparation/03-wprp-preparation.md
source_hash: "2ad951cb"
translator: agent
reviewed_by: ""
---

Cho $f$ là một mầm chính quy cấp $k$ theo $z_n$. Với $z' = 0$, mầm này có một không điểm cấp $k$ tại $z_n = 0$. Ta theo dõi không điểm này khi $z'$ thay đổi. Để làm vậy, ta cần một đa đĩa mà các không điểm không thể thoát ra qua mặt bên.

::: definition def:wprp-good (Đa đĩa tốt) {lean="none: dựa trên def:wprp-regular"}
Cho $f$ chính quy cấp $k$ theo $z_n$. Một đa đĩa $P = P' \times D$ với $D = D(0, \rho)$ là *tốt* đối với $f$ nếu $f$ chỉnh hình ở gần $\bar P$ và

1. ta có $f(0, z_n) \ne 0$ với $0 < |z_n| \le \rho$;
2. ta có $f(z', z_n) \ne 0$ với mọi $z' \in \bar P'$ và mọi $z_n$ thỏa mãn $|z_n| = \rho$.
:::

Với $n = 1$, không gian của các $z'$ là một điểm, và điều kiện 2 suy ra từ điều kiện 1. Mọi tích phân trong chương này đều lấy trên phần $\bar P' \times \partial D$ của biên. @fig:wprp-polydisc cho thấy phần này.

::: figure fig:wprp-polydisc {fig=n15-wprp-polydisc width=0.9}
Một đa đĩa tốt trong mặt phẳng của $|z'|$ và $|z_n|$. Hàm không có không điểm trên cạnh đậm $|z_n| = \rho$. Các không điểm thuộc phần tô bóng, và chỉ có thể rời khỏi đa đĩa qua cạnh mà trên đó $|z'|$ lớn nhất.
:::

::: lemma lem:wprp-good (Sự tồn tại của các đa đĩa tốt) {lean="none: dựa trên def:wprp-good"}
Cho $f_1, \dots, f_m$ là các mầm chính quy theo $z_n$.

1. Có $\rho_0 > 0$ sao cho với mỗi $\rho \le \rho_0$, có $\delta > 0$ với tính chất sau: mỗi đa đĩa $P' \times D(0, \rho)$ có các bán kính theo $z'$ không vượt quá $\delta$ là tốt đối với mọi $f_j$. Vậy các đa đĩa tốt tạo thành một cơ sở lân cận của $0$. Nếu $P' \times D$ là tốt và $Q' \subseteq P'$ là một đa đĩa nhỏ hơn, thì $Q' \times D$ là tốt.
2. Cho $P' \times D$ là một đa đĩa tốt đối với $f$, và gọi $k$ là cấp của $f$ theo $z_n$. Với mỗi $z' \in \bar P'$, hàm $f(z', \cdot)$ có đúng $k$ không điểm trong $D$, tính cả cấp.
:::

::: proof
1. Các hàm $f_j(0, \cdot)$ không đồng nhất bằng $0$, nên các không điểm của chúng cô lập (@prop:cif-zeros-isolated). Chọn $\rho_0$ đủ nhỏ để mọi $f_j$ chỉnh hình ở gần các điểm $(0, z_n)$ có $|z_n| \le \rho_0$, và tại các điểm này không có không điểm nào khác ngoài $z_n = 0$. Cho $\rho \le \rho_0$. Tập các điểm mà tại đó mọi $f_j$ chỉnh hình là một lân cận mở của tập compact $\{0\} \times \bar D(0, \rho)$. Tập các điểm mà tại đó mọi $f_j$ đều khác $0$ là một lân cận mở của $\{0\} \times \partial D(0, \rho)$. Một tập mở chứa $\{0\} \times K$ với $K$ compact thì chứa $\{|z_j| \le \delta \text{ với } j < n\} \times K$ với một $\delta > 0$ nào đó. Khẳng định cuối cùng hiển nhiên từ định nghĩa.
2. Số không điểm là
$$ N(z') = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} \frac{\partial_n f(z', \zeta)}{f(z', \zeta)} \, d\zeta , $$ {#eq:wprp-number}
theo @thm:argp-power-sums. Hàm dưới dấu tích phân liên tục trên tập compact $\bar P' \times \partial D$, nên $N$ liên tục trên $\bar P'$. Hàm $N$ chỉ nhận các giá trị nguyên, và $\bar P'$ liên thông. Vậy $N(z') = N(0) = k$.
:::

::: definition def:wprp-weierstrass (Đa thức Weierstrass) {lean="none: thư viện có khái niệm này cho các đa thức trên một vành địa phương"}
Một **đa thức Weierstrass** bậc $k \ge 0$ theo $z_n$ là một đa thức
$$ W = z_n^k + a_1(z') \, z_n^{k - 1} + \dots + a_k(z') $$ {#eq:wprp-polynomial}
với $a_j \in \mathcal{O}_{n - 1}$ và $a_j(0) = 0$ với mọi $j$. Với $k = 0$, đó là $W = 1$.
:::

Vậy $W(0, z_n) = z_n^k$, và $W$ chính quy cấp $k$. Một đa thức Weierstrass bậc $k \ge 1$ bằng $0$ tại gốc tọa độ, nên không khả nghịch.

::: theorem thm:wprp-preparation (Định lý chuẩn bị Weierstrass) {lean="none: thư viện có dạng hình thức của định lý này cho các chuỗi lũy thừa một biến"}
Cho $f \in \mathcal{O}_n$ là một mầm chính quy cấp $k$ theo $z_n$.

1. Có đúng một phần tử khả nghịch $u \in \mathcal{O}_n$ và đúng một đa thức Weierstrass $W$ theo $z_n$ sao cho $f = uW$. Bậc của $W$ là $k$.
2. Cho $P = P' \times D$ là một đa đĩa tốt đối với $f$. Khi đó các hệ số $a_j$ của $W$ chỉnh hình ở gần $\bar P'$, phần tử khả nghịch $u$ chỉnh hình và không có không điểm ở gần $\bar P$, và $f = uW$ đúng ở gần $\bar P$. Với mỗi $z' \in \bar P'$, cả $k$ không điểm của $W(z', \cdot)$ đều thuộc $D$, và đó là các không điểm của $f(z', \cdot)$ trong $D$ với cùng các cấp. Nói riêng, $P$ là tốt đối với $W$.
:::

Đây là **định lý chuẩn bị Weierstrass**. Chứng minh dựng $W$ từ các không điểm của $f$ trên mỗi điểm $z'$. Các tổng lũy thừa của các không điểm là các tích phân, nên chỉnh hình theo $z'$, và các hệ số là các đa thức theo các tổng lũy thừa. Sau đó thêm một tích phân nữa cho thấy rằng $f/W$ chỉnh hình.

::: proof
*Đa thức.* Cho $P$ là một đa đĩa tốt đối với $f$. Các điều kiện của @def:wprp-good đúng trên một tập compact, nên có một tập mở $V' \supseteq \bar P'$ sao cho $f$ chỉnh hình ở gần $\bar V' \times \bar D$ và không có không điểm trên $\bar V' \times \partial D$. Ta lấy $V'$ là một đa đĩa lớn hơn một chút. Khi đó $V' \times D$ là tốt đối với $f$. Với $z' \in V'$, gọi $w_1(z'), \dots, w_k(z')$ là các không điểm của $f(z', \cdot)$ trong $D$, lặp lại theo cấp của chúng. Theo @lem:wprp-good, có $k$ không điểm. Các tổng lũy thừa của chúng là
$$ s_m(z') = \sum_{i = 1}^{k} w_i(z')^m = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} \zeta^m \, \frac{\partial_n f(z', \zeta)}{f(z', \zeta)} \, d\zeta , $$ {#eq:wprp-power-sums}
theo @thm:argp-power-sums. Hàm dưới dấu tích phân liên tục theo $(z', \zeta)$ và chỉnh hình theo mỗi $z_j$. Vậy $s_m$ liên tục, và theo @prop:cif-integral-holomorphic, $s_m$ chỉnh hình theo mỗi $z_j$. Theo @thm:hsev-equivalent, $s_m$ chỉnh hình trên $V'$.

Đặt $W(z) = \prod_{i = 1}^{k} (z_n - w_i(z')) = z_n^k + a_1(z') \, z_n^{k - 1} + \dots + a_k(z')$. Khi đó $a_m$ bằng $(-1)^m$ nhân với đa thức đối xứng sơ cấp thứ $m$ của các $w_i(z')$, và các hằng đẳng thức Newton (@prop:splf-newton-identities) nói rằng
$$ m \, a_m = - \left( s_m + a_1 s_{m - 1} + \dots + a_{m - 1} s_1 \right) , \qquad 1 \le m \le k . $$ {#eq:wprp-newton-formulas}
Ta có thể chia cho $m$, nên bằng quy nạp, mỗi $a_m$ là một đa thức theo $s_1, \dots, s_m$, và do đó chỉnh hình trên $V'$. Với $z' = 0$, mọi $w_i$ đều bằng $0$, nên $a_m(0) = 0$.

*Phần tử khả nghịch.* Với $z' \in V'$ cố định, các hàm $f(z', \cdot)$ và $W(z', \cdot)$ có cùng các không điểm trong $D$ với cùng các cấp. Vậy thương của chúng thác triển thành một hàm chỉnh hình của $z_n \in D$ không có không điểm. Gọi hàm này là $u(z', \cdot)$. Theo @thm:cif-integral-formula trên đường tròn, nơi $W$ khác $0$,
$$ u(z', z_n) = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} \frac{f(z', \zeta)}{W(z', \zeta)} \, \frac{d\zeta}{\zeta - z_n} , \qquad |z_n| < \rho . $$ {#eq:wprp-unit}
Vế phải liên tục theo $(z', z_n)$ và chỉnh hình theo từng biến, nên $u$ chỉnh hình trên $V' \times D$. Ở gần các điểm có $|z_n| = \rho$, thương $f/W$ chỉnh hình và không có không điểm. Thương này trùng với $u$ ở nơi cả hai đều xác định. Vậy $u$ chỉnh hình và không có không điểm ở gần $\bar P$, và $f = uW$. Ta đã chứng minh phần 2 cho $W$ này, và sự tồn tại trong phần 1.

*Tính duy nhất.* Giả sử $f = u_1W_1$, trong đó $u_1$ cũng là một phần tử khả nghịch và $W_1$ cũng là một đa thức Weierstrass, có bậc $k_1$. Khi đó $f(0, z_n) = u_1(0, z_n) \, z_n^{k_1}$, nên $k_1 = k$. Chọn một đa đĩa $P$ tốt đối với $f$ và đủ nhỏ để $u, W, u_1, W_1$ chỉnh hình ở gần $\bar P$, với $f = uW = u_1W_1$, và để $u$ và $u_1$ không có không điểm ở đó. Với $z' \in P'$, các không điểm của $W_1(z', \cdot)$ trong $D$ là các không điểm của $f(z', \cdot)$ với cùng các cấp, và có $k$ không điểm như vậy. Vậy mọi không điểm của đa thức $W_1(z', \cdot)$ bậc $k$ đều thuộc $D$. Điều tương tự đúng cho $W$. Do đó $W_1(z', \cdot)$ và $W(z', \cdot)$ là các đa thức monic có cùng các không điểm với cùng các cấp, nên chúng bằng nhau. Vậy $W_1 = W$. Khi đó $W(u - u_1) = 0$ và $\mathcal{O}_n$ là một miền nguyên, nên $u_1 = u$.
:::

Nếu $f(z', z_n)$ chính quy cấp 1, thì $W = z_n - h(z')$, và $f = 0$ là đồ thị của hàm chỉnh hình $h$. Đây là định lý hàm ẩn cho một phương trình, và @exr:wprp-implicit chứng minh định lý đó theo cách này.

::: example ex:wprp-exponential (Đa thức của $e^w - 1 - w + z$)
Ta tính các hệ số trong @eq:wprp-coefficients. Hàm $2(e^w - 1 - w)/w^2 = 1 + \frac{w}{3} + \cdots$ có giá trị 1 tại $w = 0$. Vậy ở gần $0$, hàm này có một căn bậc hai chỉnh hình với giá trị 1 tại $0$, và $s = w \sqrt{2(e^w - 1 - w)/w^2}$ là một hàm chỉnh hình của $w$ có đạo hàm bằng 1 tại $0$. Phương trình $e^w - 1 - w + z = 0$ nói rằng
$$ \frac{s^2}{2} = -z . $$
Hàm ngược $w = \omega(s)$ chỉnh hình ở gần $s = 0$. Nếu $s$ là nghiệm của $s^2 = -2z$, thì hai không điểm là $\omega(s)$ và $\omega(-s)$. Ta tìm $\omega$ từ $\omega' (e^{\omega} - 1) = s$, từng số hạng một:
$$ \omega(s) = s - \frac{s^2}{6} + \frac{s^3}{36} - \frac{s^4}{270} + \frac{s^5}{4320} + \frac{s^6}{17010} + \cdots . $$ {#eq:wprp-omega}
Trong tổng $\omega(s) + \omega(-s)$, các lũy thừa lẻ triệt tiêu. Với $s^2 = -2z$, ta được
$$ -a_1 = 2\left( -\frac{s^2}{6} - \frac{s^4}{270} + \frac{s^6}{17010} \right) + \cdots = \frac{2}{3} z - \frac{4}{135} z^2 - \frac{8}{8505} z^3 + \cdots . $$
Viết $\omega = E + O$ với phần chẵn $E$ và phần lẻ $O$. Khi đó $a_2 = \omega(s)\omega(-s) = E^2 - O^2$, tức là
$$ -s^2 + \left( \frac{1}{36} - \frac{1}{18} \right) s^4 + \left( \frac{1}{810} - \frac{1}{1296} - \frac{1}{2160} \right) s^6 + \cdots = 2z - \frac{1}{9} z^2 + 0 \cdot z^3 + \cdots . $$
:::

Các không điểm $\omega(\pm s)$ là các chuỗi lũy thừa theo $\sqrt{z}$. @sec:wprp-puiseux chỉ ra rằng điều tương tự xảy ra với mỗi đa thức Weierstrass bất khả quy của hai biến.

::: check chk:wprp-preparation
1. Đa thức Weierstrass nào ứng với $f(z, w) = w^3$, và đa thức nào ứng với $f(z, w) = (1 + z + w)(w^2 - z)$?
2. Vì sao đa đĩa $\{|z| < 0.28\} \times \{|w| < 1\}$ là tốt đối với $e^w - 1 - w + z$?
:::
