---
title: "Định lý Shirshov"
source: content/A18-noncommutative-rings/08-polynomial-identities/06-plyi-shirshov.md
source_hash: "3b86ab46"
translator: agent
reviewed_by: ""
---

Một PI-đại số hữu hạn sinh mà các từ ngắn của nó đều đại số thì có chiều hữu hạn. Chứng minh là một mệnh đề về các từ: một tập vô hạn các từ chứa một từ hoặc lặp lại, hoặc có thể sắp xếp lại.

## Các từ

Cho $X$ là một tập hữu hạn các chữ cái với một thứ tự toàn phần. Một từ là một dãy hữu hạn các chữ cái, và $\lvert w \rvert$ là độ dài của từ $w$. Từ rỗng có độ dài $0$. Ta viết $uv$ cho từ $u$ nối tiếp bởi từ $v$. Một từ $u$ là một từ con của $w$ nếu $w = w' u w''$ với các từ $w'$ và $w''$ nào đó. Vậy một từ con là một khối các chữ cái liên tiếp của $w$. Các từ tạo thành một cơ sở của đại số tự do $k\langle X \rangle$ (A6, @def:talg-free-algebra).

Với các từ $u \neq v$ có cùng độ dài, $u < v$ theo thứ tự từ điển nếu $u$ có chữ cái nhỏ hơn tại vị trí đầu tiên mà $u$ và $v$ khác nhau. Thứ tự bậc-từ điển so sánh hai từ trước hết theo độ dài: $u < v$ nếu $\lvert u \rvert < \lvert v \rvert$, hoặc nếu $\lvert u \rvert = \lvert v \rvert$ và $u$ đứng trước theo thứ tự từ điển.

::: lemma lem:plyi-deglex (Thứ tự bậc-từ điển) {lean="none: Mathlib has List.Lex but not this order on words"}
Cho $X$ là một tập hữu hạn các chữ cái có thứ tự.

1. Thứ tự bậc-từ điển là một thứ tự toàn phần trên các từ, và mọi tập khác rỗng các từ đều có một phần tử nhỏ nhất.
2. Nếu $u < v$, thì $w u w' < w v w'$ với mọi từ $w$ và $w'$.
:::

::: proof
1. Hai từ khác nhau có cùng độ dài thì khác nhau tại một vị trí đầu tiên, nên thứ tự này là toàn phần. Thứ tự này có tính bắc cầu. Cho $u < v < v''$ có cùng độ dài, cho $u, v$ khác nhau lần đầu tại vị trí $p$ và $v, v''$ khác nhau lần đầu tại vị trí $p'$. Khi đó $u$ và $v''$ khác nhau lần đầu tại vị trí nhỏ hơn trong hai vị trí $p$ và $p'$, và $u$ có chữ cái nhỏ hơn tại đó. Cho $\mathcal{N}$ là một tập khác rỗng các từ, và cho $l$ là độ dài nhỏ nhất của các phần tử của $\mathcal{N}$. Có nhiều nhất $\lvert X \rvert^l$ từ độ dài $l$, nên các phần tử độ dài $l$ của $\mathcal{N}$ tạo thành một tập hữu hạn. Phần tử nhỏ nhất của tập này là phần tử nhỏ nhất của $\mathcal{N}$.

2. Nếu $\lvert u \rvert < \lvert v \rvert$, thì $\lvert w u w' \rvert < \lvert w v w' \rvert$. Nếu $\lvert u \rvert = \lvert v \rvert$, thì $wuw'$ và $wvw'$ có cùng độ dài. Hai từ này khác nhau lần đầu bên trong bản sao của $u$ và $v$, tại vị trí mà $u$ và $v$ khác nhau lần đầu.
:::

Định nghĩa tiếp theo là tính chất mà một đồng nhất thức đa tuyến tính có thể dùng.

