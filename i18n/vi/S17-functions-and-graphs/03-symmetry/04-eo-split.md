---
title: "Mọi hàm số có một phần chẵn và một phần lẻ"
source: content/S17-functions-and-graphs/03-symmetry/04-eo-split.md
source_hash: "1541372d"
translator: agent
reviewed_by: ""
---

Đa thức $x^3 + x^2 - 2x + 1$ không chẵn cũng không lẻ. Nhưng nó tách thành hai phần một cách tự nhiên: các hạng tử có số mũ chẵn, $x^2 + 1$, và các hạng tử có số mũ lẻ, $x^3 - 2x$. Phần thứ nhất là chẵn và phần thứ hai là lẻ. Trong mục này, ta chỉ ra rằng mọi hàm số có tập xác định đối xứng đều tách được theo cách này, kể cả khi nó không có hạng tử nào để phân loại.

## Tìm các phần

Giả sử $f = E + O$, với $E$ chẵn và $O$ lẻ. Khi đó với mọi $x$ thuộc tập xác định
$$ f(x) = E(x) + O(x), \qquad f(-x) = E(x) - O(x). $$
Cộng hai phương trình rồi chia cho 2, sau đó trừ chúng rồi chia cho 2. Ta được
$$ E(x) = \frac{f(x) + f(-x)}{2}, \qquad O(x) = \frac{f(x) - f(-x)}{2}. $$
Vậy nếu các phần tồn tại, chúng được cho bởi các công thức này. Bây giờ ta kiểm tra rằng các công thức này luôn dùng được.

::: theorem thm:eo-split (Phần chẵn và phần lẻ)
Cho $f$ là một hàm số có tập xác định đối xứng $D$. Đặt
$$ E(x) = \frac{f(x) + f(-x)}{2}, \qquad O(x) = \frac{f(x) - f(-x)}{2} $$
với $x$ thuộc $D$. Khi đó $E$ chẵn, $O$ lẻ, và $f = E + O$. Đây là các hàm số duy nhất có ba tính chất này.
:::

::: proof
Các hàm số $E$ và $O$ xác định trên $D$, vì $D$ đối xứng. Với $x$ thuộc $D$,
$$ E(-x) = \frac{f(-x) + f(x)}{2} = E(x), \qquad O(-x) = \frac{f(-x) - f(x)}{2} = -O(x). $$
Vậy $E$ chẵn và $O$ lẻ. Ngoài ra $E(x) + O(x) = \frac{2f(x)}{2} = f(x)$.

Cho $E_1$ chẵn và $O_1$ lẻ, với $f = E_1 + O_1$. Phép tính trước định lí cho thấy $E_1(x) = \frac{f(x) + f(-x)}{2} = E(x)$ và $O_1(x) = O(x)$ với mọi $x$. Vậy $E_1 = E$ và $O_1 = O$.
:::

Hàm số $E$ là **phần chẵn** của $f$, và $O$ là **phần lẻ**. Phần chẵn là trung bình cộng của $f$ và ảnh của nó qua trục $y$. Phần lẻ là một nửa hiệu của chúng.

::: example ex:eo-split-poly
Cho $f(x) = x^3 + x^2 - 2x + 1$. Khi đó $f(-x) = -x^3 + x^2 + 2x + 1$, và
$$ E(x) = \frac{2x^2 + 2}{2} = x^2 + 1, \qquad O(x) = \frac{2x^3 - 4x}{2} = x^3 - 2x. $$
Các công thức phân loại các hạng tử theo tính chẵn lẻ của số mũ. @fig:eo-split cho thấy $f$ và hai phần của nó. Tại mọi $x$, độ cao của $f$ là tổng của hai độ cao còn lại. Chẳng hạn, tại $x = 2$ ta được $E(2) = 5$, $O(2) = 4$ và $f(2) = 9$.
:::

::: figure fig:eo-split {fig=s17-eo-split width=0.8}
Hàm số $y = x^3 + x^2 - 2x + 1$ (nét liền), phần chẵn $y = x^2 + 1$ của nó (nét đứt) và phần lẻ $y = x^3 - 2x$ của nó (nét chấm). Phía trên mọi $x$, độ cao của đường cong nét liền là tổng của hai độ cao còn lại.
:::

## Hàm số không có hạng tử

Với một phân thức, ta không thể phân loại các hạng tử, nhưng các công thức vẫn dùng được.

::: example ex:eo-split-fraction
Cho $f(x) = \frac{1}{1 - x}$ trên tập xác định đối xứng $(-1, 1)$. Khi đó
$$ E(x) = \frac12\left(\frac{1}{1 - x} + \frac{1}{1 + x}\right) = \frac12 \cdot \frac{(1 + x) + (1 - x)}{1 - x^2} = \frac{1}{1 - x^2}, $$
$$ O(x) = \frac12\left(\frac{1}{1 - x} - \frac{1}{1 + x}\right) = \frac12 \cdot \frac{(1 + x) - (1 - x)}{1 - x^2} = \frac{x}{1 - x^2}. $$
Kiểm tra: $\frac{1}{1 - x^2} + \frac{x}{1 - x^2} = \frac{1 + x}{(1 - x)(1 + x)} = \frac{1}{1 - x}$. Phần chẵn là chẵn và phần lẻ là lẻ, theo các quy tắc của @prop:eo-rules.
:::

::: example ex:eo-split-shift
Cho $f(x) = (x + 1)^2$. Khi đó $f(x) = x^2 + 2x + 1$. Phần chẵn là $x^2 + 1$ và phần lẻ là $2x$. Vậy parabol đã dịch chuyển là parabol $x^2 + 1$ cộng với một đường thẳng đi qua gốc tọa độ.
:::

::: example ex:eo-split-even
Nếu $f$ chẵn, thì $f(-x) = f(x)$, nên phần chẵn của nó là $f$ và phần lẻ của nó là 0. Nếu $f$ lẻ, phần chẵn của nó là 0 và phần lẻ của nó là $f$. Vậy $f$ chẵn khi và chỉ khi phần lẻ của nó là hàm số không.
:::

Cách tách này cũng dùng được cho các hàm số mũ của S18, có tập xác định là $\mathbb{R}$. Chẳng hạn, phần chẵn của $2^x$ là $\frac{2^x + 2^{-x}}{2}$, và phần lẻ của nó là $\frac{2^x - 2^{-x}}{2}$.

::: pitfall pit:eo-split-domain (Cách tách cần một tập xác định đối xứng)
Hàm số $\sqrt x$ không có phần chẵn và không có phần lẻ, vì $\sqrt{-x}$ không xác định với $x > 0$. Trước khi dùng các công thức, hãy kiểm tra rằng tập xác định là đối xứng.
:::

::: check chk:eo-split
1. Tìm phần chẵn và phần lẻ của $f(x) = 2x^4 - x^3 + 5x - 3$.
2. Tìm phần chẵn và phần lẻ của $f(x) = (x - 2)^2$.
3. Hàm số $f$ có $f(3) = 10$ và $f(-3) = 4$. Tìm $E(3)$, $O(3)$, $E(-3)$ và $O(-3)$.
4. Chứng tỏ rằng phần lẻ của $f(x) = \frac{1}{x + 2}$ trên tập xác định $(-2, 2)$ là $\frac{-x}{4 - x^2}$.
:::
