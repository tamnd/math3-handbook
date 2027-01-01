---
title: "Hàm Schur qua các bảng Young"
source: content/D6-algebraic-combinatorics/04-schur-functions/02-schf-tableaux.md
source_hash: "e3af3c67"
translator: agent
reviewed_by: ""
---

Ta làm việc với các biến $x_1, x_2, \dots$ của Chương 2. Với một bảng Young lệch $T$ (@def:ptab-skew-tableau), ta viết $x^T$ cho tích các $x_i$ theo các số $i$ trong $T$. Nếu $T$ có trọng số $\alpha$, thì $x^T = x_1^{\alpha_1} x_2^{\alpha_2} \cdots$. Trong chương này, một bảng Young luôn là nửa chuẩn: các hàng của nó không giảm và các cột của nó tăng ngặt.

::: definition def:schf-schur (Hàm Schur) {lean="none: Mathlib có SemistandardYoungTableau, nhưng không có vành các hàm đối xứng theo vô hạn biến"}
Cho $\lambda$ và $\mu$ là hai phân hoạch. Nếu $\mu \subseteq \lambda$, thì **hàm Schur lệch** là chuỗi

$$ s_{\lambda/\mu} = \sum_T x^T , $$ {#eq:schf-schur}

trong đó $T$ chạy qua các bảng Young lệch có hình dạng $\lambda/\mu$ với các số trong $\{1, 2, \dots\}$. Nếu $\mu \not\subseteq \lambda$, ta đặt $s_{\lambda/\mu} = 0$. **Hàm Schur** của $\lambda$ là $s_\lambda = s_{\lambda/\varnothing}$.
:::

Với $\mu = \lambda$, hình dạng không có ô nào, và bảng Young rỗng cho $s_{\lambda/\lambda} = 1$. Với $\lambda = (1)$, mỗi số nguyên dương là một bảng Young, nên $s_1 = x_1 + x_2 + \dots = h_1$.

Một chuỗi theo vô hạn biến cần qua hai phép kiểm tra trước khi là một phần tử của $\Lambda$. Thứ nhất, các hệ số của nó phải là số nguyên, tức là hữu hạn. Hệ số của $x^\alpha$ trong @eq:schf-schur là số $K_{\lambda/\mu, \alpha}$ các bảng Young có trọng số $\alpha$. Một bảng Young như vậy có $\lvert \lambda/\mu \rvert$ ô, và các số của nó nằm trong tập hữu hạn các $i$ với $\alpha_i > 0$. Vậy chỉ có hữu hạn bảng Young như vậy. Thứ hai, mọi đơn thức $x^T$ có bậc $\lvert \lambda/\mu \rvert$, tức là số ô. Vậy $s_{\lambda/\mu}$ là một chuỗi có bậc bị chặn.

::: proposition prop:schf-symmetric (Các hàm Schur là đối xứng) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với mọi cặp phân hoạch $\mu \subseteq \lambda$, chuỗi $s_{\lambda/\mu}$ nằm trong $\Lambda^{\lvert \lambda/\mu \rvert}$. Hệ số của $x^\alpha$ trong chuỗi này là $K_{\lambda/\mu, \alpha}$.
:::

::: proof
Ta đã thấy rằng các hệ số là các số nguyên $K_{\lambda/\mu, \alpha}$ và mọi số hạng có bậc $\lvert \lambda/\mu \rvert$. Cho $\sigma$ là một hoán vị chỉ di chuyển hữu hạn chỉ số. Nó biến đơn thức $x^\alpha$ thành một đơn thức có dãy số mũ $\beta$ là một cách sắp xếp lại của $\alpha$. Theo @thm:ptab-bender-knuth, $K_{\lambda/\mu, \beta} = K_{\lambda/\mu, \alpha}$, kể cả khi có các số 0. Vậy $\sigma$ không làm thay đổi $s_{\lambda/\mu}$, và $s_{\lambda/\mu} \in \Lambda$ theo @def:symf-ring.
:::

Theo $n$ biến, ta áp dụng phép cắt cụt $\pi_n$ của @prop:symf-truncation, tức là đặt $x_i = 0$ với $i > n$. Khi đó một bảng Young có một số lớn hơn $n$ cho $0$. Vậy $s_{\lambda/\mu}(x_1, \dots, x_n)$ là tổng của $x^T$ theo các bảng Young có các số trong $\{1, \dots, n\}$. Trong mỗi phát biểu, ta nói rõ nó đúng theo bao nhiêu biến. Sự kiện tiếp theo dùng $n$ biến, và ta dùng nó nhiều lần.

::: lemma lem:schf-first-column (Một cột dài hơn n) {lean="none: dựa trên định nghĩa bằng bảng Young theo n biến"}
Cho $\mu \subseteq \lambda$, và cho $n \ge 0$. Nếu một cột nào đó của $\lambda/\mu$ có nhiều hơn $n$ ô, thì $s_{\lambda/\mu}(x_1, \dots, x_n) = 0$. Nói riêng, $s_\lambda(x_1, \dots, x_n) = 0$ nếu $\ell(\lambda) > n$.
:::

::: proof
Các số trong một cột tăng ngặt. Một cột có $k$ ô với các số $\ge 1$ có số cuối cùng $\ge k$. Với $k > n$, không có bảng Young nào có mọi số nằm trong $\{1, \dots, n\}$, nên tổng là tổng rỗng. Cột đầu tiên của $\lambda$ có $\ell(\lambda)$ ô.
:::

## Khai triển theo các đơn thức

Lấy $\lambda = (2, 1)$. Một bảng Young có trọng số $(2, 1)$ có hai số $1$ và một số $2$. Hai số $1$ phải lấp đầy hàng đầu, nên bảng Young duy nhất có các hàng $11 \mid 2$. Một bảng Young có trọng số $(1, 1, 1)$ có các số $1, 2, 3$. Số $1$ nằm ở góc trên bên trái, và các hàng là $12 \mid 3$ hoặc $13 \mid 2$. Không có bảng Young nào có hình dạng $(2, 1)$ và trọng số $(3)$. Vậy

$$ s_{21} = m_{21} + 2 m_{111} . $$ {#eq:schf-s21}

Ở đây hệ số của $m_\lambda$ là $1$, và $m_\mu$ chỉ xuất hiện khi $\mu$ nằm dưới $\lambda$ theo thứ tự trội. Điều này đúng với mọi $\lambda$. Các hệ số $K_{\lambda\mu}$ của các hình dạng thẳng là các số Kostka.

::: proposition prop:schf-basis (Cơ sở Schur) {lean="none: cần các số Kostka của SemistandardYoungTableau và một cơ sở của các hàm đối xứng, chưa có trong Mathlib"}
Với mỗi phân hoạch $\lambda$,

$$ s_\lambda = \sum_{\mu \vdash \lvert \lambda \rvert} K_{\lambda\mu} \, m_\mu , $$ {#eq:schf-kostka}

trong đó $K_{\lambda\lambda} = 1$, và $K_{\lambda\mu} = 0$ trừ khi $\mu \le \lambda$ theo thứ tự trội. Vậy các $s_\lambda$ với $\lambda \vdash n$ lập thành một $\mathbb{Z}$-cơ sở của $\Lambda^n$. Theo $n$ biến, các $s_\lambda(x_1, \dots, x_n)$ với $\lambda \vdash d$ và $\ell(\lambda) \le n$ lập thành một $\mathbb{Z}$-cơ sở của các đa thức đối xứng bậc $d$ trong $\Lambda_n$.
:::

::: proof
Một chuỗi đối xứng bằng tổng theo các phân hoạch $\mu$ của hệ số của $x^\mu$ nhân với $m_\mu$. Theo @prop:schf-symmetric, hệ số của $x^\mu$ trong $s_\lambda$ là $K_{\lambda\mu}$, và điều này cho @eq:schf-kostka.

Cho $T$ là một bảng Young có hình dạng $\lambda$ và trọng số $\mu$. Một số ở hàng $k$ có $k - 1$ số dương nhỏ hơn nằm trên nó trong cột của nó, nên nó ít nhất là $k$. Do đó các số $\le i$ nằm trong các hàng $1, \dots, i$. Có $\mu_1 + \dots + \mu_i$ số như vậy, nên $\mu_1 + \dots + \mu_i \le \lambda_1 + \dots + \lambda_i$ với mọi $i$. Đây chính là $\mu \le \lambda$.

Giờ cho $\mu = \lambda$. Có $\lambda_1$ số $1$, và chúng nằm ở hàng $1$. Hàng này có $\lambda_1$ ô, nên chúng lấp đầy nó. Có $\lambda_2$ số $2$, và chúng nằm ở các hàng $1$ và $2$. Hàng $1$ đã đầy, nên chúng lấp đầy hàng $2$. Cứ tiếp tục như vậy, hàng $i$ chỉ chứa các số $i$. Vậy có đúng một bảng Young, và $K_{\lambda\lambda} = 1$.

Liệt kê các phân hoạch của $n$ theo thứ tự từ điển. Nếu $\mu \le \lambda$ và $\mu \ne \lambda$, thì $\mu$ đứng trước $\lambda$, như trong Chương 2 (@eq:symf-triangular). Vậy ma trận $(K_{\lambda\mu})$ là tam giác với các số $1$ trên đường chéo, và ma trận nghịch đảo của nó có các phần tử nguyên. Các $m_\mu$ lập thành một $\mathbb{Z}$-cơ sở của $\Lambda^n$ (@prop:symf-ring-basis), nên các $s_\lambda$ cũng vậy.

Theo $n$ biến, $m_\mu(x_1, \dots, x_n) = 0$ với $\ell(\mu) > n$. Vậy $s_\lambda(x_1, \dots, x_n)$ là tổng của các $K_{\lambda\mu} m_\mu(x_1, \dots, x_n)$ theo các $\mu$ với $\ell(\mu) \le n$. Giữ lại các hàng và các cột ứng với các phân hoạch có nhiều nhất $n$ phần. Ma trận nhỏ hơn này lại là tam giác với các số $1$ trên đường chéo. Các $m_\mu(x_1, \dots, x_n)$ với $\ell(\mu) \le n$ lập thành một cơ sở (@prop:symf-monomial-basis), và khẳng định được suy ra như trước.
:::

## Hai bộ biến

Chương 3 đã định nghĩa $f(x, y)$ với $f \in \Lambda$: đánh số các biến $x_1, x_2, \dots, y_1, y_2, \dots$ thành một dãy duy nhất rồi thế vào (@sec:hinn-coproduct). Với một hàm Schur, ta có thể tách một bảng Young thành hai mảnh. Cho các chữ $x$ ứng với các số nhỏ và các chữ $y$ ứng với các số lớn.

::: proposition prop:schf-two-sets (Hàm Schur theo hai bộ biến) {lean="none: cần các hàm đối xứng theo hai bộ biến, chưa có trong Mathlib"}
Với mọi cặp phân hoạch $\mu \subseteq \lambda$,

$$ s_{\lambda/\mu}(x, y) = \sum_{\mu \subseteq \nu \subseteq \lambda} s_{\nu/\mu}(x) \, s_{\lambda/\nu}(y) . $$ {#eq:schf-two-sets}
:::

::: proof
Hai chuỗi trong $\mathbb{Z}[\![x, y]\!]$ bằng nhau nếu mọi phép cắt cụt $\pi_N$ của chúng bằng nhau (@sec:hinn-kernel). Phép cắt cụt $\pi_N$ đặt $x_i = y_i = 0$ với $i > N$. Vì $f$ đối xứng, $\pi_N(f(x, y))$ là $f$ theo $2N$ biến $z_1, \dots, z_{2N}$ với $z_i = x_i$ và $z_{N+i} = y_i$, theo thứ tự này.

Cho $T$ là một bảng Young có hình dạng $\lambda/\mu$ với các số không quá $2N$. Theo @lem:ptab-strips, các ô của nó chứa số không quá $N$ tạo thành một hình dạng lệch $\nu/\mu$ với $\mu \subseteq \nu \subseteq \lambda$. Các ô này tạo thành một bảng Young $T_1$ có hình dạng $\nu/\mu$ với các số không quá $N$. Trên các ô còn lại, trừ mỗi số đi $N$. Ta được một bảng Young $T_2$ có hình dạng $\lambda/\nu$ với các số không quá $N$, vì phép trừ giữ nguyên thứ tự của các số. Khi đó $z^T = x^{T_1} y^{T_2}$.

Ngược lại, lấy $\nu$, $T_1$ và $T_2$, và cộng $N$ vào các số của $T_2$. Trong mỗi hàng và mỗi cột, các ô của $\nu/\mu$ đứng trước các ô của $\lambda/\nu$, và các số của chúng nhỏ hơn. Vậy hợp của hai bảng là một bảng Young có hình dạng $\lambda/\mu$. Hai ánh xạ là nghịch đảo của nhau. Lấy tổng theo $T$, ta được $\pi_N$ của hai vế của @eq:schf-two-sets.
:::

## Xoay một hình dạng

Xoay biểu đồ của $(3, 2, 1)/(1)$ một góc $180$ độ bên trong hình vuông có $3$ hàng độ dài $3$. Ô $(i, j)$ đi đến $(4 - i, 4 - j)$, và kết quả là hình dạng $(3, 3, 2)/(2, 1)$. Hai hàm Schur bằng nhau. Trong trường hợp tổng quát, ta dùng một hộp có $r$ hàng độ dài $N$ chứa $\lambda$.

::: proposition prop:schf-rotation (Một hình dạng xoay 180 độ) {lean="none: dựa trên định nghĩa bằng bảng Young và trên tính đối xứng"}
Cho $\mu \subseteq \lambda$, cho $r \ge \ell(\lambda)$ và cho $N \ge \lambda_1$. Đặt

$$ \lambda^\circ = (N - \mu_r, \dots, N - \mu_1), \qquad \mu^\circ = (N - \lambda_r, \dots, N - \lambda_1) . $$

Khi đó $\mu^\circ \subseteq \lambda^\circ$ và $s_{\lambda^\circ/\mu^\circ} = s_{\lambda/\mu}$. Nói riêng, với một phân hoạch $\nu$ nằm trong hộp có $m$ hàng độ dài $N$, đặt $\nu^\vee = (N - \nu_m, \dots, N - \nu_1)$. Khi đó $s_{(N^m)/\nu^\vee} = s_\nu$.
:::

::: proof
Ánh xạ $(i, j) \mapsto (r + 1 - i, N + 1 - j)$ xoay hộp một góc $180$ độ. Một ô $(i, j)$ nằm trong $\lambda/\mu$ khi $\mu_i < j \le \lambda_i$. Với $i' = r + 1 - i$ và $j' = N + 1 - j$, điều kiện này thành $N - \lambda_i < j' \le N - \mu_i$, tức là $\mu^\circ_{i'} < j' \le \lambda^\circ_{i'}$. Vậy ánh xạ biến $\lambda/\mu$ lên $\lambda^\circ/\mu^\circ$. Cả $\lambda^\circ$ và $\mu^\circ$ đều không tăng, và $\mu^\circ \subseteq \lambda^\circ$ vì $\mu_i \le \lambda_i$. Một số phần của chúng có thể bằng $0$. Các phần bằng $0$ ở cuối một phân hoạch không làm thay đổi gì.

Cố định $n$. Với một bảng Young $T$ có hình dạng $\lambda/\mu$ với các số không quá $n$, đặt $n + 1 - T(i, j)$ vào ô $(r + 1 - i, N + 1 - j)$. Mỗi hàng và mỗi cột được đọc theo chiều ngược lại, và $t \mapsto n + 1 - t$ đảo ngược thứ tự. Vậy các hàng vẫn không giảm và các cột vẫn tăng ngặt, và ta được một bảng Young $T^\circ$ có hình dạng $\lambda^\circ/\mu^\circ$. Làm hai lần thì ta lại được $T$. Nếu $T$ có trọng số $(\alpha_1, \dots, \alpha_n)$, thì $T^\circ$ có trọng số $(\alpha_n, \dots, \alpha_1)$. Do đó

$$ s_{\lambda^\circ/\mu^\circ}(x_1, \dots, x_n) = s_{\lambda/\mu}(x_n, \dots, x_1) = s_{\lambda/\mu}(x_1, \dots, x_n) , $$

trong đó bước thứ hai là tính đối xứng của @prop:schf-symmetric. Điều này đúng với mọi $n$. Theo @prop:symf-truncation, $\pi_n$ là đơn ánh trên $\Lambda^d$ với $n \ge d$, nên hai hàm bằng nhau. Nếu $\mu = \lambda$, cả hai hình dạng đều rỗng và cả hai vế đều bằng $1$.

Với khẳng định cuối, lấy $\lambda = (N^m)$, $\mu = \nu^\vee$ và $r = m$. Khi đó $\lambda^\circ = (N - \nu^\vee_m, \dots, N - \nu^\vee_1) = (\nu_1, \dots, \nu_m)$, và $\mu^\circ = (0, \dots, 0)$.
:::

::: check chk:schf-tableaux
1. Tìm $s_{21}(x_1, x_2)$ từ các bảng Young, và so sánh với @eq:schf-s21.
2. Tính $K_{(3,1),(2,1,1)}$ và $K_{(2,2),(2,1,1)}$.
3. Bạn được hình dạng nào từ $(4, 2)/(1)$ trong hộp có $2$ hàng độ dài $4$?
:::
