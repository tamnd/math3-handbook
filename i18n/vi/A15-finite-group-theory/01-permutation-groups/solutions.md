---
title: "Lời giải"
source: content/A15-finite-group-theory/01-permutation-groups/solutions.md
source_hash: "831534fb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prim-opening
1. Ta có $s(3) = 6$ và $r(6) = 5$, nên $rs$ gửi vị trí 3 tới vị trí 5. Ta có $r(3) = 8$ và $s(8) = 7$, nên $sr$ gửi nó tới vị trí 7.
2. Cách tráo $r$ là tích của sáu chuyển vị, và $s$ là một chu trình có độ dài lẻ. Cả hai đều chẵn, nên $G \le A_{12}$. Nhiều nhất một nửa trong $12!$ thứ tự có thể đạt được.
3. Theo bảng, có $95040/132 = 720$ phần tử giữ cố định 0 và 1. Có một phần tử đổi chỗ 0 và 1, vì $G$ là 2-bắc cầu. Các phần tử đổi chỗ chúng tạo thành một lớp kề của nhóm con thứ nhất, nên cũng có 720 phần tử như thế.
:::

::: answer chk:prim-actions
1. Mỗi nhóm con cho một tác động, vì các nhóm con liên hợp của một nhóm abel thì bằng nhau. Các nhóm con có các cấp 1, 2, 3, 4, 6 và 12, nên có sáu tác động. Một nhóm con $H$ của một nhóm abel giữ cố định mọi lớp kề của $H$. Vậy chỉ có tác động trên 12 điểm là trung thành.
2. Nhóm con ổn định của một đỉnh có cấp 2 và không giữ cố định đỉnh nào khác. Vậy tâm hóa tử là tầm thường.
3. Đặt $b = f(0)$. Khi đó $f(x) = 2x + b$. Ánh xạ $x \mapsto 2x$ là một tự đẳng cấu của $\mathbb{Z}/5$, và $f$ là tự đẳng cấu này, tiếp theo là một phép tịnh tiến. Đẳng thức đã cho nói rằng $f$ liên hợp phép tịnh tiến theo 1 thành phép tịnh tiến theo 2.
:::

::: answer chk:prim-blocks
1. Gọi $\rho$ là phép quay đi một đỉnh và $\sigma$ là phép phản xạ giữ cố định 0 và 2. Các nhóm con chứa $\langle \sigma \rangle$ là $\langle \sigma \rangle$, $\langle \rho^2, \sigma \rangle$ và $D_4$. Các khối là $\{0\}$, $\{0, 2\}$ và cả tập.
2. Nếu $B$ và $B'$ chứa $x$, chúng tương ứng với các nhóm con $H$ và $H'$ chứa $G_x$. Quỹ đạo của $x$ dưới $H \cap H'$ là một khối. Nó nằm trong $B \cap B'$, và một điểm $gx \in B \cap B'$ có $g \in H \cap H'$. Vậy nó là $B \cap B'$. Cỡ $|H \cap H' : G_x|$ của nó chia hết 3 và 4, nên giao là $\{x\}$.
3. Nhóm $N$ bắc cầu trên 10 điểm, nên cấp của nó là một bội của 10. Theo định lý, chỉ còn các cấp 10, 20, 30 và 40.
:::

::: answer chk:prim-algorithm
1. Khối nhỏ nhất chứa 0 và 8 là $\{0, 4, 8\}$, nên cuối cùng có bốn lớp. Từ mười hai lớp ta đến bốn lớp sau 8 lần gộp, và 8 cặp đi vào hàng đợi.
2. Ở đây $|B| = 2$ và $k = 3$. Nhóm bên trong một khối là $S_2$, và nhóm trên ba cặp là $S_3$. Vậy cấp của $D_6$ chia hết $2^3 \cdot 6 = 48$, và quả thật 12 chia hết 48.
3. Có năm khối, mỗi khối 3 điểm. Nhóm lớn nhất là $S_3 \wr S_5$ với $6^5 \cdot 120 = 933120$ phần tử.
:::

