---
title: "Một mô hình ở mỗi cỡ"
source: content/F8-model-theory/01-structures-theories/06-mstr-sizes.md
source_hash: "ed0ebda9"
translator: agent
reviewed_by: ""
---

Thứ tự $(\mathbb{Q}, <)$ là một cấu trúc con sơ cấp đếm được của $(\mathbb{R}, <)$. F2 chứng minh rằng mỗi cấu trúc trong một ngôn ngữ đếm được có một cấu trúc con sơ cấp đếm được (@thm:lsk-downward). Mục này bỏ từ “đếm được”: nó tìm các cấu trúc con sơ cấp ở mỗi cỡ mà ngôn ngữ cho phép.

## Thêm nhân chứng cho đến khi đủ

Cho $X \subseteq M$. Tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught) cho biết khi nào một cấu trúc con là sơ cấp: nếu một công thức $\exists y \, \varphi(a, y)$ với $a$ trong cấu trúc con đúng trong $\mathfrak{M}$, thì một trong các nhân chứng của nó phải nằm trong cấu trúc con. Vì thế ta thêm các nhân chứng vào $X$. Các phần tử mới sinh ra các công thức mới, các công thức này lại cần nhân chứng mới, nên ta lặp lại bước ấy. Sau $\aleph_0$ bước, không còn thiếu gì nữa.

::: theorem thm:mstr-downward (Cấu trúc con sơ cấp có cỡ cho trước)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, cho $X \subseteq M$, và cho $\kappa$ là một bản số với
$$ \lvert X \rvert + \lvert \mathcal{L} \rvert \leq \kappa \leq \lvert M \rvert . $$
Khi đó có một cấu trúc con sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ với $X \subseteq N$ và $\lvert N \rvert = \kappa$.
:::

::: lean thm:mstr-downward
:::

Vì $\lvert \mathcal{L} \rvert \geq \aleph_0$, bản số $\kappa$ là vô hạn, và một cấu trúc có một bản số $\kappa$ như vậy cũng là vô hạn.

::: proof
Với mỗi $\mathcal{L}$-công thức $\varphi(x, y)$, trong đó $x$ là một bộ gồm $n$ biến và $y$ là một biến, chọn một hàm Skolem $f_\varphi \colon M^n \to M$ (@def:lsk-skolem-function): nếu $\mathfrak{M} \models \exists y \, \varphi(a, y)$, thì $\mathfrak{M} \models \varphi(a, f_\varphi(a))$. Với các bộ $a$ khác, giá trị là một phần tử tùy ý. Với $n = 0$, hàm này là một phần tử của $M$. Việc chọn đồng thời cho mọi $\varphi$ và mọi $a$ dùng tiên đề chọn.

Chọn một tập $X_0$ với $X \subseteq X_0 \subseteq M$ và $\lvert X_0 \rvert = \kappa$. Ta định nghĩa bằng đệ quy
$$ X_{i + 1} = X_i \cup \{ f_\varphi(a) : \varphi(x, y) \text{ là một } \mathcal{L}\text{-công thức và } a \text{ là một bộ trong } X_i \} , \qquad N = \bigcup_{i \in \mathbb{N}} X_i . $$

*Cỡ.* Một tập có cỡ $\kappa$ có $\kappa + \kappa^2 + \kappa^3 + \cdots = \kappa$ bộ hữu hạn, theo @thm:crd-hessenberg. Vậy nếu $\lvert X_i \rvert = \kappa$, thì $\lvert X_{i + 1} \rvert \leq \kappa + \lvert \mathcal{L} \rvert \cdot \kappa = \kappa$. Bằng quy nạp, mỗi $X_i$ có cỡ $\kappa$, và $\lvert N \rvert \leq \aleph_0 \cdot \kappa = \kappa$.

*Một cấu trúc con.* Cho $f$ là một ký hiệu hàm của $\mathcal{L}$ và $a$ là một bộ trong $N$. Khi đó $a$ nằm trong một $X_i$ nào đó. Nhân chứng duy nhất của $\exists y \, (f(a) = y)$ là $f(a)$, nên $f(a) \in X_{i + 1}$. Với một hằng $c$, ta dùng công thức $c = y$. Vậy $N$ là miền của một cấu trúc con $\mathfrak{N}$.

*Tính sơ cấp.* Cho $a$ là một bộ trong $N$ với $\mathfrak{M} \models \exists y \, \varphi(a, y)$. Bộ $a$ cũng nằm trong một $X_i$ nào đó, và $f_\varphi(a) \in X_{i + 1} \subseteq N$ là một nhân chứng. Theo tiêu chuẩn Tarski-Vaught, $\mathfrak{N} \preccurlyeq \mathfrak{M}$.
:::

@fig:mstr-skolem cho thấy vì sao $\aleph_0$ bước là đủ: một bộ là hữu hạn, nên ở một bước nào đó nó đã có đủ các thành phần, và các nhân chứng của nó xuất hiện ở bước tiếp theo.

::: figure fig:mstr-skolem {fig=f8-mstr-skolem width=0.95}
Các tập $X_0 \subseteq X_1 \subseteq X_2 \subseteq \cdots$ của chứng minh, bên trong $M$. Với một bộ trong một tập, các giá trị của những hàm Skolem tại bộ ấy nằm trong tập tiếp theo. Hợp $N$ đóng với mọi hàm này. Hình vẽ cho thấy ba tập của dãy vô hạn và một giá trị cho mỗi bước.
:::

