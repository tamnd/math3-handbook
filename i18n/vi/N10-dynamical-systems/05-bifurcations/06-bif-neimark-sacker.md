---
title: Rẽ nhánh Neimark-Sacker
source: content/N10-dynamical-systems/05-bifurcations/06-bif-neimark-sacker.md
source_hash: "331692fc"
translator: agent
reviewed_by: ""
---

Cách thứ ba để một điểm bất động của một ánh xạ phẳng mất tính hyperbolic là một cặp nhân tử phức $\lambda, \bar\lambda$ đi qua đường tròn đơn vị. Đây là tương tự cho các ánh xạ của rẽ nhánh Hopf, với một khác biệt. Cái được sinh ra là một đường cong đóng bất biến, và ánh xạ trên đường cong đó là một phép đồng phôi đường tròn, có các quỹ đạo có thể tuần hoàn hoặc trù mật. Vậy động lực sau rẽ nhánh được quyết định bởi số quay của Chương 6.

::: definition def:bif-neimark-sacker (Rẽ nhánh Neimark-Sacker)
Cho $f(x, \mu)$ là một họ ánh xạ của $\mathbb{R}^2$ có một điểm bất động $p(\mu)$ với các nhân tử $\rho(\mu) e^{\pm i\theta(\mu)}$, trong đó $0 < \theta(\mu) < \pi$. Họ có một **rẽ nhánh Neimark-Sacker** tại $\mu_0$ nếu $\rho(\mu_0) = 1$ và điều sau đây đúng. Ở một phía của $\mu_0$, một đường cong đóng bất biến quanh $p(\mu)$ tồn tại và co về $p(\mu_0)$ khi $\mu \to \mu_0$, và ở phía kia không có đường cong nào như vậy gần $p(\mu_0)$.
:::

## Dạng chuẩn

