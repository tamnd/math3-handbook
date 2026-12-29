---
title: "Đại số Möbius"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/02-mfl-mobius-algebra.md
source_hash: "c4c8dce6"
translator: agent
reviewed_by: ""
---

Chứng minh định lý Weisner cần một nơi mà ở đó giao hoặc hội của hai phần tử là một tích. Mục này dựng nơi đó. Trong nơi đó, hàm Möbius đổi cơ sở $L$ thành một cơ sở mà trong đó tích được tính theo từng tọa độ.

## Hai phép nhân trên cùng một không gian

::: definition def:mfl-mobius-algebra (Đại số Möbius) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. **Đại số Möbius** $A(L)$ là không gian vectơ trên $\mathbb{Q}$ có cơ sở $L$, nên các phần tử của nó là các tổng hình thức $\sum_{x \in L} c_x \, x$ với các hệ số hữu tỉ $c_x$. Phép nhân của nó là ánh xạ song tuyến tính với $x \cdot y = x \wedge y$ khi $x, y \in L$. *Đại số Möbius đối ngẫu* $A^{\vee}(L)$ là cùng không gian vectơ đó với phép nhân song tuyến tính $x \cdot y = x \vee y$.
:::

Vậy trong $A(L)$, tích của hai tổng là

$$ \Bigl( \sum_x c_x \, x \Bigr) \cdot \Bigl( \sum_y d_y \, y \Bigr) = \sum_{x, y} c_x d_y \, (x \wedge y) , $$

và sau đó ta gom các hạng tử có cùng phần tử $x \wedge y$. Phép giao có tính kết hợp và giao hoán, nên phép nhân cũng vậy. Phần tử trên cùng $\hat{1}$ là phần tử đơn vị, vì $\hat{1} \wedge x = x$. Trong $A^{\vee}(L)$ phần tử đơn vị là $\hat{0}$. Dàn đối ngẫu $L^{*}$ là tập $L$ với thứ tự đảo ngược, và phép giao của nó là phép hội của $L$. Vậy $A^{\vee}(L) = A(L^{*})$, và mỗi kết quả về $A(L)$ cho một kết quả về $A^{\vee}(L)$.

Để làm điều này, ta cần $\mu$ trên dàn đối ngẫu. Một đoạn $[x, y]$ của $L^{*}$ là đoạn $[y, x]$ của $L$ với thứ tự đảo ngược. Dạng thứ hai của @eq:mob-recursion trong $L$ là dạng thứ nhất trong $L^{*}$, nên hai hàm thỏa mãn cùng một hệ thức truy hồi, và

