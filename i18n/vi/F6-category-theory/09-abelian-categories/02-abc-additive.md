---
title: Phạm trù cộng tính
source: content/F6-category-theory/09-abelian-categories/02-abc-additive.md
source_hash: "dd52de03"
translator: agent
reviewed_by: ""
---

Mục này thêm cấu trúc của một nhóm abel vào mỗi tập cấu xạ. Một phạm trù có cấu trúc này là tiền cộng tính. Trong một phạm trù tiền cộng tính, một tích hữu hạn cũng là một đối tích, và vật này là một song tích. Một phạm trù tiền cộng tính có vật không và có song tích là cộng tính, và trong đó một cấu xạ giữa các song tích là một ma trận các cấu xạ.

## Phạm trù tiền cộng tính

Hai đồng cấu nhóm abel $f, g \colon A \to B$ có tổng $(f + g)(x) = f(x) + g(x)$, và tổng này lại là một đồng cấu. Với tổng này, $\operatorname{Hom}(A, B)$ là một nhóm abel, và ánh xạ không là phần tử không của nó. Phép hợp thành phân phối với tổng: $h \circ (f + g) = h \circ f + h \circ g$ và $(f + g) \circ k = f \circ k + g \circ k$.

::: definition def:abc-preadditive (Phạm trù tiền cộng tính)
Một **phạm trù tiền cộng tính** là một phạm trù $\mathcal{C}$ cùng với cấu trúc của một nhóm abel trên mỗi tập $\operatorname{Hom}(X, Y)$, sao cho phép hợp thành là song tuyến tính: với mọi cấu xạ $k \colon W \to X$, $f, g \colon X \to Y$ và $h \colon Y \to Z$,
$$ h \circ (f + g) = h \circ f + h \circ g , \qquad (f + g) \circ k = f \circ k + g \circ k . $$
:::

::: lean def:abc-preadditive
:::

Tính song tuyến tính cho $h \circ 0 = 0$ và $0 \circ k = 0$, và $h \circ (-f) = -(h \circ f)$. Sau đây là ba ví dụ.

1. Các phạm trù $\mathsf{Ab}$, $\mathsf{Mod}_R$ và $\mathsf{Vect}_K$ là tiền cộng tính, với tổng theo từng điểm của các đồng cấu. Với một vành giao hoán $R$, mỗi $\operatorname{Hom}(M, N)$ thậm chí là một $R$-môđun (@prop:modh-hom-module).
2. Phạm trù $\mathrm{Mat}_K$ là tiền cộng tính: các ma trận cỡ $n \times m$ lập thành một nhóm abel với phép cộng ma trận, và phép nhân ma trận là song tuyến tính.
3. Một vành $R$ là một phạm trù tiền cộng tính với một vật $\ast$. Các cấu xạ $\ast \to \ast$ là các phần tử của $R$, hợp thành $a \circ b$ là tích $ab$, và tổng là tổng trong $R$. Các tiên đề của một phạm trù tiền cộng tính với một vật chính là các tiên đề của một vành.

Một phạm trù tiền cộng tính không nhất thiết có vật không, như vành $\mathbb{Z}$ với một vật cho thấy. Khi nó có vật không, các cấu xạ không của nó là các phần tử không của các nhóm $\operatorname{Hom}(X, Y)$. Một vật $Z$ là vật đầu đúng khi nó là vật cuối, và khi đó nó là một vật không. Thật vậy, $Z$ là vật đầu đúng khi mỗi nhóm $\operatorname{Hom}(Z, Y)$ có một phần tử. Điều này đúng khi và chỉ khi $1_Z = 0$, vì $f = f \circ 1_Z$ và $f \circ 0 = 0$. Cùng phép thử $1_Z = 0$ đúng khi và chỉ khi $Z$ là vật cuối.

## Song tích

Trong $\mathsf{Ab}$, tổng trực tiếp $A \oplus B$ có các phép chiếu $p_1(a, b) = a$ và $p_2(a, b) = b$, và các phép nhúng $i_1(a) = (a, 0)$ và $i_2(b) = (0, b)$. Với các phép chiếu, nó là một tích, và với các phép nhúng, nó là một đối tích (@def:lim-product). Năm đẳng thức liên hệ bốn ánh xạ này. Trong một phạm trù tiền cộng tính $\mathcal{C}$, một **song tích** của các vật $A$ và $B$ là một vật $A \oplus B$ cùng với các cấu xạ $i_1 \colon A \to A \oplus B$, $i_2 \colon B \to A \oplus B$, $p_1 \colon A \oplus B \to A$ và $p_2 \colon A \oplus B \to B$ sao cho
$$ p_1 i_1 = 1_A , \quad p_2 i_2 = 1_B , \quad p_2 i_1 = 0 , \quad p_1 i_2 = 0 , \quad i_1 p_1 + i_2 p_2 = 1_{A \oplus B} . $$
Một song tích của $n$ vật $A_1, \dots, A_n$ là một vật cùng với các cấu xạ $i_j \colon A_j \to A_1 \oplus \dots \oplus A_n$ và các cấu xạ $p_j$ theo chiều ngược lại, với $p_k i_j = 1$ khi $k = j$, $p_k i_j = 0$ khi $k \ne j$, và $\sum_j i_j p_j = 1$. Với $n = 0$, đẳng thức cuối nói rằng $1 = 0$, nên một song tích của không vật nào là một vật không. @fig:abc-biproduct cho thấy bốn ánh xạ của một song tích của hai vật.

