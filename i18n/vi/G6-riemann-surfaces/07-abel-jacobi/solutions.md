---
title: "Lời giải"
source: content/G6-riemann-surfaces/07-abel-jacobi/solutions.md
source_hash: "12e49f20"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ajac-torus
1. Điều kiện là $\frac{1}{2} + \frac{i}{2} - 2a \in \Lambda$. Vậy $a \in \frac{1}{4}(1 + i) + \frac{1}{2}\Lambda$, điều này cho bốn điểm của xuyến.
2. Một điểm gốc mới $p_1$ cộng thêm $\int_{p_1}^{p_0} dz$ vào mỗi tích phân. Tổng thay đổi $\deg D$ lần số này. Vậy với bậc $0$, không có gì thay đổi, và với bậc $1$, tổng thay đổi một hằng số $\int_{p_1}^{p_0} dz$.
3. Không có hàm nào như vậy. Vì $2q - 2p$ là ước chính, $5q - 5p$ tương đương tuyến tính với $q - p$, và $q - p$ không phải là ước chính.
:::

::: answer chk:ajac-homology-basis
1. Ta có $2 \, a \cdot a + 2 \, a \cdot b + b \cdot a + b \cdot b = 2 - 1 = 1$. Chúng lập thành một cơ sở, theo phần 2 của @prop:ajac-intersection.
2. Kết quả là $0$. Trong chứng minh của bổ đề, hai giao điểm cho $1$ và $-1$.
3. Cơ sở là $a_1 = c_1$, $b_1 = c_2$, $a_2 = c_1 + c_3$, $b_2 = c_4$, $a_3 = c_1 + c_3 + c_5$, $b_3 = c_6$. Khi đó $a_3 \cdot b_2 = c_3 \cdot c_4 + c_5 \cdot c_4 = 1 - 1 = 0$.
:::

::: answer chk:ajac-bilinear
1. Vế trái là $\int dz \wedge d\bar z = -2i \operatorname{Im} \tau$, vì $dz \wedge d\bar z = -2i \, dx \wedge dy$. Vế phải là $1 \cdot \bar\tau - \tau \cdot 1 = -2i \operatorname{Im} \tau$.
2. Nó không thể chỉ có các chu kỳ thực, vì khi đó vế trái của @eq:ajac-positivity sẽ bằng $0$. Mọi A-chu kỳ có thể là số thực: $\omega_1$ của cơ sở chuẩn hóa có các A-chu kỳ $1, 0, \dots, 0$.
3. Ma trận $\operatorname{Im} Z$ có phần tử $-1$ trên đường chéo, nên nó không xác định dương.
:::

::: answer chk:ajac-jacobian
1. Ta lấy liên hợp hệ thức $\sum_i r_i \int_{c_i} \omega = 0$ để được cùng hệ thức đó cho $\bar\omega$. Điều này cần $\bar r_i = r_i$.
2. Về mặt nhóm, $\operatorname{Jac} X \cong (\mathbb{R}/\mathbb{Z})^{2g}$, nên có $2^{2g}$ điểm như vậy.
3. Nó thay đổi $-2 A(p_1)$, trong đó $A$ có điểm gốc $p_0$.
:::

::: answer chk:ajac-abel
1. Hàm $\wp$ chẵn và có bậc $2$. Vậy $\wp^*[t] = [z] + [-z]$ với một $z$ nào đó, và tổng của hai điểm này bằng $0$ với mọi $t$.
2. Các tích phân $\int_X \eta \wedge \omega$ bằng $2 \pi i$ nhân $\sum_{k \geq 1} \int_{\gamma_k} \omega$. Đây là các chu kỳ, nhưng chúng không nhất thiết bằng $0$. Khi đó không có $G$ nào với $\bar\partial G = \eta$.
3. Hàm $f$ có một cực điểm, cấp $2$, nên bậc của nó là $2$. Khi $g \geq 2$, mặt $X$ là siêu eliptic, và $p$ và $q$ là các điểm phân nhánh của $f$.
:::

