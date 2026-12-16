---
title: "Góc tham chiếu và các phép đối xứng"
source: content/S19-trigonometry/05-any-angle/03-uci-reference.md
source_hash: "5d19568f"
translator: agent
reviewed_by: ""
---

Máy tính cho $\sin 150^\circ = 0.5$, cùng giá trị với $\sin 30^\circ$. Nó cũng cho $\cos 150^\circ \approx -0.866$, tức là giá trị của $\cos 30^\circ$ với dấu ngược lại. Đây không phải là ngẫu nhiên. Điểm $P(150^\circ)$ là ảnh đối xứng của $P(30^\circ)$ qua trục $y$, như @fig:uci-reference cho thấy. Trong mục này, ta dùng các phép đối xứng và phép quay của S12 để có mọi giá trị của sin và côsin từ các giá trị của góc nhọn.

::: figure fig:uci-reference {fig=s19-uci-reference width=0.55}
Góc $150^\circ$ tạo với trục $x$ một góc nhọn $30^\circ$. Điểm $P = P(150^\circ)$ là ảnh đối xứng của $Q = P(30^\circ)$ qua trục $y$.
:::

## Bốn phép đối xứng của đường tròn

Mỗi phép đối xứng qua một trục, phép đối xứng qua đường thẳng $y = x$ và phép quay nửa vòng quanh $O$ đều bảo toàn khoảng cách, nên mỗi phép biến đường tròn đơn vị thành chính nó. Bây giờ ta tìm xem mỗi phép biến điểm $P(\theta)$ thành điểm nào.

::: theorem thm:uci-symmetry (Các quy tắc đối xứng)
Với mọi góc $\theta$:

(a) $\sin(-\theta) = -\sin\theta$ và $\cos(-\theta) = \cos\theta$;

(b) $\sin(180^\circ - \theta) = \sin\theta$ và $\cos(180^\circ - \theta) = -\cos\theta$;

(c) $\sin(180^\circ + \theta) = -\sin\theta$ và $\cos(180^\circ + \theta) = -\cos\theta$;

(d) $\sin(90^\circ - \theta) = \cos\theta$ và $\cos(90^\circ - \theta) = \sin\theta$.
:::

::: proof
Đặt $P(\theta) = (x, y)$, vậy $x = \cos\theta$ và $y = \sin\theta$.

(a) Theo @prop:mov-flip-axes, phép đối xứng qua trục $x$ biến $(x, y)$ thành $(x, -y)$. Nó giữ nguyên tia dương của trục $x$ và đảo chiều mọi phép quay quanh $O$, vì một phép đối xứng lật ngược mặt phẳng. Vậy nó biến cạnh cuối của $\theta$ thành cạnh cuối của $-\theta$, và $P(-\theta) = (x, -y)$.

(b) Phép đối xứng qua trục $y$ biến $(x, y)$ thành $(-x, y)$. Nó biến tia dương của trục $x$ thành tia âm của trục $x$, là cạnh cuối của $180^\circ$, và nó đảo chiều các phép quay. Vậy tia mà phép quay góc $\theta$ đạt tới từ tia dương của trục $x$ được biến thành tia mà phép quay góc $-\theta$ đạt tới từ cạnh cuối của $180^\circ$. Đó là cạnh cuối của $180^\circ - \theta$, và $P(180^\circ - \theta) = (-x, y)$.

(c) Phép quay nửa vòng quanh $O$ là phép quay góc $180^\circ$, nên nó biến cạnh cuối của $\theta$ thành cạnh cuối của $180^\circ + \theta$. Theo @prop:mov-half-turn, $P(180^\circ + \theta) = (-x, -y)$.

(d) Theo @prop:mov-flip-diagonal, phép đối xứng qua đường thẳng $y = x$ biến $(x, y)$ thành $(y, x)$. Nó biến tia dương của trục $x$ thành tia dương của trục $y$, là cạnh cuối của $90^\circ$, và nó đảo chiều các phép quay. Như ở (b), nó biến cạnh cuối của $\theta$ thành cạnh cuối của $90^\circ - \theta$. Vậy $P(90^\circ - \theta) = (y, x)$.

Trong mỗi trường hợp, ta đọc sin và côsin từ tọa độ của ảnh.
:::

@fig:uci-symmetry vẽ ba quy tắc đầu. Bốn điểm $P(\theta)$, $P(-\theta)$, $P(180^\circ - \theta)$ và $P(180^\circ + \theta)$ là các đỉnh của một hình chữ nhật có tâm tại $O$, và tọa độ của chúng chỉ khác nhau về dấu. Quy tắc (d) là quy tắc @prop:rtt-complement cho hai góc phụ nhau, giờ đúng cho mọi góc.

::: figure fig:uci-symmetry {fig=s19-uci-symmetry width=0.6}
Điểm $P(\theta)$ và các ảnh của nó qua phép đối xứng qua trục $x$, phép đối xứng qua trục $y$ và phép quay nửa vòng. Bốn điểm là các đỉnh của một hình chữ nhật.
:::

