---
title: Các trường mặt phẳng trong không gian
source: content/G4-manifolds/11-frobenius/01-frb-plane-fields.md
source_hash: "eb6c4d30"
translator: agent
reviewed_by: ""
---

Tại mỗi điểm $(x, y, z)$ của $\mathbb{R}^3$, lấy mặt phẳng gồm các vectơ $v$ với $dz(v) = 0$, tức là mặt phẳng nằm ngang. Các mặt phẳng này khớp với nhau: mặt $z = c$ đi qua điểm đó nhận chúng làm các mặt phẳng tiếp xúc. Bây giờ lấy mặt phẳng gồm các vectơ $v$ với $(dz - y \, dx)(v) = 0$. Nó chứa $\partial/\partial y$ và $\partial/\partial x + y \, \partial/\partial z$. Dọc trục $x$ nó nằm ngang, và dọc một đường thẳng song song với trục $y$ nó xoay, với độ dốc $y$ theo hướng của $x$. @fig:frb-contact vẽ cả hai đường thẳng đó. Mục này hỏi những trường mặt phẳng nào khớp với nhau thành các mặt.

::: figure fig:frb-contact {fig=g4-frb-contact width=1.0}
Các mặt phẳng $\ker(dz - y \, dx)$. (a) Dọc trục $x$, nơi $y = 0$, mọi mặt phẳng đều nằm ngang. (b) Dọc đường thẳng $x = 0$, $z = 0$, song song với trục $y$, mặt phẳng tại $(0, y, 0)$ chứa $\partial/\partial y$ và có độ dốc $y$ theo hướng của $x$. Nó xoay quanh đường thẳng đó khi $y$ tăng, và không bao giờ thẳng đứng.
:::

## Phân bố

::: definition def:frb-distribution (Phân bố)
Cho $M$ là một đa tạp trơn có số chiều $n$, và cho $1 \le k \le n$. Một **phân bố trên đa tạp** $M$, có hạng $k$, là một cách chọn một không gian con tuyến tính $\mathcal{D}_p \subseteq T_pM$ có số chiều $k$ tại mỗi $p \in M$, trơn theo nghĩa sau. Mỗi điểm của $M$ có một lân cận $U$ cùng các trường vectơ trơn $X_1, \dots, X_k$ trên $U$ lập thành một cơ sở của $\mathcal{D}_q$ tại mỗi $q \in U$. Các trường như vậy là một khung địa phương của $\mathcal{D}$. Một trường vectơ $X$ trên một tập mở $U$ nằm trong $\mathcal{D}$ khi $X_q \in \mathcal{D}_q$ với mỗi $q \in U$.
:::

::: lean def:frb-distribution
:::

Hợp của các không gian $\mathcal{D}_p$ là một phân thớ con của $TM$ có hạng $k$, như trong @sec:vbd-constructions, và mỗi phân thớ con của $TM$ đều sinh ra theo cách này. Một phân bố hạng $1$ là một trường đường thẳng, và một phân bố hạng $2$ là một trường mặt phẳng. Từ này không liên quan gì đến các phân bố của giải tích.

