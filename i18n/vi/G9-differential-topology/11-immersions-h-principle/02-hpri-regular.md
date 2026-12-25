---
title: "Đồng luân chính quy"
source: content/G9-differential-topology/11-immersions-h-principle/02-hpri-regular.md
source_hash: "6c2d32d1"
translator: agent
reviewed_by: ""
---

Những phép dìm nào có thể được di chuyển thành nhau? Với các đường cong đóng trong mặt phẳng, một số nguyên cho câu trả lời, còn với các đường cong đóng trong không gian thì hoàn toàn không có vật cản nào.

## Hai định nghĩa

Trong chương này, $M$ là một đa tạp có số chiều $m$ và $N$ là một đa tạp có số chiều $n$, cả hai đều không có biên.

::: definition def:hpri-regular-homotopy (Đồng luân chính quy) {lean="none: Mathlib có các phép dìm giữa các đa tạp, nhưng không có đồng luân qua các phép dìm"}
Cho $f_0, f_1 \colon M \to N$ là các phép dìm. Một **đồng luân chính quy** từ $f_0$ đến $f_1$ là một [[smooth-homotopy|đồng luân trơn]] $H \colon M \times \mathbb{R} \to N$ từ $f_0$ đến $f_1$ sao cho $H_t$ là một phép dìm với mỗi $t \in [0, 1]$. Khi đó ta nói các phép dìm $f_0$ và $f_1$ *đồng luân chính quy với nhau*.
:::

Cũng như với các đồng luân trơn, chỉ các thời điểm trong $[0, 1]$ là đáng kể. Dùng hàm bậc thang trơn $h$ của @eq:pou-step, ta thay $H_t$ bằng $H_{h(3t - 1)}$. Đồng luân mới là hằng khi $t \leq 1/3$ và khi $t \geq 2/3$. Vậy có thể nối hai đồng luân chính quy thành một, và đồng luân chính quy với nhau là một quan hệ tương đương.

Vi phân của một phép dìm là một [[bundle-homomorphism|đồng cấu phân thớ]] $TM \to TN$ đơn ánh trên mỗi thớ. Bây giờ ta quên đi rằng nó là một vi phân.

::: definition def:hpri-formal-immersion (Phép dìm hình thức) {lean="none: Mathlib không có kiểu của các đồng cấu phân thớ đơn ánh giữa hai phân thớ tiếp xúc"}
Một **phép dìm hình thức** từ $M$ vào $N$ là một cặp $(f, A)$ gồm một ánh xạ trơn $f \colon M \to N$ và một đồng cấu phân thớ trơn $A \colon TM \to TN$ trên $f$ sao cho mọi ánh xạ $A_x \colon T_xM \to T_{f(x)}N$ đều đơn ánh. Nó là *holonomic* nếu $A = df$.

Một *đồng luân* của các phép dìm hình thức là một họ $(f_t, A_t)$, $0 \leq t \leq 1$, gồm các phép dìm hình thức phụ thuộc trơn vào $(x, t)$.
:::

Các phép dìm hình thức holonomic chính là các phép dìm. Một đồng luân chính quy $H$ cho đồng luân $(H_t, dH_t)$ của các phép dìm hình thức. Chiều ngược lại là chủ đề của chương này: một đồng luân của các phép dìm hình thức từ $df_0$ đến $df_1$ có cho một đồng luân chính quy hay không? Câu hỏi chỉ có nghĩa khi $m \leq n$, vì khi $m > n$ thì không có ánh xạ tuyến tính đơn ánh $T_xM \to T_yN$ nào. @fig:hpri-formal cho thấy một phép dìm hình thức không holonomic. @lem:hpri-smoothing sẽ cho thấy rằng nếu các đồng luân chỉ liên tục thì cũng không có gì khác.