::: figure fig:abc-biproduct {fig=f6-abc-biproduct width=0.95}
Một song tích của hai vật cùng bốn ánh xạ của nó, và cũng bốn ánh xạ đó cho $\mathbb{Z} \oplus \mathbb{Z}$ trong $\mathsf{Ab}$. Bên trái: các vật $A$, $A \oplus B$ và $B$, các phép nhúng $i_1$, $i_2$ và các phép chiếu $p_1$, $p_2$. Các đẳng thức $p_1 \circ i_1 = 1$, $p_2 \circ i_2 = 1$, $p_2 \circ i_1 = 0$, $p_1 \circ i_2 = 0$ và $i_1 \circ p_1 + i_2 \circ p_2 = 1$ làm cho $A \oplus B$ là một tích và một đối tích. Bên phải: bốn ánh xạ cho $\mathbb{Z} \oplus \mathbb{Z} = \mathbb{Z}^2$ dưới dạng các ma trận nguyên. Chương trình kiểm tra năm đẳng thức dưới dạng các tích ma trận nguyên. Nó cũng kiểm tra rằng các phép chiếu và các phép nhúng cho tích và đối tích trên mọi ánh xạ từ $\mathbb{Z}$ và tới $\mathbb{Z}$ với các phần tử từ $-3$ đến $3$.
:::

::: theorem thm:abc-biproduct (Song tích là tích và đối tích)
Cho $\mathcal{C}$ là một phạm trù tiền cộng tính, và cho $A$ và $B$ là các vật.

1. Nếu $(A \oplus B, i_1, i_2, p_1, p_2)$ là một song tích, thì $(A \oplus B, p_1, p_2)$ là một tích và $(A \oplus B, i_1, i_2)$ là một đối tích của $A$ và $B$.
2. Nếu $(P, p_1, p_2)$ là một tích của $A$ và $B$, cho $i_1 \colon A \to P$ và $i_2 \colon B \to P$ là các cấu xạ với $p_1 i_1 = 1$, $p_2 i_1 = 0$, $p_1 i_2 = 0$ và $p_2 i_2 = 1$. Khi đó $(P, i_1, i_2, p_1, p_2)$ là một song tích. Phát biểu đối ngẫu đúng cho một đối tích.
:::

::: proof
Với phần 1, cho $f_1 \colon X \to A$ và $f_2 \colon X \to B$, và đặt $u = i_1 f_1 + i_2 f_2$. Khi đó $p_1 u = p_1 i_1 f_1 + p_1 i_2 f_2 = f_1 + 0 = f_1$, và tương tự $p_2 u = f_2$. Nếu $v \colon X \to A \oplus B$ cũng thỏa mãn $p_1 v = f_1$ và $p_2 v = f_2$, thì
$$ v = (i_1 p_1 + i_2 p_2) v = i_1 f_1 + i_2 f_2 = u . $$
Vậy $A \oplus B$ là một tích. Các tiên đề của một phạm trù tiền cộng tính và của một song tích không thay đổi khi ta đảo chiều mọi cấu xạ và đổi chỗ $i_k$ với $p_k$. Vậy lập luận đối ngẫu, với $u = g_1 p_1 + g_2 p_2$ cho $g_1 \colon A \to Y$ và $g_2 \colon B \to Y$, chỉ ra rằng $A \oplus B$ là một đối tích.

Với phần 2, bốn đẳng thức $p_k i_j$ đúng theo cách chọn $i_1$ và $i_2$. Đặt $e = i_1 p_1 + i_2 p_2$. Khi đó $p_1 e = p_1 i_1 p_1 + p_1 i_2 p_2 = p_1$, và tương tự $p_2 e = p_2$. Cấu xạ đồng nhất $1_P$ cũng thỏa mãn $p_1 1_P = p_1$ và $p_2 1_P = p_2$. Theo tính duy nhất trong tính chất phổ dụng của tích, $e = 1_P$. Lập luận đối ngẫu chứng minh phát biểu cho một đối tích.
:::

::: lean thm:abc-biproduct
:::

