---
title: Biểu diễn bởi xI - A
source: content/A4-rings/10-canonical-forms/02-canf-presentation.md
source_hash: "1d8b7047"
translator: agent
reviewed_by: ""
---

Chương 8 đã phát biểu rằng $xI - A$ là một ma trận biểu diễn của $V_A$, với một chứng minh mượn từ A2 (@prop:modh-operator-presentation). Mục này chứng minh lại điều đó bằng ngôn ngữ dãy khớp, cho mọi trường $F$, và bổ sung rằng ánh xạ thứ nhất là đơn ánh.

Viết $F[x]^n$ cho $F[x]$-môđun tự do gồm các cột $n$ đa thức, với cơ sở chuẩn $e_1, \dots, e_n$. Nó chứa $F^n$, các cột hằng. Một ma trận $M$ cỡ $n \times n$ trên $F[x]$ tác động lên nó bởi $g \mapsto Mg$.

::: theorem thm:canf-presentation (Biểu diễn của một toán tử)
Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$, và cho $\varepsilon: F[x]^n \to V_A$ là đồng cấu với $\varepsilon(e_i) = e_i$, tức là
$$ \varepsilon(f_1, \dots, f_n) = f_1(A) e_1 + \dots + f_n(A) e_n . $$
Khi đó dãy các $F[x]$-môđun
$$ 0 \longrightarrow F[x]^n \xrightarrow{\ xI - A\ } F[x]^n \xrightarrow{\ \varepsilon\ } V_A \longrightarrow 0 $$
là khớp. Vậy $V_A \cong F[x]^n / (xI - A) F[x]^n$.
:::

::: proof
Ánh xạ $\varepsilon$ tồn tại và là một đồng cấu theo @thm:modh-free-universal, vì $F[x]^n$ tự do với cơ sở $e_1, \dots, e_n$. Nó là ánh xạ đồng nhất trên các cột hằng, nên nó là toàn ánh. Viết $K = (xI - A) F[x]^n$, ảnh của ánh xạ thứ nhất.

$K \subseteq \ker \varepsilon$. Cột $j$ của $xI - A$ là $x e_j - \sum_i a_{ij} e_i$. Ảnh của nó là $A e_j - \sum_i a_{ij} e_i = 0$, vì $\sum_i a_{ij} e_i$ là cột $j$ của $A$. Vậy $\varepsilon$ triệt tiêu các cột của $xI - A$, và do đó triệt tiêu môđun con $K$ mà chúng sinh ra.

$\ker \varepsilon \subseteq K$. Trước hết ta chỉ ra rằng mỗi $f \in F[x]^n$ đồng dư modulo $K$ với một cột hằng. Với một cột hằng $c$, cột $(xI - A)c = xc - Ac$ nằm trong $K$, nên $xc \equiv Ac$, lại là một cột hằng. Quy nạp theo $k$, $x^k c$ đồng dư với cột hằng $A^k c$. Mỗi $f$ là một tổng các số hạng $x^k c$, nên $f \equiv c'$ với một cột hằng $c'$ nào đó. Bây giờ cho $\varepsilon(f) = 0$. Vì $K \subseteq \ker \varepsilon$, nên $\varepsilon(c') = \varepsilon(f) = 0$. Nhưng $\varepsilon(c') = c'$, nên $c' = 0$ và $f \in K$.

Ánh xạ thứ nhất là đơn ánh. Đặt $M = xI - A$ và $\chi_A = \det M$, một đa thức đơn khởi bậc $n$, nên $\chi_A \neq 0$. Ma trận phụ hợp thỏa $\operatorname{adj}(M)\, M = \chi_A I$ trên mọi vành giao hoán, vì đây là một đẳng thức đa thức theo các phần tử (@prop:adjugate). Nếu $Mg = 0$, thì $\chi_A g = 0$, nên mỗi phần tử của $g$ bằng $0$, vì $F[x]$ là một miền.

Định lý đẳng cấu thứ nhất cho môđun (@thm:modh-isomorphism-theorems) cho $V_A \cong F[x]^n / K$.
:::

Định lý nói rằng các vectơ $e_1, \dots, e_n$ sinh ra $V_A$, và các quan hệ giữa chúng là các cột $x e_j = A e_j$ cùng các hệ quả của chúng. Ta đặt tên cho dãy này, vì phần còn lại của chương dựa trên nó.

