---
title: Xích không gian con và phép q-đếm
source: content/D2-combinatorics/04-q-analogues/06-qan-chains.md
source_hash: "bd5324a6"
translator: agent
reviewed_by: ""
---

Một hoán vị của $[n]$ là một cách sắp thứ tự các phần tử. Các tập con $\varnothing \subset \{a_1\} \subset \{a_1, a_2\} \subset \dots \subset [n]$ tạo bởi các phần tử đầu của một cách sắp thứ tự $a_1 a_2 \cdots a_n$ tạo thành một xích tập con, và có thể đọc lại cách sắp thứ tự từ xích. Mục này đếm các xích không gian con theo cùng cách đó, và gom các sự tương tự của chương thành một từ điển.

## Xích tối đại

Các không gian con của $\mathbb{F}_p^n$, sắp theo quan hệ bao hàm, tạo thành một thứ tự bộ phận. [Biểu đồ Hasse]{.idx} của nó có một hàng cho mỗi số chiều, và một cạnh đi lên từ $U$ đến $V$ khi $U \subset V$ và $\dim V = \dim U + 1$. Một [xích tối đại]{.idx} các không gian con, còn gọi là một [cờ]{.idx} đầy đủ, là một dãy
$$ \{\mathbf{0}\} = U_0 \subset U_1 \subset U_2 \subset \dots \subset U_n = \mathbb{F}_p^n \qquad \text{với } \dim U_i = i . $$
Nó là một đường đi từ đáy lên đỉnh của biểu đồ Hasse. @fig:qan-chains vẽ biểu đồ cho $\mathbb{F}_2^3$, với 7 đường thẳng và 7 mặt phẳng của @fig:qan-fano ở hai hàng giữa.

::: figure fig:qan-chains {fig=d2-qan-chains width=1.0}
Các không gian con của $\mathbb{F}_2^3$ sắp theo quan hệ bao hàm. Hàng thứ hai chứa các đường thẳng $\langle \mathbf{v} \rangle$ sinh bởi các vectơ khác không, và hàng thứ ba chứa các mặt phẳng $\mathbf{a}^{\perp} = \{\mathbf{x} : a_1 x_1 + a_2 x_2 + a_3 x_3 = 0\}$. Mỗi đường thẳng nằm trong 3 mặt phẳng. Đường được tô màu là một trong $7 \cdot 3 = 21$ xích tối đại.
:::

Các tập con của $[n]$ có $n!$ xích tối đại, mỗi xích ứng với một cách sắp thứ tự. Với không gian con, giai thừa trở thành $q$-giai thừa.

::: theorem thm:qan-maximal-chains (Xích tối đại của không gian con) {lean="none: rests on thm:qan-subspace-count"}
Số xích tối đại các không gian con của $\mathbb{F}_p^n$ là $[n]_p!$.
:::

::: proof
Mỗi cơ sở có thứ tự $(\mathbf{v}_1, \dots, \mathbf{v}_n)$ của $\mathbb{F}_p^n$ cho xích tối đại với $U_i = \operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_i)$. Mọi xích tối đại đều xuất hiện theo cách này: với mỗi $i$, chọn $\mathbf{v}_i$ trong $U_i$ nằm ngoài $U_{i-1}$. Ta đếm các cơ sở có thứ tự cho một xích cố định. Vectơ $\mathbf{v}_i$ phải nằm trong $U_i$, có $p^i$ vectơ, và không nằm trong $U_{i-1}$, có $p^{i-1}$ vectơ. Mọi cách chọn như vậy đều cho xích đó, nên mỗi xích đến từ
$$ \prod_{i=1}^{n} (p^i - p^{i-1}) = p^{\binom{n}{2}} (p - 1)^n $$
cơ sở có thứ tự. Chia số cơ sở có thứ tự @eq:qan-gl-order cho số này.
:::

Có một phép đếm thứ hai, từng bước đi lên theo xích. Các đường thẳng của $\mathbb{F}_p^n$ cho $[n]_p$ cách chọn $U_1$. Biết $U_i$, số không gian con số chiều $i + 1$ chứa nó là $[n - i]_p$ (@exr:qan-containing-line yêu cầu bạn chứng minh điều này). Vậy số xích là $[n]_p [n - 1]_p \cdots [1]_p$. Với $\mathbb{F}_2^3$ các thừa số là $7$, $3$ và $1$, như trong @fig:qan-chains.

## Hệ số q-đa thức

Hệ số đa thức $\binom{n}{k_1, \dots, k_r}$ đếm các từ có $k_j$ chữ $j$ (@thm:multinomial-count). $q$-tương tự của nó đến tiếp theo.

