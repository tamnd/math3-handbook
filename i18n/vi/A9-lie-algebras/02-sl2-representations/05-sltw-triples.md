---
title: "Các bộ ba sl2"
source: content/A9-lie-algebras/02-sl2-representations/05-sltw-triples.md
source_hash: "d5eaa929"
translator: agent
reviewed_by: ""
---

## Các bản sao của sl_2 trong một đại số Lie

::: definition def:sltw-triple (Bộ ba sl2)
Cho $L$ là một đại số Lie trên $\mathbb{C}$. Một **bộ ba sl2** trong $L$ là một bộ ba $(x, t, y)$ các phần tử của $L$, không cùng bằng $0$, với
$$ [t, x] = 2x, \qquad [t, y] = -2y, \qquad [x, y] = t . $$ {#eq:sltw-triple}
:::

::: lean def:sltw-triple
:::

Đây là các móc @eq:lalg-sl2-table với $x, t, y$ thay cho $e, h, f$. Vậy một bộ ba sl2 cũng chính là một [[lie-algebra-homomorphism|đồng cấu đại số Lie]] khác không $\varphi : \mathfrak{sl}_2 \to L$, với $\varphi(e) = x$, $\varphi(h) = t$ và $\varphi(f) = y$. Hạt nhân của $\varphi$ là một iđêan của $\mathfrak{sl}_2$ khác $\mathfrak{sl}_2$, và $\mathfrak{sl}_2$ đơn (@thm:lalg-sl2-simple), nên $\varphi$ là đơn ánh. Vậy $x$, $t$, $y$ độc lập tuyến tính, và không gian sinh bởi chúng là một đại số con đẳng cấu với $\mathfrak{sl}_2$.

Nếu $V$ là một môđun trên $L$, thì $\mathfrak{sl}_2$ tác động lên $V$ bởi $zv = \varphi(z)v$. Vậy theo @prop:sltw-symmetric, $t$ có các trị riêng nguyên trên mọi môđun hữu hạn chiều của $L$. Nếu $\dim L$ hữu hạn, điều này gồm cả $\operatorname{ad} t$ trên $L$.

## Hai bộ ba trong sl_3

::: example ex:sltw-triples-sl3 (Một bộ ba tại một cặp chỉ số, và bộ ba chính)
Với $i \ne j$ các đơn vị ma trận cho bộ ba $(E_{ij}, E_{ii} - E_{jj}, E_{ji})$ trong $\mathfrak{sl}_n$. Với $i = 1$ và $j = 2$ trong $\mathfrak{sl}_3$ đó là
$$ x = E_{12}, \qquad t = \operatorname{diag}(1, -1, 0), \qquad y = E_{21} . $$ {#eq:sltw-root-triple}

Ma trận $x' = E_{12} + E_{23}$ lũy linh với $x'^2 = E_{13} \ne 0$ và $x'^3 = 0$. Nó thuộc bộ ba
$$ x' = E_{12} + E_{23}, \qquad t' = \operatorname{diag}(2, 0, -2), \qquad y' = 2E_{21} + 2E_{32} . $$ {#eq:sltw-principal-triple}
Thật vậy $[t', E_{12}] = (2 - 0)E_{12}$ và $[t', E_{23}] = (0 + 2)E_{23}$, nên $[t', x'] = 2x'$, và $[t', y'] = -2y'$ tương tự. Ngoài ra $[x', y'] = 2(E_{11} - E_{22}) + 2(E_{22} - E_{33}) = t'$, vì $[E_{12}, E_{32}] = 0$ và $[E_{23}, E_{21}] = 0$.
:::

Hai bộ ba tác động lên môđun tự nhiên $\mathbb{C}^3$ theo hai cách khác nhau. Dưới @eq:sltw-root-triple, $t$ có các trị riêng $1, -1, 0$, và $\mathbb{C}^3 = V(1) \oplus V(0)$, với các hạng tử $\langle \mathbf{e}_1, \mathbf{e}_2 \rangle$ và $\langle \mathbf{e}_3 \rangle$. Dưới @eq:sltw-principal-triple, $t'$ có các trị riêng $2, 0, -2$. Vectơ $\mathbf{e}_1$ nguyên thủy có trọng $2$, nên nó sinh ra một bản sao của $V(2)$, và đó là toàn bộ $\mathbb{C}^3$.

::: proposition prop:sltw-sl3-restrictions (Môđun phụ hợp của $\mathfrak{sl}_3$ dưới hai bộ ba) {lean="none: a computation with explicit matrices of sl3 and two triples; Mathlib has no such example"}
Như một môđun trên $\mathfrak{sl}_2$, môđun phụ hợp của $\mathfrak{sl}_3(\mathbb{C})$ đẳng cấu với

1. $V(2) \oplus V(1) \oplus V(1) \oplus V(0)$ dưới bộ ba @eq:sltw-root-triple;
2. $V(4) \oplus V(2)$ dưới bộ ba @eq:sltw-principal-triple.
:::

::: proof
Với một ma trận đường chéo $t = \operatorname{diag}(t_1, t_2, t_3)$ ta có $[t, E_{ij}] = (t_i - t_j)E_{ij}$, và $[t, d] = 0$ với $d$ đường chéo. Vậy $\operatorname{ad} t$ là đường chéo trên cơ sở gồm sáu đơn vị $E_{ij}$ với $i \ne j$ và hai ma trận đường chéo có vết $0$. Các trị riêng của nó là sáu hiệu $t_i - t_j$, và $0$ hai lần.

Với $t = \operatorname{diag}(1, -1, 0)$ các đơn vị $E_{12}, E_{13}, E_{32}$ có các trọng $2, 1, 1$, và $E_{21}, E_{31}, E_{23}$ có các trọng $-2, -1, -1$. Vậy $n_2 = 1$, $n_1 = 2$ và $n_0 = 2$. Theo @prop:sltw-complete-reducibility, được chứng minh trong Mục 2.7 mà không dùng mục này, môđun là một tổng trực tiếp của các môđun bất khả quy. Theo @eq:sltw-multiplicity, $a_2 = 1$, $a_1 = 2$ và $a_0 = 2 - 1 = 1$.

Với $t' = \operatorname{diag}(2, 0, -2)$ các đơn vị $E_{12}, E_{23}, E_{13}$ có các trọng $2, 2, 4$, và các chuyển vị của chúng có các trọng đối. Vậy $n_4 = 1$, $n_2 = 2$ và $n_0 = 2$, và mọi bội lẻ bằng $0$. Điều này cho $a_4 = 1$, $a_2 = 2 - 1 = 1$ và $a_0 = 2 - 2 = 0$.
:::

Ta có thể thấy các hạng tử trong các ma trận (@fig:sltw-sl3-triples). Trong phần 1, $V(2)$ là không gian sinh bởi chính bộ ba. Hai bản sao của $V(1)$ là $\langle E_{13}, E_{23} \rangle$ và $\langle E_{32}, E_{31} \rangle$, tức cột cuối và hàng cuối. Hạng tử $V(0)$ sinh bởi $\operatorname{diag}(1, 1, -2)$, ma trận này giao hoán với góc trên bên trái. Trong phần 2, $V(4)$ sinh bởi vectơ nguyên thủy $E_{13}$, và $V(2)$ là không gian sinh bởi bộ ba. @exr:sltw-sl3 chứng minh mệnh đề từ các vectơ này, không cần Mục 2.7.

::: figure fig:sltw-sl3-triples {fig=a9-sltw-sl3-triples width=0.95}
Môđun phụ hợp của $\mathfrak{sl}_3$ dưới hai bộ ba, được cắt thành các dây. Mỗi chấm mang một vectơ trọng. Dưới (a) các hàng là $V(2)$, $V(1)$, $V(1)$ và $V(0)$. Dưới (b) chúng là $V(4)$ và $V(2)$. Vectơ $z$ là $\operatorname{diag}(1, 1, -2)$. Số chiều là $8$ trong cả hai trường hợp.
:::

## Mọi phần tử lũy linh nằm trong một bộ ba

Ma trận $e$ trên $V(m)$ có các phần tử khác không $m, m - 1, \dots, 1$ ngay phía trên đường chéo, và $0$ ở mọi chỗ khác. Vậy nó lũy linh, với một khối Jordan. Ta có thể đảo ngược điều này. Cho $x \ne 0$ là một ma trận lũy linh trong $\mathfrak{sl}_n(\mathbb{C})$. Theo dạng Jordan (@thm:jor-existence), $\mathbb{C}^n$ là một tổng trực tiếp của các không gian con mà trên đó $x$ có một khối, với các cỡ $d_1, \dots, d_r$. Một khối cỡ $d$ đồng dạng với $e$ trên $V(d - 1)$, vì cả hai lũy linh với một khối. Vậy ta có thể chọn $t$ và $y$ trên mỗi không gian con là các ma trận mà $h$ và $f$ có trên $V(d_i - 1)$. Vết của chúng bằng $0$, và $(x, t, y)$ là một bộ ba sl2 trong $\mathfrak{sl}_n(\mathbb{C})$. Bộ ba @eq:sltw-principal-triple là trường hợp một khối cỡ $3$.

Định lý Jacobson-Morozov nói rằng điều này đúng trong mọi đại số Lie nửa đơn. Ta phát biểu nó mà không chứng minh.

Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ (@def:nsol-semisimple trong Chương 3; mọi đại số Lie đơn hữu hạn chiều là một đại số như vậy), và cho $x \ne 0$ là một phần tử của $L$ mà $\operatorname{ad} x$ lũy linh. Khi đó có $t, y \in L$ sao cho $(x, t, y)$ là một bộ ba sl2 [@jacobson1962, Chapter III].

::: check chk:sltw-triples
1. Kiểm tra rằng $(E_{13}, E_{11} - E_{33}, E_{31})$ là một bộ ba sl2 trong $\mathfrak{sl}_3$.
2. $(2E_{12}, E_{11} - E_{22}, 2E_{21})$ có phải là một bộ ba sl2 không? Bội nào của $E_{21}$ sửa được nó?
3. Cho $(x, t, y)$ là một bộ ba sl2 trong $L$, và cho $L$ abel. Điều này có thể xảy ra không?
:::
