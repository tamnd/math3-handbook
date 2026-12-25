---
title: "Nơi các hàm riêng bằng không"
source: content/N11-elliptic-equations/08-eigenvalue-problems/05-eei-nodal.md
source_hash: "c7185a11"
translator: agent
reviewed_by: ""
---

## Các miền chỉ có một dấu

Rắc cát lên một màng đang rung. Cát chạy tới những đường đứng yên, tức là tập nút (@def:psv-nodal). Các đường này cắt màng thành nhiều mảnh. Khi một mảnh đi lên thì mảnh bên cạnh đi xuống. Có thể có bao nhiêu mảnh?

::: definition def:eei-nodal-domain (Miền nút)
Cho $u$ là một hàm liên tục trên một tập mở $U$. Một **miền nút** của $u$ là một thành phần liên thông của tập $\{ x \in U : u(x) \ne 0 \}$.
:::

Một miền nút là tập mở, và $u$ chỉ có một dấu trên đó. Trên $(0, 1)$, hàm $\sin k \pi x$ có $k$ miền nút, và nó là hàm riêng ứng với $\lambda_k$. Trong mặt phẳng, số miền nút không còn bằng $k$ nữa, nhưng một nửa của quy tắc vẫn đúng.

Ý tưởng của chứng minh là dùng các mảnh của $u$ làm hàm thử nghiệm. Vậy ta phải biết rằng điều đó được phép.

::: lemma lem:eei-piece (Một mảnh của một hàm)
Cho $U$ bị chặn, cho $u \in H_0^1(U)$ liên tục trong $U$, và cho $N$ là một miền nút của $u$. Khi đó $u \mathbf{1}_N \in H_0^1(U)$, và gradient yếu của nó là $\mathbf{1}_N \nabla u$.
:::

::: proof
Giả sử $u > 0$ trong $N$. Nếu không, lấy $-u$. Với $\varepsilon > 0$, đặt $v = (u - \varepsilon)_+ \mathbf{1}_N$ và $F = \{ x \in N : u(x) \ge \varepsilon \}$. Tập này đóng trong $U$: lấy $x_j \in F$ với $x_j \to x \in U$. Khi đó $u(x) \ge \varepsilon$, nên $x$ nằm trong một miền nút. Miền này mở, nên nó chứa $x_j$ với $j$ lớn, và nó chính là $N$.

Các tập mở $N$ và $U \setminus F$ phủ $U$. Trong tập thứ nhất $v = (u - \varepsilon)_+$, và trong tập thứ hai $v = 0$. Vậy $v$ có gradient yếu $\mathbf{1}_N \mathbf{1}_{\{u > \varepsilon\}} \nabla u$, trước hết với các hàm thử có giá nằm trong một trong hai tập, rồi với mọi hàm thử nhờ một phân hoạch đơn vị. Do đó $v \in H^1(U)$. Vì $0 \le v \le u_+ \in H_0^1(U)$, phần 3 của @prop:esb-zero-rules cho ta $v \in H_0^1(U)$. Khi $\varepsilon \to 0$, các hàm $v$ và gradient của chúng hội tụ trong $L^2(U)$ tới $u \mathbf{1}_N$ và $\mathbf{1}_N \nabla u$.
:::

