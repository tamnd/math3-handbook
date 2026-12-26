---
title: Nhóm nhị diện
source: content/A3-groups/01-symmetries/04-grp-dihedral.md
source_hash: "bc36f7aa"
translator: agent
reviewed_by: ""
---

Hình vuông có 8 phép đối xứng, tam giác có 6 và bông tuyết, vốn có các phép đối xứng của một lục giác đều, có 12. Mục này chứng minh quy luật đó cho mọi đa giác đều: một đa giác đều $n$ cạnh có đúng $2n$ phép đối xứng. Chúng được xây dựng từ một phép quay và một phép phản xạ.

## Ba điểm xác định một phép đối xứng

::: lemma lem:grp-three-points (Ba điểm xác định một ánh xạ giữ khoảng cách)
Cho $g$ là một ánh xạ từ mặt phẳng vào chính nó giữ khoảng cách. Nếu $g$ giữ cố định ba điểm $A$, $B$, $C$ không nằm trên một đường thẳng thì $g$ là ánh xạ đồng nhất. Vậy hai ánh xạ như vậy trùng nhau tại $A$, $B$ và $C$ thì bằng nhau.
:::

::: proof
Cho $P$ là một điểm bất kỳ và $P' = g(P)$. Khi đó $|P' - A| = |g(P) - g(A)| = |P - A|$, và điều tương tự đúng với $B$ và $C$. Giả sử $P' \neq P$. Các điểm cách đều $P$ và $P'$ tạo thành một đường thẳng, đường trung trực của đoạn thẳng $PP'$. Vậy $A$, $B$ và $C$ nằm trên đường thẳng đó, điều này sai. Do đó $P' = P$ với mọi $P$. Với khẳng định thứ hai, cho $g$ và $h$ là các song ánh giữ khoảng cách và trùng nhau tại $A$, $B$, $C$. Khi đó $h^{-1}g$ giữ khoảng cách và giữ cố định ba điểm đó, nên $h^{-1}g = e$ và $g = h$.
:::

## Phép quay và phép phản xạ

Cho $n \geq 3$, và cho $P$ là một đa giác đều $n$ cạnh có tâm $O$. Đánh số các đỉnh của nó là $p_1, p_2, \dots, p_n$ ngược chiều kim đồng hồ. Ta đọc các chỉ số theo modulo $n$, nên $p_{n+1} = p_1$ và $p_0 = p_n$.

::: definition def:grp-dihedral (Nhóm nhị diện)
**Nhóm nhị diện** $D_n$ là nhóm các phép đối xứng của một đa giác đều $n$ cạnh, với phép hợp là phép toán. Trong nhóm đó, $r$ là phép quay quanh tâm một góc $360/n$ độ ngược chiều kim đồng hồ, và $s$ là phép phản xạ qua đường thẳng đi qua tâm và đỉnh $p_1$.
:::

::: lean def:grp-dihedral
:::

Phép quay $r$ gửi mỗi đỉnh $p_k$ tới $p_{k+1}$. Phép phản xạ $s$ giữ cố định $p_1$ và gửi $p_k$ tới $p_{2-k}$: nó đổi chỗ $p_2$ với $p_n$, $p_3$ với $p_{n-1}$, và cứ thế. Một số sách viết $D_{2n}$ cho nhóm này, với cấp của nó ở chỉ số. Tên gọi đến từ tiếng Hy Lạp có nghĩa là “hai mặt”: một đa giác đều cắt từ bìa cứng có hai mặt, và các phép phản xạ lật nó lại.

::: theorem thm:grp-dihedral-elements (Các phần tử của $D_n$)
Nhóm $D_n$ có đúng $2n$ phần tử,
$$ e, \ r, \ r^2, \ \dots, \ r^{n-1}, \qquad s, \ rs, \ r^2 s, \ \dots, \ r^{n-1} s . $$
Các $r^k$ là các phép quay một góc $360k/n$ độ, và các $r^k s$ là các phép phản xạ.
:::