::: definition def:canf-operator-presentation (Biểu diễn của một toán tử)
Với một ma trận $A$ cỡ $n \times n$ trên $F$, dãy khớp của @thm:canf-presentation là **biểu diễn của một toán tử** $A$, hay của toán tử $T(v) = Av$. Với một toán tử $T$ trên một không gian $V$ có một cơ sở, đó là biểu diễn của ma trận của $T$ trong cơ sở đó.
:::

Một phép đổi cơ sở $B = S^{-1} A S$ đổi ma trận biểu diễn thành $xI - B = S^{-1}(xI - A)S$, một ma trận tương đương trên $F[x]$. Vậy môđun, và mọi thứ ta đọc ra từ nó, không phụ thuộc vào cơ sở. Theo @prop:modh-change-presentation, mọi ma trận tương đương với $xI - A$ cũng biểu diễn $V_A$. Điều đó bao gồm cả dạng chuẩn Smith của nó.

::: example ex:canf-presentation (Biểu diễn của ma trận mở đầu)
Với ma trận $A$ của @ex:canf-module,
$$ xI - A = \begin{pmatrix} x & 0 & -1 \\ 2 & x - 3 & 0 \\ 2 & -2 & x - 1 \end{pmatrix} . $$
Ta rút gọn nó trên $\mathbb{Q}[x]$. Đổi chỗ cột đầu và cột cuối, để đưa phần tử khả nghịch $-1$ vào góc. Cộng $x - 1$ lần hàng đầu vào hàng cuối, rồi cộng $x$ lần cột đầu vào cột cuối. Điều này làm sạch hàng và cột đầu:
$$ \begin{pmatrix} -1 & 0 & x \\ 0 & x - 3 & 2 \\ x - 1 & -2 & 2 \end{pmatrix} \approx \begin{pmatrix} -1 & 0 & 0 \\ 0 & x - 3 & 2 \\ 0 & -2 & x^2 - x + 2 \end{pmatrix} . $$
Khối $2 \times 2$ còn lại có phần tử khả nghịch $-2$, nên ước chung lớn nhất của các phần tử của nó là $1$. Định thức của nó là $(x - 3)(x^2 - x + 2) + 4 = x^3 - 4x^2 + 5x - 2$. Theo @prop:snf-minors, dạng chuẩn Smith là
$$ \operatorname{diag}\big(1,\ 1,\ (x - 1)^2 (x - 2)\big) . $$
Vậy $V_A \cong \mathbb{Q}[x]/(1) \oplus \mathbb{Q}[x]/(1) \oplus \mathbb{Q}[x]/((x - 1)^2(x - 2)) \cong \mathbb{Q}[x]/((x - 1)^2(x - 2))$. Điều này khớp với @ex:canf-module, nơi $e_3$ sinh ra $V_A$. @fig:canf-presentation vẽ các bước.
:::

::: figure fig:canf-presentation {fig=a4-canf-presentation width=0.95}
Từ ma trận $xI - A$ của @ex:canf-presentation tới dạng chuẩn Smith của nó và tới môđun mà nó biểu diễn. Bên trái: $xI - A$, với phần tử khả nghịch $-1$ được tô đậm. Ở giữa: dạng chuẩn Smith, với hai phần tử khả nghịch và nhân tử bất biến $(x - 1)^2(x - 2)$. Bên phải: môđun $V_A$, một môđun cyclic trên $\mathbb{Q}[x]$ với cơ sở $v, Av, A^2 v$ trên $\mathbb{Q}$.
:::

Định thức của $xI - A$ là $\chi_A$, và tích các phần tử trên đường chéo của dạng chuẩn Smith bằng nó, sai khác một phần tử khả nghịch. Vậy không phần tử nào trên đường chéo bằng $0$, và dạng chuẩn Smith là $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ với các $d_i$ đơn khởi có bậc ít nhất $1$. Các $d_i$ này là các nhân tử bất biến của A2 (@def:rcf-invariant-factors).

::: check chk:canf-presentation
1. Viết ra ma trận biểu diễn của $V_A$ với $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, và tìm dạng chuẩn Smith của nó.
2. Với $A = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$, cột hằng nào đồng dư với $x^2 e_1 + x e_2$ modulo $(xI - A) F[x]^2$?
3. Vì sao một ma trận biểu diễn $xI - A$ không bao giờ có phần tử bằng không trên đường chéo của dạng chuẩn Smith?
:::
