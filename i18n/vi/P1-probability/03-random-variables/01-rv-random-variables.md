---
title: Biến ngẫu nhiên
source: content/P1-probability/03-random-variables/01-rv-random-variables.md
source_hash: "f40f4edd"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc đỏ và một con xúc xắc xanh, như ở Chương 1, và gọi $S$ là tổng hai số. Với kết cục $\omega = (2, 5)$, ta được $S(\omega) = 7$. Biến cố “tổng không vượt quá 4” là tập các $\omega$ với $S(\omega) \le 4$. Nó có sáu phần tử, từ $(1, 1)$ đến $(3, 1)$, nên $\mathbb{P}(S \le 4) = \frac16$.

Ví dụ nào cũng có cùng một khuôn mẫu. Một số $X(\omega)$ phụ thuộc vào kết cục, và một mệnh đề về số đó, chẳng hạn “$X \le 4$”, chọn ra một tập kết cục. Theo ngôn ngữ của F1, tập này là [[preimage|nghịch ảnh]] của tập $(-\infty, 4]$ qua hàm $X$. Ta cần xác suất của nó, nên nó phải là một biến cố.

## Hàm đo được và biến ngẫu nhiên

Ta viết $\{X \in B\}$ cho tập $X^{-1}(B) = \{\omega \in \Omega : X(\omega) \in B\}$, và viết tương tự $\{X \le x\}$, $\{X = x\}$ và $\{a < X \le b\}$. Khi tập đó là một biến cố, ta viết $\mathbb{P}(X \in B)$ cho xác suất của nó, bỏ đi dấu ngoặc nhọn.

::: definition def:rv-measurable-function (Hàm đo được)
Cho $(\Omega, \mathcal{F})$ là một không gian đo được. Một hàm $X : \Omega \to \mathbb{R}$ là một **hàm đo được** nếu $X^{-1}(B) \in \mathcal{F}$ với mọi tập Borel $B \in \mathcal{B}(\mathbb{R})$.
:::

::: lean def:rv-measurable-function
:::

::: definition def:random-variable (Biến ngẫu nhiên)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất. Một **biến ngẫu nhiên** là một hàm đo được $X : \Omega \to \mathbb{R}$. Như vậy với mọi tập Borel $B$, $\{X \in B\}$ là một biến cố và $\mathbb{P}(X \in B)$ có nghĩa.
:::

::: lean def:random-variable
:::

Định nghĩa đòi hỏi điều kiện cho mọi tập Borel, và có rất nhiều tập Borel. Kết quả sau cho thấy chỉ cần các nửa đường thẳng $(-\infty, x]$ là đủ. Vậy điều kiện “$\{X \le x\}$ là một biến cố với mọi $x$” là điều kiện đúng đắn. Đó chính là điều kiện để các số $\mathbb{P}(X \le x)$ tồn tại, và từ nó suy ra mọi biến cố $\{X \in B\}$ khác.

::: proposition prop:rv-halflines (Chỉ cần các nửa đường thẳng)
Cho $(\Omega, \mathcal{F})$ là một không gian đo được và $X : \Omega \to \mathbb{R}$ là một hàm. Khi đó $X$ đo được khi và chỉ khi $\{X \le x\} \in \mathcal{F}$ với mọi $x \in \mathbb{R}$.
:::

::: proof
Nếu $X$ đo được thì $\{X \le x\} = X^{-1}((-\infty, x])$ thuộc $\mathcal{F}$, vì một nửa đường thẳng là một tập Borel.

Ngược lại, giả sử $\{X \le x\} \in \mathcal{F}$ với mọi $x$, và gọi $\mathcal{G}$ là họ các tập $B \subseteq \mathbb{R}$ với $X^{-1}(B) \in \mathcal{F}$. Ta chứng minh $\mathcal{G}$ là một σ-đại số trên $\mathbb{R}$. Trước hết, $X^{-1}(\mathbb{R}) = \Omega \in \mathcal{F}$. Tiếp theo, nghịch ảnh bảo toàn phần bù và hợp:
$$ X^{-1}(\mathbb{R} \setminus B) = \Omega \setminus X^{-1}(B), \qquad X^{-1}\Big(\bigcup_n B_n\Big) = \bigcup_n X^{-1}(B_n) . $$
Do đó nếu $B$ và $B_1, B_2, \ldots$ thuộc $\mathcal{G}$ thì $\mathbb{R} \setminus B$ và $\bigcup_n B_n$ cũng thuộc họ đó, vì $\mathcal{F}$ là một σ-đại số.