Vậy trong một phạm trù tiền cộng tính, một tích hữu hạn và một đối tích hữu hạn của cùng các vật là cùng một vật. Trong $\mathsf{Ab}$, tích $A \times B$ và tổng trực tiếp $A \oplus B$ trùng nhau, như A3 chỉ ra. Trong $\mathsf{Grp}$, tích $G \times H$ và tích tự do $G \ast H$ khác nhau, và @exr:abc-grp-not-additive chỉ ra rằng $\mathsf{Grp}$ không có cấu trúc tiền cộng tính nào. @exr:abc-prove-biproduct viết ra nửa đối tích của phần 1 mà không dùng tính đối ngẫu.

## Phạm trù cộng tính và hàm tử cộng tính

::: definition def:abc-additive (Phạm trù cộng tính và hàm tử cộng tính)
Một **phạm trù cộng tính** là một phạm trù tiền cộng tính có một vật không và có một song tích của hai vật bất kỳ. Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ giữa các phạm trù tiền cộng tính là một **hàm tử cộng tính** nếu $F(f + g) = F(f) + F(g)$ với mọi cấu xạ $f, g \colon X \to Y$ của $\mathcal{C}$.
:::

::: lean def:abc-additive
:::

Một phạm trù cộng tính có một song tích của mỗi họ hữu hạn các vật, bằng quy nạp theo số vật. Một hàm tử cộng tính bảo toàn năm đẳng thức của một song tích, vì chúng chỉ dùng các hợp thành, các tổng, các cấu xạ không và các cấu xạ đồng nhất. Vậy nó gửi mỗi song tích tới một song tích. Nó cũng gửi các cấu xạ không tới các cấu xạ không, vì $F(0) = F(0 + 0) = F(0) + F(0)$. Sau đây là ba ví dụ về phạm trù cộng tính.

1. Các phạm trù $\mathsf{Ab}$, $\mathsf{Mod}_R$ và $\mathsf{Vect}_K$, với tổng trực tiếp làm song tích (@def:modh-direct-sum).
2. Phạm trù $\mathrm{Mat}_K$. Song tích của $m$ và $n$ là $m + n$, với $i_1$ là ma trận cỡ $(m + n) \times m$ là $\left(\begin{smallmatrix} I_m \\ 0 \end{smallmatrix}\right)$ và $p_1$ là ma trận cỡ $m \times (m + n)$ là $\left(\begin{smallmatrix} I_m & 0 \end{smallmatrix}\right)$.
3. Phạm trù con đầy của $\mathsf{Ab}$ gồm [[free-abelian-group|các nhóm abel tự do]] hạng hữu hạn, và phạm trù con đầy gồm các nhóm abel hữu hạn. Mỗi phạm trù con này chứa $0$ và đóng với tổng trực tiếp.

Sau đây là ba ví dụ về hàm tử cộng tính.

1. Với một vật $X$ của một phạm trù tiền cộng tính $\mathcal{C}$, hàm tử Hom $\operatorname{Hom}(X, -)$ là một hàm tử cộng tính $\mathcal{C} \to \mathsf{Ab}$, vì $(f + g) \circ h = f \circ h + g \circ h$. Hàm tử $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Ab}$ cũng vậy.
2. Với một nhóm abel $B$, hàm tử $- \otimes B \colon \mathsf{Ab} \to \mathsf{Ab}$ là cộng tính, vì $(f + g) \otimes 1 = f \otimes 1 + g \otimes 1$. Hàm tử $A \mapsto A / 2A$ là cộng tính, và nó đẳng cấu với $- \otimes \mathbb{Z}/2$.
3. Hàm tử quên $\mathsf{Mod}_R \to \mathsf{Ab}$ là cộng tính, vì nó không thay đổi tổng của các đồng cấu.

Hàm tử $A \mapsto A \oplus A$ trên $\mathsf{Ab}$ là cộng tính, còn hàm tử $\mathsf{Ab} \to \mathsf{Set}$ quên cấu trúc nhóm thậm chí không phải là một hàm tử giữa các phạm trù tiền cộng tính. Một hàm tử giữa các phạm trù cộng tính bảo toàn song tích thì cộng tính, vì $f + g$ là hợp thành $X \to X \oplus X \to Y \oplus Y \to Y$ của ánh xạ đường chéo, ma trận $\left(\begin{smallmatrix} f & 0 \\ 0 & g \end{smallmatrix}\right)$ và ánh xạ đối đường chéo.

## Ma trận các cấu xạ

Một đồng cấu $f \colon \mathbb{Z}^2 \to \mathbb{Z}^3$ được cho bởi một ma trận nguyên cỡ $3 \times 2$, và mỗi phần tử của ma trận là một đồng cấu $\mathbb{Z} \to \mathbb{Z}$. @fig:abc-matrices lấy ra các phần tử bằng các phép nhúng và các phép chiếu của các song tích.

