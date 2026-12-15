---
title: "Ghép các phần lại"
source: content/S5-fractions/05-same-denominator/01-joining-parts.md
source_hash: "a8c1a82d"
translator: agent
reviewed_by: ""
---

Ta hãy nhìn lại hàng rào của Ben. Mỗi tấm ván là $\frac{1}{7}$ hàng rào. Thứ Bảy Ben sơn 2 phần bảy. Chủ Nhật bạn ấy sơn 3 phần bảy. Tất cả, bạn ấy sơn 2 phần bảy và 3 phần bảy, và chúng được 5 phần bảy. Vậy phần đã sơn là $\frac{5}{7}$ hàng rào. Lan đúng.

Ta có thể biểu diễn phép cộng bằng các dải giấy, như ở @fig:same-join. Dải giấy ở trên cho thấy $\frac{2}{7}$. Dải giấy ở giữa cho thấy $\frac{3}{7}$. Ở dải giấy bên dưới, ta ghép các phần lại với nhau.

::: figure fig:same-join {fig=s5-same-join width=0.95}
Ba dải giấy cùng độ dài, mỗi dải được cắt thành 7 phần bằng nhau. Dải giấy ở trên cho thấy $\frac{2}{7}$ (tô màu) và dải giấy ở giữa cho thấy $\frac{3}{7}$ (gạch chéo). Dải giấy bên dưới cho thấy cả hai cùng nhau: $\frac{5}{7}$.
:::

Ta viết
$$\frac{2}{7} + \frac{3}{7} = \frac{5}{7}.$$

Các phân số có cùng mẫu số được gọi là **phân số cùng mẫu số**. Ví dụ, $\frac{2}{7}$, $\frac{3}{7}$ và $\frac{5}{7}$ là các phân số cùng mẫu số, vì chúng đều là phần bảy. Các phân số $\frac{2}{7}$ và $\frac{2}{5}$ không phải là phân số cùng mẫu số.

::: proposition prop:same-add (Cộng các phân số cùng mẫu số)
Để cộng hai phân số cùng mẫu số, hãy cộng các tử số và giữ nguyên mẫu số. Ví dụ, $\frac{2}{7} + \frac{3}{7} = \frac{2 + 3}{7} = \frac{5}{7}$.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn @fig:same-join. Mỗi phần của mỗi dải giấy là $\frac{1}{7}$ dải giấy. Tử số của $\frac{2}{7}$ đếm 2 phần như vậy, và tử số của $\frac{3}{7}$ đếm 3 phần. Khi ta ghép các phần lại với nhau, ta đếm được $2 + 3 = 5$ phần. Các phần không thay đổi cỡ khi ta ghép chúng lại. Mỗi phần vẫn là một phần bảy. Vậy tổng là 5 phần bảy. Mẫu số cho biết cỡ của các phần, và cỡ đó giữ nguyên.
:::

## Vì sao mẫu số không thay đổi

Hãy nói phép cộng bằng lời: “2 phần bảy và 3 phần bảy được 5 phần bảy.” Nghe giống như “2 con mèo và 3 con mèo được 5 con mèo”. Chữ “phần bảy” là một cái tên, như “con mèo” là một cái tên. Ta đếm những vật có cùng tên, và cái tên giữ nguyên.

Bây giờ hãy nhìn câu trả lời của Kim, $\frac{5}{14}$. Một phần mười bốn là một nửa của một phần bảy, nên nó là một phần nhỏ hơn. @fig:same-not-fourteenths cho thấy $\frac{5}{7}$ và $\frac{5}{14}$ trên hai dải giấy cùng độ dài.

::: figure fig:same-not-fourteenths {fig=s5-same-not-fourteenths width=0.95}
Hai dải giấy cùng độ dài. Dải giấy ở trên cho thấy $\frac{5}{7}$ và dải giấy ở dưới cho thấy $\frac{5}{14}$. Đường nét đứt đánh dấu một nửa của mỗi dải giấy.
:::

Phần đã sơn của hàng rào nhiều hơn một nửa hàng rào. Nhưng $\frac{5}{14}$ nhỏ hơn một nửa, vì hai lần 5 là 10, và 10 nhỏ hơn 14. Vậy $\frac{5}{14}$ không thể là câu trả lời. Tổng của Kim còn nhỏ hơn cả $\frac{3}{7}$, phần Ben sơn vào Chủ Nhật. Tổng của hai lượng phải lớn hơn mỗi lượng.

::: pitfall pit:same-add-denominators (Đừng cộng các mẫu số)
$\frac{2}{7} + \frac{3}{7}$ không phải là $\frac{5}{14}$. Mẫu số cho biết cỡ của các phần. Khi ta ghép các phần, ta được nhiều phần hơn có cùng cỡ, nên mẫu số vẫn là 7. Hãy kiểm tra câu trả lời: tổng phải lớn hơn mỗi phân số trong hai phân số.
:::

::: example ex:same-pizza-slices (Các miếng bánh pizza)
Một cái bánh pizza được cắt thành 8 miếng bằng nhau. Lan ăn 3 miếng và Ben ăn 2 miếng. Cả hai bạn ăn bao nhiêu phần cái bánh pizza? Lan ăn $\frac{3}{8}$ và Ben ăn $\frac{2}{8}$. Cả hai bạn ăn
$$\frac{3}{8} + \frac{2}{8} = \frac{5}{8}$$
cái bánh pizza. Bằng lời: 3 phần tám và 2 phần tám được 5 phần tám.
:::

::: example ex:same-three-fractions (Ba phân số)
Tính $\frac{1}{10} + \frac{4}{10} + \frac{2}{10}$. Cả ba đều là phần mười, nên ta cộng các tử số: $1 + 4 + 2 = 7$. Tổng là $\frac{7}{10}$.
:::

::: example ex:same-unit-fractions (Phân số đơn vị)
Một phân số đơn vị là một phần. Cộng các phân số đơn vị cùng mẫu số là đếm: $\frac{1}{5} + \frac{1}{5} + \frac{1}{5} = \frac{3}{5}$. Cũng như vậy, $\frac{3}{5}$ là 3 phần một phần năm, và $\frac{4}{9}$ là 4 phần một phần chín.
:::

::: check chk:same-joining-parts
1. Tính $\frac{1}{6} + \frac{4}{6}$.
2. Ben nói $\frac{3}{10} + \frac{4}{10} = \frac{7}{20}$. Làm sao bạn thấy được điều này không thể đúng?
3. Những phân số nào sau đây là phân số cùng mẫu số: $\frac{2}{9}$, $\frac{2}{3}$, $\frac{5}{9}$, $\frac{9}{5}$?
:::
