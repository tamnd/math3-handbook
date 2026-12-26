---
title: Độ dài, góc và tích vô hướng
source: content/A1-linear-algebra/01-vectors/04-dot-length-angle.md
source_hash: "185bf46c"
translator: agent
reviewed_by: ""
---

Mũi tên $(3, 4)$ dài bao nhiêu? Nó là cạnh huyền của một tam giác vuông có hai cạnh góc vuông là 3 và 4, nên theo định lý Pythagore, độ dài của nó là $\sqrt{3^2 + 4^2} = 5$. Trong không gian, ta dùng định lý này hai lần. Mũi tên $\mathbf{a} = (1, 2, 2)$ trên @fig:arrow-in-space là đường chéo của một hình hộp có các cạnh 1, 2 và 2. Đường chéo của mặt đáy hình hộp có bình phương bằng $1^2 + 2^2 = 5$, và nó vuông góc với cạnh thẳng đứng. Vậy độ dài của $\mathbf{a}$ là $\sqrt{5 + 2^2} = 3$.

::: figure fig:arrow-in-space {fig=a1-arrow-in-space width=0.6}
Mũi tên $\mathbf{a} = (1, 2, 2)$ là đường chéo của một hình hộp có các cạnh 1, 2 và 2. Các nét đứt cho thấy mặt đáy của hình hộp, một hình chữ nhật có các cạnh 1 và 2, đường chéo của mặt đáy, và cạnh thẳng đứng 2 đi lên tới đầu mũi tên $\mathbf{a}$. Dùng định lý Pythagore hai lần, ta được độ dài của nó bằng 3.
:::

Trong cả hai trường hợp, bình phương độ dài bằng tổng bình phương các thành phần. Tổng đó là trường hợp $\mathbf{u} = \mathbf{v}$ của một phép nhân hai vectơ, chủ đề của mục này.

::: definition def:dot-product (Tích vô hướng)
Cho $\mathbf{u} = (u_1, \dots, u_n)$ và $\mathbf{v} = (v_1, \dots, v_n)$ là các vectơ trong $\mathbb{R}^n$. **Tích vô hướng** của chúng là số
$$ \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + \dots + u_n v_n . $$
:::

::: lean def:dot-product
:::

Với $\mathbf{u} = (2, 1)$ và $\mathbf{v} = (1, 3)$, ta có $\mathbf{u} \cdot \mathbf{v} = 2 + 3 = 5$. Với $(1, 2, 2)$ và $(2, 1, 2)$, ta có $2 + 2 + 4 = 8$. Tích vô hướng của hai vectơ là một số, không phải một vectơ.

::: proposition prop:dot-product-rules (Các quy tắc của tích vô hướng)
Cho $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ là các vectơ trong $\mathbb{R}^n$ và $c$ là một số thực. Khi đó:

1. $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$;
2. $(\mathbf{u} + \mathbf{v}) \cdot \mathbf{w} = \mathbf{u} \cdot \mathbf{w} + \mathbf{v} \cdot \mathbf{w}$ và $(c\mathbf{u}) \cdot \mathbf{v} = c(\mathbf{u} \cdot \mathbf{v})$;
3. $\mathbf{v} \cdot \mathbf{v} \geq 0$, và $\mathbf{v} \cdot \mathbf{v} = 0$ khi và chỉ khi $\mathbf{v} = \mathbf{0}$.
:::

::: proof
Quy tắc 1 đúng vì $u_i v_i = v_i u_i$ với mọi $i$. Với quy tắc 2, $(\mathbf{u} + \mathbf{v}) \cdot \mathbf{w} = \sum_i (u_i + v_i) w_i = \sum_i u_i w_i + \sum_i v_i w_i$, và $(c\mathbf{u}) \cdot \mathbf{v} = \sum_i c u_i v_i = c \sum_i u_i v_i$. Với quy tắc 3, $\mathbf{v} \cdot \mathbf{v} = v_1^2 + \dots + v_n^2$ là một tổng các bình phương, nên nó không âm. Một tổng các số không âm chỉ bằng 0 khi mọi số hạng đều bằng 0, và $v_i^2 = 0$ chỉ khi $v_i = 0$. Vậy $\mathbf{v} \cdot \mathbf{v} = 0$ khi và chỉ khi mọi thành phần của $\mathbf{v}$ bằng 0.
:::

::: lean prop:dot-product-rules
:::