::: figure fig:abc-matrices {fig=f6-abc-matrices width=0.95}
Một cấu xạ $f \colon \mathbb{Z}^2 \to \mathbb{Z}^3$ trong $\mathsf{Ab}$ là một ma trận cỡ $3 \times 2$ các cấu xạ $\mathbb{Z} \to \mathbb{Z}$, và phép hợp thành là tích ma trận. Bên trái: phần tử $f_{ij} = p_i \circ f \circ i_j \colon \mathbb{Z} \to \mathbb{Z}$ là hợp thành của phép nhúng $i_j$, ánh xạ $f$ và phép chiếu $p_i$. Bên phải: với $f$ có các hàng $(1, 2)$, $(0, 3)$, $(4, -1)$ và $g \colon \mathbb{Z}^3 \to \mathbb{Z}$ có hàng $(1, -1, 2)$, hợp thành $g \circ f$ là hàng $(9, -3)$. Chương trình kiểm tra mỗi $f_{ij}$ so với $p_i \circ f \circ i_j$, và kiểm tra $g(f(x)) = 9 x_1 - 3 x_2$ với mọi $x$ trong $\mathbb{Z}^2$ có các tọa độ từ $-3$ đến $3$.
:::

::: proposition prop:abc-matrices (Cấu xạ giữa các song tích là ma trận)
Cho $\mathcal{C}$ là một phạm trù cộng tính, và cho $A = A_1 \oplus \dots \oplus A_n$ và $B = B_1 \oplus \dots \oplus B_m$ là các song tích. Với $f \colon A \to B$, đặt $f_{ij} = p_i f i_j \colon A_j \to B_i$. Khi đó
$$ f = \sum_{i = 1}^{m} \sum_{j = 1}^{n} i_i f_{ij} p_j , $$
nên $f \mapsto (f_{ij})$ là một song ánh từ $\operatorname{Hom}(A, B)$ tới các ma trận cỡ $m \times n$ có các phần tử $f_{ij} \in \operatorname{Hom}(A_j, B_i)$. Nó gửi $f + g$ tới $(f_{ij} + g_{ij})$. Với $g \colon B \to C = C_1 \oplus \dots \oplus C_l$, hợp thành có các phần tử $(g f)_{kj} = \sum_i g_{ki} f_{ij}$.
:::

::: proof
Chèn $1_B = \sum_i i_i p_i$ và $1_A = \sum_j i_j p_j$ vào hai bên của $f$. Tính song tuyến tính cho $f = \sum_{i, j} i_i (p_i f i_j) p_j$, chính là công thức đã nêu. Vậy các phần tử xác định $f$. Ngược lại, với mọi ma trận $(h_{ij})$, cấu xạ $h = \sum_{i, j} i_i h_{ij} p_j$ có $p_k h i_l = h_{kl}$, vì $p_k i_i = 0$ khi $i \ne k$ và $p_j i_l = 0$ khi $j \ne l$. Vậy ánh xạ này là một song ánh. Tổng được lấy theo từng phần tử nhờ tính song tuyến tính. Với hợp thành,
$$ (g f)_{kj} = p_k g f i_j = p_k g \Big( \sum_i i_i p_i \Big) f i_j = \sum_i g_{ki} f_{ij} . $$
:::

::: lean prop:abc-matrices
:::

Trong $\mathsf{Ab}$ với $A_j = B_i = \mathbb{Z}$, mỗi $f_{ij}$ là phép nhân với một số nguyên, và @prop:abc-matrices cho ma trận nguyên của $f$ (@prop:modh-free-matrices). Chính các ánh xạ của song tích cũng là ma trận: $i_1 = \left(\begin{smallmatrix} 1 \\ 0 \end{smallmatrix}\right)$ và $p_1 = \left(\begin{smallmatrix} 1 & 0 \end{smallmatrix}\right)$. Với một vành $R$ và một môđun $M$, các tự đồng cấu của $M^n$ là các ma trận cỡ $n \times n$ trên vành $\operatorname{End}(M)$. Với $M = R$, vành này là $R^{\mathrm{op}}$ khi các ánh xạ tác động từ bên trái, và ta gặp lại các ma trận của A4.

::: check chk:abc-additive
1. Trong $\mathsf{Ab}$, viết bốn ánh xạ của song tích $\mathbb{Z}/2 \oplus \mathbb{Z}/3$, và kiểm tra năm đẳng thức.
2. Cho $f \colon A \oplus B \to A \oplus B$ có ma trận $\left(\begin{smallmatrix} 1 & h \\ 0 & 1 \end{smallmatrix}\right)$ với $h \colon B \to A$. Tìm nghịch đảo của $f$.
3. Vành $\mathbb{Z}$, xem như một phạm trù với một vật, có phải là một phạm trù cộng tính không?
:::
