---
title: Phân lá
source: content/G4-manifolds/11-frobenius/04-frb-foliations.md
source_hash: "0fc29029"
translator: agent
reviewed_by: ""
---

Định lý Frobenius cho các đa tạp tích phân gần mỗi điểm. Các mặt cầu tâm $0$ cho thấy điều gì xảy ra khi ta dán chúng lại. Mỗi mặt cầu là một đa tạp tích phân của các mặt phẳng $p^\perp$, nó không thể mở rộng thêm, và các mặt cầu lấp đầy $\mathbb{R}^3 \setminus \{0\}$ mà không chồng lên nhau. @fig:frb-spheres vẽ chúng. Mục này nghiên cứu những cách phân tách như vậy của một đa tạp.

::: figure fig:frb-spheres {fig=g4-frb-spheres width=1.0}
Phân lá của $\mathbb{R}^3 \setminus \{0\}$ bởi các mặt cầu. (a) Ba mặt cầu tâm $0$, được cắt mở, với các mặt phẳng $p^\perp$ tại các điểm của mặt cầu ở giữa. (b) Một bản đồ phẳng theo kinh độ $u$, vĩ độ $v$ và bán kính $r$: nó biến một mảnh của ba mặt cầu thành ba mặt phẳng song song.
:::

## Các lá

::: definition def:frb-foliation (Phân lá) {lean="none: thư viện này chưa có phân lá"}
Một **phân lá** số chiều $k$ của $M$ là một họ các đa tạp con dìm số chiều $k$ rời nhau, liên thông, khác rỗng, gọi là **các lá của phân lá**, có hợp bằng $M$, với tính chất sau. Mỗi điểm của $M$ có một bản đồ $(U, (x^i))$ trong đó mỗi lá cắt $U$ theo một hợp của các lát $x^{k+1} = c^{k+1}, \dots, x^n = c^n$.
:::

Các mặt phẳng tiếp xúc của các lá của một phân lá tạo thành một phân bố. Các bản đồ trong định nghĩa là phẳng đối với phân bố đó, nên nó đối hợp theo @thm:frb-frobenius. Điều ngược lại cần đến các đa tạp tích phân lớn nhất.

::: definition def:frb-leaf (Lá của một phân bố) {lean="none: thư viện này chưa có lá của phân bố"}
Cho $\mathcal{D}$ là một phân bố trên $M$. Một lá của $\mathcal{D}$ là một đa tạp tích phân liên thông của $\mathcal{D}$ chứa mọi đa tạp tích phân liên thông của $\mathcal{D}$ mà nó cắt.
:::

::: theorem thm:frb-global-frobenius (Định lý Frobenius toàn cục) {lean="none: chứng minh cần định lý Frobenius, mà Mathlib không có"}
Cho $\mathcal{D}$ là một phân bố đối hợp hạng $k$ trên $M$. Qua mỗi điểm của $M$ có đúng một lá của $\mathcal{D}$. Các lá này là các lá của một phân lá số chiều $k$ của $M$, có các mặt phẳng tiếp xúc là $\mathcal{D}$. Mỗi lá cắt mỗi bản đồ phẳng theo không quá đếm được lát.
:::

Ta phát biểu định lý này mà không chứng minh; xem [@lee2013, Theorem 19.21]. Lá qua $p$ là tập các điểm mà một đường cong trơn từng khúc tiếp xúc với $\mathcal{D}$ nối được với $p$. Công việc chính là trang bị cho tập này một tôpô và một cấu trúc trơn, từ các lát của các bản đồ phẳng. Một lá là một đa tạp con dìm, như trong @sec:sie-immersed, và nó không nhất thiết là nhúng. Tính đếm được đến từ tôpô đếm được thứ hai của $M$.

::: proposition prop:frb-spheres-foliation (Các mặt cầu) {lean="none: phát biểu dùng phân lá, mà thư viện này chưa định nghĩa"}
Các lá của các mặt phẳng $\mathcal{D}_p = p^\perp$ trên $\mathbb{R}^3 \setminus \{0\}$ là các mặt cầu $S_r = \{ \lvert x \rvert = r \}$, $r > 0$. Chúng tạo thành một phân lá số chiều $2$.
:::

::: proof
Hàm $F(x) = \lvert x \rvert$ có $dF_p(v) = p \cdot v / \lvert p \rvert$, nên nó là một phép ngập với $\ker dF_p = \mathcal{D}_p$. Theo @thm:sie-regular-level-set mỗi $S_r$ là một đa tạp con nhúng với $T_pS_r = \mathcal{D}_p$, tức một đa tạp tích phân, và nó liên thông. Cho $L$ là một lá qua $p \in S_r$. Đạo hàm của $F$ dọc theo $L$ bằng $0$, vì $dF$ triệt tiêu trên $\mathcal{D}$, và $L$ liên thông, nên $F$ là hằng trên $L$ và $L \subseteq S_r$. Vì $S_r$ là một đa tạp tích phân liên thông cắt $L$, nên cũng có $S_r \subseteq L$. Theo định lý hạng, $F$ là tọa độ cuối của một bản đồ gần mỗi điểm, và bản đồ đó là phẳng.
:::

::: proposition prop:frb-kronecker-leaves (Phân lá Kronecker) {lean="none: phát biểu dùng lá của phân bố, mà thư viện này chưa định nghĩa"}
Cho $\alpha \in \mathbb{R}$, và cho $\mathcal{D}$ là phân bố trên $T^2$ sinh bởi $X = \partial/\partial u + \alpha \, \partial/\partial v$, tức hạt nhân của $dv - \alpha \, du$. Các lá của nó là ảnh của các đường cong @eq:vff-kronecker.

