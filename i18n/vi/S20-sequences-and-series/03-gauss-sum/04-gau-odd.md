---
title: "Số lẻ và số chẵn"
source: content/S20-sequences-and-series/03-gauss-sum/04-gau-odd.md
source_hash: "8922fc4e"
translator: agent
reviewed_by: ""
---

Trong S8, bạn đã cộng các số lẻ bằng chấm: $1 + 3 = 4$, $1 + 3 + 5 = 9$, $1 + 3 + 5 + 7 = 16$. Các tổng trông giống các số chính phương. Bây giờ ta có thể chứng minh rằng chúng luôn là số chính phương, vì các số lẻ tạo thành một cấp số cộng với bước 2.

## Tổng các số lẻ

Các số lẻ là $1, 3, 5, 7, \dots$, và số lẻ thứ $n$ là $1 + (n - 1) \cdot 2 = 2n - 1$.

::: proposition prop:gau-odd (Tổng của $n$ số lẻ đầu tiên)
Với mọi số tự nhiên $n \ge 1$,
$$ 1 + 3 + 5 + \dots + (2n - 1) = n^2. $$
:::

::: proof
Tổng này là tổng của một cấp số cộng có $n$ số hạng, số hạng đầu là 1 và số hạng cuối là $2n - 1$. Theo @thm:gau-sum, nó bằng $\frac{n\left(1 + (2n - 1)\right)}{2} = \frac{n \cdot 2n}{2} = n^2$.
:::

@fig:gau-gnomons (a) cho thấy lý do bằng một hình vẽ. Bắt đầu với một ô vuông. Mỗi số lẻ sau đó là một hình chữ L bao quanh hình vuông trước đó. Hình chữ L bao quanh một hình vuông cạnh $k$ có $k$ ô vuông ở trên, $k$ ô vuông ở bên cạnh và 1 ô vuông ở góc: $2k + 1$ ô vuông. Vậy mỗi hình chữ L biến một hình vuông thành hình vuông tiếp theo.

::: figure fig:gau-gnomons {fig=s20-gau-gnomons width=1}
(a) Các hình chữ L gồm 1, 3, 5, 7 và 9 ô vuông lấp đầy một hình vuông cạnh 5, nên $1 + 3 + 5 + 7 + 9 = 25$. (b) Các hình chữ L gồm 2, 4, 6 và 8 ô vuông lấp đầy một hình chữ nhật 4 nhân 5, nên $2 + 4 + 6 + 8 = 20$.
:::

## Tổng các số chẵn

Các số chẵn $2, 4, 6, \dots, 2n$ gấp đôi các số $1, 2, 3, \dots, n$. Vậy tổng của chúng gấp đôi một số tam giác.

::: proposition prop:gau-even (Tổng của $n$ số chẵn đầu tiên)
Với mọi số tự nhiên $n \ge 1$,
$$ 2 + 4 + 6 + \dots + 2n = n(n + 1). $$
:::

::: proof
Đặt thừa số 2 ra ngoài: $2 + 4 + \dots + 2n = 2(1 + 2 + \dots + n) = 2 \cdot \frac{n(n + 1)}{2} = n(n + 1)$, theo @prop:gau-first-n.
:::

Trong @fig:gau-gnomons (b), các hình chữ L của các số chẵn xây nên các hình chữ nhật thay vì các hình vuông. Hình chữ nhật $k$ nhân $k + 1$ ô vuông lớn lên thành hình chữ nhật $k + 1$ nhân $k + 2$ ô vuông khi ta thêm $2(k + 1)$ ô vuông.

Hai tổng này khớp với nhau. $2n$ số tự nhiên đầu tiên gồm $n$ số lẻ đầu tiên và $n$ số chẵn đầu tiên, nên $n^2 + n(n + 1) = T_{2n}$. Kiểm tra: $n^2 + n^2 + n = 2n^2 + n = \frac{2n(2n + 1)}{2}$.

## Các khối số lẻ

Tổng của một khối số lẻ ở giữa là một hiệu của hai số chính phương. Chẳng hạn, $21 + 23 + \dots + 39$ bằng tổng của 20 số lẻ đầu tiên trừ tổng của 10 số lẻ đầu tiên, vì 21 là số lẻ thứ 11 và 39 là số lẻ thứ 20. Vậy nó bằng $20^2 - 10^2 = 300$.

Đây là một điều bất ngờ. Xếp các số lẻ đầu tiên thành các khối, mỗi lần khối lớn thêm một số:
$$ \frac{1}{3} = \frac{1 + 3}{5 + 7} = \frac{1 + 3 + 5}{7 + 9 + 11} = \frac{1 + 3 + 5 + 7}{9 + 11 + 13 + 15}. $$
Mỗi phân số đều bằng $\frac13$: chẳng hạn, $\frac{4}{12}$ và $\frac{9}{27}$.

::: proposition prop:gau-third (Một phần ba, lặp đi lặp lại)
Với mọi số tự nhiên $n \ge 1$, tổng của $n$ số lẻ đầu tiên bằng một phần ba tổng của $n$ số lẻ tiếp theo.
:::

::: proof
$n$ số lẻ đầu tiên có tổng $n^2$, theo @prop:gau-odd. $2n$ số lẻ đầu tiên có tổng $(2n)^2 = 4n^2$. Vậy $n$ số lẻ tiếp theo có tổng $4n^2 - n^2 = 3n^2$, tức là gấp 3 lần $n^2$.
:::

::: example ex:gau-falling (Một hòn đá rơi)
Một hòn đá rơi từ trạng thái đứng yên, và ta bỏ qua không khí. Trong giây đầu tiên nó rơi khoảng 4,9 m. Trong mỗi giây sau đó, nó rơi nhiều hơn giây ngay trước 9,8 m. Vậy quãng đường của các giây là 4,9 m; 14,7 m; 24,5 m; 34,3 m, và cứ thế: 4,9 m nhân với các số lẻ 1, 3, 5, 7.

Sau $n$ giây, hòn đá đã rơi $4.9 \cdot \left(1 + 3 + \dots + (2n - 1)\right) = 4.9n^2$ mét, theo @prop:gau-odd. Sau 3 giây, quãng đường này là $4.9 \cdot 9 = 44.1$ m. @fig:gau-falling cho thấy 4 giây đầu tiên. Theo @prop:gau-third, quãng đường hòn đá rơi trong giây thứ 3 và thứ 4 gấp 3 lần quãng đường trong giây thứ 1 và thứ 2.
:::

::: figure fig:gau-falling {fig=s20-gau-falling width=0.85}
Một hòn đá rơi từ trạng thái đứng yên. Các chấm cho thấy nó tại các thời điểm 0, 1, 2, 3 và 4 giây. Bên phải là quãng đường của mỗi giây, 4,9 m nhân với 1, 3, 5 và 7. Bên trái là quãng đường tính từ điểm xuất phát, 4,9 m nhân với 1, 4, 9 và 16.
:::

::: check chk:gau-odd
1. Tìm tổng của 30 số lẻ đầu tiên và tổng của 30 số chẵn đầu tiên.
2. Tìm $51 + 53 + \dots + 99$ dưới dạng hiệu của hai số chính phương.
3. Hòn đá của @ex:gau-falling đã rơi bao xa sau 5 giây? Trong giây thứ năm nó rơi bao xa?
4. Vẽ hình chữ L biến một hình vuông cạnh 6 thành một hình vuông cạnh 7. Nó có bao nhiêu ô vuông?
:::