::: definition def:plyi-divisible (Từ phân tách được) {lean="none: Mathlib has no divisible words"}
Cho $m \geq 1$. Một từ $w$ là *$m$-phân tách được* nếu $w = w' u_1 u_2 \cdots u_m w''$ với các từ khác rỗng $u_1, \dots, u_m$ sao cho
$$ u_{\sigma(1)} u_{\sigma(2)} \cdots u_{\sigma(m)} < u_1 u_2 \cdots u_m \quad \text{với mọi } \sigma \in S_m \text{ mà } \sigma \neq \mathrm{id} . $$
:::

Hai vế của bất đẳng thức có cùng độ dài, nên đây là một phép so sánh theo thứ tự từ điển. Belov và Kharitonov định nghĩa khái niệm này bằng một xích $u_1 \succ \dots \succ u_m$ theo một thứ tự riêng của họ. Hai ông lưu ý rằng một số tác giả lấy tính chất sắp xếp lại làm định nghĩa [@belovkharitonov2012].

::: example ex:plyi-divisible (Một từ $3$-phân tách được)
Sắp thứ tự các chữ cái $a < b < c$, và cho $w = cbbaab$. Cắt $w$ thành $u_1 = cb$, $u_2 = ba$ và $u_3 = ab$. Ở đây $u_1 > u_2 > u_3$, và cả ba đều có độ dài $2$. Cho $\sigma \neq \mathrm{id}$. Hoặc khối đầu tiên là $u_2$ hay $u_3$, và từ nhận được bắt đầu bằng $b$ hay $a$. Hoặc khối đầu tiên là $u_1$ và khối thứ hai là $u_3$. Trong cả hai trường hợp, từ nhận được nhỏ hơn $w$. Vậy $w$ là $3$-phân tách được (@fig:plyi-divisible).
:::

::: figure fig:plyi-divisible {fig=a18-plyi-divisible width=0.6}
Từ $cbbaab = cb \cdot ba \cdot ab$ và năm thứ tự khác của các khối của từ này, từ lớn nhất đến nhỏ nhất. Trong mỗi hàng, chữ cái đầu tiên khác với hàng trên cùng được tô đậm. Chữ cái đó nhỏ hơn trong mỗi hàng, nên $cbbaab$ là $3$-phân tách được.
:::

## Các từ vô hạn

Một từ vô hạn là một dãy $\omega = \omega_1 \omega_2 \omega_3 \cdots$ các chữ cái. Ta viết $\omega[i, j) = \omega_i \omega_{i+1} \cdots \omega_{j-1}$ với $i \leq j$. Các từ con hữu hạn của $\omega$ là các từ này. Độ phức tạp $P(n)$ của $\omega$ là số các từ con khác nhau độ dài $n$ của $\omega$. Vậy $P(0) = 1$, và $P(n) \leq \lvert X \rvert^n$.

::: definition def:plyi-recurrent (Từ hồi quy đều, từ tuần hoàn) {lean="none: Mathlib has no infinite words of this kind"}
Cho $\omega$ là một từ vô hạn. Từ $\omega$ là một **từ hồi quy đều** (uniformly recurrent word) nếu mỗi từ con hữu hạn $u$ của $\omega$ có một số nguyên $L(u)$ với tính chất sau: mọi từ con độ dài $L(u)$ của $\omega$ đều chứa $u$. Từ $\omega$ là tuần hoàn với chu kỳ $u$ nếu $\omega = u u u \cdots$ với một từ khác rỗng $u$.
:::

Một từ tuần hoàn là hồi quy đều. Nếu $\omega = uuu\cdots$ và $v$ là một từ con của $u^j$, thì mọi từ con độ dài $(j + 1) \lvert u \rvert$ chứa một bản sao của $u^j$, nên chứa $v$.

::: example ex:plyi-fibonacci (Từ Fibonacci)
Cho $a < b$, và đặt $f_1 = b$, $f_2 = ba$ và $f_{j+1} = f_j f_{j-1}$. Vậy $f_3 = bab$, $f_4 = babba$ và $f_5 = babbabab$. Mỗi $f_j$ là một tiền tố của $f_{j+1}$, nên các $f_j$ là các tiền tố của một từ vô hạn $\omega = babbababbabba \cdots$, từ Fibonacci.