Theo quy tắc 1 và 2, tích vô hướng tuyến tính theo từng thừa số trong hai thừa số của nó. Nói riêng, với mọi vectơ $\mathbf{u}$ và $\mathbf{v}$,
$$ (\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} + \mathbf{v}) = \mathbf{u} \cdot \mathbf{u} + 2\, \mathbf{u} \cdot \mathbf{v} + \mathbf{v} \cdot \mathbf{v} , $$ {#eq:expand-square}
cùng dạng với hằng đẳng thức $(a + b)^2 = a^2 + 2ab + b^2$ của các số.

## Độ dài

::: definition def:length (Độ dài)
**Độ dài** của một vectơ $\mathbf{v}$ trong $\mathbb{R}^n$ là số $\lVert \mathbf{v} \rVert = \sqrt{\mathbf{v} \cdot \mathbf{v}} = \sqrt{v_1^2 + \dots + v_n^2}$. Một vectơ có độ dài 1 là một **vectơ đơn vị**.
:::

::: lean def:length
:::

Căn bậc hai tồn tại vì $\mathbf{v} \cdot \mathbf{v} \geq 0$. Trong $\mathbb{R}^2$ và $\mathbb{R}^3$, độ dài này chính là độ dài của mũi tên, theo phép tính ở đầu mục. Trong $\mathbb{R}^n$ không có mũi tên nào để đo, và định nghĩa chính là nghĩa của từ “độ dài”.

::: proposition prop:length-rules (Các quy tắc của độ dài)
Cho $\mathbf{v}$ là một vectơ trong $\mathbb{R}^n$ và $c$ là một số thực. Khi đó $\lVert c\mathbf{v} \rVert = |c| \, \lVert \mathbf{v} \rVert$, và $\lVert \mathbf{v} \rVert = 0$ khi và chỉ khi $\mathbf{v} = \mathbf{0}$.
:::

::: proof
Theo @prop:dot-product-rules, $(c\mathbf{v}) \cdot (c\mathbf{v}) = c^2 (\mathbf{v} \cdot \mathbf{v})$. Lấy căn bậc hai: $\sqrt{c^2} = |c|$, nên $\lVert c\mathbf{v} \rVert = |c| \, \lVert \mathbf{v} \rVert$. Khẳng định thứ hai là quy tắc 3 của @prop:dot-product-rules, vì $\sqrt{x} = 0$ khi và chỉ khi $x = 0$.
:::

::: lean prop:length-rules
:::

Nếu $\mathbf{v} \neq \mathbf{0}$ thì $\mathbf{v} / \lVert \mathbf{v} \rVert$ là một vectơ đơn vị theo hướng của $\mathbf{v}$, theo quy tắc thứ nhất với $c = 1 / \lVert \mathbf{v} \rVert$. Với $\mathbf{v} = (3, 4)$, vectơ đó là $(\tfrac35, \tfrac45)$. Các vectơ đơn vị chính tắc $\mathbf{e}_i$ của @sec:linear-combinations đều là vectơ đơn vị.

## Vectơ trực giao và cái bóng

::: definition def:orthogonal (Vectơ trực giao)
Hai vectơ $\mathbf{u}$ và $\mathbf{v}$ trong $\mathbb{R}^n$ là **trực giao** khi $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: lean def:orthogonal
:::

Từ này có nghĩa là “vuông góc”, và mệnh đề tiếp theo cho thấy vì sao định nghĩa khớp với hình ảnh đó: với các vectơ trực giao, định lý Pythagore đúng.

::: proposition prop:pythagoras (Định lý Pythagore cho vectơ)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trực giao trong $\mathbb{R}^n$. Khi đó $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2$.
:::

::: proof
Theo @eq:expand-square, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\, \mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2$, và số hạng ở giữa bằng 0.
:::

::: lean prop:pythagoras
:::

Vectơ không trực giao với mọi vectơ. Hai vectơ $(2, 1)$ và $(-1, 2)$ trực giao, vì $-2 + 2 = 0$; hai vectơ $(1, 1, 0)$ và $(1, -1, 5)$ cũng vậy.

Bây giờ lấy hai vectơ không trực giao, $\mathbf{u} = (4, 2)$ và $\mathbf{v} = (1, 3)$, như trên @fig:dot-shadow. Chiếu ánh sáng thẳng xuống đường thẳng chứa $\mathbf{u}$. Bóng của $\mathbf{v}$ là một vectơ $\mathbf{p} = t\mathbf{u}$ trên đường thẳng đó, và phần $\mathbf{v} - \mathbf{p}$ bị ánh sáng cắt bỏ phải trực giao với $\mathbf{u}$. Điều kiện đó xác định $t$:
$$ \mathbf{u} \cdot (\mathbf{v} - t\mathbf{u}) = 0 \quad\Longleftrightarrow\quad t = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{u} \cdot \mathbf{u}} . $$
Ở đây $\mathbf{u} \cdot \mathbf{v} = 4 + 6 = 10$ và $\mathbf{u} \cdot \mathbf{u} = 20$, nên $t = \tfrac12$ và $\mathbf{p} = (2, 1)$. Phần bị cắt bỏ là $\mathbf{v} - \mathbf{p} = (-1, 2)$, và $\mathbf{u} \cdot (-1, 2) = -4 + 4 = 0$. Vectơ $\mathbf{p}$ là [hình chiếu]{.idx} của $\mathbf{v}$ lên đường thẳng chứa $\mathbf{u}$.

