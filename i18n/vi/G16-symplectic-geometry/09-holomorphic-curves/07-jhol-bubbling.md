---
title: "Bong bóng"
source: content/G16-symplectic-geometry/09-holomorphic-curves/07-jhol-bubbling.md
source_hash: "b0a0c88a"
translator: agent
reviewed_by: ""
---

Cho $u_1, u_2, \dots$ là các mặt cầu chỉnh hình thuộc cùng một lớp. Tất cả chúng có cùng năng lượng. Có một dãy con nào hội tụ không? Trên một đa tạp compact, các giá trị $u_k(\zeta)$ không thể chạy ra xa, nhưng các đạo hàm thì có thể. Mục này xem xét một họ đường cônic trong đó điều này xảy ra. Sau đó nó phát biểu định lý của Gromov, nói rằng không điều gì tệ hơn có thể xảy ra.

## Một họ đường cônic

Với $\varepsilon > 0$, cho $C_\varepsilon$ là đường cônic $xy = \varepsilon z^2$ trong $\mathbb{C}P^2$. Nó là ảnh của mặt cầu chỉnh hình
$$ u_\varepsilon(\zeta) = [\zeta^2 : \varepsilon : \zeta] , \qquad u_\varepsilon(\infty) = [1 : 0 : 0] . $$ {#eq:jhol-conic}
Trong bản đồ afin $z = 1$, đây là $x = \zeta$, $y = \varepsilon/\zeta$. Khi $\varepsilon \to 0$, phương trình trở thành $xy = 0$, một cặp đường thẳng gặp nhau tại điểm $o = [0 : 0 : 1]$. @fig:jhol-conics cho thấy các điểm thực. Nhưng một mặt cầu không thể trở thành hai mặt cầu một cách liên tục. Vậy đường thẳng thứ hai đi đâu?

::: figure fig:jhol-conics {fig=g16-jhol-conics width=0.6}
Các điểm thực của $xy = \varepsilon$ trong bản đồ $z = 1$, với $\varepsilon = 1$, $0.3$, $0.1$ và $0.01$. Đường hypebol cuối cùng gần như không khác hai trục, trừ ở gần gốc tọa độ.
:::

::: proposition prop:jhol-conics (Các đường cônic tách ra) {lean="none: Mathlib has no Fubini-Study form"}
1. Năng lượng của $u_\varepsilon$ là $2\pi$ với mỗi $\varepsilon > 0$.
2. Trên mỗi tập con compact của $S^2 \setminus \{0\}$, các ánh xạ $u_\varepsilon$ hội tụ cùng với mọi đạo hàm tới $u_0(\zeta) = [\zeta : 0 : 1]$, một tham số hóa của đường thẳng $y = 0$.
3. Trên mỗi tập con compact của $\mathbb{C}$, các ánh xạ $\eta \mapsto u_\varepsilon(\varepsilon\eta)$ hội tụ cùng với mọi đạo hàm tới $v(\eta) = [0 : 1 : \eta]$, một tham số hóa của đường thẳng $x = 0$.
4. Năng lượng của $u_\varepsilon$ trong đĩa $|\zeta|^2 < \tau$ là
$$ \pi \cdot \frac{2\tau^2 + \tau}{\tau^2 + \tau + \varepsilon^2} . $$ {#eq:jhol-conic-energy}
Với $\tau = \varepsilon$, nó là $\pi$.
:::

::: proof
*Phần 1.* Ánh xạ $[\zeta^2 : \varepsilon : \zeta]$ là ảnh của $[\zeta^2 : 1 : \zeta]$ qua $[x : y : z] \mapsto [x : \varepsilon y : z]$. Ánh xạ này của $\mathbb{C}P^2$ đồng luân với ánh xạ đồng nhất qua $[x : \lambda y : z]$ với $\varepsilon \le \lambda \le 1$ (hoặc $1 \le \lambda \le \varepsilon$). Vậy lớp của $u_\varepsilon$ là lớp của đường cônic của @sec:jhol-spheres, với năng lượng $2\pi$.

*Phần 2.* Với $\zeta \ne 0$ ta có $u_\varepsilon(\zeta) = [\zeta : \varepsilon/\zeta : 1] = [1 : \varepsilon/\zeta^2 : 1/\zeta]$. Dạng thứ nhất cho thấy sự hội tụ trên các tập $\delta \le |\zeta| \le \delta^{-1}$, trong bản đồ $z = 1$. Dạng thứ hai cho thấy sự hội tụ ở gần $\infty$, trong bản đồ $x = 1$ với tọa độ $1/\zeta$ trên $S^2$. Trong cả hai trường hợp, các tọa độ là các đa thức theo $\varepsilon$ với các hệ số trơn trên tập compact.

*Phần 3.* Ta có $u_\varepsilon(\varepsilon\eta) = [\varepsilon^2\eta^2 : \varepsilon : \varepsilon\eta] = [\varepsilon\eta^2 : 1 : \eta]$. Trong bản đồ $y = 1$, đây là một đa thức theo $\varepsilon$.

*Phần 4.* Cho $F(\zeta) = (\zeta^2, \varepsilon, \zeta)$. Phép chiếu của $\mathbb{C}^3 \setminus \{0\}$ lên mặt cầu đơn vị chia cho độ dài. Theo phép tính của @ex:darb-fs-chart, $u_\varepsilon^*\omega_{\mathrm{FS}} = d(F^*\alpha/|F|^2)$ với $\alpha_z(v) = \frac12\langle iz, v\rangle$. Trên đường tròn $|\zeta| = \sqrt\tau$, đạo hàm của $F$ theo góc là $(2i\zeta^2, 0, i\zeta)$. Vậy $F^*\alpha = \frac12(2|\zeta|^4 + |\zeta|^2) \, d\theta = \frac12(2\tau^2 + \tau) \, d\theta$, và $|F|^2 = \tau^2 + \varepsilon^2 + \tau$. Định lý Stokes cho @eq:jhol-conic-energy. Với $\tau = \varepsilon$, tử số và mẫu số đều là $2\varepsilon^2 + \varepsilon$.
:::

Một nửa năng lượng nằm trong đĩa $|\zeta| < \sqrt\varepsilon$, dù $\varepsilon$ nhỏ đến đâu. Trong bản đồ $y = 1$, ánh xạ là $\zeta \mapsto (\zeta^2/\varepsilon, \zeta/\varepsilon)$, nên đạo hàm của nó tại $0$ có độ dài $1/\varepsilon$. Nó bùng nổ tại đó. Giới hạn $u_0$ trên $S^2 \setminus \{0\}$ không thấy đĩa này và chỉ có năng lượng $\pi$. Phần năng lượng $\pi$ còn thiếu thuộc về $v$. Ta chỉ thấy nó qua một thấu kính phóng to đĩa theo hệ số $1/\varepsilon$. Đây là **hiện tượng tạo bong bóng** (bubbling): năng lượng tập trung tại một điểm của miền xác định, và một thang đo mới cho thấy một mặt cầu khác ở đó, *bong bóng*. @fig:jhol-bubble cho thấy hai phần này.

::: figure fig:jhol-bubble {fig=g16-jhol-bubble width=1.0}
(a) Năng lượng trong đĩa $|\zeta| < e^x$, chia cho $\pi$, với bốn giá trị của $\varepsilon$. Mỗi đường cong có một bậc thang từ $0$ lên $1$ ở gần $e^x = \varepsilon$ và một bậc thang từ $1$ lên $2$ ở gần $e^x = 1$. (b) Mặt cầu với $\varepsilon$ nhỏ có một cổ mảnh (neck), và trong giới hạn nó tách thành hai mặt cầu chạm nhau tại điểm $o$.
:::

Công thức cho thấy hai giới hạn lần lượt từng giới hạn một. Với $\tau$ cố định và $\varepsilon \to 0$, năng lượng tiến tới $\pi + \pi\tau/(1 + \tau)$. Số hạng thứ nhất là bong bóng, và số hạng thứ hai là năng lượng của $u_0$ trong đĩa.

::: example ex:jhol-neck (Cổ)
Cho $\varepsilon = 10^{-2}$. Bao nhiêu phần diện tích của $C_\varepsilon$ nằm trong hình cầu nhỏ $|x|^2 + |y|^2 < s^2$ của bản đồ $z = 1$ quanh $o$? Với $\tau = |\zeta|^2$, điều kiện là $\tau + \varepsilon^2/\tau < s^2$. Với $s^2 > 2\varepsilon$, đây là hình vành khăn giữa hai nghiệm $\tau_\pm = \frac12(s^2 \pm \sqrt{s^4 - 4\varepsilon^2})$. Tại các nghiệm, mẫu số của @eq:jhol-conic-energy là $\tau(1 + s^2)$, nên diện tích là
$$ \pi \cdot \frac{(2\tau_+ + 1) - (2\tau_- + 1)}{1 + s^2} = \frac{2\pi\sqrt{s^4 - 4\varepsilon^2}}{1 + s^2} . $$ {#eq:jhol-neck}
Với $s^2 = 0.1$, nó là $0.5597$. Hai đường thẳng giới hạn có diện tích $2\pi s^2/(1 + s^2) = 0.5712$ trong hình cầu này. Vậy diện tích không ở lại trong cổ: hình vành khăn $\tau_- < |\zeta|^2 < \tau_+$ dài trong thang đo $\log|\zeta|$, nhưng với $s$ nhỏ nó mang ít năng lượng.
:::

## Định lý của Gromov

Định lý tiếp theo nói rằng bong bóng là cách duy nhất làm cho tính compact không còn đúng. Ta phát biểu nó cho các mặt cầu và cho các cấu trúc có thể thay đổi theo $k$.

::: theorem thm:jhol-gromov-compactness (Tính compact Gromov, được phát biểu) {lean="none: Mathlib has no holomorphic curves in almost complex manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic đóng. Cho $J_k \to J$ là các cấu trúc hầu phức tương thích hội tụ trong tôpô $C^\infty$. Cho $u_k \colon S^2 \to M$ là các mặt cầu $J_k$-chỉnh hình với $E(u_k) \le C$ với một hằng số $C$. Khi đó, với một dãy con, có hữu hạn mặt cầu $J$-chỉnh hình $v_1, \dots, v_m$, các ánh xạ Möbius $\varphi_k^i$ và các tập hữu hạn $Z_i \subset S^2$ với $1 \le i \le m$ có các tính chất sau.

1. Với mỗi $i$, các ánh xạ $u_k \circ \varphi_k^i$ hội tụ tới $v_i$ cùng với mọi đạo hàm, đều trên các tập con compact của $S^2 \setminus Z_i$.
2. Không năng lượng nào bị mất: $E(u_k) \to E(v_1) + \dots + E(v_m)$. Với $k$ lớn, ta cũng có $[u_k] = [v_1] + \dots + [v_m]$.
3. Nếu $Z_i$ khác rỗng thì năng lượng tập trung tại một điểm của $Z_i$ là tổng các năng lượng của một số $v_j$ với $j \ne i$. Ít nhất một trong số đó không là hằng.
:::

Đây là **định lý compact Gromov cho đường cong chỉnh hình**. Năng lượng tập trung tại $\zeta \in Z_i$ là giới hạn, khi $\delta \to 0$, của các giới hạn của các năng lượng của $u_k \circ \varphi_k^i$ trong đĩa bán kính $\delta$ quanh $\zeta$ (trong bản đồ $1/\zeta$ nếu $\zeta = \infty$). Định lý này là của Gromov [@gromov1985]. Chuyên khảo [@mcduffsalamon2004] trình bày chi tiết về các mặt cầu. Ta không chứng minh nó. Trong ví dụ, $m = 2$, các ánh xạ là $v_1 = u_0$ và $v_2 = v$, và $\varphi^2_\varepsilon(\eta) = \varepsilon\eta$. Các tập là $Z_1 = \{0\}$ và $Z_2 = \{\infty\}$, và $\pi$ tập trung tại mỗi điểm trong hai điểm đó.

Các ánh xạ Möbius là cần thiết ngay cả khi không có bong bóng. Các mặt cầu $[k\zeta : 1]$ trong $\mathbb{C}P^1$ đều có cùng một ảnh, và chúng hội tụ tới một hằng bên ngoài $\zeta = 0$. Cách chọn $\varphi_k(\zeta) = \zeta/k$ sửa được điều này.

::: corollary cor:jhol-no-bubble (Không có bong bóng trong một lớp có diện tích nhỏ nhất) {lean="none: follows from a stated theorem that Mathlib does not have"}
Điều này suy ra từ @thm:jhol-gromov-compactness. Cho $(M, \omega)$, $J_k$ và $J$ như ở đó. Cho $A$ là lớp của một mặt cầu với $\omega(A) > 0$, và giả sử rằng không mặt cầu trơn $v$ nào trong $M$ có $0 < \omega([v]) < \omega(A)$. Cho $u_k$ là các $J_k$-mặt cầu thuộc lớp $A$. Khi đó có các ánh xạ Möbius $\varphi_k$ sao cho một dãy con của $u_k \circ \varphi_k$ hội tụ cùng với mọi đạo hàm trên $S^2$ tới một $J$-mặt cầu thuộc lớp $A$.
:::

::: proof
Các năng lượng là $E(u_k) = \omega(A)$, nên định lý áp dụng được. Mỗi $v_i$ không là hằng có năng lượng $\omega([v_i]) > 0$, do đó ít nhất là $\omega(A)$. Tổng các năng lượng là $\omega(A)$. Vậy đúng một $v_i$ không là hằng, chẳng hạn $v_1$. Nếu $Z_1$ khác rỗng thì sẽ có một ánh xạ thứ hai không là hằng, theo phần 3. Vậy $Z_1$ rỗng, và $u_k \circ \varphi_k^1 \to v_1$ trên toàn bộ $S^2$. Với $k$ lớn, hai ánh xạ ở gần nhau và vì vậy đồng luân, nên $[v_1] = A$.
:::

Trong $\mathbb{C}P^n$, lớp của một đường thẳng có diện tích symplectic dương nhỏ nhất, vì $\mathbb{C}P^1$ là khung $2$ chiều của $\mathbb{C}P^n$ và lớp của nó sinh ra $H_2(\mathbb{C}P^n)$ (@prop:cell-cpn). Vậy mỗi mặt cầu có diện tích symplectic $m\pi$ với một số nguyên $m$. Do đó các đường thẳng không tạo bong bóng, còn các đường cônic thì có thể.

::: check chk:jhol-bubbling
1. Với $\tau$ nào thì năng lượng trong @eq:jhol-conic-energy bằng $\frac32\pi$ trong giới hạn $\varepsilon \to 0$?
2. Tìm giới hạn của $u_\varepsilon(\sqrt\varepsilon\,\eta)$ trên các tập con compact của $\mathbb{C} \setminus \{0\}$. Nó cho thấy phần nào của bức tranh?
3. Có thể có ba mặt cầu khác hằng xuất hiện trong giới hạn của một dãy đường cônic trong $\mathbb{C}P^2$ không?
:::
