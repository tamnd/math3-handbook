---
title: "Thác triển từ toàn bộ biên"
source: content/N15-several-complex-variables/11-bergman-kernel/07-berg-bochner.md
source_hash: "a72fd00a"
translator: agent
reviewed_by: ""
---

Trên đường tròn đơn vị trong $\mathbb{C}$, hàm $\bar z$ bằng $\frac1z$. Hàm này không phải là giá trị biên của một hàm chỉnh hình trên $\Delta$, vì $\oint \bar z \, dz = 2 \pi i \ne 0$. Trong $\mathbb{C}^n$ với $n \ge 2$, các phương trình tiếp xúc là một điều kiện cần để một hàm là giá trị biên như vậy, và trong mục này ta chỉ ra rằng chúng cũng là điều kiện đủ. Chứng minh làm cho sai số của một thác triển nhỏ ở $\partial\Omega$ đến mức ta có thể kéo dài sai số đó bằng 0.

::: lemma lem:berg-flat (Một thác triển gần như chỉnh hình) {lean="none: thư viện không có bổ đề này"}
Cho $\rho$ là một hàm thực thuộc lớp $C^\infty$ trên một tập mở $V \subseteq \mathbb{C}^n$ với $d\rho \ne 0$ trên $M = \{ z \in V : \rho(z) = 0 \}$. Mỗi hàm CR $f$ thuộc lớp $C^\infty$ trên $M$ có một thác triển $f_2$ thuộc lớp $C^\infty$ lên một lân cận của $M$ với
$$ \bar\partial f_2 = \rho^2 \beta , $$ {#eq:berg-flat}
trong đó $\beta$ là một dạng kiểu $(0, 1)$ với hệ số thuộc lớp $C^\infty$.
:::

::: proof
Một hàm thuộc lớp $C^\infty$ ở gần $M$ và bằng 0 trên $M$ là tích của $\rho$ và một hàm thuộc lớp $C^\infty$. Điều này suy ra từ công thức Taylor trong các tọa độ địa phương có chứa $\rho$. Theo @prop:berg-cr, tồn tại một thác triển $f_1$ với $\bar\partial f_1 = 0$ trên $M$. Vậy $\bar\partial f_1 = \rho \beta_1$ với một dạng trơn $\beta_1$. Khi đó
$$ 0 = \bar\partial \bar\partial f_1 = \bar\partial\rho \wedge \beta_1 + \rho \, \bar\partial\beta_1 . $$
Trên $M$, đẳng thức này cho ta $\bar\partial\rho \wedge \beta_1 = 0$, nên ở đó $\beta_1$ là một bội của $\bar\partial\rho$. Như trong @eq:berg-h, tồn tại một hàm $h_2$ thuộc lớp $C^\infty$ ở gần $M$ sao cho $\beta_1 = h_2 \, \bar\partial\rho$ trên $M$. Do đó $\beta_1 - h_2 \, \bar\partial\rho = \rho \beta_2$. Đặt $f_2 = f_1 - \frac12 h_2 \rho^2$. Khi đó
$$ \bar\partial f_2 = \rho \beta_1 - h_2 \, \rho \, \bar\partial\rho - \tfrac12 \rho^2 \, \bar\partial h_2 = \rho^2 \bigl( \beta_2 - \tfrac12 \bar\partial h_2 \bigr) . $$
:::

::: theorem thm:berg-bochner (Thác triển từ biên) {lean="none: thư viện không có định lý này"}
Cho $n \ge 2$, và cho $\Omega \subset \mathbb{C}^n$ là một tập mở bị chặn với biên thuộc lớp $C^\infty$ sao cho $\mathbb{C}^n \setminus \overline\Omega$ liên thông. Cho $f$ là một hàm CR thuộc lớp $C^\infty$ trên $\partial\Omega$. Khi đó tồn tại đúng một hàm $F$ liên tục trên $\overline\Omega$, chỉnh hình trên $\Omega$ và bằng $f$ trên $\partial\Omega$.
:::

::: proof
*Tính duy nhất.* Hiệu của hai hàm như vậy bằng 0 trên $\partial\Omega$, nên bằng 0 khắp nơi theo @thm:hsev-maximum.

*Một dạng với giá compact.* Tồn tại một hàm $\rho$ chung, thuộc lớp $C^\infty$ trên một lân cận của $\partial\Omega$, là hàm xác định ở gần mọi điểm biên: ta cộng các hàm xác định địa phương bằng một phân hoạch đơn vị. Lấy $f_2$ từ @lem:berg-flat, và nhân hàm này với một hàm cắt bằng 1 ở gần $\partial\Omega$. Ta được $g \in C_c^\infty(\mathbb{C}^n)$ với $g = f$ trên $\partial\Omega$ và $\bar\partial g = \rho^2 \beta$ ở gần $\partial\Omega$. Đặt
$$ \alpha = \bar\partial g \ \text{ trên } \Omega , \qquad \alpha = 0 \ \text{ trên } \mathbb{C}^n \setminus \Omega . $$
Ở gần $\partial\Omega$, ta có $\alpha = \min(\rho, 0)^2 \beta$. Hàm $t \mapsto \min(t, 0)^2$ thuộc lớp $C^1$ trên $\mathbb{R}$. Vậy $\alpha$ có các hệ số trong $C_c^1(\mathbb{C}^n)$. Phương trình $\bar\partial\alpha = 0$ đúng ở ngoài $\partial\Omega$, và đúng tại $\partial\Omega$ nhờ tính liên tục.

*Phần hiệu chỉnh.* Theo @thm:hart-compact với $k = 1$, tồn tại $u \in C_c^1(\mathbb{C}^n)$ sao cho $\bar\partial u = \alpha$, và $u = 0$ trên thành phần không bị chặn của $\mathbb{C}^n \setminus \operatorname{supp} \alpha$. Tập $\mathbb{C}^n \setminus \overline\Omega$ liên thông, không bị chặn và rời với $\operatorname{supp} \alpha$. Vậy $u = 0$ trên tập này, và do đó cả trên $\partial\Omega$. Hàm $F = g - u$ liên tục trên $\overline\Omega$, với $\bar\partial F = \alpha - \alpha = 0$ trên $\Omega$ và $F = f$ trên $\partial\Omega$.
:::

Ở đây, điều kiện $n \ge 2$ được dùng hai lần. Với $n = 1$, không có phương trình tiếp xúc nào, và nghiệm $u$ không nhất thiết có giá compact.

Phần bù phải liên thông. Trên biên của vỏ cầu $\{ 1 < \lvert z \rvert < 2 \}$, cho $f = 0$ trên mặt cầu trong và $f = 1$ trên mặt cầu ngoài. Đây là một hàm CR. Giả sử $F$ tồn tại. Viết $z = (z', z_n)$, và cố định $z'$ với $1 < \lvert z' \rvert < 2$. Đĩa gồm tất cả các $z_n$ thỏa mãn $\lvert z' \rvert^2 + \lvert z_n \rvert^2 < 4$ là tập con của vỏ cầu, và đường tròn biên của đĩa này là tập con của mặt cầu ngoài. Vậy $F = 1$ trên đĩa này theo nguyên lý cực đại. Các đĩa này lấp đầy một tập mở khác rỗng, và vỏ cầu liên thông. Vậy $F = 1$ trên toàn bộ vỏ cầu theo @thm:hsev-identity, và $F$ không bằng 0 trên mặt cầu trong.

::: example ex:berg-boundary-sphere (Một giá trị biên tìm bằng tay)
Cho $c \in \mathbb{C}$ và $f = \bar z (z^2 + c \, w) + \lvert w \rvert^2 z$ trên mặt cầu đơn vị trong $\mathbb{C}^2$. Với những $c$ nào thì $f$ có một thác triển chỉnh hình $F$ vào hình cầu? Trên mặt cầu, $f = z (\lvert z \rvert^2 + \lvert w \rvert^2) + c \, \bar z w = z + c \, \bar z w$. Với $L$ từ @eq:berg-sphere-field, ta được $L f = c \, w^2$. Vậy $f$ là một hàm CR chỉ khi $c = 0$, và khi đó $F(z, w) = z$.
:::

::: check chk:berg-bochner
1. Ở bước nào chứng minh dùng giả thiết $f$ thỏa mãn các phương trình tiếp xúc?
2. Hàm $\bar z w$ trên mặt cầu đơn vị của $\mathbb{C}^2$ có phải là giá trị biên của một hàm chỉnh hình trên hình cầu không?
3. Vì sao điều kiện $\bar\partial f_1 = 0$ trên $\partial\Omega$ không đủ cho chứng minh?
:::
