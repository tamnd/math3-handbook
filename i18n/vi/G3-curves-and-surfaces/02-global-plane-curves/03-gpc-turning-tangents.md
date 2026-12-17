---
title: Định lý quay tiếp tuyến
source: content/G3-curves-and-surfaces/02-global-plane-curves/03-gpc-turning-tangents.md
source_hash: "297ccc3e"
translator: agent
reviewed_by: ""
---

Đường hình số tám tự cắt và có chỉ số $0$, còn đường limaçon tự cắt và có chỉ số $2$. Một đường cong không tự cắt thì quay đúng một vòng. Đó là **định lý quay tiếp tuyến**, được Hopf chứng minh năm 1935 bằng một lập luận ngắn về các cát tuyến. Nó là trường hợp phẳng của định lý Gauss-Bonnet trong Chương 10, và Chương 9 dùng dạng của nó cho các đường cong có góc.

Một đường cong đóng $\boldsymbol{\beta}$ có độ dài $L$, thác triển với chu kỳ $L$, là một [[simple-closed-curve|đường cong đóng đơn]], như trong cuốn N2, nếu $\boldsymbol{\beta}(s_1) = \boldsymbol{\beta}(s_2)$ chỉ khi $s_1 - s_2$ là một bội của $L$. Theo định lý đường cong Jordan (@thm:jordan-curve), vết của nó bao một miền, gọi là phần trong của nó.

::: theorem thm:gpc-hopf (Định lý quay tiếp tuyến)
Một đường cong phẳng đóng đơn chính quy thuộc lớp $C^1$ có chỉ số quay $1$ hoặc $-1$.
:::

Chứng minh xét đồng thời mọi cát tuyến của đường cong. Cho $\boldsymbol{\beta}$ có tốc độ đơn vị và chu kỳ $L$, và cho
$$ \Delta = \{ (s_1, s_2) : 0 \le s_1 \le s_2 \le L \} $$
là một tam giác đóng. Trên đó, định nghĩa [ánh xạ cát tuyến]{.idx} $\boldsymbol{\psi} : \Delta \to S^1$ bởi
$$ \boldsymbol{\psi}(s_1, s_2) = \begin{cases} \mathbf{T}(s_1) & \text{nếu } s_1 = s_2 , \\ -\mathbf{T}(0) & \text{nếu } (s_1, s_2) = (0, L) , \\ \dfrac{\boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1)}{\lVert \boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1) \rVert} & \text{trong các trường hợp khác.} \end{cases} $$ {#eq:gpc-secant}
Trong trường hợp thứ ba $0 < s_2 - s_1 < L$, nên mẫu số khác $0$ vì đường cong là đơn.

::: lemma lem:gpc-secant (Ánh xạ cát tuyến liên tục)
Với một đường cong phẳng đóng đơn chính quy thuộc lớp $C^1$, ánh xạ $\boldsymbol{\psi}$ liên tục trên $\Delta$.
:::

::: proof
Với mọi $s_1, s_2 \in \mathbb{R}$, đặt
$$ \mathbf{m}(s_1, s_2) = \int_0^1 \mathbf{T}\big(s_1 + u(s_2 - s_1)\big)\,du . $$
Hàm dưới dấu tích phân liên tục theo $(s_1, s_2, u)$, nên $\mathbf{m}$ liên tục. Theo định lý cơ bản của giải tích, $\boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1) = (s_2 - s_1)\,\mathbf{m}(s_1, s_2)$, và $\mathbf{m}(s, s) = \mathbf{T}(s)$.

Trên $\Delta$ bỏ đi góc $(0, L)$, vectơ $\mathbf{m}$ khác $\mathbf{0}$: ngoài đường chéo là vì đường cong đơn, còn trên đường chéo là vì $\mathbf{T}$ là một vectơ đơn vị. Ở đó $\boldsymbol{\psi} = \mathbf{m}/\lVert \mathbf{m} \rVert$, là một hàm liên tục. Gần góc ta dùng chu kỳ. Với $(s_1, s_2) \in \Delta$ gần $(0, L)$ nhưng khác nó, $0 < s_1 + L - s_2$ nhỏ, và
$$ \boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1) = -\big( \boldsymbol{\beta}(s_1 + L) - \boldsymbol{\beta}(s_2) \big) = -(s_1 + L - s_2)\,\mathbf{m}(s_2, s_1 + L) . $$
Vậy ở đó $\boldsymbol{\psi} = -\mathbf{m}(s_2, s_1 + L)/\lVert \mathbf{m}(s_2, s_1 + L) \rVert$. Khi $(s_1, s_2) \to (0, L)$, biểu thức này dần tới $-\mathbf{m}(L, L)/1 = -\mathbf{T}(L) = -\mathbf{T}(0)$, giá trị tại góc.
:::

