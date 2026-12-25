---
title: Gauss-Bonnet qua Stokes
source: content/G4-manifolds/09-integration-stokes/08-stk-link-g3.md
source_hash: "d1688a3d"
translator: agent
reviewed_by: ""
---

G3 đã chứng minh định lý Gauss-Bonnet địa phương bằng định lý Green trong miền của một bản đồ, và định lý toàn cục bằng cách cắt một mặt thành các tam giác. Mục này đọc bước dùng định lý Green như định lý Stokes cho một $1$-dạng trên mặt, và chỉ ra định lý toàn cục nói gì về các dạng.

## Dạng liên thông {#sec:stk-link-g3-connection link=G3}

Cho $S$ là một mặt đã định hướng trong $\mathbb{R}^3$ với pháp tuyến đơn vị $\mathbf{N}$, và cho $\mathbf{e}_1, \mathbf{e}_2$ là một khung trực chuẩn dương trên một tập mở $U \subseteq S$, với $\mathbf{e}_2 = \mathbf{N} \times \mathbf{e}_1$. Khung này cho một $1$-dạng $\theta$ trên $U$: với một vectơ tiếp xúc $v$, $\theta(v) = d\mathbf{e}_1(v) \cdot \mathbf{e}_2$, tức tốc độ mà $\mathbf{e}_1$ quay về phía $\mathbf{e}_2$ khi ta di chuyển dọc theo $v$. Với khung $\mathbf{e}_1 = \mathbf{x}_u / \sqrt{E}$ của một bản đồ dương $\mathbf{x}$ (@eq:lgb-frame), kéo lùi $\mathbf{x}^*\theta$ là $a \, du + b \, dv$ với các hàm của @eq:lgb-connection. @lem:lgb-frame nói rằng $b_u - a_v = -K\sqrt{EG - F^2}$. Vì $\sqrt{EG - F^2} \, du \wedge dv$ là dạng diện tích $dA$ trong bản đồ (@lem:stk-dictionary), điều này nghĩa là
$$ d\theta = -K \, dA . $$ {#eq:stk-connection-curvature}
Điều tương tự đúng với mỗi khung trực chuẩn dương. Gần một điểm, một khung thứ hai là $\mathbf{e}_1' = \cos\psi \, \mathbf{e}_1 + \sin\psi \, \mathbf{e}_2$ với một góc trơn $\psi$, và một phép tính ngắn với $d\mathbf{e}_1 \cdot \mathbf{e}_1 = 0$ cho $\theta' = \theta + d\psi$. Vậy $d\theta' = d\theta$.

Trong chứng minh của @thm:lgb-gauss-bonnet, định lý Green đã biến $\oint a \, du + b \, dv$ thành $-\iint_R K \, dA$. Trong ngôn ngữ của chương này, đó là @thm:stk-stokes cho $\theta$ trên miền $R$, cùng với @eq:stk-connection-curvature:
$$ \int_{\partial R} \theta = \int_R d\theta = -\int_R K \, dA . $$
Biên của một miền đơn có góc, nên đây là phiên bản cho đa tạp có góc của @sec:stk-stokes. Với bán cầu trên, @prop:lgb-hemisphere đã tìm được $\oint a \, du + b \, dv = -2\pi$ và $\iint_R K \, dA = 2\pi$, đúng như công thức đòi hỏi. @fig:stk-gauss-bonnet chỉ ra cùng bước đó cho một tam giác.

::: figure fig:stk-gauss-bonnet {fig=g4-stk-gauss-bonnet width=1.0}
Bước Stokes của định lý Gauss-Bonnet địa phương. (a) Tam giác trắc địa của góc phần tám thứ nhất của $S^2$, với ba góc vuông và diện tích $\pi/2$, cùng khung $\mathbf{e}_1$ của bản đồ vẽ dọc các cạnh của nó. (b) Dọc biên, chạy một vòng, độ thay đổi $\varphi$ của góc giữa tiếp tuyến và $\mathbf{e}_1$ trên các cạnh và tích phân của $\theta$, như các hàm của độ dài cung. Tổng của chúng là $\int \kappa_g \, ds = 0$. Góc thay đổi một lượng $\pi/2$, và tích phân của $\theta$ kết thúc tại $-\pi/2$, tức là $-\int_R K \, dA$.
:::

## Dạng độ cong {#sec:stk-link-g3-global link=G3}

Dạng $\theta$ phụ thuộc vào khung, nhưng $d\theta = -K \, dA$ thì không, nên $K \, dA$ là một $2$-dạng trên toàn bộ $S$. Nó là đóng, như mọi $2$-dạng trên một mặt. Trên một mặt compact đã định hướng, @thm:ggb-gauss-bonnet cho
$$ \int_S K \, dA = 2\pi \chi(S) . $$
Nếu $S$ có một trường vectơ $X$ không có không điểm, thì khung $\mathbf{e}_1 = X / |X|$ xác định trên toàn bộ $S$, và $\theta$ cũng vậy. Khi đó $K \, dA = -d\theta$ là khớp, và @prop:stk-exact-zero cho $\chi(S) = 0$. Với mặt cầu, $\chi(S^2) = 2$, nên mọi trường vectơ trên $S^2$ đều có một không điểm, và $K \, dA$ là dạng diện tích, dạng này không khớp. Với xuyến, $\chi = 0$, và trường $\partial_u$ của bản đồ góc không có không điểm.

Hai phép nhúng của $S$ vào $\mathbb{R}^3$, hoặc hai mêtric trên $S$, cho hai dạng $K \, dA$ có cùng tích phân $2\pi\chi(S)$. Chương 10 chứng tỏ rằng trên một mặt compact liên thông đã định hướng, hai $2$-dạng đóng có cùng tích phân sai khác nhau một dạng khớp. Vậy lớp của $K \, dA$ modulo các dạng khớp chỉ phụ thuộc vào tôpô của $S$, một trường hợp đầu tiên của đối đồng điều de Rham của Chương 10. G8 chứng minh định lý toàn cục cho mỗi mêtric trên một mặt compact, không cần phép nhúng vào $\mathbb{R}^3$. Định lý của Gauss, Bonnet và Chern, trong G11, mở rộng nó cho các số chiều chẵn.
