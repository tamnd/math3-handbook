---
title: Giống và sự phân loại các mặt
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/05-ggb-genus.md
source_hash: "4f9215f4"
translator: agent
reviewed_by: ""
---

Lấy một mặt cầu, khoét hai lỗ tròn nhỏ trên nó, và nối mép của hai lỗ bằng một ống. Kết quả trông giống một mặt xuyến. Mỗi ống như vậy là một quai. Một mặt cầu có hai quai trông giống một chiếc bánh quy xoắn có hai lỗ. Trong mục này ta đếm xem một quai làm gì với đặc trưng Euler, và ta phát biểu định lý rằng mọi mặt compact trong không gian là một mặt cầu có gắn quai.

## Dán các miền

Định lý Gauss-Bonnet cho một quy tắc tính $\chi$ khi ta dán hai miền dọc theo biên của chúng, không cần một phép tam giác phân chung.

::: lemma lem:ggb-gluing (Dán các miền)
Cho $R_1$ và $R_2$ là các miền chính quy của một mặt định hướng. Giả sử $R_1 \cap R_2$ là hợp của một số đường cong biên của $R_1$, rằng chúng cũng là các đường cong biên của $R_2$, và rằng chúng là các đường cong đóng trơn. Khi đó $R = R_1 \cup R_2$ là một miền chính quy, và
$$ \chi(R) = \chi(R_1) + \chi(R_2) . $$ {#eq:ggb-gluing}
:::

::: proof
Gần một đường cong chung $C$, miền $R_1$ nằm ở một phía của $C$ và $R_2$ ở phía kia, nên $C$ nằm bên trong $R$, và các đường cong biên của $R$ là các đường cong biên còn lại của $R_1$ và của $R_2$. Vậy $R$ là một miền chính quy. Cộng @eq:ggb-gauss-bonnet-region cho $R_1$ và cho $R_2$. Mỗi miền nằm bên trái biên định hướng dương của nó, nên hai miền chạy qua $C$ theo hai hướng ngược nhau, và các tích phân của $\kappa_g$ dọc theo $C$ triệt tiêu nhau, như trong chứng minh của @thm:ggb-gauss-bonnet-region. Một đường cong trơn không có góc ngoài nào khác $0$. Các tích phân của $K$ trên $R_1$ và $R_2$ cộng lại bằng tích phân trên $R$, vì $C$ có diện tích $0$. Phần còn lại là @eq:ggb-gauss-bonnet-region cho $R$, với $2\pi(\chi(R_1) + \chi(R_2))$ ở vế phải. Theo @thm:ggb-chi-invariant, đại lượng này bằng $2\pi\chi(R)$.
:::

Chẳng hạn, mặt cầu đơn vị là một dải giữa hai vĩ tuyến được dán với hai chỏm. Bổ đề cho $2 = \chi(\text{band}) + 1 + 1$, nên một dải có $\chi = 0$, như ta đã tìm thấy trong @ex:ggb-region-worked. Tương tự, cho $P_k$ là mặt cầu đơn vị bỏ đi phần trong của $k$ chỏm rời nhau. Khi đó $S^2$ là $P_k$ được dán với $k$ chỏm, nên
$$ \chi(P_k) = 2 - k . $$ {#eq:ggb-holes}

## Quai và giống

::: definition def:ggb-genus (Quai và giống)
Cho $S$ là một mặt compact liên thông. Một **quai** của $S$ là một miền chính quy $H \subseteq S$ có hai đường cong biên trơn, sao cho một vi phôi từ một lân cận của $H$ lên một lân cận của dải $Z = \{ x^2 + y^2 = 1, \ 0 \le z \le 1 \}$ của mặt trụ ánh xạ $H$ lên $Z$. Mặt $S$ có **giống** $g$ nếu nó chứa $g$ quai rời nhau $H_1, \dots, H_g$ sao cho $S$ bỏ đi phần trong của các quai vi phôi, theo cùng nghĩa đó, với mặt cầu có $2g$ lỗ $P_{2g}$.
:::

Mặt cầu có giống $0$, không có quai nào. Mặt xuyến tròn xoay có giống $1$: nửa trong $\cos v \le 0$ của nó là một quai, và nửa ngoài $\cos v \ge 0$ của nó là một dải, vi phôi với $P_2$. Một hình lập phương bị khoan một lỗ vuông xuyên qua, với các cạnh được bo tròn, có giống $1$. Một tập không phải là mặt compact thì không có giống theo nghĩa này. Hai mặt cầu tiếp xúc nhau tại một điểm không tạo thành một mặt, vì không có lân cận nào của điểm tiếp xúc là đồ thị của một hàm trên một mặt phẳng.

Với mỗi $g \ge 1$ có một mặt $\Sigma_g$ giống $g$ trong $\mathbb{R}^3$. Lấy $g$ mặt xuyến tròn xoay có tâm trên trục $x$, mỗi mặt gần mặt kế tiếp tới mức chúng chồng lên nhau, và bo tròn các mép nơi chúng gặp nhau. @fig:ggb-genus cho thấy các mặt này với $g = 0, 1, 2, 3$. Thành trong của mỗi lỗ là một quai, và phần còn lại là một mặt cầu có $2g$ lỗ.

::: figure fig:ggb-genus {fig=g3-ggb-genus width=1.0}
Các mặt đóng giống $0$, $1$, $2$ và $3$. Dải sẫm màu hơn trên thành trong của mỗi lỗ là một quai. Bỏ đi các quai, mỗi mặt là một mặt cầu có $2g$ lỗ. Dưới mỗi mặt là đặc trưng Euler $2 - 2g$ và độ cong toàn phần $4\pi(1 - g)$ của nó.
:::

::: proposition prop:ggb-genus-chi (Giống và đặc trưng Euler)
Một mặt compact liên thông giống $g$ có $\chi(S) = 2 - 2g$. Vậy giống của nó được xác định bởi $S$, và
$$ \iint_S K\,dA = 4\pi(1 - g) . $$ {#eq:ggb-genus-total}
:::

::: proof
Mỗi quai $H_i$ có $\chi(H_i) = \chi(Z) = 0$, theo @thm:ggb-chi-invariant và mục 4 của @ex:ggb-chi-values. Phần còn lại $P$ của $S$ có $\chi(P) = \chi(P_{2g}) = 2 - 2g$, theo @thm:ggb-chi-invariant và @eq:ggb-holes. Dán các quai vào $P$ lần lượt từng quai một. Mỗi quai gặp phần còn lại dọc theo hai đường cong biên của nó, vốn trơn. Theo @lem:ggb-gluing mỗi bước thêm $0$, nên $\chi(S) = 2 - 2g$. Khi đó $g = (2 - \chi(S))/2$ chỉ phụ thuộc vào $S$, và @thm:ggb-gauss-bonnet cho @eq:ggb-genus-total.
:::

Các phép đếm trên các mặt voxel trong @sec:ggb-discrete cho thấy cùng quy luật đó cho các lưới. Một phép đếm tam giác cho thấy vì sao một quai tốn $2$. Bỏ hai tam giác không chạm nhau khỏi một mặt đã được tam giác phân, và nối biên của chúng bằng một ống làm từ sáu tam giác, như trên mặt bên của một hình lăng trụ. Ống không thêm đỉnh nào, nó thêm $3$ cạnh dọc theo ống và $3$ đường chéo, và nó thêm $6$ tam giác trong khi $2$ tam giác bị bỏ đi. Vậy $V - E + F$ thay đổi $0 - 6 + 4 = -2$.

## Sự phân loại

Có phải mọi mặt compact là một mặt cầu có gắn quai? Đúng vậy, và khẳng định này là **định lý phân loại mặt compact**. Nó được tìm ra vào thế kỷ mười chín, bởi Möbius [@mobius1863] cùng những người khác, và các chứng minh đầy đủ đầu tiên của nó dùng các phép tam giác phân của Radó. Ta phát biểu nó, và chứng minh nằm trong Cuốn G5.

::: theorem thm:ggb-classification (Phân loại các mặt compact)
Mọi mặt compact liên thông trong $\mathbb{R}^3$ có một giống $g \ge 0$. Hai mặt compact liên thông trong $\mathbb{R}^3$ vi phôi với nhau khi và chỉ khi chúng có cùng giống, và do đó khi và chỉ khi chúng có cùng đặc trưng Euler.
:::

Một mặt compact trong $\mathbb{R}^3$ là định hướng được [@samelson1969], nên định hướng mà chương này giả thiết không phải là một hạn chế đối với chúng. Định lý cùng với @prop:ggb-genus-chi nói rằng $\chi(S)$ chỉ nhận các giá trị $2, 0, -2, -4, \dots$, và rằng một số này quyết định hình dạng của $S$ sai khác một vi phôi.

::: proposition prop:ggb-positive-sphere (Độ cong dương cho một mặt cầu)
Một mặt compact liên thông có $K > 0$ ở mọi nơi vi phôi với mặt cầu.
:::

::: proof
Độ cong toàn phần dương, nên $\chi(S) > 0$ theo @thm:ggb-gauss-bonnet. Theo @thm:ggb-classification, $S$ có một giống $g$, và $2 - 2g > 0$ theo @prop:ggb-genus-chi. Vậy $g = 0$, và theo @def:ggb-genus mặt $S$ vi phôi với $P_0 = S^2$.
:::

## Các đường trắc địa đóng trên một mặt có độ cong dương

Trên mặt xuyến tròn xoay, hai kinh tuyến $u = u_1$ và $u = u_2$ là các đường trắc địa đóng không cắt nhau. Trên mặt cầu đơn vị, hai đường tròn lớn luôn cắt nhau. Mệnh đề tiếp theo nói rằng mặt cầu là điển hình cho $K > 0$.

::: proposition prop:ggb-closed-geodesics-meet (Các đường trắc địa đóng cắt nhau khi K > 0)
Cho $S$ là một mặt compact liên thông có $K > 0$. Khi đó hai đường trắc địa đóng đơn bất kỳ của $S$ cắt nhau.
:::

::: proof
Trước hết cho $\boldsymbol{\gamma}$ là một đường trắc địa đóng đơn. Theo @prop:ggb-positive-sphere có một vi phôi $\psi$ từ $S$ lên $S^2$. Chọn một điểm $\mathbf{q}$ của $S^2$ không nằm trên $\psi(\boldsymbol{\gamma})$. Phép chiếu nổi từ $\mathbf{q}$ ánh xạ $S^2 \setminus \{\mathbf{q}\}$ lên mặt phẳng (@prop:rsf-stereographic), và nó ánh xạ $\psi(\boldsymbol{\gamma})$ lên một đường cong đóng đơn. Theo [[jordan-curve-theorem|định lý đường cong Jordan]] (@thm:jordan-curve), mặt phẳng bỏ đi đường cong này có hai phần liên thông, phần trong và phần ngoài, và đường cong là biên của mỗi phần. Vậy $S$ bỏ đi $\boldsymbol{\gamma}$ có hai phần liên thông, một phần chứa điểm $\psi^{-1}(\mathbf{q})$, và bao đóng $R_1$ và $R_2$ của chúng là các miền chính quy có đường cong biên duy nhất $\boldsymbol{\gamma}$. Trên $\boldsymbol{\gamma}$ ta có $\kappa_g = 0$ và không có góc ngoài nào, nên @thm:ggb-gauss-bonnet-region cho $\iint_{R_i} K\,dA = 2\pi\chi(R_i)$. Cả hai tích phân đều dương, nên $\chi(R_1) \ge 1$ và $\chi(R_2) \ge 1$. Tổng của chúng là $\frac{1}{2\pi}\iint_S K\,dA = \chi(S) = 2$. Vậy
$$ \iint_{R_1} K\,dA = \iint_{R_2} K\,dA = 2\pi . $$ {#eq:ggb-half-curvature}
Mỗi đường trắc địa đóng đơn cắt $S$ thành hai miền có độ cong toàn phần $2\pi$.

Bây giờ giả sử $\boldsymbol{\gamma}$ và $\boldsymbol{\delta}$ là các đường trắc địa đóng đơn không cắt nhau. Cho $Q_1$ và $Q_2$ là hai miền của $\boldsymbol{\delta}$. Tập liên thông $\boldsymbol{\gamma}$ nằm trong một trong hai phần của $S$ bỏ đi $\boldsymbol{\delta}$. Đánh số chúng sao cho $\boldsymbol{\gamma}$ không gặp $Q_1$. Khi đó $Q_1$ là một tập liên thông không gặp $\boldsymbol{\gamma}$, nên nó nằm trong phần trong của $R_1$ hoặc của $R_2$, chẳng hạn của $R_1$. Tập $Q_1$ compact và không gặp $\boldsymbol{\gamma}$, nên có một lân cận của $\boldsymbol{\gamma}$ không gặp $Q_1$. Lân cận này chứa các điểm thuộc phần trong của $R_1$, vì $\boldsymbol{\gamma}$ là biên của phần trong của $R_1$. Vậy $R_1 \setminus Q_1$ chứa một tập mở khác rỗng $W$. Vì $K > 0$,
$$ \iint_{R_1} K\,dA \ge \iint_{Q_1} K\,dA + \iint_{W} K\,dA > \iint_{Q_1} K\,dA . $$
Theo @eq:ggb-half-curvature cả hai vế của bất đẳng thức này đều bằng $2\pi$, điều này là không thể. Vậy $\boldsymbol{\gamma}$ và $\boldsymbol{\delta}$ cắt nhau.
:::

::: example ex:ggb-genus-worked (Một ví dụ cụ thể: độ cong của một mặt giống 2)
Cho $S$ là một mặt giống $2$, như mặt thứ ba của @fig:ggb-genus. Khi đó $\chi(S) = 2 - 4 = -2$, và @thm:ggb-gauss-bonnet cho $\iint_S K\,dA = -4\pi$, bất kể hình dạng của $S$. Mặt này có các điểm với $K > 0$ (@thm:gcv-compact-elliptic). Cho $A \ge 0$ là tích phân của $K$ trên phần mà $K > 0$. Khi đó tích phân của $K$ trên phần mà $K < 0$ là $-4\pi - A$, nên nó nhiều nhất bằng $-4\pi$. Thực ra $A \ge 4\pi$, như @exr:ggb-genus-two-total giải thích, và khi đó phần mà $K < 0$ có tổng nhiều nhất bằng $-8\pi$.
:::

::: pitfall pit:ggb-genus-holes
Giống đếm các quai, không phải các lỗ theo nghĩa thông thường. Miền $P_k$ có $k$ lỗ, nhưng nó không phải là một mặt compact, vì nó có các đường cong biên, và nó không có giống. Mặt của một chiếc cốc đặc có một quai có giống $1$: bỏ quai đi, chiếc cốc là một mặt cầu có hai lỗ, và quai bịt chúng lại.
:::

::: check chk:ggb-genus
1. Một mặt compact có $\iint K\,dA = -12\pi$. Giống của nó bằng bao nhiêu?
2. Dùng @lem:ggb-gluing để tìm $\chi$ của mặt cầu đơn vị bỏ đi phần trong của ba chỏm rời nhau.
3. Hai kinh tuyến của mặt xuyến không cắt nhau. Vì sao điều này không mâu thuẫn với @prop:ggb-closed-geodesics-meet?
:::