::: answer chk:prim-orbitals
1. Nhóm con ổn định của 0 được sinh bởi $t \mapsto -t$. Các quỹ đạo con là $\{0\}, \{1, 5\}, \{2, 4\}$ và $\{3\}$, nên hạng là 4. Đồ thị ứng với $\{1, 5\}$ là hình lục giác và liên thông. Đồ thị ứng với $\{2, 4\}$ gồm hai tam giác, và đồ thị ứng với $\{3\}$ gồm ba cạnh.
2. Chẳng hạn $1 \to 3 \to 0$, với các bước $+2$ và $+4$. Nhóm nguyên thủy vì 7 là số nguyên tố.
3. Bậc là $1 + 2 + 2 + 2 = 7$. Nhóm $D_7$ trên các đỉnh của một đa giác đều bảy đỉnh có các quỹ đạo con này, $\{0\}$ và $\{t, -t\}$ với $t = 1, 2, 3$.
:::

::: answer chk:prim-minimal-normal
1. Các phép quay tạo thành một nhóm cyclic $\langle \rho \rangle$ cấp 6. Các nhóm con $\langle \rho^2 \rangle$ và $\langle \rho^3 \rangle$ chuẩn tắc và có cấp nguyên tố. Một nhóm con chuẩn tắc chứa một phép phản xạ $\sigma$ cũng chứa $\rho\sigma\rho^{-1}\sigma^{-1} = \rho^2$, nên nó không tối tiểu. Do đó có hai nhóm con chuẩn tắc tối tiểu, và đế là $\langle \rho \rangle$. Theo @thm:prim-two-minimal, một nhóm nguyên thủy có một nhóm con chuẩn tắc tối tiểu abel thì chỉ có một nhóm con chuẩn tắc tối tiểu. Vậy $D_6$ không có tác động nguyên thủy trung thành nào.
2. Các nhóm con chuẩn tắc là các tích của một số nhân tử trong ba nhân tử, nên có $2^3 = 8$ nhóm con.
3. Với $S_5$ trên năm điểm và trên mười cặp, $N = A_5$ và $C = 1$, đó là trường hợp 1. Với $S_3$, nhóm con $N = A_3$ là tâm hóa tử của chính nó, đó là trường hợp 2.
:::

::: answer chk:prim-multiple
1. Nhóm có $8 \cdot 7 \cdot 6 = 336$ phần tử. Sáu ánh xạ $x \mapsto x + b$ với $b \ne 0$ chỉ giữ cố định $\infty$, nên có 48 phần tử giữ cố định đúng một điểm. Các ánh xạ $x \mapsto ax$ với $a \ne 0, 1$ giữ cố định đúng 0 và $\infty$. Có 5 ánh xạ như thế, và có 28 cặp điểm, nên có 140 phần tử giữ cố định hai điểm. Phần tử đơn vị giữ cố định mọi điểm. $336 - 1 - 48 - 140 = 147$ phần tử còn lại không giữ cố định điểm nào.
2. Đó là $x \mapsto 1/x$. Một ánh xạ đổi chỗ 0 và $\infty$ có dạng $x \mapsto b/x$, và $1 \mapsto 1$ cho $b = 1$.
3. Không. Nhóm nguyên thủy, nên một nhóm con chuẩn tắc cấp 9 sẽ bắc cầu và do đó chính quy. Theo @thm:prim-regular-normal, bậc khi đó phải là 4.
:::

::: answer chk:prim-jordan
1. Bình phương của hoán vị là một 5-chu trình, vì các 2-chu trình biến mất. Vì $5 \le 10 - 3$, ta áp dụng được @thm:prim-jordan-prime.
2. Với hai điểm $y_1, y_2$, nhóm cảm sinh trên $Y$ là $S_2$. Nó abel, và không có hoán tử nào tác động như một 3-chu trình.
3. Bậc là một số nguyên tố, nên nhóm nguyên thủy. Theo @thm:prim-jordan-three, đó là $S_7$.
:::