::: figure fig:dot-shadow {fig=a1-dot-projection width=0.7}
Tích vô hướng như một cái bóng. Hình chiếu $\mathbf{p} = (2, 1)$ của $\mathbf{v} = (1, 3)$ lên đường thẳng chứa $\mathbf{u} = (4, 2)$ có độ dài $\sqrt5$, và $\mathbf{u} \cdot \mathbf{v} = 10 = \lVert \mathbf{u} \rVert \cdot \sqrt5$: độ dài của $\mathbf{u}$ nhân với độ dài của bóng.
:::

Hình vẽ cho thấy tích vô hướng đo cái gì. Độ dài của $\mathbf{u}$ là $\sqrt{20}$, độ dài của bóng là $\lVert \mathbf{p} \rVert = \sqrt5$, và tích của chúng là $\sqrt{100} = 10 = \mathbf{u} \cdot \mathbf{v}$. Tổng quát, $\mathbf{u} \cdot \mathbf{v}$ bằng độ dài của $\mathbf{u}$ nhân với độ dài bóng của $\mathbf{v}$ trên $\mathbf{u}$. Tích này mang dấu trừ khi bóng chỉ ngược hướng với $\mathbf{u}$.

## Bất đẳng thức Cauchy-Schwarz

Cái bóng không bao giờ dài hơn vật tạo ra nó. Trong ngôn ngữ vectơ, điều này trở thành một bất đẳng thức giữa tích vô hướng và hai độ dài, và nó đúng trong $\mathbb{R}^n$ với mọi $n$.

::: theorem thm:cauchy-schwarz (Bất đẳng thức Cauchy-Schwarz)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trong $\mathbb{R}^n$. Khi đó
$$ |\mathbf{u} \cdot \mathbf{v}| \leq \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert , $$
và đẳng thức xảy ra khi và chỉ khi một trong hai vectơ là bội vô hướng của vectơ kia.
:::

::: proof
Nếu $\mathbf{u} = \mathbf{0}$ thì cả hai vế đều bằng 0, và $\mathbf{u} = 0\mathbf{v}$ là một bội của $\mathbf{v}$; vậy khẳng định đúng. Giả sử $\mathbf{u} \neq \mathbf{0}$. Đặt $t = (\mathbf{u} \cdot \mathbf{v}) / (\mathbf{u} \cdot \mathbf{u})$, $\mathbf{p} = t\mathbf{u}$ và $\mathbf{r} = \mathbf{v} - \mathbf{p}$. Khi đó $\mathbf{u} \cdot \mathbf{r} = \mathbf{u} \cdot \mathbf{v} - t\, \mathbf{u} \cdot \mathbf{u} = 0$, nên $\mathbf{p} \cdot \mathbf{r} = t\, (\mathbf{u} \cdot \mathbf{r}) = 0$. Áp dụng @prop:pythagoras cho $\mathbf{v} = \mathbf{p} + \mathbf{r}$, ta có
$$ \lVert \mathbf{v} \rVert^2 = \lVert \mathbf{p} \rVert^2 + \lVert \mathbf{r} \rVert^2 \geq \lVert \mathbf{p} \rVert^2 = t^2 \lVert \mathbf{u} \rVert^2 = \frac{(\mathbf{u} \cdot \mathbf{v})^2}{\lVert \mathbf{u} \rVert^2} . $$
Nhân với $\lVert \mathbf{u} \rVert^2$ rồi lấy căn bậc hai, ta được $|\mathbf{u} \cdot \mathbf{v}| \leq \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$.