Theo giả thiết, $\mathcal{G}$ chứa mọi nửa đường thẳng $(-\infty, x]$. Ta chứng minh nó chứa mọi khoảng. Với $a < b$,
$$ (a, b] = (-\infty, b] \setminus (-\infty, a], \qquad (a, b) = \bigcup_{n} \big(a, b - \tfrac1n\big], \qquad [a, b] = \bigcap_{n} \big(a - \tfrac1n, b\big] , $$
trong đó hợp và giao lấy theo các $n$ với $\frac1n < b - a$. Một σ-đại số đóng với phép lấy hiệu, hợp đếm được và giao đếm được, nên các khoảng này thuộc $\mathcal{G}$. Tương tự, $[a, b) = \bigcap_n (a - \frac1n, b)$, và các khoảng không bị chặn là hợp đếm được của các khoảng bị chặn. Vậy $\mathcal{G}$ là một σ-đại số chứa mọi khoảng. Theo @prop:ps-generated, σ-đại số Borel là σ-đại số nhỏ nhất như vậy, nên $\mathcal{B}(\mathbb{R}) \subseteq \mathcal{G}$. Điều này nói rằng $X^{-1}(B) \in \mathcal{F}$ với mọi tập Borel $B$.
:::

::: lean prop:rv-halflines
:::

Chứng minh vẫn đúng nếu thay $\{X \le x\}$ bằng $\{X < x\}$, hoặc bằng $\{X > x\}$ (@exr:rv-halflines-other).

::: example ex:rv-examples (Các biến ngẫu nhiên)
1. Trên một không gian mẫu hữu hạn hoặc đếm được với $\mathcal{F} = \mathcal{P}(\Omega)$, mọi hàm $X : \Omega \to \mathbb{R}$ đều là biến ngẫu nhiên, vì mọi tập kết cục đều là biến cố. Tổng hai con xúc xắc và số lần ra mặt ngửa trong ba lần tung là những ví dụ như vậy.
2. Cho $A$ là một biến cố. Hàm chỉ thị $1_A$ bằng 1 trên $A$ và bằng 0 ngoài $A$. Tập $\{1_A \le x\}$ là $\varnothing$ khi $x < 0$, là $A^c$ khi $0 \le x < 1$ và là $\Omega$ khi $x \ge 1$. Cả ba tập đều là biến cố, nên $1_A$ là một biến ngẫu nhiên.
3. Cho $\omega$ đều trên $[0, 1]$, như ở Chương 1, và $X(\omega) = \omega^2$. Với $0 \le x \le 1$, ta có $\{X \le x\} = [0, \sqrt{x}]$, một khoảng, nên là một biến cố. Với $x < 0$ tập đó là $\varnothing$, và với $x > 1$ nó là $[0, 1]$. Vậy $X$ là một biến ngẫu nhiên, và $\mathbb{P}(X \le x) = \sqrt{x}$ với $0 \le x \le 1$.
:::

Một phản ví dụ cho thấy điều gì có thể sai. Gieo một con xúc xắc, vậy $\Omega = \{1, \ldots, 6\}$, nhưng lấy σ-đại số nhỏ $\mathcal{F} = \{\varnothing, \{1, 3, 5\}, \{2, 4, 6\}, \Omega\}$. Hãy hình dung một người bạn chỉ cho bạn biết số đó lẻ hay chẵn. Hàm $X(\omega) = \omega$ không phải là một biến ngẫu nhiên trên $(\Omega, \mathcal{F})$, vì $\{X \le 1\} = \{1\}$ không thuộc $\mathcal{F}$. Hàm $Y$ với $Y = 1$ trên các số lẻ và $Y = 0$ trên các số chẵn là một biến ngẫu nhiên. Như vậy tính đo được nói rằng giá trị của $X$ được biết từ thông tin chứa trong $\mathcal{F}$. Trong các mô hình có vô hạn kết cục của Chương 1, rất khó xây dựng một hàm không đo được: việc đó cần đến một tập như tập Vitali của @sec:ps-vitali.

## Biến ngẫu nhiên mới từ các biến ngẫu nhiên cũ

Ta luôn cộng, nhân và so sánh các biến ngẫu nhiên. Kết quả sau cho thấy làm như vậy là an toàn.

::: proposition prop:rv-sums (Tổng, bội và giá trị lớn nhất)
Cho $X$ và $Y$ là các biến ngẫu nhiên trên $(\Omega, \mathcal{F}, \mathbb{P})$ và $c \in \mathbb{R}$. Khi đó $cX$, $X + Y$, $\max(X, Y)$ và $\min(X, Y)$ là các biến ngẫu nhiên.
:::

::: proof
Với $cX$: nếu $c > 0$ thì $\{cX \le x\} = \{X \le x / c\}$, một biến cố. Nếu $c = 0$, tập đó là $\varnothing$ hoặc $\Omega$. Nếu $c < 0$ thì $\{cX \le x\} = \{X \ge x / c\}$, phần bù của $\{X < x / c\}$. Đây là một biến cố, vì $\{X < y\} = \bigcup_n \{X \le y - \frac1n\}$.

