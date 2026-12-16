---
title: "Số mũ lớn hơn cho lũy thừa lớn hơn"
source: content/S18-exponentials-and-logarithms/03-real-exponents/01-rexp-order.md
source_hash: "6d53bc04"
translator: agent
reviewed_by: ""
---

Trong Chương 2 ta đã cho $b^r$ một nghĩa với mọi cơ số $b > 0$ và mọi số mũ hữu tỉ $r$. Chẳng hạn, $2^{1/2} = \sqrt{2} \approx 1.414$, $2^{2/3} = \sqrt[3]{4} \approx 1.587$ và $2^{3/4} = \sqrt[4]{8} \approx 1.682$. Các số mũ tăng, $\frac{1}{2} < \frac{2}{3} < \frac{3}{4}$, và các lũy thừa cũng tăng. Trong mục này ta chứng minh rằng điều đó luôn xảy ra khi cơ số lớn hơn 1. Quy tắc thứ tự này là công cụ của cả chương.

## Các lũy thừa của 2 theo những bước một phần tư

@fig:rexp-ladder cho thấy các lũy thừa $2^{k/4}$ với $k = -4, -3, \ldots, 8$. Mỗi bước $\frac{1}{4}$ sang phải nhân chiều cao với cùng một số $2^{1/4} \approx 1.189$, vì $2^{(k+1)/4} = 2^{k/4} \cdot 2^{1/4}$ theo các quy tắc về số mũ cho số mũ hữu tỉ. Một hệ số lớn hơn 1 làm cho mỗi cột cao hơn cột đứng trước nó.

::: figure fig:rexp-ladder {fig=s18-rexp-ladder width=0.85}
Các lũy thừa $2^{k/4}$ với $k = -4$ đến $8$, vẽ thành các cột. Mỗi cột bằng $2^{1/4} \approx 1.189$ lần cột bên trái nó. Bốn bước làm chiều cao tăng gấp đôi: các cột tại 0, 1 và 2 có chiều cao 1, 2 và 4.
:::

Hình vẽ gợi ý quy tắc. Chứng minh cần hai bước. Trước hết ta chỉ ra rằng một lũy thừa với số mũ hữu tỉ dương của một cơ số lớn hơn 1 thì lớn hơn 1. Sau đó ta so sánh hai lũy thừa bằng thương của chúng.

::: proposition prop:rexp-above-one (Lũy thừa với số mũ dương của một cơ số lớn hơn 1)
Cho $b > 1$, và cho $q > 0$ là một số hữu tỉ. Khi đó $b^q > 1$.
:::

::: proof
Viết $q = \frac{m}{n}$ với các số tự nhiên $m \ge 1$ và $n \ge 1$, và đặt $c = b^{1/n}$, [[nth-root|căn bậc $n$]] dương của $b$. Giả sử $c \le 1$. Một tích của $n$ thừa số dương, mỗi thừa số không lớn hơn 1, thì không lớn hơn 1, nên $c^n \le 1$. Nhưng $c^n = b > 1$, mâu thuẫn. Vậy $c > 1$. Khi đó $c^m$ là một tích của $m$ thừa số lớn hơn 1, nên $b^q = c^m > 1$.
:::

::: proposition prop:rexp-order (Quy tắc thứ tự cho số mũ hữu tỉ)
Cho $b > 1$, và cho $r < s$ là các số hữu tỉ. Khi đó $b^r < b^s$.
:::

::: proof
Số $s - r$ hữu tỉ và dương, nên $b^{s - r} > 1$ theo @prop:rexp-above-one. Theo quy tắc của tích cho số mũ hữu tỉ, $b^s = b^r \cdot b^{s - r}$. Ở đây $b^r > 0$, và ta nhân nó với một số lớn hơn 1. Vậy $b^s > b^r$.
:::

@fig:rexp-order-proof cho thấy chứng minh bằng một hình vẽ. Để đi từ số mũ $r$ tới số mũ lớn hơn $s$, ta nhân chiều cao với hệ số $b^{s - r}$, một số lớn hơn 1.

::: figure fig:rexp-order-proof {fig=s18-rexp-order-proof width=0.7}
Chứng minh của @prop:rexp-order với $b = 2$, $r = \frac{1}{2}$ và $s = \frac{3}{2}$. Điểm tại $s$ cao gấp $2^{s - r} = 2$ lần điểm tại $r$.
:::

