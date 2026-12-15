---
title: Lời giải
source: content/D1-discrete-mathematics/11-trees/solutions.md
source_hash: "4cf0ead1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tree-forests
1. Theo @prop:tree-forest-edges, một rừng có $n$ đỉnh và $c$ thành phần liên thông có $n - c$ cạnh. Vậy có $c = 50 - 42 = 8$ cây.
2. Không. Đồ thị có $m = 5 = n - 1$ cạnh, nhưng $\{1, 2, 3\}$ là một tam giác và $\{4, 5, 6\}$ là một thành phần liên thông thứ hai. Vậy cả sáu mệnh đề đều không đúng, và điều này phải như vậy, vì chúng tương đương với nhau. Không có đường đi nào từ 1 tới 4 và có hai đường đi từ 1 tới 2. Mệnh đề 3 và 4 không đúng dù $m = n - 1$, và các cạnh của tam giác không phải là cầu.
3. Chọn một đỉnh $r$, và xếp $v$ vào phía ứng với tính chẵn lẻ của $d(r, v)$. Nếu hai đỉnh kề nhau $u$ và $v$ có khoảng cách cùng tính chẵn lẻ thì các đường đi từ $r$ tới $u$ và tới $v$ cùng với cạnh $uv$ sẽ chứa một chu trình có độ dài lẻ. Một cây không có chu trình, nên mỗi cạnh nối hai phía với nhau.
:::

::: answer chk:tree-leaves
1. Theo công thức số lá, số lá là $2 + 3 \cdot (3 - 2) + 2 \cdot (4 - 2) = 9$. Cây có $3 + 2 + 9 = 14$ đỉnh. Kiểm tra: tổng các bậc là $9 + 8 + 9 = 26 = 2 \cdot 13$.
2. Nhiều nhất là $n - 1$, vì một cây có $n \ge 3$ đỉnh có một đỉnh không phải là lá: nếu cả $n$ đỉnh đều là lá thì các cạnh sẽ tạo thành một cặp ghép, mà cặp ghép thì không liên thông. Một cây có $n - 1$ lá có một đỉnh kề với mọi đỉnh khác, nên nó là hình sao $K_{1,n-1}$.
3. Tâm có bậc $n - 1 \ge 2$, và $n - 1$ đỉnh còn lại có bậc 1.
:::

::: answer chk:tree-spanning
1. $K_{1,n}$ là một cây, nên nó có 1 cây khung. Với hai tam giác có một đỉnh chung, một cây khung bỏ đúng một cạnh của mỗi tam giác, nên có $3 \cdot 3 = 9$ cây khung.
2. Một cây khung có 9 cạnh, nên phải bỏ $14 - 9 = 5$ cạnh.
3. Viết các đỉnh của $Q_3$ thành các từ gồm ba bit, với $s = 000$. Với các đỉnh kề được xét theo thứ tự tăng dần, cây của tìm kiếm theo chiều rộng có các cạnh $\{000, 001\}$, $\{000, 010\}$, $\{000, 100\}$, $\{001, 011\}$, $\{001, 101\}$, $\{010, 110\}$ và $\{011, 111\}$. Cạnh $e$ nối $010$ và $011$ không nằm trong cây. Nó khép chu trình $(010, 000, 001, 011, 010)$, và $f$ có thể là bất kỳ cạnh nào trong ba cạnh của cây trên chu trình này.
:::

::: answer chk:tree-mst
1. Các cạnh nhẹ nhất tại từng đỉnh là $ad$ tại $a$ và tại $d$, $ab$ tại $b$, $cf$ tại $c$ và tại $f$, và $eg$ tại $e$ và tại $g$. Mỗi cạnh này là cạnh nhẹ nhất duy nhất của lát cắt của nó, nên nó nằm trong mọi cây khung nhỏ nhất. Thật ra cả sáu cạnh của cây do thuật toán Kruskal tìm ra đều nằm trong mọi cây khung nhỏ nhất, theo phần 3.
2. Từ $g$: $eg$ (1), $de$ (4), $ad$ (3), $ab$ (5), $ac$ (7), $cf$ (2). Tổng lại là 22.
3. Nếu mọi trọng số đều khác nhau thì mỗi lát cắt chỉ có một cạnh nhẹ nhất. Cho $T$ và $T'$ là các cây khung nhỏ nhất với $T \ne T'$, và cho $e = uv$ là một cạnh của $T$ không nằm trong $T'$. Bỏ $e$ thì $T$ tách thành hai phần; cho $S$ là phần chứa $u$. Chứng minh của @thm:cut-property cho thấy cạnh nhẹ nhất duy nhất của lát cắt của $S$ nằm trong mọi cây khung nhỏ nhất. Nếu cạnh này không phải là $e$ thì nó nhẹ hơn $e$, và $T - e$ thêm cạnh này sẽ là một cây khung nhẹ hơn. Vậy nó là $e$, và $e \in T'$, mâu thuẫn.
:::

