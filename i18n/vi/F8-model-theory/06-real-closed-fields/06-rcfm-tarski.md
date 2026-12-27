---
title: "Định lý Tarski"
source: content/F8-model-theory/06-real-closed-fields/06-rcfm-tarski.md
source_hash: "6c16d439"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh định lý chính của chương: lý thuyết các trường sắp thứ tự đóng thực có tính chất khử lượng từ. Chứng minh là tiêu chuẩn của Chương 4 cùng với bao đóng thực của Mục 6.5 và tính chất giá trị trung gian. Từ đó suy ra tính đầy đủ và tính quyết định được, và cũng suy ra một định lý về hình chiếu của các tập.

## Lý thuyết

Cho $\mathcal{L}_{\mathrm{or}} = \{0, 1, +, -, \cdot, <\}$ là ngôn ngữ của các vành sắp thứ tự. Lý thuyết $\operatorname{RCF}$ các *trường sắp thứ tự đóng thực* có các tiên đề sau.

1. Các tiên đề của trường sắp thứ tự (@def:reals-ordered-field).
2. Câu $\forall a \, \exists x \, (a \leq 0 \vee x^2 = a)$.
3. Với mỗi $n$ lẻ, câu $\forall c_0 \dots \forall c_{n-1} \, \exists x \, (x^n + c_{n-1} x^{n-1} + \dots + c_0 = 0)$.

Theo điều kiện 2 của @thm:rcfm-equivalents, các mô hình của $\operatorname{RCF}$ là các trường đóng thực, mỗi trường với thứ tự duy nhất của nó (@cor:rcfm-intermediate). Một chương trình có thể liệt kê các tiên đề. Một cấu trúc con của một mô hình là một vành con với thứ tự của mô hình ấy. Đó là một *miền nguyên sắp thứ tự*: một miền nguyên với một thứ tự tuyến tính sao cho từ $x < y$ suy ra $x + z < y + z$, và từ $0 < x$, $0 < y$ suy ra $0 < xy$.

::: theorem thm:rcfm-tarski (Tarski)
Lý thuyết $\operatorname{RCF}$ có tính chất khử lượng từ trong $\mathcal{L}_{\mathrm{or}}$.
:::

::: proof
Ta kiểm tra điều kiện 2 của @thm:qelm-test. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là hai trường đóng thực với một cấu trúc con chung $A$. Cho $\varphi(x, a)$ là một hội các literal với các tham số $a$ trong $A$, và cho $b \in M$ là một nghiệm của $\varphi$ trong $\mathfrak{M}$. Ta tìm một nghiệm trong $\mathfrak{N}$.

*Bước 1: một trường đóng thực chung.* Trường các thương $k$ của $A$ nhúng được vào $M$ và vào $N$ trên $A$ (@thm:idom-fraction-field). Thứ tự của $k$ mở rộng thứ tự của $A$ là duy nhất: vì $u/v = uv \cdot (1/v)^2$, phần tử $u/v$ là dương khi và chỉ khi $uv > 0$. Vậy $k$ là một trường con sắp thứ tự của $M$ và của $N$, với cùng một thứ tự. Gọi $M_0 \subseteq M$ và $N_0 \subseteq N$ là tập các phần tử đại số trên $k$. Theo @cor:rcfm-algebraic-part, cả hai đều là bao đóng thực của $k$. Theo @thm:rcfm-real-closure, có một đẳng cấu $M_0 \to N_0$ trên $k$ bảo toàn thứ tự. Ta đổi tên các phần tử của $N_0$ theo đẳng cấu này. Khi đó $R_0 = M_0 = N_0$ là một trường con sắp thứ tự của cả $M$ lẫn $N$.

*Bước 2: các literal.* Lấy một công thức nguyên tử $t_1 = t_2$ hoặc $t_1 < t_2$ với biến $x$ và các tham số $a$. Trong một vành sắp thứ tự, công thức này tương đương với $f(x) = 0$ hoặc với $f(x) > 0$, với một đa thức $f$ có hệ số trong $A$. Các phủ định tương đương với $f(x) > 0 \vee -f(x) > 0$ và với $f(x) = 0 \vee -f(x) > 0$. Ta phân phối $\wedge$ qua $\vee$. Nghiệm $b$ thỏa mãn một trong các hội. Vậy ta có thể giả sử
$$ \varphi = \bigwedge_{i} f_i(x) = 0 \;\wedge\; \bigwedge_{j} g_j(x) > 0 , \qquad f_i, g_j \in A[x] . $$
Ta bỏ mỗi $f_i$ là đa thức không. Không có $g_j$ nào là đa thức không, vì $g_j(b) > 0$.

