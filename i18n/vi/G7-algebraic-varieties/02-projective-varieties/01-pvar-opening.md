---
title: "Một đường conic"
source: content/G7-algebraic-varieties/02-projective-varieties/01-pvar-opening.md
source_hash: "9e8827c8"
translator: agent
reviewed_by: ""
---

## Ba mặt phẳng và một mặt nón

Trước hết hãy lấy các số thực để ta có thể vẽ. Mặt nón $K$ với phương trình $x^2 + y^2 = z^2$ là một hợp của các đường thẳng đi qua $0$: nếu $(x, y, z)$ thỏa mãn phương trình thì $(\lambda x, \lambda y, \lambda z)$ cũng vậy với mọi $\lambda$. Hãy cắt nó bằng ba mặt phẳng.

- Mặt phẳng $z = 1$ cho đường tròn $x^2 + y^2 = 1$.
- Mặt phẳng $y = 1$ cho hypebol $z^2 - x^2 = 1$.
- Mặt phẳng $z = y + 1$ song song với đường thẳng của $K$ đi qua $(0, 1, 1)$. Ở đó $x^2 = z^2 - y^2 = (z - y)(z + y) = 2y + 1$, là một parabol trong các tọa độ $x$ và $y$.

Bây giờ hãy nối mỗi điểm của một đường cong với $0$. Ta được một đường thẳng của mặt nón.

::: proposition prop:pvar-three-views (Ba góc nhìn của một mặt nón) {lean="none: the bijections from the circle, the parabola and the hyperbola onto the lines of the real cone are a computation in R^3 that Mathlib does not state"}
Cho $\mathcal{L}$ là tập các đường thẳng đi qua $0$ trên mặt nón thực $x^2 + y^2 = z^2$.

1. Phép nối một điểm với $0$ là một song ánh từ đường tròn đến $\mathcal{L}$.
2. Nó là một song ánh từ parabol đến $\mathcal{L}$ bỏ đi một đường thẳng, là đường thẳng đi qua $(0, 1, 1)$.
3. Nó là một song ánh từ hypebol đến $\mathcal{L}$ bỏ đi hai đường thẳng, là các đường thẳng đi qua $(1, 0, 1)$ và $(-1, 0, 1)$.
:::

::: proof
Cho $E$ là một trong ba mặt phẳng, với phương trình $\ell(x, y, z) = 1$, trong đó $\ell$ là dạng tuyến tính $z$, $z - y$ hoặc $y$. Một đường thẳng đi qua $0$ và $v \ne 0$ gặp $E$ tại các điểm $\lambda v$ với $\lambda\ell(v) = 1$. Có một điểm như vậy khi $\ell(v) \ne 0$, và không có điểm nào khi $\ell(v) = 0$. Vậy ta phải tìm các đường thẳng của $K$ với $\ell = 0$. Nếu $z = 0$ thì $x^2 + y^2 = 0$, nên $x = y = 0$ và không có đường thẳng nào như vậy. Nếu $z = y$ thì $x^2 = 0$, và đường thẳng là đường đi qua $(0, 1, 1)$. Nếu $y = 0$ thì $x^2 = z^2$, cho các đường thẳng đi qua $(1, 0, 1)$ và $(-1, 0, 1)$.
:::

Ta còn có thể viết ra ánh xạ từ parabol đến đường tròn. Điểm của parabol có tọa độ thứ nhất $x$ có $y = (x^2 - 1)/2$ và $z = y + 1 = (x^2 + 1)/2$. Chia cho $z$ để đến mặt phẳng $z = 1$:
$$ x \longmapsto \left( \frac{2x}{x^2 + 1}, \, \frac{x^2 - 1}{x^2 + 1} \right) . $$ {#eq:pvar-circle}
Khi $x$ tăng hoặc giảm không giới hạn, điểm này dần đến $(0, 1)$, là điểm còn thiếu. Hai đầu của parabol là hai phía của điểm đó.

## Các đường thẳng song song gặp nhau

Cùng cách đổi góc nhìn này cũng có ích với các đường thẳng. Hai đường thẳng khác nhau trong một mặt phẳng gặp nhau tại một điểm, trừ khi chúng song song. Hãy đặt mặt phẳng ở độ cao $z = 1$ trong không gian, và nối mỗi đường thẳng với $0$. Một đường thẳng trở thành một mặt phẳng đi qua $0$, và hai mặt phẳng khác nhau đi qua $0$ luôn gặp nhau theo một đường thẳng (@fig:pvar-parallel).

::: figure fig:pvar-parallel {fig=g7-pvar-parallel width=0.75}
Các đường thẳng $y = 0$ và $y = 1$ trong mặt phẳng $z = 1$, và các mặt phẳng nối chúng với $0$. Hai mặt phẳng gặp nhau theo đường nét đứt, là đường nằm ngang và không gặp mặt phẳng $z = 1$. Đường nét đứt này là điểm chung ở vô cực của hai đường thẳng song song.
:::

::: example ex:pvar-parallel (Nơi các đường thẳng song song gặp nhau)
Các đường thẳng $y = mx + b$ và $y = mx + c$ với $b \ne c$ sinh ra các mặt phẳng $y = mx + bz$ và $y = mx + cz$ đi qua $0$. Lấy hiệu: $(b - c)z = 0$, nên $z = 0$ và $y = mx$. Hai mặt phẳng gặp nhau theo đường thẳng đi qua $(1, m, 0)$. Nó phụ thuộc vào hệ số góc $m$ và không phụ thuộc vào $b$ và $c$. Vậy mọi đường thẳng có cùng một hệ số góc có chung một điểm ở vô cực, và các đường thẳng có hệ số góc khác nhau có các điểm ở vô cực khác nhau.
:::

Một đường thẳng nằm ngang đi qua $0$ là một điểm mà mặt phẳng $z = 1$ không cho thấy. Nếu ta thêm các điểm này vào mặt phẳng thì hai đường thẳng khác nhau luôn gặp nhau tại đúng một điểm. Parabol và hypebol khép lại thành cùng một đường cong với đường tròn.

Một hình vẽ thực che giấu các điểm. Mặt nón $K$ không có đường thẳng thực nào với $z = 0$, nhưng trên $\mathbb{C}$ nó có hai, là các đường thẳng đi qua $(1, i, 0)$ và $(1, -i, 0)$. Vậy trên $\mathbb{C}$ đường tròn và hypebol mỗi đường thiếu hai điểm, và parabol thiếu một. Số điểm thiếu là số nghiệm của một phương trình bậc hai, và parabol là trường hợp nghiệm kép.

::: check chk:pvar-opening
1. @eq:pvar-circle cho điểm nào của đường tròn với $x = 0$, và điểm nào với $x = 1$?
2. Tìm điểm ở vô cực của đường thẳng $2x + 3y = 5$, dưới dạng một đường thẳng đi qua $0$ trong không gian.
3. Mặt phẳng $\ell = 1$ nào của @prop:pvar-three-views cho đường tròn, và nó bỏ sót những đường thẳng nào của mặt nón trên $\mathbb{C}$?
:::