::: answer chk:tree-rooted
1. Các đỉnh $011$, $101$ và $110$, là các từ có hai chữ số 1. Chiều cao là 3, ứng với đỉnh $111$.
2. Gốc có hai đỉnh con; hoặc gốc có một đỉnh con, ở bên trái hoặc bên phải, và đỉnh con này có một đỉnh con, ở bên trái hoặc bên phải. Điều này cho $1 + 4 = 5$ cây.
3. Theo @prop:tree-binary-height, chiều cao $h$ thỏa mãn $2^{h+1} - 1 \ge 100$, nên $h \ge 6$. Chiều cao 6 là có thể: lấp đầy các tầng $0, \dots, 5$ bằng 63 đỉnh, và đặt thêm 37 đỉnh ở độ sâu 6.
:::

::: answer chk:tree-pruefer
1. Đường đi cho $(2, 3, 4)$: các lá 1, 2, 3 bị bỏ theo thứ tự này. Hình sao có tâm 5 cho $(5, 5, 5)$.
2. Mã $(5, 5, 5, 5)$ là mã của hình sao có tâm 5. Mã $(2, 3, 4, 5)$ là mã của đường đi $(1, 2, 3, 4, 5, 6)$.
3. Theo @prop:tree-code-degree, đỉnh 1 là một lá đúng khi nó không xuất hiện trong mã. Có $(n-1)^{n-2}$ từ như vậy.
:::

::: answer chk:tree-matrix-tree
1. $L = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix}$, và $L_2$ là ma trận đơn vị cấp 2, có định thức bằng $1$.
2. Với tâm, $L_v$ là ma trận đơn vị cấp 3. Với một lá, $L_v$ có các hàng $(3, -1, -1)$, $(-1, 1, 0)$, $(-1, 0, 1)$, và $\det L_v = 3 - 1 - 1 = 1$. Cả hai đều khớp với $\tau = 1$.
3. Đồ thị có 9 cây khung, nên $\det L_v = 9$ với mỗi $v$.
:::

## Bài tập

::: solution exr:tree-check-examples
1. Một cây: 7 đỉnh, 6 cạnh, và nó liên thông qua đỉnh 1.
2. Không phải cả hai: $\{1, 2, 3\}$ là một tam giác.
3. Một cây: nó là đường đi $(4, 3, 2, 1, 8, 7, 6, 5)$.
4. Một rừng có $9 - 6 = 3$ thành phần liên thông: $\{1, 2\}$, $\{3, 4, 5\}$ và $\{6, 7, 8, 9\}$.
:::

::: solution exr:tree-forest-count
1. Có $40 - 33 = 7$ thành phần liên thông, theo @prop:tree-forest-edges.
2. Mỗi thành phần liên thông là một cây có ít nhất 2 đỉnh, nên nó có ít nhất 2 lá theo @prop:tree-two-leaves. Một lá của một thành phần liên thông là một lá của rừng, nên có ít nhất $2c$ lá.
3. Một đồ thị liên thông có 12 đỉnh và 11 cạnh là một cây theo @thm:tree-characterizations, và một cây không có chu trình.
:::

::: solution exr:tree-mst-change
1. Thuật toán Kruskal lấy $eg$ (1), $cf$ (2), $ad$ (3), $de$ (4) và $ab$ (5), loại $bd$ (6), và lấy $cd$ (8), cạnh nối $\{c, f\}$ với phần còn lại. Các cạnh $be$, $df$, $fg$ và $ac$ khép các chu trình. Cây có trọng số $1 + 2 + 3 + 4 + 5 + 8 = 23$.
2. Lát cắt của $S = \{c, f\}$ có các cạnh $ac$, $cd$ (8), $df$ (10) và $fg$ (11). Nếu $w(ac) < 8$ thì $ac$ là cạnh nhẹ nhất duy nhất của lát cắt, và nó nằm trong mọi cây khung nhỏ nhất. Nếu $w(ac) > 8$ thì $ac$ là cạnh nặng nhất của chu trình $(a, c, d)$, và nó không nằm trong cây khung nhỏ nhất nào theo @exr:tree-cycle-property. Với $w(ac) = 8$ có hai cây khung nhỏ nhất, một cây chứa $ac$ và một cây chứa $cd$.
:::