::: answer chk:ajac-inversion
1. Ta có $T^3 - 3T^2 + 3T - 1 = (T - 1)^3$, nên ước đó là $3 \cdot 1$, tức là điểm $1$ tính ba lần. Ánh xạ không đơn ánh gần $(1, 1, 1)$, vì $(1 + \varepsilon, 1, 1)$ và $(1, 1 + \varepsilon, 1)$ có cùng ảnh.
2. Ước $E$ không nhất thiết hữu hiệu. Định lý Riemann-Roch thay nó bằng một ước hữu hiệu trong cùng lớp.
3. Theo @thm:ajac-abel, $A_2(D) = 0$ nghĩa là $D \sim 2 \infty$. Ước $2 \infty$ là một ước chính tắc. Vậy các nghiệm là các ước $p + \sigma(p)$, trong đó có $2 \infty$ và $2 w_k$ với các điểm phân nhánh $w_k$.
:::

::: answer chk:ajac-theta
1. Theo @prop:ajac-theta-periodicity với $m = 2$, $\theta(z + 1 + 2\tau, \tau) = e^{-4 \pi i \tau - 4 \pi i z} \, \theta(z, \tau)$.
2. Mọi số hạng $e^{\pi i n^2 \tau}$ có giá trị tuyệt đối $1$, nên chúng không dần tới $0$.
3. Lấy $e = \frac{1}{2}(1 + i)$, hoặc số này cộng một phần tử của $\Lambda$. Với hàm cần tìm, lấy $a_1 = \frac{1}{2}$, $a_2 = \frac{1}{2} - 1$ và $b_1 = b_2 = 0$, để hai tổng bằng nhau. Nhờ chu kỳ $1$, hai thừa số của tử số trong @eq:ajac-theta-quotient bằng nhau, và $f(z) = \big( \theta(z - \frac{i}{2}, i) / \theta(z - \frac{1}{2}(1 + i), i) \big)^2$.
:::

## Bài tập

::: solution exr:ajac-torus-matrix
1. Ánh xạ $z \mapsto z/\omega_1$ song chỉnh hình lên $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ với $\tau = \omega_2/\omega_1$. Theo @prop:ajac-torus-period, các đường đi $t \mapsto [t\omega_1]$ và $t \mapsto [t\omega_2]$ lập thành một cơ sở chính tắc, $dz/\omega_1$ là chuẩn hóa, và $Z = (\omega_2/\omega_1)$.
2. Các chu kỳ của $dz$ dọc theo $a'$ và $b'$ là $1 + i$ và $i$, nên $\tau' = i/(1 + i) = \frac{1}{2}(1 + i)$. Điều này khớp với @eq:ajac-change khi $p = q = s = 1$ và $r = 0$.
:::

::: solution exr:ajac-torus-intersection
1. Ta có $a \cdot a = b \cdot b = 0$ và $a \cdot b = 1 = - b \cdot a$, nên tính song tuyến tính cho $ps - qr$.
2. Phương trình $3s - 5r = 1$ có nghiệm $s = 2$, $r = 1$, nên $d = a + 2b$.
3. Nếu $\gcd(p, q) = 1$ thì có $r, s$ với $ps - qr = 1$, và theo @prop:ajac-intersection, các lớp $pa + qb$ và $ra + sb$ lập thành một cơ sở. Nếu một số nguyên tố chia hết $p$ và $q$ thì nó chia hết định thức của $pa + qb$ và một lớp bất kỳ khác trong cơ sở $a, b$, nên định thức này không bằng $\pm 1$. Trường hợp $p = q = 0$ là rõ ràng.
:::

::: solution exr:ajac-sphere
1. Ta có $\Omega(\mathbb{P}^1) = 0$, nên $\operatorname{Jac} \mathbb{P}^1 = \mathbb{C}^0$ là một điểm, và $A$ là hằng.
2. Hàm cần tìm là $f(z) = z^2 (z - 1)/(z - i)^3$. Tại vô cùng nó nhận giá trị $1$, nên ở đó nó không có không điểm hay cực điểm. Mọi nghiệm khác có dạng $cf$ với $c \neq 0$.
3. Hàm có ước $p - q$ tồn tại, đó là $(z - p)/(z - q)$ với $p$ và $q$ hữu hạn. Hàm này có bậc $1$, và với $\mathbb{P}^1$ điều này không có gì mâu thuẫn. Ánh xạ $A$ cũng không phải là một phép dìm, vì không có vi phân chỉnh hình nào khác không tại $p$.
:::

