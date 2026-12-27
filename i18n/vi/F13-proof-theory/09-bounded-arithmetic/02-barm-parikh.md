---
title: "Quy nạp có cận"
source: content/F13-proof-theory/09-bounded-arithmetic/02-barm-parikh.md
source_hash: "e400b1fc"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với lý thuyết chỉ có $+$ và $\cdot$ và chỉ có các công thức bị chặn trong các phép quy nạp của nó. Ta muốn chỉ ra rằng lý thuyết này không chứng minh được rằng $2^x$ tồn tại. Ý tưởng đầu tiên là xem lần lượt từng chứng minh có thể có. Cách này thất bại, vì có quá nhiều chứng minh. Thay vào đó, ta sẽ tìm một định lý về mọi chứng minh của lý thuyết này: bất cứ thứ gì mà các chứng minh ấy chỉ ra là tồn tại đều không lớn hơn giá trị của một hạng thức.

## Lý thuyết $\mathsf{I}\Delta_0$

Nhắc lại từ F2 rằng một công thức trong ngôn ngữ $0, S, +, \cdot, <$ là *bị chặn*, hay là $\Delta_0$, nếu mỗi lượng từ của nó có dạng $\forall y < t$ hoặc $\exists y < t$ với một hạng thức $t$ (@def:pa-delta-zero). Như trong Chương 8, $x \le t$ nghĩa là $x < S(t)$, nên ta cũng được dùng $\le$ trong một cận. Lý thuyết $\mathsf{I}\Delta_0$ có các tiên đề cơ bản từ Q1 đến Q8 của @def:pa-robinson và phép quy nạp cho mọi công thức bị chặn, có tham số. Đây là lý thuyết $\mathsf{I}\Sigma_0$ của @def:frag-sigma-induction. Một lý thuyết có hai tên, và trong các công trình về số học bị chặn, tên thứ nhất là tên thường dùng.