Cho $u$ là một hàm riêng của $-\Delta$ ứng với $\lambda$. Ta thay $v = u \mathbf{1}_N$ vào phương trình yếu và được
$$ \int_N |\nabla u|^2 \, dx = \lambda \int_N u^2 \, dx . $$ {#eq:eei-piece}
Vậy mỗi mảnh có cùng thương Rayleigh với cả hàm.

::: theorem thm:eei-courant (Định lý Courant về miền nút)
Cho $U$ bị chặn, mở và liên thông, và cho $u$ là một hàm riêng của $-\Delta$ trong $U$ với giá trị biên bằng không, ứng với trị riêng $\lambda_k$. Khi đó $u$ có nhiều nhất $k$ miền nút.
:::

::: proof
Đặt $\lambda = \lambda_k$. Ta có thể lấy $k$ là chỉ số nhỏ nhất ứng với giá trị này, nên $\lambda_i < \lambda$ với $i < k$. Giả sử $u$ có ít nhất $k + 1$ miền nút $N_1, \dots, N_{k+1}$. Các hàm $u_j = u \mathbf{1}_{N_j}$ với $j \le k$ độc lập tuyến tính. Vậy có một hàm $w = \sum_{j=1}^k \alpha_j u_j \ne 0$ trực giao trong $L^2(U)$ với $\varphi_1, \dots, \varphi_{k-1}$: đây là $k - 1$ phương trình tuyến tính cho $k$ số.

Theo @lem:eei-piece, $w \in H_0^1(U)$. Các mảnh rời nhau, nên @eq:eei-piece cho ta $\lVert \nabla w \rVert^2 = \lambda \lVert w \rVert^2$. Viết $w = \sum_i c_i \varphi_i$. Ở đây $c_i = 0$ với $i < k$, và phần 2 của @thm:eei-spectrum cho ta
$$ \sum_{i \ge k} (\lambda_i - \lambda) \, c_i^2 = 0 . $$
Mọi số hạng đều $\ge 0$. Vậy $c_i = 0$ mỗi khi $\lambda_i > \lambda$, và $w$ là một hàm riêng ứng với $\lambda$.

Nhưng $w = 0$ trên tập mở $N_{k+1}$. Hàm $e^{\sqrt\lambda \, s} \, w(x)$ điều hòa trên $U \times \mathbb{R}$, vì $\partial_s^2$ cho ta thừa số $\lambda$ và $\Delta w = -\lambda w$. Theo @prop:plp-analytic, nó bằng tổng chuỗi Taylor của nó ở gần mỗi điểm. Vậy tập các điểm mà tại đó hàm này triệt tiêu cùng với mọi đạo hàm của nó là một tập mở. Tập đó cũng đóng, và nó chứa $N_{k+1} \times \mathbb{R}$. Vì $U \times \mathbb{R}$ liên thông, $w = 0$ trong $U$. Đây là một mâu thuẫn.
:::

Đây là **định lý Courant về miền nút**. Bước cuối cùng được gọi là *thác triển duy nhất*: một nghiệm bằng $0$ trên một hình cầu nhỏ thì bằng $0$ ở mọi nơi. Đó là chỗ ta dùng đến việc toán tử là $-\Delta$. Với các toán tử của @sec:eei-symmetric có $A$ không trơn, ta không có bước này. Các hàm riêng vẫn liên tục (Chương 9), và công thức min-max vẫn cho ta một cận. Giả sử $\lambda_k = \dots = \lambda_{k+r-1} < \lambda_{k+r}$. Nếu một hàm riêng ứng với giá trị này có $k + r$ miền nút, thì không gian sinh bởi các mảnh sẽ có số chiều $k + r$ và có các thương $\le \lambda_k$, nên $\lambda_{k+r} \le \lambda_k$. Do đó có nhiều nhất $k + r - 1$ miền nút.

Với $k = 1$, định lý cho ta một miền nút, nên $\varphi_1$ chỉ có một dấu. Với $k = 2$, nó cho ta đúng hai miền nút (@exr:eei-second).

## Một âm, nhiều hình

::: example ex:eei-square-ten (Trị riêng 10 của một hình vuông)
Trên $(0, \pi)^2$, các trị riêng là $j^2 + k^2 = 2, 5, 5, 8, 10, 10, \dots$, nên $\lambda_5 = \lambda_6 = 10$. Lấy
$$ u_t = \sin x \sin 3y + t \, \sin 3x \sin y = \sin x \sin y \, \big( 1 + 2 \cos 2y + t \, (1 + 2 \cos 2x) \big) . $$ {#eq:eei-square-ten}
Dạng thứ hai dùng $\sin 3y = \sin y \, (1 + 2 \cos 2y)$. Với $t = 0$, tập nút gồm hai đường thẳng, và có $3$ miền nút. Với $t = 1$, nó là đường cong kín $\cos 2x + \cos 2y = -1$, không chạm vào biên. Đường này chia hình vuông thành $2$ miền. Với $t = -1$, tập nút là $\cos 2x = \cos 2y$, tức là hai đường chéo, với $4$ miền. Theo định lý, số miền nhiều nhất là $5$. Không hàm nào trong họ này đạt tới số đó. Số miền thay đổi tại $t = \frac13$: với $0 \le t \le \frac13$, các đường nút kết thúc trên các cạnh $x = 0$ và $x = \pi$, còn với $\frac13 < t < 3$, chúng không chạm vào biên (@fig:eei-nodal).
:::

::: figure fig:eei-nodal {fig=n11-eei-nodal width=0.95}
Các đường nút của các hàm $u_t$ trong @eq:eei-square-ten với sáu giá trị của $t$. Tất cả các hàm này ứng với trị riêng $10$. Con số bên dưới mỗi hình vuông là số miền nút của hàm, đếm bằng @alg:eei-nodal.
:::

::: pitfall pit:eei-courant (Ba cách hiểu sai định lý)
Số $k$ là vị trí trong danh sách, kể cả bội. Với trị riêng $10$, vị trí là $5$, vị trí đầu tiên của giá trị này, chứ không phải $6$. Thứ hai, định lý không cho ta cận dưới nào: với $k$ lớn có thể có các hàm riêng với $2$ miền nút. Thứ ba, $U$ phải liên thông. Với hai đĩa bằng nhau và rời nhau, $\lambda_1 = \lambda_2$, và một hàm riêng ứng với giá trị này có thể có hai miền nút.
:::

::: check chk:eei-nodal
1. Hãy chứng tỏ rằng $u_t$ ứng với trị riêng $5$ của hình vuông, $u_t = \sin x \sin 2y + t \sin 2x \sin y$, có $2$ miền nút với mọi số thực $t$.
2. Trên $(0, \pi)^2$, hàm $\sin 2x \sin 2y$ có $4$ miền nút. Nó ứng với $k$ nào?
3. Cho $N$ là một miền nút của một hàm riêng ứng với $\lambda$. Hãy chứng tỏ rằng $\lambda_1(N) \le \lambda$. (Nếu $N$ trơn thì có đẳng thức, theo dấu của $u$ và phần 4 của @thm:eei-principal.)
4. Chứng minh của @thm:eei-courant không còn dùng được ở bước nào với hai đĩa rời nhau?
:::