::: solution exr:ajac-bilinear-check
Ta có $\theta \wedge \eta = (ps - qr) \, dz \wedge d\bar z$, nên vế trái là $-2i (ps - qr) \operatorname{Im} \tau$. Các chu kỳ là $A(\theta) = p + q$, $B(\theta) = p\tau + q\bar\tau$, $A(\eta) = r + s$ và $B(\eta) = r\tau + s\bar\tau$. Vậy
$$ (p + q)(r\tau + s\bar\tau) - (p\tau + q\bar\tau)(r + s) = ps \, (\bar\tau - \tau) + qr \, (\tau - \bar\tau) = -2i \, (ps - qr) \operatorname{Im} \tau . $$
:::

::: solution exr:ajac-symmetric
1. Phần 2 của @thm:ajac-bilinear cho $\omega'_i$ và $\omega'_j$ nói rằng $\sum_k (\mathcal{A}_{ki} \mathcal{B}_{kj} - \mathcal{B}_{ki} \mathcal{A}_{kj}) = 0$, tức là $\mathcal{A}^{\mathsf T} \mathcal{B} = \mathcal{B}^{\mathsf T} \mathcal{A} = (\mathcal{A}^{\mathsf T} \mathcal{B})^{\mathsf T}$. Ma trận $\mathcal{A}$ khả nghịch theo @prop:ajac-normalized. Với $M = \mathcal{A}^{-1}$, ma trận $M^{\mathsf T} (\mathcal{A}^{\mathsf T} \mathcal{B}) M = \mathcal{B} \mathcal{A}^{-1}$ đối xứng.
2. Ta có $a'_k \cdot b'_l = - b_k \cdot a_l = \delta_{kl}$, và các tích khác bằng $0$. Các lớp này lập thành một cơ sở. Với các vi phân chuẩn hóa cũ, các ma trận mới là $\mathcal{A}' = Z$ và $\mathcal{B}' = -I$. Vậy ma trận chu kỳ mới là $\mathcal{B}' \mathcal{A}'^{-1} = -Z^{-1}$.
:::

::: solution exr:ajac-torus-inverse
1. Một đường đi kín trên $X$ tương ứng với một đường đi kín trên $\mathbb{C}/\Lambda$, và tích phân của $\omega$ là tích phân của $dz$. Vậy các chu kỳ của $\omega$ là các phần tử của $\Lambda$. Với $p = \psi([z])$, lấy ảnh của một đường đi từ $[0]$ tới $[z]$. Khi đó $A(p) = [z]$, nên $A = \psi^{-1}$.
2. Hàm $f = y - mx - c$ chỉ có một cực điểm, tại $\infty$, cấp $3$. Các không điểm của nó là $p, q, r$ tính cả bội, nên $\operatorname{div} f = p + q + r - 3 \infty$. Theo @thm:ajac-abel, $A(p) + A(q) + A(r) = 3 A(\infty) = 0$.
:::

::: solution exr:ajac-sym-sphere
1. Ba số đó là các hệ số của $(aS + bT)(cS + dT)$. Mỗi dạng khác không $\alpha S^2 + \beta ST + \gamma T^2$ trên $\mathbb{C}$ là tích của hai dạng tuyến tính, duy nhất sai khác thứ tự và các vô hướng. Vậy ánh xạ được định nghĩa tốt và là song ánh. Trên các cặp điểm hữu hạn $(z_1 : 1), (z_2 : 1)$, nó là $(z_1 z_2 : z_1 + z_2 : 1)$. Các số $s_1 = z_1 + z_2$ và $s_2 = z_1 z_2$ là bản đồ @eq:ajac-symmetric-chart và cũng là các tọa độ afin của $\mathbb{P}^2$, nên ánh xạ song chỉnh hình ở đó. Với một cặp khác, chọn một ánh xạ tuyến tính khả nghịch của $\mathbb{C}^2$ làm cho cả hai điểm trở thành hữu hạn. Nó tác động lên các hệ số của các dạng toàn phương bởi một ánh xạ tuyến tính khả nghịch. Do đó nó tác động lên $\mathbb{P}^2$ bởi một ánh xạ song chỉnh hình, và trường hợp thứ nhất áp dụng được.
2. Đường chéo đi tới các dạng là bình phương. Đó là đường cônic $\beta^2 = 4 \alpha\gamma$. Với một điểm cố định $(a : b)$, ảnh tuyến tính theo $(c, d)$, nên nó là một đường thẳng. Đường thẳng này chỉ gặp đường cônic tại ảnh của $2 (a : b)$, nên nó là một tiếp tuyến.
:::