Ta chỉ ra rằng $\omega$ là hồi quy đều. Cho $\tau$ là phép thay mỗi chữ $b$ bằng $ba$ và mỗi chữ $a$ bằng $b$. Khi đó $\tau(f_1) = f_2$, $\tau(f_2) = f_3$, và theo quy nạp $\tau(f_{j+1}) = \tau(f_j) \tau(f_{j-1}) = f_{j+1} f_j = f_{j+2}$. Vậy $\tau$ biến mỗi tiền tố $f_j$ của $\omega$ thành tiền tố $f_{j+1}$, và $\tau(\omega) = \omega$. Do đó $\omega = \tau^j(\omega)$ với mọi $j \geq 1$. Điều này viết $\omega$ thành một dãy các khối $\tau^j(b) = f_{j+1}$ và $\tau^j(a) = f_j$.

Cho $u$ là một từ con hữu hạn của $\omega$. Từ $u$ nằm trong một tiền tố $f_j$ nào đó. Cả hai loại khối đều bắt đầu bằng $f_j$, nên mỗi khối chứa $u$. Mỗi khối có độ dài không lớn hơn $\lvert f_{j+1} \rvert$. Một từ con độ dài $2 \lvert f_{j+1} \rvert$ của $\omega$ chứa trọn một khối, nên chứa $u$. Vậy $L(u) = 2 \lvert f_{j+1} \rvert$ thỏa yêu cầu.

Với $u = bb$, ta có thể lấy $j = 4$, và chứng minh cho $L(bb) = 2 \lvert f_5 \rvert = 16$. Giá trị nhỏ nhất thật sự nhỏ hơn. Trong $5000$ chữ cái đầu tiên, mọi từ con độ dài $6$ đều chứa $bb$, và $6$ là độ dài nhỏ nhất như vậy. Ta đã tính điều này bằng hàm `Window` của `examples/A18/identities`. @fig:plyi-recurrent cho thấy phần đầu của $\omega$.
:::

::: figure fig:plyi-recurrent {fig=a18-plyi-recurrent width=0.97}
$26$ chữ cái đầu tiên của từ Fibonacci. Từ con $bb$ bắt đầu tại các chữ cái thứ $3$, $8$, $11$, $16$, $21$ và $24$; các vị trí này được tô đậm. Mỗi cửa sổ gồm sáu chữ cái chứa trọn một bản sao của $bb$, chẳng hạn các cửa sổ bắt đầu tại chữ cái thứ năm và tại chữ cái thứ mười ba.
:::

::: lemma lem:plyi-recurrent (Các từ hồi quy đều tồn tại) {lean="none: Mathlib has no uniformly recurrent words"}
Cho $X$ là một tập hữu hạn các chữ cái, và cho $Z$ là một tập vô hạn các từ trên $X$ chứa mọi từ con của mỗi phần tử của $Z$. Khi đó có một từ vô hạn hồi quy đều $\omega$ mà mọi từ con hữu hạn của nó đều nằm trong $Z$.
:::

::: proof
Ta gọi một tập các từ là đóng nếu tập đó chứa mọi từ con của mỗi phần tử của nó. Một tập đóng $Y$ chứa từ rỗng. Nếu $Y$ vô hạn, thì $Y$ chứa các từ có mọi độ dài. Thật vậy, với mỗi độ dài chỉ có hữu hạn từ, nên $Y$ có những phần tử dài tùy ý, và các tiền tố của chúng nằm trong $Y$.