## Mọi cỡ

Định lý đi lên của F2 cho các mở rộng sơ cấp lớn, và định lý ở trên lại đi xuống. Kết hợp hai định lý, ta đạt được mỗi cỡ kể từ $\lvert \mathcal{L} \rvert$ trở lên.

::: corollary cor:mstr-each-size (Một mô hình ở mỗi cỡ)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc vô hạn và cho $\kappa \geq \lvert \mathcal{L} \rvert$ là một bản số. Khi đó có một cấu trúc $\mathfrak{N}$ với $\mathfrak{N} \equiv \mathfrak{M}$ và $\lvert N \rvert = \kappa$. Vậy một tập $\mathcal{L}$-câu có một mô hình vô hạn thì có một mô hình ở cỡ $\kappa$ với mỗi $\kappa \geq \lvert \mathcal{L} \rvert$.
:::

::: proof
Đặt $\mu = \max(\kappa, \lvert M \rvert)$. Theo @thm:lsk-upward có một cấu trúc $\mathfrak{M}_1$ có cỡ $\mu$ và một phép nhúng sơ cấp của $\mathfrak{M}$ vào $\mathfrak{M}_1$, nên $\mathfrak{M}_1 \equiv \mathfrak{M}$. Vì $\lvert \mathcal{L} \rvert \leq \kappa \leq \mu$, @thm:mstr-downward với $X = \emptyset$ cho $\mathfrak{N} \preccurlyeq \mathfrak{M}_1$ có cỡ $\kappa$. Khẳng định thứ hai suy ra từ đó, vì các cấu trúc tương đương sơ cấp là mô hình của cùng các câu.
:::

::: lean cor:mstr-each-size
:::

Dưới $\lvert \mathcal{L} \rvert$, kết quả có thể không đúng. Một ngôn ngữ có một hằng cho mỗi số thực có một lý thuyết có mô hình vô hạn nhưng không có mô hình đếm được (@exr:mstr-uncountable-language).

## Những gì một mô hình nhỏ phải chứa

Ta được chọn $X$, nhưng một số phần tử luôn nằm trong $\mathfrak{N}$, dù ta chọn thế nào.

::: example ex:mstr-countable-reals (Một phần đếm được của trường số thực)
Cho $\mathfrak{M} = (\mathbb{R}, +, \cdot, <)$. Theo @thm:mstr-downward có một cấu trúc đếm được $\mathfrak{K} \preccurlyeq \mathfrak{M}$, và ta có thể đưa $\pi$, hoặc một tập đếm được bất kỳ các số thực, vào $\mathfrak{K}$. Ta khẳng định rằng mỗi số thực đại số đều nằm trong $K$.

Trước hết, $0$ là số $x$ duy nhất với $x + x = x$, và $1$ là số $x$ duy nhất khác $0$ với $x \cdot x = x$. Vậy các phương trình giữa các đa thức với hệ số nguyên có thể được viết thành các công thức không có tham số: chuyển các hạng tử có hệ số âm sang vế kia, và viết các hệ số thành tổng của các số một. Bây giờ cho $r$ là một nghiệm thực của một đa thức $p \neq 0$ với hệ số nguyên, và giả sử có đúng $i$ nghiệm thực của $p$ nhỏ hơn $r$. Cho $\rho(y)$ là một công thức nói rằng: $p(y) = 0$, và có đúng $i$ phần tử khác nhau $z < y$ với $p(z) = 0$. Khi đó $\mathfrak{M} \models \rho(r)$, và không phần tử nào khác của $\mathbb{R}$ thỏa mãn công thức này.

Ta có $\mathfrak{M} \models \exists y \, \rho(y)$, nên $\mathfrak{K} \models \rho(b)$ với một $b \in K$ nào đó. Vì $\mathfrak{K} \preccurlyeq \mathfrak{M}$, ta cũng có $\mathfrak{M} \models \rho(b)$. Do đó $b = r$, và $r \in K$.
:::

Chẳng hạn, $\sqrt{2}$ là nghiệm của $y^2 - 2$ có đúng một nghiệm nhỏ hơn nó. Bước cuối của ví dụ đúng trong trường hợp tổng quát: nếu một phần tử của $\mathfrak{M}$ định nghĩa được không cần tham số, thì nó nằm trong mỗi cấu trúc con sơ cấp của $\mathfrak{M}$. Mục 1.8 nghiên cứu những phần tử như thế. Các số thực đại số tạo thành một trường đếm được, và Chương 6 chỉ ra rằng chính trường này là một cấu trúc con sơ cấp của $\mathfrak{M}$. Theo ví dụ trên, nó là cấu trúc con sơ cấp nhỏ nhất.

::: check chk:mstr-sizes
1. Chứng minh của @thm:mstr-downward dùng $\lvert \mathcal{L} \rvert \leq \kappa$ ở chỗ nào?
2. Thứ tự $(\mathbb{R}, <)$ có cấu trúc con sơ cấp nào có cỡ $\aleph_1$ không?
3. Theo @thm:mstr-downward, ta được điều gì khi $X = M$?
:::