::: solution exr:ajac-theta-heat
1. Khi $\operatorname{Im} \tau \geq \lambda > 0$, số hạng có chỉ số $n$ có giá trị tuyệt đối không vượt quá $e^{- \pi \lambda n^2 + 2 \pi |n| |\operatorname{Im} z|}$. Tổng của các số này hữu hạn. Vậy chuỗi hội tụ đều trên mỗi nửa mặt phẳng $\operatorname{Im} \tau \geq \lambda$, và giới hạn là chỉnh hình.
2. Có thể lấy đạo hàm từng số hạng của các giới hạn đều địa phương của các hàm chỉnh hình. Trên số hạng $e^{\pi i n^2 \tau + 2 \pi i n z}$, toán tử $\partial/\partial\tau$ là phép nhân với $\pi i n^2$, và $\partial^2/\partial z^2$ là phép nhân với $-4 \pi^2 n^2 = 4 \pi i \cdot \pi i n^2$.
:::

::: solution exr:ajac-involution
1. Với $c \in \mathbb{C}$, hàm $x - c$ có ước $p + \sigma(p) - \infty_1 - \infty_2$, trong đó $p$ là một điểm nằm trên $c$. Theo @thm:ajac-abel, $A(p) + A(\sigma(p)) = A(\infty_1) + A(\infty_2)$ với mọi $p$ có $x$ hữu hạn. Với $p = \infty_1$, đẳng thức đúng vì $\sigma(\infty_1) = \infty_2$.
2. Cho $w$ là điểm gốc. Khi đó $A(w) + A(\sigma(w)) = 0$, nên hằng số bằng $0$. Một điểm phân nhánh $w_k$ được $\sigma$ giữ cố định, nên $2A(w_k) = 0$. Các ảnh khác nhau theo @thm:ajac-embedding. Hàm $y$ có ước $\sum_k w_k - (g + 1)(\infty_1 + \infty_2)$, và $A(\infty_1) + A(\infty_2) = 0$, nên $\sum_k A(w_k) = 0$.
:::

::: solution exr:ajac-fibres
1. Hàm $x - c$ có ước $p + \sigma(p) - 2\infty$, nên $A(p) + A(\sigma(p)) = 0$. Ngược lại, $A(p) + A(q) = 0$ cho $A(q) = A(\sigma(p))$, và $A$ là đơn ánh.
2. Theo @thm:ajac-inversion, có một $D$ như vậy. Giả sử $D \neq D'$ có cùng ảnh. Theo @prop:ajac-classes, có một $\omega \in \Omega(X)$ khác không triệt tiêu trên $D$. Vì $\deg D = 2 = \deg K$, ước $D = \operatorname{div} \omega$ là chính tắc. Ước $2\infty = \operatorname{div}(dx/y)$ cũng vậy, và $A_2(D) = A_2(2\infty) = 0$. Điều này bị loại trừ khi $x \neq 0$. Ước của $-x$ là $\sigma(p) + \sigma(q)$.
:::

