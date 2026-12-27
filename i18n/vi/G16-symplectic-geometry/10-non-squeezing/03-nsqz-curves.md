---
title: "Chứng minh của Gromov"
source: content/G16-symplectic-geometry/10-non-squeezing/03-nsqz-curves.md
source_hash: "e50070c7"
translator: agent
reviewed_by: ""
---

Mục này suy ra định lý không nén được từ @thm:jhol-spheres-exist, một định lý mà cuốn sách này chỉ phát biểu. Chứng minh ngắn và cho thấy đĩa trong hình trụ tham gia vào ở đâu. Phần còn lại của chương không dùng chứng minh này: @sec:nsqz-periodic-orbits bắt đầu lại và chứng minh định lý với đầy đủ các bước.

## Ý tưởng

Hãy xem hình trụ là một đĩa nhân với $\mathbb{R}^{2n - 2}$. Ta khép đĩa lại thành một mặt cầu có diện tích gần như không đổi. Khi đó các mặt cầu nằm phía trên các điểm của $\mathbb{R}^{2n - 2}$ lấp đầy không gian, và mỗi mặt cầu có diện tích gần $\pi R^2$. Bây giờ hãy đặt hình cầu vào trong, và uốn các mặt cầu sao cho chúng chỉnh hình đối với cấu trúc của hình cầu. Diện tích của một mặt cầu như vậy chỉ phụ thuộc vào lớp của nó, nên diện tích vẫn gần $\pi R^2$. Một trong các mặt cầu đã uốn đi qua tâm của hình cầu. Phần của nó trong hình cầu là một đường cong chỉnh hình đi qua tâm, và một đường cong như vậy có diện tích ít nhất là $\pi r^2$. @fig:nsqz-sphere-in-ball cho thấy đường cong này.

::: figure fig:nsqz-sphere-in-ball {fig=g16-nsqz-sphere-in-ball width=0.95}
(a) Mặt cầu $S^2$ được vẽ như một đoạn thẳng đứng có hai đầu mút là cùng một điểm, và xuyến được vẽ như một đoạn nằm ngang. Ảnh của hình cầu có màu xanh lam. Mặt cầu chỉnh hình, màu cam, đi qua ảnh của tâm. (b) Phần của mặt cầu trong hình cầu, nhìn ngay trong hình cầu. Theo tính đơn điệu, diện tích của nó ít nhất là $\pi(r - \varepsilon)^2$.
:::

## Chứng minh

