---
title: "Phức lập phương đặc biệt"
source: content/G17-geometric-group-theory/11-cube-complexes/05-spcc-special.md
source_hash: "0a588374"
translator: agent
reviewed_by: ""
---

Trong $S_\Gamma$, các siêu phẳng và các chữ cái là một. Với những phức lập phương nào khác, ta có thể dùng các siêu phẳng làm chữ cái? Haglund và Wise phát hiện rằng bốn hình ảnh không được xuất hiện (@fig:spcc-pathologies).

::: figure fig:spcc-pathologies {fig=g17-spcc-pathologies width=1.0}
Bốn hình ảnh bị cấm. Trong (a) và (b), các cạnh có cùng mũi tên được dán với nhau. (a) Một siêu phẳng tự cắt. (b) Một siêu phẳng chỉ có một phía. (c) Một siêu phẳng tự tiếp xúc trực tiếp: hai cạnh song song bắt đầu tại cùng một đỉnh, là điểm đen. Các mũi tên là các cạnh song song. (d) Hai siêu phẳng cắt nhau trong một hình vuông, và tại điểm đen chúng tiếp xúc: ở đó chúng có các cạnh không cùng nằm trên biên của một hình vuông nào. Dải trong (c) cũng có lỗi (d).
:::

::: definition def:spcc-special (Phức lập phương đặc biệt)
Một phức lập phương $X$ có độ cong không dương là một **phức lập phương đặc biệt** nếu nó có các tính chất sau.

1. Không siêu phẳng nào tự cắt.
2. Mỗi siêu phẳng có hai phía.
3. Không siêu phẳng nào tự tiếp xúc trực tiếp: hai cạnh có hướng song song khác nhau không bao giờ bắt đầu tại cùng một đỉnh.
4. Không có hai siêu phẳng nào vừa cắt nhau vừa tiếp xúc. Cho $H$ và $K$ cắt nhau, và cho $e$, $f$ là các cạnh có hướng đối ngẫu với $H$ và $K$, bắt đầu tại cùng một đỉnh $x$. Khi đó $e$ và $f$ được nối với nhau trong phức liên kết của $x$. Vậy chúng là hai cạnh của một hình vuông có một góc tại $x$.
:::

Đây là [@haglundwise2008, Definition 3.2], ở đó tên gọi là A-special. Một cạnh của $H$ có thể kết thúc tại nơi một cạnh song song với nó bắt đầu. Đây là một chỗ tự tiếp xúc *gián tiếp*, và nó được phép.

::: example ex:spcc-special-salvetti (Phức Salvetti là đặc biệt)
Trong một hình vuông của $S_\Gamma$, hai cạnh đối là cùng một khuyên với cùng một hướng. Vậy khuyên có hướng $v$ chỉ song song với chính nó, và có một siêu phẳng cho mỗi $v \in V$. Hình vuông của một cạnh $uv$ có các cạnh $u$ và $v$ với $u \neq v$, và điều này cho tính chất 1. Hơn nữa, $v$ không song song với $\bar v$, và điều này cho tính chất 2. Tính chất 3 đúng vì $v$ không có cạnh song song nào khác. Nếu các siêu phẳng của $u$ và $v$ cắt nhau thì $uv$ là một cạnh của $\Gamma$. Cả bốn cặp $u^{\pm}, v^{\pm}$ đều là góc của hình vuông của nó, và điều này cho tính chất 4. Khuyên $v$ cũng kết thúc tại nơi nó bắt đầu, nên có các chỗ tự tiếp xúc gián tiếp.
:::

Chai Klein với từ $a\,a\,b\,b$ không đặc biệt, theo @ex:spcc-klein.

## Phép đẳng cự địa phương

Một *ánh xạ lập phương* $\varphi \colon Y \to X$ đưa mỗi khối lập phương của $Y$ lên một khối lập phương của $X$ có cùng số chiều bằng một phép đẳng cự. Nó đưa các cạnh có hướng tại một đỉnh $y$ đến các cạnh có hướng tại $\varphi(y)$.

