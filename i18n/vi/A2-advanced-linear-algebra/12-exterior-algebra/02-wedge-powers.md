---
title: Lũy thừa ngoài
source: content/A2-advanced-linear-algebra/12-exterior-algebra/02-wedge-powers.md
source_hash: "3d8369b8"
translator: agent
reviewed_by: ""
---

Chứng minh của @prop:wedge-top-forms khai triển một dạng thay phiên trên các bộ vectơ cơ sở. Hãy làm như vậy với $k$ vectơ của $F^n$, trong đó $k < n$. Nếu $f$ là thay phiên và $k$-tuyến tính, và $v_j = \sum_i a_{ij} e_i$ với $j = 1, \dots, k$, thì
$$ f(v_1, \dots, v_k) = \sum_{i_1, \dots, i_k} a_{i_1 1} \cdots a_{i_k k} \, f(e_{i_1}, \dots, e_{i_k}) . $$
Các số hạng có một chỉ số lặp lại bằng 0. Trong mỗi số hạng khác, các chỉ số lập thành một tập $S = \{s_1 < \dots < s_k\}$ theo một thứ tự nào đó, và phần 2 của @prop:wedge-alternating-rules đưa chúng về thứ tự tăng dần với cái giá là một dấu. Gom các số hạng có cùng tập $S$. Các hệ số của chúng cộng lại thành tổng có dấu trên các hoán vị của $S$, và tổng đó là định thức của ma trận $k \times k$ gồm các hàng $s_1, \dots, s_k$ của $A = [v_1 \; \cdots \; v_k]$. Ta viết $A_S$ cho ma trận này. Vậy
$$ f(v_1, \dots, v_k) = \sum_{S} \det(A_S) \, f(e_{s_1}, \dots, e_{s_k}) , $$ {#eq:wedge-expand}
trong đó $S$ chạy trên các tập con $k$ phần tử của $\{1, \dots, n\}$. Một ánh xạ thay phiên được xác định bởi $\binom{n}{k}$ giá trị của nó trên các bộ tăng dần gồm các vectơ cơ sở. Bây giờ ta dựng không gian chứa các giá trị này.

::: definition def:wedge-exterior-power (Lũy thừa ngoài)
Cho $V$ là một không gian vectơ trên $F$ và $k \ge 1$. Một **lũy thừa ngoài** $\Lambda^k V$ là một không gian vectơ cùng với một ánh xạ $k$-tuyến tính thay phiên $V^k \to \Lambda^k V$, viết là $(v_1, \dots, v_k) \mapsto v_1 \wedge \dots \wedge v_k$. Nó có tính chất phổ dụng sau: với mọi không gian vectơ $W$ và mọi ánh xạ $k$-tuyến tính thay phiên $f : V^k \to W$, có đúng một ánh xạ tuyến tính $L : \Lambda^k V \to W$ với
$$ L(v_1 \wedge \dots \wedge v_k) = f(v_1, \dots, v_k) \quad \text{với mọi } v_1, \dots, v_k \in V . $$
Ta đặt $\Lambda^0 V = F$ và $\Lambda^1 V = V$. Các phần tử của $\Lambda^k V$ được gọi là các $k$-vectơ, và các phần tử $v_1 \wedge \dots \wedge v_k$ là các tích ngoài của $k$ vectơ.
:::

::: lean def:wedge-exterior-power
:::

Như trong @thm:tp-universal, hai lũy thừa ngoài đẳng cấu với nhau qua đúng một đẳng cấu biến tích ngoài thành tích ngoài, nên ta có thể nói về lũy thừa ngoài.

::: proposition prop:wedge-construction (Xây dựng $\Lambda^k V$) {lean="none: Mathlib dựng lũy thừa ngoài bên trong đại số ngoài, không phải dưới dạng thương này của lũy thừa tensor"}
Cho $A_k$ là không gian con của $V^{\otimes k} = V \otimes \dots \otimes V$ sinh bởi các tensor $v_1 \otimes \dots \otimes v_k$ với $v_i = v_j$ cho một cặp $i \ne j$ nào đó. Không gian thương $V^{\otimes k} / A_k$, với $v_1 \wedge \dots \wedge v_k$ được định nghĩa là lớp của $v_1 \otimes \dots \otimes v_k$, là một lũy thừa ngoài của $V$.
:::

::: proof
Hợp của $(v_1, \dots, v_k) \mapsto v_1 \otimes \dots \otimes v_k$ và ánh xạ thương $\pi$ là $k$-tuyến tính, và nó thay phiên, vì một tensor có hai thừa số bằng nhau nằm trong $A_k$. Một ánh xạ thay phiên $f$ cho một ánh xạ tuyến tính $\tilde L$ trên $V^{\otimes k}$ theo tính chất phổ dụng của tích tensor. Nó bằng 0 trên các tensor sinh của $A_k$, nên @thm:quo-universal cho $L$ trên không gian thương. Các tích ngoài sinh ra không gian thương, nên $L$ là duy nhất. @exr:wedge-symmetric-construction viết ra cùng lập luận này cho các ánh xạ đối xứng.
:::

Tích ngoài tuyến tính theo từng vectơ và thay phiên, nên các quy tắc của @prop:wedge-alternating-rules đúng cho nó. Nói riêng, $v \wedge u = -u \wedge v$, $v \wedge v = 0$, và tích ngoài của các vectơ phụ thuộc bằng 0. Với các quy tắc này, mọi tích ngoài của các vectơ cơ sở là $0$ hoặc $\pm e_{s_1} \wedge \dots \wedge e_{s_k}$ với $s_1 < \dots < s_k$. Với một tập $S = \{s_1 < \dots < s_k\}$, ta viết
$$ e_S = e_{s_1} \wedge e_{s_2} \wedge \dots \wedge e_{s_k} , $$
và $e_{\emptyset} = 1 \in \Lambda^0 V$. Chẳng hạn $e_3 \wedge e_1 \wedge e_2 = -e_1 \wedge e_3 \wedge e_2 = e_1 \wedge e_2 \wedge e_3$: xếp các thừa số theo thứ tự tăng dần và đếm số lần đổi chỗ.

::: theorem thm:wedge-basis (Cơ sở của lũy thừa ngoài)
Cho $e_1, \dots, e_n$ là một cơ sở của $V$ và $0 \le k \le n$. $\binom{n}{k}$ phần tử $e_S$, ứng với các tập con $k$ phần tử $S$ của $\{1, \dots, n\}$, lập thành một cơ sở của $\Lambda^k V$. Vậy $\dim \Lambda^k V = \binom{n}{k}$, và $\Lambda^k V = 0$ khi $k > n$. Trong cơ sở này, với các vectơ $v_1, \dots, v_k$ có ma trận tọa độ $A = [v_1 \; \cdots \; v_k]$,
$$ v_1 \wedge \dots \wedge v_k = \sum_{S} \det(A_S) \, e_S . $$ {#eq:wedge-coords}
:::

::: proof
Ánh xạ $(v_1, \dots, v_k) \mapsto v_1 \wedge \dots \wedge v_k$ là thay phiên, nên @eq:wedge-expand áp dụng được cho nó với $f(e_{s_1}, \dots, e_{s_k}) = e_S$. Điều này cho @eq:wedge-coords. Các tích ngoài sinh ra $\Lambda^k V$, và mỗi tích ngoài là một tổ hợp của các $e_S$, nên các $e_S$ sinh ra không gian đó. Với $k > n$, không có tập con $k$ phần tử nào, và $\Lambda^k V = 0$.

Để chứng minh tính độc lập, cố định một tập $T$ có $k$ phần tử. Định thức con $\det(A_T)$ trên các hàng $T$ là $k$-tuyến tính và thay phiên theo $v_1, \dots, v_k$, nên nó cho một dạng tuyến tính $L_T$ trên $\Lambda^k V$. Với $v_j = e_{s_j}$, ma trận $A_T$ là ma trận đơn vị nếu $S = T$, và nó có một hàng không nếu $S \ne T$. Vậy $L_T(e_S)$ bằng 1 khi $S = T$ và bằng 0 trong các trường hợp khác. Nếu $\sum_S c_S e_S = 0$, áp dụng $L_T$ để được $c_T = 0$, với mỗi $T$.
:::

::: lean thm:wedge-basis
:::

Các hệ số trong @eq:wedge-coords có một ý nghĩa trong $\mathbb{R}^n$. Với $k = 2$, hệ số của $e_i \wedge e_j$ là $u_i v_j - u_j v_i$, diện tích có dấu của hình bình hành dựng trên các vectơ $(u_i, u_j)$ và $(v_i, v_j)$ của mặt phẳng. Hình bình hành đó là bóng của hình bình hành dựng trên $u$ và $v$ lên mặt phẳng của các tọa độ $i$ và $j$.

::: example ex:wedge-r3 (Một tích ngoài trong $\mathbb{R}^3$)
Cho $u = (1, 2, 0)$ và $v = (0, 1, 3)$. Ma trận $A = [u \; v]$ có các hàng $(1, 0)$, $(2, 1)$, $(0, 3)$, và ba định thức con $2 \times 2$ của nó cho
$$ u \wedge v = \det \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix} e_1 \wedge e_2 + \det \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix} e_1 \wedge e_3 + \det \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix} e_2 \wedge e_3 = e_1 \wedge e_2 + 3\, e_1 \wedge e_3 + 6\, e_2 \wedge e_3 . $$
@fig:wedge-projections cho thấy ba cái bóng. @sec:wedge-volume chứng tỏ rằng diện tích của chính hình bình hành là $\sqrt{1^2 + 3^2 + 6^2} = \sqrt{46}$.
:::