*Một tập tối tiểu.* Cho $\mathcal{M}$ là tập các tập con đóng vô hạn của $Z$. Tập này chứa $Z$. Cho $\mathcal{C}$ là một tập con khác rỗng của $\mathcal{M}$ được sắp thứ tự toàn phần theo quan hệ bao hàm, và cho $Y_\infty$ là giao của các phần tử của $\mathcal{C}$. Tập $Y_\infty$ đóng. Cố định $n \geq 0$. Với $Y \in \mathcal{C}$, tập $Y^{(n)}$ các phần tử độ dài $n$ là một tập con khác rỗng của tập hữu hạn các từ độ dài $n$. Các tập này được sắp thứ tự toàn phần theo quan hệ bao hàm, và chỉ có hữu hạn tập như vậy. Vậy một trong các tập đó chứa trong mọi tập khác, và nó nằm trong $Y_\infty$. Vậy $Y_\infty$ có một từ với mỗi độ dài $n$, và $Y_\infty \in \mathcal{M}$. Theo bổ đề Zorn (A2, @thm:fld-zorn), áp dụng cho $\mathcal{M}$ được sắp thứ tự theo quan hệ bao hàm ngược, $\mathcal{M}$ có một phần tử $W_0$ không chứa phần tử nào khác của $\mathcal{M}$.

*Mọi từ của $W_0$ đều quay trở lại.* Cho $u \in W_0$, và cho $W_u$ là tập các từ của $W_0$ không chứa $u$ như một từ con. Tập $W_u$ đóng, và $W_u \neq W_0$, vì $u \notin W_u$. Nếu $W_u$ vô hạn, thì $W_u$ sẽ là một phần tử của $\mathcal{M}$ nằm trong $W_0$ và khác $W_0$. Vậy $W_u$ hữu hạn. Cho $L(u)$ bằng độ dài lớn nhất của một từ trong $W_u$ cộng thêm $1$, hoặc bằng $0$ nếu $W_u$ rỗng. Khi đó mọi từ của $W_0$ có độ dài ít nhất là $L(u)$ đều chứa $u$.

*Kéo dài về bên phải.* Cho $w \in W_0$. Chọn $z \in W_0$ với $\lvert z \rvert \geq L(w) + 1$. Tiền tố độ dài $L(w)$ của $z$ nằm trong $W_0$, nên tiền tố đó chứa $w$. Vậy $w$ kết thúc tại một vị trí của $z$ trước chữ cái cuối cùng, và với $x$ là chữ cái tiếp theo của $z$, từ $wx$ là một từ con của $z$. Vậy $wx \in W_0$.

*Từ vô hạn.* Cho $w_0$ là từ rỗng. Nếu $w_i \in W_0$ đã được xác định, cho $w_{i+1} = w_i x$ với chữ cái nhỏ nhất $x$ sao cho $w_i x \in W_0$. Các $w_i$ là các tiền tố của một từ vô hạn $\omega$. Mọi từ con hữu hạn $u$ của $\omega$ là một từ con của một $w_i$ nào đó, nên $u$ nằm trong $W_0 \subseteq Z$. Một từ con độ dài $L(u)$ của $\omega$ nằm trong $W_0$, nên chứa $u$. Vậy $\omega$ là hồi quy đều.
:::

Bảng chữ cái hữu hạn là điều kiện cần. Cho $X$ vô hạn, và cho $Z$ gồm từ rỗng và các từ độ dài $1$. Khi đó $Z$ vô hạn và đóng, nhưng không có từ vô hạn nào có mọi từ con nằm trong $Z$.

::: lemma lem:plyi-periodic (Độ phức tạp thấp buộc có chu kỳ) {lean="none: Mathlib has Function.Periodic but no complexity of words"}
Cho $X$ là một tập hữu hạn các chữ cái, và cho $\omega$ là một từ vô hạn hồi quy đều trên $X$. Giả sử $P(n) \leq n$ với một $n \geq 1$ nào đó. Khi đó $\omega$ tuần hoàn với một chu kỳ $u$ có độ dài không lớn hơn $n$.
:::

