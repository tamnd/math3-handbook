---
title: "Các trị riêng Neumann"
source: content/N11-elliptic-equations/08-eigenvalue-problems/03-eei-neumann.md
source_hash: "277d5260"
translator: agent
reviewed_by: ""
---

## Một biên tự do

Để cho mép của màng chuyển động tự do, hoặc cách nhiệt các bức tường của một căn phòng được sưởi. Khi đó điều kiện biên là $\partial_\nu u = 0$. Trong dạng yếu, điều kiện này không xuất hiện, như trong @def:ewk-neumann: ta chỉ lấy nhiều hàm thử hơn. Cho $U$ là một miền Lipschitz liên thông. Một số $\mu$ là một **trị riêng Neumann** của $-\Delta$ trong $U$ nếu có một hàm $u \ne 0$ trong $H^1(U)$ sao cho
$$ \int_U \nabla u \cdot \nabla v \, dx = \mu \int_U u v \, dx \qquad \text{với mọi } v \in H^1(U) . $$ {#eq:eei-neumann-weak}
Các hàm hằng thỏa mãn điều này với $\mu = 0$.

::: proposition prop:eei-neumann (Các trị riêng Neumann)
Cho $U$ là một miền Lipschitz liên thông.

1. Các trị riêng Neumann lập thành một dãy $0 = \mu_1 < \mu_2 \le \mu_3 \le \cdots$ với $\mu_k \to \infty$, trong đó mỗi trị riêng xuất hiện số lần bằng số chiều hữu hạn của không gian riêng của nó. Có các hàm riêng $\psi_k$ ứng với $\mu_k$ lập thành một hệ trực chuẩn đầy đủ của $L^2(U)$, và
$$ \mu_k = \min_{\dim E = k} \ \max_{u \in E, \, u \ne 0} \frac{\lVert \nabla u \rVert^2}{\lVert u \rVert^2} , $$ {#eq:eei-neumann-minmax}
trong đó $E$ chạy trên các không gian con có số chiều $k$ của $H^1(U)$.
2. $\mu_k \le \lambda_k$ với mọi $k$, trong đó $\lambda_k$ là các trị riêng Dirichlet.
3. Với mọi $u \in H^1(U)$ có trung bình $u_U$
$$ \lVert u - u_U \rVert \le \frac{1}{\sqrt{\mu_2}} \, \lVert \nabla u \rVert , $$ {#eq:eei-best-constant}
và không thể có hằng số nhỏ hơn.
:::

Chứng minh để lại cho @exr:eei-neumann-proof. Nó lặp lại @thm:eei-spectrum cho dạng $\int \nabla u \cdot \nabla v + \int uv$. Miền phải là một miền Lipschitz, vì ta cần phép nhúng compact của $H^1(U)$ vào $L^2(U)$, và một miền với nhiều phòng nhỏ có thể mất tính chất này.

Vậy hằng số tốt nhất trong bất đẳng thức Poincaré-Wirtinger (@thm:esm-poincare-wirtinger) với $p = 2$ là $\mu_2^{-1/2}$. Với $U = (0, \pi)$ ta có $\mu_2 = 1$ với hàm riêng $\cos x$, đúng như @ex:esm-wirtinger đã tìm ra.

Số $\mu_2$ có một ý nghĩa trong một căn phòng được sưởi. Nhiệt độ $v$ thỏa mãn $v_t = \Delta v$ với tường cách nhiệt. Với giá trị ban đầu $\sum_k c_k \psi_k$, nhiệt độ là
$$ v(x, t) = \sum_k c_k \, e^{-\mu_k t} \, \psi_k(x) . $$
Số hạng đầu là nhiệt độ trung bình, không thay đổi theo thời gian. Chuẩn của phần còn lại không vượt quá $e^{-\mu_2 t}$ nhân với chuẩn của nó tại $t = 0$. Với hai phòng nối nhau bằng một hành lang hẹp có bề rộng $w$, @ex:esm-dumbbell cho thấy $\mu_2 < 2w$. Nhiệt có thể truyền từ phòng này sang phòng kia chậm tùy ý.

## Phòng lớn hơn có thể truyền nhiệt nhanh hơn

Với trị riêng Dirichlet, một miền nhỏ hơn có các âm cao hơn. Nhiều bạn đọc nghĩ rằng ở đây cũng vậy.

::: example ex:eei-rectangles (Một hình chữ nhật trong một hình vuông)
Hình chữ nhật $(0, l) \times (0, h)$ có các hàm riêng $\cos \frac{j \pi x}{l} \cos \frac{k \pi y}{h}$ với các trị riêng Neumann
$$ \pi^2 \Big( \frac{j^2}{l^2} + \frac{k^2}{h^2} \Big) , \qquad j, k = 0, 1, 2, \dots $$ {#eq:eei-rectangle}
(@exr:eei-neumann-rectangle). Vậy $\mu_2 = \pi^2 / \max(l, h)^2$: chỉ cạnh dài hơn là đáng kể. Hình vuông đơn vị có $\mu_2 = \pi^2 = 9.870$. Một hình chữ nhật với các cạnh $1.3$ và $0.1$, xoay đi $45$ độ, nằm vừa trong hình vuông này, vì $\frac{1.3 + 0.1}{\sqrt2} = 0.990 < 1$. Nó có $\mu_2 = \frac{\pi^2}{1.69} = 5.840$. Tập nhỏ hơn có trị riêng *thấp hơn* (@fig:eei-neumann).
:::

::: figure fig:eei-neumann {fig=n11-eei-neumann width=0.95}
(a) Hình vuông đơn vị chứa một hình chữ nhật xoay với các cạnh $1.3$ và $0.1$. Các đường là các đường mức của hàm riêng Neumann thứ hai của hình chữ nhật. (b) Năm trị riêng đầu tiên của hai tập, các chấm cho hình vuông và các vòng tròn nhỏ cho hình chữ nhật. Ở vị trí $2$, tập lớn hơn có giá trị lớn hơn, $9.870$ so với $5.840$.
:::

::: pitfall pit:eei-neumann-monotone (Thác triển bằng không)
Trong chứng minh tính đơn điệu theo miền, ta thác triển một hàm thử nghiệm bằng $0$ ra ngoài miền. Một hàm của $H^1(\tilde U)$ không bằng $0$ trên biên sẽ có một bước nhảy sau bước này, và không còn thuộc $H^1(U)$ nữa. Vậy chứng minh của phần 3 trong @cor:eei-monotone không dùng được cho @eq:eei-neumann-minmax, và theo @ex:eei-rectangles thì khẳng định tương ứng cho các trị riêng Neumann là sai.
:::

::: check chk:eei-neumann
1. Vì sao $\mu_2 > 0$ với một miền liên thông? Với hợp của hai đĩa rời nhau, $\mu_2$ bằng bao nhiêu?
2. Hãy chứng tỏ rằng một hàm riêng $\psi_k$ với $k \ge 2$ có trung bình $0$.
3. Hình vuông $(0, a)^2$ với $a < 1$ nằm trong hình vuông đơn vị. Hãy so sánh $\mu_2$. Điều này có mâu thuẫn với @ex:eei-rectangles không?
4. Hãy chứng minh phần 2 của @prop:eei-neumann từ hai công thức min-max.
:::