Đẳng thức xảy ra khi và chỉ khi $\lVert \mathbf{r} \rVert = 0$, tức là khi $\mathbf{v} = t\mathbf{u}$. Vậy nếu đẳng thức xảy ra thì $\mathbf{v}$ là một bội của $\mathbf{u}$. Ngược lại, giả sử một vectơ là bội của vectơ kia. Nếu $\mathbf{v} = c\mathbf{u}$ thì $|\mathbf{u} \cdot \mathbf{v}| = |c| \, \lVert \mathbf{u} \rVert^2 = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$ theo @prop:length-rules. Nếu $\mathbf{u} = c\mathbf{v}$ với $\mathbf{u} \neq \mathbf{0}$ thì $c \neq 0$ và $\mathbf{v} = c^{-1}\mathbf{u}$, quay về trường hợp trước.
:::

@fig:cauchy-schwarz vẽ cả hai trường hợp của chứng minh. Khi $\mathbf{v}$ nằm ngoài đường thẳng chứa $\mathbf{u}$, phần bị cắt bỏ $\mathbf{r}$ khác không và bóng ngắn hơn $\mathbf{v}$. Khi $\mathbf{v}$ nằm trên đường thẳng đó, bóng chính là $\mathbf{v}$.

::: figure fig:cauchy-schwarz {fig=a1-cauchy-schwarz width=0.9}
Hai trường hợp của bất đẳng thức Cauchy-Schwarz với $\mathbf{u} = (3, 1)$. Ở (a), $\mathbf{v}$ nằm ngoài đường thẳng chứa $\mathbf{u}$, và hình chiếu $\mathbf{p}$ (đoạn được tô màu) ngắn hơn $\mathbf{v}$: bất đẳng thức là ngặt. Ở (b), $\mathbf{v}$ nằm trên đường thẳng chứa $\mathbf{u}$, nên $\mathbf{p} = \mathbf{v}$ và đẳng thức xảy ra.
:::

Lean kiểm tra định lý này trong thư viện math3-lean, và khung dưới đây ghi phát biểu mà nó kiểm tra. Đây là khung đầu tiên như vậy trong tập sách. Phụ lục “Cách đọc Lean” giải thích cách đọc khung này; bạn có thể bỏ qua mọi khung như vậy mà không ảnh hưởng đến phần còn lại của sách.

::: lean thm:cauchy-schwarz
:::

## Góc giữa hai vectơ

Trong một tam giác có hai cạnh $a$, $b$ và góc $\theta$ xen giữa, cạnh thứ ba $c$ thỏa mãn định lý côsin $c^2 = a^2 + b^2 - 2ab\cos\theta$. Áp dụng định lý này cho tam giác trên @fig:angle-cosine, có các cạnh $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{u} - \mathbf{v}$. Theo @eq:expand-square với $-\mathbf{v}$ thay cho $\mathbf{v}$,
$$ \lVert \mathbf{u} - \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 - 2\, \mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2 . $$
So sánh hai công thức, ta được $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$. Trong mặt phẳng và trong không gian, đây là một tính chất của tam giác. Trong $\mathbb{R}^n$, ta đảo ngược lại và dùng nó để định nghĩa góc.

::: figure fig:angle-cosine {fig=a1-angle-cosine width=0.65}
Tam giác có các cạnh $\mathbf{u} = (4, 1)$, $\mathbf{v} = (1, 3)$ và $\mathbf{u} - \mathbf{v}$, với độ dài $a$, $b$ và $c$. Định lý côsin $c^2 = a^2 + b^2 - 2ab\cos\theta$ trên tam giác này cho $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$.
:::

::: definition def:angle (Góc)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trong $\mathbb{R}^n$, cả hai đều khác $\mathbf{0}$. **Góc** giữa chúng là số $\theta$ thỏa mãn $0 \leq \theta \leq \pi$ và
$$ \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert} . $$
:::

::: lean def:angle
:::

Định nghĩa này cần đến @thm:cauchy-schwarz: thương số nằm giữa $-1$ và $1$, nên có đúng một số $\theta$ như vậy. Góc bằng $\pi/2$ khi và chỉ khi $\mathbf{u} \cdot \mathbf{v} = 0$, nên với các vectơ khác $\mathbf{0}$, trực giao nghĩa là “tạo với nhau góc $\pi/2$”. Góc bằng 0 khi $\mathbf{v}$ là một bội dương của $\mathbf{u}$, và bằng $\pi$ khi nó là một bội âm.

