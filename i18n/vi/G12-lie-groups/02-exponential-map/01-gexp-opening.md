---
title: "Tích của hai phép quay"
source: content/G12-lie-groups/02-exponential-map/01-gexp-opening.md
source_hash: "f840d4e2"
translator: agent
reviewed_by: ""
---

Với một vectơ $\mathbf{a} \in \mathbb{R}^3$, cho $\hat{\mathbf{a}} \in \mathfrak{so}(3)$ là ma trận của $\mathbf{x} \mapsto \mathbf{a} \times \mathbf{x}$. Theo [[rodrigues-formula|công thức Rodrigues]] (@prop:lgp-rodrigues), $\exp \hat{\mathbf{a}}$ là phép xoay góc $|\mathbf{a}|$ quanh trục $\mathbf{a}$. Ta gọi $\mathbf{a}$ là một vectơ quay của phép xoay này. Một phép quay góc nhỏ hơn $\pi$ có đúng một vectơ quay với độ dài nhỏ hơn $\pi$.

Lấy $\mathbf{a} = (\frac{\pi}{2}, 0, 0)$ và $\mathbf{b} = (0, \frac{\pi}{2}, 0)$. Tích $\exp\hat{\mathbf{a}} \exp\hat{\mathbf{b}}$ xoay trước hết quanh trục $y$ rồi quanh trục $x$. Phép xoay thứ nhất đưa $\mathbf{e}_1$ đến $-\mathbf{e}_3$, và phép thứ hai đưa $-\mathbf{e}_3$ đến $\mathbf{e}_2$. Ngoài ra $\mathbf{e}_2$ đi đến $\mathbf{e}_3$, và $\mathbf{e}_3$ đi đến $\mathbf{e}_1$. Đó là phép xoay góc $120^\circ$ quanh $(1, 1, 1)$. Vectơ quay của nó, $\mathbf{c} = \frac{2\pi}{3\sqrt{3}} (1, 1, 1)$, là $(1.2092, 1.2092, 1.2092)$. Tổng $\mathbf{a} + \mathbf{b} = (1.5708, 1.5708, 0)$ có độ dài $\pi/\sqrt{2}$, tức là $127.28^\circ$. Thứ tự ngược lại của các phép xoay đổi dấu tọa độ thứ ba của $\mathbf{c}$, còn tổng hoàn toàn không thấy thứ tự.

## Các quaternion đơn vị cho vectơ

Có một công thức đóng cho các phép quay. Một quaternion đơn vị $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2} \, \mathbf{n}$ cho phép xoay góc $\theta$ quanh vectơ đơn vị $\mathbf{n}$, và tích đi đến tích (@thm:lgp-su2-so3). Với $\mathbf{a} = (\alpha, 0, 0)$ và $\mathbf{b} = (0, \beta, 0)$, tích là
$$ \big( \cos\tfrac{\alpha}{2} + i \sin\tfrac{\alpha}{2} \big) \big( \cos\tfrac{\beta}{2} + j \sin\tfrac{\beta}{2} \big) = \cos\tfrac{\alpha}{2} \cos\tfrac{\beta}{2} + i \sin\tfrac{\alpha}{2} \cos\tfrac{\beta}{2} + j \cos\tfrac{\alpha}{2} \sin\tfrac{\beta}{2} + k \sin\tfrac{\alpha}{2} \sin\tfrac{\beta}{2} . $$ {#eq:gexp-quaternion}
Vậy góc $\theta$ của tích thỏa mãn $\cos\frac{\theta}{2} = \cos\frac{\alpha}{2} \cos\frac{\beta}{2}$, và trục là hướng của ba số hạng còn lại. Hai phép xoay góc $90^\circ$ cho $\cos\frac{\theta}{2} = \frac{1}{2}$, tức là lại có $\theta = 120^\circ$.

::: example ex:gexp-small-turns (Hai phép xoay nhỏ hơn)
Cho $\mathbf{a} = (0.3, 0, 0)$ và $\mathbf{b} = (0, 0.4, 0)$. Theo @eq:gexp-quaternion, tích có vectơ quay
$$ \mathbf{c} = (0.29598, 0.39698, 0.06000) . $$
Tổng $(0.3, 0.4, 0)$ lệch khỏi nó $0.0602$. Phần chính của sai số là tọa độ thứ ba $0.06000$, và nó là một nửa của $\mathbf{a} \times \mathbf{b} = (0, 0, 0.12)$. Theo @prop:lgp-so3-cross, tích có hướng là móc của $\mathfrak{so}(3)$. Tổng $\mathbf{a} + \mathbf{b} + \frac{1}{2} \, \mathbf{a} \times \mathbf{b}$ chỉ lệch khỏi $\mathbf{c}$ có $0.00503$.
:::

Phần còn lại của sai số lại được tạo thành từ các móc. Hai móc của ba thừa số là $\frac{1}{12} \, \mathbf{a} \times (\mathbf{a} \times \mathbf{b}) = (0, -0.003, 0)$ và $\frac{1}{12} \, \mathbf{b} \times (\mathbf{b} \times \mathbf{a}) = (-0.004, 0, 0)$. Thêm chúng vào, tổng là $(0.296, 0.397, 0.06)$, và sai số là $0.0000307$. Quaternion chỉ dành cho các phép quay, nhưng móc thì có trong mọi đại số Lie. Vậy ta đặt ba câu hỏi cho một nhóm Lie $G$ với đại số Lie $\mathfrak{g}$.

1. Với những $X$ và $Y$ nào thì $\exp X \exp Y = \exp(X + Y)$, và điều này nói gì về các nhóm abel?
2. $\exp X$ thay đổi thế nào khi $X$ rời xa $0$? G4 chỉ tìm đạo hàm tại $X = 0$.
3. Có công thức nào cho $\log(\exp X \exp Y)$ chỉ dùng móc của $\mathfrak{g}$ không? Nếu có, đại số Lie biết toàn bộ tích của nhóm ở gần $e$.

::: check chk:gexp-opening
1. Xoay trước hết góc $90^\circ$ quanh trục $x$ rồi góc $90^\circ$ quanh trục $y$. $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$ đi đến đâu, và trục là gì?
2. Hai phép xoay góc $180^\circ$ quanh trục $x$ và trục $y$ nối tiếp nhau. Tìm góc và trục của tích từ @eq:gexp-quaternion.
3. Với những vectơ $\mathbf{b}$ nào thì $\exp\hat{\mathbf{a}}$ và $\exp\hat{\mathbf{b}}$ cho $\exp(\hat{\mathbf{a}} + \hat{\mathbf{b}})$, với một vectơ nhỏ $\mathbf{a} \ne \mathbf{0}$? Hãy đoán từ các công thức ở trên.
:::