Các ví dụ của chương này đến từ các trường vectơ và từ các $1$-dạng. Một trường vectơ $X$ không triệt tiêu ở đâu sinh ra một phân bố hạng $1$. Cho $\theta$ là một $1$-dạng trên $M$ không triệt tiêu ở đâu. Khi đó $\ker\theta$ là một phân bố hạng $n - 1$. Để thấy điều này, viết $\theta = a_1 dx^1 + \dots + a_n dx^n$ trong một bản đồ tại $p$. Có một $a_i(p) \ne 0$, chẳng hạn $a_n$, và khi đó $a_n \ne 0$ gần $p$. Các trường
$$ X_i = \frac{\partial}{\partial x^i} - \frac{a_i}{a_n} \frac{\partial}{\partial x^n} , \qquad 1 \le i \le n - 1 , $$ {#eq:frb-kernel-frame}
là độc lập, vì $n - 1$ thành phần đầu của chúng là các thành phần của $\partial/\partial x^i$, và $\theta(X_i) = 0$. Vậy chúng là một khung địa phương của $\ker\theta$. Cùng lập luận đó chỉ ra rằng hạt nhân chung của $m$ dạng vi phân bậc $1$ độc lập là một phân bố hạng $n - m$. Gần mỗi điểm, có một định thức con cấp $m \times m$ của ma trận hệ số của chúng khả nghịch, và quy tắc Cramer cho một khung như trên.

::: example ex:frb-four-fields (Bốn trường mặt phẳng)
1. Trên $\mathbb{R}^3$, $\ker dz$ có khung toàn cục $\partial/\partial x$, $\partial/\partial y$.
2. Trên $\mathbb{R}^3$, $\ker(dz - y \, dx)$ có khung toàn cục cho bởi @eq:frb-kernel-frame,
$$ X = \frac{\partial}{\partial x} + y \frac{\partial}{\partial z} , \qquad Y = \frac{\partial}{\partial y} . $$ {#eq:frb-contact-frame}
3. Trên $\mathbb{R}^3 \setminus \{0\}$, mặt phẳng $\mathcal{D}_p = p^\perp$ là hạt nhân của $x \, dx + y \, dy + z \, dz$, và nó là mặt phẳng tiếp xúc của mặt cầu quanh $0$ đi qua $p$. Gần mỗi điểm, có hai trong các trường quay $L_x$, $L_y$, $L_z$ của @prop:vff-rotation-brackets độc lập, và chúng là một khung địa phương.
4. Trên $S^3$, cho $\mathcal{H}_q$ là không gian sinh bởi $X_2(q)$ và $X_3(q)$ của @eq:vbd-s3-frame. Nó là mặt phẳng của $T_qS^3$ trực giao với trường Hopf $X_1$, tức là với đường tròn của ánh xạ Hopf đi qua $q$.
:::

## Đường thẳng và mặt phẳng

Một trường đường thẳng luôn khớp với nhau thành các đường cong. Cho $\mathcal{D}$ có hạng $1$, và gần $p$ cho $X$ là một khung địa phương. Theo định lý hộp dòng (@thm:vff-flow-box), có một bản đồ tại $p$ trong đó $X = \partial/\partial x^1$. Khi đó các đường $x^2, \dots, x^n$ không đổi là các đường cong có các đường tiếp tuyến là $\mathcal{D}$.

Một trường mặt phẳng có thể không khớp với nhau thành các mặt. Giả sử một mặt $S$ đi qua $0$ nhận các mặt phẳng $\ker(dz - y \, dx)$ làm các mặt phẳng tiếp xúc. Các mặt phẳng này không chứa $\partial/\partial z$, nên phép chiếu $(x, y, z) \mapsto (x, y)$ là đơn ánh trên mỗi mặt phẳng tiếp xúc của $S$. Theo định lý hàm ngược, $S$ là đồ thị của một hàm trơn $z = u(x, y)$ gần $0$. Các mặt phẳng tiếp xúc của nó là các hạt nhân của $dz - u_x dx - u_y dy$, nên $u_x = y$ và $u_y = 0$. Khi đó $u_{xy} = 1$ và $u_{yx} = 0$, trái với tính đối xứng của các đạo hàm cấp hai. Vậy không có mặt nào tiếp xúc với các mặt phẳng này, kể cả gần một điểm.

Các đường cong tiếp xúc với các mặt phẳng cho thấy cùng sự thất bại đó. Đi từ $0$ dọc trục $x$ tới $(a, 0, 0)$, rồi dọc $\partial/\partial y$ tới $(a, b, 0)$. Cả hai đường cong đều tiếp xúc với các mặt phẳng, vì $dz = y \, dx = 0$ trên đường thứ nhất và $dz = 0$ trên đường thứ hai. Bây giờ đi trước tới $(0, b, 0)$ rồi dọc $X$. Trên đường cong này $y = b$ và $dz = b \, dx$, nên nó kết thúc tại $(a, b, ab)$. Một mặt đi qua $0$ tiếp xúc với các mặt phẳng sẽ chứa cả hai đường cong. Hai điểm cuối nằm trên cùng một điểm $(a, b)$ và chênh nhau về độ cao một lượng $ab$, diện tích của hình chữ nhật.

::: check chk:frb-plane-fields
1. Hãy cho một khung toàn cục của $\ker(dz - x \, dy)$ trên $\mathbb{R}^3$.
2. Chứng minh rằng $\partial/\partial z$ không nằm trong $\ker(dz - y \, dx)$ tại bất kỳ điểm nào. Những vectơ thẳng đứng nào nằm trong nó?
3. Chứng minh rằng $X_2(q)$ và $X_3(q)$ của @eq:vbd-s3-frame trực giao với $X_1(q)$ và với $q$.
:::
