---
title: "Đại số Banach"
source: content/N7-functional-analysis/11-banach-algebras/02-gelf-algebras.md
source_hash: "d7d61dd1"
translator: agent
reviewed_by: ""
---

Đại số Wiener, các toán tử trên một không gian Banach và các hàm liên tục trên một không gian compact có cùng một cấu trúc: một chuẩn đầy đủ và một phép nhân được chuẩn kiểm soát. Mục này định nghĩa cấu trúc đó, và mở rộng phổ và công thức Gelfand của Chương 8 cho nó.

::: definition def:gelf-banach-algebra (Đại số Banach)
Một **đại số Banach** là một không gian Banach phức $A$ cùng với một phép nhân $(a, b) \mapsto a b$ có tính kết hợp, song tuyến tính và thỏa mãn
$$ \lVert a b \rVert \le \lVert a \rVert \, \lVert b \rVert \qquad (a, b \in A) . $$
Một phần tử đơn vị của $A$ là một phần tử $1$ với $1 a = a 1 = a$ với mỗi $a$ và $\lVert 1 \rVert = 1$. Đại số được gọi là giao hoán nếu $a b = b a$ với mọi $a, b$. Một phần tử $a$ được gọi là khả nghịch nếu $a b = b a = 1$ với một $b \in A$ nào đó, và phần tử đó là nghịch đảo $a^{-1}$ của nó.
:::

::: lean def:gelf-banach-algebra
:::

Phần tử đơn vị là duy nhất: nếu $1$ và $1'$ là các phần tử đơn vị, thì $1 = 1 \cdot 1' = 1'$. Bất đẳng thức làm cho phép nhân liên tục: $\lVert a b - a' b' \rVert \le \lVert a - a' \rVert \lVert b \rVert + \lVert a' \rVert \lVert b - b' \rVert$. Trong chương này, mỗi đại số Banach đều có phần tử đơn vị, trừ khi ta nói khác. Một đại số con đóng của $A$ chứa $1$ lại là một đại số Banach.

## Bốn ví dụ

