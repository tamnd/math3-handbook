---
title: Nhân tử bất biến và sự đồng dạng
source: content/A2-advanced-linear-algebra/07-rational-form/04-rcf-invariant-factors.md
source_hash: "977338d7"
translator: agent
reviewed_by: ""
---

Áp dụng dạng Smith cho ma trận đặc trưng $xI - A$ của một ma trận vuông $A$. Định thức của nó là $\chi_A$, khác $0$, nên dạng Smith không có số không nào trên đường chéo.

::: definition def:rcf-invariant-factors (Nhân tử bất biến)
Cho $A$ là một ma trận cỡ $n \times n$ trên $F$, và cho $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ là dạng Smith của $xI - A$, với $\deg d_i \geq 1$. Các đa thức $d_1 \mid d_2 \mid \dots \mid d_s$ là **các nhân tử bất biến** của $A$. Các nhân tử bất biến của một toán tử $T$ là các nhân tử bất biến của ma trận của nó trong một cơ sở bất kỳ.
:::

::: lean def:rcf-invariant-factors
:::

Câu cuối cần mệnh đề sau: một phép đổi cơ sở không làm thay đổi chúng. Vì $\det P$ và $\det Q$ trong $P(xI - A)Q$ là các hằng số khác không, và các $d_i$ chuẩn hóa,
$$ d_1 d_2 \cdots d_s = \det(xI - A) = \chi_A, \qquad \deg d_1 + \dots + \deg d_s = n . $$ {#eq:rcf-product}

::: proposition prop:rcf-similar-same (Các ma trận đồng dạng có cùng các nhân tử bất biến)
Nếu $B = SAS^{-1}$ với $S$ khả nghịch trên $F$ thì $xI - B \approx xI - A$. Vậy $A$ và $B$ có cùng các nhân tử bất biến.
:::

::: proof
$xI - B = S(xI - A)S^{-1}$. Theo A1, @thm:invertible-elementary, ma trận khả nghịch $S$ trên $F$ là một tích các ma trận sơ cấp trên $F$, và $S^{-1}$ cũng vậy. Đây cũng là các ma trận sơ cấp trên $F[x]$. Vậy $xI - B$ có được từ $xI - A$ bằng các phép biến đổi sơ cấp, và tính duy nhất trong @thm:rcf-smith-form cho cùng một dạng Smith.
:::

::: lean prop:rcf-similar-same
:::

Chiều ngược lại là định lý chính của mục sau. Trước đó, ta tìm các nhân tử bất biến của các khối mà định lý dùng.

::: lemma lem:rcf-companion-smith (Dạng Smith của một ma trận đồng hành) {lean="none: Mathlib không có ma trận đồng hành của một đa thức"}
Với đa thức chuẩn hóa $p$ bậc $d$, $xI - C(p) \approx \operatorname{diag}(1, \dots, 1, p)$. Vậy $C(p)$ có một nhân tử bất biến, là $p$.
:::

::: proof
Xóa hàng $1$ và cột $d$ của $xI - C(p)$. Phần còn lại có $-1$ trên đường chéo và các số không bên dưới, nên định thức con cấp $(d - 1) \times (d - 1)$ này là $(-1)^{d-1}$. Vậy $D_{d-1} = 1$, và do đó $D_j = 1$ với mọi $j < d$. Thật vậy, $D_j$ chia hết $D_{j+1}$, vì một định thức con cấp $j + 1$, khai triển theo một hàng, là một tổ hợp các định thức con cấp $j$. Theo @thm:rcf-cyclic-companion, $D_d = \det(xI - C(p)) = p$. @thm:rcf-smith-form cho $d_1 = \dots = d_{d-1} = 1$ và $d_d = p$.
:::

Với một ma trận chéo khối, ma trận đặc trưng cũng là chéo khối, và các phép biến đổi trên một khối không chạm tới các khối khác. Mệnh đề sau dùng điều này.

::: proposition prop:rcf-block-companion (Nhân tử bất biến của một ma trận đồng hành khối) {lean="none: Mathlib không có ma trận đồng hành của một đa thức"}
Cho $d_1 \mid d_2 \mid \dots \mid d_s$ là các đa thức chuẩn hóa bậc ít nhất $1$. Khi đó các nhân tử bất biến của $C(d_1) \oplus \dots \oplus C(d_s)$ là $d_1, \dots, d_s$.
:::

::: proof
Rút gọn mỗi khối của $xI - (C(d_1) \oplus \dots \oplus C(d_s))$ theo @lem:rcf-companion-smith. Kết quả là một ma trận chéo với các phần tử $d_1, \dots, d_s$ và các số một. Đổi chỗ các hàng và các cột tương ứng để đưa các số một lên đầu. Ma trận $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ ở dạng Smith, vì $d_1 \mid \dots \mid d_s$.
:::

Quan hệ chia hết là quan trọng. Với $p = x$ và $q = x + 1$, ma trận $C(x) \oplus C(x + 1) = \operatorname{diag}(0, -1)$ có ma trận đặc trưng $\operatorname{diag}(x, x + 1)$. Dạng Smith của nó là $\operatorname{diag}(1, x(x + 1))$, theo @chk:rcf-smith, chứ không phải $\operatorname{diag}(x, x + 1)$. Vậy nhân tử bất biến duy nhất của nó là $x^2 + x$, và nó đồng dạng với $C(x^2 + x)$.

::: example ex:rcf-invariant-jordan (Nhân tử bất biến từ một dạng Smith)
Theo @ex:rcf-smith-jordan, $J = J_2(2) \oplus J_1(2)$ có các nhân tử bất biến $x - 2$ và $(x - 2)^2$. Tích của chúng là $(x - 2)^3 = \chi_J$, như @eq:rcf-product nói. Nhân tử cuối là $m_J = (x - 2)^2$. @fig:rcf-divisibility-ladder vẽ các nhân tử bất biến của một ma trận lớn hơn.
:::

::: figure fig:rcf-divisibility-ladder {fig=a2-rcf-divisibility-ladder width=0.85}
Các nhân tử bất biến $d_1 = x - 1$, $d_2 = (x - 1)(x^2 + 1)$ và $d_3 = (x - 1)^2 (x^2 + 1)$ của một ma trận cỡ $8 \times 8$ trên $\mathbb{Q}$. Mỗi bậc thang đi lên nhân thêm một đa thức, nên mỗi $d_i$ chia hết nhân tử kế tiếp. Đỉnh là $m_A$, và tích của cả ba là $\chi_A$.
:::

Các nhân tử bất biến cho ngay $m_A$ và $\chi_A$. Nhân tử cuối là $m_A$: điều này suy ra từ dạng chính tắc hữu tỉ ở mục sau (@thm:rcf-rational-form). Tích là $\chi_A$, theo @eq:rcf-product. Chúng cho nhiều hơn hai đa thức này: $A$ và $B$ ở phần mở đầu của chương có cùng $\chi$, và các nhân tử bất biến $x^2 + 1, x^2 + 1$ và $(x^2 + 1)^2$ phân biệt được chúng.

::: check chk:rcf-invariant-factors
Một ma trận $A$ cỡ $7 \times 7$ có ba nhân tử bất biến. Hai nhân tử đầu là $x - 3$ và $(x - 3)(x^2 + 1)$, và $\chi_A = (x - 3)^3 (x^2 + 1)^2$. Tìm nhân tử thứ ba và $m_A$.
:::
