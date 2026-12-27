---
title: "Tính dung lượng bằng tay"
source: content/P5-information-theory/07-channel-capacity/05-cpty-examples.md
source_hash: "d585604e"
translator: agent
reviewed_by: ""
---

Với phép kiểm tra, ta chỉ cần một phỏng đoán tốt. Với các kênh có tính đối xứng, phỏng đoán đó là phân phối đều. Trước hết ta nói rõ tính đối xứng ở đây có nghĩa là gì, sao cho kênh xóa cũng được bao gồm. Ma trận của kênh xóa không trông như nhau từ mỗi đầu ra, vì ký hiệu ? có vai trò riêng.

::: definition def:cpty-symmetric (Kênh đối xứng) {lean="none: chưa có trong Mathlib"}
Một **kênh đối xứng** là một kênh $W$ mà các đầu ra có thể được chia thành các lớp có tính chất sau. Chỉ giữ lại các cột của một lớp. Khi đó các hàng của ma trận nhỏ hơn này là các hoán vị của nhau, và các cột của nó là các hoán vị của nhau.
:::

Kênh nhị phân đối xứng và máy chữ có một lớp. Với kênh xóa, các lớp là $\{0, 1\}$ và $\{?\}$, với các ma trận nhỏ hơn
$$ \begin{pmatrix} 1 - \alpha & 0 \\ 0 & 1 - \alpha \end{pmatrix} \qquad \text{và} \qquad \begin{pmatrix} \alpha \\ \alpha \end{pmatrix} . $$
Kênh Z với sai số $0 < \alpha < 1$ không đối xứng. Nếu hai cột của kênh lập thành một lớp, thì các hàng không phải là các hoán vị của nhau. Nếu hai cột là hai lớp, thì các hàng $(1)$ và $(\alpha)$ của lớp thứ nhất không thỏa mãn điều kiện.