::: answer chk:prim-computing
1. Ta có $10 < 13 \le 17$. Vậy nhóm chứa $A_{20}$ trong cả hai trường hợp. Kiểu $13 \cdot 4 \cdot 2 \cdot 1$ là chẵn, nên phần tử này không phân biệt được $A_{20}$ và $S_{20}$. Kiểu $13 \cdot 6 \cdot 1$ là lẻ, nên khi đó nhóm là $S_{20}$.
2. Chỉ có một số nguyên tố $p$ với $4.5 < p \le 6$, đó là 5, nên $\beta(9) = 0.2$. Vì $\log(100)/0.2 = 23.03$, số lần thử là 24.
3. Chỉ có khẳng định rằng không phần tử nào đã thử có một chu trình độ dài nguyên tố $p$ với $15 < p \le 27$. Nếu $G \ge A_{30}$, thì kết quả này chỉ có xác suất nhiều nhất $\varepsilon$. Nó không chứng minh rằng $G$ nhỏ.
:::

## Bài tập

::: solution exr:prim-cyclic-twelve
Tác động là chính quy, nên theo @thm:prim-blocks, các khối chứa 0 là các nhóm con của $\mathbb{Z}/12$. Cỡ của chúng là 1, 2, 3, 4, 6 và 12. Các hệ khối là sáu cách phân hoạch thành các lớp kề, và bốn hệ trong số đó không tầm thường. Khối nhỏ nhất chứa 0, 3 và 9 là nhóm con mà chúng sinh ra, $\{0, 3, 6, 9\}$. Các số 0, 4 và 6 sinh ra nhóm con gồm sáu số chẵn.
:::

::: solution exr:prim-abelian-regular
Theo @lem:prim-transitive, mọi nhóm con ổn định của các điểm liên hợp với nhau, và trong một nhóm abel các nhóm con liên hợp thì bằng nhau. Vậy một phần tử giữ cố định một điểm thì giữ cố định mọi điểm và bằng 1. Do đó $G_x = 1$ với mọi $x$, và $G$ chính quy. Nhóm $\langle (1\ 2), (3\ 4) \rangle$ abel, có cấp 4 và không chính quy, vì $(1\ 2)$ giữ cố định 3. Nhóm này không bắc cầu.
:::

::: solution exr:prim-rank-pairs
Nhóm con ổn định của $\{1, 2\}$ hoán vị tùy ý $1, 2$ và hoán vị tùy ý $3, \dots, n$. Các quỹ đạo của nó là $\{\{1, 2\}\}$, $2(n - 2)$ cặp có đúng một phần tử thuộc $\{1, 2\}$, và $\binom{n - 2}{2}$ cặp rời với $\{1, 2\}$. Với $n \ge 4$, không quỹ đạo nào trong số đó rỗng, nên hạng là 3.

Ta dùng @thm:prim-higman. Trong đồ thị của các cặp có phần tử chung, $\{a, b\}$ và $\{c, d\}$ được nối bằng đường đi qua $\{b, c\}$, nên đồ thị liên thông. Trong đồ thị của các cặp rời nhau, cho $n \ge 5$. Hai cặp $\{a, b\}$ và $\{a, c\}$ có một phần tử chung đều rời với $\{d, e\}$, trong đó $d$ và $e$ là hai điểm khác. Vậy các đỉnh kề nhau trong đồ thị thứ nhất được nối bằng một đường đi trong đồ thị này, và nó cũng liên thông. Với $n = 4$, nó gồm ba cạnh tách rời. Vậy tác động nguyên thủy đúng khi $n \ge 5$.
:::

::: solution exr:prim-pairings
Một 3-chu trình hoán vị vòng quanh các cách chia cặp $12|34$, $13|24$, $14|23$, còn chuyển vị $(1\ 2)$ giữ cố định cách thứ nhất và đổi chỗ hai cách kia. Vậy ảnh là $S_3$. Hạt nhân có cấp $24/6 = 4$. Nó chứa $(1\ 2)(3\ 4)$ và hai liên hợp của phần tử này, nên nó là $V_4$. Nhóm con ổn định của $12|34$ có cấp 8. Đó là nhóm $D_4$ của hình vuông có hai đường chéo $12$ và $34$. Tác động nguyên thủy vì 3 là số nguyên tố. Vậy theo @cor:prim-maximal, nhóm con $D_4$ tối đại trong $S_4$.
:::