*Bước 3: có một phương trình.* Giả sử còn một $f_i$ nào đó. Khi đó $b$ là một nghiệm của $f_i \neq 0$, nên $b$ là đại số trên $k$, và $b \in R_0 \subseteq N$. Các giá trị $f_i(b)$ và $g_j(b)$ thuộc $R_0$, và dấu của chúng là như nhau trong $M$ và trong $N$. Vậy $b$ là một nghiệm trong $\mathfrak{N}$.

*Bước 4: chỉ có các bất đẳng thức.* Gọi $c_1 < \dots < c_s$ là các nghiệm trong $M$ của tất cả các $g_j$. Chúng là đại số trên $k$, nên chúng thuộc $R_0$. Nếu $b$ là một trong các nghiệm này thì $b \in R_0$ và ta kết thúc như ở Bước 3. Nếu $b$ khác mọi nghiệm này thì $b$ thuộc một trong các khoảng $(-\infty, c_1)$, $(c_l, c_{l+1})$, $(c_s, \infty)$ của $M$, hoặc $s = 0$. Trên khoảng này không có $g_j$ nào có nghiệm, nên mỗi $g_j$ là dương trên cả khoảng, theo phần 3 của @cor:rcfm-intermediate. Chọn $d \in R_0$ trong cùng khoảng ấy: lấy $c_1 - 1$, hoặc $(c_l + c_{l+1})/2$, hoặc $c_s + 1$, hoặc $0$ nếu $s = 0$. Khi đó $g_j(d) > 0$ trong $M$ với mỗi $j$. Các giá trị này thuộc $R_0$, nên $g_j(d) > 0$ cũng đúng trong $N$, và $d$ là một nghiệm trong $\mathfrak{N}$.
:::

Chứng minh đã tìm được nghiệm ngay trong $\mathfrak{N}$, nên ta không cần một mở rộng sơ cấp. Chương 5 chứng minh định lý cho các trường đóng đại số bằng cùng tiêu chuẩn này. Ở đó, một điều kiện $\neq$ loại trừ hữu hạn điểm. Ở đây, một bất đẳng thức $>$ loại trừ trọn vẹn những khoảng, và tính chất giá trị trung gian cho biết đó là những khoảng nào.

## Tính đầy đủ và thủ tục quyết định

::: corollary cor:rcfm-decidable (Đầy đủ, đầy đủ theo mô hình và quyết định được)

1. Lý thuyết $\operatorname{RCF}$ là đầy đủ. Vậy một câu của $\mathcal{L}_{\mathrm{or}}$ đúng trong trường sắp thứ tự $\mathbb{R}$ khi và chỉ khi câu ấy đúng trong mỗi trường đóng thực.
2. Nếu $R \subseteq S$ là các trường đóng thực thì $R \preccurlyeq S$.
3. Có một thuật toán quyết định, với mỗi câu của $\mathcal{L}_{\mathrm{or}}$, xem câu ấy có đúng trong $\mathbb{R}$ hay không.
:::

::: proof
1. Trong một trường sắp thứ tự, $n \cdot 1 > 0$ với mỗi số nguyên $n \geq 1$. Vậy ánh xạ $n \mapsto n \cdot 1$ nhúng vành sắp thứ tự $\mathbb{Z}$ vào mỗi mô hình của $\operatorname{RCF}$. Theo @thm:rcfm-tarski và phần 1 của @prop:qelm-complete, lý thuyết này là đầy đủ. Trường $\mathbb{R}$ là một mô hình, nên lý thuyết của $\mathbb{R}$ là $\operatorname{RCF}$.

2. Đây là phần 2 của @prop:qelm-elementary.

3. Một câu không có lượng từ của $\mathcal{L}_{\mathrm{or}}$ so sánh hai số nguyên được tạo từ $0$ và $1$, và một chương trình có thể tính các số này. Mục 6.9 đưa ra một thuật toán khử các lượng từ. Theo @rem:qelm-decision, kết hợp hai chương trình này, ta quyết định được $\operatorname{RCF} \models \sigma$ có đúng hay không, và theo phần 1, đây chính là tính đúng sai của $\sigma$ trong $\mathbb{R}$.
:::

Kết quả này giữ lời hứa của @ex:qelm-real-field. Ở ví dụ đó, ta đã chỉ ra rằng lý thuyết của trường $\mathbb{R}$, không có ký hiệu cho thứ tự, là đầy đủ theo mô hình nếu trường sắp thứ tự $\mathbb{R}$ có tính chất khử lượng từ. Bây giờ giả thiết ấy đã được chứng minh. Vì $\mathbb{R}$ là một mô hình, phần 1 cũng chứng minh điều kiện của Mục 6.1 cho đa thức bậc bốn trong mỗi trường đóng thực: sự tương đương của hai phần là một câu của $\mathcal{L}_{\mathrm{or}}$.

## Các phép chiếu

Một **tập nửa đại số** của $R^n$, với $R$ là một trường đóng thực, là một hợp hữu hạn của các tập
$$ \{x \in R^n : f(x) = 0, \; g_1(x) > 0, \dots, g_m(x) > 0\} $$
với các đa thức $f, g_1, \dots, g_m \in R[x_1, \dots, x_n]$.