::: proof
*Một cách kéo dài duy nhất.* Mỗi từ con $v$ độ dài $j$ kéo dài thành một từ con $vx$ độ dài $j + 1$, vì $\omega$ vô hạn. Vậy việc bỏ chữ cái cuối cùng biến các từ con độ dài $j + 1$ lên các từ con độ dài $j$, và $P(j + 1) \geq P(j)$. Nếu $P(j) < P(j + 1)$ với mọi $j < n$, thì $P(n) \geq P(0) + n = n + 1$. Vậy có $j$ với $0 \leq j \leq n - 1$ và $P(j) = P(j + 1)$. Với $j$ này, ánh xạ trên là một song ánh. Vậy mỗi từ con $v$ độ dài $j$ có đúng một chữ cái $x$ sao cho $vx$ là một từ con. Do đó $\omega[s, s + j) = \omega[t, t + j)$ kéo theo $\omega_{s+j} = \omega_{t+j}$. Khi đó cũng có $\omega[s+1, s+j+1) = \omega[t+1, t+j+1)$, và theo quy nạp, $\omega_{s+l} = \omega_{t+l}$ với mọi $l \geq 0$.

*Một chu kỳ từ một vị trí nào đó trở đi.* $P(j) + 1$ từ con $\omega[s, s + j)$ với $1 \leq s \leq P(j) + 1$ nhận nhiều nhất $P(j)$ giá trị. Vậy hai trong số chúng bằng nhau, tại các vị trí $i < i'$. Đặt $p = i' - i$. Khi đó $1 \leq p \leq P(j) \leq P(n) \leq n$, và $\omega_s = \omega_{s+p}$ với mọi $s \geq i$.

*Chu kỳ từ đầu.* Tiền tố $y = \omega[1, i + p)$ là một từ con của $\omega$. Theo tính hồi quy đều, $y$ xuất hiện trong từ con $\omega[i, i + L(y))$, nên $\omega[s, s + i + p - 1) = y$ với một $s \geq i$ nào đó. Với $1 \leq l < i$, điều này cho $\omega_l = \omega_{s+l-1} = \omega_{s+l-1+p} = \omega_{l+p}$. Bước giữa dùng $s + l - 1 \geq i$, và bước cuối dùng $l + p < i + p$. Vậy $\omega_l = \omega_{l+p}$ với mọi $l \geq 1$, và $\omega = uuu\cdots$ với $u = \omega[1, 1 + p)$.
:::

Tính hồi quy đều là điều kiện cần. Từ $abbb\cdots$ có $P(n) = 2 \leq n$ với $n \geq 2$, với các từ con $b^n$ và $ab^{n-1}$. Từ này không tuần hoàn, vì $a$ chỉ xuất hiện một lần.

## Định lý

Cho $A$ là một $k$-đại số có đơn vị, và cho $y_1, \dots, y_q \in A$. Với một từ $w = x_{i_1} \cdots x_{i_l}$ trên $X = \{x_1, \dots, x_q\}$, cho $w(y) = y_{i_1} \cdots y_{i_l}$, và cho từ rỗng ứng với $1$. Đây là giá trị của $w$ qua đồng cấu $k\langle X \rangle \to A$ với $x_i \mapsto y_i$ (A6, @thm:talg-universal). Ta sắp thứ tự các chữ cái theo $x_1 < \dots < x_q$. Một phần tử $c \in A$ là đại số trên $k$ nếu $g(c) = 0$ với một $g \in k[t]$ khác không nào đó.

::: theorem thm:plyi-shirshov (Shirshov) {lean="none: Mathlib has no polynomial identities"}
Cho $k$ là một trường, và cho $A$ là một $k$-đại số có đơn vị được sinh bởi $y_1, \dots, y_q$ như một $k$-đại số. Giả sử $A$ thỏa một đồng nhất thức đa thức bậc $d$. Giả sử thêm rằng $w(y)$ là đại số trên $k$ với mọi từ $w$ có $1 \leq \lvert w \rvert \leq d - 1$. Khi đó $\dim_k A$ hữu hạn.
:::

Ta gọi kết quả này là **định lý Shirshov**. Kế hoạch chứng minh:

1. Gọi một từ là rút gọn được nếu giá trị của từ đó là một tổ hợp của các giá trị của những từ nhỏ hơn; các từ còn lại sinh $A$.
2. Các từ phân tách được và các lũy thừa bậc cao của các từ ngắn là rút gọn được, và mọi từ chứa chúng cũng vậy.
3. Nếu có vô hạn từ không rút gọn được, thì chúng chứa các từ con của một từ hồi quy đều $\omega$.
4. Nếu $\omega$ có nhiều từ con, thì $\omega$ chứa một từ phân tách được; nếu $\omega$ có ít từ con, thì $\omega$ tuần hoàn và chứa các lũy thừa bậc cao. Cả hai điều đều không thể xảy ra.

