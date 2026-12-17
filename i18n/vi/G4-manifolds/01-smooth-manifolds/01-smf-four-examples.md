---
title: Bốn không gian để bắt đầu
source: content/G4-manifolds/01-smooth-manifolds/01-smf-four-examples.md
source_hash: "e687ceca"
translator: agent
reviewed_by: ""
---

Trước khi đến các định nghĩa, ta xem lần lượt bốn không gian thử của @fig:smf-opening. Với mỗi không gian, ta đặt hai câu hỏi. Không gian đó nằm ở đâu? Và làm thế nào để gán cho một điểm của nó một bộ tọa độ?

## Mặt cầu

Mặt cầu đơn vị là
$$ S^2 = \{ (x, y, z) \in \mathbb{R}^3 : x^2 + y^2 + z^2 = 1 \} . $$
Nó nằm trong $\mathbb{R}^3$, và nhận tôpô của nó như một không gian con của $\mathbb{R}^3$. Gần cực bắc $(0, 0, 1)$, mặt cầu là đồ thị của $z = \sqrt{1 - x^2 - y^2}$ trên đĩa đơn vị mở, nên ánh xạ $(x, y, z) \mapsto (x, y)$ cho tọa độ ở đó. Ánh xạ này hỏng trên xích đạo, nơi hai điểm của mặt cầu nằm trên cùng một điểm của đĩa. Sáu ánh xạ như vậy, mỗi ánh xạ cho một trong các nửa không gian $x > 0$, $x < 0$, $y > 0$, $y < 0$, $z > 0$ và $z < 0$, phủ mặt cầu. Một cách khác dùng hai ánh xạ: các phép chiếu nổi từ cực bắc và từ cực nam (@sec:smf-atlases).

Không có ánh xạ nào cho tọa độ trên cả mặt cầu. Một ánh xạ như vậy sẽ là một phép đồng phôi từ $S^2$ lên một tập mở của $\mathbb{R}^2$. Nhưng $S^2$ compact, còn một tập mở khác rỗng của $\mathbb{R}^2$ thì không compact. Tập đó hoặc là cả $\mathbb{R}^2$, vốn không bị chặn, hoặc là không đóng, vì $\mathbb{R}^2$ liên thông. Vậy trên mặt cầu ta luôn cần ít nhất hai ánh xạ tọa độ, và phải hỏi chúng khớp với nhau thế nào ở chỗ chúng chồng lên nhau.

## Mặt xuyến

