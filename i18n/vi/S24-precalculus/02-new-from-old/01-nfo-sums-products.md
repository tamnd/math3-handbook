---
title: "Tổng và tích"
source: content/S24-precalculus/02-new-from-old/01-nfo-sums-products.md
source_hash: "2b8b0574"
translator: agent
reviewed_by: ""
---

Hai hàm số $f$ và $g$ cho một số tại mỗi $x$ mà cả hai cùng xác định. Ta có thể cộng hoặc nhân hai số đó, và như vậy ta được hai hàm số mới.

## Cộng các độ cao

::: definition def:nfo-sum-product (Tổng và tích)
Cho $f$ và $g$ là các hàm số. **Tổng của hai hàm số** $f + g$ và **tích của hai hàm số** $fg$ là các hàm số với
$$ (f + g)(x) = f(x) + g(x), \qquad (fg)(x) = f(x)\, g(x). $$
Cả hai xác định tại những số $x$ thuộc tập xác định của $f$ và thuộc tập xác định của $g$.
:::

Vậy tập xác định của $f + g$ là tập các số mà hai tập xác định cùng chứa. Với $f(x) = \sqrt{x}$ và $g(x) = \ln (3 - x)$, hàm số thứ nhất cần $x \ge 0$ và hàm số thứ hai cần $x < 3$. Tổng $\sqrt{x} + \ln (3 - x)$ xác định khi $0 \le x < 3$.

Trên đồ thị, phép cộng là chuyện của các độ cao. Phía trên mỗi $x$, điểm của $f + g$ cao bằng hai điểm của $f$ và của $g$ cộng lại. Độ cao âm được tính hướng xuống. @fig:nfo-add-heights cộng $y = x$ và $y = \frac{1}{x}$ với $x > 0$, với các độ cao được vẽ thành các cột tại ba điểm.

::: figure fig:nfo-add-heights {fig=s24-nfo-add-heights width=0.8}
Đồ thị của $y = x + \frac{1}{x}$ với $x > 0$ (nét liền) và các thành phần $y = x$ và $y = \frac{1}{x}$ của nó (nét đứt). Tại $x = \frac{1}{2}$, 1 và 3, cột của $\frac{1}{x}$ (nhạt) đặt chồng lên cột của $x$ (đậm). Điểm thấp nhất là $(1, 2)$.
:::

Có ba điều đọc được từ hình mà không cần tính toán.

1. Ở gần 0, thành phần $\frac{1}{x}$ lớn còn $x$ nhỏ, nên tổng trông giống $\frac{1}{x}$: nó vọt lên.
2. Với $x$ lớn, thành phần $\frac{1}{x}$ nhỏ, nên tổng trông giống $x$. Đồ thị tiến gần đường thẳng $y = x$ từ phía trên, đó là một [[slant-asymptote|tiệm cận xiên]].
3. Giữa hai chế độ này, tổng có một điểm thấp nhất. Có vẻ nó nằm tại $x = 1$, với độ cao 2.

Điều đọc được thứ ba cần một chứng minh. Với $x > 0$,
$$ x + \frac{1}{x} - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x} \ge 0, $$
với dấu bằng chỉ tại $x = 1$. Vậy $x + \frac{1}{x} \ge 2$ với mọi $x > 0$. Chương 3 chứng minh cùng bất đẳng thức này bằng bất đẳng thức giữa các trung bình.

Tổng $x + \sin x$ trong @fig:nfo-opening cũng diễn ra như vậy. Vì $-1 \le \sin x \le 1$ nên tổng nằm giữa các đường thẳng $y = x - 1$ và $y = x + 1$. Nó chạm đường thẳng trên tại những chỗ $\sin x = 1$ và chạm đường thẳng dưới tại những chỗ $\sin x = -1$, và nó cắt đường thẳng $y = x$ tại các không điểm của $\sin x$, tức là các bội của $\pi$.

::: example ex:nfo-sum-table (Một tổng từ một bảng)
Cho $f(x) = 2^x$ và $g(x) = 2^{-x}$. Khi đó
$$ \begin{array}{c|ccccc} x & -2 & -1 & 0 & 1 & 2 \\ \hline 2^x & 0.25 & 0.5 & 1 & 2 & 4 \\ 2^{-x} & 4 & 2 & 1 & 0.5 & 0.25 \\ 2^x + 2^{-x} & 4.25 & 2.5 & 2 & 2.5 & 4.25 \end{array} $$
Tổng là hàm số chẵn, vì thay $x$ bởi $-x$ chỉ đổi chỗ hai thành phần. Đồ thị của nó là một thung lũng với điểm thấp nhất $(0, 2)$, và ở mỗi bên nó lớn lên như thành phần lớn hơn. Cùng phép tính như với $x + \frac{1}{x}$, với $t = 2^x$, cho $2^x + 2^{-x} = t + \frac{1}{t} \ge 2$.
:::

## Nhân các độ cao

Một tích khó đọc hơn một tổng, nhưng dấu và độ lớn giúp ích. Tích $f(x) g(x)$ bằng 0 tại những chỗ một thừa số bằng 0. Nó dương tại những chỗ hai thừa số cùng dấu, và âm tại những chỗ chúng trái dấu. Và nếu một thừa số luôn nằm giữa $-1$ và 1 thì tích không lớn hơn thừa số kia về độ lớn.

::: proposition prop:nfo-envelope (Một sóng nằm giữa hai đường cong)
Cho $h$ là một hàm số, và cho $g$ là một hàm số với $-1 \le g(x) \le 1$ với mọi $x$. Khi đó
$$ -|h(x)| \le h(x)\, g(x) \le |h(x)| $$
với mọi $x$ mà tại đó $h$ và $g$ xác định. Tích bằng $|h(x)|$ tại những chỗ $g(x) = 1$ và $h(x) \ge 0$.
:::