::: definition def:spcc-local-isometry (Phép đẳng cự địa phương)
Cho $X$ và $Y$ là các phức lập phương có độ cong không dương. Một ánh xạ lập phương $\varphi \colon Y \to X$ là một **phép đẳng cự địa phương giữa các phức lập phương** nếu với mỗi đỉnh $y$ của $Y$

1. các cạnh có hướng khác nhau bắt đầu tại $y$ có ảnh khác nhau;
2. cho $e$ và $f$ bắt đầu tại $y$. Nếu các ảnh của chúng được nối với nhau trong phức liên kết của $\varphi(y)$ thì $e$ và $f$ được nối với nhau trong phức liên kết của $y$.
:::

Vậy phức liên kết của $y$ được ánh xạ đơn ánh lên một phức con cảm sinh của phức liên kết của $\varphi(y)$. Tên gọi này xuất phát từ việc một ánh xạ như vậy bảo toàn các khoảng cách nhỏ. Ta chỉ dùng hai tính chất trên. Các ánh xạ phủ là các phép đẳng cự địa phương, và phép nhúng chính tắc $S_\Delta \to S_\Gamma$ với một đồ thị con cảm sinh cũng vậy.

Với đích $S_\Gamma$, một ánh xạ lập phương là một cách gán nhãn. Mỗi cạnh có hướng của $Y$ nhận một chữ cái, và $\bar e$ nhận chữ cái nghịch đảo. Hai cạnh đối của một hình vuông có cùng chữ cái, và hai cạnh liên tiếp có hai chữ cái được nối với nhau. Ngược lại, một cách gán nhãn như vậy cho một ánh xạ. Các hướng của một khối lập phương $n$ chiều có $n$ chữ cái đôi một được nối với nhau, nên khối lập phương có đúng một ảnh. Khi đó hai tính chất trên nói rằng:

- tại mỗi đỉnh, có không quá một cạnh bắt đầu với một chữ cái cho trước;
- hai cạnh bắt đầu tại một đỉnh với hai chữ cái được nối với nhau là hai cạnh của một hình vuông.

::: theorem thm:spcc-special (Haglund và Wise)
Cho $X$ là một phức lập phương có độ cong không dương với hữu hạn siêu phẳng. Gọi $\Gamma$ là đồ thị có các đỉnh là các siêu phẳng của $X$, trong đó hai siêu phẳng được nối với nhau khi và chỉ khi chúng cắt nhau.

