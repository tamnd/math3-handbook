---
title: Hàm mũ phức
source: content/N5-complex-analysis/02-complex-power-series/04-cps-exponential.md
source_hash: "d2e6907b"
translator: agent
reviewed_by: ""
---

N1 định nghĩa [[exponential-function|hàm mũ]] trên đường thẳng thực bằng chuỗi của nó (@def:exp). Chuỗi có bán kính vô hạn, nên nó cũng hội tụ với mọi số phức.

::: definition def:cps-exp (Hàm mũ phức)
**Hàm mũ phức** là hàm $\exp \colon \mathbb{C} \to \mathbb{C}$ với
$$ \exp z = e^z = \sum_{n=0}^{\infty} \frac{z^n}{n!} = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \cdots . $$ {#eq:cps-exp-series}
:::

::: lean def:cps-exp
:::

Trên đường thẳng thực, hàm mũ phức trùng với hàm mũ thực. Theo @thm:cps-holomorphic nó chỉnh hình trên $\mathbb{C}$, và chuỗi đạo hàm của nó chính là nó:
$$ \frac{d}{dz} e^z = \sum_{n=1}^{\infty} \frac{n z^{n-1}}{n!} = \sum_{m=0}^{\infty} \frac{z^m}{m!} = e^z . $$
Các hệ số là số thực, nên liên hợp của một tổng riêng tại $z$ là tổng riêng tại $\bar z$, và $\overline{e^z} = e^{\bar z}$.

## Quy tắc cộng

::: theorem thm:cps-exp-add (Quy tắc cộng)
Với mọi số phức $z$ và $w$, $e^{z + w} = e^z e^w$. Đặc biệt $e^z \ne 0$, và $e^{-z} = 1/e^z$.
:::

::: proof
Cả hai chuỗi hội tụ tuyệt đối, nên tích Cauchy của chúng hội tụ tới $e^z e^w$ (@thm:cauchy-product). Theo công thức nhị thức, số hạng bậc $n$ của nó là
$$ \sum_{k=0}^{n} \frac{z^k}{k!} \cdot \frac{w^{n-k}}{(n - k)!} = \frac{1}{n!} \sum_{k=0}^{n} \binom{n}{k} z^k w^{n-k} = \frac{(z + w)^n}{n!} . $$
Vậy tích Cauchy là chuỗi của $e^{z+w}$. Với $w = -z$ ta được $e^z e^{-z} = e^0 = 1$, nên $e^z \ne 0$ và $e^{-z} = 1/e^z$.
:::

::: lean thm:cps-exp-add
:::

@exr:cps-exp-unique cho một chứng minh thứ hai bằng đạo hàm.

## Công thức Euler

Hàm mũ của một số thuần ảo nối các chuỗi của [[sine|hàm sin]] và [[cosine|hàm côsin]] (@def:sin, @def:cos).

::: proposition prop:cps-euler-formula (Công thức Euler)
Với $y$ thực, $e^{iy} = \cos y + i \sin y$. Với $z = x + iy$, $x$ và $y$ thực,
$$ e^{x + iy} = e^x (\cos y + i \sin y) . $$ {#eq:cps-euler}
Vậy $|e^z| = e^{\operatorname{Re} z}$, và $\operatorname{Im} z$ là một acgumen của $e^z$.
:::

::: proof
Các lũy thừa của $i$ là $i^{2k} = (-1)^k$ và $i^{2k+1} = (-1)^k i$. Chuỗi của $e^{iy}$ hội tụ tuyệt đối, nên ta có thể tách nó thành các số hạng bậc chẵn và bậc lẻ (@prop:ser-rearrange-absolute):
$$ e^{iy} = \sum_{k=0}^{\infty} \frac{(-1)^k y^{2k}}{(2k)!} + i \sum_{k=0}^{\infty} \frac{(-1)^k y^{2k+1}}{(2k + 1)!} = \cos y + i \sin y . $$
Khi đó @eq:cps-euler suy ra từ @thm:cps-exp-add. Vì $\cos^2 y + \sin^2 y = 1$ (@prop:sin-sq-add-cos-sq), ta được $|e^{iy}| = 1$ và $|e^{x+iy}| = e^x$.
:::

::: lean prop:cps-euler-formula
:::

Vậy mỗi $w \ne 0$ có dạng $w = |w| e^{i\theta}$ với $\theta$ là một acgumen của $w$, và $e^{i\pi} = -1$.

@fig:cps-exp-grid cho thấy $e^z$ làm gì với các đường thẳng. Một đường nằm ngang $y = b$ đi tới tia xuất phát từ $0$ theo góc $b$. Một đường thẳng đứng $x = a$ đi tới đường tròn bán kính $e^a$.

::: figure fig:cps-exp-grid {fig=n5-cps-exp-grid width=0.75}
(a) Một lưới của mặt phẳng: các đường thẳng $y = k\pi/4$ với $k = -3, \dots, 4$ và các đường thẳng $x = -1, -1/2, 0, 1/2, 1$. (b) Ảnh của chúng qua $e^z$. Các đường nằm ngang đi tới các tia theo các góc $k\pi/4$, và các đường thẳng đứng đi tới các đường tròn bán kính $e^{-1} = 0.368$, $0.607$, $1$, $1.649$ và $e = 2.718$. Các đường thẳng cũng như ảnh của chúng cắt nhau theo góc vuông.
:::

## Chu kỳ $2\pi i$

::: theorem thm:cps-exp-periodic (Các chu kỳ của hàm mũ)
Với mọi $z$, $e^{z + 2\pi i} = e^z$. Hơn nữa $e^z = 1$ khi và chỉ khi $z = 2\pi i k$ với một số nguyên $k$. Vậy $e^z = e^w$ khi và chỉ khi $z - w \in 2\pi i \mathbb{Z}$.
:::

::: proof
Theo @eq:cps-euler, $e^{2\pi i} = \cos 2\pi + i \sin 2\pi = 1$, và quy tắc cộng cho $e^{z + 2\pi i} = e^z$. Giả sử $e^{x + iy} = 1$. Khi đó $e^x = 1$, nên $x = 0$, và $\cos y = 1$, $\sin y = 0$. Các không điểm của hàm sin là các số $k\pi$ (@prop:elem-periodic), và $\cos k\pi = (-1)^k$, nên $y = k\pi$ với $k$ chẵn. Khẳng định cuối suy ra từ đó, vì $e^z = e^w$ nghĩa là $e^{z - w} = 1$.
:::

::: lean thm:cps-exp-periodic
:::

::: proposition prop:cps-exp-strip (Dải cơ bản)
Cho $S = \{ z : -\pi < \operatorname{Im} z \le \pi \}$. Hàm mũ ánh xạ $S$ một đối một lên $\mathbb{C} \setminus \{0\}$. Nó ánh xạ dải mở $-\pi < \operatorname{Im} z < \pi$ lên mặt phẳng bỏ đi tia $(-\infty, 0]$.
:::

::: proof
Giá trị $0$ không bao giờ đạt được, theo @thm:cps-exp-add. Cho $w \ne 0$, và cho $\theta \in (-\pi, \pi]$ là [[principal-value-argument|acgumen chính]] của $w$ (@def:hol-argument). Khi đó $z = \ln |w| + i\theta$ nằm trong $S$, và $e^z = |w| e^{i\theta} = w$. Nếu $z, z' \in S$ có $e^z = e^{z'}$ thì $z - z' = 2\pi i k$ theo @thm:cps-exp-periodic. Phần ảo của $z$ và $z'$ chênh nhau ít hơn $2\pi$, nên $k = 0$. Ảnh của đường thẳng $\operatorname{Im} z = \pi$ là tia mở $(-\infty, 0)$, và điều đó cho khẳng định thứ hai.
:::

::: lean prop:cps-exp-strip
:::

@fig:cps-exp-strip cho thấy dải và ảnh của nó. Một hình chữ nhật $a < \operatorname{Re} z < b$ trong dải đi tới hình vành khăn $e^a < |w| < e^b$.

::: figure fig:cps-exp-strip {fig=n5-cps-exp-strip width=0.75}
(a) Dải $-\pi < \operatorname{Im} z \le \pi$, với hình chữ nhật $-1 < \operatorname{Re} z < 1$ nằm trong nó. (b) Hàm mũ ánh xạ dải một đối một lên mặt phẳng bỏ đi $0$, và ánh xạ hình chữ nhật lên hình vành khăn $0.368 < |w| < 2.718$. Trục thực đi tới nửa trục thực dương, và cạnh trên $\operatorname{Im} z = \pi$ đi tới nửa trục thực âm.
:::

## Tính hàm mũ

Chuỗi @eq:cps-exp-series hội tụ với mọi $z$, nhưng đó là một cách tồi để tính $e^z$ khi $|z|$ lớn. Với $z = 100i$, các số hạng lớn nhất có môđun khoảng $10^{42}$, trong khi tổng có môđun $1$. Quy tắc cộng cho một cách tốt hơn: $e^z = (e^{z/2^k})^{2^k}$.

::: algorithm alg:cps-exp (Hàm mũ bằng cách chia đôi và bình phương)
1. cho $z$
2. đặt $u = z$ và $k = 0$; khi $|u| > 1/2$, đặt $u = u/2$ và $k = k + 1$
3. cộng chuỗi của $e^u$ cho tới khi cận $2|u|^{n+1}/(n + 1)!$ của phần đuôi nhỏ hơn đơn vị làm tròn
4. đặt $w$ bằng tổng này, và bình phương $w$ $k$ lần
5. trả về $w$, và cận $(1 + \delta)^{2^k} - 1$ của sai số tương đối của nó, trong đó $\delta$ là cận của sai số tương đối của tổng
:::

Với $|u| \le 1/2$, phần đuôi nhỏ hơn đơn vị làm tròn $2^{-53}$ sau nhiều nhất $17$ số hạng. Mỗi lần bình phương nhân đôi sai số tương đối, nên sai số tăng lên khoảng $2^k < 4|z|$ lần. @exr:cps-exp-compute chứng tỏ rằng không phương pháp nào làm tốt hơn nhiều.

Với $z = 100i$, chương trình chia đôi $8$ lần và cộng $14$ số hạng, với sai số tương đối $1.1 \times 10^{-14}$. Chuỗi trực tiếp cho $1.2 \times 10^{26}$ với cùng số đó.

::: check chk:cps-exponential
1. Viết $e^{2 + i\pi/3}$ dưới dạng $a + bi$.
2. Tìm mọi $z$ với $e^z = -2$.
3. Chứng tỏ rằng $|e^{iz}| = e^{-\operatorname{Im} z}$, và suy ra $e^{iz}$ bị chặn trên nửa mặt phẳng trên.
:::