::: solution exr:tree-pruefer-hand
1. Các lá 2 và 3 bị bỏ trước và ghi 1, 1. Sau đó 1 là một lá và ghi 4, rồi 5 ghi 4. Mã là $(1, 1, 4, 4)$, và cạnh $46$ còn lại.
2. Các cạnh là $31$, $41$, $12$, $52$ và $26$.
3. Trong cả hai cây, hai đỉnh có bậc 3 và xuất hiện hai lần trong mã, còn các lá thì không xuất hiện.
:::

::: solution exr:tree-degree-k
1. Cho $v$ có bậc $k$. Bỏ $v$ thì còn lại $k$ thành phần liên thông, mỗi đỉnh kề cho một thành phần, vì hai đỉnh kề nằm trong cùng một thành phần sẽ khép một chu trình với $v$. Một thành phần có một đỉnh là một lá của $T$. Một thành phần có ít nhất 2 đỉnh là một cây có ít nhất 2 lá, và nhiều nhất một lá trong số đó, đỉnh kề của $v$, có bậc tăng thêm trong $T$. Vậy mỗi thành phần chứa một lá của $T$.
2. Hình sao $K_{1,k}$ có đúng $k$ lá, và mỗi cây gồm $k$ đường đi xuất phát từ một đỉnh cũng vậy.
3. Theo công thức số lá, số lá là $2 + \sum (\deg v - 2)$ lấy trên các đỉnh có bậc ít nhất 3. Đỉnh có bậc $\Delta$ đóng góp $\Delta - 2$, và mỗi đỉnh trong $n_3 - 1$ đỉnh còn lại như vậy đóng góp ít nhất 1. Vậy có ít nhất $2 + (\Delta - 2) + (n_3 - 1) = \Delta + n_3 - 1$ lá.
:::

::: solution exr:tree-cycles-count
1. Một rừng khung $F$ có $n - c$ cạnh: một cây khung trong mỗi thành phần liên thông. Mỗi cạnh $e = uv$ trong $m - n + c$ cạnh còn lại có $u$ và $v$ nằm trong cùng một thành phần liên thông, và $e$ cùng với đường đi từ $u$ tới $v$ trong $F$ tạo thành một chu trình $C_e$. Chu trình $C_e$ chứa $e$ và không chứa cạnh nào khác nằm ngoài $F$, nên các chu trình $C_e$ khác nhau.
2. Với $K_4$, $m - n + c = 6 - 4 + 1 = 3$. Nhưng $K_4$ có 4 tam giác và 3 chu trình độ dài 4.
3. Ta quy nạp theo số chu trình. Khi không có chu trình, $G$ là một rừng và $m = n - c$. Trong trường hợp còn lại, lấy một cạnh $e$ của một chu trình $C$. Bỏ $e$ thì số thành phần liên thông không đổi, và việc này phá hủy $C$ và không phá hủy chu trình nào khác, vì không chu trình nào khác chứa $e$. Vậy cả hai vế đều giảm 1.
:::

::: solution exr:tree-centre
1. Cho $v$ là một đỉnh của $T'$. Một đỉnh $u$ ở khoảng cách lớn nhất từ $v$ là một lá: nếu không thì $u$ có một đỉnh kề không nằm trên đường đi từ $v$, và đỉnh kề này ở xa hơn. Đường đi trong $T$ giữa hai đỉnh của $T'$ không chứa lá nào, nên các khoảng cách trong $T'$ bằng các khoảng cách trong $T$. Đỉnh kề của lá xa nhất nằm trong $T'$, vì $T$ có ít nhất 3 đỉnh. Vậy độ lệch tâm của $v$ trong $T'$ bằng độ lệch tâm của nó trong $T$ trừ 1. Một lá $\ell$ của $T$ có đỉnh kề $x$ thì có độ lệch tâm lớn hơn độ lệch tâm của $x$ một đơn vị, vì mỗi đường đi từ $\ell$ đều đi qua $x$, nên không lá nào nằm trong tâm của $T$. Vậy hai tâm trùng nhau.
2. Bỏ các lá lặp đi lặp lại. Mỗi bước giữ nguyên tâm, và cây nhỏ dần, cho tới khi chỉ còn một đỉnh hoặc một cạnh. Tâm của nó là toàn bộ nó.
3. Tam giác $K_3 = C_3$. Cả ba đỉnh đều có độ lệch tâm 1, nên tâm có ba đỉnh. Không có chu trình nào khác thỏa mãn: mọi đỉnh của $C_n$ có cùng độ lệch tâm, nên tâm của $C_n$ có $n$ đỉnh.
:::