::: figure fig:wedge-projections {fig=a2-wedge-projections width=1}
Hình bình hành dựng trên $u = (1, 2, 0)$ và $v = (0, 1, 3)$, vẽ bằng nét đứt, và các bóng của nó trên ba mặt phẳng tọa độ. Các bóng có diện tích 1, 3 và 6, là các hệ số của $u \wedge v$ theo $e_1 \wedge e_2$, $e_1 \wedge e_3$ và $e_2 \wedge e_3$.
:::

Các số chiều $\binom{n}{k}$ lập thành một hàng của tam giác Pascal, và tổng của chúng là $2^n$, số tập con của $\{1, \dots, n\}$. @fig:wedge-subsets cho thấy cơ sở khi $n = 3$. Hai đầu $\Lambda^0 V = F$ và $\Lambda^n V$ là các đường thẳng.

::: figure fig:wedge-subsets {fig=a2-wedge-subsets width=1}
(a) Các phần tử cơ sở $e_S$ của $V = F^3$, mỗi phần tử ứng với một tập con $S$ của $\{1, 2, 3\}$, xếp thành hàng theo kích thước của $S$. Một đoạn thẳng nối $e_S$ với $e_T$ khi $T$ có nhiều hơn $S$ một phần tử. Các hàng có $1, 3, 3, 1$ phần tử. (b) Các số chiều $\binom{n}{k}$ với $n = 0, \dots, 6$; hàng $n = 3$ là hàng của (a), và các số ở bên phải là các tổng $2^n$.
:::

::: pitfall pit:wedge-not-every (Không phải mọi $k$-vectơ đều là một tích ngoài)
Một phần tử của $\Lambda^k V$ là một tổng các tích ngoài, và nó không nhất thiết là một tích ngoài. Trong $\Lambda^2 F^4$, phần tử $e_1 \wedge e_2 + e_3 \wedge e_4$ không bằng $u \wedge v$ với bất kỳ $u, v$ nào: @thm:wedge-decomposable cho một phép thử. Với $k = 1$ và với $k = n - 1$, mọi phần tử đều là một tích ngoài (@exr:wedge-n-minus-one).
:::

::: check chk:wedge-powers
1. Viết $(e_1 - e_3) \wedge (2e_1 + e_2 + e_3)$ theo cơ sở $e_1 \wedge e_2$, $e_1 \wedge e_3$, $e_2 \wedge e_3$ của $\Lambda^2 F^3$.
2. Số chiều của $\Lambda^k F^5$ với $k = 0, \dots, 5$ là bao nhiêu?
3. Viết $e_4 \wedge e_2 \wedge e_1 \wedge e_3$ dưới dạng $\pm e_1 \wedge e_2 \wedge e_3 \wedge e_4$.
:::