::: proof
Cho $g$ là một phép đối xứng của $P$. Như trong @sec:grp-symmetries, $g$ ánh xạ đỉnh thành đỉnh, vì một đỉnh là một điểm của $P$ không nằm bên trong đoạn thẳng nào trong $P$. Khoảng cách từ $p_i$ đến $p_j$ nhỏ nhất khi hai đỉnh kề nhau, tức là khi $j = i \pm 1$. Vậy $g$ ánh xạ hai đỉnh kề nhau thành hai đỉnh kề nhau. Giả sử $g(p_1) = p_{1+k}$. Khi đó $g(p_2)$ kề với $p_{1+k}$, nên nó là $p_{2+k}$ hoặc $p_k$.

Trong trường hợp thứ nhất $g$ trùng với $r^k$ tại $p_1$ và $p_2$. Nó cũng trùng tại $p_3$: đây là đỉnh kề của $p_2$ khác $p_1$, nên $g(p_3)$ là đỉnh kề của $p_{2+k}$ khác $p_{1+k}$, tức là $p_{3+k}$. Các điểm $p_1$, $p_2$, $p_3$ không nằm trên một đường thẳng, nên $g = r^k$ theo @lem:grp-three-points. Trong trường hợp thứ hai $g$ trùng với $r^k s$ tại $p_1$ và $p_2$, vì $r^k s$ gửi $p_1$ tới $p_{1+k}$ và $p_2$ tới $p_{n+k} = p_k$. Cùng lập luận đó cho $g = r^k s$.

Vậy mọi phép đối xứng đều có trong danh sách. $2n$ phần tử của danh sách là phân biệt, vì chúng gửi cặp $(p_1, p_2)$ tới $2n$ cặp khác nhau. Mỗi $r^k s$ đảo ngược thứ tự các đỉnh quanh tâm, nên nó không phải là một phép quay. Các ma trận ở cuối mục này chỉ ra rằng nó là một phép phản xạ.
:::

::: lean thm:grp-dihedral-elements
:::

## Tính toán trong D_n

Một tích trong $D_n$ có thể được tính từ ba quy tắc.

::: proposition prop:grp-dihedral-relations (Các quy tắc của $D_n$)
Trong $D_n$,
$$ r^n = e, \qquad s^2 = e, \qquad srs = r^{-1} . $$
Do đó $s r^k = r^{-k} s$ với mọi số nguyên $k$, và mọi phép phản xạ $r^k s$ là nghịch đảo của chính nó.
:::

::: proof
Phép quay $r^n$ là phép quay một góc $360$ độ, tức là $e$. Một phép phản xạ thực hiện hai lần là $e$. Với quy tắc thứ ba, hãy so sánh $srs$ và $r^{-1}$ tại hai đỉnh kề nhau. Ánh xạ $srs$ gửi $p_1$ tới $s(r(p_1)) = s(p_2) = p_n$, và $p_2$ tới $s(r(p_n)) = s(p_1) = p_1$. Phép quay $r^{-1}$ cũng gửi $p_1$ tới $p_n$ và $p_2$ tới $p_1$. Như trong chứng minh của @thm:grp-dihedral-elements, một phép đối xứng được xác định bởi ảnh của hai đỉnh kề nhau, nên $srs = r^{-1}$.

Từ $srs = r^{-1}$ và $s = s^{-1}$ ta có $sr = r^{-1}s$. Khi đó $sr^k = r^{-1}sr^{k-1} = \dots = r^{-k}s$ với $k \geq 1$, và trường hợp $k < 0$ suy ra bằng cách lấy nghịch đảo. Cuối cùng $(r^k s)(r^k s) = r^k r^{-k} s s = e$.
:::

::: lean prop:grp-dihedral-relations
:::