::: proof
Từ $|g(x)| \le 1$ ta có $|h(x) g(x)| = |h(x)|\, |g(x)| \le |h(x)|$. Một số có độ lớn không vượt quá $|h(x)|$ thì nằm giữa $-|h(x)|$ và $|h(x)|$. Nếu $g(x) = 1$ và $h(x) \ge 0$ thì $h(x) g(x) = h(x) = |h(x)|$.
:::

Hai đường cong $y = |h(x)|$ và $y = -|h(x)|$ là đường bao của tích. Với $x \sin x$, đường bao là $y = \pm x$, và đó là nửa bên phải của @fig:nfo-opening. Khi $h$ nhỏ dần, các dao động cũng nhỏ dần theo. @fig:nfo-damped vẽ $e^{-x/4} \sin x$, một sóng có độ cao giảm theo hệ số $e^{-\pi/2} \approx 0.21$ sau mỗi chu kỳ có độ dài $2\pi$. Một sóng tắt dần như vậy mô tả một dây đàn ghi ta sau khi được gảy, hay một cánh cửa có bộ đóng cửa tự động đung đưa qua lại ngày càng ít.

::: figure fig:nfo-damped {fig=s24-nfo-damped width=0.85}
Sóng tắt dần $y = e^{-x/4} \sin x$ (nét liền) với $0 \le x \le 4\pi$, nằm bên trong đường bao $y = \pm e^{-x/4}$ (nét đứt). Nó có các không điểm của $\sin x$, và nó chạm đường bao trên tại $x = \frac{\pi}{2}$ và $x = \frac{5\pi}{2}$.
:::

::: example ex:nfo-x-exp (Tích $x e^{-x}$)
Cho $p(x) = x e^{-x}$. Thừa số $e^{-x}$ luôn dương, nên $p(x)$ cùng dấu với $x$: nó âm khi $x < 0$, bằng không tại 0, và dương khi $x > 0$. Khi $x < 0$, cả hai thừa số đều lớn lên về độ lớn khi $x$ dịch sang trái, nên $p(x)$ giảm rất nhanh. Khi $x > 0$, một bảng cho thấy cuộc giằng co giữa hai thừa số:
$$ \begin{array}{c|cccccc} x & 0.5 & 1 & 2 & 3 & 5 & 10 \\ \hline x e^{-x} & 0.303 & 0.368 & 0.271 & 0.149 & 0.034 & 0.000454 \end{array} $$
Thừa số $x$ thắng ở gần 0, còn $e^{-x}$ thắng ở xa, nên đồ thị đi lên đến một điểm cao nhất ở gần $x = 1$ rồi đi xuống về phía 0. Chương 12 làm cho một hình phác họa như vậy trở nên đầy đủ.
:::

## Phần chẵn và phần lẻ

Tính chẵn lẻ của các thành phần cho ta tính chẵn lẻ của một tích. Chẳng hạn, $x \sin x$ là tích của hai hàm số lẻ, và đồ thị của nó trong @fig:nfo-opening đối xứng qua trục $y$.

::: proposition prop:nfo-parity (Tính chẵn lẻ của tổng và tích)
Cho $f$ và $g$ có tập xác định đối xứng qua 0.

1. Nếu $f$ và $g$ đều chẵn thì $f + g$ và $fg$ chẵn.
2. Nếu $f$ và $g$ đều lẻ thì $f + g$ lẻ và $fg$ chẵn.
3. Nếu $f$ chẵn và $g$ lẻ thì $fg$ lẻ.
:::

::: proof
Ta chứng minh khẳng định thứ hai; các khẳng định khác tương tự. Nếu $f(-x) = -f(x)$ và $g(-x) = -g(x)$ thì
$$ \begin{gathered} (f + g)(-x) = -f(x) - g(x) = -(f + g)(x), \\ (fg)(-x) = (-f(x))(-g(x)) = f(x) g(x) = (fg)(x). \end{gathered} $$
Vậy $f + g$ lẻ và $fg$ chẵn.
:::

Các quy tắc này chính là quy tắc dấu: viết $+$ cho chẵn và $-$ cho lẻ, rồi nhân. Vậy $x^2 \sin x$ lẻ, $\sin x \cos x$ lẻ, và $\sin^2 x$ chẵn. Tổng của một hàm số chẵn và một hàm số lẻ nói chung không chẵn không lẻ, như $x^2 + x$ cho thấy.

::: pitfall pit:nfo-not-compose (Tích không phải là hàm hợp)
Tích $(fg)(x) = f(x) g(x)$ nhân hai giá trị với nhau. Hàm hợp $f(g(x))$ đưa giá trị của $g$ vào $f$. Với $f(x) = \sin x$ và $g(x) = x^2$, tích là $x^2 \sin x$ còn hàm hợp là $\sin (x^2)$. Đồ thị của chúng hoàn toàn khác nhau, như @sec:nfo-compositions cho thấy.
:::

::: check chk:nfo-sums-products
1. Tìm tập xác định của $\sqrt{x + 2} + \frac{1}{x}$.
2. Đồ thị của $y = 2x + \cos x$ nằm giữa hai đường thẳng nào? Nó chạm chúng ở đâu?
3. $x^3 \cos x$ là chẵn, lẻ hay không chẵn không lẻ? Còn $x + \cos x$ thì sao?
4. $(x - 2) e^{x}$ dương ở đâu?
:::