Theo ngôn ngữ của S17, quy tắc này nói rằng hàm số $r \mapsto b^r$ trên các số hữu tỉ là [[increasing-function|đồng biến]] khi $b > 1$.

::: example ex:rexp-order-use
Số nào lớn hơn, $5^{0.7}$ hay $5^{3/4}$? Vì $0.7 = \frac{7}{10} < \frac{3}{4}$ và $5 > 1$, quy tắc thứ tự cho $5^{0.7} < 5^{3/4}$. Ta không phải tính lũy thừa nào cả.
:::

## Cơ số nằm giữa 0 và 1

Với một cơ số $b$ sao cho $0 < b < 1$, thứ tự đảo ngược lại. Các lũy thừa của $\frac{1}{2}$ theo những bước $\frac{1}{4}$ là các cột của @fig:rexp-ladder đọc từ phải sang trái, vì $\left(\frac{1}{2}\right)^r = 2^{-r}$.

::: proposition prop:rexp-order-small (Quy tắc thứ tự cho cơ số nhỏ hơn 1)
Cho $0 < b < 1$, và cho $r < s$ là các số hữu tỉ. Khi đó $b^r > b^s$.
:::

::: proof
Đặt $c = \frac{1}{b}$. Khi đó $c > 1$, và $b^r = c^{-r}$ và $b^s = c^{-s}$ theo các quy tắc về số mũ. Từ $r < s$ ta được $-s < -r$. Theo @prop:rexp-order với cơ số $c$, $c^{-s} < c^{-r}$, tức là $b^s < b^r$.
:::

Với cơ số $b = 1$, mọi lũy thừa đều bằng 1, nên không có thứ tự nào cả. @fig:rexp-two-bases đặt hai trường hợp cạnh nhau.

::: figure fig:rexp-two-bases {fig=s18-rexp-two-bases width=1}
Các điểm $(r, b^r)$ với $r = \frac{k}{4}$ nằm giữa $-2$ và $2$. (a) Với $b = 2$, các điểm đi lên từ trái sang phải. (b) Với $b = \frac{1}{2}$, chúng đi xuống. Mỗi hình là ảnh đối xứng của hình kia qua trục $y$.
:::

::: pitfall pit:rexp-larger-exponent (Số mũ lớn hơn luôn cho lũy thừa lớn hơn)
Lan nói: “$0.5^3$ lớn hơn $0.5^2$, vì 3 lớn hơn 2.” Nhưng $0.5^3 = 0.125$ và $0.5^2 = 0.25$. Quy tắc “số mũ lớn hơn, lũy thừa lớn hơn” cần một cơ số lớn hơn 1. Với một cơ số nằm giữa 0 và 1, số mũ lớn hơn cho lũy thừa nhỏ hơn.
:::

## Lũy thừa bằng nhau thì số mũ bằng nhau

Quy tắc thứ tự có một hệ quả hữu ích. Hai số mũ hữu tỉ khác nhau cho hai lũy thừa khác nhau, miễn là cơ số khác 1.

::: proposition prop:rexp-equal (Lũy thừa bằng nhau, số mũ bằng nhau)
Cho $b > 0$ với $b \ne 1$, và cho $r$ và $s$ là các số hữu tỉ sao cho $b^r = b^s$. Khi đó $r = s$.
:::

::: proof
Giả sử $r \ne s$, chẳng hạn $r < s$. Nếu $b > 1$, thì $b^r < b^s$ theo @prop:rexp-order. Nếu $0 < b < 1$, thì $b^r > b^s$ theo @prop:rexp-order-small. Trong cả hai trường hợp, $b^r \ne b^s$, điều này sai. Vậy $r = s$.
:::

::: example ex:rexp-equal-use
Giải $8^r = 2^{5/2}$ với $r$ hữu tỉ. Vì $8 = 2^3$, vế trái là $2^{3r}$. Theo @prop:rexp-equal, $3r = \frac{5}{2}$, nên $r = \frac{5}{6}$.
:::

::: check chk:rexp-order
1. Không dùng máy tính, hãy sắp xếp các số $3^{0.6}$, $3^{2/3}$ và $3^{0.65}$ từ nhỏ nhất đến lớn nhất.
2. Số nào lớn hơn, $0.8^{1/3}$ hay $0.8^{1/2}$? Hãy nêu lý do.
3. Tìm số hữu tỉ $r$ sao cho $9^r = 3^{-1/2}$.
4. Dùng chứng minh của @prop:rexp-above-one để giải thích vì sao $b^{1/3} > 1$ với mọi $b > 1$.
:::