::: definition def:qan-q-multinomial (Hệ số q-đa thức)
Cho $k_1, \dots, k_r \ge 0$ có tổng $n$. **Hệ số q-đa thức** là
$$ \binom{n}{k_1, \dots, k_r}_q = \frac{[n]_q!}{[k_1]_q! \, [k_2]_q! \cdots [k_r]_q!} . $$ {#eq:qan-q-multinomial}
:::

::: lean def:qan-q-multinomial
:::

Với $r = 2$ nó là hệ số nhị thức Gauss $\binom{n}{k_1}_q$. Giản ước các giai thừa trong tích các nhị thức Gauss:
$$ \binom{n}{k_1, \dots, k_r}_q = \binom{k_1 + k_2}{k_2}_q \binom{k_1 + k_2 + k_3}{k_3}_q \cdots \binom{n}{k_r}_q . $$ {#eq:qan-multinomial-product}
Vậy hệ số $q$-đa thức là một đa thức với hệ số nguyên không âm, và giá trị của nó tại $q = 1$ là hệ số đa thức. Hai ý nghĩa của nhị thức Gauss được chuyển sang.

::: proposition prop:qan-multinomial-meaning (Hai ý nghĩa của hệ số q-đa thức) {lean="none: rests on the words and the subspace counts with flags"}
Cho $k_1, \dots, k_r \ge 0$ có tổng $n$.

1. Trên các từ $u$ có $k_j$ chữ $j$ với mỗi $j$, $\sum_u q^{\operatorname{inv}(u)} = \binom{n}{k_1, \dots, k_r}_q$.
2. Số xích $\{\mathbf{0}\} = V_0 \subset V_1 \subset \dots \subset V_r = \mathbb{F}_p^n$ các không gian con với $\dim V_j - \dim V_{j-1} = k_j$ với mỗi $j$ là $\binom{n}{k_1, \dots, k_r}_p$.
:::

::: proof
Cả hai phần đều chứng minh bằng quy nạp theo $r$, và trường hợp $r = 1$ là $1 = 1$. Với phần 1, đánh dấu các vị trí của chữ lớn nhất $r$ trong $u$ bằng số một và các vị trí khác bằng số không. Ta được một từ $u' \in W(n, k_r)$, và xóa các chữ $r$ khỏi $u$ cho một từ $u''$ có $k_j$ chữ $j$ với $j < r$. Cặp $(u', u'')$ xác định $u$. Một nghịch thế của $u$ gồm hai chữ nhỏ hơn $r$ là một nghịch thế của $u''$. Một nghịch thế có một chữ $r$ là một chữ $r$ đứng trước một chữ nhỏ hơn, tức một nghịch thế của $u'$. Vậy $\operatorname{inv}(u) = \operatorname{inv}(u') + \operatorname{inv}(u'')$, và @thm:qan-inversions-of-words cùng giả thiết quy nạp cho $\binom{n}{k_r}_q \binom{n - k_r}{k_1, \dots, k_{r-1}}_q$. Đó là @eq:qan-multinomial-product.

Với phần 2, chọn $V_{r-1}$ trước: một không gian con số chiều $n - k_r$, có $\binom{n}{n - k_r}_p = \binom{n}{k_r}_p$ cách theo @thm:qan-subspace-count. Phần còn lại của xích là một xích trong $V_{r-1}$, không gian này có một cơ sở gồm $n - k_r$ vectơ và do đó hành xử như $\mathbb{F}_p^{n - k_r}$. Theo giả thiết quy nạp có $\binom{n - k_r}{k_1, \dots, k_{r-1}}_p$ cách chọn nó.
:::

Khi mọi $k_j = 1$, phần 1 là @eq:qan-factorial-inversions và phần 2 là @thm:qan-maximal-chains.

## Từ điển

@fig:qan-dictionary gom các sự tương tự của chương. Bên trái là tập hữu hạn $[n]$ cùng các tập con của nó, và bên phải là không gian $\mathbb{F}_q^n$ cùng các không gian con của nó. Mỗi số đếm ở bên phải là một đa thức theo $q$, và tại $q = 1$ nó trở thành số đếm ở bên trái.

::: figure fig:qan-dictionary {fig=d2-qan-dictionary width=1.0}
Từ điển từ tập hợp sang không gian con. Mỗi hàng ghép một đối tượng hoặc một quy tắc cho tập $[n]$ với tương tự của nó cho không gian $\mathbb{F}_q^n$. Các số đếm ở bên phải trở thành các số đếm ở bên trái tại $q = 1$.
:::

Các hàng theo một quy luật. Kích thước của một tập trở thành số chiều của một không gian con. Số $n$ phần tử trở thành số $[n]_q$ đường thẳng. Hợp của các tập trở thành tổng của các không gian con. Quy tắc $|A \cup B| + |A \cap B| = |A| + |B|$ trở thành @thm:dimension-of-sum. $n!$ cách sắp thứ tự của một tập trở thành $[n]_q!$ xích tối đại.

Từ điển không hoàn hảo. Một tập con $A$ của $[n]$ có một phần bù, là tập $[n] \setminus A$. Một không gian con $U$ số chiều $k$ có nhiều phần bù, là các không gian con $W$ số chiều $n - k$ với $U \cap W = \{\mathbf{0}\}$. Số của chúng là $q^{k(n - k)}$, số hạng bậc cao nhất của $\binom{n}{k}_q$ (@exr:qan-containing-line). Vậy các phép toán dùng phần bù, như bao hàm và loại trừ, thay đổi hình thức. Chương 9 so sánh hai thứ tự qua các hàm Möbius của chúng.

Một cách đọc từ điển coi cột bên trái như trường hợp của một trường có một phần tử, và nhiều kết quả về trường hữu hạn có một phiên bản cho tập hợp theo nghĩa này. Không có trường nào có một phần tử, nhưng quy luật đó dẫn đường cho việc tìm các $q$-tương tự. D5 dùng trực tiếp cột bên phải: một mã tuyến tính là một không gian con của $\mathbb{F}_q^n$, và các phép đếm của chương này đếm các mã.

::: check chk:qan-chains
1. $\mathbb{F}_3^3$ có bao nhiêu xích tối đại các không gian con?
2. Tính $\binom{4}{1, 2, 1}_q$ theo @eq:qan-multinomial-product, và kiểm tra giá trị của nó tại $q = 1$.
3. Đếm các xích $\{\mathbf{0}\} \subset V_1 \subset \mathbb{F}_2^3$ với $\dim V_1 = 2$, và so sánh với phần 2 của @prop:qan-multinomial-meaning.
:::