1. Với một không gian Banach $X \ne \{0\}$, các toán tử bị chặn $B(X)$ với chuẩn toán tử và phép nhân $S T = S \circ T$ tạo thành một đại số Banach với phần tử đơn vị $I$. Bất đẳng thức $\lVert S T \rVert \le \lVert S \rVert \lVert T \rVert$ đúng theo định nghĩa của chuẩn. Nếu $\dim X \ge 2$, thì $B(X)$ không giao hoán.
2. Với một không gian Hausdorff compact $K$, các hàm liên tục $C(K)$ với chuẩn cực đại và phép nhân theo từng điểm tạo thành một đại số Banach giao hoán. Phần tử đơn vị là hàm hằng $1$, và $\lVert f g \rVert_\infty \le \lVert f \rVert_\infty \lVert g \rVert_\infty$.
3. Không gian $\ell^1(\mathbb{Z})$ với tích chập
$$ (x * y)_n = \sum_{k \in \mathbb{Z}} x_k \, y_{n - k} $$ {#eq:gelf-convolution}
là một đại số Banach giao hoán. Ước lượng của Mục 11.1 cho $\lVert x * y \rVert_1 \le \lVert x \rVert_1 \lVert y \rVert_1$. Phần tử đơn vị là $e_0$, và $e_m * e_n = e_{m + n}$. Ánh xạ $x \mapsto \sum_n x_n e^{i n t}$ là một song ánh tuyến tính từ $\ell^1(\mathbb{Z})$ lên $W$ bảo toàn chuẩn, và theo @eq:gelf-product nó biến $x * y$ thành tích của các hàm. Vậy $W$ và $\ell^1(\mathbb{Z})$ là cùng một đại số Banach. Các dãy với $x_n = 0$ cho $n < 0$ tạo thành một đại số con đóng $\ell^1(\mathbb{N})$, vì với chúng tổng trong @eq:gelf-convolution chạy trên $0 \le k \le n$.
4. Cho $\overline{\mathbb{D}}$ là đĩa đơn vị đóng. Đại số đĩa $\mathcal{A}(\mathbb{D})$ là bao đóng của các đa thức trong $C(\overline{\mathbb{D}})$. Nó là một đại số con đóng của $C(\overline{\mathbb{D}})$ chứa $1$, nên nó là một đại số Banach giao hoán.

@fig:gelf-algebras minh họa bốn ví dụ giao hoán, mỗi ví dụ cùng với không gian compact mà Mục 11.3 gắn cho nó. Với $\ell^1(\mathbb{Z})$, không gian này là đường tròn, còn với $\ell^1(\mathbb{N})$ và $\mathcal{A}(\mathbb{D})$ nó là đĩa đóng.

::: figure fig:gelf-algebras {fig=n7-gelf-algebras width=0.95}
Bốn đại số Banach giao hoán và các không gian đặc trưng của chúng: $C(K)$ với một không gian compact $K$, ở đây là một đoạn đóng; $\ell^1(\mathbb{Z})$ với đường tròn đơn vị; $\ell^1(\mathbb{N})$ và đại số đĩa, mỗi đại số với đĩa đơn vị đóng. Trong mỗi hình, điểm được đánh dấu là một đặc trưng.
:::

## Các phần tử khả nghịch

Cho $G(A)$ là tập các phần tử khả nghịch của $A$. Nếu $a, b \in G(A)$, thì $a b \in G(A)$, với nghịch đảo $b^{-1} a^{-1}$. Chuỗi Neumann của N3 (@prop:cmap-neumann) dùng được trong mỗi đại số Banach.

::: proposition prop:gelf-units-open (Các phần tử khả nghịch tạo thành một tập mở)
1. Nếu $\lVert a \rVert < 1$, thì $1 - a$ khả nghịch, $(1 - a)^{-1} = \sum_{n=0}^{\infty} a^n$, và $\lVert (1 - a)^{-1} \rVert \le 1/(1 - \lVert a \rVert)$.
2. Cho $a \in G(A)$ và $\lVert b - a \rVert < 1 / \lVert a^{-1} \rVert$. Khi đó $b \in G(A)$. Vậy $G(A)$ là tập mở.
3. Trong phần 2, đặt $q = \lVert a^{-1} \rVert \lVert b - a \rVert$. Khi đó $\lVert b^{-1} - a^{-1} \rVert \le \lVert a^{-1} \rVert \, q / (1 - q)$. Vậy ánh xạ $a \mapsto a^{-1}$ liên tục trên $G(A)$.
:::

::: proof
Phần 1 chính là chứng minh của @prop:cmap-neumann, từng chữ một, với $a$ thay cho toán tử. Vì $\lVert a^n \rVert \le \lVert a \rVert^n$, các tổng riêng $s_N = \sum_{n \le N} a^n$ tạo thành một dãy Cauchy, và $(1 - a) s_N = s_N (1 - a) = 1 - a^{N+1} \to 1$.

Với phần 2, đặt $c = a^{-1} (a - b)$. Khi đó $\lVert c \rVert \le q < 1$, và $b = a (1 - c)$ là tích của hai phần tử khả nghịch, theo phần 1.

Với phần 3, $b^{-1} = (1 - c)^{-1} a^{-1}$, nên
$$ b^{-1} - a^{-1} = \big( (1 - c)^{-1} - 1 \big) a^{-1} = \sum_{n=1}^{\infty} c^n a^{-1} , $$
với chuẩn nhiều nhất là $\sum_{n \ge 1} q^n \lVert a^{-1} \rVert = \lVert a^{-1} \rVert q / (1 - q)$.
:::

::: lean prop:gelf-units-open
:::

Hình cầu của phần 2 có thể chạm tới tập các phần tử không khả nghịch. @fig:gelf-units minh họa điều này trong đại số các ma trận phức cỡ $2 \times 2$ với chuẩn toán tử, cho $a = \operatorname{diag}(2, 1)$, nên $\lVert a^{-1} \rVert = 1$. Hình vẽ mặt phẳng các ma trận đối xứng thực $\begin{pmatrix} 2 + s & t \\ t & 1 + s \end{pmatrix}$. Hiệu của chúng với $a$ có các trị riêng $s \pm t$, nên hình cầu là hình vuông $|s| + |t| < 1$. Các ma trận không khả nghịch thỏa mãn $(2 + s)(1 + s) = t^2$, và đường cong này chạm hình vuông tại $s = -1$, $t = 0$.

::: figure fig:gelf-units {fig=n7-gelf-units width=0.6}
Mặt phẳng các ma trận đối xứng với đường chéo $(2 + s, 1 + s)$ và các phần tử $t$ ngoài đường chéo. Hình vuông tô bóng là hình cầu của phần 2 của @prop:gelf-units-open quanh $\operatorname{diag}(2, 1)$. Hai đường cong tạo thành tập các ma trận không khả nghịch. Tập này chạm hình vuông tại một đỉnh.
:::

## Phổ

Phổ được định nghĩa như trong Chương 8. Với $a \in A$, $\sigma(a)$ là tập các $z \in \mathbb{C}$ sao cho $z - a$ không khả nghịch, và $r(a) = \max \{ |z| : z \in \sigma(a) \}$ là bán kính phổ. Với $A = B(X)$, một toán tử khả nghịch trong $B(X)$ đúng khi nó là một song ánh, theo định lý nghịch đảo bị chặn (@thm:omap-bounded-inverse). Vậy $\sigma(T)$ là phổ của @def:sptr-spectrum. Trên $\mathbb{C} \setminus \sigma(a)$, đặt $R(z) = (z - a)^{-1}$.

@exr:sptr-gelfand-ring đã yêu cầu hai kết quả tiếp theo. Bây giờ ta chứng minh chúng. Các chứng minh của Mục 8.4 và 8.5 vẫn dùng được với ba thay đổi: $a$ thay cho $T$, $1$ thay cho $I$, và một phiếm hàm $f \in A^*$ áp dụng cho $R(z)$ thay cho $f(R(z) x)$.

::: proposition prop:gelf-spectrum (Phổ compact và khác rỗng)
Với mỗi $a \in A$, $\sigma(a)$ là một tập con compact và khác rỗng của đĩa $|z| \le \lVert a \rVert$.
:::

::: proof
Với $|z| > \lVert a \rVert$, viết $z - a = z (1 - a / z)$. Phần tử này khả nghịch theo phần 1 của @prop:gelf-units-open. Theo phần 2, phần bù của $\sigma(a)$ là tập mở. Vậy $\sigma(a)$ đóng và bị chặn, như trong @thm:sptr-closed-bounded, và giải thức liên tục theo phần 3.

Đẳng thức giải thức @prop:sptr-resolvent-identity đúng với cùng chứng minh. Với $f \in A^*$, phần 1 của @lem:sptr-cauchy-riemann đúng cho $g(z) = f(R(z))$, với $f(R(z)^2)$ thay cho $f(R(z)^2 x)$. Giả sử $\sigma(a)$ rỗng. Khi đó chứng minh của @thm:sptr-nonempty cho $f(a^{-1}) = 0$ với mỗi $f \in A^*$. Ở đây $a^{-1} \ne 0$, vì $a a^{-1} = 1 \ne 0$. Một phiếm hàm đạt chuẩn (@exr:hahn-complex-real) cho một $f$ với $f(a^{-1}) = \lVert a^{-1} \rVert \ne 0$, mâu thuẫn.
:::

::: lean prop:gelf-spectrum
:::

::: proposition prop:gelf-radius (Công thức Gelfand)
Với mỗi $a \in A$,
$$ r(a) = \lim_{n \to \infty} \lVert a^n \rVert^{1/n} = \inf_{n \ge 1} \lVert a^n \rVert^{1/n} . $$
:::

::: proof
Chứng minh của @prop:sptr-polynomial-mapping cho $z^n \in \sigma(a^n)$ với $z \in \sigma(a)$, nên $r(a)^n \le r(a^n) \le \lVert a^n \rVert$. Với cận kia, ta theo chứng minh của @thm:sptr-gelfand với $h(z) = z^{n+1} f(R(z))$ và $f \in A^*$. Trung bình của $h$ trên một đường tròn lớn là $f(a^n)$, nên $|f(a^n)| \le C_\rho \rho^{n+1} \lVert f \rVert$. Một phiếm hàm đạt chuẩn với $f(a^n) = \lVert a^n \rVert$ và $\lVert f \rVert = 1$ cho $\lVert a^n \rVert \le C_\rho \rho^{n+1}$ với mỗi $\rho > r(a)$.
:::

::: lean prop:gelf-radius
:::

Phổ phụ thuộc vào đại số. Trong $C(\mathbb{T})$, hàm $z$ có nghịch đảo $\overline{z}$, và phổ của nó là $\mathbb{T}$. Trong đại số đĩa, phổ của nó là $\overline{\mathbb{D}}$. Phần 3 của @exr:sptr-gelfand-ring đã chỉ ra điều này cho bao đóng của các đa thức trong $C(\mathbb{T})$, tức là đại số đĩa thu hẹp lên đường tròn, theo nguyên lý môđun cực đại. Mục 11.4 tìm thấy cùng hiện tượng đó cho $e_1$ trong $\ell^1(\mathbb{Z})$ và trong $\ell^1(\mathbb{N})$.

## Định lý Gelfand-Mazur

Một đại số Banach trong đó mỗi phần tử khác không đều khả nghịch được gọi là một đại số chia Banach. Kết quả tiếp theo là **định lý Gelfand-Mazur**.

::: theorem thm:gelf-mazur (Gelfand-Mazur)
Cho $A$ là một đại số Banach có đơn vị, trong đó mỗi phần tử khác không đều khả nghịch. Khi đó $A = \{ z 1 : z \in \mathbb{C} \}$.
:::

::: proof
Cho $a \in A$. Theo @prop:gelf-spectrum, có một $z \in \sigma(a)$. Khi đó $z - a$ không khả nghịch, nên $z - a = 0$ và $a = z 1$.
:::

::: lean thm:gelf-mazur
:::

Định lý cần vô hướng phức. Trên trường số thực, $\mathbb{C}$ là một đại số chia Banach có số chiều $2$. Mục 11.3 áp dụng định lý cho các thương của một đại số Banach giao hoán.

::: check chk:gelf-algebras
1. Cho $\lVert a \rVert < 1$. Chứng minh rằng $\lVert (1 - a)^{-1} - 1 \rVert \le \lVert a \rVert / (1 - \lVert a \rVert)$.
2. Tìm $\sigma(f)$ và $r(f)$ với $f(s) = s^2$ trong $C[-1, 2]$, và kiểm tra công thức Gelfand.
3. Cho $N$ là ma trận cỡ $2 \times 2$ có phần tử $1$ ở góc phía trên đường chéo và $0$ ở mọi chỗ khác. Tìm $\sigma(N)$, $r(N)$ và $\lVert N \rVert$ trong $B(\mathbb{C}^2)$.
:::
