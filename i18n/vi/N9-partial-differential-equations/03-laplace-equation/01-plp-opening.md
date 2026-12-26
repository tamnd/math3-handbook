---
title: "Trạng thái dừng"
source: content/N9-partial-differential-equations/03-laplace-equation/01-plp-opening.md
source_hash: "6dbde0fd"
translator: agent
reviewed_by: ""
---

## Từ nhiệt đến phương trình Laplace

Nhiệt độ $u$ của một vật thỏa mãn phương trình truyền nhiệt $u_t = k \Delta u$. Khi nhiệt độ không còn phụ thuộc vào thời gian thì $u_t = 0$, do đó
$$ \Delta u = \sum_{j=1}^n \frac{\partial^2 u}{\partial x_j^2} = 0 . $$ {#eq:plp-laplace}
Một hàm thực $u$ lớp $C^2$ trên $U$ với $\Delta u = 0$ là một [[harmonic-function|hàm điều hòa]] trên $U$. Khi có một nguồn nhiệt bên trong vật, phương trình dừng là $-\Delta u = f$. Cùng phương trình đó đúng cho điện thế của các điện tích và cho độ cao của một màng có độ dốc nhỏ.

Một nhiệt độ dừng có thể có một điểm nóng không, tức là một điểm bên trong nóng hơn mọi điểm gần nó? Khi đó nhiệt sẽ chảy ra khỏi điểm này, và điểm này sẽ nguội đi. Vậy trạng thái sẽ không dừng. Chương này biến lập luận đó thành các chứng minh.

Tại một điểm cực đại bên trong $U$, mỗi đạo hàm cấp hai $u_{x_j x_j}$ đều không vượt quá $0$. Nếu $\Delta u > 0$ thì không có cực đại địa phương nào (@prop:hder-no-interior-max). Với $\Delta u = 0$, lập luận này hỏng chỉ một chút: mọi đạo hàm cấp hai có thể bằng $0$ tại điểm đó. Tính chất giá trị trung bình của @sec:plp-mean-values lấp khoảng trống này.

## Các đa thức điều hòa

Mọi hàm afin đều điều hòa. Trong mặt phẳng, phần thực và phần ảo của $(x + iy)^k$ là các hàm điều hòa. Trong $\mathbb{R}^3$ có nhiều đa thức điều hòa hơn.

::: example ex:plp-degree-two (Các đa thức điều hòa bậc $2$ trong không gian)
Cho $p = a x^2 + b y^2 + c z^2 + d xy + e yz + f zx$. Khi đó $\Delta p = 2(a + b + c)$. Vậy $p$ điều hòa khi và chỉ khi $a + b + c = 0$. Không gian các đa thức này có số chiều $6 - 1 = 5$, và một cơ sở của nó là
$$ x^2 - y^2 , \quad 2z^2 - x^2 - y^2 , \quad xy , \quad yz , \quad zx . $$
Chẳng hạn, đa thức $x^2 + y^2 + z^2$ không điều hòa: toán tử Laplace của nó bằng $6$.
:::

Một đa thức $p$ là thuần nhất bậc $k$ nếu $p(tx) = t^k p(x)$. Các giá trị của một đa thức như vậy trên mặt cầu đơn vị xác định nó. @fig:plp-polynomials cho thấy ba đa thức điều hòa triệt tiêu ở đâu trên mặt cầu. Trên mỗi mặt cầu chúng nhận cả hai dấu, và trung bình trên mặt cầu bằng $0$. Đây là trường hợp đầu tiên của tính chất giá trị trung bình.

::: figure fig:plp-polynomials {fig=n9-plp-polynomials width=0.95}
Tập không điểm trên mặt cầu đơn vị của ba đa thức điều hòa. (a) Đa thức $x^2 - y^2$: hai đường tròn lớn đi qua hai cực. (b) Đa thức $2z^2 - x^2 - y^2$: hai đường vĩ tuyến. (c) Đa thức $xyz$: ba đường tròn lớn. Các đường ở mặt sau của mặt cầu được vẽ nét đứt.
:::

## Các hàm điều hòa xuyên tâm

Những hàm điều hòa nào chỉ phụ thuộc vào khoảng cách đến gốc tọa độ? Cho $u(x) = \varphi(r)$ với $r = |x|$ và $\varphi$ lớp $C^2$. Từ $r^2 = \sum x_j^2$ ta được $\partial r/\partial x_j = x_j/r$, và hai lần áp dụng quy tắc dây chuyền cho
$$ \Delta u = \varphi''(r) + \frac{n - 1}{r} \, \varphi'(r) , \qquad r > 0 . $$ {#eq:plp-radial-laplacian}

::: proposition prop:plp-radial (Các hàm điều hòa xuyên tâm) {lean="none: Mathlib has no Laplacian of a radial function in R^n in terms of r"}
Cho $0 \le a < b \le \infty$ và cho $\varphi$ lớp $C^2$ trên $(a, b)$. Hàm $u(x) = \varphi(|x|)$ điều hòa trên vỏ cầu $a < |x| < b$ khi và chỉ khi có các hằng số $A$ và $B$ sao cho
$$ \varphi(r) = A \log r + B \ \ (n = 2) , \qquad \varphi(r) = A r^{2 - n} + B \ \ (n \ge 3) . $$ {#eq:plp-radial}
:::

Theo @eq:plp-radial-laplacian, khẳng định này là một khẳng định về một phương trình vi phân thường cấp $1$ cho $\varphi'$. @exr:plp-radial yêu cầu chứng minh nó. Trong $\mathbb{R}^3$, hàm $1/|x|$ là thế của một điện tích điểm. Một hàm xuyên tâm điều hòa cả ở gần gốc tọa độ thì có $A = 0$, vì nó bị chặn ở đó. Vậy nó là hằng.

## Các phép dời hình

Toán tử Laplace không phân biệt cách chọn các trục trực giao. Đây là lý do mặt cầu là những tập tự nhiên để lấy trung bình.

::: proposition prop:plp-rotation (Bất biến qua các phép dời hình và phép co giãn) {lean="none: thư viện này chỉ có kết quả cho hàm trên cả không gian, chưa có cho hàm trên một tập mở"}
Cho $R$ là một ma trận trực giao cấp $n \times n$, $b \in \mathbb{R}^n$, $\lambda > 0$, và cho $u$ lớp $C^2$ trên $U$. Đặt $v(x) = u(\lambda R x + b)$ trên tập mở gồm các điểm $x$ với $\lambda R x + b \in U$. Khi đó
$$ \Delta v(x) = \lambda^2 (\Delta u)(\lambda R x + b) . $$ {#eq:plp-rotation}
Đặc biệt, nếu $u$ điều hòa thì $v$ điều hòa.
:::

::: proof
Cho $H$ là ma trận các đạo hàm cấp hai của $u$ tại điểm $\lambda R x + b$. Theo quy tắc dây chuyền (@thm:chain-rule-rn), dùng hai lần, ma trận các đạo hàm cấp hai của $v$ tại $x$ là $\lambda^2 R^{\mathsf T} H R$. Vết của nó là $\Delta v(x)$. Vết của $R^{\mathsf T} H R$ bằng vết của $H R R^{\mathsf T} = H$, tức là bằng $(\Delta u)(\lambda R x + b)$.
:::

Vậy ta có thể dời một điểm về gốc tọa độ và quay một hướng thành trục thứ nhất. Không phải mọi phép đổi biến tuyến tính đều được phép. Với $u = x^2 - y^2$, hàm $u(2x, y) = 4x^2 - y^2$ có toán tử Laplace bằng $6$.

::: check chk:plp-opening
1. Với $c$ nào thì $x^2 + cxy - y^2 + z$ điều hòa trên $\mathbb{R}^3$?
2. Tìm hàm của $|x|$ điều hòa khi $1 < |x| < 2$ trong $\mathbb{R}^3$, bằng $1$ khi $|x| = 1$ và bằng $0$ khi $|x| = 2$. Giá trị của nó khi $|x| = \frac32$ là bao nhiêu?
3. Cho $u$ điều hòa trên $\mathbb{R}^n$. Hàm $x \mapsto u(-x)$ có điều hòa không? Còn hàm $x \mapsto u(x)^2$ thì sao?
:::