::: solution exr:prim-regular-centralizer
Vì $R$ bắc cầu và có các nhóm con ổn định tầm thường, @thm:prim-centralizer nói rằng $C$ nửa chính quy và đẳng cấu với $R$. Vậy $|C| = |X|$, và một nhóm nửa chính quy có cấp này là chính quy. Tâm hóa tử của $C$ chứa $R$. Cùng lập luận ấy cho nhóm chính quy $C$ cho thấy tâm hóa tử này có cấp $|X| = |R|$, nên nó là $R$. Nếu $C = R$, thì các phần tử của $R$ giao hoán với nhau. Nếu $R$ abel, thì $R \le C$, và hai nhóm có cùng cấp.
:::

::: solution exr:prim-two-cosets
Tập $G_x g G_x$ gồm các phần tử $a$ với $ax \in G_x(gx)$. Quả thật, $ax = hgx$ với $h \in G_x$ có nghĩa là $a \in hgG_x$. Vậy $G = G_x \cup G_xgG_x$ khi và chỉ khi mọi điểm $ax \ne x$ nằm trong quỹ đạo của $gx$ dưới $G_x$. Vì $G$ bắc cầu, các điểm $ax$ là tất cả các điểm của $X$. Vậy điều kiện nói rằng $G_x$ bắc cầu trên $X \setminus \{x\}$, và theo @lem:prim-one-point-more, điều này có nghĩa là $G$ là 2-bắc cầu.
:::

::: solution exr:prim-derived
Vì $G$ không abel, $G' \ne 1$, và $G'$ chuẩn tắc. Vậy nó bắc cầu theo @thm:prim-normal-transitive. Nhóm cấp 3 trên ba điểm nguyên thủy và abel, và nhóm con hoán tử của nó là tầm thường. Bây giờ cho $G$ thêm điều kiện giải được. Theo @thm:prim-minimal-normal và chứng minh của @cor:prim-solvable, một nhóm con chuẩn tắc tối tiểu $N$ của $G$ là abel. Theo @thm:prim-two-minimal nó chính quy, nên cấp của nó là bậc của $G$, và nó là nhóm con chuẩn tắc tối tiểu duy nhất. Nhóm con chuẩn tắc $G' \ne 1$ chứa một nhóm con chuẩn tắc tối tiểu của $G$, và đó phải là $N$.
:::

::: solution exr:prim-wreath-maximal
Cho $B$ là một khối của $W$ có ít nhất hai điểm, cho $x \in B$, và gọi $P$ là phần chứa $x$. Nhóm con ổn định của $x$ trong $W$ bắc cầu trên $P \setminus \{x\}$ và cũng bắc cầu trên $X \setminus P$. Lý do là $W$ chứa mọi hoán vị giữ nguyên từng phần, và có thể đổi chỗ hai phần bất kỳ khác $P$. Nếu $B$ có một điểm nằm ngoài $P$, thì nó chứa $X \setminus P$ và $x$. Như thế là nhiều hơn một nửa của $X$, vì $|X \setminus P| = m(k - 1) \ge mk/2$. Cỡ của một khối chia hết $|X|$, nên $B = X$. Nếu $B$ không có điểm nào nằm ngoài $P$, thì nó chứa một điểm thứ hai của $P$, và do đó $B = P$.

Cho $W < M \le \operatorname{Sym}(X)$. Một khối của $M$ cũng là một khối của $W$. Nếu $P$ là một khối của $M$, thì $M$ hoán vị các ảnh của $P$, chính là các phần, và $M \le W$. Vậy $M$ chỉ có các khối tầm thường và nguyên thủy. Nó chứa một chuyển vị của hai điểm thuộc cùng một phần. Theo @thm:prim-jordan-three, $M = \operatorname{Sym}(X)$. Ngoài ra $W \ne \operatorname{Sym}(X)$, vì các phần là các khối không tầm thường. Vậy $W$ tối đại.
:::

::: solution exr:prim-agl-two
Cho $u, v, w$ là ba vectơ khác nhau. Sau phép tịnh tiến theo $u$, chúng là $0$, $v + u$ và $w + u$. Hai vectơ sau khác nhau và khác 0. Trên $\mathbb{F}_2$, hai vectơ như thế độc lập tuyến tính, vì các bội của một vectơ chỉ là 0 và chính nó. Một ánh xạ tuyến tính gửi chúng tới hai vectơ đầu của một cơ sở cố định. Vậy mọi bộ ba chuyển được tới một bộ ba cố định, và nhóm là 3-bắc cầu.