::: solution exr:tree-dyck
1. Đường đi lệch trái gồm ba đỉnh cho $UUUDDD$, và gốc có một đỉnh con trái mà đỉnh này có một đỉnh con phải cho $UUDUDD$. Gốc có hai đỉnh con cho $UUDDUD$. Gốc có một đỉnh con phải mà đỉnh này có một đỉnh con trái cho $UDUUDD$, và đường đi lệch phải cho $UDUDUD$. Đây là năm từ có độ dài 6.
2. Cây rỗng cho từ rỗng. Nếu $L$ có $k$ đỉnh và $R$ có $n - 1 - k$ đỉnh thì theo giả thiết quy nạp $U \, w(L) \, D \, w(R)$ có $1 + k + (n - 1 - k) = n$ chữ mỗi loại. Một tiền tố nằm trong $U \, w(L)$ có nhiều hơn một tiền tố của $w(L)$ đúng một chữ $U$. Một tiền tố kéo dài vào $w(R)$ là $U \, w(L) \, D$, có số chữ $U$ bằng số chữ $D$, tiếp theo là một tiền tố của $w(R)$. Trong cả hai trường hợp, số chữ $U$ ít nhất bằng số chữ $D$.
3. Cho $x$ là một từ khác rỗng có hai tính chất trên, và cho $2j$ là độ dài đầu tiên mà tại đó một tiền tố của $x$ có số chữ $D$ bằng số chữ $U$. Khi đó $x = U a D b$, trong đó $a$ có độ dài $2j - 2$. Từ $a$ có hai tính chất này, vì một tiền tố của $a$ có nhiều chữ $D$ hơn chữ $U$ sẽ cho một tiền tố cân bằng sớm hơn của $x$, và $b$ cũng vậy. Mỗi cây $T$ có $w(T) = x$ phải có $w(L) = a$ và $w(R) = b$, vì $U \, w(L) \, D$ là tiền tố cân bằng ngắn nhất của $w(T)$. Theo giả thiết quy nạp có đúng một cây cho $a$ và một cây cho $b$, nên có đúng một cây cho $x$.
:::

::: solution exr:tree-degree-sequence
1. Theo @prop:tree-code-degree, các cây có $\deg i = d_i$ tương ứng với các từ có độ dài $n - 2$ trong đó mỗi $i$ xuất hiện $d_i - 1$ lần. Số từ như vậy là hệ số đa thức của công thức.
2. $n = 6$ và $(d_i) = (3, 3, 1, 1, 1, 1)$, nên có $4! / (2! \, 2!) = 6$ cây.
3. Đỉnh 1 xuất hiện $k - 1$ lần trong mã. Chọn các chỗ của nó, có $\binom{n-2}{k-1}$ cách, và điền $n - 1 - k$ chỗ còn lại bằng $n - 1$ đỉnh khác. Điều này cho $\binom{n-2}{k-1} (n-1)^{n-1-k}$.
:::

::: solution exr:tree-k2n
1. Một cây khung có $n + 1$ cạnh, và mỗi cạnh có một đầu ở phía của $n$ đỉnh. Mỗi đỉnh trong $n$ đỉnh đó có bậc ít nhất 1, vì cây liên thông, và tổng các bậc ở phía đó bằng $n + 1$. Vậy đúng một đỉnh có bậc 2.
2. Chọn đỉnh $x$ có bậc 2, có $n$ cách; nó kề với $a$ và $b$. Mỗi đỉnh trong $n - 1$ đỉnh còn lại kề với $a$ hoặc với $b$, có $2^{n-1}$ cách. Mỗi lựa chọn cho một đồ thị liên thông có $n + 2$ đỉnh và $n + 1$ cạnh, tức là một cây. Vậy $\tau(K_{2,n}) = n \, 2^{n-1}$.
:::