Mặt xuyến tròn xoay với các bán kính $a > b > 0$ là ảnh của
$$ \mathbf{x}(u, v) = \big( (a + b\cos v)\cos u, \ (a + b\cos v)\sin u, \ b\sin v \big) . $$ {#eq:smf-torus}
Góc $u$ chạy quanh trục tròn xoay, còn $v$ chạy quanh ống. Một điểm của mặt xuyến có nhiều cặp góc: $(u, v)$, $(u + 2\pi, v)$, $(u, v + 2\pi)$, v.v. Để có một cặp duy nhất, ta chọn cho mỗi góc một khoảng có độ dài $2\pi$. Nếu lấy $u \in (0, 2\pi)$ và $v \in (0, 2\pi)$, ta mất đường tròn $u = 0$ và đường tròn $v = 0$. Bốn cách chọn khoảng mở, $(0, 2\pi)$ hoặc $(-\pi, \pi)$ cho mỗi góc, cho bốn ánh xạ tọa độ cùng nhau phủ mặt xuyến (@fig:smf-torus-charts).

Mặt xuyến còn có một mô tả thứ hai: tích $S^1 \times S^1$ của hai đường tròn. Một điểm của $S^1 \times S^1$ là một cặp $(e^{iu}, e^{iv})$ gồm hai số phức có môđun 1, và ánh xạ $(e^{iu}, e^{iv}) \mapsto \mathbf{x}(u, v)$ là một phép đồng phôi lên mặt xuyến tròn xoay. Mô tả thứ hai này hoàn toàn không dùng $\mathbb{R}^3$. Nó nằm trong $\mathbb{C}^2 = \mathbb{R}^4$, và các số $a$ và $b$ không đóng vai trò gì.

## Mặt phẳng xạ ảnh

Mặt phẳng xạ ảnh thực $\mathbb{R}P^2$ là tập các đường thẳng đi qua $0$ trong $\mathbb{R}^3$. Cuốn G1 biến nó thành một không gian tôpô dưới dạng một [[orbit-space|không gian quỹ đạo]]: mỗi đường thẳng cắt mặt cầu đơn vị tại hai điểm đối xứng $\pm p$, và $\mathbb{R}P^2 = S^2/\{\pm 1\}$ (@def:spq-orbit-space). Một điểm của $\mathbb{R}P^2$ không phải là một điểm của $\mathbb{R}^3$. Nó là một đường thẳng, hay một cặp điểm.

Tọa độ đến từ một mặt phẳng mà các đường thẳng cắt qua. Một đường thẳng qua $0$ không nằm trong mặt phẳng $z = 0$ cắt mặt phẳng $z = 1$ tại đúng một điểm $(s, t, 1)$, và $(s, t)$ là tọa độ của đường thẳng đó. Đường thẳng qua $(x, y, z)$ với $z \ne 0$ nhận tọa độ $(x/z, y/z)$. Các đường thẳng nằm trong mặt phẳng $z = 0$ không có tọa độ trong ánh xạ này. Chúng nhận tọa độ từ mặt phẳng $x = 1$ hoặc mặt phẳng $y = 1$ (@fig:smf-projective). Mỗi đường thẳng cắt ít nhất một trong ba mặt phẳng, nên ba ánh xạ phủ $\mathbb{R}P^2$.

Cái đĩa của @fig:smf-opening (c) là nửa mặt cầu dưới $z \le 0$ nhìn từ phía dưới. Mỗi đường thẳng qua $0$ cắt nửa mặt cầu dưới đóng: tại một điểm nếu đường thẳng không nằm ngang, và tại hai điểm đối xứng trên xích đạo nếu nó nằm ngang. Vậy $\mathbb{R}P^2$ là đĩa đóng có các điểm đối xứng trên biên được dán lại.

## Nhóm quay

Một phép quay của $\mathbb{R}^3$ là một ma trận $A$ cỡ $3 \times 3$ với $A^{\mathsf T} A = I$ và $\det A = 1$. Các ma trận này tạo thành nhóm $SO(3)$, và chúng nằm trong không gian $\mathbb{R}^9$ của mọi ma trận cỡ $3 \times 3$. Chín phần tử của một phép quay không tự do: phương trình $A^{\mathsf T} A = I$ cho sáu điều kiện lên chúng, vì ma trận $A^{\mathsf T} A$ đối xứng. Vậy ta chờ đợi $9 - 6 = 3$ số tự do, và gần mỗi điểm, $SO(3)$ hẳn trông giống một mảnh của $\mathbb{R}^3$.

Ba số tốt đến từ hình học. Mỗi phép quay khác $I$ xoay không gian quanh một trục, là một vectơ đơn vị $\mathbf{n}$, một góc $t \in (0, \pi]$. Khi đó vectơ $t\mathbf{n}$ nằm trong quả cầu đóng bán kính $\pi$, và phép quay $I$ ứng với $\mathbf{0}$. Phép quay góc $\pi$ quanh $\mathbf{n}$ bằng phép quay góc $\pi$ quanh $-\mathbf{n}$. Vậy $SO(3)$ là quả cầu đóng bán kính $\pi$ có các điểm đối xứng trên biên được dán lại, như trong @fig:smf-opening (d). @sec:smf-rotations chứng minh điều này.

## Điểm chung của bốn không gian

Trong mỗi trường hợp, ta tìm được các ánh xạ tọa độ phủ không gian, và mỗi ánh xạ là song ánh từ một mảnh của không gian lên một tập mở của $\mathbb{R}^2$ hoặc $\mathbb{R}^3$. Ở chỗ hai ánh xạ chồng lên nhau, một điểm có hai bộ tọa độ, và phép đổi từ bộ này sang bộ kia là một ánh xạ giữa các tập mở của $\mathbb{R}^n$. Trên mặt cầu và mặt xuyến, các phép đổi này trơn, như N2 có thể kiểm tra. Trên $\mathbb{R}P^2$, phép đổi từ $(x/z, y/z)$ sang $(y/x, z/x)$ là $(s, t) \mapsto (t/s, 1/s)$ trên $s \ne 0$, cũng trơn.

Ý tưởng của chương này là lấy các phép đổi tọa độ trơn đó làm định nghĩa. Một đa tạp trơn là một không gian với một họ ánh xạ tọa độ có các phép đổi tọa độ trơn. Nó không cần nằm trong một $\mathbb{R}^N$ nào. Điều này quan trọng với $\mathbb{R}P^2$ và $SO(3)$, và về sau với các không gian đến từ vật lý và từ lý thuyết nhóm. Cuốn G3 làm việc với các mặt trong $\mathbb{R}^3$, nơi không gian bao quanh mặt làm phần lớn công việc. Từ nay trở đi, các bản đồ làm toàn bộ công việc đó.

::: check chk:smf-four-examples
1. Tìm tọa độ $(x/z, y/z)$ của đường thẳng qua $(2, -4, 2)$, và tọa độ $(y/x, z/x)$ của nó.
2. Những điểm nào của mặt xuyến @eq:smf-torus bị ánh xạ với $u \in (-\pi, \pi)$ và $v \in (0, 2\pi)$ bỏ sót?
3. Vì sao không có ánh xạ nào từ mặt xuyến lên một tập mở của $\mathbb{R}^2$ là một phép đồng phôi?
:::