Ta có thể nói gì bằng một công thức bị chặn? Chẳng hạn, ta nói được rằng $y$ là một lũy thừa của hai: mỗi ước của $y$ khác 1 đều chẵn. Viết bằng ký hiệu, đó là
$$ y \ne 0 \; \wedge \; \forall d \le y \, \forall e \le y \; \bigl( d \cdot e = y \wedge d \ne \bar{1} \rightarrow \exists f \le d \;\; f + f = d \bigr) . $$ {#eq:barm-power-of-two}
Nói $y$ là lũy thừa *nào* thì khó hơn.

Một công thức bị chặn chỉ nói về các số nằm dưới giá trị của các cận của nó. Vì vậy nó không nhận ra khi ta cắt bỏ mọi số lớn hơn. Đây sẽ là công cụ chính của chứng minh.

## Định lý Parikh

::: theorem thm:barm-parikh (Parikh) {lean="none: Mathlib không có lý thuyết nào với phép quy nạp cho các công thức bị chặn"}
Cho $\theta(\vec{x}, y)$ là một công thức bị chặn không có biến tự do nào ngoài $\vec{x}$ và $y$. Nếu $\mathsf{I}\Delta_0 \vdash \forall \vec{x} \, \exists y \; \theta(\vec{x}, y)$ thì có một hạng thức $t(\vec{x})$ với
$$ \mathsf{I}\Delta_0 \vdash \forall \vec{x} \, \exists y \le t(\vec{x}) \;\; \theta(\vec{x}, y) . $$
:::

Các hạng thức được dựng từ $\vec{x}$ bằng $0, S, +$ và $\cdot$. Vậy **định lý Parikh** nói rằng: nếu một chứng minh chỉ ra rằng một thứ nào đó tồn tại, thì ta tìm được một thứ như vậy ở dưới một đa thức theo $\vec{x}$. Không đường vòng nào qua các số lớn giúp được gì.

Chứng minh dùng phản chứng và có bốn bước. Giả sử không có hạng thức nào là một cận tốt.

1. Tìm một mô hình có các phần tử $\vec{c}$ sao cho không có $y$ nào nằm dưới giá trị của một hạng thức tại $\vec{c}$ mà thỏa mãn $\theta(\vec{c}, y)$.
2. Cắt mô hình: chỉ giữ lại các phần tử nằm dưới giá trị của các hạng thức.
3. Chỉ ra rằng phần còn lại vẫn là một mô hình của $\mathsf{I}\Delta_0$.
4. Trong phần này không có $y$ nào cho $\vec{c}$. Vậy $\mathsf{I}\Delta_0$ không chứng minh được rằng có một số như vậy.

@fig:barm-parikh minh họa nhát cắt này.

::: figure fig:barm-parikh {fig=f13-barm-parikh width=0.95}
Mô hình $M$ được vẽ như một đường thẳng, từ các phần tử nhỏ ở bên trái đến các phần tử lớn ở bên phải. Phần $I$ chứa $c$ và mọi phần tử nằm dưới giá trị của một hạng thức nào đó tại $c$. Mọi phần tử $y$ có tính chất $\theta(c, y)$ đều nằm bên phải $I$.
:::

::: proof
Giả sử không có hạng thức $t$ nào mà câu $\forall \vec{x} \, \exists y \le t(\vec{x}) \, \theta(\vec{x}, y)$ chứng minh được trong $\mathsf{I}\Delta_0$.

*Bước 1. Mô hình.* Hãy thêm các hằng mới $\vec{c}$ vào ngôn ngữ, và gọi $T$ là lý thuyết $\mathsf{I}\Delta_0$ cùng với các tiên đề
$$ \forall y \le t(\vec{c}) \;\; \neg \theta(\vec{c}, y) \qquad \text{với mỗi hạng thức } t(\vec{x}) . $$ {#eq:barm-parikh-axioms}
Mỗi phần hữu hạn của $T$ đều có một mô hình. Thật vậy, gọi $t_1, \dots, t_r$ là các hạng thức trong những tiên đề mới của phần này, và gọi $t$ là hạng thức $t_1 + \dots + t_r$. Theo giả thiết phản chứng, có một mô hình của $\mathsf{I}\Delta_0$ và các phần tử $\vec{c}$ trong đó sao cho $\neg \theta(\vec{c}, y)$ với mọi $y \le t(\vec{c})$. Mỗi $t_i(\vec{c})$ không vượt quá $t(\vec{c})$, nên mọi tiên đề của phần này đều đúng. Theo tính compact (@thm:lsk-compactness), $T$ có một mô hình $M$.

*Bước 2. Nhát cắt.* Gọi $I$ là tập mọi $a$ trong $M$ sao cho $a \le t(\vec{c})$ với một hạng thức $t(\vec{x})$ nào đó. Khi đó các phần tử $\vec{c}$ thuộc $I$, và nếu $a$ thuộc $I$ thì mọi phần tử nhỏ hơn $a$ cũng thuộc $I$. Nếu $a \le t(\vec{c})$ và $b \le s(\vec{c})$ thì $S(a)$, $a + b$ và $a \cdot b$ không vượt quá các giá trị của $S(t)$, $t + s$ và $t \cdot s$. Vậy $I$ đóng đối với các phép toán, và nó là một cấu trúc cho ngôn ngữ của ta.

*Bước 3. Các công thức bị chặn có cùng ý nghĩa trong $I$ và trong $M$.* Cho $\varphi(\vec{v})$ là một công thức bị chặn và $\vec{a}$ thuộc $I$. Ta khẳng định rằng $\varphi(\vec{a})$ đúng trong $I$ khi và chỉ khi nó đúng trong $M$. Ta chứng minh bằng quy nạp theo $\varphi$. Với các công thức không có lượng từ, khẳng định đúng vì $I$ có các phép toán và thứ tự của $M$. Với các phép nối thì khẳng định là rõ ràng. Bây giờ cho $\varphi$ là $\exists v < s \; \psi(v)$. Giá trị của $s$ thuộc $I$, và mọi phần tử nằm dưới giá trị này cũng thuộc $I$. Vậy $v$ chạy qua cùng những phần tử trong $I$ và trong $M$, và với mỗi phần tử ấy, $\psi(v)$ có cùng ý nghĩa theo giả thiết quy nạp. Trường hợp $\forall v < s$ cũng như vậy.

*Tập $I$ là một mô hình của $\mathsf{I}\Delta_0$.* Sáu trong tám tiên đề cơ bản là các đẳng thức hoặc các phép kéo theo cho mọi phần tử, và chúng vẫn đúng khi có ít phần tử hơn. Hai tiên đề còn lại đòi hỏi một phần tử: Q3 nói rằng mỗi $x \ne 0$ là $S(y)$ với một $y$ nào đó, và Q8 nói rằng $x < y$ khi và chỉ khi $x + S(z) = y$ với một $z$ nào đó. Trong $M$, các phần tử này thỏa $y < x$ và $z < y$, nên chúng thuộc $I$.

Về phép quy nạp, cho $\varphi(x)$ là một công thức bị chặn, với các tham số thuộc $I$. Giả sử trong $I$ ta có $\varphi(0)$, và $\varphi(x) \rightarrow \varphi(S(x))$ với mọi $x$. Cho $a$ thuộc $I$. Xét công thức $x \le a \rightarrow \varphi(x)$ trong $M$. Công thức này bị chặn và đúng với $x = 0$. Nếu nó đúng với $x$ thì nó đúng với $S(x)$: khi $S(x) \le a$, cả hai số đều thuộc $I$, và ở đó ta dùng được giả thiết của ta, vì $\varphi$ có cùng ý nghĩa trong $I$ và trong $M$. Theo phép quy nạp trong $M$, công thức này đúng với $x = a$. Vậy $\varphi(a)$ đúng trong $M$, và do đó đúng trong $I$.

*Bước 4. Mâu thuẫn.* Theo bước 3, mọi điều mà $\mathsf{I}\Delta_0$ chứng minh đều đúng trong $I$. Vậy có một phần tử $d$ của $I$ sao cho $\theta(\vec{c}, d)$ đúng trong $I$, và theo bước 3 cũng đúng trong $M$. Nhưng $d \le t(\vec{c})$ với một hạng thức $t$ nào đó. Điều này mâu thuẫn với @eq:barm-parikh-axioms.
:::

Ta đã dùng ba điều về lý thuyết này: hữu hạn hạng thức đều nằm dưới một hạng thức, các hạng thức tăng theo các đối số của chúng, và mọi tiên đề đều nói về các công thức bị chặn. Một lý thuyết có nhiều ký hiệu hơn cũng có cùng định lý này, chừng nào ba điều ấy vẫn đúng.

Chứng minh cho ta biết rằng có một hạng thức $t$, nhưng không cho biết cách tìm nó từ một chứng minh của $\theta$. @exr:barm-parikh-cuts đưa ra một chứng minh thứ hai, bằng phép khử cắt, và từ chứng minh ấy ta đọc ra được hạng thức.

## Số $2^x$ nằm ngoài tầm với

::: corollary cor:barm-no-exponential (Không có chứng minh rằng $2^x$ tồn tại) {lean="none: Mathlib không có lý thuyết nào với phép quy nạp cho các công thức bị chặn"}
Cho $\psi(x, y)$ là một công thức $\Sigma_1$ sao cho, với mọi số tự nhiên $a$ và $b$, $\psi(a, b)$ đúng khi và chỉ khi $b = 2^a$. Khi đó $\mathsf{I}\Delta_0$ không chứng minh $\forall x \, \exists y \; \psi(x, y)$.
:::

::: proof
Công thức $\psi$ có dạng $\exists z_1 \cdots \exists z_k \, \theta(x, y, \vec{z})$ với $\theta$ bị chặn. Giả sử $\mathsf{I}\Delta_0$ chứng minh $\forall x \, \exists y \, \psi(x, y)$. Nếu $y$ và $\vec{z}$ tồn tại thì cũng có một số $w$ không nhỏ hơn số nào trong các số ấy, chẳng hạn tổng của chúng. Vậy $\mathsf{I}\Delta_0$ chứng minh
$$ \forall x \, \exists w \;\; \exists y \le w \, \exists z_1 \le w \cdots \exists z_k \le w \;\; \theta(x, y, \vec{z}) . $$
Công thức đứng sau $\exists w$ là một công thức bị chặn. Theo @thm:barm-parikh, có một hạng thức $t(x)$ chặn $w$. Các số tự nhiên là một mô hình của $\mathsf{I}\Delta_0$, nên điều này đúng cho chúng: với mỗi $a$ có $b \le t(a)$ và $\vec{z}$ sao cho $\theta(a, b, \vec{z})$. Khi đó $b = 2^a$, và do đó $2^a \le t(a)$ với mọi $a$.

Nhưng các hạng thức không tăng nhanh như vậy. Với mỗi hạng thức $t(x)$, có một $k$ sao cho $t(a) \le (a + 2)^k$ với mọi $a$. Điều này đúng với $0$ và $x$. Nếu nó đúng với $t$ và $s$, với các số mũ $k$ và $l$, thì nó đúng với $S(t)$ với số mũ $k + 1$, với $t + s$ với số mũ $k + l + 1$, và với $t \cdot s$ với số mũ $k + l$. Còn khi $a$ lớn, số $2^a$ lớn hơn $(a + 2)^k$. Đây là một mâu thuẫn.
:::

Hệ quả này nói về mọi công thức $\Sigma_1$ định nghĩa $2^x$. Vì vậy cách viết hàm này không quan trọng: không định nghĩa nào khác làm thay đổi câu trả lời. Đây cũng là điều mà chứng minh của @thm:frag-strict cần cho $n = 0$. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh rằng $2^x$ tồn tại, còn $\mathsf{I}\Delta_0$ thì không.

Thế nhưng $\mathsf{I}\Delta_0$ vẫn có thể nói về $2^x$. Thậm chí có một công thức *bị chặn* đúng khi và chỉ khi $y = 2^x$, và $\mathsf{I}\Delta_0$ chứng minh cho công thức ấy các luật quen thuộc, chẳng hạn $2^{x + 1} = 2^x + 2^x$ khi các lũy thừa tồn tại. Kết quả này bắt nguồn từ J. Bennett năm 1962, còn các chứng minh trong $\mathsf{I}\Delta_0$ là của H. Gaifman và C. Dimitracopoulos [@buss1998fragments, Mục 1.3.1]. Ta không cần kết quả này.

::: example ex:barm-parikh-models (Một mô hình nói lên điều gì)
Một mô hình của $\mathsf{I}\Delta_0$ trong đó $2^x$ không phải lúc nào cũng tồn tại thì trông như thế nào? Lấy một mô hình $M$ của $\mathsf{PA}$ có một phần tử $c$ lớn hơn mọi số tự nhiên. Như trong chứng minh, gọi $I$ là tập mọi $a$ sao cho $a \le (c + 2)^k$ với một số tự nhiên $k$ nào đó. Theo bước 3, $I$ là một mô hình của $\mathsf{I}\Delta_0$. Trong $M$ có một phần tử $2^c$, và nó lớn hơn $(c + 2)^k$ với mỗi $k$. Vậy nó không thuộc $I$. Nhưng $I$ có nhiều lũy thừa của hai: nếu $n$ là độ dài của $c$ thì $2^n, 2^{2n}, 2^{3n}, \dots$ đều thuộc $I$. Những lũy thừa nào bị thiếu? Đó là mọi lũy thừa $2^e$ mà $e > k \cdot n$ với mọi số tự nhiên $k$.

Phần tử $2^{n \cdot n}$ cũng bị thiếu. Điều này trông như một sự tình cờ, nhưng nó sẽ quan trọng trong mục sau.
:::

::: check chk:barm-parikh

1. Trong bước 3 của chứng minh, ta dùng phép quy nạp trong $M$ cho công thức $x \le a \rightarrow \varphi(x)$. Vì sao không dùng cho chính $\varphi(x)$?
2. Lý thuyết $\mathsf{I}\Delta_0$ chứng minh rằng với mỗi $x$ có một $y$ sao cho $y \cdot y \le x < (y + 1) \cdot (y + 1)$. Hạng thức nào chặn $y$?
3. Lý thuyết $\mathsf{I}\Delta_0$ có chứng minh rằng với mỗi $x$ có một lũy thừa của hai lớn hơn $x$ không? Hãy dùng định lý để nói lũy thừa ấy có thể lớn đến đâu.
:::
