---
title: Hệ quả
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/06-lgb-consequences.md
source_hash: "7057c9ed"
translator: agent
reviewed_by: ""
---

Trên một mặt với $K \le 0$, tích phân của $K$ trong định lý Gauss-Bonnet địa phương không thể giúp biên khép lại. Mục này biến nhận xét đó thành hai sự kiện về đường trắc địa, rồi đọc ngược định lý holonomy để tìm $K$ tại một điểm từ góc quay quanh các vòng nhỏ.

## Đường trắc địa gặp nhau hai lần

Trên mặt cầu đơn vị hai kinh tuyến rời cực bắc và gặp lại nhau tại cực nam. Chúng cùng nhau bao một múi cầu có hai đỉnh, và @thm:lgb-angle-sum với $n = 2$ cho diện tích của nó: hai góc bằng nhau, chẳng hạn bằng $\alpha$, và $2\alpha = 0 + \iint K\,dA$, nên diện tích là $2\alpha$, như trong @sec:lgb-triangles. Nơi $K \le 0$ điều này không thể xảy ra.

::: proposition prop:lgb-no-digon (Không có đa giác trắc địa hai đỉnh nơi $K \le 0$)
Cho $S$ là một mặt định hướng với $K \le 0$ tại mọi điểm. Khi đó không có đa giác trắc địa nào trên $S$ có hai đỉnh. Vậy hai cung đường trắc địa từ một điểm $\mathbf{p}$ đến một điểm $\mathbf{q} \ne \mathbf{p}$ không bao giờ cùng nhau bao một miền đơn.
:::

::: proof
Cho $P$ là một đa giác trắc địa có hai đỉnh và các góc ngoài $\theta_1$ và $\theta_2$, cả hai nằm trong $(-\pi, \pi)$. Theo @thm:lgb-gauss-bonnet với $\kappa_g = 0$ trên các cạnh,
$$ \iint_P K\,dA = 2\pi - \theta_1 - \theta_2 > 0 , $$
nhưng $K \le 0$ trên $P$, nên tích phân không vượt quá $0$.
:::

::: lean prop:lgb-no-digon
:::

@fig:lgb-digon cho thấy sự tương phản. Mệnh đề không nói rằng hai đường trắc địa từ một điểm không bao giờ gặp lại nhau nơi $K \le 0$. Trên một mặt trụ, đường thẳng đứng và một đường xoắn ốc qua một điểm gặp lại nhau sau khi đường xoắn ốc đi được một vòng (@exr:lgb-cylinder-geodesics). Nhưng hai cung đó không bao một miền đơn: đường cong mà chúng tạo thành đi vòng quanh mặt trụ.

::: figure fig:lgb-digon {fig=g3-lgb-digon width=1.0}
(a) Trên mặt cầu, hai đường trắc địa từ cực bắc gặp lại nhau tại cực nam và bao một múi cầu; ở đây $K > 0$. (b) Trên mặt yên ngựa $z = \frac12(x^2 - y^2)$, nơi $K < 0$, các đường trắc địa từ một điểm tỏa ra xa nhau và không có hai đường nào gặp lại nhau ở gần điểm đó.
:::

Cùng lập luận đó áp dụng cho một đường trắc địa đóng, không có đỉnh hoặc có một đỉnh.

::: corollary cor:lgb-no-closed-geodesic (Đường trắc địa đóng nơi $K \le 0$)
Cho $S$ là một mặt định hướng với $K \le 0$ tại mọi điểm. Khi đó biên của một miền đơn của $S$ không phải là một đường trắc địa đóng, cũng không phải là một đường trắc địa có một đỉnh.
:::

::: proof
Khi không có đỉnh, @thm:lgb-gauss-bonnet cho $\iint_R K\,dA = 2\pi$. Khi có một đỉnh với góc ngoài $\theta \in (-\pi, \pi)$, nó cho $\iint_R K\,dA = 2\pi - \theta > \pi$. Cả hai đều dương.
:::

Đường trắc địa đóng vẫn có thể xuất hiện nơi $K < 0$. Cổ của mặt dây xích và đường tròn eo của hyperboloid $x^2 + y^2 - z^2 = 1$ là các đường trắc địa đóng, và cả hai mặt đều có $K < 0$. Hệ quả nói rằng một đường cong như vậy không bao một miền đơn: nó đi vòng quanh cổ, và mặt không có đĩa nào bên trong nó. Chương 10 biến điều này thành một phát biểu về hình dạng của toàn bộ mặt.

Trên một mặt với $K \le 0$, @thm:lgb-angle-sum cũng nói rằng các góc của một tam giác trắc địa cộng lại không quá $\pi$. Vậy hình học bên trong một miền đơn của một mặt như vậy tròn nhiều nhất là bằng mặt phẳng: các tam giác thì mảnh, và các đường trắc địa từ một điểm không hội tụ lại với nhau.

