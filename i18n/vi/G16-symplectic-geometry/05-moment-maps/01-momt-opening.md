---
title: "Độ cao trên một mặt cầu quay"
source: content/G16-symplectic-geometry/05-moment-maps/01-momt-opening.md
source_hash: "1d4d831f"
translator: agent
reviewed_by: ""
---

Trong *Về hình cầu và hình trụ*, Archimedes tìm diện tích của một chỏm cầu. Đó là diện tích của một hình tròn mà bán kính là đoạn thẳng từ đỉnh của chỏm đến mép của nó [@heath1897, Book I, Propositions 42 and 43]. Trên mặt cầu đơn vị, một chỏm có chiều cao $a$ có mép ở độ cao $1 - a$, và ở đó khoảng cách đến trục là $\sqrt{1 - (1 - a)^2}$. Vậy bình phương của đoạn thẳng là $a^2 + 1 - (1 - a)^2 = 2a$, và diện tích của chỏm là $2\pi a$. Một đới cầu là hiệu của hai chỏm. Nếu chiều cao của nó là $\Delta h$, thì diện tích của nó là $2\pi\,\Delta h$.

## Hàm Hamilton của chuyển động quay

Với góc $\theta$ và độ cao $h$, dạng diện tích là $\sigma = d\theta \wedge dh$ (@eq:darb-sphere-area). Theo @ex:hflw-sphere-height, trường $\partial_\theta$ của phép quay quanh trục thẳng đứng là trường Hamilton của $h$.

::: example ex:momt-sphere (Diện tích từ một hàm Hamilton)
Cho $H = 2\pi h$. Trường của nó là $2\pi\,\partial_\theta$, nên dòng của nó là một phép quay có chu kỳ $1$. Đó là một tác động của đường tròn $\mathbb{R}/\mathbb{Z}$. Các giá trị của $H$ lấp đầy khoảng $[-2\pi, 2\pi]$. Viết $\sigma = \frac{d\theta}{2\pi} \wedge dH$ và lấy tích phân theo $\theta$ trước. Với $c < c'$, diện tích của tập $\{ c \le H \le c' \}$ là
$$ \int_{\{c \le H \le c'\}} \sigma = c' - c . $$ {#eq:momt-zone}
Đây là định lý của Archimedes. Nói riêng, tổng diện tích $4\pi$ là độ dài của ảnh của $H$.
:::

Tính chất duy nhất mà ta đã dùng là chu kỳ $1$. Nếu mỗi mức của một hàm Hamilton trên một mặt là một quỹ đạo có chu kỳ $1$, thì dải ở giữa hai mức gần nhau có diện tích $dH$. Vậy khoảng $[-2\pi, 2\pi]$ biết diện tích của mặt cầu. Các đầu mút của khoảng là các giá trị tại hai cực, vốn không chuyển động.

## Ba trục và một ánh xạ

Mặt cầu có nhiều phép đối xứng hơn. Với $a \in \mathbb{R}^3$, cho $h_a(u) = a \cdot u$. Phép quay quanh trục $a$ có trường $u \mapsto a \times u$. Do tính đối xứng, nó là trường Hamilton của $h_a$, trước hết với một vectơ đơn vị $a$ rồi với mỗi $a$, vì cả hai vế tuyến tính theo $a$. Tại $u$ dạng là $\sigma_u(v, w) = u \cdot (v \times w)$, vì $u$ là pháp tuyến ngoài. Vậy
$$ \{h_a, h_b\}(u) = u \cdot \bigl( (a \times u) \times (b \times u) \bigr) = u \cdot (a \times b) = h_{a \times b}(u) . $$ {#eq:momt-sphere-bracket}
Nhóm $SO(3)$ có đại số Lie $\mathbb{R}^3$ với tích có hướng (@prop:lgp-so3-cross). Mỗi phần tử $a$ cho một hàm, và móc của đại số Lie đi tới móc Poisson. Ta có thể gộp các hàm lại. Ba số $h_{e_1}(u), h_{e_2}(u), h_{e_3}(u)$ là các tọa độ của $u$. Vậy ánh xạ từ mặt cầu đến $\mathbb{R}^3$ chứa mọi hàm $h_a$ là phép bao hàm của mặt cầu.

Đây là khuôn mẫu của chương. Một nhóm $G$ tác động lên một đa tạp symplectic $M$ và giữ nguyên dạng. Mỗi hướng trong nhóm cho một hàm trên $M$. Tất cả các hàm này gộp lại là một ánh xạ từ $M$ đến không gian đối ngẫu của đại số Lie. Với các phép quay quanh một trục, ảnh là một khoảng, và với mọi phép quay, ảnh là một mặt cầu.

::: example ex:momt-two-spheres (Hai mặt cầu quay)
Cho $T^2$ tác động lên $S^2 \times S^2$ với dạng $\sigma \oplus \sigma$, sao cho mỗi đường tròn quay một mặt cầu như trong @ex:momt-sphere. Hai hàm là $2\pi h_1$ và $2\pi h_2$. Ảnh của $(2\pi h_1, 2\pi h_2)$ là một hình vuông có cạnh $4\pi$. Diện tích $16\pi^2$ của nó là thể tích của $S^2 \times S^2$. Bốn đỉnh là các giá trị tại bốn điểm bất động. Bây giờ cho một đường tròn quay cả hai mặt cầu với cùng tốc độ. Hàm của nó là $2\pi(h_1 + h_2)$, và ảnh là khoảng $[-4\pi, 4\pi]$. Giá trị $0$ thuộc về hai điểm bất động mà ở đó một mặt cầu ở đỉnh của nó và mặt cầu kia ở đáy của nó.
:::

Trong trường hợp thứ nhất ảnh là một hình vuông, và trong trường hợp thứ hai, sai khác một hệ số, nó là bóng của hình vuông đó trên một đường chéo. Trong cả hai trường hợp, nó là bao lồi của các giá trị tại các điểm bất động. Đây có phải là tình cờ không? Ta đặt lại câu hỏi này trong @sec:momt-image, với một đám mây điểm mà với nó câu trả lời không thấy được trong một công thức.

::: check chk:momt-opening
1. Một mặt phẳng nằm ngang chia mặt cầu đơn vị thành hai phần, và một phần có diện tích gấp đôi phần kia. Mặt phẳng có thể ở các độ cao nào?
2. Đường tròn quay mặt cầu hai vòng trong thời gian $1$. Hàm Hamilton của nó là gì, và vì sao diện tích không còn là độ dài của ảnh?
:::
