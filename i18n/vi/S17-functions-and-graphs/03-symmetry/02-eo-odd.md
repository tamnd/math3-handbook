---
title: "Hàm số lẻ"
source: content/S17-functions-and-graphs/03-symmetry/02-eo-odd.md
source_hash: "db84d756"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = x^3$ không đối xứng qua trục $y$: nó nằm phía dưới trục ở bên trái và phía trên trục ở bên phải. Nó có một tính đối xứng khác. Các điểm $(2, 8)$ và $(-2, -8)$ nằm trên nó, và gốc tọa độ là trung điểm của đoạn thẳng nối chúng. Hãy quay đồ thị nửa vòng quanh gốc tọa độ, và nó rơi đúng lên chính nó. Lý do là quy tắc $(-x)^3 = -x^3$.

## Định nghĩa

::: definition def:eo-odd (Hàm số lẻ)
Cho $f$ là một hàm số có tập xác định đối xứng $D$. Khi đó $f$ là lẻ khi $f(-x) = -f(x)$ với mọi $x$ thuộc $D$.
:::

Các hàm số loại này là các **hàm số lẻ**. Các hàm số $x$, $x^3$, $x^5$, $\frac1x$ và $\frac{1}{x^3}$ là lẻ. Chẳng hạn, $\frac{1}{-x} = -\frac1x$ với mọi $x \ne 0$. Hàm số $mx$ là lẻ với mọi số $m$, nên mọi đường thẳng đi qua gốc tọa độ là đồ thị của một hàm số lẻ, trừ đường thẳng đứng.

## Đồ thị của một hàm số lẻ

Phép quay nửa vòng quanh gốc tọa độ biến $(p, q)$ thành $(-p, -q)$. Một tập điểm là đối xứng qua gốc tọa độ khi phép quay nửa vòng biến tập đó thành chính nó.

::: theorem thm:eo-odd-graph (Đồ thị của một hàm số lẻ)
Cho $f$ là một hàm số có tập xác định đối xứng. Khi đó $f$ là lẻ khi và chỉ khi đồ thị của nó đối xứng qua gốc tọa độ: với mọi điểm $(p, q)$ của đồ thị, điểm $(-p, -q)$ cũng nằm trên đồ thị.
:::

::: proof
Cho $f$ là lẻ, và lấy $(p, q)$ trên đồ thị, nên $q = f(p)$. Số $-p$ thuộc tập xác định, và $f(-p) = -f(p) = -q$. Vậy $(-p, -q)$ nằm trên đồ thị.

Bây giờ cho đồ thị có tính chất đó, và lấy $x$ thuộc tập xác định. Điểm $(x, f(x))$ nằm trên đồ thị, nên $(-x, -f(x))$ cũng nằm trên đồ thị. Điểm của đồ thị nằm phía trên $-x$ có độ cao $f(-x)$. Vậy $f(-x) = -f(x)$, và $f$ là lẻ.
:::

Theo ngôn ngữ của Chương 2, $f$ là lẻ khi và chỉ khi $-f(-x) = f(x)$, tức là khi ảnh của đồ thị qua phép quay nửa vòng chính là đồ thị đó.

::: example ex:eo-cubic
Cho $f(x) = x^3 - 3x$. Khi đó $f(-x) = -x^3 + 3x = -(x^3 - 3x) = -f(x)$. Vậy $f$ là lẻ. @fig:eo-odd cho thấy đồ thị. Điểm $(1, -2)$ nằm trên nó, nên $(-1, 2)$ cũng nằm trên nó. Các nghiệm là $0$ và $\pm\sqrt3$, từ $x(x^2 - 3) = 0$. Đồ thị có một điểm cao ở bên trái trục và một điểm thấp ở bên phải, và phép quay nửa vòng đổi chỗ chúng cho nhau.
:::

::: figure fig:eo-odd {fig=s17-eo-odd width=0.8}
Hàm số lẻ $y = x^3 - 3x$. Phép quay nửa vòng quanh gốc tọa độ biến đồ thị thành chính nó. Các điểm $(1, -2)$ và $(-1, 2)$ là một cặp, và gốc tọa độ là trung điểm của đoạn thẳng nối chúng.
:::