Với $n = 2$, nhóm là $S_4$ trên bốn điểm, và nó là 4-bắc cầu. Với $n \ge 3$ thì không. Một ánh xạ affine giữ nguyên đẳng thức $u + v + w + z = 0$, vì phần tịnh tiến xuất hiện bốn lần. Ba vectơ $u, v, w$ có đúng một vectơ thứ tư thỏa mãn đẳng thức này, và có những vectơ khác không thỏa mãn nó.
:::

::: solution exr:prim-s5-in-s6
1. Có $24$ chu trình độ dài 5, và mỗi nhóm con cấp 5 chứa 4 chu trình trong số đó. Vậy có sáu nhóm con. Chúng liên hợp với nhau theo @thm:syl-second, nên tác động bắc cầu. Hạt nhân là một nhóm con chuẩn tắc nằm trong nhóm con ổn định của một điểm, và nhóm con ổn định này có cấp $120/6 = 20$. Theo @cor:alt-normal-sn, các nhóm con chuẩn tắc của $S_5$ có các cấp 1, 60 và 120. Vậy hạt nhân là 1.
2. Nhóm con ổn định của $P = \langle c \rangle$ là chuẩn hóa tử của nó. Đánh số các điểm sao cho $c(x) = x + 1$ trên $\mathbb{Z}/5$. Theo @thm:prim-holomorph, chuẩn hóa tử gồm các ánh xạ $x \mapsto ax + b$. Những ánh xạ có cấp 2 là các ánh xạ $x \mapsto -x + b$, và chúng có kiểu chu trình $2 \cdot 2 \cdot 1$. Vậy không chuyển vị nào giữ cố định một trong sáu nhóm con. Một hoán vị cấp 2 không có điểm bất động trên sáu đối tượng có kiểu $2 \cdot 2 \cdot 2$.
3. Chỉ số của $M$ là 6. Hạt nhân của tác động lên sáu lớp kề là một nhóm con chuẩn tắc của $S_6$ nằm trong $M$. Cấp của nó nhiều nhất là 120, nên nó là 1 theo @cor:alt-normal-sn. Vậy ta có một đồng cấu đơn ánh $S_6 \to \operatorname{Sym}(S_6/M)$. Cả hai nhóm có $720$ phần tử, nên nó là một đẳng cấu. Nó gửi $M$, nhóm con ổn định của lớp kề $M$, tới nhóm con ổn định của một điểm trong nhóm đối xứng của sáu đối tượng. Nhóm này đẳng cấu với $S_5$.
:::

::: solution exr:prim-suborbit-two
Cho $\Delta$ là quỹ đạo cặp với $|\Delta(x)| = 2$, cho $y \in \Delta(x)$, và đặt $D = G_x \cap G_y$. Quỹ đạo của $y$ dưới $G_x$ có hai điểm, nên $D$ có chỉ số 2 trong $G_x$. Vì $G$ bắc cầu, $|G_x| = |G_y|$, và vậy $D$ cũng có chỉ số 2 trong $G_y$. Một nhóm con chỉ số 2 là chuẩn tắc. Vậy $D$ chuẩn tắc trong $\langle G_x, G_y \rangle$. Ta có $G_x \ne G_y$, vì $G_x$ di chuyển $y$. Vì $G_x$ là một nhóm con tối đại, $\langle G_x, G_y \rangle = G$. Vậy $D$ chuẩn tắc trong $G$ và giữ cố định một điểm. Một nhóm con chuẩn tắc khác 1 thì bắc cầu, nên $D = 1$.

