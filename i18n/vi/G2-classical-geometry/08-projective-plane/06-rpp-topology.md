---
title: Tôpô của mặt phẳng xạ ảnh thực
source: content/G2-classical-geometry/08-projective-plane/06-rpp-topology.md
source_hash: "7bb74722"
translator: agent
reviewed_by: ""
---

Mặt phẳng xạ ảnh thực $\mathbb{RP}^2$ là một mặt, và hình dạng của nó khác hình dạng của mặt phẳng. Trong mục này ta mô tả nó bằng hình vẽ và đường đi. Một giáo trình tôpô làm cho phép dán trở nên chặt chẽ bằng tôpô thương.

## Một đĩa với các mép được dán

Mỗi đường thẳng qua $0$ trong $\mathbb{R}^3$ gặp mặt cầu đơn vị $S^2$ tại hai điểm đối nhau $v$ và $-v$. Vậy một điểm của $\mathbb{RP}^2$ là một cặp điểm xuyên tâm đối của $S^2$, và $\mathbb{RP}^2$ là mặt cầu trong đó mỗi điểm được dán với điểm xuyên tâm đối của nó. Một đường đi trong $\mathbb{RP}^2$ là một đường đi trên mặt cầu, đọc sai khác phép dán này.

Mỗi cặp $\{ v, -v \}$ có một điểm trong nửa trên đóng $z \ge 0$ của mặt cầu. Nó có một điểm ở đó nếu $z \ne 0$ và hai điểm trên đường xích đạo nếu $z = 0$. Chiếu thẳng nửa trên đóng xuống đĩa $x^2 + y^2 \le 1$. Khi đó $\mathbb{RP}^2$ là đĩa đóng trong đó mỗi điểm biên $P$ được dán với điểm biên đối diện $P'$, như trong @fig:rpp-disc-model.

::: figure fig:rpp-disc-model {fig=g2-rpp-disc-model width=0.5}
$\mathbb{RP}^2$ như một đĩa có các điểm biên đối diện được dán. Dải tô bóng dọc theo một đường kính có hai đầu được dán với một nửa vòng quay, như các mũi tên chỉ ra, nên nó là một dải Möbius. Nửa elip, vẽ bằng màu, nối hai điểm được dán $P$ và $P'$ và là một đường thẳng khép kín của $\mathbb{RP}^2$.
:::

Trong hình này, đường thẳng $z = 0$ là đường tròn biên, trong đó các điểm đối diện được dán. Một đường thẳng qua tâm đĩa là một đường kính có hai đầu được dán. Mỗi đường thẳng khác là một nửa elip tiếp xúc với biên tại hai điểm đối diện. Mỗi đường thẳng là một vòng khép kín, và hai đường thẳng bất kỳ cắt nhau đúng một lần.

## Một đường thẳng không chia cắt

Trong $\mathbb{R}^2$, một đường thẳng chia mặt phẳng thành hai phía. Trong $\mathbb{RP}^2$ thì không.

::: proposition prop:rpp-line-not-separating (Một đường thẳng không chia cắt mặt phẳng xạ ảnh)
Cho $\ell$ là một đường thẳng của $\mathbb{RP}^2$. Hai điểm bất kỳ không nằm trên $\ell$ được nối bởi một đường đi trong $\mathbb{RP}^2$ không gặp $\ell$.
:::

::: proof
Đường thẳng $\ell$ là một mặt phẳng qua $0$ trong $\mathbb{R}^3$. Một phép quay của $\mathbb{R}^3$ biến nó thành mặt phẳng $z = 0$, và một phép quay biến mặt cầu thành chính nó và các cặp điểm xuyên tâm đối thành các cặp điểm xuyên tâm đối. Vậy ta có thể giả sử $\ell$ là đường thẳng $z = 0$. Phần bù của nó là bản đồ afin của @def:rpp-affine-chart, gồm các điểm $[x : y : 1]$. Hai điểm như vậy $[x_0 : y_0 : 1]$ và $[x_1 : y_1 : 1]$ được nối bởi đường đi
$$t \mapsto [(1 - t)x_0 + tx_1 : (1 - t)y_0 + ty_1 : 1], \qquad 0 \le t \le 1,$$
mà mọi điểm của nó đều có tọa độ cuối bằng $1$. Trên mặt cầu, đây là một đường đi trong nửa trên mở.
:::

Hai đường thẳng thì chia cắt $\mathbb{RP}^2$. Với các đường thẳng $z = 0$ và $x = 0$, phần bù là tập các điểm $[x : y : 1]$ với $x \ne 0$, tách thành hai nửa mặt phẳng. Một đường đi giữa chúng trong bản đồ phải cắt $x = 0$, và một đường đi ra khỏi bản đồ thì gặp $z = 0$.

## Dải Möbius

Lấy dải $|y| \le \frac{1}{2}$ trong đĩa, quanh đường kính $y = 0$. Hai đầu của nó là hai cung của đường tròn biên, và phép dán $(x, y) \mapsto (-x, -y)$ biến đầu này lên đầu kia với một nửa vòng quay. Một dải có hai đầu được dán với một nửa vòng quay là một dải Möbius. August Ferdinand Möbius mô tả mặt chỉ có một phía này vào năm 1865 [@mobius1865].

Vậy mỗi đường thẳng của $\mathbb{RP}^2$ có một lân cận là một dải Möbius. Đi một vòng dọc theo đường thẳng $y = 0$ với một mũi tên nhỏ chỉ về phía $y > 0$. Khi bạn quay lại, mũi tên chỉ về phía $y < 0$. Vậy đường thẳng chỉ có một phía, điều này giải thích lại @prop:rpp-line-not-separating. Một mặt chứa một dải Möbius thì không định hướng được, nên $\mathbb{RP}^2$ không định hướng được. Phần còn lại của đĩa là hai chỏm $|y| \ge \frac{1}{2}$, và phép dán nối chúng dọc theo các cung biên thành một đĩa. Vậy $\mathbb{RP}^2$ là một dải Möbius và một đĩa được dán dọc theo các đường tròn biên của chúng.

## Một đường cônic và phần trong của nó

Đường cônic $x^2 + y^2 = z^2$ là đường tròn đơn vị trong bản đồ $z \ne 0$. Nó không gặp đường thẳng $z = 0$. Phần trong của nó, gồm các điểm với $x^2 + y^2 < z^2$, là một đĩa mở của bản đồ. Phần ngoài của nó, gồm các điểm với $x^2 + y^2 > z^2$, chứa toàn bộ đường thẳng $z = 0$, và là một dải Möbius. Vậy một đường cônic thì chia cắt $\mathbb{RP}^2$, nhưng hai phía của nó có hình dạng khác nhau. Chương 9 cho thấy mọi đường cônic thực không suy biến có một điểm đều trông giống nhau trong $\mathbb{RP}^2$, nên mỗi đường có một đĩa ở trong và một dải Möbius ở ngoài. Hyperbol và parabol của mặt phẳng là những đường cônic như vậy có gặp đường thẳng ở vô cực.

::: check chk:rpp-topology
1. Trong mô hình đĩa, điểm nào được dán với điểm biên $(\frac{3}{5}, \frac{4}{5})$?
2. Đường thẳng $y = 0$ có chia cắt phần bù của đường thẳng $z = 0$ trong $\mathbb{RP}^2$ không? Nó có chia cắt $\mathbb{RP}^2$ không?
3. Điểm $[3 : 4 : 1]$ nằm trong hay ngoài đường cônic $x^2 + y^2 = z^2$? Còn $[1 : 0 : 0]$ thì sao?
:::