::: theorem thm:cpty-symmetric (Các kênh đối xứng) {lean="none: chưa có trong Mathlib"}
Với một kênh đối xứng, phân phối đều trên $\mathcal{X}$ là một phân phối đầu vào tốt nhất. Nếu $q$ là phân phối đầu ra của phân phối đều, thì $C = D(W_x \,\Vert\, q)$ với mỗi $x$. Nếu chỉ có một lớp, thì $q$ là phân phối đều và
$$ C = \log |\mathcal{Y}| - H(W_x) \qquad \text{với mỗi } x . $$ {#eq:cpty-one-class}
:::

::: proof
Với phân phối đều, đầu ra $y$ có xác suất $q(y) = \frac1{|\mathcal{X}|} \sum_x W(y \mid x)$. Trong một lớp $B$, các cột là các hoán vị của nhau, nên chúng có cùng tổng. Do đó $q(y)$ là cùng một số $q_B$ với mỗi $y$ thuộc $B$. Vậy
$$ D(W_x \,\Vert\, q) = \sum_B \sum_{y \in B} W(y \mid x) \log \frac{W(y \mid x)}{q_B} . $$
Nếu $q_B = 0$, thì mọi phần tử của lớp đều bằng 0 và không đóng góp gì. Với một lớp có $q_B > 0$, tổng bên trong chỉ phụ thuộc vào danh sách các số $W(y \mid x)$ với $y$ thuộc $B$, chứ không phụ thuộc vào thứ tự của các số đó. Danh sách này là như nhau với mỗi $x$, chỉ khác thứ tự. Vậy $D(W_x \,\Vert\, q)$ là cùng một số $K$ với mỗi $x$, và @thm:cpty-kkt cho khẳng định cần chứng minh. Khi có một lớp, $q$ là phân phối đều trên $\mathcal{Y}$ và $D(W_x \,\Vert\, q) = \log |\mathcal{Y}| - H(W_x)$.
:::

::: proposition prop:cpty-examples (Ba dung lượng) {lean="none: chưa có trong Mathlib"}
1. Kênh nhị phân đối xứng với nhiễu $\varepsilon$ có $C = 1 - h(\varepsilon)$.
2. Kênh xóa nhị phân với xác suất $\alpha$ có $C = 1 - \alpha$.
3. Máy chữ có 26 phím có $C = \log 13$.
:::

::: proof
*Phần 1.* Có một lớp, với hai đầu ra, và mỗi hàng có entropy $h(\varepsilon)$. *Phần 3.* Có một lớp với 26 đầu ra, và mỗi hàng có entropy bằng 1. Vậy $C = \log 26 - 1$.

*Phần 2.* Đầu vào có phân phối đều cho phân phối đầu ra $q(0) = q(1) = \frac{1 - \alpha}2$ và $q(?) = \alpha$. Với $\alpha < 1$, hàng của 0 có
$$ D(W_0 \,\Vert\, q) = (1 - \alpha) \log \frac{1 - \alpha}{(1 - \alpha)/2} + \alpha \log \frac\alpha\alpha = 1 - \alpha , $$
trong đó số hạng thứ hai bằng 0, kể cả khi $\alpha = 0$. Với $\alpha = 1$, mọi hàng bằng nhau, và $C = 0$.
:::

Số $1 - \alpha$ thì dễ tin. Tính trung bình, phần $1 - \alpha$ của tất cả các bit đến nơi, nên không phương pháp nào có thể mang được nhiều hơn. Nhưng bên gửi không biết những bit nào bị mất, và ở đây chưa rõ rằng sự không biết này không tốn gì.

@fig:cpty-curves so sánh hai loại nhiễu. Một bit bị đảo tốn nhiều hơn hẳn một bit bị mất. Với $\varepsilon = 0.11$, khoảng một nửa dung lượng đã mất, trong khi $\alpha = 0.11$ để lại 0.89. Bên đọc của một bit bị đảo không thấy rằng bit đó sai. Kênh nhị phân đối xứng vô dụng tại $\varepsilon = \frac12$, và tại $\varepsilon = 1$ kênh lại hoàn hảo, vì bên đọc có thể đảo lại từng bit.

::: figure fig:cpty-curves {fig=p5-cpty-curves width=0.8}
Dung lượng của kênh nhị phân đối xứng, $1 - h(\varepsilon)$, và của kênh xóa, $1 - \alpha$, theo xác suất một bit bị đảo hoặc bị mất.
:::

## Một kênh không có tính đối xứng

::: example ex:cpty-z-half (Kênh Z với sai số $\frac12$)
Các hàng là $W_0 = (1, 0)$ và $W_1 = (\frac12, \frac12)$. Cho đầu vào 1 có xác suất $s$ với $0 < s < 1$. Phân phối đầu ra là $q = (1 - \frac s2, \frac s2)$. Cả hai chữ cái đều có trọng số dương, nên phép kiểm tra đòi hỏi các độ phân kỳ bằng nhau:
$$ D(W_0 \,\Vert\, q) = \log \frac2{2 - s} , \qquad D(W_1 \,\Vert\, q) = \frac12 \log \frac1{2 - s} + \frac12 \log \frac1s . $$
Hai độ phân kỳ này bằng nhau khi và chỉ khi $\frac4{(2 - s)^2} = \frac1{(2 - s) s}$, tức là khi và chỉ khi $4s = 2 - s$. Vậy $s = \frac25$. Phân phối đầu ra là $(\frac45, \frac15)$, và
$$ C = \log \frac54 = 0.3219 . $$
Phép kiểm tra đã được thỏa mãn, nên không cần kiểm tra gì thêm. Chữ cái có nhiễu được dùng trong 40 phần trăm số lần.
:::

Cách làm này dùng được cho mỗi kênh có hai đầu vào và hai hàng khác nhau. Theo phần 3 của @thm:cpty-exists, kênh đó có $C > 0$, nên một phân phối tốt nhất đặt trọng số lên cả hai chữ cái. Với nhiều chữ cái hơn, kế hoạch là: phỏng đoán những chữ cái nào được dùng, tìm $q$ có các độ phân kỳ bằng nhau đối với các chữ cái đó, và kiểm tra rằng các chữ cái khác không có độ phân kỳ lớn hơn. Nếu một chữ cái có độ phân kỳ lớn hơn, hoặc nếu một trọng số tìm được là số âm, thì phỏng đoán đã sai.

::: example ex:cpty-guess (Một phỏng đoán sai)
Cho các hàng là $(1, 0)$, $(0, 1)$ và $(\frac34, \frac14)$. Thử chữ cái thứ nhất và chữ cái thứ ba. Đây là một kênh Z với các đầu ra theo thứ tự thông thường và sai số $\frac34$. Hai độ phân kỳ bằng nhau đối với một phân phối có đầu ra $q = (0.9046, 0.0954)$, và cả hai đều bằng 0.1447. Nhưng chữ cái thứ hai có $D(W_2 \,\Vert\, q) = \log \frac1{0.0954} = 3.39$. Vậy phỏng đoán sai, và phép kiểm tra chỉ ra một chữ cái phải được dùng. Các chữ cái 1 và 2 với trọng số bằng nhau cho $q = (\frac12, \frac12)$ và các độ phân kỳ 1, 1 và $1 - h(\frac14) = 0.189$. Phân phối này qua được phép kiểm tra.
:::

::: check chk:cpty-examples
1. Kênh có các hàng $(\frac12, \frac14, \frac14)$ và $(\frac14, \frac14, \frac12)$ có đối xứng không? Tìm dung lượng của kênh.
2. Một kênh có các hàng là các hoán vị của nhau. Kênh đó có đối xứng không?
3. Đầu ra của một kênh với các đầu vào thuộc $\{0, 1\}$ là $Y = X \cdot Z$, trong đó $Z$ là một bit cân đối độc lập. Dung lượng của kênh là bao nhiêu?
:::