## Một hàm số lẻ xác định tại 0 đi qua gốc tọa độ

::: proposition prop:eo-odd-zero (Giá trị tại không)
Cho $f$ là lẻ, và 0 thuộc tập xác định của nó. Khi đó $f(0) = 0$.
:::

::: proof
Đặt $x = 0$ vào $f(-x) = -f(x)$. Ta được $f(0) = -f(0)$, nên $2f(0) = 0$, và $f(0) = 0$.
:::

Mệnh đề cho ta một cách kiểm tra nhanh. Hàm số $x^3 + 1$ có giá trị 1 tại 0, nên nó không lẻ. Hàm số $\frac1x$ là lẻ, và đồ thị của nó không đi qua gốc tọa độ, nhưng 0 không thuộc tập xác định của nó. @fig:eo-reciprocal cho thấy cả hai.

::: figure fig:eo-reciprocal {fig=s17-eo-reciprocal width=1}
(a) Hàm số lẻ $y = \frac1x$: hai nhánh của nó là ảnh của nhau qua phép quay nửa vòng. (b) Hàm số $y = x^3 + 1$ không lẻ: nó đi qua $(0, 1)$, và ảnh của đồ thị qua phép quay nửa vòng (nét đứt) là một đường cong khác.
:::

::: example ex:eo-range-odd
Một hàm số lẻ nhận giá trị $-q$ mỗi khi nó nhận giá trị $q$. Vậy tập giá trị của một hàm số lẻ là một tập đối xứng. Trong Chương 1, ta đã thấy tập giá trị của $\frac{x}{x^2 + 1}$ là $\left[-\frac12, \frac12\right]$ (@prop:dom-range-discriminant). Hàm số này là lẻ: $\frac{-x}{(-x)^2 + 1} = -\frac{x}{x^2 + 1}$. Vậy tính đối xứng của tập giá trị không phải là ngẫu nhiên.
:::

## Chẵn, lẻ hay không chẵn không lẻ

Hầu hết các hàm số không chẵn cũng không lẻ. Hàm số $x^2 + x$ có $f(1) = 2$ và $f(-1) = 0$. Khi đó $f(-1) \ne f(1)$, nên nó không chẵn, và $f(-1) \ne -f(1)$, nên nó không lẻ. Chỉ có một hàm số vừa chẵn vừa lẻ.

::: proposition prop:eo-both (Vừa chẵn vừa lẻ)
Cho $f$ có tập xác định đối xứng $D$. Nếu $f$ vừa chẵn vừa lẻ, thì $f(x) = 0$ với mọi $x$ thuộc $D$.
:::

::: proof
Với $x$ thuộc $D$, tính chẵn cho $f(-x) = f(x)$, và tính lẻ cho $f(-x) = -f(x)$. Vậy $f(x) = -f(x)$, và $f(x) = 0$.
:::

::: pitfall pit:eo-not-opposite (Không chẵn không có nghĩa là lẻ)
Các từ này đến từ các con số, ở đó mọi số nguyên đều chẵn hoặc lẻ. Với hàm số, điều này không còn đúng: $x^2 + x$ không chẵn cũng không lẻ. Để chỉ ra một hàm số là lẻ, hãy chứng minh $f(-x) = -f(x)$. Đừng lập luận rằng nó không chẵn.
:::

::: check chk:eo-odd
1. Những hàm số nào sau đây là lẻ trên tập xác định tự nhiên của chúng: $5x^3 - x$, $x^3 + x^2$, $\frac{x}{x^2 - 4}$, $x^3 - 2$, $\frac{1}{x}$?
2. Một hàm số lẻ $f$ có $f(3) = 4$. Tìm $f(-3)$. Nếu 0 thuộc tập xác định, $f(0)$ bằng bao nhiêu?
3. Đồ thị của một hàm số lẻ đi qua $(-2, 5)$. Cho biết thêm một điểm của đồ thị.
4. Hãy quyết định $f(x) = x|x|$ là chẵn, lẻ hay không chẵn không lẻ.
:::
