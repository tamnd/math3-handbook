---
title: Các phương trình Gauss và Codazzi-Mainardi
source: content/G3-curves-and-surfaces/07-theorema-egregium/02-egr-compatibility.md
source_hash: "5f2bcd8a"
translator: agent
reviewed_by: ""
---

Các phương trình Frenet của một đường cong đúng với mọi độ cong và độ xoắn, và @thm:scv-fundamental dựng một đường cong từ hai hàm bất kỳ như thế. Với mặt điều này không còn đúng. Sáu hàm $E$, $F$, $G$, $e$, $f$, $g$ không thể chọn tùy ý, vì các đạo hàm cấp ba của $\mathbf{x}$ không được phụ thuộc vào thứ tự lấy đạo hàm. Mục này biến điều kiện đó thành ba phương trình.

## Các đạo hàm hỗn hợp của hệ khung

Theo @thm:schwarz, áp dụng cho từng tọa độ của $\mathbf{x}_u$ và của $\mathbf{x}_v$,
$$ (\mathbf{x}_{uu})_v = (\mathbf{x}_{uv})_u , \qquad (\mathbf{x}_{uv})_v = (\mathbf{x}_{vv})_u . $$ {#eq:egr-mixed}
Ta khai triển cả hai vế bằng @eq:egr-frame và @eq:gmap-weingarten. Với phương trình thứ nhất, quy tắc đạo hàm của tích cho
$$ (\mathbf{x}_{uu})_v = (\Gamma^1_{11})_v\,\mathbf{x}_u + \Gamma^1_{11}\,\mathbf{x}_{uv} + (\Gamma^2_{11})_v\,\mathbf{x}_v + \Gamma^2_{11}\,\mathbf{x}_{vv} + e_v\,\mathbf{N} + e\,\mathbf{N}_v , $$
$$ (\mathbf{x}_{uv})_u = (\Gamma^1_{12})_u\,\mathbf{x}_u + \Gamma^1_{12}\,\mathbf{x}_{uu} + (\Gamma^2_{12})_u\,\mathbf{x}_v + \Gamma^2_{12}\,\mathbf{x}_{uv} + f_u\,\mathbf{N} + f\,\mathbf{N}_u . $$
Bây giờ ta viết $\mathbf{x}_{uu}$, $\mathbf{x}_{uv}$, $\mathbf{x}_{vv}$ bằng @eq:egr-frame, và $\mathbf{N}_u = a_{11}\mathbf{x}_u + a_{21}\mathbf{x}_v$, $\mathbf{N}_v = a_{12}\mathbf{x}_u + a_{22}\mathbf{x}_v$. Khi đó cả hai vế là các tổ hợp của $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$. Ba vectơ này là một cơ sở, nên các hệ số ở hai vế bằng nhau. Các hệ số của $\mathbf{x}_v$ và của $\mathbf{N}$ cho hai định lý của mục này.

## Phương trình Gauss

::: theorem thm:egr-gauss-equation (Phương trình Gauss)
Các ký hiệu Christoffel của một bản đồ và độ cong Gauss thỏa mãn
$$ (\Gamma^2_{12})_u - (\Gamma^2_{11})_v + \Gamma^1_{12}\Gamma^2_{11} + \Gamma^2_{12}\Gamma^2_{12} - \Gamma^1_{11}\Gamma^2_{12} - \Gamma^2_{11}\Gamma^2_{22} = -E\,K . $$ {#eq:egr-gauss}
:::

::: proof
Trong $(\mathbf{x}_{uu})_v$ vectơ $\mathbf{x}_v$ đến từ bốn số hạng: $(\Gamma^2_{11})_v\,\mathbf{x}_v$, phần $\Gamma^1_{11}\Gamma^2_{12}\,\mathbf{x}_v$ của $\Gamma^1_{11}\mathbf{x}_{uv}$, phần $\Gamma^2_{11}\Gamma^2_{22}\,\mathbf{x}_v$ của $\Gamma^2_{11}\mathbf{x}_{vv}$, và $e\,a_{22}\,\mathbf{x}_v$. Trong $(\mathbf{x}_{uv})_u$ nó đến từ $(\Gamma^2_{12})_u$, $\Gamma^1_{12}\Gamma^2_{11}$, $\Gamma^2_{12}\Gamma^2_{12}$ và $f a_{21}$. Vậy @eq:egr-mixed cho
$$ (\Gamma^2_{12})_u - (\Gamma^2_{11})_v + \Gamma^1_{12}\Gamma^2_{11} + \Gamma^2_{12}\Gamma^2_{12} - \Gamma^1_{11}\Gamma^2_{12} - \Gamma^2_{11}\Gamma^2_{22} = e\,a_{22} - f\,a_{21} . $$
Theo @thm:gmap-weingarten, với $D = EG - F^2$,
$$ e\,a_{22} - f\,a_{21} = \frac{e(fF - gE) - f(eF - fE)}{D} = -E\,\frac{eg - f^2}{D} = -E\,K , $$
theo @eq:gcv-formulas.
:::

Ta gọi @eq:egr-gauss là **phương trình Gauss** của bản đồ. Vế trái của nó chỉ chứa các ký hiệu Christoffel và các đạo hàm cấp một của chúng, và $E > 0$. Vậy nó cho $K$ qua $E$, $F$, $G$ và các đạo hàm của chúng tới cấp hai. Đây là Theorema Egregium, và @sec:egr-theorem rút ra các hệ quả. Hệ số của $\mathbf{x}_u$ trong cùng phương trình đó cho, theo cùng cách,
$$ (\Gamma^1_{12})_u - (\Gamma^1_{11})_v + \Gamma^2_{12}\Gamma^1_{12} - \Gamma^2_{11}\Gamma^1_{22} = F\,K , $$ {#eq:egr-gauss-f}
vì $e\,a_{12} - f\,a_{11} = FK$. Phương trình thứ hai của @eq:egr-mixed cho thêm hai công thức như thế, cho $GK$ và một lần nữa cho $FK$. Chúng đúng với mọi bản đồ, và ta chỉ dùng @eq:egr-gauss.

::: example ex:egr-gauss-revolution (Phương trình Gauss cho một mặt tròn xoay)
Theo @ex:egr-revolution bản đồ của @prop:gcv-revolution có $\Gamma^1_{12} = \varphi'/\varphi$, $\Gamma^2_{11} = -\varphi\varphi'$ và mọi ký hiệu khác bằng không. Vế trái của @eq:egr-gauss là
$$ 0 + (\varphi\varphi')' - \frac{\varphi'}{\varphi}\,\varphi\varphi' = \varphi'^2 + \varphi\varphi'' - \varphi'^2 = \varphi\varphi'' . $$
Với $E = \varphi^2$ phương trình trở thành $\varphi\varphi'' = -\varphi^2 K$, nên $K = -\varphi''/\varphi$. Đây lại là @eq:gcv-revolution, giờ được tìm ra mà không cần pháp tuyến.
:::

## Các phương trình Codazzi-Mainardi

::: theorem thm:egr-codazzi (Các phương trình Codazzi-Mainardi)
Các hệ số của dạng cơ bản thứ hai của một bản đồ thỏa mãn
$$ \begin{aligned} e_v - f_u &= e\,\Gamma^1_{12} + f\,(\Gamma^2_{12} - \Gamma^1_{11}) - g\,\Gamma^2_{11} , \\ f_v - g_u &= e\,\Gamma^1_{22} + f\,(\Gamma^2_{22} - \Gamma^1_{12}) - g\,\Gamma^2_{12} . \end{aligned} $$ {#eq:egr-codazzi}
:::

::: proof
Vectơ $\mathbf{N}$ chỉ xuất hiện trong các số hạng của @eq:egr-frame và trong $e_v\mathbf{N}$, $f_u\mathbf{N}$, vì $\mathbf{N}_u$ và $\mathbf{N}_v$ là tiếp xúc. Trong $(\mathbf{x}_{uu})_v$ hệ số của nó là $\Gamma^1_{11} f + \Gamma^2_{11} g + e_v$, và trong $(\mathbf{x}_{uv})_u$ nó là $\Gamma^1_{12} e + \Gamma^2_{12} f + f_u$. Chúng bằng nhau, và đó là dòng thứ nhất của @eq:egr-codazzi. Trong phương trình thứ hai của @eq:egr-mixed,
$$ (\mathbf{x}_{uv})_v = (\Gamma^1_{12})_v\,\mathbf{x}_u + \Gamma^1_{12}\,\mathbf{x}_{uv} + (\Gamma^2_{12})_v\,\mathbf{x}_v + \Gamma^2_{12}\,\mathbf{x}_{vv} + f_v\,\mathbf{N} + f\,\mathbf{N}_v , $$
$$ (\mathbf{x}_{vv})_u = (\Gamma^1_{22})_u\,\mathbf{x}_u + \Gamma^1_{22}\,\mathbf{x}_{uu} + (\Gamma^2_{22})_u\,\mathbf{x}_v + \Gamma^2_{22}\,\mathbf{x}_{uv} + g_u\,\mathbf{N} + g\,\mathbf{N}_u . $$
Các hệ số của $\mathbf{N}$ là $\Gamma^1_{12} f + \Gamma^2_{12} g + f_v$ và $\Gamma^1_{22} e + \Gamma^2_{22} f + g_u$, và chúng bằng nhau. Đó là dòng thứ hai.
:::

Các phương trình @eq:egr-codazzi là các **phương trình Codazzi-Mainardi**. Chúng tuyến tính theo $e$, $f$, $g$, và các hệ số của chúng được xác định bởi dạng cơ bản thứ nhất. Phương trình của các đạo hàm hỗn hợp của $\mathbf{N}$ không cho gì mới: nó suy ra từ ba phương trình trên. Cùng nhau, @eq:egr-gauss và @eq:egr-codazzi là các [phương trình tương thích]{.idx} của mặt. @sec:egr-bonnet cho thấy rằng chúng là tất cả các điều kiện cần có.

::: example ex:egr-codazzi-lines (Codazzi dọc theo các đường cong chính)
Giả sử các đường tọa độ là các đường cong chính, sao cho $F = f = 0$, và đặt $k_1 = e/E$ và $k_2 = g/G$ là các độ cong chính dọc theo chúng. Với @eq:egr-christoffel-orthogonal, dòng thứ nhất của @eq:egr-codazzi là
$$ e_v = \frac{E_v}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) = \frac{E_v}{2}\,(k_1 + k_2) . $$
Vì $e_v = (k_1E)_v = (k_1)_v E + k_1E_v$, điều này là $(k_1)_v = \frac{E_v}{2E}(k_2 - k_1)$. Theo cùng cách, $(k_2)_u = \frac{G_u}{2G}(k_1 - k_2)$. Vậy một độ cong chính chỉ có thể thay đổi dọc theo họ đường cong chính kia ở những nơi mà mêtric cũng thay đổi.
:::

## Một khác biệt giữa đường cong và mặt

Với một đường cong, mọi $\kappa > 0$ và $\tau$ trơn đều xuất hiện. Với một mặt, sáu hệ số phải thỏa mãn ba phương trình cấp hai, và phần lớn các lựa chọn không thỏa.

::: example ex:egr-not-compatible (Những dạng không thuộc về mặt nào)
Lấy $E = G = 1$, $F = 0$ và $e = 1$, $f = 0$, $g = 0$ trên một đĩa. Mọi ký hiệu Christoffel bằng không, nên @eq:egr-gauss đòi hỏi $K = 0$, và quả thật $eg - f^2 = 0$. Các phương trình Codazzi đòi hỏi $e_v = f_u$ và $f_v = g_u$, và chúng cũng đúng. Đây là các dạng của một mặt trụ bán kính $1$ với pháp tuyến hướng vào trong. Bây giờ đổi $g$ thành $1$. Khi đó $eg - f^2 = 1$, nhưng @eq:egr-gauss vẫn nói rằng $K = 0$. Vậy không có mặt nào có hai dạng này.
:::

::: check chk:egr-compatibility
1. Với mặt phẳng tọa độ cực của @ex:egr-polar, kiểm tra @eq:egr-gauss với $K = 0$.
2. Một bản đồ có $E = G = 1$ và $F = 0$. Các phương trình Codazzi-Mainardi nói gì về $e$, $f$, $g$?
:::