## Độ cong từ các vòng nhỏ

Định lý holonomy đo độ cong toàn phần của một miền bằng góc quay của một vectơ quanh biên của nó. Với các miền nhỏ, điều này cho độ cong tại một điểm.

::: proposition prop:lgb-small-loop (Độ cong là holonomy trên một đơn vị diện tích)
Cho $\mathbf{p}$ là một điểm của một mặt định hướng, và cho $R_1, R_2, \dots$ là các miền đơn chứa $\mathbf{p}$, sao cho khoảng cách lớn nhất trong không gian từ $\mathbf{p}$ đến một điểm của $R_n$ dần tới $0$. Cho $\Delta_n \in (-\pi, \pi]$ là góc holonomy của biên định hướng dương của $R_n$. Khi đó
$$ K(\mathbf{p}) = \lim_{n \to \infty} \frac{\Delta_n}{A(R_n)} . $$ {#eq:lgb-small-loop}
:::

::: proof
Cho $m_n$ và $M_n$ là giá trị nhỏ nhất và lớn nhất của $K$ trên $R_n$, một tập compact. Khi đó $m_n A(R_n) \le \iint_{R_n} K\,dA \le M_n A(R_n)$, và $m_n$ và $M_n$ dần tới $K(\mathbf{p})$, vì $K$ liên tục. Các diện tích dần tới $0$, vì các miền nằm trong những mảnh ngày càng nhỏ của một bản đồ quanh $\mathbf{p}$. Vậy với $n$ lớn tích phân nằm trong $(-\pi, \pi)$. Theo @thm:lgb-holonomy nó sai khác $\Delta_n$ một bội của $2\pi$, và cả hai đều nằm trong $(-\pi, \pi]$, nên chúng bằng nhau. Khi đó $m_n \le \Delta_n/A(R_n) \le M_n$, và giới hạn được suy ra.
:::

Phép chuyển song song chỉ phụ thuộc vào dạng cơ bản thứ nhất, nên đây là thêm một chứng minh rằng $K$ là nội tại. Đây cũng là cách độ cong được định nghĩa trong số chiều cao hơn. Trong hình học Riemann (G8) độ cong tại một điểm là góc quay của phép chuyển song song quanh các vòng nhỏ, trên một đơn vị diện tích, ứng với mỗi mặt phẳng các hướng.

@fig:lgb-small-loop cho thấy giới hạn trên mặt xuyến của @sec:lgb-holonomy. Với các đường tròn bán kính $\rho$ quanh ba điểm trong mặt phẳng $(u, v)$, chương trình tìm góc quay của một trường song song quanh ảnh của đường tròn và chia nó cho diện tích. Ở đây $E = (2 + \cos v)^2$, $F = 0$ và $G = 1$, nên @eq:lgb-ab cho $a = \sin v$ và $b = 0$. Theo @eq:lgb-frame-derivative một trường song song có $\psi' = -u'\sin v$, và chương trình giải phương trình này quanh đường tròn. Các giá trị khớp với các giá trị của @alg:lgb-holonomy. Khi $\rho \to 0$ các thương dần tới các giá trị $K = \cos v/(2 + \cos v)$ tại ba tâm. Trên mặt cầu đơn vị thương bằng $1$ với mọi chỏm cầu, ngay lập tức, vì ở đó $\iint K\,dA$ là diện tích.

::: figure fig:lgb-small-loop {fig=g3-lgb-small-loop width=0.8}
Góc holonomy chia cho diện tích, với các đường tròn bán kính $\rho$ trong mặt phẳng $(u, v)$ của mặt xuyến $((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$, quanh các điểm với $v = 0.6$, $v = 1.8$ và $v = \pi$. Các đường nét đứt là các giá trị của $K$ tại các tâm. Các thương đạt tới chúng khi $\rho \to 0$, với sai số cỡ $\rho^2$.
:::

::: check chk:lgb-consequences
1. Một tam giác trắc địa trên một mặt với $K < 0$ có thể có tổng các góc bằng $\pi$ không?
2. Đường tròn eo của hyperboloid $x^2 + y^2 - z^2 = 1$ là một đường trắc địa đóng, và hyperboloid có $K < 0$. Vì sao điều này không mâu thuẫn với @cor:lgb-no-closed-geodesic?
3. Một vòng nhỏ quanh một điểm $\mathbf{p}$ bao diện tích $0.01$, và một vectơ được mang quanh nó quay một góc $-0.003$. Ước lượng $K(\mathbf{p})$.
:::
