---
title: "Liên hệ: các ánh xạ xoắn và các quỹ đạo tuần hoàn"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/09-genf-link-dynamics.md
source_hash: "bc3d2b37"
translator: agent
reviewed_by: ""
---

Câu hỏi của chương này có trước hình học symplectic. Năm 1912 Poincaré đặt câu hỏi này cho các ánh xạ của một hình vành khăn [@poincare1912]. Mục này so sánh hình vành khăn với mặt xuyến.

## Một hình vành khăn có hai biên quay

Cho $R = S^1 \times [0, 1]$ là một hình vành khăn với dạng diện tích $dx \wedge dy$. Một phép đồng phôi $\varphi$ của $R$ giữ mỗi đường tròn biên và giữ nguyên định hướng có các phép nâng $\tilde\varphi$ lên dải $\mathbb{R} \times [0, 1]$, và hai phép nâng sai khác nhau một phép dịch nguyên của $x$.

::: theorem thm:genf-poincare-birkhoff (Poincaré và Birkhoff) {lean="none: Mathlib has no such theorem"}
Cho $\varphi$ là một phép đồng phôi của $R$ giữ nguyên diện tích, giữ nguyên định hướng và giữ mỗi đường tròn biên. Giả sử một phép nâng $\tilde\varphi$ dời mọi điểm của đường thẳng $y = 0$ sang trái và mọi điểm của đường thẳng $y = 1$ sang phải. Khi đó có ít nhất hai điểm của $R$ nằm phía dưới các điểm bất động của $\tilde\varphi$.
:::

Ta phát biểu định lý này mà không chứng minh. Poincaré chứng minh các trường hợp riêng. Năm 1913 Birkhoff chứng minh rằng có một điểm bất động, nhưng lập luận của ông cho một điểm thứ hai có một lỗ hổng [@birkhoff1913a]. Ông lấp lỗ hổng này vào năm 1926 trong một định lý tổng quát hơn [@birkhoff1926]. Brown và Neumann viết một chứng minh đầy đủ bằng ngôn ngữ hiện đại [@brownneumann1977]. @fig:genf-ring cho thấy một ví dụ có đúng hai điểm bất động.

::: figure fig:genf-ring {fig=g16-genf-ring width=0.95}
Một ánh xạ của một hình vành khăn làm hai đường tròn biên quay theo hai chiều ngược nhau. (a) Hình vành khăn. Các đường cong là ảnh của các đoạn thẳng theo hướng bán kính, và các chấm là hai điểm bất động. (b) Phép nâng lên dải. Các đường nét đứt là các đoạn thẳng đứng, và các đường cong liền nét là ảnh của chúng.
:::

| Không gian | Điều kiện ngoài diện tích | Số điểm bất động ít nhất | Lý do |
| --- | --- | --- | --- |
| đĩa đóng | không có | $1$ | @cor:exc-brouwer, kể cả khi không có điều kiện diện tích |
| hình vành khăn | hai đường tròn biên quay theo hai chiều ngược nhau | $2$ | @thm:genf-poincare-birkhoff |
| mặt xuyến $T^2$ | ánh xạ thuộc $\operatorname{Ham}(T^2)$ | $3$, hoặc $4$ nếu không suy biến | @thm:genf-arnold-torus, @thm:genf-nondegenerate-torus |

## Tác dụng của một ánh xạ xoắn

Cho $n = 1$ và cho @eq:genf-step xác định $\Phi$ trên hình trụ, với $V$ tuần hoàn theo $x'$. Giả sử $y \mapsto \partial_yV(x', y)$ là một song ánh tăng của $\mathbb{R}$ có đạo hàm dương. Khi đó $x$ và $x'$ xác định $y$, và $\Phi$ là một *ánh xạ xoắn*. Cho $h(x, x') = y(x' - x) - V(x', y)$ với $y$ này. Đạo hàm của vế phải theo $y$ bằng không, nên
$$ y = -\partial_1h(x, x') , \qquad y' = \partial_2h(x, x') . $$ {#eq:genf-twist}
Với ánh xạ chuẩn @eq:genf-standard ta được $h = \frac1{2\tau}(x' - x)^2 + \frac{\kappa}{2\pi}\cos 2\pi x'$. Nếu ta khử mỗi $y_j$ khỏi tác dụng rời rạc theo cách này, thì còn lại hàm $\mathcal{H}(x_0, \dots, x_{N - 1}) = \sum_jh(x_j, x_{j + 1})$ với $x_N = x_0 + p$, trong đó $p$ là một số nguyên. Đây không phải là hàm của @sec:genf-generating. Nó có số biến bằng một nửa, nó cần điều kiện xoắn, và $V$ không tuần hoàn theo $y$. Đổi lại, số nguyên $p$ là tự do. Một điểm tới hạn là một quỹ đạo trở về sau $N$ bước và đã đi $p$ lần quanh hình trụ.

Với ánh xạ chuẩn, $\mathcal{H}$ tiến tới $\infty$ cùng với mỗi hiệu $x_{j + 1} - x_j$, và nó không thay đổi nếu ta cộng $1$ vào mọi $x_j$. Vậy nó có một điểm cực tiểu. Do đó với mọi $N \ge 1$ và $p$ có một quỹ đạo với $x_N = x_0 + p$ và $y_N = y_0$. Trên xuyến, dạng toàn phương có cả hai dấu, và ta đã cần các lớp của @sec:genf-conley-zehnder.

::: check chk:genf-link-dynamics
1. Tìm các quỹ đạo với $N = 1$ và $p = 0$ của ánh xạ chuẩn từ hàm $\mathcal{H}(x_0) = h(x_0, x_0)$.
2. Cho $\varphi(x, y) = (x + y - \frac12, y)$ trên $R$. Kiểm tra các giả thiết của @thm:genf-poincare-birkhoff và tìm các điểm bất động của $\tilde\varphi$.
3. Phép quay của $R$ theo $\frac13$ vi phạm điều kiện nào của @thm:genf-poincare-birkhoff?
:::
