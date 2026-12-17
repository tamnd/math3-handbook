---
title: "Mọi thứ từ tang của góc chia đôi"
source: content/S19-trigonometry/10-double-half-angles/04-dha-tangent-half.md
source_hash: "56fe7771"
translator: agent
reviewed_by: ""
---

Sin và côsin của một góc gắn với nhau bởi $\sin^2 x + \cos^2 x = 1$, và để tìm cái này từ cái kia ta phải lấy căn bậc hai. Trong mục này ta viết cả hai bằng một số $t$, không có căn bậc hai. Sau đó ta dùng điều này để tìm mọi tam giác vuông có các cạnh là số tự nhiên.

## Sin và côsin là phân thức theo $t$

::: theorem thm:dha-t (Sin và côsin từ $t$)
Cho $x$ là một góc với $\cos\frac{x}{2} \ne 0$, và đặt $t = \tan\frac{x}{2}$. Khi đó
$$ \sin x = \frac{2t}{1 + t^2} , \qquad \cos x = \frac{1 - t^2}{1 + t^2} , $$ {#eq:dha-t}
và nếu thêm $\cos x \ne 0$ thì $\tan x = \frac{2t}{1 - t^2}$.
:::

::: proof
Đặt $b = \frac{x}{2}$. Theo @eq:dha-double, và vì $\cos^2 b + \sin^2 b = 1$,
$$ \sin x = \frac{2\sin b \cos b}{\cos^2 b + \sin^2 b} , \qquad \cos x = \frac{\cos^2 b - \sin^2 b}{\cos^2 b + \sin^2 b} . $$
Chia cả tử và mẫu của mỗi phân thức cho $\cos^2 b$, vốn khác 0. Khi đó $\frac{\sin b}{\cos b} = t$ cho hai công thức. Công thức của $\tan x$ chính là @eq:dha-tan-double với $a = b$.
:::

Đây là các **công thức theo tang của góc chia đôi**. Các góc $x$ có $\cos\frac{x}{2} = 0$ là các bội lẻ của $\pi$, chẳng hạn $\pi$ và $-\pi$. Với mọi góc khác, ba hàm số của $x$ là các phân thức có tử và mẫu là đa thức theo $t$. Chương 12 dùng điều này để biến một số phương trình lượng giác thành phương trình theo $t$.

::: example ex:dha-t-2 (Từ $t$ tới ba hàm số)
Cho $\tan\frac{x}{2} = 2$. Khi đó
$$ \sin x = \frac{4}{5} , \qquad \cos x = \frac{1 - 4}{5} = -\frac35 , \qquad \tan x = \frac{4}{1 - 4} = -\frac43 . $$
Không cần căn bậc hai nào, và không phải chọn dấu nào.
:::

::: pitfall pit:dha-lost-pi (Góc mà $t$ bỏ sót)
Giá trị $t = \tan\frac{x}{2}$ không tồn tại khi $x = \pi$. Vậy một phương pháp làm việc với $t$ không thể tìm ra nghiệm $x = \pi$ của một phương trình. Ví dụ, $\sin x + \cos x = -1$ trở thành $2t + 1 - t^2 = -1 - t^2$, nên $t = -1$ và $x = -\frac{\pi}{2}$. Nhưng $x = \pi$ cũng là một nghiệm. Hãy luôn thử riêng $x = \pi$.
:::

## Các điểm của đường tròn có tọa độ hữu tỉ

Điểm $\left(\frac35, \frac45\right)$ nằm trên đường tròn đơn vị, vì $\frac{9}{25} + \frac{16}{25} = 1$. Cả hai tọa độ của nó đều là phân số. Bây giờ ta tìm tất cả những điểm như vậy. Ý tưởng nằm ở @fig:dha-rational: vẽ các đường thẳng qua điểm $A = (-1, 0)$ với hệ số góc là phân số.

::: figure fig:dha-rational {fig=s19-dha-rational width=0.7}
Các đường thẳng qua $A = (-1, 0)$ với hệ số góc $t = \frac13$, $\frac12$ và $\frac23$ cắt đường tròn đơn vị thêm một lần nữa tại các điểm có tọa độ là phân số.
:::

::: proposition prop:dha-rational-points (Các điểm hữu tỉ của đường tròn đơn vị)
Với mọi số hữu tỉ $t$, điểm
$$ P_t = \left( \frac{1 - t^2}{1 + t^2} , \frac{2t}{1 + t^2} \right) $$
nằm trên đường tròn đơn vị, và các tọa độ của nó là số hữu tỉ. Mọi điểm của đường tròn đơn vị có tọa độ hữu tỉ, khác $A = (-1, 0)$, đều là $P_t$ với một số hữu tỉ $t$.
:::

::: proof
Các tọa độ của $P_t$ là thương của các số hữu tỉ, nên chúng hữu tỉ. Điểm này nằm trên đường tròn, vì $\left(1 - t^2\right)^2 + (2t)^2 = 1 + 2t^2 + t^4 = \left(1 + t^2\right)^2$.

Bây giờ cho $(x, y)$ là một điểm của đường tròn có tọa độ hữu tỉ, khác $A$. Khi đó $x \ne -1$, vì $A$ là điểm duy nhất của đường tròn có $x = -1$. Đặt $t = \frac{y}{x + 1}$, một số hữu tỉ. Khi đó $y = t(x + 1)$, và $x^2 + y^2 = 1$ trở thành $x^2 + t^2(x + 1)^2 = 1$. Chuyển số 1 sang vế trái và phân tích thành nhân tử:
$$ (x + 1)\left( \left(1 + t^2\right)x - \left(1 - t^2\right) \right) = 0 . $$
Nhân tử thứ nhất khác 0, nên $x = \frac{1 - t^2}{1 + t^2}$, và khi đó $y = t(x + 1) = \frac{2t}{1 + t^2}$. Vậy $(x, y) = P_t$.
:::

Chứng minh đã tìm $t$ như là hệ số góc của đường thẳng $AP$. Theo @fig:dha-half, hệ số góc này bằng $\tan\frac{x}{2}$ khi $P$ là điểm của góc $x$. Cho $x$ là một góc không phải bội lẻ của $\pi$. Khi đó @prop:dha-rational-points nói rằng $\cos x$ và $\sin x$ cùng hữu tỉ khi và chỉ khi $\tan\frac{x}{2}$ hữu tỉ. Đó là @thm:dha-t được đọc trên đường tròn.

## Bộ ba Pythagore

Một bộ ba Pythagore (@def:pyth-triple) là một dãy số tự nhiên $a$, $b$, $c$ với $a^2 + b^2 = c^2$. Chia cho $c^2$: khi đó $\left(\frac{a}{c}, \frac{b}{c}\right)$ là một điểm của đường tròn đơn vị có tọa độ hữu tỉ. Vậy các bộ ba và các điểm hữu tỉ là hai dạng của cùng một thứ.

::: example ex:dha-triples (Bộ ba từ phân số)
Cho $m$ và $n$ là các số tự nhiên với $0 < n < m$, và lấy $t = \frac{n}{m}$. Nhân cả tử và mẫu của hai tọa độ của $P_t$ với $m^2$:
$$ P_t = \left( \frac{m^2 - n^2}{m^2 + n^2} , \frac{2mn}{m^2 + n^2} \right) , \qquad \text{nên} \qquad \left(m^2 - n^2\right)^2 + (2mn)^2 = \left(m^2 + n^2\right)^2 . $$
Vậy $m^2 - n^2$, $2mn$, $m^2 + n^2$ là một bộ ba Pythagore với mọi $m$ và $n$ như vậy:

| $m$, $n$ | 2, 1 | 3, 2 | 4, 1 | 4, 3 | 5, 2 | 5, 4 |
| --- | --- | --- | --- | --- | --- | --- |
| bộ ba | 3, 4, 5 | 5, 12, 13 | 15, 8, 17 | 7, 24, 25 | 21, 20, 29 | 9, 40, 41 |

Bộ ba 8, 15, 17 của S12 xuất hiện ở đây với hai cạnh góc vuông theo thứ tự ngược lại.
:::

Mọi bộ ba $a$, $b$, $c$ cho một điểm hữu tỉ $\left(\frac{a}{c}, \frac{b}{c}\right)$ trong góc phần tư thứ nhất, và theo @prop:dha-rational-points điểm này là $P_t$ với một phân số $t = \frac{n}{m}$ nằm giữa 0 và 1. Vậy mọi tam giác vuông có các cạnh là số tự nhiên đều có cùng hình dạng với một tam giác lấy từ quy tắc của bảng. Với tam giác 3, 4, 5 và góc $x$ đối diện cạnh 4, ta được $\tan\frac{x}{2} = \frac{4/5}{1 + 3/5} = \frac12$.

::: check chk:dha-tangent-half
1. Cho $\tan\frac{x}{2} = \frac13$. Tìm $\sin x$, $\cos x$ và $\tan x$.
2. Tìm bộ ba với $m = 6$ và $n = 1$, và kiểm tra nó.
3. Giá trị nào của $t$ cho điểm $\left(\frac{5}{13}, \frac{12}{13}\right)$?
:::