$$ \mu_{L^{*}}(x, y) = \mu_L(y, x) \qquad \text{với } y \le x \text{ trong } L . $$ {#eq:mfl-dual-mu}

Trong @sec:mfl-weisner ta dùng $A^{\vee}(L)$ cho định lý Weisner và $A(L)$ cho dạng đối ngẫu của nó. Mọi mục khác chỉ dùng hàm Möbius.

## Một cơ sở gồm các lũy đẳng

Một phần tử $e$ của một đại số là *lũy đẳng* nếu $e \cdot e = e$. Hai lũy đẳng $e$, $e'$ là *trực giao* nếu $e \cdot e' = 0$. Trong đại số $\mathbb{Q}^L$ gồm mọi hàm $L \to \mathbb{Q}$, phép nhân được thực hiện theo từng giá trị. Trong đại số đó, các hàm $\varepsilon_x$ với $\varepsilon_x(x) = 1$ và $\varepsilon_x(y) = 0$ khi $y \ne x$ là các lũy đẳng trực giao, và chúng lập thành một cơ sở. Kết quả sau đây tìm một cơ sở như vậy trong $A(L)$.

::: proposition prop:mfl-idempotents (Các lũy đẳng trực giao) {lean="none: Mathlib has `IncidenceAlgebra.mu` and `IncidenceAlgebra.zeta`, but no Möbius algebra; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. Với $x \in L$, đặt

$$ e_x = \sum_{y \le x} \mu(y, x) \, y \in A(L) . $$ {#eq:mfl-idempotent}

1. $e_x \cdot e_x = e_x$, và $e_x \cdot e_y = 0$ khi $x \ne y$.
2. $x = \sum_{y \le x} e_y$ với mỗi $x \in L$. Đặc biệt $\hat{1} = \sum_{y \in L} e_y$.
3. Các phần tử $e_x$ lập thành một cơ sở của $A(L)$. Ánh xạ tuyến tính với $e_x \mapsto \varepsilon_x$ là một đẳng cấu đại số từ $A(L)$ lên $\mathbb{Q}^L$.
:::

::: proof
Gọi $\varphi : A(L) \to \mathbb{Q}^L$ là ánh xạ tuyến tính với $\varphi(x) = \sum_{y \le x} \varepsilon_y$ khi $x \in L$. Vậy $\varphi(x)$ là hàm bằng $1$ trên các phần tử nằm dưới $x$ và bằng $0$ ở những chỗ khác.

Thứ nhất, $\varphi$ bảo toàn tích. Với $x, y \in L$, tích $\varphi(x) \varphi(y)$ bằng $1$ tại một phần tử $z$ khi và chỉ khi $z \le x$ và $z \le y$, tức là $z \le x \wedge y$. Vậy $\varphi(x) \varphi(y) = \varphi(x \wedge y) = \varphi(x \cdot y)$. Cả hai vế của $\varphi(u) \varphi(v) = \varphi(u \cdot v)$ đều song tuyến tính theo $u$ và $v$, và chúng bằng nhau trên cơ sở, nên chúng bằng nhau với mọi $u, v \in A(L)$.

Thứ hai, $\varphi$ là một song ánh. Trong các cơ sở $L$ và $(\varepsilon_y)$, hệ số của $\varepsilon_y$ trong $\varphi(x)$ là $\zeta(y, x)$. Hàm zeta có nghịch đảo $\mu$ trong đại số liên thuộc, và đại số này là một đại số ma trận (Chương 9 của D2). Vậy ma trận của $\varphi$ khả nghịch.

Thứ ba, $\varphi(e_x) = \varepsilon_x$. Thật vậy,

$$ \varphi(e_x) = \sum_{y \le x} \mu(y, x) \sum_{z \le y} \varepsilon_z = \sum_{z \le x} \Bigl( \sum_{z \le y \le x} \zeta(z, y) \, \mu(y, x) \Bigr) \varepsilon_z . $$

Tổng bên trong là $(\zeta \mu)(z, x) = \delta(z, x)$, nên chỉ còn lại $z = x$.

Bây giờ $\varphi$ là một đẳng cấu đại số biến $e_x$ thành $\varepsilon_x$. Các $\varepsilon_x$ là các lũy đẳng trực giao và lập thành một cơ sở, nên các $e_x$ cũng vậy. Điều này chứng minh các phần 1 và 3. Với phần 2, $\varphi(x) = \sum_{y \le x} \varepsilon_y = \varphi \bigl( \sum_{y \le x} e_y \bigr)$, và $\varphi$ là đơn ánh.
:::

Vậy $A(L)$ là một tích của $\lvert L \rvert$ bản sao của $\mathbb{Q}$, và tọa độ của $u = \sum_y c_y \, y$ tại $z$ là $\varphi(u)(z) = \sum_{y \ge z} c_y$. Trong các tọa độ này, một phép giao là một tích của các số. Phần 2 và @eq:mfl-idempotent có dạng của phép nghịch đảo Möbius từ dưới lên (@thm:mob-inversion-below), với các vectơ thay cho các số. Khi $L$ có một phần tử, $A(L) = \mathbb{Q}$ và $e_{\hat{0}} = \hat{0}$ là phần tử đơn vị. Trong mọi dàn $e_{\hat{0}} = \hat{0}$, vì chỉ có $y = \hat{0}$ nằm dưới $\hat{0}$.

Nhờ $A^{\vee}(L) = A(L^{*})$ và @eq:mfl-dual-mu, mệnh đề này đúng cho phép hội khi ta đảo ngược thứ tự. Đặt

$$ f_x = \sum_{y \ge x} \mu(x, y) \, y \in A^{\vee}(L) . $$ {#eq:mfl-idempotent-join}

Khi đó $f_x \cdot f_x = f_x$ và $f_x \cdot f_y = 0$ khi $x \ne y$ trong $A^{\vee}(L)$, các $f_x$ lập thành một cơ sở, và $x = \sum_{y \ge x} f_y$ với mỗi $x$.

::: example ex:mfl-pentagon-algebra (Đại số của ngũ giác)
Gọi tên các phần tử của ngũ giác $N_5$ như trong Chương 4: $\hat{0} < a < c < \hat{1}$, và $b$ với $a \vee b = c \vee b = \hat{1}$ và $a \wedge b = c \wedge b = \hat{0}$. Hệ thức truy hồi cho $\mu(\hat{0}, a) = \mu(\hat{0}, b) = -1$, $\mu(\hat{0}, c) = 0$ và $\mu(\hat{0}, \hat{1}) = 1$. Ngoài ra $\mu(a, \hat{1}) = 0$, vì $[a, \hat{1}]$ là một xích có ba phần tử, và $\mu(b, \hat{1}) = \mu(c, \hat{1}) = -1$. Vậy

$$ e_{\hat{0}} = \hat{0} , \quad e_a = a - \hat{0} , \quad e_b = b - \hat{0} , \quad e_c = c - a , \quad e_{\hat{1}} = \hat{1} - b - c + \hat{0} . $$

@fig:mfl-idempotents cho thấy các hệ số của $e_{\hat{1}}$. Ta kiểm tra hai tích bằng tay. Thứ nhất, $e_b \cdot e_c = b \wedge c - b \wedge a - \hat{0} \wedge c + \hat{0} \wedge a = \hat{0} - \hat{0} - \hat{0} + \hat{0} = 0$. Thứ hai, $e_{\hat{1}} \cdot b = b - b - \hat{0} + \hat{0} = 0$, đúng như phần 2 dự đoán: $b = e_{\hat{0}} + e_b$, và $e_{\hat{1}}$ trực giao với cả hai hạng tử.
:::

::: figure fig:mfl-idempotents {fig=d13-mfl-idempotents width=0.7}
Bên trái: ngũ giác $N_5$ với tên các phần tử của nó. Bên phải: cùng biểu đồ đó với hệ số của mỗi phần tử trong $e_{\hat{1}}$, tức là $\mu(y, \hat{1})$ tại $y$. Các hệ số có tổng bằng $0$.
:::

Tổng các hệ số của $e_x$ là $\sum_{y \le x} \mu(y, x)$, và tổng này bằng $0$ khi $x \ne \hat{0}$, theo @eq:mob-recursion. Chương trình `examples/D13/mobiuslat` dựng cả hai đại số cho mọi dàn có nhiều nhất 6 phần tử và kiểm tra các phần 1 và 2 cho các $e_x$ và cho các $f_x$.

::: check chk:mfl-mobius-algebra

1. Tính $e_a \cdot e_c$ và $e_c \cdot c$ trong $A(N_5)$.
2. Viết $\hat{1} - b$ trong cơ sở gồm các $e_x$ của $A(N_5)$.
3. Viết bốn phần tử $f_x$ của $A^{\vee}(B_2)$, trong đó $B_2$ là dàn các tập con của $\{1, 2\}$.
:::