1. Nếu $X$ là đặc biệt thì có một phép đẳng cự địa phương $X \to S_\Gamma$.
2. Nếu có một phép đẳng cự địa phương từ $X$ đến $S_{\Gamma'}$ với một đồ thị hữu hạn $\Gamma'$ nào đó, thì $X$ là đặc biệt.
:::

::: proof
1\. Theo tính chất 2 của @def:spcc-special, các cạnh có hướng đối ngẫu với một siêu phẳng $H$ tạo thành hai lớp cạnh song song, và việc đảo hướng đổi lớp này thành lớp kia. Chọn một lớp cho mỗi $H$. Các cạnh của lớp đó nhận chữ cái $H$, và các cạnh ngược của chúng nhận chữ cái $H^{-1}$. Hai cạnh đối của một hình vuông có cùng chữ cái. Hai cạnh liên tiếp của một hình vuông đối ngẫu với hai siêu phẳng cắt nhau. Hai siêu phẳng này khác nhau theo tính chất 1, nên chúng được nối với nhau trong $\Gamma$. Điều này cho một ánh xạ lập phương $\varphi \colon X \to S_\Gamma$.

Nếu hai cạnh có cùng chữ cái bắt đầu tại $x$ thì chúng song song, nên chúng bằng nhau theo tính chất 3. Nếu hai cạnh có hai chữ cái được nối với nhau bắt đầu tại $x$ thì các siêu phẳng của chúng cắt nhau. Vậy chúng là hai cạnh của một hình vuông theo tính chất 4. Do đó $\varphi$ là một phép đẳng cự địa phương.

2\. Lấy các chữ cái từ $S_{\Gamma'}$. Các cạnh song song có cùng chữ cái. Hai cạnh liên tiếp của một hình vuông có hai chữ cái được nối với nhau, và hai chữ cái này thuộc hai đỉnh khác nhau của $\Gamma'$. Vậy chúng không đối ngẫu với cùng một siêu phẳng, và đây là tính chất 1. Một chữ cái không phải là nghịch đảo của chính nó, và điều này cho tính chất 2. Hai cạnh khác nhau bắt đầu tại một đỉnh có hai chữ cái khác nhau, và điều này cho tính chất 3. Nếu $H$ và $K$ cắt nhau thì các chữ cái của chúng được nối với nhau, vì điều này đúng trong hình vuông nơi chúng cắt nhau. Vậy hai cạnh đối ngẫu với chúng và bắt đầu tại một đỉnh là hai cạnh của một hình vuông, và đây là tính chất 4.
:::

Bây giờ ta so sánh các nhóm. Một vòng trong $X$ có thể được biến dạng thành một đường đi theo các cạnh, và các chữ cái dọc theo đường đi này cho ảnh của nó trong $A_\Gamma$.

::: lemma lem:spcc-lift (Nâng các biến đổi của từ)
Cho $\varphi \colon X \to S_\Gamma$ là một phép đẳng cự địa phương, và cho $p$ là một đường đi theo các cạnh trong $X$ với từ $w$. Cho $w'$ có được từ $w$ bằng một phép đổi chỗ hoặc một phép giản ước. Khi đó có một đường đi theo các cạnh với từ $w'$ có cùng hai đầu mút và đồng luân với $p$.
:::

::: proof
Cho $p$ đi qua $e$ rồi qua $f$, với các chữ cái $x$ và $y$, và cho $q$ là đỉnh nằm giữa chúng. Các cạnh $\bar e$ và $f$ bắt đầu tại $q$ với các chữ cái $x^{-1}$ và $y$.

Cho $x$ và $y$ được nối với nhau. Khi đó $\bar e$ và $f$ là hai cạnh của một hình vuông. Thay $e, f$ bằng hai cạnh còn lại của nó. Hai cạnh đối có cùng chữ cái, nên từ mới là $y\,x$. Cho $y = x^{-1}$. Khi đó $\bar e$ và $f$ bắt đầu tại $q$ với cùng chữ cái, nên $f = \bar e$, và ta có thể xóa cả hai.
:::

::: corollary cor:spcc-embedding (Phép nhúng)
Cho $\varphi \colon X \to S_\Gamma$ là một phép đẳng cự địa phương và $x$ là một đỉnh của $X$. Khi đó $\varphi_* \colon \pi_1(X, x) \to A_\Gamma$ là đơn ánh. Một phần tử $g$ thuộc ảnh khi và chỉ khi một từ rút gọn nào đó của $g$ là từ của một đường đi khép kín theo các cạnh tại $x$. Khi đó mỗi từ rút gọn của $g$ đều là một từ như vậy.

Vậy nhóm cơ bản của một phức lập phương đặc biệt với hữu hạn siêu phẳng, chẳng hạn một phức compact, là một nhóm con của một nhóm Artin vuông góc. Nó không xoắn.
:::

::: proof
Cho một đường đi khép kín theo các cạnh tại $x$ có từ $w$, và cho $w = 1$ trong $A_\Gamma$. Theo @thm:spcc-normal-form, các phép đổi chỗ và các phép giản ước dẫn từ $w$ đến từ rỗng. Theo @lem:spcc-lift, đường đi này đồng luân với đường đi hằng. Nếu $g$ là ảnh của một đường đi khép kín thì các biến đổi ấy cho một đường đi khép kín với một từ rút gọn của $g$. Các phép đổi chỗ tiếp theo cho mọi từ rút gọn. Khẳng định cuối cùng suy ra từ @thm:spcc-special và @cor:spcc-subgroups.
:::

Chứng minh này không dùng khoảng cách nào. Một phép đẳng cự địa phương tổng quát giữa các phức lập phương có độ cong không dương cũng là đơn ánh trên các nhóm. Chứng minh của điều đó dùng @thm:catz-cartan-hadamard, vì các đường trắc địa địa phương trong một không gian CAT(0) là các đường trắc địa.

::: example ex:spcc-genus-two (Một mặt giống 2)
Gọi $\Theta$ là đồ thị có hai đỉnh và ba cạnh giữa chúng. Trong $\Theta \times \Theta$, cho $1, 3, 5$ là các cạnh của nhân tử thứ nhất và $2, 4, 6$ là các cạnh của nhân tử thứ hai. Lấy sáu hình vuông $1 \times 2$, $3 \times 2$, $3 \times 4$, $5 \times 4$, $5 \times 6$ và $1 \times 6$, tức là $i$ và $i + 1$ theo modulo $6$ (@fig:spcc-special). Chúng chứa tất cả $4$ đỉnh và tất cả $12$ cạnh của $\Theta \times \Theta$.

Tại mỗi đỉnh có sáu cạnh bắt đầu, một cạnh cho mỗi $i$, và $i$ được nối với $i + 1$. Vậy phức liên kết là một vòng có sáu cạnh. Do đó các hình vuông tạo thành một mặt đóng $X$ có độ cong không dương, với $\chi(X) = 4 - 12 + 6 = -2$. Định hướng mỗi hình vuông theo thứ tự của hai nhân tử. Hai hình vuông kề nhau nhận hai định hướng ngược nhau, nên ta đổi định hướng của hình vuông thứ hai, thứ tư và thứ sáu. Mặt này định hướng được và có giống $2$.

Hai cạnh mang số $i$ song song với nhau, nên có sáu siêu phẳng $H_1, \dots, H_6$, tất cả đều là các đường tròn có độ dài $2$. Ở đây $H_i$ và $H_{i+1}$ cắt nhau. Mọi điều kiện của @def:spcc-special đều đúng, vì mỗi $H_i$ chỉ có một cạnh bắt đầu tại một đỉnh cho trước, và $i$, $i + 1$ được nối với nhau trong mỗi phức liên kết. Vậy $\Gamma$ là chu trình có sáu đỉnh, và nhóm của mặt này là một nhóm con của $A_\Gamma$.
:::

::: figure fig:spcc-special {fig=g17-spcc-special width=1.0}
(a) Sáu hình vuông của @ex:spcc-genus-two xếp thành một dãy bậc thang. Các số là tên của các cạnh, và các cạnh có cùng số và cùng mũi tên được dán với nhau. Các đường tô màu là các siêu phẳng. (b) Đồ thị cắt nhau của các siêu phẳng là một chu trình có sáu đỉnh.
:::

Một phức lập phương compact $X$ *có tính đặc biệt ảo (virtually special)* nếu một phủ hữu hạn nào đó của nó là đặc biệt. Khi đó $\pi_1(X)$ có một nhóm con chỉ số hữu hạn là nhóm con của một nhóm Artin vuông góc.

::: check chk:spcc-special
1. Một mặt xuyến là một hình vuông với từ $[a, b]$. Nó có đặc biệt không, và $\Gamma$ là gì?
2. Điều kiện nào trong bốn điều kiện có thể sai trong một đồ thị (một phức lập phương $1$ chiều)? Với một đồ thị hữu hạn, @thm:spcc-special cho nhóm $A_\Gamma$ nào?
:::