1. Nếu $\alpha$ hữu tỉ, mỗi lá là một đường tròn nhúng.
2. Nếu $\alpha$ vô tỉ, mỗi lá trù mật trong $T^2$. Nó là ảnh của một phép dìm đơn ánh từ $\mathbb{R}$, và nó không là một đa tạp con nhúng.
:::

::: proof
Ảnh $L$ của một đường cong tích phân cực đại $\gamma$ của $X$ là một đa tạp tích phân liên thông. Cho $S$ là một đa tạp tích phân liên thông cắt $L$. Trường $X$ tiếp xúc với $S$, nên nó là một trường trên $S$ không triệt tiêu ở đâu, và các đường cong tích phân của nó trong $S$ là các đường cong tích phân của $X$ trên $T^2$. Vậy tập các điểm của $S$ nằm trên $L$ là mở trong $S$, và phần bù của nó cũng vậy. Vì $S$ liên thông, $S \subseteq L$. Vậy $L$ là một lá. Nếu $\alpha = a/b$ ở dạng tối giản, $\gamma$ có chu kỳ $2\pi b$ và cho một phép dìm đơn ánh từ đường tròn $\mathbb{R}/2\pi b\mathbb{Z}$. Miền xác định của nó compact, nên nó là một phép nhúng. Phần còn lại là @prop:vff-kronecker, cùng với @prop:sie-dense-line sau phép đổi thang $t \mapsto 2\pi t$.
:::

Với hệ số góc vô tỉ, lá qua $p$ quay lại gần $p$ vô số lần. Một bản đồ phẳng tại $p$ cắt nó theo vô số lát, một tập đếm được, như @thm:frb-global-frobenius cho phép.

## Phân lá Reeb

Trên hình trụ đặc $\{ x^2 + y^2 \le 1 \} \times \mathbb{R}$, với $r^2 = x^2 + y^2$, lấy $1$-dạng
$$ \theta = (1 - r^2)^2 \, dz - 2 (x \, dx + y \, dy) . $$ {#eq:frb-reeb-form}
Nó không triệt tiêu ở đâu: tại $r = 1$ số hạng thứ hai là $-2r \, dr \ne 0$. Với $d\theta = -4(1 - r^2)(x \, dx + y \, dy) \wedge dz$, mỗi số hạng của $\theta \wedge d\theta$ lặp lại $dz$ hoặc $x \, dx + y \, dy$, nên $\theta \wedge d\theta = 0$, và $\ker\theta$ đối hợp. Bên trong hình trụ, $\theta$ là một bội của $dz - d\big( 1/(1 - r^2) \big)$. Vậy các lá bên trong là các đồ thị
$$ z = \frac{1}{1 - r^2} + c , \qquad r < 1 , $$ {#eq:frb-reeb-leaves}
những cái chén dâng lên không bị chặn gần thành trụ. Trên thành trụ, $\ker\theta$ là mặt phẳng tiếp xúc của hình trụ, và thành trụ là một lá.

Dạng này không đổi dưới $z \mapsto z + 1$, nên nó chuyển xuống xuyến đặc $D^2 \times S^1$, với $z$ lấy modulo $1$. Đây là **phân lá Reeb** của xuyến đặc. Mặt xuyến biên là một lá. Mỗi lá khác là một bản sao của đĩa mở, tức một mặt phẳng, quấn quanh xuyến vô số lần khi nó tiến gần đến lá biên. @fig:frb-reeb vẽ các lá.

::: figure fig:frb-reeb {fig=g4-frb-reeb width=1.0}
Phân lá Reeb. (a) Mặt cắt $y = 0$ của hình trụ đặc: các đường cong $z = 1/(1 - x^2) + c$ với vài giá trị $c$, và hai đường thẳng của thành trụ, vốn là một lá. (b) Hai lá @eq:frb-reeb-leaves dưới dạng các mặt trong hình trụ đặc, được cắt làm đôi, với thành trụ được vẽ thành một lưới. Các độ cao được vẽ theo tỉ lệ thu nhỏ. Trong xuyến đặc, các cái chén quấn quanh và tiến gần đến mặt xuyến biên.
:::

Mặt cầu $S^3$ là hợp của hai xuyến đặc $\lvert z_1 \rvert \le \lvert z_2 \rvert$ và $\lvert z_1 \rvert \ge \lvert z_2 \rvert$ trong $\mathbb{C}^2$, dán dọc theo mặt xuyến $\lvert z_1 \rvert = \lvert z_2 \rvert$. Một phân lá Reeb trên mỗi xuyến đặc, với một lựa chọn thích hợp của hàm $1/(1 - r^2)$, dán thành một phân lá trơn của $S^3$ bởi các mặt. Reeb tìm ra nó trong luận án của ông [@reeb1952]. Các lá của nó là một mặt xuyến và các mặt phẳng.

::: check chk:frb-foliations
1. Các lá của $\ker dz$ trên $\mathbb{R}^3 \setminus \{0\}$ là gì?
2. Với $\alpha = 1/2$, một lá của @prop:frb-kronecker-leaves đi vòng quanh theo hướng $u$ bao nhiêu lần trước khi khép lại?
3. Hãy kiểm tra rằng $\theta$ của @eq:frb-reeb-form linh hóa các trường $-y \, \partial/\partial x + x \, \partial/\partial y$ và $\partial/\partial z$ trên thành trụ $r = 1$.
:::
