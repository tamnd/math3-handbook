---
title: "Dãy khớp dài"
source: content/G5-algebraic-topology/07-exact-sequences-excision/02-exc-long-exact.md
source_hash: "dd3d93be"
translator: agent
reviewed_by: ""
---

Một dãy khớp ngắn các phức xích buộc đồng điều của ba phức vào một dãy khớp dài duy nhất. Áp dụng cho một không gian và một không gian con, nó cho đồng điều của cặp. Mục này dựng dãy đó và chứng minh bổ đề năm, bổ đề so sánh hai dãy như vậy.

## Đồng cấu nối

Cho $A_\bullet$, $B_\bullet$ và $C_\bullet$ là các phức xích các nhóm abel (@def:shom-chain-complex), và cho $i \colon A_\bullet \to B_\bullet$ và $j \colon B_\bullet \to C_\bullet$ là các ánh xạ xích (@def:shom-chain-map). Dãy $0 \to A_\bullet \xrightarrow{i} B_\bullet \xrightarrow{j} C_\bullet \to 0$ là *khớp ngắn* nếu $0 \to A_n \to B_n \to C_n \to 0$ khớp với mỗi $n$. Với một không gian con $A$ của một không gian $X$, các xích kỳ dị của $A$ tạo thành một phức con của các xích kỳ dị của $X$, và phép nhúng cùng ánh xạ thương cho một dãy như vậy.