::: proof
Nếu $A = 0$, thì không có gì phải chứng minh. Cho $A \neq 0$. Theo @prop:plyi-linearization, $A$ thỏa một đồng nhất thức
$$ h = x_1 x_2 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, x_{\sigma(1)} \cdots x_{\sigma(m)} $$
với $1 \leq m \leq d$. Nếu $m = 1$, thì $h = x_1$ và $A = 0$. Vậy $m \geq 2$.

*Bước 1.* Ta gọi một từ $w$ là rút gọn được nếu $w(y)$ là một tổ hợp $k$-tuyến tính của các giá trị $v(y)$ của những từ $v < w$ theo thứ tự bậc-từ điển. Trong trường hợp khác, ta gọi $w$ là không rút gọn được. Cho $Z$ là tập các từ không rút gọn được. Ta chỉ ra bằng quy nạp theo thứ tự này rằng mọi $w(y)$ nằm trong không gian sinh bởi các giá trị của $Z$. Nếu $w \in Z$, điều này là rõ ràng. Trong trường hợp khác, $w(y)$ là một tổ hợp của các giá trị $v(y)$ với $v < w$, và theo quy nạp, các giá trị này nằm trong không gian đó. Phép quy nạp hợp lệ theo phần 1 của @lem:plyi-deglex. Các giá trị của mọi từ sinh $A$, vì không gian mà chúng sinh ra là một đại số con chứa $1$ và các $y_i$. Vậy các giá trị của $Z$ sinh $A$, và chỉ cần chỉ ra rằng $Z$ hữu hạn.

*Bước 2.* Nếu $w$ rút gọn được, thì $w' w w''$ cũng rút gọn được với mọi từ $w'$ và $w''$. Thật vậy, từ $w(y) = \sum_v \beta_v v(y)$ với $v < w$, ta được $(w' w w'')(y) = \sum_v \beta_v (w' v w'')(y)$, và $w' v w'' < w' w w''$ theo phần 2 của @lem:plyi-deglex. Vậy $Z$ chứa mọi từ con của mỗi phần tử của $Z$.

