---
title: "Một phần ba không kết thúc"
source: content/S6-decimals-and-percent/07-repeating-decimals/02-rep-one-third.md
source_hash: "7deff4e6"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại phép chia theo cột của Ben ở @fig:rep-opening. Ở bước đầu tiên, 1 đơn vị là 10 phần mười, và 10 phần mười chia đều cho 3 thì mỗi phần được 3 phần mười, còn thừa 1 phần mười. 1 phần mười là 10 phần trăm. Chia đều cho 3, chúng cho mỗi phần 3 phần trăm, còn thừa 1 phần trăm. Mỗi bước bắt đầu với 10 và kết thúc với số dư 1.

## Chia đều một hình vuông một trăm ô

Một hình vẽ cho thấy cùng điều đó. Hãy cắt một cái nguyên thành 100 phần trăm, và chia đều chúng cho 3. Hãy nhìn @fig:rep-hundred-third.

::: figure fig:rep-hundred-third {fig=s6-rep-hundred-third width=0.4}
Một hình vuông một trăm ô được chia đều cho 3. Mỗi phần được 33 phần trăm: một phần được tô màu, một phần được gạch chéo và một phần để trắng. Một phần trăm, màu xám, còn thừa lại.
:::

Mỗi phần là 0.33 và một phần của ô phần trăm màu xám. Nếu ta cắt ô phần trăm màu xám thành 10 phần nghìn, mỗi phần được thêm 3, và còn thừa 1 phần nghìn. Khi đó mỗi phần là 0.333 và một phần của một phần nghìn. Luôn luôn còn thừa một mẩu nhỏ, nên việc chia đều không bao giờ kết thúc.

::: proposition prop:rep-third (Một phần ba không kết thúc)
Không có số thập phân kết thúc nào bằng $\frac{1}{3}$.
:::

::: proof (Vì sao lại như vậy)
Một số thập phân kết thúc là một phân số có mẫu số 10, 100, 1000, và cứ thế. Giả sử $\frac{1}{3} = \frac{N}{1000}$ với một số tự nhiên $N$ nào đó. Khi đó $3 \times N = 1000$. Nhưng $1000 = 999 + 1$, và $999 = 3 \times 333$. Vậy 1000 chia cho 3 dư 1, và không có số tự nhiên $N$ nào cho $3 \times N = 1000$. Lí do này cũng dùng được cho 10, 100 và mọi lũy thừa lớn hơn của mười: mỗi số đó là một số chỉ gồm chữ số 9, cộng thêm 1.
:::

## Phóng to trên trục số

$\frac{1}{3}$ nằm ở đâu trên trục số? Nó nằm giữa 0.3 và 0.4. Hãy phóng to phần đó, và cắt nó thành các phần trăm. Hãy nhìn @fig:rep-third-zoom.

::: figure fig:rep-third-zoom {fig=s6-rep-third-zoom width=1}
Ba trục số. Mỗi trục là hình phóng to của một phần mười của trục ở trên nó. Trên mỗi trục, $\frac{1}{3}$ nằm ở một phần ba quãng đường giữa hai vạch, và không bao giờ nằm trên một vạch.
:::

Trên trục thứ hai, $\frac{1}{3}$ nằm giữa 0.33 và 0.34. Trên trục thứ ba, nó nằm giữa 0.333 và 0.334. Mỗi lần phóng to cho thêm một chữ số 3, và $\frac{1}{3}$ không bao giờ nằm trên một vạch. Vậy ta viết
$$\frac{1}{3} = 0.333\ldots$$
Ba dấu chấm có nghĩa là “các chữ số cứ tiếp tục như vậy mãi mãi”.

## Gạch ngang trên

Một số thập phân có các chữ số kéo dài mãi mãi, với một nhóm chữ số lặp đi lặp lại, là một **số thập phân vô hạn tuần hoàn**. Để viết nó ngắn gọn, ta đặt một gạch ngang trên nhóm chữ số lặp lại:
$$\frac{1}{3} = 0.\overline{3}, \qquad 0.454545\ldots = 0.\overline{45}, \qquad 0.1666\ldots = 0.1\overline{6}.$$
Trong $0.\overline{45}$, nhóm chữ số lặp lại là 45. Trong $0.1\overline{6}$, chữ số 1 đứng một lần, rồi chữ số 6 lặp lại.

::: example ex:rep-two-thirds (Hai phần ba)
Hãy tìm $\frac{2}{3}$ bằng một phép chia theo cột. Viết 2 thành 2.000. 20 phần mười chia cho 3 được 6 phần mười, dư 2 phần mười. 20 phần trăm chia cho 3 được 6 phần trăm, dư 2 phần trăm. Số dư luôn là 2, vậy chữ số luôn là 6. Vậy $\frac{2}{3} = 0.666\ldots = 0.\overline{6}$.
:::

::: pitfall pit:rep-not-three-tenths (0.3 không phải là một phần ba)
Một số bạn viết $\frac{1}{3} = 0.3$. Nhưng $0.3 = \frac{3}{10}$, và $3 \times 0.3 = 0.9$, không phải 1. Trên trục thứ nhất ở @fig:rep-third-zoom, 0.3 là một vạch ở bên trái $\frac{1}{3}$. Cả 0.33 và 0.333 cũng nhỏ hơn $\frac{1}{3}$ một chút. Chỉ $0.\overline{3}$, với tất cả các chữ số của nó, mới bằng $\frac{1}{3}$.
:::

::: check chk:rep-third
1. Hãy tìm $\frac{1}{9}$ bằng một phép chia theo cột. Viết nó với gạch ngang trên.
2. Hãy sắp xếp từ bé đến lớn: $0.34$, $\frac{1}{3}$, $0.3$, $0.333$.
3. Hãy viết $0.\overline{8}$ và $0.\overline{27}$ với sáu chữ số sau dấu thập phân.
:::
