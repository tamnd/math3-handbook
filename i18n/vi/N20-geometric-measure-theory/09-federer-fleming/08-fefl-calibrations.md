---
title: "Dạng định cỡ"
source: content/N20-geometric-measure-theory/09-federer-fleming/08-fefl-calibrations.md
source_hash: "5bb0849d"
translator: agent
reviewed_by: ""
---

@thm:fefl-plateau cho một dòng có khối lượng nhỏ nhất nhưng không chỉ ra nó. Ở đây ta bắt đầu từ một mặt cho trước và chứng minh rằng không mặt nào khác với cùng biên có diện tích nhỏ hơn. Chứng minh cần một dạng vi phân, và nó so sánh mặt đó với mọi đối thủ cùng một lúc.

::: definition def:fefl-calibration (Dạng định cỡ)
Cho $1 \le m \le n$. Một **dạng định cỡ** (calibration) là một $m$-dạng trơn đóng $\phi$ trên $\mathbb{R}^n$ có đối khối lượng không quá $1$ tại mỗi điểm. Một dòng $T$ có số chiều $m$ với giá compact và khối lượng hữu hạn là một **dòng được định cỡ** bởi $\phi$ nếu $T(\phi) = \mathbf{M}(T)$.
:::

Ta luôn có $T(\phi) = \int \langle \phi, \vec{T} \rangle \, d\lVert T \rVert \le \mathbf{M}(T)$. Do đó $T$ được định cỡ khi và chỉ khi $\langle \phi, \vec{T} \rangle = 1$ hầu khắp nơi đối với $\lVert T \rVert$.

::: proposition prop:fefl-calibration (Dòng được định cỡ có khối lượng nhỏ nhất) {lean="none: Mathlib has no currents and no comass"}
Cho $T$ là một dòng được định cỡ bởi $\phi$, có số chiều $m \ge 1$. Cho $T'$ là một dòng có khối lượng hữu hạn, giá compact và $\partial T' = \partial T$. Khi đó $\mathbf{M}(T) \le \mathbf{M}(T')$, và dấu bằng xảy ra khi và chỉ khi $T'$ cũng được định cỡ bởi $\phi$. Nói riêng, một dòng nguyên được định cỡ là dòng cực tiểu hóa khối lượng.
:::

::: proof
Theo @cor:curr-cone, chu trình $T' - T$ là biên của một dòng $R$ có giá compact. Vì $d\phi = 0$, ta có $(T' - T)(\phi) = R(d\phi) = 0$. Do đó
$$ \mathbf{M}(T) = T(\phi) = T'(\phi) \le \mathbf{M}(T') , $$ {#eq:fefl-calibration}
và hai số cuối bằng nhau khi và chỉ khi $T'$ được định cỡ.
:::

Trong @fig:fefl-calibration, một hình tròn phẳng được so sánh với một mái vòm trên nó.

::: figure fig:fefl-calibration {fig=n20-fefl-calibration width=0.95}
Một hình tròn phẳng và một mái vòm có cùng biên, nhìn từ bên cạnh, và trường hằng của một dạng định cỡ. (a) Trường này là pháp tuyến đơn vị của hình tròn, nên thông lượng qua hình tròn là diện tích. (b) Cùng thông lượng đó đi qua mái vòm, nhưng trường không vuông góc với mái vòm ở mọi nơi. Vì vậy diện tích của mái vòm lớn hơn.
:::

::: example ex:fefl-disc (Các mảnh phẳng và đồ thị cực tiểu)
Cho $T = [\![D]\!]$ với hình tròn đơn vị $D$ trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$. Dạng hằng $\phi = dx^1 \wedge dx^2$ là một dạng định cỡ, và $T(\phi) = \pi$. Vậy hình tròn cực tiểu hóa khối lượng. Nếu $T'$ là một dòng khác có khối lượng nhỏ nhất thì $\vec{T'} = e_1 \wedge e_2$ hầu khắp nơi, và một mái vòm không có tính chất này.

Với $m = n - 1$, một dạng là một trường vectơ: $\phi = \sum_i (-1)^{i-1} X_i \, dx^1 \wedge \dots \widehat{dx^i} \dots \wedge dx^n$, với $d\phi = \operatorname{div} X \, dx^1 \wedge \dots \wedge dx^n$. Theo phần 3 của @prop:curr-comass-rules, đối khối lượng của nó là $|X|$. Vậy một dạng định cỡ của một siêu mặt là một trường có divergence bằng $0$, có độ dài không quá $1$, và là pháp tuyến đơn vị trên mặt. Với đồ thị của một hàm trơn $v$, các tịnh tiến thẳng đứng của pháp tuyến đơn vị cho trường
$$ X(x, t) = \frac{(-\nabla v(x), 1)}{\sqrt{1 + |\nabla v(x)|^2}} , \qquad \operatorname{div} X = - \operatorname{div} \frac{\nabla v}{\sqrt{1 + |\nabla v|^2}} . $$
Trường này có divergence bằng $0$ khi và chỉ khi $v$ là nghiệm của phương trình mặt cực tiểu. Nếu $v$ là một nghiệm trên $\mathbb{R}^{n-1}$ thì mỗi mảnh bị chặn của đồ thị của nó có khối lượng biên hữu hạn đều cực tiểu hóa khối lượng.
:::