Với giá trị lớn nhất, $\max(X, Y) \le x$ khi và chỉ khi $X \le x$ và $Y \le x$, nên $\{\max(X, Y) \le x\} = \{X \le x\} \cap \{Y \le x\}$. Với giá trị nhỏ nhất, $\{\min(X, Y) \le x\} = \{X \le x\} \cup \{Y \le x\}$.

Với tổng, ta dùng điều kiện với dấu $<$ của @exr:rv-halflines-other. Ta khẳng định rằng
$$ \{X + Y < x\} = \bigcup_{q \in \mathbb{Q}} \big(\{X < q\} \cap \{Y < x - q\}\big) . $$
Nếu $X(\omega) < q$ và $Y(\omega) < x - q$ thì $X(\omega) + Y(\omega) < x$. Ngược lại, nếu $X(\omega) + Y(\omega) < x$ thì $X(\omega) < x - Y(\omega)$, và có một số hữu tỉ $q$ nằm giữa hai số này. Khi đó $X(\omega) < q$ và $Y(\omega) < x - q$. Hợp được lấy trên tập đếm được $\mathbb{Q}$, nên nó là một biến cố.
:::

::: lean prop:rv-sums
:::

Các tích, như $XY$ và $X^2$, cũng là biến ngẫu nhiên (@exr:rv-products), và $g(X)$ cũng vậy với mọi hàm $g$ liên tục hoặc đơn điệu (@sec:rv-transformations). Trong thực hành, mọi hàm của các biến ngẫu nhiên mà bạn viết ra được bằng các phép toán thông thường đều là biến ngẫu nhiên.

::: example ex:rv-dice-max (Ví dụ mẫu: số lớn hơn của hai con xúc xắc)
Gieo hai con xúc xắc và gọi $M$ là số lớn hơn, tức là $M = \max(X_1, X_2)$ với $X_1$ và $X_2$ là hai số nhận được. Biến cố $\{M \le k\}$ là $\{X_1 \le k\} \cap \{X_2 \le k\}$, hình vuông gồm $k^2$ kết cục có cả hai số không vượt quá $k$. Vậy $\mathbb{P}(M \le k) = \frac{k^2}{36}$ với $k = 1, \ldots, 6$. Khi đó
$$ \mathbb{P}(M = k) = \mathbb{P}(M \le k) - \mathbb{P}(M \le k - 1) = \frac{k^2 - (k - 1)^2}{36} = \frac{2k - 1}{36} . $$
Sáu số $\frac{1}{36}, \frac{3}{36}, \ldots, \frac{11}{36}$ này có tổng bằng 1, đúng như phải thế. Phương pháp “trước hết tìm $\{M \le k\}$, sau đó lấy hiệu” dùng được vì biến cố ứng với giá trị lớn nhất là một giao. Ta dùng lại nó cho các biến liên tục ở @exr:rv-max-uniforms.
:::

::: pitfall pit:rv-not-random (Biến ngẫu nhiên không ngẫu nhiên)
Một biến ngẫu nhiên là một hàm cố định. Quy tắc $\omega \mapsto X(\omega)$ không có gì ngẫu nhiên: sự may rủi nằm ở việc chọn $\omega$. Vì vậy “$X = 3$” không phải là một mệnh đề đúng hoặc sai. Nó là một biến cố, một tập kết cục, và nó có một xác suất. Cũng đừng nhầm $X$, một hàm, với $x$, một số: trong $\mathbb{P}(X \le x)$, chữ $x$ là một số cố định còn $X$ là biến ngẫu nhiên.
:::

::: check chk:rv-random-variables
1. Tung một đồng xu ba lần, gọi $X$ là số lần ra mặt ngửa và $Y$ là thứ tự của lần tung ra mặt ngửa đầu tiên, với $Y = 0$ khi không có mặt ngửa nào. Liệt kê các kết cục của $\{X = 1\}$ và của $\{Y = 2\}$, và tìm $\mathbb{P}(X = Y)$.
2. Trên $\Omega = \{1, 2, 3, 4\}$ với $\mathcal{F} = \{\varnothing, \{1, 2\}, \{3, 4\}, \Omega\}$, hàm nào trong các hàm sau là biến ngẫu nhiên: $X(\omega) = \omega$, $Y(\omega) = \lfloor (\omega + 1) / 2 \rfloor$, $Z(\omega) = 5$?
3. Chứng minh rằng $\{X = x\}$ là một biến cố với mọi biến ngẫu nhiên $X$ và mọi $x \in \mathbb{R}$.
:::
