---
title: "Nhóm con ổn định, phép cắt và phép nổ"
source: content/G16-symplectic-geometry/06-reduction/08-redu-cuts.md
source_hash: "ea0dd961"
translator: agent
reviewed_by: ""
---

Tính tự do là một giả thiết trong mọi định lý. Ta xét một đường tròn vi phạm nó một chút. Sau đó ta dùng phép rút gọn để cắt một đa tạp dọc theo một mức của một ánh xạ mômen.

## Khi tác động không tự do

Cho $t \in \mathbb{R}/\mathbb{Z}$ tác động lên $\mathbb{C}^2$ bởi $t \cdot (z_1, z_2) = (e^{-2\pi it}z_1, e^{-4\pi it}z_2)$. Ánh xạ mômen là $\mu = \pi\lvert z_1\rvert^2 + 2\pi\lvert z_2\rvert^2$. Cho $c > 0$. Mức là một đa tạp compact, nhưng tác động lên nó không tự do: $t = \frac12$ giữ nguyên các điểm với $z_1 = 0$. Mọi nhóm con ổn định khác đều tầm thường. Nếu $z_2 \ne 0$, ta có thể quay nó thành một số dương. Khi đó $z_1$ là một điểm của đĩa $\pi\lvert z_1\rvert^2 < c$, và chỉ còn lại $t = \frac12$. Vậy phần này của thương là đĩa lấy thương theo $z_1 \mapsto -z_1$. Đó là một hình nón với góc toàn phần $\pi$. Các điểm với $z_2 = 0$ tạo thành một quỹ đạo nữa, mà ở đó tác động là tự do. Toàn bộ thương là một mặt cầu với một đỉnh nón và với diện tích $\frac c2$ (@fig:redu-cone).

::: figure fig:redu-cone {fig=g16-redu-cone width=0.9}
(a) Đĩa của các $z_1$. Hai điểm đối nhau là một quỹ đạo, và đường tròn biên là một quỹ đạo. (b) Thương là một mặt cầu với một đỉnh nón có góc $\pi$.
:::

Một không gian mà về mặt địa phương là thương của $\mathbb{R}^k$ theo một nhóm hữu hạn được gọi là một *orbifold*. Ta chỉ phát biểu những gì đã biết. Nếu $0$ là một giá trị chính quy của $\mu$, thì mọi nhóm con ổn định trên mức là hữu hạn, và không gian rút gọn là một orbifold symplectic. Nếu $0$ là một giá trị tới hạn, thì mức có thể có các điểm kỳ dị. Sjamaar và Lerman đã chứng minh vào năm 1991 rằng khi đó thương là một hợp của các đa tạp symplectic khớp với nhau [@sjamaarlerman1991].

## Cắt dọc theo một mức