::: proof (Chứng minh @thm:gpc-hopf)
Tọa độ thứ hai $y$ của $\boldsymbol{\beta}$ đạt giá trị nhỏ nhất tại một tham số nào đó (@thm:extreme-value). Theo phần 3 của @thm:gpc-rotation-integer, ta có thể cho đường cong xuất phát tại đó, nên $y(s) \ge y(0)$ với mọi $s$. Khi đó $y'(0) = 0$ và $\mathbf{T}(0) = \pm\mathbf{e}_1$. Nếu $\mathbf{T}(0) = -\mathbf{e}_1$, lấy đối xứng đường cong qua trục $y$. Điều này đổi dấu chỉ số (@exr:gpc-reflection-sign), giữ đường cong là đơn và giữ nguyên điểm thấp nhất. Vậy ta có thể giả sử $\mathbf{T}(0) = \mathbf{e}_1$.

Theo @lem:gpc-secant và @thm:gpc-lifting, $\boldsymbol{\psi}$ có một hàm góc $\Psi$ trên $\Delta$ với $\Psi(0, 0) = 0$. Trên đường chéo, $s \mapsto \Psi(s, s)$ là một hàm góc của $\mathbf{T}$, nên
$$ 2\pi n_{\boldsymbol{\beta}} = \Psi(L, L) - \Psi(0, 0) = \big( \Psi(0, L) - \Psi(0, 0) \big) + \big( \Psi(L, L) - \Psi(0, L) \big) . $$
Ta đi theo hai cạnh còn lại của tam giác, như trong @fig:gpc-secant.

Trên cạnh $s_1 = 0$, vectơ $\boldsymbol{\psi}(0, s_2)$ chỉ từ điểm thấp nhất $\boldsymbol{\beta}(0)$ đến $\boldsymbol{\beta}(s_2)$, nên tọa độ thứ hai của nó ít nhất bằng $0$. Do đó $\sin\Psi(0, s_2) \ge 0$ với mọi $s_2$. Hàm liên tục $s_2 \mapsto \Psi(0, s_2)$ bắt đầu tại $0$ và không thể đi qua một giá trị có sin âm. Vậy nó luôn nằm trong $[0, \pi]$, theo định lý giá trị trung gian. Nó kết thúc tại một góc của $\boldsymbol{\psi}(0, L) = -\mathbf{e}_1$, tức là $\pi$. Vậy $\Psi(0, L) = \pi$.

Trên cạnh $s_2 = L$, vectơ $\boldsymbol{\psi}(s_1, L)$ chỉ từ $\boldsymbol{\beta}(s_1)$ đến $\boldsymbol{\beta}(L) = \boldsymbol{\beta}(0)$, điểm thấp nhất, nên tọa độ thứ hai của nó không quá $0$. Do đó $s_1 \mapsto \Psi(s_1, L)$ bắt đầu tại $\pi$, luôn nằm trong $[\pi, 2\pi]$, và kết thúc tại một góc của $\boldsymbol{\psi}(L, L) = \mathbf{e}_1$, tức là $2\pi$.

Gộp lại, $2\pi n_{\boldsymbol{\beta}} = \pi + \pi$, nên $n_{\boldsymbol{\beta}} = 1$. Trước phép đối xứng, chỉ số bằng $1$ hoặc $-1$.
:::

::: figure fig:gpc-secant {fig=g3-gpc-secant width=1.0}
Chứng minh của Hopf. Bên trái: một đường cong đóng đơn xuất phát tại điểm thấp nhất $\boldsymbol{\beta}(0)$ của nó, với các cát tuyến từ $\boldsymbol{\beta}(0)$, tất cả đều chỉ vào nửa mặt phẳng trên. Bên phải: tam giác $\Delta$. Trên đường chéo $\boldsymbol{\psi}$ là vectơ tiếp tuyến, trên cạnh trái góc của nó tăng từ $0$ đến $\pi$, và trên cạnh trên từ $\pi$ đến $2\pi$.
:::

Dấu của chỉ số cho biết chiều. Một đường cong đóng đơn có chỉ số $1$ khi nó chạy ngược chiều kim đồng hồ, với phần trong ở bên trái, như biên định hướng dương trong cuốn N2 (@thm:green-general). Ta không chứng minh điều này. Chứng minh chỉ dùng tính đơn và lớp $C^1$. Đặc biệt, chứng minh không dùng định lý đường cong Jordan.

## Đường cong có góc

Biên của một đa giác hay của một miền trên một mặt thường có góc. Định lý mở rộng cho các đường cong như vậy khi lượng quay tại mỗi góc được tính vào.