::: solution exr:ajac-cut-open
1. Đa giác $P$ lồi và $\kappa^* \theta$ đóng trên một lân cận của $P$, mà ta có thể lấy là lồi, nên ở đó $\kappa^* \theta = dF$. Các đường cong có diện tích $0$ trong $X$, nên $\int_X \theta \wedge \eta$ là tích phân của $dF \wedge \kappa^* \eta = d(F \kappa^* \eta)$ trên $P$. Định lý Stokes trên đa giác cho tích phân trên $\partial P$, theo chiều ngược chiều kim đồng hồ.
2. Cho $x$ trên $a_i$ và $x'$ trên $a_i^{-1}$ có cùng ảnh. Khi đó $F(x') - F(x)$ là tích phân của $\kappa^* \theta$ dọc theo biên từ $x$ tới $x'$. Phần còn lại của $a_i$ sau $x$ và phần của $a_i^{-1}$ trước $x'$ triệt tiêu nhau, nên $F(x') - F(x) = B_i(\theta)$. Hai cạnh này cho
$$ \int_{a_i} F \eta - \int_{a_i} (F + B_i(\theta)) \, \eta = - B_i(\theta) A_i(\eta) . $$
Với $y$ trên $b_i$ và $y'$ trên $b_i^{-1}$, đường đi từ $y$ tới $y'$ chứa toàn bộ $a_i^{-1}$, nên $F(y') - F(y) = - A_i(\theta)$. Hai cạnh này cho $A_i(\theta) B_i(\eta)$. Lấy tổng theo $i$.
:::

::: solution exr:ajac-reciprocity
1. Theo @thm:hodg-singularities, có một vi phân với các cực điểm và thặng dư này. Trừ đi $\sum_i r_i \omega_i$, trong đó $r_i$ là tích phân của nó dọc theo $a_i$. Hiệu của hai nghiệm là chỉnh hình với mọi A-chu kỳ bằng $0$, nên nó bằng $0$ theo @prop:ajac-normalized.
2. Đặt $\kappa^* \omega_i = dF_i$ trên $P$, và viết $\theta = \theta_{pq}$. Trên biên, $\theta$ trơn, và phép tính trong phần 2 của @exr:ajac-cut-open chỉ dùng biên. Với cặp $\omega_i, \theta$, phép tính đó cho
$$ \int_{\partial P} F_i \, \kappa^* \theta = \sum_j \Big( \delta_{ij} \int_{b_j} \theta - Z_{ji} \int_{a_j} \theta \Big) = \int_{b_i} \theta . $$
Ở phần trong, $F_i \theta$ là một vi phân phân hình với các cực điểm $p$ và $q$ và các thặng dư $F_i(p)$ và $-F_i(q)$. Theo định lý Stokes, tích phân trên biên bằng $2 \pi i (F_i(p) - F_i(q)) = 2 \pi i \int_q^p \omega_i$.
3. Đặt $\Theta = \sum_k \theta_{p_k q_k}$. Vì $A(D) = 0$, có các số nguyên $m_i, n_i$ với $\sum_k \int_{q_k}^{p_k} \omega_i = m_i + \sum_j Z_{ij} n_j$ với mọi $i$. Đặt $\Theta' = \Theta - 2 \pi i \sum_j n_j \omega_j$. Khi đó
$$ \int_{a_i} \Theta' = - 2 \pi i \, n_i , \qquad \int_{b_i} \Theta' = 2 \pi i \Big( m_i + \sum_j Z_{ij} n_j \Big) - 2 \pi i \sum_j n_j Z_{ij} = 2 \pi i \, m_i . $$
Đa giác $P$ bỏ đi các cực điểm có thể biến dạng về biên của nó cùng với các đường tròn nhỏ quanh các cực điểm, nối với biên bằng các đoạn thẳng. Vậy mỗi đường đi kín tránh các cực điểm đồng điều với một tổng của các đường cong $a_i, b_i$ và các đường tròn nhỏ. Các thặng dư của $\Theta'$ là số nguyên, nên tích phân của nó dọc theo mỗi đường đi kín thuộc $2 \pi i \mathbb{Z}$. Khi đó $f = \exp \int \Theta'$ được định nghĩa tốt bên ngoài các cực điểm, và $df/f = \Theta'$. Gần một cực điểm có thặng dư $n$ với một bản đồ $z$, ta có $f = z^n u$ với $u$ chỉnh hình và khác $0$. Tại mọi điểm khác, $f$ chỉnh hình và khác $0$. Vậy $\operatorname{div} f = D$.
:::

::: solution exr:ajac-necessity
1. Gần một điểm $p$, cả $f$ và $\psi$ đều bằng $z^{D(p)}$ nhân một hàm trơn không có không điểm, với $D = \operatorname{div} f$. Vậy $u$ mở rộng được. Về mặt địa phương, $du/u = d \log u$ đóng. Với một đường đi kín $c$, tích phân $\int_c du/u = \int_{u \circ c} dw/w$ bằng $2 \pi i$ nhân một số vòng quấn quanh $0$.
2. Dạng $\omega$ có kiểu $(1, 0)$, nên chỉ phần kiểu $(0, 1)$ của $du/u$ đóng góp. Vì $\bar\partial f = 0$, phần này là $-\bar\partial\psi/\psi$. Bây giờ dùng @eq:ajac-weak-integral.
3. Dạng $\theta = \frac{1}{2 \pi i} du/u$ có các chu kỳ nguyên. Đặt $c = \sum_j (A_j(\theta) \, b_j - B_j(\theta) \, a_j)$. Theo @thm:ajac-bilinear, $\int_X \theta \wedge \omega = \int_c \omega$. Kết hợp với phần 2, $\sum_k \int_{\gamma_k} \omega = - \int_c \omega$ với mọi $\omega$, nên $A(D) = 0$ theo @eq:ajac-chain.
:::

::: solution exr:ajac-inversion-two
1. Cho $p = (x_1, y_1)$ và $q = (x_2, y_2)$ với $x_1 \neq x_2$ và $y_1 y_2 \neq 0$. Với $x$ là bản đồ tại cả hai điểm, đạo hàm của $A_2$ ứng với $\omega_1 = dx/y$, $\omega_2 = x \, dx/y$ có các hàng $(1/y_1, x_1/y_1)$ và $(1/y_2, x_2/y_2)$. Định thức của nó là $(x_2 - x_1)/(y_1 y_2) \neq 0$. Theo @thm:inverse-function, $H$ chứa một tập mở. Vì $\sigma^* \omega_j = - \omega_j$ và $\sigma(\infty) = \infty$, ta có $-A(p) = A(\sigma(p))$, nên $-H = H$.
2. Cho $u$ là đa thức bậc không quá $3$ với $u(x(p_i)) = y(p_i)$ với $i = 1, \dots, 4$. Hàm $y - u(x)$ khác $0$. Cực điểm duy nhất của nó là $\infty$, với cấp không quá $6$, vì ở đó $y$ có cấp $5$ và $x$ có cấp $2$. Vậy ước của nó là $p_1 + \dots + p_4 + r_1 + r_2 - 6\infty$, trong đó $r_1, r_2$ có thể là $\infty$. Theo điều kiện cần trong @thm:ajac-abel, $A(p_1) + \dots + A(p_4) = - A(r_1) - A(r_2) = A_2(\sigma(r_1) + \sigma(r_2)) \in H$.
3. Các bộ $(p_1, \dots, p_4)$ của phần 2 trù mật trong $X^4$, tổng là liên tục, và $H$ compact nên đóng. Vậy $A(p_1) + \dots + A(p_4) \in H$ với mọi bộ, tức là $H + H \subseteq H$. Ngoài ra $0 = A_2(2\infty) \in H$ và $-H = H$. Vậy $H$ là một nhóm con. Nó chứa một tập mở, nên nó mở, và các lớp kề của nó cũng mở. Không gian $\operatorname{Jac} X$ liên thông, nên $H = \operatorname{Jac} X$.
:::

::: solution exr:ajac-jacobi
1. Có $(N + 1)^3$ tổng $\sum_i n_i v_i$ với $0 \leq n_i \leq N$, chúng khác nhau và nằm trong một đĩa bán kính $CN$, trong đó $C = \sum_i |v_i|$. Phủ đĩa bằng $4N^2$ hình vuông cạnh $C$, và chia mỗi hình vuông thành $M^2$ hình vuông bằng nhau, trong đó $M^2 \leq N/5 < (M + 1)^2$. Số hình vuông nhỏ ít hơn $(N + 1)^3$, nên có hai tổng nằm trong cùng một hình vuông. Hiệu của chúng là một chu kỳ khác không có độ dài không quá $2C/M$, và số này dần tới $0$. Vậy có các chu kỳ khác không $w_n \to 0$. Nếu $f$ chỉnh hình tại $z_0$ thì $f(z_0 + w_n) = f(z_0)$ với mọi $n$ đủ lớn, và $f$ là hằng theo định lý đồng nhất.
2. Theo @ex:ajac-fifth-periods, các chu kỳ là $P_1 \mathbb{Z}[\zeta]$ với $P_1 \neq 0$. Vành $\mathbb{Z}[\zeta]$ chứa $\zeta + \zeta^{-1} = \frac{1}{2}(\sqrt{5} - 1)$, là một số vô tỉ. Vậy nó chứa một tập con $S$ trù mật trong $\mathbb{R}$, và $S + \zeta S$ trù mật trong $\mathbb{R} + \zeta\mathbb{R} = \mathbb{C}$.
3. Tập $U$ mở, vì $A(X)$ compact nên đóng. Cho $(u, v) \in U$ và $D = p_1 + p_2$. Ước này duy nhất theo @exr:ajac-fibres, vì $0 = A(\infty)$ bị loại trừ. Không điểm nào trong hai điểm là $\infty$, và $p_2 \neq \sigma(p_1)$. Ta chứng minh rằng $A_2$ có đạo hàm khả nghịch tại $D$. Nếu $p_1 \neq p_2$, một vectơ trong hạt nhân, như trong Bước 2 của @thm:ajac-inversion, là một dạng $\omega = t_1 \omega_1 + t_2 \omega_2$ có các không điểm tại $p_1$ và $p_2$. Nếu $p_1 = p_2$, viết $\omega_j = (h_{j0} + h_{j1} z + \cdots) \, dz$ trong một bản đồ $z$. Trong các tọa độ $s_1, s_2$, thành phần $j$ của $A_2$ là $h_{j0} s_1 + \frac{1}{2} h_{j1} (s_1^2 - 2s_2) + \cdots$, và các số hạng bị bỏ đi có đạo hàm $0$ tại $s = 0$. Vậy đạo hàm có các hàng $(h_{j0}, -h_{j1})$, và một hệ thức giữa chúng là một dạng $\omega$ có không điểm cấp ít nhất $2$ tại $p_1$. Trong cả hai trường hợp, $\omega \neq 0$ sẽ cho $D = \operatorname{div} \omega$, một ước chính tắc với $A_2(D) = 0$. Điều này bị loại trừ. Vậy $A_2$ có một nghịch đảo chỉnh hình gần $(u, v) \bmod \Lambda$ (@thm:inverse-function), và nghịch đảo này cho các ước gần $D$. Theo @eq:ajac-power-sum với $F = x$ và $F = x^2$, các tổng $x(p_1) + x(p_2)$ và $x(p_1)^2 + x(p_2)^2$ là các hàm chỉnh hình của ước, và tích $x(p_1) \, x(p_2)$ cũng vậy. Các hàm này chỉ phụ thuộc vào lớp của $(u, v)$, nên chúng bất biến dưới $\Lambda$.
:::

::: solution exr:ajac-riemann-zeros
Cho $\varepsilon_i$ là các vectơ đơn vị của $\mathbb{C}^g$, và viết $d\Theta/\Theta = \beta$.

1. Theo @exr:ajac-cut-open với $\theta = \omega_j$: nếu $x$ trên $a_i$ và $x'$ trên $a_i^{-1}$ có cùng ảnh thì $F(x') = F(x) + Z\varepsilon_i$. Nếu $y$ trên $b_i$ và $y'$ trên $b_i^{-1}$ có cùng ảnh thì $F(y') = F(y) - \varepsilon_i$. Theo @prop:ajac-theta-periodicity,
$$ \Theta(x') = e^{- \pi i Z_{ii} - 2 \pi i (F_i(x) - e_i)} \, \Theta(x) , \qquad \Theta(y') = \Theta(y) . $$
Vậy $\beta(x') = \beta(x) - 2 \pi i \, dF_i(x)$ và $\beta(y') = \beta(y)$.
2. Hàm $\Theta$ chỉnh hình đối với cấu trúc phức của $X$, và $\beta$ có một cực điểm đơn tại mỗi không điểm, với thặng dư là cấp của không điểm. Vậy $\int_{\partial P} \beta$ bằng $2 \pi i$ nhân số không điểm. Các cạnh $b_i$ và $b_i^{-1}$ triệt tiêu nhau. Các cạnh $a_i$ và $a_i^{-1}$ cho $2 \pi i \int_{a_i} dF_i = 2 \pi i$. Tổng theo $i$ là $2 \pi i g$.
3. Theo các thặng dư của $F_j \beta$, $2 \pi i \sum_k F_j(w_k) = \int_{\partial P} F_j \beta$. Đặt $n_i = \frac{1}{2 \pi i} \int_{a_i} \beta$. Đây là một số nguyên, vì $F$ thay đổi $\varepsilon_i$ dọc theo $a_i$, nên $\Theta$ có cùng giá trị tại hai đầu mút. Các cạnh $a_i$ và $a_i^{-1}$ cho
$$ \int_{a_i} \big( F_j \beta - (F_j + Z_{ij})(\beta - 2 \pi i \, dF_i) \big) = 2 \pi i \Big( \int_{a_i} F_j \, dF_i - Z_{ij} n_i + Z_{ij} \Big) . $$
Các cạnh $b_i$ và $b_i^{-1}$ cho $\delta_{ij} \int_{b_i} \beta$. Cho $y_j$ là điểm đầu của cạnh $b_j$. Dọc theo $b_j$, vectơ $F$ thay đổi $Z\varepsilon_j$, nên $\int_{b_j} \beta = - \pi i Z_{jj} - 2 \pi i (F_j(y_j) - e_j) + 2 \pi i \, n'_j$ với một số nguyên $n'_j$. Do đó
$$ \sum_k F_j(w_k) = e_j + \kappa_{0, j} + n'_j + \sum_i Z_{ji} (1 - n_i) , \qquad \kappa_{0, j} = \sum_i \int_{a_i} F_j \, dF_i - \tfrac{1}{2} Z_{jj} - F_j(y_j) . $$
Hai số hạng cuối của công thức thứ nhất lập thành một vectơ trong $\Lambda$, và $\kappa_0$ không phụ thuộc vào $e$.
:::