Theo @eq:fefl-calibration, một dòng được định cỡ có khối lượng nhỏ nhất ngay cả trong các dòng có số bội thực. Vì vậy một dòng nguyên chỉ tốt nhất trong các dòng nguyên thì không có dạng định cỡ nào.

## Mặt phức

Cho $\mathbb{C}^k = \mathbb{R}^{2k}$ với các tọa độ $z_j = x_j + i y_j$, theo thứ tự $(x_1, y_1, \dots, x_k, y_k)$. Đặt $Jv = iv$, và đặt
$$ \Omega = \sum_{j=1}^k dx^j \wedge dy^j , \qquad \Omega(v, w) = \langle Jv, w \rangle . $$ {#eq:fefl-kaehler}
Một không gian con phức $V$ có số chiều phức $p$ có *định hướng tự nhiên* được cho bởi $u_1, Ju_1, \dots, u_p, Ju_p$ với một cơ sở unita $u_1, \dots, u_p$.

::: theorem thm:fefl-wirtinger (Bất đẳng thức Wirtinger cho dạng) {lean="none: Mathlib has the exterior powers of a module but no comass"}
Cho $1 \le p \le k$. Với các vectơ trực chuẩn $v_1, \dots, v_{2p} \in \mathbb{C}^k$, ta có
$$ \Big| \Big\langle \frac{\Omega^p}{p!} , \, v_1 \wedge \dots \wedge v_{2p} \Big\rangle \Big| \le 1 . $$ {#eq:fefl-wirtinger}
Giá trị này là $1$ khi và chỉ khi các vectơ sinh ra một không gian con phức và có định hướng tự nhiên của nó. Vậy $\frac{1}{p!} \Omega^p$ là một dạng định cỡ.
:::

Đây là **bất đẳng thức Wirtinger cho dạng**.

::: proof
Gọi $V$ là không gian sinh bởi các vectơ, và gọi $P$ là phép chiếu trực giao lên $V$. Ánh xạ $A = PJ$ trên $V$ thỏa mãn $\langle Av, w \rangle = \Omega(v, w) = -\langle v, Aw \rangle$. Do đó $A$ là phản đối xứng và nói riêng là chuẩn tắc. Ta dùng dạng chuẩn của @cor:spec-real-normal-form. Các giá trị riêng thực của $A$ là $0$, và mỗi khối cấp $2$ có các giá trị riêng $\pm ib$. Vì $\dim V$ chẵn, số các số không là chẵn, và ta ghép chúng thành từng cặp. Vậy $V$ có một cơ sở trực chuẩn $e_1, f_1, \dots, e_p, f_p$ với $Ae_j = \lambda_j f_j$, $Af_j = -\lambda_j e_j$ và $\lambda_j \ge 0$. Trong cơ sở đối ngẫu, ta có
$$ \Omega|_V = \sum_{j=1}^p \lambda_j \, e_j^* \wedge f_j^* , \qquad \frac{1}{p!} \Omega^p \big|_V = \lambda_1 \cdots \lambda_p \; e_1^* \wedge f_1^* \wedge \dots \wedge e_p^* \wedge f_p^* , $$
vì các $2$-dạng giao hoán với nhau và bình phương của $e_j^* \wedge f_j^*$ là $0$. Giá trị trong @eq:fefl-wirtinger là $\pm \lambda_1 \cdots \lambda_p$, với dấu $+$ nếu $v_1, \dots, v_{2p}$ có định hướng của cơ sở mới. Theo bất đẳng thức Cauchy-Schwarz, $\lambda_j = \langle Je_j, f_j \rangle \le |Je_j| \, |f_j| = 1$. Điều này chứng minh @eq:fefl-wirtinger.

Nếu giá trị là $1$ thì dấu là $+$ và mỗi $\lambda_j = 1$. Dấu bằng trong bất đẳng thức Cauchy-Schwarz cho $f_j = Je_j$. Vậy $V$ là một không gian con phức, và các $e_j$ tạo thành một cơ sở unita của nó. Ngược lại, với một không gian con phức $V$, ta có $A = J$ trên $V$, và một cơ sở $u_1, Ju_1, \dots$ cho $\lambda_j = 1$. Dạng $\Omega$ có hệ số hằng, nên nó đóng.
:::

::: corollary cor:fefl-complex (Mặt phức có khối lượng nhỏ nhất) {lean="none: Mathlib has no currents"}
Cho $T$ là một dòng nguyên có số chiều $2p$ trong $\mathbb{C}^k$ với giá compact. Giả sử tại $\lVert T \rVert$-hầu hết mọi điểm, $\vec{T}$ là định hướng tự nhiên của một không gian con phức. Khi đó $T$ cực tiểu hóa khối lượng.
:::

Điều này áp dụng cho mọi mảnh bị chặn của một đa tạp con phức có khối lượng biên hữu hạn. Các điểm kỳ dị không gây hại nếu chúng tạo thành một tập có độ đo không và $T$ vẫn là một dòng nguyên với cùng biên.

::: example ex:fefl-cusp (Một mặt kỳ dị có diện tích nhỏ nhất)
Cho $f(t) = (t^2, t^3)$ với $t \in \mathbb{C}$, và cho $T = f_\# [\![ \{|t| \le \sigma\} ]\!]$ trong $\mathbb{C}^2$. Ảnh nằm trên đường cong $w^2 = z^3$, xem @fig:fefl-cusp. Ánh xạ này là đơn ánh, vì $t = \frac wz$ với $z \ne 0$. Với $t \ne 0$, vi phân của nó là tuyến tính phức với ảnh $\mathbb{C} \cdot (2t, 3t^2)$. Vậy $T$ là dòng nguyên với số bội $1$, và theo @cor:fefl-complex, nó cực tiểu hóa khối lượng.

Jacobi của $f$ là $|f'(t)|^2 = 4|t|^2 + 9|t|^4$. Với $s = \sigma^2$, diện tích là
$$ \mathbf{M}(T) = 2\pi \int_0^\sigma (4 \rho^2 + 9 \rho^4) \, \rho \, d\rho = \pi \, (2 s^2 + 3 s^3) . $$ {#eq:fefl-cusp-area}
Vì $|f(t)|^2 = |t|^4 + |t|^6$, phần nằm trong hình cầu bán kính $r$ ứng với $s^2 + s^3 = r^2$. Với $r = 1$, điều này cho $s = 0.7549$ và diện tích $\pi (2 + s^3) = 7.635$. Khi $r \to 0$ ta có $s \approx r$, và diện tích chia cho $\pi r^2$ tiến tới $2$. Với một mặt $C^1$ qua $0$, giới hạn này là $1$. Vậy giá của $T$ không phải là một mặt $C^1$ ở gần $0$, thế mà không mặt nào với cùng biên có diện tích nhỏ hơn.
:::

::: figure fig:fefl-cusp {fig=n20-fefl-cusp width=0.95}
Mặt $w^2 = z^3$ ở gần $0$. (a) Hai phần thực của $w$ trên đường tròn $|z| = r$, theo góc của $z$. Một đường cong chỉ khép lại sau hai vòng. (b) Diện tích trong hình cầu bán kính $r$, chia cho $\pi r^2$. Khi $r \to 0$, nó tiến tới $2$.
:::

Các điểm kỳ dị có thể xấu đến mức nào? Cho $T$ là một dòng cực tiểu hóa khối lượng có số chiều $m \ge 2$ trong $\mathbb{R}^n$ với $n - m \ge 2$. Xét các điểm của $\operatorname{supp} T \setminus \operatorname{supp} \partial T$ mà ở gần chúng giá không phải là một mặt trơn. Almgren chứng minh rằng các điểm này tạo thành một tập có số chiều không quá $m - 2$ [@almgren2000]. De Lellis và Spadaro đưa ra một chứng minh ngắn hơn [@delellisspadaro2014; @delellisspadaro2016; @delellisspadaro2016a]. Ta chỉ phát biểu định lý này. @ex:fefl-cusp cho thấy không thể cải thiện số $m - 2$ khi $m = 2$.

::: check chk:fefl-calibrations
1. Dạng $\phi = 2 \, dx^1 \wedge dx^2$ có phải là một dạng định cỡ trên $\mathbb{R}^3$ không? Dạng $\phi = \cos(x_1) \, dx^1 \wedge dx^2$ có phải không?
2. Cho $T = [\![D]\!] - [\![D']\!]$ với hai hình tròn rời nhau trong mặt phẳng $x_3 = 0$. Có phải $T$ được định cỡ bởi $dx^1 \wedge dx^2$ không? Nó có cực tiểu hóa khối lượng không?
3. Tính $\langle \Omega, v \wedge w \rangle$ trong $\mathbb{C}^2$ với $v = \partial_{x_1}$ và $w = \cos \alpha \, \partial_{y_1} + \sin \alpha \, \partial_{x_2}$.
:::