Do đó $|G_x| = |G_y| = 2$ và $|G| = 2n$. Cho $G_x = \langle a \rangle$ và $G_y = \langle b \rangle$. Khi đó $G = \langle a, b \rangle$. Đặt $\rho = ab$. Khi đó $a \rho a^{-1} = ba = \rho^{-1}$, nên $\langle \rho \rangle$ chuẩn tắc trong $G$ và $G = \langle \rho \rangle \cup a \langle \rho \rangle$. Nếu $a \in \langle \rho \rangle$, thì $G$ cyclic, nhóm con $\langle a \rangle$ chuẩn tắc và giữ cố định $x$, và điều này không thể xảy ra, như trên. Vậy $\langle \rho \rangle$ có chỉ số 2 và cấp $n$, và $G$ là nhóm nhị diện.

Còn phải chứng minh rằng $n$ là số nguyên tố. Cho $q$ là một ước nguyên tố của $n$. Nhóm con cấp $q$ của $\langle \rho \rangle$ là nhóm con đặc trưng của nó, nên nó chuẩn tắc trong $G$ và do đó bắc cầu. Vậy $n = q$. Vì $x$ và hai điểm của quỹ đạo con khác nhau, $n \ge 3$.
:::

::: solution exr:prim-rank-bound
Cho $\Delta$ là quỹ đạo cặp với $|\Delta(x)| = d$. Theo @thm:prim-higman, đồ thị của nó liên thông, và theo @prop:prim-strongly-connected, từ $x$ ta đến được mọi điểm bằng một đường đi theo chiều các cung. Gọi $D_j$ là tập các điểm mà đường đi ngắn nhất như thế có $j$ cung. Từ mỗi điểm có $d$ cung đi ra, nên $|D_j| \le d^j$. Các phần tử của $G_x$ giữ nguyên độ dài của các đường đi từ $x$, nên $D_j$ là một hợp các quỹ đạo con. Có $r$ quỹ đạo con, và $D_0 = \{x\}$ là một trong số đó. Nếu $D_j$ không rỗng, thì không $D_i$ nào với $i < j$ là rỗng. Vậy $D_j = \varnothing$ với $j \ge r$, và $n = \sum_{j < r} |D_j| \le 1 + d + \dots + d^{r-1}$.

Với $S_5$ trên mười cặp, $r = 3$ và $d = 3$, điều này nói rằng $10 \le 13$. Với $D_7$, $r = 4$ và $d = 2$, nó nói rằng $7 \le 15$.
:::

::: solution exr:prim-cycle-n-1
Cho $c$ là chu trình đó và $x$ là điểm bất động của nó. Khi đó $\langle c \rangle \le G_x$ bắc cầu trên $n - 1$ điểm còn lại. Vì $G$ bắc cầu, nó là 2-bắc cầu theo @lem:prim-one-point-more. Ta không cần đến việc $G$ nguyên thủy.

Nhóm $\mathrm{AGL}(\mathbb{F}_2^3)$ bậc 8 là nguyên thủy theo @exr:prim-agl-two. Nó có $8 \cdot 168 = 1344$ phần tử, nên nó không chứa $A_8$. Theo định lý Cauchy, $\mathrm{GL}_3(2)$ có một phần tử cấp 7. Phần tử này giữ cố định 0 và hoán vị bảy vectơ còn lại, nên nó là một 7-chu trình. @thm:prim-jordan-prime cần $p \le n - 3 = 5$, và ở đây $p = n - 1$.
:::