Dùng tọa độ phức $z$ trong đó phần tuyến tính là $z \mapsto \lambda z$. Như trong @sec:bif-normal-forms, biến thứ hai là $\bar z$, với nhân tử $\bar\lambda$. Cho $\lambda_0 = e^{i\theta_0}$ là nhân tử tại $\mu_0$. Một đơn thức $z^p \bar z^q$ trong phương trình của $z$ là cộng hưởng khi $\lambda_0 = \lambda_0^p \bar\lambda_0^q = \lambda_0^{p - q}$, tức là $\lambda_0^{p - q - 1} = 1$. Với $p = q + 1$, điều này luôn đúng, nên $z|z|^2$ là cộng hưởng, như với rẽ nhánh Hopf. Với các đơn thức khác bậc $2$ và $3$, $p - q - 1$ là một trong các số $\pm 1$, $\pm 2$, $-3$ và $-4$. Vậy nếu
$$ \lambda_0^k \ne 1 \qquad \text{với } k = 1, 2, 3, 4 , $$ {#eq:bif-strong-resonance}
thì tất cả chúng đều có thể loại bỏ, và ánh xạ có dạng
$$ z \mapsto \lambda(\mu) z + c_1(\mu) \, z|z|^2 + O(|z|^4) . $$ {#eq:bif-ns-normal}
Các nhân tử bị loại trừ $1$, $-1$, $e^{\pm 2\pi i/3}$ và $\pm i$ là **các cộng hưởng mạnh**. Trong tọa độ cực $z = re^{i\varphi}$, dạng chuẩn cho
$$ r \mapsto \rho(\mu) r + d(\mu) r^3 + O(r^4) , \qquad \varphi \mapsto \varphi + \theta(\mu) + O(r^2) , $$ {#eq:bif-ns-polar}
với $d(\mu) = \operatorname{Re}(\bar\lambda c_1)/\rho(\mu)$, bằng $\operatorname{Re}(\bar\lambda_0 c_1)$ tại $\mu = 0$. Điều này suy ra từ $|\lambda z + c_1 z|z|^2| = |\lambda| r \, \big| 1 + (c_1/\lambda) r^2 \big|$.

::: theorem thm:bif-neimark-sacker (Rẽ nhánh Neimark-Sacker)
Cho $f(x, \mu)$ là một họ $C^\infty$ các ánh xạ của $\mathbb{R}^2$ với $f(0, \mu) = 0$, có các nhân tử tại $0$ là $\rho(\mu) e^{\pm i\theta(\mu)}$ với $\rho(0) = 1$ và $\rho'(0) \ne 0$. Giả sử $\lambda_0 = e^{i\theta(0)}$ thỏa @eq:bif-strong-resonance và $d(0) \ne 0$ trong @eq:bif-ns-polar. Khi đó với $\mu$ nhỏ có $\rho'(0)\mu/d(0) < 0$, ánh xạ $f_\mu$ có duy nhất một đường cong đóng bất biến gần $0$. Nó bao quanh $0$, nằm cách nó một khoảng cỡ $\sqrt{|\mu|}$, và hút các quỹ đạo lân cận nếu $d(0) < 0$ và đẩy chúng nếu $d(0) > 0$. Với $\mu \ne 0$ nhỏ có dấu ngược lại, không có đường cong đóng bất biến nào gần $0$.
:::

Chứng minh có trong [@kuznetsov2004, Sections 4.6 and 4.7]; Neimark công bố kết quả [@neimark1959], và Sacker chứng minh nó trong một bài báo rút ra từ luận án của ông [@sacker1965]. Ý tưởng có thể thấy trong @eq:bif-ns-polar. Không có các số hạng $O(r^4)$, bán kính không phụ thuộc vào góc, và $r \mapsto \rho r + d r^3$ có điểm bất động $r^2 = (1 - \rho)/d$, dương khi $\rho - 1$ và $d$ trái dấu. Đường tròn có bán kính này là bất biến, và ánh xạ quay nó một góc $\theta(\mu) + O(r^2)$. Các số hạng $O(r^4)$ ghép $r$ với $\varphi$. Công việc của chứng minh là chỉ ra rằng một đường cong đóng tồn tại tiếp, như một điểm bất động của một ánh xạ co trên một không gian các đường cong $r = R(\varphi)$, theo tinh thần của biến đổi đồ thị trong @sec:stm-graph-transform. Khác với rẽ nhánh Hopf, không có chứng minh ngắn bằng một ánh xạ Poincaré: sự trở lại một tia cần số bước khác nhau với các điểm khác nhau.

## Chuyển động trên đường cong

Ánh xạ đưa đường cong bất biến vào chính nó và giữ hướng của nó, nên nó là một phép đồng phôi đường tròn theo nghĩa của Chương 6, với một số quay $\varrho_\mu$ (@def:rotn-rotation-number). Gần rẽ nhánh, $\varrho_\mu$ gần $\theta(0)/2\pi$ hoặc gần $1 - \theta(0)/2\pi$, tùy theo chiều mà ánh xạ quay. Nếu $\varrho_\mu$ vô tỉ, $f_\mu$ không có điểm tuần hoàn nào trên đường cong (@thm:rotn-rational), và mọi quỹ đạo trên đó trải khắp toàn bộ đường cong khi thu hẹp đủ trơn để áp dụng định lý Denjoy (@thm:rotn-denjoy). Nếu $\varrho_\mu = p/q$, đường cong mang các chu trình chu kỳ $q$, thường là một chu trình hút và một chu trình kiểu yên ngựa, và các quỹ đạo khác trên đường cong dần tới các chu trình hút. Khi $\mu$ rời xa rẽ nhánh, số quay thay đổi, và nó khóa tại mỗi giá trị hữu tỉ trên một khoảng của $\mu$. Trong một họ hai tham số, các khoảng này lấp đầy các miền giống như các lưỡi Arnold của @def:rotn-tongue. Chúng mọc ra từ đường cong trên đó môđun $\rho$ của các nhân tử bằng $1$, tại các điểm mà $\theta/2\pi = p/q$. Các cộng hưởng mạnh @eq:bif-strong-resonance là các lưỡi với $q \le 4$. Chúng rộng tới mức gần đường cong bức tranh của định lý không còn đúng ở đó.

::: example ex:bif-delayed-logistic (Ánh xạ logistic có trễ)
Một mô hình quần thể có trễ, được phân tích trong [@kuznetsov2004, Section 4.7], là
$$ (x, y) \mapsto \big( y, \, \mu y (1 - x) \big) , $$
tức là ánh xạ logistic trong đó số hạng chen chúc được lấy từ thế hệ trước. Với $\mu > 1$, nó có điểm bất động $(p, p)$ với $p = 1 - 1/\mu$, và ma trận Jacobi tại đó là
$$ \begin{pmatrix} 0 & 1 \\ -\mu p & \mu(1 - p) \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 - \mu & 1 \end{pmatrix} . $$
Đa thức đặc trưng của nó là $\lambda^2 - \lambda + (\mu - 1)$. Với $\mu > \frac54$, các nhân tử là phức, với $|\lambda|^2 = \det = \mu - 1$. Vậy chúng đi qua đường tròn đơn vị tại $\mu = 2$, với $\rho(\mu) = \sqrt{\mu - 1}$, $\rho'(2) = \frac12$, và $\lambda^2 - \lambda + 1 = 0$ cho $\lambda_0 = e^{\pm i\pi/3}$. Vì $\lambda_0^6 = 1$ nhưng $\lambda_0^k \ne 1$ với $k \le 4$, điều kiện @eq:bif-strong-resonance đúng. Tính bằng số, với $\mu$ hơi lớn hơn $2$, các quỹ đạo gần $(p, p)$ tiến tới một đường cong bất biến, nên $d(0) < 0$ và rẽ nhánh là trên tới hạn (@fig:bif-neimark-sacker). Các quỹ đạo quay quanh $(p, p)$ theo chiều kim đồng hồ. Phần của một vòng đi được sau mỗi bước, đo theo chiều kim đồng hồ, gần $\theta_0/2\pi = \frac16$ tại $\mu = 2$, bằng $0.1648$ tại $\mu = 2.02$, $0.1618$ tại $\mu = 2.05$ và $0.1561$ tại $\mu = 2.1$. Theo quy ước ngược chiều kim đồng hồ của @def:rotn-rotation-number, số quay bằng $1$ trừ phần này. Trên $2.18 \le \mu \le 2.2$, phần này khóa tại $\frac17$, và ở đó các quỹ đạo dần tới một chu trình hút chu kỳ $7$ trên đường cong.
:::

::: figure fig:bif-neimark-sacker {fig=n10-bif-neimark-sacker panels=3 width=1.0}
Ánh xạ logistic có trễ $(x, y) \mapsto (y, \mu y(1 - x))$. (a) Với $\mu = 1.95$, quỹ đạo của một điểm gần điểm bất động $(p, p)$ (dấu chữ thập) quay quanh nó và tiến tới nó. (b) Với $\mu = 2.1$, các quỹ đạo của một điểm gần $(p, p)$ và của một điểm ở xa hơn (màu xám) tiến tới đường cong bất biến (màu nhấn) từ bên trong và bên ngoài. (c) Số quay của chuyển động trên đường cong, tính bằng số vòng mỗi bước theo chiều kim đồng hồ, theo $\mu$: nó giảm từ $\frac16$ và giữ ở $\frac17$ trên một khoảng của $\mu$ quanh $2.19$.
:::

::: check chk:bif-neimark-sacker
1. Với ánh xạ tuyến tính $z \mapsto (1 + \mu) e^{2\pi i/5} z$, điều gì xảy ra khi $\mu$ đi qua $0$? Có đường cong đóng bất biến nào không?
2. Một họ có các nhân tử đi qua đường tròn đơn vị tại $\pm i$. Điều kiện nào của @thm:bif-neimark-sacker thất bại?
3. Với ánh xạ logistic có trễ, tại $\mu$ nào thì các nhân tử tại $(p, p)$ trở thành phức, và môđun của chúng tại $\mu = 2.1$ bằng bao nhiêu?
:::
