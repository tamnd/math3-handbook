---
title: "Hàm hợp"
source: content/S24-precalculus/02-new-from-old/03-nfo-compositions.md
source_hash: "84e2542d"
translator: agent
reviewed_by: ""
---

Cách thứ tư để kết hợp hai hàm số là đưa đầu ra của hàm này vào hàm kia. S17 gọi đây là [[function-composition|hàm hợp]] và viết $(f \circ g)(x) = f(g(x))$. Mục này dùng hàm hợp để dựng và đọc đồ thị của các hàm số mới.

## Chuỗi các cỗ máy

Hãy hình dung một hàm số như một cỗ máy nhận một số và trả lại một số. Hàm hợp $f \circ g$ nối hai cỗ máy thành một hàng: đầu vào $x$ đi vào $g$, và đầu ra $g(x)$ đi vào $f$. @fig:nfo-machines vẽ chuỗi cho đường hình chuông $y = e^{-x^2}$, với ba cỗ máy.

::: figure fig:nfo-machines {fig=s24-nfo-machines width=0.95}
Bên trái: đầu vào $x = 1.5$ đi qua ba cỗ máy, “bình phương”, “đổi dấu” và “lũy thừa của $e$”, và đi ra thành $e^{-2.25} \approx 0.105$. Bên phải: đồ thị của $y = e^{-x^2}$, với điểm $(1.5, 0.105)$ được đánh dấu.
:::

Chuỗi này giải thích hình dạng của cái chuông. Cỗ máy thứ nhất cho $x^2$, bằng 0 tại $x = 0$ và lớn lên ở cả hai bên. Cỗ máy thứ hai biến nó thành $-x^2$, bằng 0 ở chính giữa và giảm ở cả hai bên. Cỗ máy thứ ba áp dụng $e^u$, bằng 1 tại $u = 0$, đồng biến, và luôn dương. Vậy $e^{-x^2}$ bằng 1 tại $x = 0$, giảm ở cả hai bên, và luôn nằm phía trên trục. Vì $x^2$ là hàm chẵn nên cái chuông đối xứng. Ở xa, $-x^2$ là một số âm lớn và $e^{-x^2}$ gần bằng 0.

Bước cuối của lập luận này là một quy tắc tổng quát.

::: proposition prop:nfo-monotone (Hợp của các hàm số đồng biến)
Cho $g$ đồng biến trên một khoảng $I$, và cho $f$ đồng biến trên một khoảng chứa mọi giá trị $g(x)$ với $x$ thuộc $I$. Khi đó $f \circ g$ đồng biến trên $I$. Nếu thay vào đó một trong hai hàm $f$ và $g$ đồng biến còn hàm kia nghịch biến thì $f \circ g$ nghịch biến trên $I$. Nếu cả $f$ và $g$ đều nghịch biến thì $f \circ g$ đồng biến trên $I$.
:::

::: proof
Cho $x_1 < x_2$ thuộc $I$. Nếu $g$ đồng biến thì $g(x_1) < g(x_2)$, và nếu $f$ cũng đồng biến thì $f(g(x_1)) < f(g(x_2))$. Nếu $g$ đồng biến còn $f$ nghịch biến thì bất đẳng thức thứ hai đổi chiều, và $f(g(x_1)) > f(g(x_2))$. Trường hợp $g$ nghịch biến còn $f$ đồng biến cũng vậy, chỉ là bất đẳng thức thứ nhất đổi chiều. Nếu cả hai đều nghịch biến thì $g(x_1) > g(x_2)$, và $f$ làm bất đẳng thức này đổi chiều, nên $f(g(x_1)) < f(g(x_2))$.
:::

Với $e^{-x^2}$: trên $x \le 0$, hàm bên trong $-x^2$ đồng biến, và $e^u$ đồng biến, nên cái chuông đi lên. Trên $x \ge 0$, hàm bên trong nghịch biến, nên cái chuông đi xuống. Quy tắc này lại vận hành giống quy tắc dấu: đồng biến là $+$ và nghịch biến là $-$.

## Tách một công thức

Để đọc một công thức, hãy tìm chuỗi của nó: máy tính làm phép toán nào trước, phép toán nào tiếp theo, và phép toán nào sau cùng? Phép toán sau cùng là hàm bên ngoài.

::: example ex:nfo-decompose (Bốn chuỗi)
1. $\sin (x^2)$: bình phương, rồi lấy sin. Hàm bên ngoài là $\sin$, và hàm bên trong là $x^2$.
2. $\sqrt{1 - x^2}$: bình phương, lấy 1 trừ đi, rồi lấy căn bậc hai. Đồ thị của nó là nửa trên của đường tròn đơn vị, vì $y = \sqrt{1 - x^2}$ nghĩa là $x^2 + y^2 = 1$ với $y \ge 0$.
3. $\ln (\ln x)$: lấy lôgarit, rồi lại lấy lôgarit.
4. Hàm logistic $\frac{1}{1 + e^{-x}}$: đổi dấu, lấy lũy thừa của $e$, cộng 1, rồi lấy nghịch đảo. Khi $x$ tăng, $-x$ giảm, $e^{-x}$ giảm, $1 + e^{-x}$ giảm, và nghịch đảo tăng. Hai bước nghịch biến triệt tiêu nhau, như trong @prop:nfo-monotone, và hàm logistic đồng biến.
:::

