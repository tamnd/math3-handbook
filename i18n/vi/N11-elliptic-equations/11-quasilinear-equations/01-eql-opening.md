---
title: "Màng xà phòng giữa hai vòng"
source: content/N11-elliptic-equations/11-quasilinear-equations/01-eql-opening.md
source_hash: "541cf41a"
translator: agent
reviewed_by: ""
---

## Phương trình của diện tích nhỏ nhất

Một màng xà phòng tự co lại cho đến khi diện tích của nó nhỏ nhất có thể. Đồ thị của $u$ trên $U$ có diện tích
$$ \mathcal{A}(u) = \int_U \sqrt{1 + |\nabla u|^2} \, dx . $$ {#eq:eql-area}
Đây là năng lượng $\int_U G(\nabla u) \, dx$ với mật độ $G(p) = \sqrt{1 + |p|^2}$ của @ex:edg-area. Nếu $u$ có diện tích nhỏ nhất trong mọi hàm có cùng giá trị biên, thì diện tích không thay đổi ở cấp một khi ta cộng thêm $s \varphi$ với $\varphi \in C_c^\infty(U)$. Từ đó ta được $\int_U \nabla G(\nabla u) \cdot \nabla \varphi \, dx = 0$ (@exr:eql-first-variation), và ở đây $\nabla G(\nabla u) = \frac{\nabla u}{W}$.

::: definition def:eql-minimal-surface (Phương trình của màng xà phòng)
Hàm $u \in C^2(U)$ là nghiệm của *phương trình mặt cực tiểu* trong $U$ nếu
$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 \quad \text{trong } U . $$ {#eq:eql-minimal-surface}
:::

Ta tính đạo hàm. Với $W = \sqrt{1 + |\nabla u|^2}$ ta có $\partial_i W = \frac1W \sum_j \partial_j u \, \partial_{ij} u$. Vậy
$$ \operatorname{div} \frac{\nabla u}{W} = \frac{\Delta u}{W} - \frac{1}{W^3} \sum_{i,j=1}^n \partial_i u \, \partial_j u \, \partial_{ij} u , $$
và sau khi nhân với $W$, phương trình trở thành
$$ \sum_{i,j=1}^n \Big( \delta_{ij} - \frac{\partial_i u \, \partial_j u}{1 + |\nabla u|^2} \Big) \partial_{ij} u = 0 . $$ {#eq:eql-minimal-surface-open}
Với $n = 2$, ta nhân với $W^2$ và được
$$ (1 + u_y^2) \, u_{xx} - 2 u_x u_y \, u_{xy} + (1 + u_x^2) \, u_{yy} = 0 . $$ {#eq:eql-lagrange}
Ở nơi độ dốc nhỏ, phương trình này gần giống $\Delta u = 0$. Ma trận trong @eq:eql-minimal-surface-open xác định dương với mọi giá trị của $\nabla u$. Các giá trị riêng của nó là $\frac{1}{1 + |\nabla u|^2}$ theo hướng của $\nabla u$ và $1$ theo các hướng vuông góc với $\nabla u$. Vậy phương trình là eliptic, nhưng tính eliptic trở nên yếu ở nơi đồ thị dốc. Khó khăn nằm ở đó.

## Màng giữa hai vòng

::: example ex:eql-catenoid (Màng giữa hai vòng)
Lấy $U = \{ x \in \mathbb{R}^2 : 1 < |x| < R \}$. Ta tìm một nghiệm $u = u(r)$, $r = |x|$, bằng $0$ tại vòng ngoài $r = R$ và có giá trị $h > 0$ tại vòng trong. Với một hàm chỉ phụ thuộc vào bán kính, $\nabla u = u'(r) \, \frac xr$. Lấy tích phân của @eq:eql-minimal-surface trên miền giữa hai đường tròn và dùng định lý divergence, ta thấy thông lượng qua mỗi đường tròn là như nhau:
$$ \frac{r \, u'(r)}{\sqrt{1 + u'(r)^2}} = -c $$ {#eq:eql-first-integral}
với một hằng số $c$. Vế trái có giá trị tuyệt đối nhỏ hơn $r$. Điều này phải đúng với mọi $r > 1$, nên $|c| \le 1$. Giải theo $u'$, ta được:
$$ u'(r) = - \frac{c}{\sqrt{r^2 - c^2}} , \qquad u(r) = c \, \Big( \operatorname{arcosh} \frac Rc - \operatorname{arcosh} \frac rc \Big) \quad \text{với } 0 < c \le 1 . $$ {#eq:eql-catenoid}
Đường cong $r = c \cosh \frac{z}{c}$ là một *đường dây xích*, hình dạng của một sợi xích treo, và mặt này là một *mặt dây xích*. Độ cao là
$$ h(c) = \int_1^R \frac{c}{\sqrt{r^2 - c^2}} \, dr , \qquad 0 < c \le 1 . $$ {#eq:eql-height}
Hàm này liên tục và tăng theo $c$, từ $0$ đến
$$ h(1) = \operatorname{arcosh} R . $$ {#eq:eql-critical}
Vậy với mỗi độ cao $0 < h \le \operatorname{arcosh} R$ có đúng một màng đối xứng tròn, và với độ cao lớn hơn thì không có màng nào. Độ cao lớn nhất là $\operatorname{arcosh} 2 = 1.3170$ với $R = 2$ và $\operatorname{arcosh} 3 = 1.7627$ với $R = 3$. Với $c = 1$, độ dốc tại vòng trong là vô hạn.
:::

Số $c$ có một ý nghĩa. Màng kéo vòng trong với một lực có thành phần thẳng đứng $\int_{|x| = 1} \frac{|u'|}{W} \, dS = 2 \pi c$, tính theo đơn vị của sức căng mặt ngoài. Một màng thẳng đứng sẽ kéo với lực $2 \pi$, và không màng nào có thể kéo mạnh hơn. Ta sẽ gặp lại số này trong một phép tính. @fig:eql-catenary cho thấy các màng ứng với năm giá trị của $c$.

::: figure fig:eql-catenary {fig=n11-eql-catenary width=0.8}
Mặt cắt của các màng treo từ vòng ngoài tại $r = 2$, với năm số $c$. Các phần đậm là đồ thị trên $1 \le r \le 2$. Các đường mảnh cho thấy các đường dây xích đi tiếp qua cổ của chúng như thế nào. Với $c = 1$, mặt cắt thẳng đứng tại $r = 1$. Đường nét đứt là đường bao, và không đường dây xích nào qua vòng ngoài vượt lên trên nó.
:::

Các đường mảnh cho thấy điều gì xảy ra ở trên độ cao tới hạn. Trong một khoảng nữa vẫn còn một mặt, đó là một mặt dây xích có cổ nằm giữa hai vòng. Nhưng trên các điểm gần vòng trong, mặt này có hai độ cao, nên nó không phải là một đồ thị. Với @eq:eql-minimal-surface, bài toán không có nghiệm. Trong @prop:eql-annulus ta chứng minh rằng cũng không có nghiệm nào không đối xứng tròn.

## Điều gì quyết định?

Bài toán Dirichlet cho $-\Delta u = 0$ có nghiệm trên mọi miền trơn. Với phương trình mặt cực tiểu, miền có vai trò quan trọng. Ta tìm các điều kiện trên $U$ để

$$ \operatorname{div} \frac{\nabla u}{W} = 0 \ \text{ trong } U , \qquad u = g \ \text{ trên } \partial U $$ {#eq:eql-problem}

có nghiệm với *mỗi* hàm trơn $g$. Kế hoạch gồm bốn bước, và ở mỗi bước ta giả sử đã có một nghiệm trơn:

1. $|u| \le \max |g|$, nhờ so sánh với các hằng số (@sec:eql-comparison);
2. $|\nabla u| \le K$ tại biên, nhờ so sánh với các mặt phẳng. Chỉ ở đây hình dạng của $U$ mới có vai trò (@sec:eql-boundary-gradient);
3. $|\nabla u| \le K$ ở bên trong, nhờ so sánh $u$ với các bản tịnh tiến của chính nó (@sec:eql-interior-gradient);
4. $[\nabla u]_\gamma \le C$, nhờ định lý của Chương 9 (@sec:eql-gradient-holder).

Một cận được chứng minh cho nghiệm trước khi ta biết rằng nghiệm tồn tại được gọi là một *ước lượng tiên nghiệm*. Bước 3 làm cho tính eliptic trở thành đều, và bước 4 làm cho các hệ số liên tục Hölder. Khi đó lý thuyết tuyến tính của Chương 6 áp dụng được cho $u$. Định lý điểm bất động của @sec:eql-leray-schauder biến bốn cận này thành một nghiệm. Ta trình bày định lý này ngay sau nguyên lý so sánh, vì nó cho biết ta cần những cận nào.

::: check chk:eql-opening
1. Vòng ngoài có bán kính $6$ cm và vòng trong có bán kính $2$ cm. Độ cao lớn nhất của một màng là đồ thị bằng bao nhiêu?
2. Vì sao trong @ex:eql-catenoid ta không cần xét $c < 0$?
3. Với $c$ nào thì độ dốc tại vòng trong bằng $1$?
4. Thay $u = xy$ vào @eq:eql-lagrange. Đó có phải là một nghiệm không? Còn $u = \arctan \frac yx$ với $x > 0$ thì sao?
:::
