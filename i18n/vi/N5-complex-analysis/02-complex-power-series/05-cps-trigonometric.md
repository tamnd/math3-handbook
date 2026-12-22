---
title: Sin, côsin và các hàm liên quan
source: content/N5-complex-analysis/02-complex-power-series/05-cps-trigonometric.md
source_hash: "dfa23dbc"
translator: agent
reviewed_by: ""
---

Các chuỗi của sin và côsin trong N1 có bán kính vô hạn, nên chúng xác định các hàm trên toàn mặt phẳng.

::: definition def:cps-sin-cos (Sin và côsin phức)
**Sin phức** và **côsin phức** là các hàm trên $\mathbb{C}$ với
$$ \sin z = \sum_{k=0}^{\infty} \frac{(-1)^k z^{2k+1}}{(2k + 1)!} , \qquad \cos z = \sum_{k=0}^{\infty} \frac{(-1)^k z^{2k}}{(2k)!} . $$ {#eq:cps-sin-cos}
Sin và côsin hyperbolic phức là $\sinh z = (e^z - e^{-z})/2$ và $\cosh z = (e^z + e^{-z})/2$.
:::

::: lean def:cps-sin-cos
:::

Các chuỗi trong @eq:cps-sin-cos là các phần bậc lẻ và bậc chẵn của chuỗi của $e^{iz}$, như trong chứng minh của @prop:cps-euler-formula, nhưng giờ với $z$ phức. Vậy
$$ e^{iz} = \cos z + i \sin z , \qquad \cos z = \frac{e^{iz} + e^{-iz}}{2} , \qquad \sin z = \frac{e^{iz} - e^{-iz}}{2i} $$ {#eq:cps-sin-cos-exp}
với mọi số phức $z$. Hàm côsin là hàm chẵn và hàm sin là hàm lẻ. Lấy đạo hàm từng số hạng cho $\sin' = \cos$ và $\cos' = -\sin$, nên cả hai hàm đều chỉnh hình trên $\mathbb{C}$. Các công thức @eq:cps-sin-cos-exp cũng cho thấy $\cos(iz) = \cosh z$ và $\sin(iz) = i \sinh z$.

## Các đẳng thức vẫn đúng

Mỗi đẳng thức giữa sin, côsin và hàm mũ mà N1 đã chứng minh cho số thực đều đúng cho số phức. Các công thức @eq:cps-sin-cos-exp và quy tắc cộng của hàm mũ cho
$$ \cos^2 z + \sin^2 z = \frac{(e^{iz} + e^{-iz})^2 - (e^{iz} - e^{-iz})^2}{4} = \frac{4 e^{iz} e^{-iz}}{4} = 1 , $$
và tương tự
$$ \sin(z + w) = \sin z \cos w + \cos z \sin w , \qquad \cos(z + w) = \cos z \cos w - \sin z \sin w . $$ {#eq:cps-addition}
Chu kỳ $2\pi i$ của hàm mũ cho chu kỳ $2\pi$ của $\sin z$ và $\cos z$, vì $e^{i(z + 2\pi)} = e^{iz} e^{2\pi i} = e^{iz}$.

## Phần thực và phần ảo

Các công thức cộng @eq:cps-addition với $z = x$ và $w = iy$ cho phần thực và phần ảo:
$$ \sin(x + iy) = \sin x \cosh y + i \cos x \sinh y , \qquad \cos(x + iy) = \cos x \cosh y - i \sin x \sinh y . $$ {#eq:cps-sin-parts}
Với $\cosh^2 y = 1 + \sinh^2 y$ và $\sin^2 x + \cos^2 x = 1$, các môđun là
$$ |\sin(x + iy)|^2 = \sin^2 x + \sinh^2 y , \qquad |\cos(x + iy)|^2 = \cos^2 x + \sinh^2 y . $$ {#eq:cps-sin-modulus}
Trên đường thẳng thực, cả hai hàm đều bị chặn bởi $1$. Trong mặt phẳng chúng hoàn toàn không bị chặn: trên trục ảo $|\sin(iy)| = |\sinh y|$, đại lượng này tăng như $e^{|y|}/2$, và tổng quát $|\sin z| \le \cosh(\operatorname{Im} z)$. Chương 4 chứng minh rằng một hàm chỉnh hình bị chặn trên $\mathbb{C}$ là hàm hằng, nên điều này buộc phải xảy ra.

@fig:cps-sin-rectangle cho thấy ảnh của một hình chữ nhật qua hàm sin. Theo @eq:cps-sin-parts, một đường nằm ngang $y = b > 0$ đi tới nửa trên của elip có các bán trục $\cosh b$ và $\sinh b$, với các tiêu điểm $\pm 1$.

::: figure fig:cps-sin-rectangle {fig=n5-cps-sin-rectangle width=0.8}
(a) Hình chữ nhật $-\pi/2 \le x \le \pi/2$, $0 \le y \le 1$ với một lưới. (b) Ảnh của nó qua $\sin z$, nửa trên của elip có các bán trục $\cosh 1 = 1.543$ và $\sinh 1 = 1.175$. Các đường lưới nằm ngang đi tới các nửa elip với các tiêu điểm $\pm 1$, và các đường thẳng đứng đi tới các cung hypebol có cùng các tiêu điểm.
:::

## Các không điểm

::: proposition prop:cps-trig-zeros (Các không điểm của sin và côsin là số thực)
Các không điểm của $\sin z$ trong $\mathbb{C}$ là các số $k\pi$, và các không điểm của $\cos z$ là các số $\pi/2 + k\pi$, với $k$ nguyên.
:::

::: proof
Theo @eq:cps-sin-modulus, $\sin(x + iy) = 0$ nghĩa là $\sin^2 x + \sinh^2 y = 0$. Cả hai số hạng đều $\ge 0$, nên $\sinh y = 0$ và $\sin x = 0$. Đẳng thức đầu cho $y = 0$, và đẳng thức sau cho $x = k\pi$ theo @prop:elem-periodic. Hàm côsin có $\cos z = \sin(\pi/2 - z)$ theo @eq:cps-addition, nên các không điểm của nó là các số $\pi/2 - k\pi$.
:::

::: lean prop:cps-trig-zeros
:::

## Hàm tang và các hàm hyperbolic

Hàm tang $\tan z = \sin z / \cos z$ chỉnh hình ở ngoài các không điểm $\pi/2 + k\pi$ của hàm côsin, với chu kỳ $\pi$. Gần mỗi không điểm của hàm côsin, $|\tan z| \to \infty$; Chương 5 gọi các điểm như vậy là cực điểm. Khi $\operatorname{Im} z \to \infty$, $\tan z \to i$, vì
$$ \tan z = -i \, \frac{e^{2iz} - 1}{e^{2iz} + 1} $$
và $|e^{2iz}| = e^{-2 \operatorname{Im} z} \to 0$. Hàm $\cosh z = \cos(iz)$ có các không điểm $i(\pi/2 + k\pi)$, và $\sinh z$ có các không điểm $ik\pi$.

::: check chk:cps-trigonometric
1. Tính $\cos i$ và $\sin(\pi/2 + i)$ dưới dạng số thực.
2. Chứng tỏ rằng $\sin \bar z = \overline{\sin z}$ với mọi $z$.
3. Tìm mọi $z$ với $\cos z = 3$.
:::
