---
title: Các mặt compact
source: content/G3-curves-and-surfaces/06-gauss-curvature/05-gcv-compact.md
source_hash: "c6048e08"
translator: agent
reviewed_by: ""
---

Mặt xuyến có những điểm với $K > 0$ và những điểm với $K < 0$, còn mặt cầu có $K > 0$ ở mọi nơi. Một mặt trụ có $K = 0$, và một mặt yên ngựa có $K < 0$ gần tâm của nó, nhưng không mặt nào trong hai mặt này là compact. Mục này chứng tỏ rằng một mặt compact trong $\mathbb{R}^3$ luôn có một điểm với $K > 0$.

## Điểm xa nhất

::: theorem thm:gcv-compact-elliptic (Một mặt compact có một điểm eliptic)
Cho $S$ là một mặt chính quy compact, và cho $\mathbf{p}_0$ là một điểm của $S$ xa gốc tọa độ nhất, ở khoảng cách $r > 0$. Khi đó $K(\mathbf{p}_0) \ge 1/r^2$. Nói riêng, $S$ có một điểm với $K > 0$.
:::

::: proof
Hàm $f(\mathbf{q}) = \lVert \mathbf{q} \rVert^2$ liên tục trên [[compact-set|tập compact]] $S$, nên nó đạt giá trị lớn nhất $r^2$ tại một điểm $\mathbf{p}_0$ (@thm:extreme-value-rn). Một mặt có những điểm khác $\mathbf{0}$, nên $r > 0$.

Cho $\boldsymbol{\alpha}$ là một đường cong trên $S$ có tốc độ đơn vị và $\boldsymbol{\alpha}(0) = \mathbf{p}_0$, và cho $g(t) = \lVert \boldsymbol{\alpha}(t) \rVert^2$. Khi đó $g$ có một cực đại địa phương tại $0$. Vậy $g'(0) = 2\langle \boldsymbol{\alpha}'(0), \mathbf{p}_0 \rangle = 0$, và $\mathbf{p}_0$ trực giao với mọi vectơ tiếp xúc tại $\mathbf{p}_0$. Chọn pháp tuyến đơn vị gần $\mathbf{p}_0$ với $\mathbf{N}(\mathbf{p}_0) = \mathbf{p}_0/r$. Hơn nữa
$$ g''(0) = 2\big( \lVert \boldsymbol{\alpha}'(0) \rVert^2 + \langle \boldsymbol{\alpha}''(0), \mathbf{p}_0 \rangle \big) = 2\big( 1 + r\,k_n \big) \le 0 , $$
trong đó $k_n = \langle \boldsymbol{\alpha}''(0), \mathbf{N}(\mathbf{p}_0) \rangle$ là độ cong pháp tuyến của $\boldsymbol{\alpha}$ (@def:gmap-normal-curvature). Vậy $k_n \le -1/r$. Mỗi vectơ tiếp xúc đơn vị tại $\mathbf{p}_0$ là tiếp tuyến của một đường cong như vậy, nên $k_1 \le -1/r$ và $k_2 \le -1/r$. Khi đó $K(\mathbf{p}_0) = k_1k_2 \ge 1/r^2$.
:::

Mặt cầu bán kính $r$ tâm tại gốc tọa độ chứa $S$ và tiếp xúc với nó tại $\mathbf{p}_0$. Gần $\mathbf{p}_0$ mặt nằm bên trong mặt cầu này, nên theo mỗi phương nó uốn ít nhất cũng nhiều bằng mặt cầu. @fig:gcv-compact cho thấy một mặt có một chỗ phồng, điểm xa nhất của nó và mặt cầu.

::: figure fig:gcv-compact {fig=g3-gcv-compact width=1.0}
Bên trái: một mặt đóng, là một mặt cầu đơn vị có một chỗ phồng trơn, và mặt cầu bán kính $r = 1.4$ tâm tại gốc tọa độ chứa nó, được vẽ bằng hai đường tròn của nó. Chúng tiếp xúc nhau tại điểm xa nhất $\mathbf{p}_0$. Bên phải: thiết diện bởi mặt phẳng đi qua gốc tọa độ, $\mathbf{p}_0$ và trục thẳng đứng. Gần $\mathbf{p}_0$ thiết diện nằm bên trong đường tròn bán kính $r$.
:::

Chứng minh chỉ dùng các đạo hàm cấp hai của các đường cong trên $S$. Vậy định lý đúng với mọi mặt compact thuộc lớp $C^2$, trên đó toán tử hình dạng và $K$ được định nghĩa như với các mặt trơn.

## Hai hệ quả

::: corollary cor:gcv-no-compact-nonpositive (Không có mặt compact nào có K ≤ 0)
Không có mặt chính quy compact nào trong $\mathbb{R}^3$ có $K \le 0$ tại mọi điểm. Nói riêng, không có mặt compact nào có $K = 0$ tại mọi điểm.
:::

Vậy một mặt xuyến phẳng, với $K = 0$ tại mọi điểm, không thể là một mặt trơn trong $\mathbb{R}^3$. Chương 7 cho thấy hình vuông với các cạnh đối được dán lại có một dạng cơ bản thứ nhất với $K = 0$, và Chương 12 trở lại câu hỏi nhúng nó.

::: corollary cor:gcv-no-compact-minimal (Không có mặt compact nào có H = 0)
Không có mặt chính quy compact nào trong $\mathbb{R}^3$ có $H = 0$ tại mọi điểm.
:::

::: proof
Trong chứng minh của @thm:gcv-compact-elliptic, $k_1 \le -1/r$ và $k_2 \le -1/r$ tại $\mathbf{p}_0$. Vậy $H(\mathbf{p}_0) \le -1/r$, và với pháp tuyến kia thì $H(\mathbf{p}_0) \ge 1/r$. Trong cả hai trường hợp $H(\mathbf{p}_0) \ne 0$.
:::

Các mặt với $H = 0$ tại mọi điểm là các mặt cực tiểu của Chương 11. Một màng xà phòng căng trên một khung dây là một mô hình của mặt như vậy. Hệ quả nói rằng một màng xà phòng cần khung dây của nó: nó không thể khép lại thành một mặt compact không có biên.

::: check chk:gcv-compact
1. Cho $a > b > c > 0$. Tìm điểm xa gốc tọa độ nhất của ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$ và cận cho $K$ tại đó từ @thm:gcv-compact-elliptic. So sánh với công thức $K = a^2/(b^2c^2)$ tại điểm này.
2. Tìm các điểm xa nhất của mặt xuyến của @eq:gmap-torus, và kiểm tra cận của @thm:gcv-compact-elliptic bằng @eq:gcv-torus.
:::