::: proof (Chứng minh @thm:nsqz-gromov từ @thm:jhol-spheres-exist)
Với $n = 1$, định lý suy ra từ diện tích, như @sec:nsqz-theorem cho thấy. Cho $n \ge 2$, và cho $\varphi \colon B^{2n}(r) \to Z(R)$ là một phép nhúng symplectic. Lấy $\varepsilon$ với $0 < \varepsilon < r$ và một số $b$ với $r - \varepsilon < b < r$. Ta chứng tỏ rằng
$$ \pi(r - \varepsilon)^2 \le \pi R^2 + \varepsilon . $$ {#eq:nsqz-gromov-epsilon}
Khi đó $\varepsilon \to 0$ cho $r \le R$.

*Bước 1: một không gian compact.* Cho $a = \pi R^2 + \varepsilon$, và cho $S^2$ là mặt cầu tròn trong $\mathbb{R}^3$ có diện tích $a$. Bán kính $\varrho$ của nó thỏa mãn $4\pi\varrho^2 = a$, và dạng diện tích của nó là $\sigma$. Ánh xạ
$$ z \mapsto \Bigl( z\sqrt{1 - \tfrac{|z|^2}{4\varrho^2}},\ \varrho - \tfrac{|z|^2}{2\varrho} \Bigr) \in \mathbb{C} \times \mathbb{R} , \qquad |z| < 2\varrho , $$ {#eq:nsqz-cap}
biến đĩa phẳng có diện tích $a$ thành mặt cầu bỏ đi một điểm. Đĩa $|z| \le s$ biến thành chỏm cầu có chiều cao $s^2/(2\varrho)$. Theo Archimedes, diện tích của chỏm là $2\pi\varrho \cdot s^2/(2\varrho) = \pi s^2$. Ánh xạ giao hoán với các phép quay, nên nó giữ nguyên dạng diện tích, nếu ta định hướng $S^2$ một cách thích hợp. Ta dùng nó trên đĩa $|z| < R$.

Tập $\varphi(\{ |z| \le b \})$ là compact. Vậy với một $L$ nào đó, các tọa độ $z_2, \dots, z_n$ của các điểm của nó có mọi phần thực và phần ảo nằm trong $(-\frac L2, \frac L2)$. Hình lập phương với các cạnh này đi đơn ánh vào xuyến $T = \mathbb{R}^{2n - 2}/L\mathbb{Z}^{2n - 2}$. Hai ánh xạ này, mỗi ánh xạ trên các tọa độ của nó, cùng cho một phép nhúng symplectic $\Psi \colon B^{2n}(b) \to M$ vào $M = S^2 \times T$ với dạng $\Omega = \sigma \oplus \omega_T$.

*Bước 2: một cấu trúc.* Trên tập mở $\Psi(B^{2n}(b))$, cho $J'$ là ảnh của $J_0$ qua $\Psi$. Nó tương thích với $\Omega$, vì $\Psi^*\Omega = \omega_0$. Tập $K = \Psi(\{ |z| \le r - \varepsilon \})$ là compact, và $J'$ được xác định trên một lân cận mở của $K$. Theo phần 3 của @thm:jhol-compatible, có một $J$ tương thích trên $M$ với $J = J'$ trên $K$.

*Bước 3: một mặt cầu.* Theo @thm:jhol-spheres-exist, có một mặt cầu $J$-chỉnh hình $u \colon S^2 \to M$ đi qua $\Psi(0)$ trong lớp $[S^2 \times \{c\}]$, với $\int_{S^2}u^*\Omega = a$.

*Bước 4: phần của nó trong hình cầu.* Tập $W = u^{-1}(\Psi(B^{2n}(r - \varepsilon)))$ là mở trong $S^2$. Cho $\Sigma'$ là thành phần của $W$ chứa một điểm $\zeta_0$ với $u(\zeta_0) = \Psi(0)$. Đặt $v = \Psi^{-1} \circ u \colon \Sigma' \to B^{2n}(r - \varepsilon)$. Đây là một ánh xạ $J_0$-chỉnh hình của một mặt Riemann liên thông, và $v(\zeta_0) = 0$. Ta kiểm tra các giả thiết khác của @thm:jhol-monotonicity.

Ánh xạ $v$ là ánh xạ riêng. Cho $C \subset B^{2n}(r - \varepsilon)$ là compact. Khi đó $u^{-1}(\Psi(C))$ là đóng trong $S^2$, nên nó compact. Nó nằm trong $W$. Thành phần $\Sigma'$ là đóng trong $W$, vì các thành phần khác là mở. Vậy $v^{-1}(C) = u^{-1}(\Psi(C)) \cap \Sigma'$ là compact.

Ánh xạ $v$ không là hằng. Nếu nó là hằng, thì $u = \Psi(0)$ trên $\Sigma'$, và cả trên bao đóng của $\Sigma'$. Vậy bao đóng nằm trong $W$. Nó liên thông, nên nó chính là $\Sigma'$. Khi đó $\Sigma'$ vừa mở vừa đóng trong $S^2$, và $u$ là hằng trên $S^2$. Điều này mâu thuẫn với $\int u^*\Omega = a > 0$.

*Bước 5: hai diện tích.* Định lý về tính đơn điệu cho $\int_{\Sigma'}v^*\omega_0 \ge \pi(r - \varepsilon)^2$. Dạng $u^*\Omega$ không âm tại mọi điểm, vì $\Omega(\xi, J\xi) \ge 0$ với mỗi vectơ tiếp xúc $\xi$. Vậy
$$ \pi(r - \varepsilon)^2 \le \int_{\Sigma'}u^*\Omega \le \int_{S^2}u^*\Omega = \pi R^2 + \varepsilon . $$
Đây là @eq:nsqz-gromov-epsilon.
:::

Chứng minh không hỏi $W$ trông như thế nào, hay $u$ có đơn ánh hay không. $W$ có thể là toàn bộ $S^2$ hay không? Không, vì khi đó $v$ sẽ là một đường cong chỉnh hình đóng trong $\mathbb{R}^{2n}$, và diện tích của một đường cong như vậy là $0$. Ta đã không cần đến nhận xét này.

::: example ex:nsqz-standard-sphere (Trường hợp của một phép bao hàm)
Cho $\varphi$ là phép bao hàm của $B^4(R)$ vào $Z(R)$. Lấy $J$ là cấu trúc tích $j \oplus J_0$ trên $S^2 \times T$. Mặt cầu đi qua tâm là $S^2 \times \{0\}$, và nó cắt ảnh của hình cầu theo đĩa phẳng $|z_1| < R$. Diện tích của đĩa là $\pi R^2$, và cận cho diện tích trở thành một đẳng thức. Ánh xạ @eq:nsqz-cap không chỉnh hình, nên $J$ này không phải là $J$ của chứng minh. Ví dụ chỉ cho thấy rằng không có khoảng trống nào giữa hai số.
:::

## Chứng minh dựa trên điều gì

Chứng minh lấy một sự kiện từ bên ngoài: với *mỗi* $J$ tương thích, qua *mỗi* điểm đều có một mặt cầu diện tích $a$. Ta chỉ chứng minh điều này cho các cấu trúc tích (@prop:jhol-product-spheres). Bước đi đến mọi cấu trúc cần giải tích elliptic và tính compact [@gromov1985; @mcduffsalamon2004]. Nếu ta không thể chọn $J$ một cách tự do, thì ta không thể làm cho nó bằng $J_0$ trong hình cầu, và định lý về tính đơn điệu sẽ không nói lên điều gì.

Chứng minh thứ hai thay mặt cầu bằng một quỹ đạo tuần hoàn. Nó cần các vòng trong $\mathbb{R}^{2n}$, các hệ số Fourier của chúng, một phương trình vi phân thường và bậc của một ánh xạ giữa các mặt cầu. Tất cả những điều này được chứng minh trong các cuốn trước.

::: check chk:nsqz-curves
1. Chứng minh dùng ở đâu việc $\varphi$ là symplectic, và ở đâu việc $\varphi$ là đơn ánh?
2. Vì sao ta lấy hình cầu bán kính $b$, với $b$ ở giữa $r - \varepsilon$ và $r$?
3. Diện tích của $S^2$ là $\pi R^2 + \varepsilon$. Chứng minh có còn đúng với một mặt cầu có diện tích $2\pi R^2$ hay không, và nó sẽ cho điều gì?
:::