::: corollary cor:rcfm-tarski-seidenberg (Tarski và Seidenberg)
Cho $R$ là một trường đóng thực.

1. Một tập con của $R^n$ là nửa đại số khi và chỉ khi tập ấy định nghĩa được với tham số trong trường sắp thứ tự $R$.
2. Ảnh của một tập con nửa đại số của $R^{n+1}$ qua phép chiếu $R^{n+1} \to R^n$ bỏ tọa độ cuối cùng là nửa đại số.
:::

::: proof
1. Một tập nửa đại số được định nghĩa bởi một công thức với các hệ số làm tham số. Ngược lại, giả sử một công thức $\psi(x, c)$ với các tham số $c$ định nghĩa tập đã cho. Theo @thm:rcfm-tarski, trong $R$ công thức này tương đương với một công thức không có lượng từ, với cùng các tham số. Các công thức nguyên tử của nó tương đương với $f > 0$ hoặc $f = 0$, với các đa thức $f$ trên $R$. Các phủ định trở thành $f < 0 \vee f > 0$ và $f = 0 \vee f < 0$, như ở Bước 2 trên đây. Một dạng chuẩn tắc tuyển cho ta một hợp hữu hạn các tập định nghĩa bởi các hội. Trong một hội, ta thay $f_1 = 0 \wedge \dots \wedge f_r = 0$ bằng $f_1^2 + \dots + f_r^2 = 0$, và trong một trường thực hình thức, đây là cùng một tập.

2. Nếu $S$ được định nghĩa bởi $\psi(x, y, c)$ thì ảnh của $S$ được định nghĩa bởi $\exists y \, \psi(x, y, c)$. Dùng phần 1.
:::

Đây là **định lý Tarski-Seidenberg** ở dạng hình học. Trên $\mathbb{R}$, ta có thể quan sát định lý này trong hình vẽ.

::: example ex:rcfm-shadows (Hai cái bóng)
1. Cái bóng của hình tròn đóng $x^2 + y^2 \leq 1$ trên trục của $x$ là tập $x^2 \leq 1$. Nếu $x^2 + y^2 \leq 1$ thì $x^2 \leq 1$, và nếu $x^2 \leq 1$ thì có thể lấy $y = 0$.
2. Gọi $B$ là hình cầu đóng $x^2 + y^2 + z^2 \leq 1$ bỏ đi điểm $(1, 0, 0)$. Nếu $x^2 + y^2 < 1$ thì $(x, y, 0) \in B$. Nếu $x^2 + y^2 = 1$ thì điểm duy nhất của hình cầu có hình chiếu là $(x, y)$ là điểm $(x, y, 0)$, và điểm này thuộc $B$ trừ khi $(x, y) = (1, 0)$. Vậy bóng của $B$ là hình tròn đóng bỏ đi điểm $(1, 0)$, tức là tập định nghĩa bởi $x^2 + y^2 \leq 1 \wedge (x \neq 1 \vee y \neq 0)$.
:::

Cái bóng ở phần 2 không mở và cũng không đóng. Cái bóng này là nửa đại số, như phần 2 của hệ quả bảo đảm, nhưng mô tả của nó dùng cả $\neq$ lẫn $\leq$. @fig:rcfm-shadow cho thấy cái bóng này. Phép tính trên cũng đúng trong mỗi trường đóng thực.

::: figure fig:rcfm-shadow {fig=f8-rcfm-shadow width=0.72}
Hình cầu $x^2 + y^2 + z^2 \leq 1$ bỏ đi điểm $(1, 0, 0)$, được vẽ bằng đường viền, và cái bóng của hình cầu ấy trên mặt phẳng $z = 0$. Cái bóng là hình tròn đóng bỏ đi điểm $(1, 0)$, điểm này được vẽ thành một vòng tròn rỗng trên đường tròn biên. Một đường nét đứt thẳng đứng nối một điểm của hình cầu với bóng của điểm ấy, và điểm $(0, 0, 1)$ trên trục $z$ có bóng là tâm của hình tròn. Hình vẽ bỏ qua các điểm bên trong hình cầu.
:::

::: check chk:rcfm-tarski

1. Khử lượng từ khỏi $\exists x \, (x^2 + bx + c < 0)$ trên một trường đóng thực. Bước nào của chứng minh của @thm:rcfm-tarski xử lý công thức này?
2. Vì sao Bước 1 của chứng minh cần bao đóng thực, mà không chỉ cần trường $k$? Hãy xét $\exists x \, (x^2 = 2)$ với $A = \mathbb{Z}$.
3. Cho $F : R^n \to R^m$ là một ánh xạ có các tọa độ là các đa thức. Chỉ ra rằng ảnh của một tập nửa đại số qua $F$ là nửa đại số.
:::
