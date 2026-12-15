---
title: "Nhiều bất phương trình cùng một lúc"
source: content/S14-linear-functions/11-half-planes/03-hpl-systems.md
source_hash: "ee9999cd"
translator: agent
reviewed_by: ""
---

Những điểm nào thỏa mãn cả ba bất phương trình $y \geq 1$, $y \leq x + 1$ và $x + y \leq 7$ cùng một lúc? Mỗi bất phương trình cho một nửa mặt phẳng đóng. Một điểm thỏa mãn cả ba khi nó nằm trong cả ba nửa mặt phẳng. Vậy các nghiệm là phần chung của các nửa mặt phẳng, một miền của mặt phẳng.

## Miền và các đỉnh của nó

Nhiều bất phương trình phải được thỏa mãn cùng nhau tạo thành một hệ bất phương trình, như nhiều phương trình đã làm trong Chương 6. Phần chung của các nửa mặt phẳng của chúng là miền của hệ. Ở chỗ hai đường biên cắt nhau, miền có thể có một đỉnh. Một đỉnh nằm trên hai đường biên, nên nó là nghiệm của một [[system-of-equations|hệ phương trình]] gồm hai phương trình, và ta tìm nó bằng các phương pháp của Chương 6 đến Chương 8.

::: example ex:hpl-triangle (Một hình tam giác)
Hãy tìm miền của $y \geq 1$, $y \leq x + 1$ và $x + y \leq 7$, và các đỉnh của nó.

Bước 1. Vẽ ba đường biên, bằng nét liền vì cả ba bất phương trình đều có dấu $\leq$ hoặc $\geq$. Miền ở phía trên $y = 1$, phía dưới $y = x + 1$, và phía dưới $x + y = 7$.

Bước 2. Tìm các đỉnh. Các đường thẳng $y = 1$ và $y = x + 1$ cắt nhau tại chỗ $1 = x + 1$, tức tại $(0, 1)$. Các đường thẳng $y = 1$ và $x + y = 7$ cắt nhau tại $(6, 1)$. Với $y = x + 1$ và $x + y = 7$, phương pháp thế cho $x + (x + 1) = 7$, nên $x = 3$ và đỉnh là $(3, 4)$.

Bước 3. Kiểm tra mỗi đỉnh với bất phương trình thứ ba. $(0, 1)$: $0 + 1 \leq 7$. $(6, 1)$: $1 \leq 6 + 1$. $(3, 4)$: $4 \geq 1$. Tất cả đều đúng, nên cả ba điểm đều là đỉnh của miền.

Bước 4. Kiểm tra một điểm ở bên trong, chẳng hạn $(3, 2)$: $2 \geq 1$, $2 \leq 4$ và $5 \leq 7$. Miền là hình tam giác có các đỉnh $(0, 1)$, $(6, 1)$ và $(3, 4)$.
:::

@fig:hpl-triangle cho thấy ba nửa mặt phẳng và phần chung của chúng.

::: figure fig:hpl-triangle {fig=s14-hpl-triangle width=0.6}
Miền của $y \geq 1$, $y \leq x + 1$ và $x + y \leq 7$: hình tam giác được tô màu có các đỉnh $(0, 1)$, $(6, 1)$ và $(3, 4)$. Mỗi cạnh của hình tam giác nằm trên một đường biên.
:::

## Không có chỗ lõm

Hình tam giác không có chỗ lõm: với hai điểm bất kỳ của nó, nó chứa điểm nằm chính giữa hai điểm đó. Điều này đúng với mọi nửa mặt phẳng, và vì vậy đúng với mọi miền của một hệ bất phương trình bậc nhất.

::: proposition prop:hpl-midpoint (Trung điểm nằm trong miền)
Nếu các điểm $(x_1, y_1)$ và $(x_2, y_2)$ là nghiệm của $px + qy \leq r$, thì trung điểm $\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$ của chúng cũng vậy. Điều tương tự đúng với $<$, $\geq$ và $>$. Vậy nếu hai điểm nằm trong miền của một hệ bất phương trình bậc nhất, thì trung điểm của chúng cũng nằm trong miền đó.
:::

::: proof
Tại trung điểm, vế trái là
$$p \times \frac{x_1 + x_2}{2} + q \times \frac{y_1 + y_2}{2} = \frac{(px_1 + qy_1) + (px_2 + qy_2)}{2}.$$
Cả $px_1 + qy_1$ và $px_2 + qy_2$ đều nhiều nhất là $r$, nên tổng của chúng nhiều nhất là $2r$, và một nửa của tổng đó nhiều nhất là $r$. Các chứng minh cho $<$, $\geq$ và $>$ cũng giống như vậy. Nếu hai điểm thỏa mãn mọi bất phương trình của một hệ, thì theo lập luận này, trung điểm cũng thỏa mãn mọi bất phương trình.
:::

Hai góc phần tư của phản ví dụ trong @sec:hpl-above chứa $(1, 1)$ và $(-1, -1)$ nhưng không chứa trung điểm của chúng. Vậy theo @prop:hpl-midpoint, chúng không phải là miền của bất kỳ hệ bất phương trình bậc nhất nào.

::: example ex:hpl-empty (Một phản ví dụ: không có miền nào cả)
Hệ $y > x + 2$ và $y < x - 1$ vô nghiệm. Các đường biên song song với nhau. Nửa mặt phẳng thứ nhất ở phía trên đường thẳng ở trên, và nửa mặt phẳng thứ hai ở phía dưới đường thẳng ở dưới. Một nghiệm sẽ cần $x + 2 < y < x - 1$, nên $x + 2 < x - 1$, tức là $2 < -1$, là sai. Một hệ bất phương trình, cũng như một hệ phương trình, có thể vô nghiệm.
:::

::: pitfall pit:hpl-corner (Một đỉnh trên một đường nét đứt)
Với hệ $x \geq 0$, $y \geq 0$ và $x + y < 4$, Mai liệt kê đỉnh $(4, 0)$ như một nghiệm. Nhưng $4 + 0 < 4$ là sai. Đỉnh này nằm trên đường nét đứt $x + y = 4$, nên nó không thuộc miền. Một đỉnh chỉ là nghiệm khi nó nằm trên các đường nét liền.
:::

::: check chk:hpl-systems
1. $(2, 2)$ có phải là nghiệm của hệ $y \geq 1$, $y \leq x + 1$, $x + y \leq 7$ không? Còn $(5, 3)$ thì sao?
2. Hãy tìm các đỉnh của miền của $x \geq 0$, $y \geq 0$ và $x + 2y \leq 8$.
3. Hệ $y \geq 2x + 1$, $y \leq 2x - 3$ có nghiệm không? Hãy giải thích.
4. Các điểm $(1, 4)$ và $(5, 0)$ là nghiệm của $x + y \leq 5$. Không cần tính toán, trung điểm của chúng có phải là một nghiệm không? Hãy kiểm tra.
:::