Cho $\boldsymbol{\beta} : [0, L] \to \mathbb{R}^2$ là một đường cong đóng đơn, chính quy và thuộc lớp $C^1$ trên mỗi mảnh $[s_{i-1}, s_i]$ của một phân hoạch $0 = s_0 < s_1 < \dots < s_k = L$. Tại góc $\boldsymbol{\beta}(s_i)$, đường cong đi đến với vectơ tiếp tuyến đơn vị $\mathbf{T}^-_i$, của mảnh phía trước, và đi ra với $\mathbf{T}^+_i$, của mảnh phía sau. Tại $s_k = L$ mảnh phía sau là mảnh đầu tiên. Nếu $\mathbf{T}^+_i \ne -\mathbf{T}^-_i$ thì [góc ngoài]{.idx} tại góc đó là số $\varepsilon_i \in (-\pi, \pi)$ với $\mathbf{T}^+_i = \mathbf{e}(\alpha + \varepsilon_i)$ cho một góc $\alpha$ của $\mathbf{T}^-_i$. Nó dương khi đường cong rẽ trái tại góc đó. Một góc với $\mathbf{T}^+_i = -\mathbf{T}^-_i$ là một điểm lùi, nơi đường cong quay ngược lại. @fig:gpc-piecewise cho thấy một đường cong có ba góc.

::: theorem thm:gpc-hopf-piecewise (Quay tiếp tuyến cho đường cong có góc)
Cho $\boldsymbol{\beta}$ là một đường cong đóng đơn, chính quy và thuộc lớp $C^1$ trên mỗi mảnh của nó, không có điểm lùi. Cho $\theta_i$ là một hàm góc của $\mathbf{T}$ trên mảnh thứ $i$ và $\varepsilon_i$ là góc ngoài tại đầu cuối của nó. Khi đó
$$ \sum_{i=1}^{k} \big( \theta_i(s_i) - \theta_i(s_{i-1}) \big) + \sum_{i=1}^{k} \varepsilon_i = \pm 2\pi . $$ {#eq:gpc-hopf-piecewise}
Nếu các mảnh thuộc lớp $C^2$ thì tổng thứ nhất là $\int_0^L \kappa_s\,ds$.
:::

Vế trái là một bội của $2\pi$ vì cùng lý do như trước: nó theo dõi vectơ tiếp tuyến từ $\mathbf{T}(0)$ qua mọi mảnh và mọi góc trở về $\mathbf{T}(0)$. Chứng minh của Hopf vẫn dùng được với một thay đổi. Trên đường chéo của $\Delta$, ánh xạ cát tuyến có một bước nhảy tại mỗi góc, nên ta thay mỗi điểm góc bằng cung của $S^1$ từ $\mathbf{T}^-_i$ đến $\mathbf{T}^+_i$ có góc $\varepsilon_i$. Hopf xử lý các góc theo cách này trong bài báo của ông [@hopf1935, Nr. 4]. Một chứng minh khác bo tròn mỗi góc bằng một cung nhỏ và áp dụng @thm:gpc-hopf cho đường cong đã bo tròn (@exr:gpc-rounded-triangle).

::: example ex:gpc-polygon-angles (Các góc của một đa giác)
Với một đa giác lồi đi ngược chiều kim đồng hồ, các mảnh là các đoạn thẳng với $\theta_i$ hằng, nên tổng thứ nhất trong @eq:gpc-hopf-piecewise bằng $0$, và các góc ngoài có tổng bằng $2\pi$. Góc ngoài tại một đỉnh bằng $\pi$ trừ góc trong $\alpha_i$. Vậy $k\pi - \sum \alpha_i = 2\pi$, và các góc trong của một $k$-giác lồi có tổng bằng $(k - 2)\pi$. Với một tam giác, tổng này là $\pi$.
:::

::: figure fig:gpc-piecewise {fig=g3-gpc-piecewise width=0.7}
Một tam giác cong giới hạn bởi hai cung tròn và một đoạn thẳng, đi ngược chiều kim đồng hồ. Tại mỗi góc, các mũi tên cho $\mathbf{T}^-_i$ và $\mathbf{T}^+_i$, và cung tròn đánh dấu góc ngoài $\varepsilon_i$. Lượng quay của tiếp tuyến dọc theo các cung và ba góc ngoài có tổng bằng $2\pi$.
:::

Tổng trong @eq:gpc-hopf-piecewise xuất hiện lại trong Chương 9, cho các đường cong trên một mặt, ở đó lượng quay của tiếp tuyến được đo bằng độ cong trắc địa và xuất hiện thêm một số hạng chứa độ cong Gauss.

::: check chk:gpc-turning-tangents
1. Bước nào trong chứng minh của Hopf không dùng được cho đường hình số tám, có chỉ số $0$?
2. Một đường cong đóng đơn thuộc lớp $C^2$ có $\kappa_s > 0$ ở mọi nơi. Chứng tỏ rằng nó có chỉ số quay $1$.
3. Tìm các góc ngoài của một hình vuông đi theo chiều kim đồng hồ, và kiểm tra @eq:gpc-hopf-piecewise.
:::
