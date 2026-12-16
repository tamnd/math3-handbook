---
title: Đường cong eliptic và luật cộng
source: content/N5-complex-analysis/13-elliptic/05-ell-curves.md
source_hash: "35935eae"
translator: agent
reviewed_by: ""
---

Phương trình vi phân @eq:ell-differential-equation nói rằng điểm $(\wp(z), \wp'(z))$ nằm trên đường cong $y^2 = 4x^3 - g_2 x - g_3$. Mục này chứng tỏ rằng $z \mapsto (\wp(z), \wp'(z))$ đồng nhất xuyến $\mathbb{C}/\Lambda$ với đường cong này. Khi đó phép cộng các điểm trên xuyến trở thành một phép dựng hình học bằng các đường thẳng.

## Đường cong của một dàn

::: definition def:ell-elliptic-curve (Đường cong eliptic)
Cho $g_2, g_3 \in \mathbb{C}$ với $g_2^3 - 27 g_3^2 \ne 0$. **Đường cong eliptic** với các bất biến này là tập
$$ E = \{ (x, y) \in \mathbb{C}^2 : y^2 = 4x^3 - g_2 x - g_3 \} \cup \{ O \} , $$
trong đó $O$ là một điểm bổ sung, *điểm vô cùng*.
:::

Điều kiện về $g_2$ và $g_3$ nói rằng đa thức bậc ba $4x^3 - g_2 x - g_3$ có ba nghiệm phân biệt. Khi đó đường cong không có điểm kỳ dị: hai đạo hàm riêng của $y^2 - 4x^3 + g_2 x + g_3$ là $2y$ và $-(12 x^2 - g_2)$, và chúng cùng triệt tiêu chỉ tại một nghiệm bội của đa thức bậc ba. @exr:ell-real-cubics xét một đường cong mà điều này không đúng.

Với $g_2$ và $g_3$ thực, ta có thể vẽ các điểm thực. @fig:ell-cubic cho thấy hai trường hợp. Nếu đa thức bậc ba có ba nghiệm thực $e_1 > e_2 > e_3$, các điểm thực tạo thành một ô van trên $[e_3, e_2]$ và một nhánh không bị chặn trên $[e_1, \infty)$. Nếu nó có một nghiệm thực, chúng tạo thành một mảnh.

::: figure fig:ell-cubic {fig=n5-ell-cubic width=1}
Các điểm thực của hai đường cong eliptic. Trái: $y^2 = 4x^3 - 4x$ có các nghiệm $-1, 0, 1$, và các điểm thực của nó tạo thành một ô van và một nhánh. Phải: $y^2 = 4x^3 + 4x$ có một nghiệm thực, và các điểm thực của nó tạo thành một mảnh. Trong cả hai trường hợp, đường cong đối xứng qua $y \mapsto -y$.
:::