::: solution exr:tree-union-height
1. Ở vòng $j = 1, \dots, k$, hợp các cây theo từng cặp: cây của $0, \dots, 2^{j-1} - 1$ với cây của $2^{j-1}, \dots, 2^j - 1$, và cứ thế tiếp tục. Mỗi vòng hợp các cây có cùng cỡ và cùng chiều cao, nên chiều cao tăng 1. Sau $2^{k-1} + \dots + 2 + 1 = 2^k - 1$ phép hợp có một cây có chiều cao $k$.
2. Một cây có chiều cao $h$ có ít nhất $2^h$ phần tử, và chỉ có $2^k$ phần tử, nên $h \le k$.
3. Một lần `Find` trên $x$ làm cho mỗi đỉnh trên đường đi từ $x$ trở thành một đỉnh con của gốc. Sau một lần `Find` trên mỗi phần tử, mỗi phần tử không phải là gốc đều là một đỉnh con của gốc.
:::

::: solution exr:tree-kruskal-prim-compute
1. Các tổng trùng nhau tới sai số làm tròn khoảng $10^{-15}$, vì các tổng được cộng theo thứ tự khác nhau.
2. Với một lần chạy, các giá trị trung bình là $1.223$, $1.219$, $1.211$ và $1.208$ với $n = 50, 100, 200, 400$. Frieze đã chứng minh rằng kỳ vọng của tổng tiến tới $\zeta(3) = 1 + 1/2^3 + 1/3^3 + \dots \approx 1.202$ [@frieze1985].
3. Các trọng số thực ngẫu nhiên khác nhau với xác suất 1, và khi đó cây khung nhỏ nhất là duy nhất, nên cả hai hàm cho cùng một tập cạnh. Khi có các trọng số bằng nhau, hai hàm có thể cho hai cây khác nhau có cùng tổng.
:::

::: solution exr:tree-cycle-property
1. Cho $e = uv$ là cạnh nặng nhất của một chu trình $C$, và giả sử một cây khung nhỏ nhất $T$ chứa $e$. Bỏ $e$ thì $T$ tách thành hai phần; cho $S$ là phần chứa $u$. Đường đi $C - e$ đi từ $u$ tới $v$, nên nó có một cạnh $f$ trong lát cắt của $S$, và $w(f) < w(e)$. Khi đó $T - e + f$ là một cây khung nhẹ hơn $T$, mâu thuẫn.
2. Cho $T$ là cây khung nhỏ nhất. Ta chứng minh rằng thuật toán không bao giờ xóa một cạnh $e$ của $T$. Giả sử nó xóa, và cho $H$ là đồ thị tại thời điểm đó; theo quy nạp $T \subseteq H$. Bỏ $e$ thì $T$ tách thành hai phần, và $H - e$ liên thông, nên nó có một cạnh $f$ nối hai phần đó. Nếu $w(f) < w(e)$ thì $T - e + f$ nhẹ hơn $T$. Nếu $w(f) > w(e)$ thì $f$ đã được giữ lại trước đó vì nó là một cầu, và nó vẫn là một cầu của $H$. Nhưng $f$ và đường đi của $T$ giữa hai đầu của nó tạo thành một chu trình trong $H$. Cả hai trường hợp đều không thể xảy ra. Khi kết thúc, mỗi cạnh còn lại là một cầu, nên kết quả là một cây, và nó chứa $T$, nên nó là $T$.
3. Cho $T$ là một cây khung nhỏ nhất và $e$ là một cạnh nằm ngoài $T$. Nếu một cạnh $f$ nào đó của chu trình của $T + e$ nặng hơn $e$ thì $T + e - f$ sẽ nhẹ hơn $T$. Vậy $e$ là cạnh nặng nhất của chu trình này, và theo phần 1 nó không nằm trong cây khung nhỏ nhất nào. Vậy mỗi cây khung nhỏ nhất nằm trong $T$, và nó bằng $T$, vì mọi cây khung đều có $n - 1$ cạnh.
:::