::: example ex:angles (Hai góc)
Với $\mathbf{u} = (2, 1)$ và $\mathbf{v} = (1, 3)$: $\mathbf{u} \cdot \mathbf{v} = 5$, $\lVert \mathbf{u} \rVert = \sqrt5$ và $\lVert \mathbf{v} \rVert = \sqrt{10}$, nên $\cos\theta = 5 / \sqrt{50} = 1/\sqrt2$ và $\theta = \pi/4$, tức 45 độ. Với tam giác trên @fig:angle-cosine, $\cos\theta = 7 / \sqrt{170} \approx 0.537$ và $\theta \approx 57.5$ độ.
:::

## Bất đẳng thức tam giác

Cạnh thẳng của một tam giác không bao giờ dài hơn đường đi theo hai cạnh còn lại. Trên @fig:triangle-inequality, đường đi là $\mathbf{u}$ trước rồi đến $\mathbf{v}$, còn cạnh thẳng là $\mathbf{u} + \mathbf{v}$.

::: figure fig:triangle-inequality {fig=a1-triangle-inequality width=0.6}
Bất đẳng thức tam giác: mũi tên $\mathbf{u} + \mathbf{v}$ không bao giờ dài hơn đường đi $\mathbf{u}$ rồi $\mathbf{v}$. Hai độ dài này chỉ bằng nhau khi $\mathbf{u}$ và $\mathbf{v}$ cùng hướng.
:::

::: theorem thm:triangle-inequality (Bất đẳng thức tam giác)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trong $\mathbb{R}^n$. Khi đó $\lVert \mathbf{u} + \mathbf{v} \rVert \leq \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$.
:::

::: proof
Theo @eq:expand-square và @thm:cauchy-schwarz,
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\, \mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2 \leq \lVert \mathbf{u} \rVert^2 + 2 \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2 = \left( \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert \right)^2 . $$
Cả $\lVert \mathbf{u} + \mathbf{v} \rVert$ và $\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$ đều không âm, nên ta có thể lấy căn bậc hai mà vẫn giữ nguyên bất đẳng thức.
:::

::: lean thm:triangle-inequality
:::

Cũng phép khai triển đó cho thêm một đẳng thức, so sánh hai đường chéo của một hình bình hành với các cạnh của nó, như trên @fig:parallelogram-law.

::: proposition prop:parallelogram-law (Đẳng thức hình bình hành)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trong $\mathbb{R}^n$. Khi đó
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 + \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2 . $$
:::

::: proof
Cộng khai triển @eq:expand-square của $\lVert \mathbf{u} + \mathbf{v} \rVert^2$ với khai triển của $\lVert \mathbf{u} - \mathbf{v} \rVert^2$ ở trên. Hai số hạng $2\, \mathbf{u} \cdot \mathbf{v}$ và $-2\, \mathbf{u} \cdot \mathbf{v}$ triệt tiêu nhau.
:::

::: lean prop:parallelogram-law
:::

::: figure fig:parallelogram-law {fig=a1-parallelogram-law width=0.65}
Đẳng thức hình bình hành. Tổng bình phương hai đường chéo $\mathbf{u} + \mathbf{v}$ và $\mathbf{u} - \mathbf{v}$ bằng tổng bình phương bốn cạnh.
:::

::: pitfall
Độ dài của một tổng không phải là tổng các độ dài. Với $\mathbf{u} = (3, 0)$ và $\mathbf{v} = (0, 4)$, ta có $\lVert \mathbf{u} + \mathbf{v} \rVert = 5$, nhưng $\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert = 7$. @exr:triangle-equality-case hỏi khi nào hai số này bằng nhau.
:::

::: pitfall
Công thức của góc đòi hỏi cả hai vectơ đều khác $\mathbf{0}$. Vectơ không không có hướng, và nó không tạo góc với vectơ nào, mặc dù nó trực giao với mọi vectơ.
:::

::: check chk:dot-product
1. Tính $(1, -2, 2) \cdot (3, 0, 4)$ và độ dài của cả hai vectơ.
2. Tìm vectơ đơn vị theo hướng của $(1, -2, 2)$.
3. Tìm góc giữa $(1, 0)$ và $(-1, 1)$.
4. Với giá trị nào của $h$ thì $(h, 2)$ và $(3, -6)$ trực giao?
:::