Cho đường tròn tác động lên $(M, \omega)$ với ánh xạ mômen $\mu$, và cho nó tác động tự do lên mức khác rỗng $\mu^{-1}(c)$. Ta muốn giữ lại phần $\mu > c$ và đóng nó lại theo một cách symplectic. Cho đường tròn tác động lên $M \times \mathbb{C}$ bởi
$$ t \cdot (x, w) = (t \cdot x, e^{2\pi it}w) , \qquad \nu(x, w) = \mu(x) - \pi\lvert w\rvert^2 . $$ {#eq:redu-cut-action}
Trên $\mathbb{C}$ đây là tác động ngược với tác động trong Chương 5, nên dấu của $\pi\lvert w\rvert^2$ là âm. Trên mức $\nu = c$ ta có $\pi\lvert w\rvert^2 = \mu(x) - c \ge 0$.

::: theorem thm:redu-cut (Phép cắt symplectic) {lean="none: Mathlib has no symplectic manifolds and no moment maps"}
Đường tròn tác động tự do lên $\nu^{-1}(c)$. Cho $M_{\geq c} = (M \times \mathbb{C})//_cS^1$. Ánh xạ
$$ i_+ \colon \{ \mu > c \} \to M_{\geq c} , \quad i_+(x) = \Bigl[ x, \sqrt{(\mu(x) - c)/\pi} \Bigr] , $$ {#eq:redu-cut-map}
là một phép nhúng symplectic lên một tập mở. Phần bù của ảnh là một đa tạp con symplectic nhúng có đối chiều $2$, và nó vi phôi symplectic với $M//_cS^1$.
:::

::: proof
*Tính tự do.* Cho $t$ giữ nguyên $(x, w)$ trong mức. Nếu $w \ne 0$, thì $e^{2\pi it} = 1$. Nếu $w = 0$, thì $\mu(x) = c$, và tác động lên $\mu^{-1}(c)$ là tự do. Vậy $t = 0$, và @thm:redu-mwm áp dụng được.

*Phần mở.* Ánh xạ $x \mapsto (x, w(x))$ với $w(x) = \sqrt{(\mu(x) - c)/\pi}$ là trơn trên $\{\mu > c\}$. Vì $w$ là số thực, dạng của $\mathbb{C}$ được kéo lùi về $0$, và dạng của $M \times \mathbb{C}$ được kéo lùi về $\omega$. Vậy $i_+$ kéo lùi dạng rút gọn về $\omega$. Do đó nó là một phép dìm giữa các đa tạp có cùng số chiều. Một quỹ đạo với $w \ne 0$ có đúng một điểm với $w > 0$. Vậy $i_+$ là đơn ánh, và ảnh của nó gồm các quỹ đạo với $w \ne 0$. Một vi phôi địa phương đơn ánh là một vi phôi lên một tập mở.

*Phần bù.* Nó gồm các quỹ đạo trong $C = \mu^{-1}(c) \times \{0\}$, một đa tạp con đóng bất biến của mức. Vậy $C/S^1 = M//_cS^1$ có một ánh xạ trơn đơn ánh $j$ đến $M_{\geq c}$. Một tập đóng của $C/S^1$ đến từ một tập đóng bất biến, nên $j$ là một ánh xạ đóng. Cả hai dạng được kéo lùi về hạn chế của $\omega$ trên $C$, nên $j^*$ của dạng rút gọn là $\omega_c$. Nói riêng, $j$ là một phép dìm, và do đó là một phép nhúng. Số chiều của $M//_cS^1$ là $\dim M - 2$.
:::

Đa tạp $M_{\geq c}$ là **phép cắt symplectic** (symplectic cut) của $M$ tại $c$ [@lerman1995]. Như một tập, nó là $\{\mu \ge c\}$ với mỗi đường tròn của $\mu^{-1}(c)$ được co lại thành một điểm. Với $\{\mu \le c\}$ ta dùng tác động thông thường lên $\mathbb{C}$ và $\mu + \pi\lvert w\rvert^2$. Với $M = \mathbb{C}$ và $\mu = \pi\lvert z\rvert^2$, phép cắt thay một đĩa bằng một điểm (@fig:redu-cut).

::: figure fig:redu-cut {fig=g16-redu-cut width=0.95}
Phép cắt của $\mathbb{C}$ tại $c$. (a) Đĩa $\mu < c$ được lấy đi, và biên của nó là một quỹ đạo. (b) Quỹ đạo này trở thành một điểm. Ảnh của ánh xạ mômen bây giờ là $[c, \infty)$.
:::

## Nổ một điểm

Cho $B(R)$ là hình cầu mở bán kính $R$ trong $\mathbb{C}^n$, và cho $\psi \colon B(R) \to M$ là một phép nhúng symplectic vào một đa tạp có số chiều $2n$. Cho $0 < r < R$. Cắt hình cầu tại $c = \pi r^2$ với ánh xạ mômen $\pi\lvert z\rvert^2$. Phép cắt $B(R)_{\geq c}$ chứa lớp vỏ $r < \lvert z\rvert < R$ và không gian rút gọn $E$ tại mức $c$. Theo @exr:redu-scaled-fs, đây là $\mathbb{C}P^{n-1}$ với dạng $r^2\omega_{\mathrm{FS}}$.

::: definition def:redu-blow-up (Phép nổ symplectic) {lean="none: Mathlib has no symplectic manifolds"}
**Phép nổ symplectic** của $M$ có cỡ $\pi r^2$ dọc theo $\psi$ là đa tạp mà ta nhận được từ $M \setminus \psi(\{\lvert z\rvert \le r\})$ và $B(R)_{\geq c}$ khi ta đồng nhất $\psi(z)$ với $i_+(z)$ với $r < \lvert z\rvert < R$.
:::

Phép đồng nhất này là một vi phôi symplectic giữa các tập mở, nên các dạng khớp với nhau. Kết quả là Hausdorff. Cho các điểm $z_k$ của lớp vỏ hội tụ trong cả hai phần. Trong phép cắt, $\lvert z_k\rvert$ có một giới hạn $r' < R$. Nếu $r' = r$, thì các giới hạn của các $\psi(z_k)$ nằm trong hình cầu mà ta đã bỏ đi. Vậy $r' > r$, và hai giới hạn được đồng nhất. Phép nổ phụ thuộc vào $r$ và $\psi$. Một $R > r$ nhỏ hơn cho cùng một đa tạp.

::: proposition prop:redu-blow-up-volume (Thể tích và các đường thẳng) {lean="none: Mathlib has no symplectic manifolds"}
Phép nổ là $M$ với một hình cầu đóng được thay bằng $(\mathbb{C}P^{n-1}, r^2\omega_{\mathrm{FS}})$. Với $n \ge 2$, một đường thẳng trong đa tạp con này có diện tích $\pi r^2$. Nếu $M$ là compact, thì thể tích của phép nổ là $\operatorname{vol}(M) - \pi^nr^{2n}/n!$.
:::

::: proof
Các khẳng định đầu tiên là @thm:redu-cut cho hình cầu. Tập $E$ có độ đo $0$, và phần bù của nó là $M$ bỏ đi hình cầu $\lvert z\rvert \le r$. Theo @exr:darb-volume-cpn hình cầu này có thể tích $\pi^nr^{2n}/n!$.
:::

Với $n = 1$, phép nổ thay một đĩa bằng một điểm. Với $n \ge 2$, nó thay một điểm bằng mọi hướng phức tại điểm đó, và nó trả giá cho điều này bằng thể tích của một hình cầu.

::: example ex:redu-blow-up-plane (Mặt phẳng xạ ảnh)
Theo @prop:darb-ball-in-cpn, một hình cầu với $\pi r^2 = a < \pi$ được nhúng vào $\mathbb{C}P^2$ quanh $[0 : 0 : 1]$. Phép nổ có thể tích $\frac{\pi^2}{2} - \frac{a^2}{2}$, và $E$ là một mặt cầu có diện tích $a$. Một đường thẳng qua điểm đó gặp hình cầu theo một đĩa có diện tích $a$, và đĩa này trở thành một điểm. Vậy đường thẳng trở thành một mặt cầu có diện tích $\pi - a$. Xuyến $T^2$ vẫn tác động, và ảnh của ánh xạ mômen của nó là một tam giác có một góc bị cắt đi (@fig:redu-blow-up). Góc đó đã mất diện tích $\frac{a^2}{2}$.
:::

::: figure fig:redu-blow-up {fig=g16-redu-blow-up width=0.95}
(a) Ảnh của $\mathbb{C}P^2$ qua ánh xạ mômen của $T^2$. Hình cầu nằm phía trên góc được tô. (b) Ảnh của phép nổ. Cạnh mới là ảnh của $E$.
:::

::: check chk:redu-cuts
1. Cho $\mu = \pi\lvert z_1\rvert^2 + 3\pi\lvert z_2\rvert^2$ trên $\mathbb{C}^2$. Thương tại một mức $c > 0$ có góc nón nào?
2. Hai phép cắt của mặt cầu với $\mu = 2\pi h$ tại mức $0$ là gì, và diện tích của chúng là bao nhiêu?
3. Phần nào của chứng minh của @thm:redu-cut không còn đúng nếu $t = \frac12$ giữ nguyên một điểm của $\mu^{-1}(c)$?
:::