@fig:grp-dihedral-polygon theo dõi quy tắc thứ ba trên một ngũ giác. Với các quy tắc này, mọi tích đều rút gọn về dạng chuẩn $r^a$ hoặc $r^a s$. Với mọi số nguyên $a$ và $b$,
$$ r^a \cdot r^b = r^{a+b}, \quad r^a \cdot r^b s = r^{a+b} s, \quad r^a s \cdot r^b = r^{a-b} s, \quad r^a s \cdot r^b s = r^{a-b} , $$ {#eq:grp-dihedral-products}
với các số mũ đọc theo modulo $n$. Chẳng hạn, trong $D_4$, $(rs)(r^3 s) = r^{1-3} = r^{-2} = r^2$.

::: figure fig:grp-dihedral-polygon {fig=a3-grp-dihedral-polygon width=0.95}
Quy tắc $srs = r^{-1}$ trên một ngũ giác đều. Từ trái sang: vị trí ban đầu, sau $s$ (phép phản xạ qua trục thẳng đứng nét đứt), sau $r$ (phép quay một góc $72$ độ ngược chiều kim đồng hồ), và sau $s$ một lần nữa. Ngũ giác cuối cùng là ngũ giác đầu tiên quay một bước theo chiều kim đồng hồ.
:::

::: example ex:grp-dihedral-table-rule (Đọc bảng của tam giác)
Với $n = 3$, @eq:grp-dihedral-products cho bảng của @fig:grp-triangle-table. Hàng $s$ và cột $r$ chứa $s \cdot r = r^0 s \cdot r^1 = r^{-1} s = r^2 s$. Hàng $r^2 s$ và cột $rs$ chứa $r^{2-1} = r$. Bốn công thức là bốn khối của hình: phép quay nhân phép quay là một phép quay, và phép phản xạ nhân phép phản xạ là một phép quay.
:::

## D_n như một nhóm ma trận

Đặt tâm của đa giác tại gốc tọa độ và đỉnh $p_1$ tại $(1, 0)$. Khi đó các đỉnh là $p_k = (\cos\theta_k, \sin\theta_k)$ với $\theta_k = 2\pi(k - 1)/n$. Cho $\theta = 2\pi/n$. Phép quay $r$ và phép phản xạ $s$ qua trục nằm ngang là các ma trận trực giao
$$ r = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \qquad s = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} . $$
Các tích của chúng là
$$ r^k = \begin{bmatrix} \cos k\theta & -\sin k\theta \\ \sin k\theta & \cos k\theta \end{bmatrix}, \qquad r^k s = \begin{bmatrix} \cos k\theta & \sin k\theta \\ \sin k\theta & -\cos k\theta \end{bmatrix} . $$
Theo @prop:orth-two-by-two, ma trận $r^k s$ là phép phản xạ qua đường thẳng đi qua gốc tọa độ với góc $k\theta/2 = \pi k/n$. Vậy các trục của $n$ phép phản xạ cách nhau $180/n$ độ. Với $n$ lẻ, mỗi trục đi qua một đỉnh và trung điểm của cạnh đối diện. Với $n$ chẵn, một nửa số trục đi qua hai đỉnh đối diện và một nửa đi qua trung điểm của hai cạnh đối diện, như với hình vuông trong @fig:grp-opening.

Do đó $D_n$ là một tập gồm $2n$ ma trận trong $\mathrm{O}(2)$, đóng với phép nhân và phép lấy nghịch đảo. Các phép quay $r^k$ có định thức $1$ và các phép phản xạ $r^k s$ có định thức $-1$. Vì định thức của một tích là tích các định thức, tích của hai phép phản xạ là một phép quay, như bảng của tam giác đã cho thấy.

Các quy tắc này cũng có nghĩa với $n = 2$. Một “đa giác” có hai đỉnh là một đoạn thẳng, và nhóm sinh bởi phép quay nửa vòng $r$ và phép phản xạ $s$ là nhóm bốn Klein của hình chữ nhật. Một số sách cũng cho phép $n = 1$, và khi đó $D_1$ có hai phần tử, $e$ và $s$.

::: check chk:grp-dihedral
1. Hãy viết $r^3 s r^2$ trong $D_5$ ở dạng chuẩn $r^a s$.
2. Nghịch đảo của $r^2$ trong $D_6$ là gì? Còn của $r^2 s$?
3. Những phần tử nào của $D_4$ giao hoán với mọi phần tử của $D_4$?
:::