Mọi từ $m$-phân tách được đều rút gọn được. Cho $w = w' u_1 \cdots u_m w''$ như trong @def:plyi-divisible. Giá trị của $h$ tại $u_1(y), \dots, u_m(y)$ bằng $0$. Nhân giá trị này với $w'(y)$ bên trái và với $w''(y)$ bên phải:
$$ w(y) = - \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, \bigl( w' u_{\sigma(1)} \cdots u_{\sigma(m)} w'' \bigr)(y) . $$
Theo @def:plyi-divisible và phần 2 của @lem:plyi-deglex, mỗi từ ở vế phải nhỏ hơn $w$.

Cho $u$ là một từ với $1 \leq \lvert u \rvert \leq m - 1$. Theo giả thiết, có một đa thức khác không $g = \sum_{i=0}^{N} \gamma_i t^i$ trong $k[t]$ với $\gamma_N \neq 0$ và $g(u(y)) = 0$. Nếu $N = 0$, thì $\gamma_0 1 = 0$ và $A = 0$. Vậy $N \geq 1$, và $u(y)^N = - \gamma_N^{-1} \sum_{i < N} \gamma_i u(y)^i$. Các từ $u^i$ với $i < N$ ngắn hơn $u^N$, nên $u^N$ rút gọn được.

*Bước 3.* Giả sử $Z$ vô hạn. Theo @lem:plyi-recurrent, có một từ vô hạn hồi quy đều $\omega$ mà mọi từ con hữu hạn của nó đều nằm trong $Z$. Cho $P$ là độ phức tạp của $\omega$.

*Bước 4, nhiều từ con.* Giả sử $P(m - 1) \geq m$. Chọn $m$ từ con khác nhau $v_1 > v_2 > \dots > v_m$ độ dài $m - 1$ của $\omega$. Mỗi $v_t$ xuất hiện trong mọi từ con độ dài $L(v_t)$. Vậy ta có thể chọn các vị trí $i_1 < i_2 < \dots < i_m$ với $\omega[i_t, i_t + m - 1) = v_t$ và $i_{t+1} \geq i_t + m - 1$. Đặt $U_t = \omega[i_t, i_{t+1})$ với $t < m$ và $U_m = v_m$. Mỗi $U_t$ bắt đầu bằng $v_t$, và $U_1 U_2 \cdots U_m = \omega[i_1, i_m + m - 1)$ là một từ con của $\omega$.

Ta chỉ ra rằng từ này là $m$-phân tách được. Cho $\sigma \neq \mathrm{id}$, và cho $t$ là chỉ số đầu tiên với $\sigma(t) \neq t$. Khi đó $\sigma$ biến $\{1, \dots, t - 1\}$ lên chính nó, nên $\sigma(t) > t$. Các từ $U_{\sigma(1)} \cdots U_{\sigma(m)}$ và $U_1 \cdots U_m$ trùng nhau trên $t - 1$ khối đầu tiên. Sau các khối đó, từ thứ nhất bắt đầu bằng $v_{\sigma(t)}$ và từ thứ hai bắt đầu bằng $v_t$. Đây là hai từ khác nhau độ dài $m - 1$ với $v_{\sigma(t)} < v_t$. Vậy từ thứ nhất nhỏ hơn. Do đó $Z$ chứa một từ $m$-phân tách được, trái với Bước 2.

*Bước 4, ít từ con.* Giả sử $P(m - 1) \leq m - 1$. Ở đây $m - 1 \geq 1$, nên @lem:plyi-periodic cho $\omega = uuu\cdots$ với $1 \leq \lvert u \rvert \leq m - 1$. Khi đó $u^N$ là một từ con của $\omega$ với mọi $N$, nên $u^N$ nằm trong $Z$. Điều này trái với Bước 2.

Cả hai trường hợp đều không thể xảy ra, nên $Z$ hữu hạn, và $\dim_k A \leq \lvert Z \rvert$.
:::

Trong chứng minh này, đồng nhất thức chỉ tham gia qua các từ phân tách được, và tính đại số chỉ tham gia qua các lũy thừa. Chứng minh không cho cận nào cho $\lvert Z \rvert$, vì chứng minh lập luận bằng phản chứng qua một từ vô hạn. Một biến thể gần của con đường này có trong [@belldrenskysharifi2013, Theorem 2.4], bài báo này đi theo một chứng minh của G. Pirillo. Bài đó dùng bổ đề König và một định lý của Furstenberg để có một từ hồi quy đều, và cũng đếm các từ con có cùng một độ dài. Shirshov đã chứng minh một mệnh đề mạnh hơn, định lý độ cao. Theo dạng của [@belovkharitonov2012], định lý này nói như sau. Cho một đại số hữu hạn sinh có một đồng nhất thức bậc $n$ thích hợp. Khi đó các từ không $n$-phân tách được có độ cao bị chặn, tính theo các từ có độ dài không lớn hơn $n - 1$. Độ cao bị chặn bởi $H$ nghĩa là mỗi từ như vậy là một tích của nhiều nhất $H$ lũy thừa $u^e$ của các từ $u$ với $\lvert u \rvert \leq n - 1$.

::: check chk:plyi-shirshov

1. Sắp thứ tự $a < b < c$. $abc$ có là $3$-phân tách được không? $cba$ thì sao?
2. Cho $\omega = abab\cdots$. Tìm $P(n)$ với mọi $n \geq 0$ và giá trị nhỏ nhất của $L(ab)$.
3. Trong chứng minh của @thm:plyi-shirshov, vì sao ta không thể lấy $v_1, \dots, v_m$ có độ dài $m$ thay cho $m - 1$?
:::