::: solution exr:prim-bochert
1. Gọi $\alpha$ là điểm chung, $\gamma = s(\alpha)$ và $\beta = t(\alpha)$. Hoán vị $u = ts^{-1}t^{-1}$ là $s^{-1}$ với $\alpha$ được thay bằng $\beta$, vì $t$ giữ cố định mọi điểm khác mà $s$ di chuyển. Ta tính $su$. Điểm $\alpha$ được $u$ giữ cố định và đi tới $\gamma$. Điểm $\gamma$ được $u$ đưa tới $\beta$, và $s$ giữ cố định $\beta$. Điểm $\beta$ được $u$ đưa tới $s^{-1}(\alpha)$, rồi đi tới $\alpha$. Mọi điểm $z$ khác mà $s$ di chuyển đi tới $s^{-1}(z)$ rồi trở về $z$. Mọi điểm còn lại được giữ cố định. Vậy $su = (\alpha\ \gamma\ \beta)$.
2. Giả sử $|Y| > n/2$. Khi đó $X \setminus Y$ có ít điểm hơn $Y$. Theo cách chọn $Y$, có một $s \ne 1$ trong $G$ giữ cố định mỗi điểm của $X \setminus Y$, nên nó chỉ di chuyển các điểm của $Y$. Cho $\alpha \in Y$ là một điểm với $s(\alpha) \ne \alpha$. Tập $Y \setminus \{\alpha\}$ cũng có ít điểm hơn $Y$, nên có một $t \ne 1$ trong $G$ giữ cố định mỗi điểm của nó. Nếu $t$ giữ cố định $\alpha$ thì $t \in G_{(Y)} = 1$. Vậy $t$ di chuyển $\alpha$ và không di chuyển điểm nào khác của $Y$. Khi đó $\alpha$ là điểm duy nhất mà cả $s$ và $t$ di chuyển. Theo phần 1, $G$ chứa một 3-chu trình, và theo @thm:prim-jordan-three nó chứa $\operatorname{Alt}(X)$. Đây là một mâu thuẫn.
3. Cho $L$ là nhóm con của $\operatorname{Sym}(X)$ giữ cố định mỗi điểm của $Y$. Nó có $(n - |Y|)!$ phần tử, và $L \cap G = G_{(Y)} = 1$. Vậy các lớp kề $aG$ với $a \in L$ khác nhau, và chỉ số của $G$ ít nhất là $(n - |Y|)!$. Theo phần 2, $n - |Y| \ge n/2$. Số nguyên nhỏ nhất không nhỏ hơn $n/2$ là $\lfloor (n + 1)/2 \rfloor$.
:::

::: solution exr:prim-sharply-four
Theo @lem:prim-one-point-more, cấp của $G$ là $n(n - 1)(n - 2)(n - 3)$. Với $n = 5$, số này là $120 = 5!$, nên $G = S_5$. Với $n = 6$, nó là $360$, nên $G$ có chỉ số 2 trong $S_6$ và chuẩn tắc. Theo @cor:alt-normal-sn, đó là $A_6$. Cả hai nhóm là 4-bắc cầu chính xác, như ta đã thấy trong bài.

Với $n = 7$, cho $G$ là 4-bắc cầu. Khi đó 840 chia hết $|G|$, và chỉ số $j = |S_7 : G|$ chia hết 6. Nhóm $S_7$ tác động lên $j$ lớp kề của $G$. Vì $7! > j!$, hạt nhân khác 1. Vậy hạt nhân chứa $A_7$ theo @cor:alt-normal-sn, và nó nằm trong $G$. Do đó một nhóm 4-bắc cầu bậc 7 là $A_7$ hoặc $S_7$. Không nhóm nào trong hai nhóm này có 840 phần tử, nên không nhóm nào là 4-bắc cầu chính xác.
:::

::: solution exr:prim-two-transitive-normal
Nhóm $G$ nguyên thủy theo @prop:prim-two-transitive. Giả sử nó có hai nhóm con chuẩn tắc tối tiểu. Theo @thm:prim-two-minimal, chúng chính quy và không abel. Nhưng một nhóm con chuẩn tắc chính quy của một nhóm 2-bắc cầu là nhóm abel sơ cấp theo @thm:prim-regular-normal. Đây là một mâu thuẫn. Vậy trường hợp 1 hoặc trường hợp 2 của @thm:prim-two-minimal xảy ra, và đó chính là hai khẳng định cần chứng minh.

Nếu $n$ không phải là lũy thừa của một số nguyên tố, thì $N$ không thể vừa là nhóm abel sơ cấp vừa chính quy. Vậy $C_G(N) = 1$. Phép liên hợp $N$ bằng các phần tử của $G$ là một đồng cấu $G \to \operatorname{Aut}(N)$ với hạt nhân $C_G(N) = 1$. Ảnh của $N$ gồm các tự đẳng cấu trong của $N$.

Với $S_6$, ta được $N = A_6$ theo @cor:alt-normal-sn. Nhóm $\mathrm{PGL}_2(5)$ đẳng cấu với $S_5$ theo @exr:prim-s5-in-s6, nên $N$ là nhóm con chỉ số 2 của nó, và nhóm con này đẳng cấu với $A_5$.
:::

