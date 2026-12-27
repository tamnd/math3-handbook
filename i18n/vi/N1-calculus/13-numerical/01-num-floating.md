---
title: Số dấu phẩy động
source: content/N1-calculus/13-numerical/01-num-floating.md
source_hash: "04600d5c"
translator: agent
reviewed_by: ""
---

Gõ `0.1 + 0.2` vào Go, Python hoặc một bảng tính hiện đủ mọi chữ số. Kết quả là `0.30000000000000004`, và phép thử `0.1 + 0.2 == 0.3` cho kết quả sai. Máy tính lưu phần lớn các số thực với một sai số nhỏ, và mỗi phép toán lại thêm một sai số nhỏ khác. Mục này chứng minh một cận cho các sai số đó, và phần còn lại của chương chỉ cần cận này.

Một chương trình Go lưu một số thực trong kiểu `float64`, đó là định dạng binary64 của chuẩn IEEE 754. Định dạng này có 64 bit: một bit cho dấu, 11 bit cho một lũy thừa của 2, và 52 bit cho các chữ số.

::: definition def:num-float (Số dấu phẩy động)
Một **số dấu phẩy động** của `float64` là $0$ hoặc một số $x = \pm m \cdot 2^{e}$ với các số nguyên $m$ và $e$, trong đó $2^{52} \le m < 2^{53}$ và $-1074 \le e \le 971$. Số nguyên $m$ có 53 chữ số nhị phân; đó là các chữ số có nghĩa của $x$.
:::

::: lean def:num-float
:::

Mỗi lũy thừa của 2 là một số dấu phẩy động, và $3$ cũng vậy. Số $0.1$ thì không: khai triển nhị phân $0.000110011001100\ldots$ của nó không dừng, còn $m \cdot 2^e$ với các số nguyên $m$ và $e$ luôn có khai triển hữu hạn. Số dấu phẩy động lớn nhất là $(2^{53} - 1) \cdot 2^{971} \approx 1.8 \cdot 10^{308}$, và số dương nhỏ nhất trong định nghĩa là $2^{52} \cdot 2^{-1074} = 2^{-1022}$. Định dạng này còn có các số nhỏ hơn với ít chữ số hơn, hai giá trị vô cùng và giá trị NaN (“not a number”, không phải một số), mà chương này không cần đến.

Giữa $2^E$ và $2^{E+1}$, các số dấu phẩy động là $2^E + k \cdot 2^{E - 52}$ với $k = 0, 1, \dots, 2^{52}$. Chúng cách đều nhau, với khoảng cách $2^{E - 52}$. Giữa 1 và 2, khoảng cách là $2^{-52} \approx 2.22 \cdot 10^{-16}$. Giữa $2^{53}$ và $2^{54}$, khoảng cách là 2. Vậy khoảng cách tăng theo số, nhưng khoảng cách chia cho số luôn nằm giữa $2^{-53}$ và $2^{-52}$. Đó là ý nghĩa của “53 chữ số nhị phân có nghĩa”, tức khoảng 16 chữ số thập phân.

Một số thực $x$ nằm giữa số dấu phẩy động nhỏ nhất và lớn nhất được lưu thành $\operatorname{fl}(x)$, số dấu phẩy động gần $x$ nhất. Khi $x$ nằm đúng chính giữa hai số dấu phẩy động, quy tắc chọn số có $m$ chẵn.