::: solution exr:ajac-compute
1. Với sáu chữ số,
$$ Z = \begin{pmatrix} -0.333333 + 0.942809 \, i & -0.333333 - 0.471405 \, i \\ -0.333333 - 0.471405 \, i & 0.666667 + 0.942809 \, i \end{pmatrix} , $$
điều này gợi ý $\frac{1}{3} \left( \begin{smallmatrix} -1 + 2\sqrt{2} \, i & -1 - \sqrt{2} \, i \\ -1 - \sqrt{2} \, i & 2 + 2\sqrt{2} \, i \end{smallmatrix} \right)$. Ma trận đối xứng, và $\operatorname{Im} Z$ có các trị riêng $\frac{1}{3}\sqrt{2}$ và $\sqrt{2}$.
2. Sai số lớn nhất của một phần tử vào khoảng $7 \cdot 10^{-4}$, $4 \cdot 10^{-7}$, $3 \cdot 10^{-10}$ và $2 \cdot 10^{-13}$. Thêm tám nút chia sai số cho hơn $1000$, nên sai số giảm theo cấp số nhân.
3. Sáu giá trị bằng $0$, sai khác sai số làm tròn. Đó là các điểm có $p^{\mathsf T} q$ lẻ. Việc ghép cặp $n$ với $-q - n$ cho thấy, như trong @prop:ajac-theta-zero, rằng sáu giá trị này bằng đúng $0$.
:::

::: solution exr:ajac-lean
Bổ đề thứ nhất thay đạo hàm của $\wp$ bằng hàm mà Mathlib gọi là `derivWeierstrassP`, và bổ đề thứ hai là phương trình vi phân.

```lean
import Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass

example (L : PeriodPair) (z : ℂ) (hz : z ∉ L.lattice) :
    deriv L.weierstrassP z ^ 2 =
      4 * L.weierstrassP z ^ 3 - L.g₂ * L.weierstrassP z - L.g₃ := by
  rw [L.deriv_weierstrassP, L.derivWeierstrassP_sq z hz]
```
:::