::: solution exr:prim-random-pairs
Phép kiểm thử `TestTwoRandom` của gói `examples/A15/permgroup` làm việc đếm này. Với mỗi cặp, nó tính các quỹ đạo, rồi tính các khối bằng @alg:prim-minimal-block. Nếu nhóm nguyên thủy, nó dùng @alg:prim-giant, và dùng một chuỗi ổn định hóa trong các trường hợp còn lại. Một lần chạy với 100000 cặp (`PAIRS=100000`) cho các số sau.

| Nhóm | Số cặp |
| --- | --- |
| $S_{12}$ | 67818 |
| $A_{12}$ | 22627 |
| không bắc cầu | 9349 |
| bắc cầu và không nguyên thủy | 190 |
| nguyên thủy, nhưng không phải $A_{12}$ hay $S_{12}$ | 16 |

Vậy một nhóm khổng lồ xuất hiện trong khoảng 90 phần trăm các trường hợp, và cứ bốn nhóm khổng lồ thì ba nhóm là $S_{12}$. Điều này đúng như chờ đợi: hai hoán vị ngẫu nhiên cùng chẵn với xác suất $1/4$. Các nhóm không nguyên thủy có 17 cấp khác nhau, từ 48 đến $1036800 = 2 \cdot 720^2$, là cấp của $S_6 \wr S_2$. Trong 16 nhóm nguyên thủy, 15 nhóm có cấp 95040 như nhóm của hai cách tráo, và một nhóm có cấp 7920.

Để có giá trị chính xác, gọi $t_n$ là số cặp trong $S_n$ sinh ra một nhóm bắc cầu. Hãy xếp mọi cặp theo quỹ đạo của điểm 1. Nếu quỹ đạo này có $k$ điểm, thì có $\binom{n - 1}{k - 1}$ cách chọn nó. Khi đó
$$
(n!)^2 = \sum_{k = 1}^{n} \binom{n - 1}{k - 1} \, t_k \, ((n - k)!)^2 .
$$
Công thức này lần lượt cho $t_1, t_2, \dots$, và $t_{12}/(12!)^2 = 0.904844$ với sáu chữ số. Lần chạy có $90651$ cặp bắc cầu, một tỉ lệ $0.9065$.
:::

::: solution exr:prim-lean-two-transitive
Trong Mathlib, một tác động nguyên thủy thì bắc cầu, và mỗi khối có nhiều nhất một điểm hoặc là cả tập. Với phần thứ hai, lấy hai điểm khác nhau $x, y$ của khối và một điểm $z$ bất kỳ khác. Có một $g$ giữ cố định $x$ và gửi $y$ tới $z$. Vì $x$ ở lại trong khối, $g$ biến khối thành chính nó.

```lean
import Mathlib

open MulAction Pointwise

theorem two_transitive_primitive {G X : Type*} [Group G] [MulAction G X]
    [Nontrivial X]
    (h : ∀ x y z w : X, x ≠ y → z ≠ w → ∃ g : G, g • x = z ∧ g • y = w) :
    IsPreprimitive G X where
  exists_smul_eq x z := by
    obtain ⟨y, hy⟩ := exists_ne x
    obtain ⟨w, hw⟩ := exists_ne z
    obtain ⟨g, hg, _⟩ := h x y z w hy.symm hw.symm
    exact ⟨g, hg⟩
  isTrivialBlock_of_isBlock := by
    intro B hB
    -- a block has at most one point, or it is everything
    refine or_iff_not_imp_left.mpr fun hs => ?_
    obtain ⟨x, hx, y, hy, hxy⟩ := Set.not_subsingleton_iff.mp hs
    refine Set.eq_univ_of_forall fun z => ?_
    by_cases hz : z = x
    · exact hz ▸ hx
    · obtain ⟨g, hgx, hgy⟩ := h x y x z hxy (Ne.symm hz)
      have hB' : g • B = B :=
        isBlock_iff_smul_eq_of_mem.mp hB hx (hgx.symm ▸ hx)
      rw [← hB', ← hgy]
      exact Set.smul_mem_smul_set hy
```
:::