::: proposition prop:num-rounding (Sai số làm tròn là sai số tương đối)
Đặt $u = 2^{-53}$. Với mỗi số thực $x$ thỏa mãn $2^{-1022} \le \lvert x \rvert \le (2^{53} - 1) \cdot 2^{971}$, có một số $\delta$ với $\lvert \delta \rvert \le u$ và
$$ \operatorname{fl}(x) = x (1 + \delta) . $$ {#eq:num-rounding}
:::

::: proof
Giả sử $x > 0$; với $x < 0$, dùng $-x$. Chọn số nguyên $E$ với $2^E \le x < 2^{E+1}$. Các số dấu phẩy động trong $[2^E, 2^{E+1}]$ cách nhau $2^{E - 52}$ (ở đầu trên, $x$ không vượt quá số dấu phẩy động lớn nhất, và khi đó số này đóng vai trò số kề bên trên). Vậy $x$ nằm giữa hai số kề nhau cách nhau $2^{E - 52}$, và số gần hơn cách $x$ không quá một nửa khoảng cách này:
$$ \lvert \operatorname{fl}(x) - x \rvert \le 2^{E - 53} \le 2^{-53} x . $$
Đặt $\delta = (\operatorname{fl}(x) - x)/x$. Khi đó $\lvert \delta \rvert \le 2^{-53} = u$, và $\operatorname{fl}(x) = x(1 + \delta)$.
:::

::: lean prop:num-rounding
:::

Số $u$ là đơn vị làm tròn của `float64`. Cận này là tương đối: một số gần $10^{20}$ được lưu với sai số gần $10^{4}$, và một số gần $10^{-20}$ được lưu với sai số gần $10^{-36}$. Cả hai sai số đều xấp xỉ $u$ nhân với số đó.

::: remark rem:num-ieee (Mỗi phép toán được làm tròn một lần)
Chuẩn IEEE 754 đòi hỏi nhiều hơn @prop:num-rounding [@goldberg1991; @higham2002, Chapter 2]. Với hai số dấu phẩy động $x$ và $y$, tổng tính được là $\operatorname{fl}(x + y)$, tức tổng chính xác được làm tròn một lần; điều tương tự đúng cho $x - y$, $xy$, $x/y$ và $\sqrt{x}$. Vậy mỗi phép toán có sai số tương đối không quá $u$, miễn là kết quả nằm trong phạm vi của @prop:num-rounding.
:::

Các giá trị được lưu của $0.1$ và $0.2$ hơi lớn hơn giá trị thật, và tổng chính xác của chúng được làm tròn lên số kề bên trên trong hai số kề gần $0.3$, số này được in ra thành `0.30000000000000004`. Số $1 + 2^{-53}$ nằm đúng chính giữa $1$ và $1 + 2^{-52}$, và nó được làm tròn thành $1$, số có $m = 2^{52}$ chẵn. Vậy phép cộng không có tính kết hợp:
$$ (1 + 2^{-53}) + 2^{-53} = 1 , \qquad 1 + (2^{-53} + 2^{-53}) = 1 + 2^{-52} . $$

Một sai số làm tròn thì nhỏ, nhưng hiệu của hai số gần bằng nhau giữ nguyên sai số tuyệt đối của chúng và mất phần lớn độ lớn của chúng. Với $f(x) = x^3$, thương
$$ q(h) = \frac{(1 + h)^3 - 1}{h} = 3 + 3h + h^2 $$
dần tới $f'(1) = 3$ khi $h \to 0$. Sai số chặt cụt $3h + h^2$ giảm khi $h$ giảm. Trong `float64`, số $(1 + h)^3$ mang một sai số khoảng $u$, phép trừ giữ nguyên sai số đó, và phép chia cho $h$ biến nó thành một sai số làm tròn khoảng $u/h$, sai số này tăng khi $h$ giảm (@fig:num-float-difference).

::: figure fig:num-float-difference {fig=n1-float-difference width=0.75}
Sai số $\lvert q(h) - 3 \rvert$ của thương tính được $q(h) = ((1 + h)^3 - 1)/h$ trong `float64`, với $h$ từ $1$ đến $10^{-15}$, cả hai trục theo thang lũy thừa của mười. Ở bên phải, sai số theo sai số chặt cụt $3h$; ở bên trái, nó theo sai số làm tròn $2u/h$. Sai số nhỏ nhất, $4.0 \cdot 10^{-9}$, đạt tại $h = 10^{-8}$, gần $\sqrt{u}$. Tại $h = 10^{-15}$, sai số là $0.33$.
:::

Bước tốt nhất cân bằng hai sai số: $3h \approx u/h$ cho $h \approx \sqrt{u/3} \approx 6 \cdot 10^{-9}$, và một sai số gần $\sqrt{u} \approx 10^{-8}$. Vậy một tỉ sai phân trong `float64` cho khoảng 8 chữ số đúng, không phải 16, dù ta lấy $h$ nhỏ đến đâu.

Mọi phương pháp số đều có hai loại sai số này. Các định lý của chương này chặn sai số phương pháp, một khẳng định về các số thực chính xác. Sai số làm tròn của phần lớn các phương pháp trong chương này vẫn ở mức khoảng $u$ nhân với độ lớn của các số, và văn bản sẽ nói rõ ở những chỗ không như vậy.

::: pitfall pit:num-equality
Đừng kiểm tra hai số tính được có bằng nhau hay không. Phép thử `x == 0.3` thất bại với `x = 0.1 + 0.2`, và một vòng lặp `for x != 1 { x += 0.1 }` bắt đầu từ 0 không bao giờ dừng. Hãy so sánh với một dung sai hợp với độ lớn của các số: $\lvert x - y \rvert \le \tau$ với $\tau$ bằng vài lần $u \lvert y \rvert$ hoặc hơn, và dừng vòng lặp bằng một số đếm hoặc bằng một bất đẳng thức.
:::

::: check chk:num-floating
1. Khoảng cách giữa các số dấu phẩy động gần $10^6$ là bao nhiêu? Gần $10^{-3}$ thì sao?
2. $1 + 2^{-52}$ có phải là một số dấu phẩy động không? $\operatorname{fl}(1 + 3 \cdot 2^{-54})$ bằng bao nhiêu?
3. Trong @fig:num-float-difference, sai số tại $h = 10^{-12}$ là $2.7 \cdot 10^{-4}$. So sánh giá trị này với $2u/h$.
:::