Chia các quy tắc cho sin cho các quy tắc cho côsin, ta được các quy tắc cho tang, ở những chỗ tang xác định: $\tan(-\theta) = -\tan\theta$, $\tan(180^\circ - \theta) = -\tan\theta$ và $\tan(180^\circ + \theta) = \tan\theta$. Quy tắc cuối nói rằng tang lặp lại sau nửa vòng quay, chứ không chỉ sau một vòng.

Theo ngôn ngữ của S17, quy tắc (a) nói rằng côsin là một hàm số chẵn và sin là một hàm số lẻ (@def:eo-even, @def:eo-odd). Chương 7 thấy điều này trên đồ thị của chúng.

## Góc tham chiếu

::: definition def:uci-reference (Góc tham chiếu)
Cho $\theta$ là một góc ở vị trí chuẩn nằm trong một góc phần tư. **Góc tham chiếu** của nó là góc nhọn giữa cạnh cuối của nó và trục $x$.
:::

Với $\theta$ nằm giữa $0^\circ$ và $360^\circ$, góc tham chiếu $\theta'$ là $\theta$ ở góc phần tư thứ nhất, $180^\circ - \theta$ ở góc phần tư thứ hai, $\theta - 180^\circ$ ở góc phần tư thứ ba và $360^\circ - \theta$ ở góc phần tư thứ tư. Với các góc khác, trước hết hãy tìm góc cùng cạnh cuối nằm giữa $0^\circ$ và $360^\circ$.

::: proposition prop:uci-reference (Giá trị từ góc tham chiếu)
Cho $\theta$ nằm trong một góc phần tư, với góc tham chiếu $\theta'$. Khi đó $\sin\theta = \pm\sin\theta'$, $\cos\theta = \pm\cos\theta'$ và $\tan\theta = \pm\tan\theta'$, trong đó mỗi dấu là dấu của hàm số tương ứng trong góc phần tư chứa $\theta$.
:::

::: proof
Theo @prop:uci-bounds, ta có thể giả sử $0^\circ < \theta < 360^\circ$. Ở góc phần tư thứ hai $\theta = 180^\circ - \theta'$, ở góc phần tư thứ ba $\theta = 180^\circ + \theta'$, và ở góc phần tư thứ tư $\theta = -\theta' + 360^\circ$, góc này có các giá trị của $-\theta'$. Theo @thm:uci-symmetry, trong mỗi trường hợp, sin và côsin của $\theta$ bằng sin và côsin của $\theta'$ sai khác một dấu. Dấu đó là dấu mà hàm số có trong góc phần tư chứa $\theta$, như ở @fig:uci-signs. Quy tắc cho tang suy ra bằng phép chia.
:::

Vậy ba bước cho ta mọi giá trị: tìm góc phần tư, tìm góc tham chiếu, rồi lấy giá trị tại góc tham chiếu với dấu của góc phần tư.

::: example ex:uci-exact (Giá trị chính xác)
(a) $\sin 120^\circ$: góc nằm trong góc phần tư thứ hai, góc tham chiếu là $60^\circ$, và sin dương ở đó. Vậy $\sin 120^\circ = \sin 60^\circ = \frac{\sqrt3}{2}$.

(b) $\cos 225^\circ$: góc phần tư thứ ba, góc tham chiếu $45^\circ$, côsin âm. Vậy $\cos 225^\circ = -\frac{\sqrt2}{2}$.

(c) $\tan 300^\circ$: góc phần tư thứ tư, góc tham chiếu $60^\circ$, tang âm. Vậy $\tan 300^\circ = -\sqrt3$.

(d) $\sin(-750^\circ)$: $-750^\circ + 3 \cdot 360^\circ = 330^\circ$, nằm trong góc phần tư thứ tư với góc tham chiếu $30^\circ$. Vậy $\sin(-750^\circ) = -\frac12$.
:::

::: pitfall pit:uci-reference-wrong (Góc tham chiếu được đo tới trục x)
Với $\theta = 120^\circ$, góc tham chiếu là $60^\circ$, tức là góc tới tia âm của trục $x$, chứ không phải $30^\circ$, góc tới trục $y$. Với $30^\circ$, bạn sẽ được $\sin 120^\circ = \frac12$, và kết quả này sai. Luôn đo góc tham chiếu tới trục $x$.
:::

::: check chk:uci-reference
1. Tìm góc tham chiếu của $200^\circ$, $-50^\circ$ và $520^\circ$.
2. Tìm giá trị chính xác của $\cos 150^\circ$, $\sin 315^\circ$ và $\tan 240^\circ$.
3. Cho $\sin 20^\circ \approx 0.342$, hãy tìm $\sin 160^\circ$, $\sin 200^\circ$, $\sin(-20^\circ)$ và $\cos 70^\circ$.
:::