::: figure fig:hpri-formal {fig=g9-hpri-formal width=1.0}
Một phép dìm hình thức của một mặt vào không gian. (a) Các mặt phẳng $A_x(T_xM)$ là các mặt phẳng tiếp xúc của mặt: cặp này là holonomic. (b) Cùng ánh xạ đó với một trường mặt phẳng khác. Mỗi mặt phẳng được quay ra khỏi mặt phẳng tiếp xúc, nhưng ánh xạ $T_xM \to \mathbb{R}^3$ vẫn đơn ánh.
:::

## Chỉ số quay

Ta viết một điểm của mặt phẳng như một số phức và lấy $S^1 = \mathbb{R}/\mathbb{Z}$. Vậy một đường cong đóng chính quy là một phép dìm $S^1 \to \mathbb{C}$, hay một hàm trơn $c \colon \mathbb{R} \to \mathbb{C}$ với $c(s + 1) = c(s)$ và $c'(s) \neq 0$. *Vòng tiếp tuyến* của nó là $c'/|c'| \colon S^1 \to S^1$.

Theo phép nâng đường (@prop:fgrp-path-lifting), có một hàm liên tục $u \colon \mathbb{R} \to \mathbb{R}$ với
$$ c'(s) = |c'(s)| \, e^{i u(s)} . $$ {#eq:hpri-angle}
Hàm $u$ trơn, vì $u \mapsto e^{iu}$ là một vi phôi địa phương lên đường tròn. Hàm này là duy nhất, sai khác một hằng số trong $2\pi\mathbb{Z}$. Ta gọi nó là một *góc* của $c$.

::: definition def:hpri-turning (Chỉ số quay) {lean="none: Mathlib không có bậc của một vòng trong đường tròn và không có chỉ số quay"}
*Chỉ số quay* của một đường cong đóng chính quy $c$ là [[loop-degree|bậc]] của vòng tiếp tuyến của nó. Vậy đó là số nguyên
$$ \operatorname{tn}(c) = \frac{u(1) - u(0)}{2\pi} $$ {#eq:hpri-turning}
với một góc $u$ của $c$.
:::

::: proposition prop:hpri-turning (Các tính chất của chỉ số quay) {lean="none: Mathlib không có chỉ số quay"}
Cho $c$ là một đường cong đóng chính quy với một góc $u$.

1. Ta có $u(s + 1) - u(s) = 2\pi \operatorname{tn}(c)$ với mỗi $s$. Vậy $\operatorname{tn}(c)$ không phụ thuộc vào điểm gốc.
2. Với đường cong $\bar{c}(s) = c(-s)$ và với ảnh gương $c^*$ của $c$ qua một đường thẳng, $\operatorname{tn}(\bar{c}) = \operatorname{tn}(c^*) = -\operatorname{tn}(c)$.
3. Các đường cong đồng luân chính quy với nhau có cùng chỉ số quay.
:::

::: proof
1. Vì $c'$ có chu kỳ $1$, hàm liên tục $u(s + 1) - u(s)$ có các giá trị trong $2\pi\mathbb{Z}$. Vậy nó là hằng, và tại $s = 0$ nó bằng $2\pi \operatorname{tn}(c)$. Một góc khác chỉ khác $u$ một hằng số, và hằng số này triệt tiêu trong hiệu.

2. Ta có $\bar{c}'(s) = -c'(-s)$, nên $u(-s) + \pi$ là một góc của $\bar{c}$. Góc này thay đổi một lượng $u(-1) - u(0) = -2\pi \operatorname{tn}(c)$. Phép phản xạ qua một đường thẳng có dạng $z \mapsto a \bar{z} + b$ với $a = e^{i\alpha}$. Vậy $\alpha - u$ là một góc của $c^*$.

3. Với một đồng luân chính quy $c_t$, ánh xạ $(s, t) \mapsto c_t'(s) / |c_t'(s)|$ là một đồng luân của các vòng trong đường tròn. Vậy bậc không đổi (@lem:fgrp-degree-homotopy).
:::

::: example ex:hpri-turning (Các chỉ số quay)
Với $k \neq 0$, đường cong $e^{2\pi i k s}$ chạy $|k|$ lần quanh đường tròn, theo chiều âm nếu $k < 0$. Đạo hàm của nó là $2\pi i k \, e^{2\pi i k s}$, nên chỉ số quay của nó là $k$. Nói riêng, đường tròn và đường tròn với chiều ngược lại có các chỉ số quay $1$ và $-1$. Theo @prop:hpri-turning, không có đồng luân chính quy nào trong mặt phẳng lộn mặt trong của đường tròn ra ngoài.

Hình số tám $c(s) = \bigl( \sin 2\pi s, \sin 4\pi s \bigr)$ có $c'(s) = 2\pi (\cos 2\pi s, 2\cos 4\pi s)$. Nếu $\cos 2\pi s = 0$ thì $\cos 4\pi s = -1$, nên $c$ chính quy. Ngoài ra $c'(-s) = c'(s)$. Vậy $u(-s) - u(s)$ là hằng, và nó bằng $0$ tại $s = 0$. Từ đó $u(1/2) = u(-1/2)$, và chỉ số quay bằng $0$. @fig:hpri-turning cho thấy các đường cong với bốn chỉ số quay khác nhau.
:::

::: figure fig:hpri-turning {fig=g9-hpri-turning width=1.0}
Bốn đường cong đóng chính quy với một số hướng tiếp tuyến của chúng, và ở dưới mỗi đường cong là vòng tiếp tuyến của nó dưới dạng góc $u / 2\pi$. (a) Hình số tám có chỉ số quay $0$. (b) Một hình bầu dục có chỉ số quay $1$. (c) Một đường cong với một vòng nhỏ bên trong có chỉ số quay $2$. (d) Một đường tròn với chiều âm có chỉ số quay $-1$.
:::

## Các đường cong trong mặt phẳng

::: theorem thm:hpri-whitney-graustein (Định lý Whitney-Graustein) {lean="none: Mathlib không có chỉ số quay và không có đồng luân chính quy"}
Hai đường cong đóng chính quy trong mặt phẳng đồng luân chính quy với nhau khi và chỉ khi chúng có cùng chỉ số quay.
:::

Với mỗi số nguyên $k$ có một đường cong có chỉ số quay $k$, theo @ex:hpri-turning. Vậy **định lý Whitney-Graustein** nói rằng các lớp của các đường cong đóng chính quy tương ứng với các số nguyên.

::: proof
*Kế hoạch.* Một chiều là @prop:hpri-turning. Với chiều kia, ta đưa cả hai đường cong về một dạng chuẩn tắc. Sau đó ta nối hai *góc* bằng một đoạn thẳng, và tìm lại các đường cong bằng cách lấy tích phân. Tích phân của một hàm tuần hoàn không tuần hoàn, trừ khi trung bình bằng $0$, nên ta trừ đi trung bình. Ta phải chứng tỏ rằng việc này không làm cho đạo hàm bằng $0$.

*Dạng chuẩn tắc.* Cho $c$ là một đường cong chính quy có độ dài $L$ và chỉ số quay $k$. Các đồng luân sau là chính quy.

- Nhân $c$ với các số từ $1$ đến $1/L$. Bây giờ độ dài là $1$.
- Đặt $\sigma(s) = \int_0^s |c'|$. Đây là một vi phôi của $\mathbb{R}$ với $\sigma(s + 1) = \sigma(s) + 1$. Các hàm $\varphi_r(s) = (1 - r) s + r \sigma^{-1}(s)$ có đạo hàm dương và $\varphi_r(s + 1) = \varphi_r(s) + 1$. Vậy $c \circ \varphi_r$, $0 \leq r \leq 1$, là một đồng luân chính quy từ $c$ đến một đường cong với $|c'| = 1$.
- Đổi điểm gốc: $c(s + rb)$ với $0 \leq r \leq 1$ và một số $b$ cố định. Sau đó quay $c$ và tịnh tiến nó.

Nhờ hai bước cuối, ta có thể giả sử $c(0) = 0$ và $c'(s) = e^{iu(s)}$ với $u(0) = 0$. Nếu $k = 0$ thì góc $u$ có chu kỳ $1$. Trong trường hợp này, ta chọn điểm gốc mới là một điểm mà tại đó $u$ đạt giá trị lớn nhất. Sau phép quay, $u(0) = 0$ và $u \leq 0$.

*Đồng luân.* Cho $c_0$ và $c_1$ ở dạng chuẩn tắc, có cùng chỉ số quay $k$ và có các góc $u_0$ và $u_1$. Với $0 \leq r \leq 1$, đặt
$$ u_r = (1 - r) u_0 + r u_1, \qquad m_r = \int_0^1 e^{i u_r(s)} \, ds, \qquad c_r(s) = \int_0^s \bigl( e^{i u_r(\sigma)} - m_r \bigr) \, d\sigma . $$ {#eq:hpri-wg}
Vì $u_r(s + 1) = u_r(s) + 2\pi k$, hàm $e^{iu_r}$ có chu kỳ $1$. Hàm dưới dấu tích phân có chu kỳ $1$ và trung bình $0$, nên $c_r$ có chu kỳ $1$. Nó trơn theo $(r, s)$. Với $r = 0$, ta có $m_0 = \int_0^1 c_0' = 0$, nên @eq:hpri-wg cho lại $c_0$, và theo cùng cách cho lại $c_1$.

*Hàm $u_r$ không phải là hằng.* Với $k \neq 0$, điều này suy ra từ $u_r(1) - u_r(0) = 2\pi k$. Cho $k = 0$, và giả sử $u_r$ là hằng. Khi đó $u_r = u_r(0) = 0$. Cả $(1 - r) u_0$ và $r u_1$ đều $\leq 0$, nên cả hai bằng $0$. Ít nhất một trong hai số $1 - r$ và $r$ khác $0$, nên $u_0 = 0$ hoặc $u_1 = 0$ ở mọi nơi. Đường cong có góc này là $c_i(s) = s$, và nó không đóng. Đây là một mâu thuẫn.

*Đường cong $c_r$ chính quy.* Ta chứng tỏ rằng $|m_r| < 1$. Khi đó $c_r'(s) = e^{iu_r(s)} - m_r \neq 0$. Viết $m_r = |m_r| e^{i\alpha}$. Khi đó
$$ |m_r| = \int_0^1 \operatorname{Re} \bigl( e^{i(u_r(s) - \alpha)} \bigr) \, ds = \int_0^1 \cos \bigl( u_r(s) - \alpha \bigr) \, ds . $$
Hàm liên tục dưới dấu tích phân không vượt quá $1$. Nó không bằng $1$ ở mọi nơi, vì nếu thế thì mọi giá trị của $u_r$ đều nằm trong $\alpha + 2\pi\mathbb{Z}$ và $u_r$ là hằng. Vậy tích phân nhỏ hơn $1$.
:::

Với $k = 0$, việc chọn điểm gốc là quan trọng. Nếu không chọn như vậy thì có thể xảy ra $u_1 = -u_0$, và khi đó $u_{1/2} = 0$ và $c_{1/2}' = 0$.

## Các đường cong trong không gian

Với một đường cong đóng chính quy $c$ trong $\mathbb{R}^3$, vòng tiếp tuyến nằm trong mặt cầu $S^2$. Một vòng trong $S^2$ không có bậc, nên ta chờ đợi rằng không có vật cản nào.

::: proposition prop:hpri-space-curves (Các đường cong đóng trong không gian) {lean="none: Mathlib không có đồng luân chính quy"}
Hai đường cong đóng chính quy bất kỳ trong $\mathbb{R}^3$ đồng luân chính quy với nhau.
:::

::: proof
Như trong chứng minh trước, ta có thể giả sử $|c_i'| = 1$ và $c_i(0) = \mathbf{0}$ với $i = 0, 1$. Các vòng tiếp tuyến $T_i = c_i' \colon S^1 \to S^2$ có trung bình $\int_0^1 T_i = \mathbf{0}$. Vậy chúng không phải là hằng.

*Một đường gồm các vòng không phải là hằng.* Mỗi điểm của $S^1$ là một điểm tới hạn của $T_i$. Vậy theo định lý Sard (@thm:pou-sard), cả hai ảnh đều có độ đo không trong $S^2$, và có một điểm $q$ nằm ngoài cả hai. Phép chiếu nổi từ $q$ là một vi phôi $\psi \colon S^2 \setminus \{q\} \to \mathbb{R}^2$. Đặt $a_i = \psi \circ T_i$. Với $j = 1, 2, 3$, đặt $e_j(s) = (\cos 2\pi j s, 0)$. Giả sử một trong các vòng $(1 - r) a_i + r e_j$ là hằng. Khi đó $r \neq 0$, và $e_j' = \mu a_i'$ với một số $\mu \neq 0$. Trong ba hàm $e_1', e_2', e_3'$, không có hai hàm nào tỉ lệ với nhau, nên với mỗi $i$, điều này xảy ra với nhiều nhất là một $j$. Vậy có một $j$ mà với nó, điều này không xảy ra với $a_0$ và cũng không xảy ra với $a_1$. Ta đi dọc theo các đoạn thẳng từ $a_0$ đến $e_j$ và từ $e_j$ đến $a_1$, và nối hai mảnh một cách trơn tại $e_j$ bằng hàm bậc thang trơn $h$. Qua $\psi^{-1}$, ta được một họ trơn $T_r$, $0 \leq r \leq 1$, gồm các vòng trong $S^2$, bắt đầu tại $T_0$, kết thúc tại $T_1$ và không chứa vòng hằng nào.

*Lấy tích phân.* Đặt $m_r = \int_0^1 T_r$ và $c_r(s) = \int_0^s (T_r - m_r)$. Như trước, $c_r$ có chu kỳ $1$. Nếu $m_r \neq \mathbf{0}$ thì $|m_r|$ là trung bình của hàm $\langle T_r(s), m_r / |m_r| \rangle$. Hàm này không vượt quá $1$, và nó không bằng $1$ ở mọi nơi, vì $T_r$ không phải là hằng. Vậy $|m_r| < 1$ và $c_r' = T_r - m_r \neq \mathbf{0}$. Vì $m_0 = m_1 = \mathbf{0}$, họ này nối hai đường cong đã cho.
:::

## Các đường cong trên mặt cầu

Trên mặt cầu, hình ảnh trong mặt phẳng dễ làm ta nhầm. Có nhiều chỗ hơn, vì một đường cong có thể đi vòng qua phía sau. Nhưng cũng có một điều mới để đếm.

::: example ex:hpri-sphere-curves (Hai chiều của một đường tròn trên mặt cầu)
Các đường tròn vĩ tuyến
$$ c_h(s) = \bigl( \sqrt{1 - h^2} \cos 2\pi s, \ \sqrt{1 - h^2} \sin 2\pi s, \ h \bigr), \qquad -1 < h < 1, $$
là các đường cong chính quy trên $S^2$. Hãy cho $h$ đi từ $1/2$ đến $-1/2$, qua xích đạo. Sau đó quay mặt cầu một góc $\pi$ quanh trục thứ nhất. Ánh xạ này biến $(x, y, z)$ thành $(x, -y, -z)$. Kết quả cuối cùng là $c_{1/2}(-s)$. Vậy trên mặt cầu, đường tròn và đường tròn với chiều ngược lại đồng luân chính quy với nhau. Trong mặt phẳng thì không.

*Một bất biến.* Với một đường cong đóng chính quy $c$ trên $S^2$, đặt $v = c'/|c'|$, và gọi $\Phi_c(s) \in SO(3)$ là ma trận có các cột $c(s)$, $v(s)$ và $c(s) \times v(s)$. Đây là một vòng trong $SO(3)$. Ánh xạ phủ $\rho \colon S^3 \to SO(3)$ của @thm:lgp-su2-so3 biến $q$ và $-q$ thành cùng một phép quay. Hãy nâng $\Phi_c$ thành một đường $\tilde{\Phi}$ trong $S^3$ (@lem:lgp-lifting). Khi đó $\tilde{\Phi}(1) = \varepsilon(c) \tilde{\Phi}(0)$ với một dấu $\varepsilon(c) = \pm 1$. Phép nâng còn lại là $-\tilde{\Phi}$, và nó có cùng dấu. Với một đồng luân chính quy $c_t$, các ma trận $\Phi_{c_t}(s)$ phụ thuộc liên tục vào $(s, t)$. Chúng nâng được thành một ánh xạ liên tục trên hình vuông, nên dấu không thể thay đổi.

*Giá trị với một đường cong đến từ mặt phẳng.* Cho $\psi \colon \mathbb{R}^2 \to S^2 \setminus \{q\}$ là ánh xạ ngược của một phép chiếu nổi. Cho $c$ là một đường cong đóng chính quy trong mặt phẳng với một góc $u$ và chỉ số quay $k$. Ta chứng tỏ rằng $\varepsilon(\psi \circ c) = (-1)^k$. Các đường cong $\psi(tc)$ với $0 < t \leq 1$ là chính quy. Vectơ tiếp tuyến đơn vị của chúng là $v_t = d\psi_{tc}(c') / |d\psi_{tc}(c')|$, và công thức này cũng có nghĩa với $t = 0$. Vậy các vòng $\Phi_{\psi(tc)}$ mở rộng liên tục được đến $t = 0$. Giới hạn có cột thứ nhất $x_0 = \psi(\mathbf{0})$. Cột thứ hai là $d\psi_{\mathbf{0}}(e^{iu(s)})$ chia cho độ dài của nó. Vì $\psi$ bảo toàn góc, vectơ này là một vectơ đơn vị cố định được quay quanh $x_0$ một góc $u(s)$ hoặc $-u(s)$. Vậy vòng giới hạn là $R(x_0, \pm u(s)) \, \Phi$ với một ma trận $\Phi$ cố định. Theo phần 2 của @thm:lgp-su2-so3, nó nâng lên thành
$$ \bigl( \cos \tfrac{u(s)}{2} \pm \sin \tfrac{u(s)}{2} \, x_0 \bigr) \, q_0 . $$
Từ $s = 0$ đến $s = 1$, số $u/2$ tăng thêm $k\pi$, nên nhân tử này đổi dấu $k$ lần. Từ đó ta được $(-1)^k$.

*Hình số tám.* Trên mặt cầu, đường tròn có dấu $-1$, và hình số tám có dấu $+1$. Vậy chúng không đồng luân chính quy với nhau, ngay cả trên mặt cầu. @exr:hpri-sphere-two-classes cho thấy dấu này là bất biến duy nhất.
:::

::: check chk:hpri-regular
1. Chỉ số quay của đường cong $c(s) = e^{2\pi i s} + \frac{1}{4} e^{6 \pi i s}$ là bao nhiêu? Trước hết hãy chứng tỏ rằng $c$ chính quy.
2. Trong chứng minh của @thm:hpri-whitney-graustein, cho $c_0$ là đường tròn và $c_1$ là cùng đường tròn đó với một điểm gốc khác. Khi ở dạng chuẩn tắc, $c_r$ là gì?
3. Chứng minh của @prop:hpri-space-curves không còn đúng ở chỗ nào với các đường cong trong mặt phẳng?
:::
