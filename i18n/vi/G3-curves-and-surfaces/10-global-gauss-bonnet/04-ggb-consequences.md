---
title: Các hệ quả đầu tiên
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/04-ggb-consequences.md
source_hash: "91397d22"
translator: agent
reviewed_by: ""
---

Hai người tam giác phân cùng một mặt xuyến. Một người dùng một lưới với $40$ tam giác, và người kia dùng một cách cắt với $14$ tam giác và bảy đỉnh. Họ có nhất thiết nhận được cùng một $V - E + F$ không? Các bước biến đổi làm mịn của @sec:ggb-euler-characteristic không trả lời được câu hỏi này. Định lý Gauss-Bonnet trả lời nó trong một dòng: cả hai phép đếm đều bằng $\frac{1}{2\pi}\iint K\,dA$, và mặt xuyến không biết ta đã chọn phép tam giác phân nào.

## Đặc trưng Euler của một miền

::: theorem thm:ggb-chi-invariant (Đặc trưng Euler không phụ thuộc vào phép tam giác phân)
Cho $R$ là một miền chính quy của một mặt định hướng. Khi đó mọi phép tam giác phân của $R$ có cùng đặc trưng Euler. Nếu $\varphi$ là một vi phôi từ một tập mở chứa $R$ lên một tập mở của một mặt định hướng, thì $\varphi(R)$ là một miền chính quy có cùng đặc trưng Euler.
:::

::: proof
Theo @thm:ggb-gauss-bonnet-region, $2\pi\chi(\mathcal{T})$ bằng vế trái của @eq:ggb-gauss-bonnet-region, vốn phụ thuộc vào $R$ và vào định hướng của $S$, nhưng không phụ thuộc vào $\mathcal{T}$. Vậy $\chi(\mathcal{T})$ như nhau với mọi $\mathcal{T}$.

Với khẳng định thứ hai, cho $\mathcal{T}$ là một phép tam giác phân của $R$. Một tam giác $T$ của $\mathcal{T}$ là $\mathbf{x}(D)$ với một bản đồ dương $\mathbf{x}$ và một miền $D$ của mặt phẳng như trong @def:lgb-simple-region. Khi đó $\varphi \circ \mathbf{x}$ là một bản đồ của mặt ảnh, và nếu nó không dương, nó trở thành dương khi ta hoán đổi $u$ và $v$ và lấy đối xứng $D$ qua đường chéo. Ảnh của biên của $T$ là một đường cong đóng có các cạnh thuộc lớp $C^2$ với vận tốc khác không, vì $d\varphi$ là đơn ánh, nên sau khi đổi sang tham số độ dài cung nó là một đa giác cong. Nó không có điểm lùi, vì $d\varphi$ ánh xạ hai vectơ ngược hướng thành hai vectơ ngược hướng, và hai vectơ không ngược hướng thành hai vectơ không ngược hướng. Vậy $\varphi(T)$ là một tam giác. Ánh xạ $\varphi$ là đơn ánh, nên nó giữ các điều kiện của @def:ggb-triangulation, và $\varphi(\mathcal{T})$ là một phép tam giác phân của $\varphi(R)$ với cùng $V$, $E$ và $F$. Tương tự, $\varphi$ ánh xạ các đường cong biên của $R$ thành các đa giác cong, nên $\varphi(R)$ là một miền chính quy.
:::

Vậy ta có thể viết $\chi(R)$, đặc trưng Euler của miền chính quy $R$, và $\chi(S)$ cho một mặt compact. Mọi mặt đều có một phép tam giác phân (@thm:ggb-triangulations-exist), nên $\chi(S)$ luôn được xác định. Định lý Gauss-Bonnet toàn cục giờ được viết là
$$ \iint_S K\,dA = 2\pi\chi(S) . $$
Cùng số $\chi(S)$ đó được xác định, và không thay đổi, dưới các phép đồng phôi chỉ liên tục. Chứng minh của điều này cần đến đồng điều của Cuốn G5, và ta không trình bày nó ở đây.

Các giá trị đầu tiên như sau. Một miền đơn có $\chi = 1$, theo nhận xét sau @thm:ggb-gauss-bonnet-region. Một dải giữa hai vĩ tuyến có $\chi = 0$ (@ex:ggb-region-worked). Mặt cầu có $\chi(S^2) = 2$, theo tứ diện. Một mặt vi phôi với mặt cầu, chẳng hạn mọi ellipsoid, có $\chi = 2$ theo khẳng định thứ hai của định lý. Mặt xuyến tròn xoay có $\chi = 0$, theo lưới.

## Các mặt kiểu mặt cầu và kiểu mặt xuyến

::: proposition prop:ggb-torus-total (Độ cong toàn phần của một mặt xuyến)
Cho $S$ là một mặt định hướng compact. Nếu $S$ vi phôi với mặt cầu đơn vị, thì $\iint_S K\,dA = 4\pi$. Nếu $S$ vi phôi với mặt xuyến tròn xoay, thì $\iint_S K\,dA = 0$, và $S$ có những điểm tại đó $K > 0$ và những điểm tại đó $K < 0$.
:::

::: proof
Theo @thm:ggb-chi-invariant, $\chi(S) = 2$ trong trường hợp thứ nhất và $\chi(S) = 0$ trong trường hợp thứ hai, và @thm:ggb-gauss-bonnet cho các tổng $4\pi$ và $0$. Trong trường hợp thứ hai, $S$ có một điểm tại đó $K > 0$, theo @thm:gcv-compact-elliptic. Vì $K$ liên tục, $K > 0$ trên một lân cận của điểm này. Nếu $K \ge 0$ ở mọi nơi, tổng sẽ dương, chứ không bằng $0$. Vậy $K < 0$ tại một nơi nào đó.
:::