Cho $c \in C_n$ là một chu trình. Ta dựng từ nó một chu trình của $A_{n-1}$ bằng cách săn phần tử trên biểu đồ (@fig:exc-zigzag). Vì $j$ là toàn ánh, $c = j(b)$ với một $b \in B_n$ nào đó. Khi đó $j(\partial b) = \partial j(b) = \partial c = 0$, nên $\partial b = i(a)$ với đúng một $a \in A_{n-1}$. Giờ $i(\partial a) = \partial i(a) = \partial \partial b = 0$, và $i$ là đơn ánh, nên $\partial a = 0$. Định nghĩa
$$ \partial [c] = [a] \in H_{n-1}(A_\bullet) , \quad \text{where } j(b) = c \text{ and } i(a) = \partial b . $$ {#eq:exc-connecting}

::: figure fig:exc-zigzag {fig=g5-exc-zigzag width=0.75}
Đồng cấu nối. Ba cột chứa các phức $A_\bullet$, $B_\bullet$ và $C_\bullet$, với các ánh xạ biên đi xuống. Đường đi bắt đầu tại chu trình $c$ trong $C_n$, đi ngược theo $j$ về $b$, đi xuống theo $\partial$ tới $\partial b$ trong $B_{n-1}$, và đi ngược theo $i$ về $a$ trong $A_{n-1}$.
:::

Lớp $[a]$ không phụ thuộc vào các lựa chọn. Một nghịch ảnh thứ hai $b'$ của $c$ có $j(b' - b) = 0$, nên $b' = b + i(a')$ với một $a' \in A_n$ nào đó. Khi đó $\partial b' = i(a + \partial a')$, điều này làm $a$ thay đổi một biên. Nếu thay $c$ bởi $c + \partial c''$, hãy viết $c'' = j(b'')$. Khi đó $b + \partial b''$ là một nghịch ảnh của $c + \partial c''$ có cùng biên $\partial b$. Vậy @eq:exc-connecting định nghĩa một ánh xạ $\partial \colon H_n(C_\bullet) \to H_{n-1}(A_\bullet)$. Nó là một đồng cấu, vì tổng của hai bộ lựa chọn là một bộ lựa chọn cho tổng. Nó là *đồng cấu nối* của dãy.

::: theorem thm:exc-long-exact (Dãy khớp dài trong đồng điều)
Cho $0 \to A_\bullet \xrightarrow{i} B_\bullet \xrightarrow{j} C_\bullet \to 0$ là một dãy khớp ngắn các phức xích.

1. Dãy
$$ \cdots \to H_n(A_\bullet) \xrightarrow{i_*} H_n(B_\bullet) \xrightarrow{j_*} H_n(C_\bullet) \xrightarrow{\partial} H_{n-1}(A_\bullet) \xrightarrow{i_*} H_{n-1}(B_\bullet) \to \cdots $$
là khớp.
2. Dãy này có tính tự nhiên. Cho $0 \to A'_\bullet \to B'_\bullet \to C'_\bullet \to 0$ là một dãy khớp ngắn thứ hai, và cho $\alpha$, $\beta$ và $\gamma$ là các ánh xạ xích từ dãy thứ nhất sang dãy thứ hai với $\beta i = i' \alpha$ và $\gamma j = j' \beta$. Khi đó $\beta_* i_* = i'_* \alpha_*$, $\gamma_* j_* = j'_* \beta_*$ và $\alpha_* \partial = \partial' \gamma_*$.
:::

::: proof
Ta chứng minh ý 1. Ý 2 là @exr:exc-natural. Tại mỗi vị trí trong ba vị trí, ta chứng minh ảnh nằm trong hạt nhân, rồi chứng minh chiều ngược lại.

Tại $H_n(B_\bullet)$: $j_* i_* = (j i)_* = 0$. Cho $b$ là một chu trình với $j_* [b] = 0$, nên $j(b) = \partial c'$ với một $c' \in C_{n+1}$ nào đó. Viết $c' = j(b')$. Khi đó $j(b - \partial b') = 0$, nên $b - \partial b' = i(a)$ với một $a$ nào đó. Hơn nữa $i(\partial a) = \partial b = 0$, nên $a$ là một chu trình, và $i_* [a] = [b]$.

Tại $H_n(C_\bullet)$: nếu $c = j(b)$ với $b$ là một chu trình thì $\partial b = 0 = i(0)$, nên $\partial [c] = 0$. Ngược lại, cho $\partial [c] = 0$, với $b$ và $a$ như trong @eq:exc-connecting và $a = \partial a'$. Khi đó $b - i(a')$ là một chu trình, vì $\partial (b - i(a')) = i(a) - i(\partial a') = 0$. Nó được gửi tới $c$, nên $[c] = j_* [b - i(a')]$.

Tại $H_{n-1}(A_\bullet)$: $i_* \partial [c] = [i(a)] = [\partial b] = 0$. Ngược lại, cho $a$ là một chu trình với $i(a) = \partial b$. Khi đó $c = j(b)$ là một chu trình, vì $\partial c = j(i(a)) = 0$, và $\partial [c] = [a]$ theo @eq:exc-connecting.
:::

::: lean thm:exc-long-exact
:::

Dãy trong ý 1 là **dãy khớp dài trong đồng điều** của dãy khớp ngắn. Ý 2 nói rằng một ánh xạ giữa các dãy khớp ngắn cho một ánh xạ giữa các dãy khớp dài trong đó mỗi hình vuông giao hoán.

## Bổ đề năm

Hai dãy khớp dài được nối bởi các ánh xạ được so sánh nhờ bổ đề năm. Cho
$$ A_1 \xrightarrow{\alpha_1} A_2 \xrightarrow{\alpha_2} A_3 \xrightarrow{\alpha_3} A_4 \xrightarrow{\alpha_4} A_5 , \qquad B_1 \xrightarrow{\beta_1} B_2 \xrightarrow{\beta_2} B_3 \xrightarrow{\beta_3} B_4 \xrightarrow{\beta_4} B_5 $$ {#eq:exc-five-rows}
là các dãy khớp các nhóm abel, và cho $f_k \colon A_k \to B_k$ là các đồng cấu với $f_{k+1} \alpha_k = \beta_k f_k$ với $k = 1, \dots, 4$.

::: proposition prop:exc-five-lemma (Bổ đề năm)
Trong tình huống này, nếu $f_1$ là toàn ánh, $f_2$ và $f_4$ là đẳng cấu và $f_5$ là đơn ánh, thì $f_3$ là một đẳng cấu.
:::

::: proof
Đơn ánh: cho $x \in A_3$ với $f_3(x) = 0$. Khi đó $f_4(\alpha_3 x) = \beta_3 f_3(x) = 0$, nên $\alpha_3 x = 0$, và $x = \alpha_2 y$ với một $y \in A_2$ nào đó. Giờ $\beta_2 f_2(y) = f_3(x) = 0$, nên $f_2(y) = \beta_1 z$ với $z \in B_1$, và $z = f_1(w)$ vì $f_1$ là toàn ánh. Khi đó $f_2(\alpha_1 w) = \beta_1 f_1(w) = f_2(y)$, nên $y = \alpha_1 w$, vì $f_2$ là đơn ánh. Vậy $x = \alpha_2 \alpha_1 w = 0$.

Toàn ánh: cho $z \in B_3$. Vì $f_4$ là toàn ánh, $\beta_3 z = f_4(y)$ với một $y \in A_4$ nào đó. Khi đó $f_5(\alpha_4 y) = \beta_4 \beta_3 z = 0$, nên $\alpha_4 y = 0$, và $y = \alpha_3 x$ với một $x \in A_3$ nào đó. Giờ $\beta_3 (z - f_3(x)) = f_4(y) - f_4(\alpha_3 x) = 0$. Vậy $z - f_3(x) = \beta_2 u$ với $u \in B_2$, và $u = f_2(v)$ vì $f_2$ là toàn ánh. Khi đó $f_3(x + \alpha_2 v) = f_3(x) + \beta_2 f_2(v) = z$.
:::

::: lean prop:exc-five-lemma
:::

Nửa đầu của chứng minh chỉ dùng việc $f_1$ là toàn ánh và $f_2$, $f_4$ là đơn ánh. Nửa sau chỉ dùng việc $f_2$, $f_4$ là toàn ánh và $f_5$ là đơn ánh. Trong phần lớn các ứng dụng, cả bốn ánh xạ ở ngoài đều là đẳng cấu.

## Đồng điều tương đối

Cho $A$ là một không gian con của $X$. Biên của một xích kỳ dị của $A$ là một xích của $A$, nên $C_\bullet(A)$ là một phức con của $C_\bullet(X)$ (@def:shom-singular).

::: definition def:exc-relative (Đồng điều tương đối) {lean="none: Mathlib có đồng điều kỳ dị, nhưng không có đồng điều tương đối"}
Với một không gian con $A \subseteq X$, các nhóm thương $C_n(X, A) = C_n(X) / C_n(A)$, với các ánh xạ biên cảm sinh bởi $\partial$, tạo thành một phức xích. Các nhóm đồng điều $H_n(X, A)$ của nó là các **nhóm đồng điều tương đối** của cặp $(X, A)$.
:::

Nhóm $C_n(X, A)$ là nhóm abel tự do trên các đơn hình kỳ dị có ảnh không nằm trong $A$. Một lớp của $H_n(X, A)$ được cho bởi một xích $z$ của $X$ có $\partial z$ nằm trong $A$, gọi là một *chu trình tương đối*. Lớp của nó bằng $0$ khi $z = \partial w + a$ với $a$ là một xích của $A$. Một *ánh xạ cặp* $f \colon (X, A) \to (Y, B)$ là một ánh xạ $f \colon X \to Y$ với $f(A) \subseteq B$. Ánh xạ xích $f_\#$ của nó gửi $C_\bullet(A)$ vào $C_\bullet(B)$, nên nó cảm sinh $f_* \colon H_n(X, A) \to H_n(Y, B)$. Nếu $F \colon X \times I \to Y$ là một đồng luân với $F(A \times I) \subseteq B$, thì toán tử lăng trụ của @prop:shom-prism gửi các xích của $A$ tới các xích của $B$. Vậy $F_0$ và $F_1$ cảm sinh các ánh xạ đồng luân xích với nhau trên các phức thương, và chúng cảm sinh cùng một ánh xạ trên $H_n(X, A)$ theo @prop:shom-chain-homotopy.

::: proposition prop:exc-pair-sequence (Các dãy của một cặp và của một bộ ba) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $A \subseteq X$, với phép nhúng $i \colon A \to X$ và ánh xạ xích thương $j$.

1. Dãy $\cdots \to H_n(A) \xrightarrow{i_*} H_n(X) \xrightarrow{j_*} H_n(X, A) \xrightarrow{\partial} H_{n-1}(A) \to \cdots \to H_0(X, A) \to 0$ là khớp, và $\partial [z] = [\partial z]$ với mỗi chu trình tương đối $z$.
2. Nếu $A$ khác rỗng, điều tương tự vẫn đúng với $\tilde{H}_n(A)$ và $\tilde{H}_n(X)$ thay cho $H_n(A)$ và $H_n(X)$.
3. Với các không gian con $B \subseteq A \subseteq X$, dãy $\cdots \to H_n(A, B) \to H_n(X, B) \to H_n(X, A) \to H_{n-1}(A, B) \to \cdots$ của bộ ba, với các ánh xạ cảm sinh bởi các phép nhúng, là khớp.
4. Các ánh xạ cặp và ánh xạ bộ ba cho các ánh xạ giữa các dãy này trong đó mỗi hình vuông giao hoán.
:::

::: proof
1. Áp dụng @thm:exc-long-exact cho $0 \to C_\bullet(A) \to C_\bullet(X) \to C_\bullet(X, A) \to 0$. Một chu trình tương đối $z$ là một nghịch ảnh của chính lớp của nó, và $\partial z$ nằm trong $C_{n-1}(A)$, nên @eq:exc-connecting cho $\partial [z] = [\partial z]$. Dãy kết thúc bằng $H_0(X, A) \to 0$, vì $C_{-1}(A) = 0$.
2. Dùng các phức tăng cường của @def:shom-reduced, với $\mathbb{Z}$ ở bậc $-1$ cho cả $A$ và $X$. Ánh xạ tăng cường của $X$ thu hẹp thành ánh xạ tăng cường của $A$, nên phức thương vẫn là $C_\bullet(X, A)$, với $0$ ở bậc $-1$.
3. Các dãy $0 \to C_n(A) / C_n(B) \to C_n(X) / C_n(B) \to C_n(X) / C_n(A) \to 0$ là khớp, theo định lý đẳng cấu thứ ba.
4. Đây là ý 2 của @thm:exc-long-exact.
:::

Ánh xạ nối của ý 1 đưa một chu trình tương đối tới biên của nó, một chu trình của $A$. Các dãy của ý 1 và ý 2 là các *dãy khớp dài của cặp*. Ba trường hợp sau cho thấy chúng hoạt động thế nào.

1. Với một điểm $x_0 \in X$, ý 2 và $\tilde{H}_n(x_0) = 0$ (@thm:shom-point) cho $H_n(X, x_0) \cong \tilde{H}_n(X)$ với mọi $n$.
2. Nếu phép nhúng $A \to X$ là một tương đương đồng luân, thì mỗi $i_*$ là một đẳng cấu, theo @thm:shom-homotopy-invariance. Vì $i_*$ là toàn ánh, $j_* = 0$, nên $\partial$ là đơn ánh. Vì $i_*$ là đơn ánh, $\partial = 0$. Vậy $H_n(X, A) = 0$ với mọi $n$.
3. Cho $I = [0, 1]$ và $\partial I = \{ 0, 1 \}$. Ý 2 cho dãy khớp $0 = \tilde{H}_1(I) \to H_1(I, \partial I) \to \tilde{H}_0(\partial I) \to \tilde{H}_0(I) = 0$. Nhóm $\tilde{H}_0(\partial I) \cong \mathbb{Z}$ được sinh bởi $[1] - [0]$. Ánh xạ đồng nhất của $I = \Delta^1$ là một chu trình tương đối có biên này, nên lớp của nó sinh ra $H_1(I, \partial I) \cong \mathbb{Z}$. Các nhóm còn lại $H_n(I, \partial I)$ đều bằng $0$.

Dãy này cũng phân biệt một dải thường với một dải Möbius. Cho $M$ là dải Möbius và $\partial M$ là đường tròn biên của nó. Trong hình vuông của @ex:htpy-mobius, $\partial M$ là ảnh của các cạnh $y = \pm 1$. Phép co rút lên lõi gửi các cạnh này lên đường tròn lõi, và nó phủ lõi hai lần. Vậy $i_* \colon H_1(\partial M) \to H_1(M)$ là phép nhân với $2$ trên $\mathbb{Z}$ (@ex:htpy-mobius, @thm:shom-hurewicz). Cả hai không gian đều liên thông đường, nên dãy rút gọn có dạng
$$ 0 \to H_2(M, \partial M) \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to H_1(M, \partial M) \to 0 , $$
và $H_2(M, \partial M) = 0$, $H_1(M, \partial M) \cong \mathbb{Z}/2$. Với hình vành khăn $N = S^1 \times I$ cùng hai đường tròn biên của nó, mỗi đường tròn được gửi lên phần tử sinh của $H_1(N)$. Ở đây $H_1(\partial N) \cong \mathbb{Z}^2$ được gửi toàn ánh lên $\mathbb{Z}$ bởi $(s, t) \mapsto s + t$, và cùng dãy đó cho $H_2(N, \partial N) \cong \mathbb{Z}$, được sinh bởi một lớp có biên là hiệu của hai đường tròn. Chương 11 đọc hiệu này như tính định hướng được.

::: check chk:exc-long-exact
1. Cho $0 \to A_\bullet \to B_\bullet \to C_\bullet \to 0$ là khớp ngắn, với $H_n(A_\bullet) = 0$ với mọi $n$. Hãy chứng minh rằng $j_* \colon H_n(B_\bullet) \to H_n(C_\bullet)$ là một đẳng cấu với mọi $n$.
2. Hãy tính $H_n(X, \varnothing)$.
3. Cho $X$ liên thông đường và $A \subseteq X$ khác rỗng. Hãy chứng minh rằng $H_0(X, A) = 0$.
:::