::: proposition prop:ell-torus-curve (Xuyến là một đường cong)
Cho $E$ là đường cong eliptic với các bất biến $g_2, g_3$ của $\Lambda$. Ánh xạ
$$ \Phi(z) = (\wp(z), \wp'(z)) \quad (z \notin \Lambda), \qquad \Phi(0) = O $$ {#eq:ell-phi}
được xác định tốt trên $\mathbb{C}/\Lambda$ và là một song ánh từ $\mathbb{C}/\Lambda$ lên $E$.
:::

::: proof
Ánh xạ được xác định tốt vì $\wp$ và $\wp'$ là hàm eliptic, và các giá trị của nó nằm trên $E$ theo @thm:ell-differential-equation. Biệt thức khác $0$ theo @prop:ell-distinct-roots.

Toàn ánh: cho $(x, y) \in E$. Hàm $\wp - x$ có cấp $2$, nên theo @thm:ell-zeros-poles nó có một không điểm $z$. Vì $\wp$ chẵn, $-z$ cũng là một không điểm. Khi đó $\wp'(z)^2 = 4x^3 - g_2 x - g_3 = y^2$, nên $y = \wp'(z)$ hoặc $y = -\wp'(z) = \wp'(-z)$. Vậy $(x, y) = \Phi(z)$ hoặc $(x, y) = \Phi(-z)$.

Đơn ánh: chỉ các điểm dàn được đưa tới $O$. Cho $\Phi(z) = \Phi(w)$ với $z, w \notin \Lambda$. Khi đó $z$ và $w$ là các không điểm của $\wp - \wp(z)$. Hàm này có cấp $2$, và các không điểm của nó là $z$ và $-z$, nên $w \equiv z$ hoặc $w \equiv -z$. Trong trường hợp thứ hai, $\wp'(z) = \wp'(w) = \wp'(-z) = -\wp'(z)$, nên $\wp'(z) = 0$, và $z$ là một nửa chu kỳ theo @prop:ell-distinct-roots. Khi đó $-z \equiv z$, và lại có $w \equiv z$.
:::

Với một dàn chữ nhật có $\omega_1 > 0$ và $\omega_2 \in i\mathbb{R}$, @fig:ell-wp-real cho thấy các điểm thực đến từ đâu. Trên trục thực, $\wp$ nhận các giá trị trong $[e_1, \infty)$, và $\Phi$ ánh xạ đường tròn $\mathbb{R}/\mathbb{Z}\omega_1$ lên nhánh. Trên đường thẳng $\frac{\omega_2}{2} + \mathbb{R}$, $\wp$ nhận các giá trị trong $[e_3, e_2]$, và $\Phi$ ánh xạ đường tròn thứ hai này lên ô van. Vậy hai mảnh thực của đường cong là hai trong số các đường tròn của @fig:ell-torus.

## Định lý cộng

Xuyến $\mathbb{C}/\Lambda$ là một nhóm với phép cộng. Ánh xạ $\Phi$ chuyển phép cộng này sang đường cong. Định lý tiếp theo cho các tọa độ của $\Phi(z + w)$ theo các tọa độ của $\Phi(z)$ và $\Phi(w)$.

::: theorem thm:ell-addition (Định lý cộng)
Với $z, w \in \mathbb{C}$ sao cho $z, w, z + w \notin \Lambda$ và $\wp(z) \ne \wp(w)$,
$$ \wp(z + w) = -\wp(z) - \wp(w) + \frac14 \left( \frac{\wp'(z) - \wp'(w)}{\wp(z) - \wp(w)} \right)^2 . $$ {#eq:ell-addition}
:::

::: proof
Cho $m = \frac{\wp'(z) - \wp'(w)}{\wp(z) - \wp(w)}$ và $b = \wp'(z) - m \wp(z)$. Đường thẳng $y = m x + b$ đi qua $\Phi(z)$ và $\Phi(w)$. Hàm
$$ f(u) = \wp'(u) - m \wp(u) - b $$
là hàm eliptic cấp $3$, với một cực điểm bội ba tại mỗi điểm dàn và không có cực điểm nào khác. Nó triệt tiêu tại $z$ và $w$. Theo @thm:ell-zeros-poles, nó có một không điểm thứ ba $u$ trong một hình bình hành cơ bản, đếm theo bội. Theo @thm:ell-abel, tổng của ba không điểm đồng dư với tổng của ba cực điểm, bằng $0$. Vậy $u \equiv -(z + w)$, và điểm $\Phi(-(z + w))$ cũng nằm trên đường thẳng.

Giờ lấy $x = \wp(u)$ với một không điểm $u$ của $f$. Khi đó $(m x + b)^2 = \wp'(u)^2 = 4x^3 - g_2 x - g_3$, nên $x$ là một nghiệm của
$$ q(x) = 4x^3 - g_2 x - g_3 - (m x + b)^2 = 4x^3 - m^2 x^2 - (g_2 + 2mb) x - g_3 - b^2 . $$
Vậy $\wp(z)$, $\wp(w)$ và $\wp(z + w)$ là các nghiệm của $q$. Trước hết giả sử ba số này phân biệt. Khi đó chúng là mọi nghiệm của $q$, và tổng của chúng là $\frac{m^2}{4}$, đó chính là @eq:ell-addition.

Để bỏ giả thiết này, cố định $z$ và cho $w$ thay đổi. Cả hai vế của @eq:ell-addition là các hàm phân hình theo $w$ trên $\mathbb{C}$. Ba số phân biệt trừ khi $w \equiv \pm z$, $w \equiv -2z$, $2w \equiv -z$ hoặc $w \equiv 0$, vì $\wp(a) = \wp(c)$ chỉ khi $a \equiv \pm c$. Các $w$ này tạo thành một tập rời rạc. Vậy hai vế trùng nhau ngoài một tập rời rạc, và theo định lý đồng nhất (@thm:cif-identity) chúng trùng nhau ở mọi nơi cả hai cùng xác định.
:::

Giới hạn $w \to z$ trong @eq:ell-addition cho *công thức nhân đôi*. Thương trong công thức dần tới $\wp''(z)/\wp'(z)$, nên
$$ \wp(2z) = -2 \wp(z) + \frac14 \left( \frac{\wp''(z)}{\wp'(z)} \right)^2 , $$ {#eq:ell-duplication}
và cùng với @eq:ell-wp-second, đây là một hàm hữu tỉ của $\wp(z)$. @exr:ell-duplication viết nó ra đầy đủ.

## Luật nhóm trên đường cong

Chứng minh của @thm:ell-addition chứa một quy tắc hình học. Ba điểm $\Phi(z_1)$, $\Phi(z_2)$, $\Phi(z_3)$ trên một đường thẳng thỏa $z_1 + z_2 + z_3 \equiv 0$. Điểm $\Phi(-z)$ là ảnh phản xạ của $\Phi(z)$ qua trục $x$, vì $\wp$ chẵn và $\wp'$ lẻ. Vậy ta định nghĩa một phép cộng trên $E$ bằng *phép dựng dây cung*: để cộng $P$ và $Q$, kẻ đường thẳng qua chúng, lấy điểm thứ ba $R$ của nó trên đường cong, và phản xạ $R$ để được $P + Q$. @fig:ell-addition cho thấy phép dựng này.

::: figure fig:ell-addition {fig=n5-ell-addition width=0.6}
Phép dựng dây cung trên $y^2 = 4x^3 - 4x + 4$. Đường thẳng qua $P$ và $Q$ cắt đường cong tại một điểm thứ ba $R$. Ảnh phản xạ của $R$ qua trục $x$ là $P + Q$.
:::

Một số trường hợp cần cẩn thận. Nếu $P = Q$, đường thẳng là tiếp tuyến tại $P$. Nếu $Q$ là ảnh phản xạ của $P$, đường thẳng thẳng đứng, và điểm thứ ba của nó là $O$, nên $P + Q = O$. Điểm $O$ là phần tử trung hòa, và phần tử đối của $(x, y)$ là $(x, -y)$.

Theo @prop:ell-torus-curve và chứng minh của @thm:ell-addition, phép dựng dây cung thỏa
$$ \Phi(z + w) = \Phi(z) + \Phi(w) . $$ {#eq:ell-group-law}
Vậy phép dựng dây cung biến $E$ thành một nhóm abel, và $\Phi$ là một đẳng cấu nhóm. Luật kết hợp là phần khó của một chứng minh đại số trực tiếp. Ở đây nó đến từ luật kết hợp trong $\mathbb{C}$. @exr:ell-group-law yêu cầu chứng minh đại số trong một trường hợp.

Các công thức của phép dựng dây cung chỉ dùng các phép toán của trường. Vậy với $g_2$ và $g_3$ trong một trường $K$, các điểm của $E$ có tọa độ trong $K$ tạo thành một nhóm con. Với $K = \mathbb{Q}$, nhóm này là đối tượng của một phần lớn lý thuyết số. Các điểm có $y = 0$ là ba điểm $\Phi(\frac{\omega_1}{2})$, $\Phi(\frac{\omega_1 + \omega_2}{2})$, $\Phi(\frac{\omega_2}{2})$, và chúng có cấp $2$ trong nhóm.

::: check chk:ell-curves
Trên đường cong $y^2 = 4x^3 - 4x + 4$ của @fig:ell-addition: (a) kiểm tra rằng $g_2^3 - 27 g_3^2 \ne 0$; (b) dùng phép dựng dây cung để cộng $P = (0, 2)$ và $Q = (1, 2)$; (c) tìm các điểm $P \ne O$ có tọa độ thực và $P + P = O$.
:::