::: solution exr:tree-bottleneck
1. Cho $P$ là đường đi trong $T$ và $e$ là cạnh nặng nhất của nó, và giả sử một đường đi $P'$ từ $u$ tới $v$ trong $G$ có $\max P' < w(e)$. Bỏ $e$ thì $T$ tách thành một phần chứa $u$ và một phần chứa $v$, nên $P'$ có một cạnh $f$ nối hai phần đó, với $w(f) < w(e)$. Khi đó $T - e + f$ nhẹ hơn $T$, mâu thuẫn.
2. Cho $T$ là một cây khung nhỏ nhất có cạnh nặng nhất $e$, và cho $B$ là một cây khung bất kỳ. Bỏ $e$ thì $T$ tách thành hai phần, và $B$ có một cạnh $f$ nối hai phần đó. Nếu $w(f) < w(e)$ thì $T - e + f$ sẽ nhẹ hơn $T$. Vậy cạnh nặng nhất của $B$ nặng ít nhất $w(e)$, và $T$ là một cây khung có nút cổ chai nhỏ nhất. Để có một ví dụ, lấy tam giác có các trọng số $w(ab) = 1$ và $w(bc) = w(ca) = 2$. Cây $\{bc, ca\}$ có nút cổ chai 2, bằng nút cổ chai của mỗi cây khung nhỏ nhất, nhưng có trọng số 4 thay vì 3.
:::

::: solution exr:tree-rooted-labelled
1. Mỗi cây trong $n^{n-2}$ cây có $n$ cách chọn gốc, nên có $n \cdot n^{n-2} = n^{n-1}$ cây có gốc.
2. Ánh xạ ngược bỏ đỉnh 0 và lấy các đỉnh kề của nó làm gốc. Vậy các rừng có gốc trên $\{1, \dots, n\}$ tương ứng với các cây trên $\{0, \dots, n\}$, và theo @thm:cayley-formula có $(n+1)^{n-1}$ rừng như vậy.
3. Một rừng có $k$ thành phần liên thông cho một cây trong đó 0 có bậc $k$. Phần 3 của @exr:tree-degree-sequence với $n + 1$ đỉnh cho $\binom{n-1}{k-1} n^{n-k}$.
:::

::: solution exr:tree-pruefer-compute
1. Các từ luôn được trả lại đúng, như chứng minh của @thm:cayley-formula nói.
2. Với một lần chạy 2000 cây, các giá trị trung bình là $4.31$, $37.47$ và $368.24$ với $n = 10, 100, 1000$.
3. Một đỉnh $v$ là một lá đúng khi nó vắng mặt trong mã. Mỗi chỗ của một từ ngẫu nhiên khác $v$ với xác suất $1 - 1/n$, một cách độc lập, nên $v$ là một lá với xác suất $(1 - 1/n)^{n-2}$. Theo tính tuyến tính, kỳ vọng của số lá là $n (1 - 1/n)^{n-2}$: $4.30$, $37.35$ và $368.43$. Vì $(1 - 1/n)^{n} \to 1/e$ nên khoảng $n/e$ đỉnh là lá, tức là $3.68$, $36.79$ và $367.88$.
:::

::: solution exr:tree-kirchhoff-cayley
1. Trong $K_n$ mỗi đỉnh có bậc $n - 1$ và mỗi hai đỉnh đều kề nhau. Sau khi xóa một hàng và cột cùng chỉ số, ma trận cấp $n - 1$ có $n - 1$ trên đường chéo và $-1$ ở các vị trí khác, tức là $n I - J$.
2. Ma trận $J$ cấp $n - 1$ có hạng 1. Nó có giá trị riêng $n - 1$ ứng với vectơ gồm toàn số 1, và giá trị riêng 0 ứng với $n - 2$ vectơ độc lập có tổng các thành phần bằng 0. Vậy $n I - J$ có giá trị riêng 1 một lần và $n$ với bội $n - 2$, và định thức của nó là tích $n^{n-2}$.
3. Bỏ cạnh $12$ và dùng hàng và cột của đỉnh $n$. Ma trận là $M = n I - J - x x^{\mathsf T}$ với $x = e_1 - e_2$. Vectơ $x$ có tổng các thành phần bằng 0, nên $M x = (n - 2) x$. Vectơ gồm toàn số 1 $\mathbf 1$ trực giao với $x$, nên $M \mathbf 1 = \mathbf 1$. Trên các vectơ trực giao với cả hai vectơ này, $M$ tác động như $n I$. Vậy $\det M = (n - 2) \cdot 1 \cdot n^{n-3}$. Với $n = 4$ giá trị này là $8$, như trong @ex:tree-count-small.
:::