Một chuỗi cũng có thể được cắt ở những chỗ khác nhau. Hàm số $\sin^2 (3x) = (\sin 3x)^2$ là $f(g(x))$ với $g(x) = \sin 3x$ và $f(u) = u^2$, hoặc là $F(G(x))$ với $G(x) = 3x$ và $F(u) = \sin^2 u$. Cả hai đều đúng. Cách cắt tốt nhất là cách làm cho bước tiếp theo dễ dàng.

## Thứ tự là quan trọng

Nói chung $f(g(x)) \neq g(f(x))$. Với $f(x) = x^2$ và $g(x) = \sin x$, hai thứ tự cho $\sin^2 x$ và $\sin (x^2)$. @fig:nfo-order so sánh chúng.

::: figure fig:nfo-order {fig=s24-nfo-order width=0.95}
Bên trái: $y = \sin^2 x$ bình phương sóng, nên nó luôn nằm giữa 0 và 1 và có chu kỳ $\pi$. Bên phải: $y = \sin (x^2)$ giữ nguyên độ lớn của sóng nhưng làm nó nhanh dần: các không điểm $\sqrt{k\pi}$ của nó sít lại gần nhau khi $x$ lớn lên.
:::

Hàm thứ nhất, $\sin^2 x$, lấy các giá trị của sin rồi bình phương chúng. Mỗi giá trị nằm giữa 0 và 1, và các vòm âm bị lật lên, nên chu kỳ giảm một nửa còn $\pi$. Thực ra $\sin^2 x = \frac{1 - \cos 2x}{2}$ theo công thức góc nhân đôi của S19. Hàm thứ hai, $\sin (x^2)$, lấy sin của một số lớn lên ngày càng nhanh. Các không điểm của nó nằm tại $x^2 = k\pi$, tức là tại $x = \sqrt{k\pi}$, và các khoảng cách $\sqrt{(k + 1)\pi} - \sqrt{k\pi}$ nhỏ dần. Vì vậy các sóng dồn sát vào nhau. Nó hoàn toàn không tuần hoàn.

## Tập xác định của một hàm hợp

Chuỗi cũng cho ta biết hàm hợp xác định ở đâu. Đầu vào phải được cỗ máy thứ nhất chấp nhận, và đầu ra của nó phải được cỗ máy thứ hai chấp nhận.

::: definition def:nfo-composite-domain (Tập xác định của một hàm hợp)
Tập xác định của $f \circ g$ là tập các số $x$ thuộc tập xác định của $g$ sao cho $g(x)$ thuộc tập xác định của $f$.
:::

::: example ex:nfo-composite-domains (Tập xác định của các chuỗi)
1. $\sqrt{1 - x^2}$ cần $1 - x^2 \ge 0$, nên $-1 \le x \le 1$.
2. $\ln (\ln x)$ cần $x > 0$ cho lôgarit bên trong và $\ln x > 0$ cho lôgarit bên ngoài, nên $x > 1$.
3. $\sqrt{\sin x}$ cần $\sin x \ge 0$. Điều này đúng trên các đoạn $[0, \pi]$, $[2\pi, 3\pi]$, và cứ thế, và trên $[-2\pi, -\pi]$, và cứ thế: trên mọi đoạn $[2k\pi, (2k + 1)\pi]$ với $k$ là một số nguyên.
4. $e^{\sqrt{x}}$ cần $x \ge 0$. Hàm bên ngoài $e^u$ chấp nhận mọi $u$.
:::

::: pitfall pit:nfo-composite-domain (Kiểm tra hàm bên trong trước)
Công thức $f(g(x))$ có thể có nghĩa tại một số mà $g$ không xác định. Với $g(x) = \sqrt{x}$ và $f(u) = u^2$, công thức $(\sqrt{x})^2$ rút gọn thành $x$. Nhưng hàm hợp chỉ xác định khi $x \ge 0$, trong khi bản thân $x$ xác định ở mọi nơi. Tập xác định thuộc về chuỗi, không thuộc về công thức đã rút gọn.
:::

::: check chk:nfo-compositions
1. Viết $\sqrt{\cos x}$ và $e^{\sin x}$ thành các chuỗi. Hàm nào xác định với mọi $x$?
2. Với $f(x) = 2x + 1$ và $g(x) = x^2$, tìm $f(g(x))$ và $g(f(x))$. Chúng có bằng nhau tại $x$ nào không?
3. $e^{-x^2}$ đồng biến hay nghịch biến trên $x \ge 0$? Dùng @prop:nfo-monotone.
4. Tìm tập xác định của $\ln (1 - e^x)$.
:::