Uốn một mặt xuyến tròn xoay thành một chiếc bánh vòng gồ ghề, có chỗ lồi và chỗ lõm. Các chỗ lồi thêm độ cong dương và các chỗ lõm thêm độ cong âm, nhưng tổng vẫn bằng $0$. Bản thân mặt xuyến tròn xoay có $K > 0$ trên nửa ngoài và $K < 0$ trên nửa trong, với các tổng $4\pi$ và $-4\pi$.

Cùng lập luận đó chứng minh được nhiều hơn. Trên một mặt compact, $K$ không thể $\le 0$ ở mọi nơi (@thm:gcv-compact-elliptic), nên nếu $\chi(S) \le 0$ thì độ cong toàn phần $2\pi\chi(S) \le 0$ buộc phải có những điểm với $K < 0$. Và nếu $K > 0$ ở mọi nơi, thì $2\pi\chi(S) > 0$, nên $\chi(S) \ge 1$. Trong @sec:ggb-genus ta thấy rằng $\chi(S)$ là số chẵn và nhiều nhất bằng $2$, nên khi đó $\chi(S) = 2$.

## Các miền có biên trắc địa

Định lý cho một miền cho ta những sự kiện về các đường trắc địa đóng. Một đường trắc địa đóng là một đường cong đóng trơn $\boldsymbol{\gamma}$ với $\kappa_g = 0$, nên nó không đóng góp gì vào @eq:ggb-gauss-bonnet-region.

::: example ex:ggb-geodesic-regions (Các miền được bao bởi các đường trắc địa)
1. Một miền đơn được bao bởi một đường trắc địa đóng không có đỉnh có $\iint_R K\,dA = 2\pi$. Trên mặt cầu đơn vị, đây là nửa mặt cầu được bao bởi một đường tròn lớn.
2. Một dải được bao bởi hai đường trắc địa đóng không có đỉnh có $\chi = 0$, nên $\iint_R K\,dA = 0$. Trên mặt trụ $x^2 + y^2 = 1$, dải giữa hai đường tròn nằm ngang là một dải như vậy, với $K = 0$. Trên một mặt có $K < 0$ ở mọi nơi thì không có dải nào như vậy.
3. Một miền đơn được bao bởi một đa giác trắc địa có $k$ đỉnh có $\iint_R K\,dA = 2\pi - \sum \theta_l$. Với $k = 2$, đa giác là một đa giác hai đỉnh, và trên một mặt có $K \le 0$ điều này là không thể, vì $\theta_1 + \theta_2 < 2\pi$. Đây là @prop:lgb-no-digon của chương trước.
:::

::: pitfall pit:ggb-region-not-simple
Một miền chính quy có một đường cong biên không nhất thiết là một miền đơn, và khi đó mục 1 của @ex:ggb-geodesic-regions không còn đúng. Cho $D$ là một miền đơn nhỏ của mặt xuyến tròn xoay với biên trơn, và cho $R$ là phần còn lại của mặt xuyến cùng với biên của $D$. Khi đó $R$ có một đường cong biên, là biên của $D$ chạy theo hướng ngược lại. Cộng @eq:ggb-gauss-bonnet-region cho $R$ và cho $D$: các tích phân của $\kappa_g$ triệt tiêu nhau, và các tích phân của $K$ cộng lại bằng $0$. Vậy $2\pi\chi(R) + 2\pi = 0$, và $\chi(R) = -1$. Vế trái của @eq:ggb-gauss-bonnet-region cho $R$ là $-2\pi$, chứ không phải $2\pi$. Luôn dùng quy tắc tổng quát với $\chi(R)$.
:::

Trong @sec:ggb-genus, các sự kiện này, cùng với sự phân loại các mặt, cho thấy hai đường trắc địa đóng trên một mặt compact có $K > 0$ luôn cắt nhau.

::: example ex:ggb-annulus-disc (Một hình tròn và một hình vành khăn trong mặt phẳng)
Mặt phẳng có $K = 0$. Một hình tròn $x^2 + y^2 \le r^2$ có biên với $\kappa_g = 1/r$ và độ dài $2\pi r$, nên vế trái của @eq:ggb-gauss-bonnet-region là $2\pi$ và $\chi = 1$. Hình vành khăn $r_1^2 \le x^2 + y^2 \le r_2^2$ có đường tròn ngoài chạy ngược chiều kim đồng hồ với $\kappa_g = 1/r_2$, và đường tròn trong chạy theo chiều kim đồng hồ với $\kappa_g = -1/r_1$. Vế trái là $2\pi - 2\pi = 0$, nên $\chi = 0$. Một hình tròn có $k$ lỗ có $\chi = 1 - k$, theo cùng phép đếm.
:::

::: check chk:ggb-consequences
1. Một mặt compact $S$ có $\iint_S K\,dA = 4\pi$. $\chi(S)$ bằng bao nhiêu?
2. Một miền chính quy của mặt cầu đơn vị có $\chi = 0$ và hai đường cong biên không có đỉnh, và $\int \kappa_g\,ds = -\pi$ dọc theo hai đường cong cộng lại. Tìm diện tích của nó.
3. Vì sao lập luận cho $\chi(S) \le 0$ không cho thấy $K < 0$ tại một nơi nào đó khi $\chi(S) = 2$?
:::
