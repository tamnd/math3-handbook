---
title: Một phương trình, nhiều nghiệm
source: content/N9-partial-differential-equations/01-examples-classification/01-pcl-opening.md
source_hash: "9eb21bbb"
translator: agent
reviewed_by: ""
---

Phương trình đạo hàm riêng đơn giản nhất là $u_x = 0$ cho một hàm $u(x, y)$ trên mặt phẳng. Với mỗi $y$ cố định, hàm $x \mapsto u(x, y)$ có đạo hàm $0$, nên nó là hằng. Hằng số này có thể phụ thuộc vào $y$, nên
$$ u(x, y) = g(y) $$
với một hàm $g$ bất kỳ. Nghiệm của phương trình vi phân thường $u' = 0$ có một hằng số tự do. Ở đây có một hàm tự do. Để chọn ra một nghiệm, bạn phải cho $u$ trên một đường cắt mọi đường nằm ngang, chẳng hạn trục $y$. Các giá trị trên trục $x$ không giúp được gì: chúng phải bằng nhau, và chúng chỉ cho $g(0)$. Lập luận cần một miền mà mỗi đường nằm ngang cắt nó theo một khoảng.

::: example ex:pcl-free-functions (Hai hàm tự do)
Cho $u$ thuộc lớp $C^2$ trên mặt phẳng với $u_{xx} = 0$. Với $y$ cố định, hàm $x \mapsto u(x, y)$ là hàm afin, nên $u(x, y) = x g(y) + h(y)$. Các giá trị $h(y) = u(0, y)$ và $g(y) = u_x(0, y)$ trên trục $y$ xác định $u$. Theo kinh nghiệm, nghiệm của một phương trình cấp $m$ theo hai biến chứa $m$ hàm tự do của một biến.
:::

Quy tắc này không phải là một định lý. Mục 1.5 chỉ ra rằng $u$ và $u_y$ trên một đường thẳng là dữ kiện tồi cho phương trình Laplace.

## Cấp và tính tuyến tính

Với một [[multi-index|đa chỉ số]] $\alpha = (\alpha_1, \dots, \alpha_n)$, ta viết $D^\alpha u = \partial_{x_1}^{\alpha_1} \cdots \partial_{x_n}^{\alpha_n} u$ và $|\alpha| = \alpha_1 + \dots + \alpha_n$. Ta viết $D^k u$ cho danh sách mọi đạo hàm $D^\alpha u$ với $|\alpha| = k$.

::: definition def:pcl-order-linear (Cấp; phương trình tuyến tính, nửa tuyến tính, tựa tuyến tính) {lean="none: thư viện này chỉ có toán tử tuyến tính, chưa có các phương trình nửa tuyến tính và tựa tuyến tính"}
Cho $U \subseteq \mathbb{R}^n$ là tập mở và $m \ge 1$. Một phương trình đạo hàm riêng trên $U$ là một phương trình
$$ F(x, u, Du, \dots, D^m u) = 0 , \qquad x \in U , $$
cho một hàm chưa biết $u$ trên $U$, với một hàm $F$ cho trước. **Cấp của phương trình đạo hàm riêng** là số $m$ lớn nhất sao cho một đạo hàm cấp $m$ của $u$ có mặt trong phương trình. Một nghiệm cổ điển là một hàm $u \in C^m(U)$ thỏa mãn phương trình tại mỗi điểm của $U$.

1. Phương trình là tuyến tính nếu nó có dạng $\sum_{|\alpha| \le m} a_\alpha(x) D^\alpha u = f(x)$. Nó là thuần nhất nếu thêm nữa $f = 0$.
2. Nó là nửa tuyến tính nếu nó có dạng $\sum_{|\alpha| = m} a_\alpha(x) D^\alpha u + H(x, u, \dots, D^{m-1} u) = 0$.
3. Nó là một **phương trình tựa tuyến tính** nếu nó tuyến tính theo các đạo hàm cấp $m$. Khi đó các đạo hàm này có hệ số $a_\alpha(x, u, \dots, D^{m-1} u)$, và các số hạng còn lại chỉ chứa đạo hàm cấp không quá $m - 1$.
4. Nó là phi tuyến hoàn toàn nếu nó không tựa tuyến tính.
:::

Một phương trình tuyến tính là nửa tuyến tính, và một phương trình nửa tuyến tính là tựa tuyến tính.

::: example ex:pcl-linearity (Bốn phương trình)
Phương trình $x u_{xx} + y^2 u_y = u$ là tuyến tính, thuần nhất và có cấp $2$. Phương trình $u_t = u_{xx} + u^2$ là nửa tuyến tính cấp $2$, vì bình phương không chứa đạo hàm cấp $2$ nào. Phương trình $u_t + u u_x = 0$ là tựa tuyến tính cấp $1$ và không nửa tuyến tính, vì hệ số của $u_x$ chứa $u$. Phương trình $u_x^2 + u_y^2 = 1$ là phi tuyến hoàn toàn cấp $1$.
:::

Ta viết một phương trình tuyến tính dưới dạng $Lu = f$. Nếu $Lu = f$ và $Lv = g$ thì $L(\alpha u + \beta v) = \alpha f + \beta g$ với mọi hằng số $\alpha$ và $\beta$. Vậy các nghiệm của $Lu = 0$ lập thành một không gian vectơ, và hai nghiệm của $Lu = f$ sai khác nhau một nghiệm của $Lu = 0$. Do đó một bài toán tuyến tính có nhiều nhất một nghiệm nếu dữ kiện bằng không chỉ cho nghiệm $0$.

::: check chk:pcl-opening
1. Tìm mọi $u \in C^1(\mathbb{R}^2)$ với $u_y = 2y$. Dữ kiện nào trên đường thẳng $y = x$ chọn ra một trong các hàm đó?
2. Cấp và lớp của $u_t + u_{xxx} + u u_x = 0$ là gì?
3. Các hàm $u$ và $v$ là nghiệm của $u_t + u u_x = 0$. Hàm $u + v$ có nhất thiết là nghiệm không?
:::
