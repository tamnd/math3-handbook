---
title: "Nhóm bắc cầu bội"
source: content/A15-finite-group-theory/01-permutation-groups/07-prim-multiple.md
source_hash: "2d3a2209"
translator: agent
reviewed_by: ""
---

Hai cách tráo mười hai lá bài đưa năm lá bất kỳ đến năm vị trí bất kỳ, và chỉ theo một cách. Trong mục này ta đếm xem một nhóm có thể di chuyển tùy ý bao nhiêu điểm.

## Di chuyển nhiều điểm

::: definition def:prim-multiply-transitive (k-bắc cầu và k-bắc cầu chính xác) {lean="none: Mathlib có các tác động tiền bắc cầu bội, và liên kết chưa được tạo"}
Cho $G$ tác động lên $X$ với $|X| = n$, và cho $1 \le k \le n$. Tác động là *$k$-bắc cầu* nếu với hai dãy bất kỳ $(x_1, \dots, x_k)$ và $(y_1, \dots, y_k)$ gồm các điểm khác nhau, có một $g \in G$ sao cho $gx_i = y_i$ với mọi $i$. Nó là một **tác động k-bắc cầu chính xác** nếu luôn có đúng một $g$ như thế. Một **tác động bắc cầu bội** là một tác động $k$-bắc cầu với một $k \ge 2$ nào đó.
:::

Vậy 1-bắc cầu có nghĩa là bắc cầu, và 1-bắc cầu chính xác có nghĩa là chính quy. Một tác động $k$-bắc cầu cũng $j$-bắc cầu với mọi $j \le k$. Ta thường kiểm tra tính chất này theo từng điểm một.

::: lemma lem:prim-one-point-more (Từng điểm một) {lean="none: Mathlib có điều này cho nhóm con ổn định của một điểm, và liên kết chưa được tạo"}
Cho $1 \le j < k \le n$, và cho $G$ tác động lên một tập $X$ gồm $n$ điểm.

1. Cho $Y$ là một tập gồm $j$ điểm. Tác động là $k$-bắc cầu khi và chỉ khi nó $j$-bắc cầu và $G_{(Y)}$ là $(k - j)$-bắc cầu trên $X \setminus Y$.
2. Nếu tác động là $k$-bắc cầu, thì $|G|$ là một bội của $n(n - 1) \cdots (n - k + 1)$. Một tác động $k$-bắc cầu trung thành là $k$-bắc cầu chính xác khi và chỉ khi $|G|$ bằng số này.
:::

::: proof
Với phần 1, cố định một thứ tự $(y_1, \dots, y_j)$ của $Y$. Nếu tác động là $k$-bắc cầu, hãy xét các dãy $k$ điểm bắt đầu bằng $y_1, \dots, y_j$. Một phần tử gửi một dãy như thế tới một dãy khác như thế nằm trong $G_{(Y)}$, nên $G_{(Y)}$ là $(k - j)$-bắc cầu trên phần còn lại. Ngược lại, cho $(x_1, \dots, x_k)$ là một dãy bất kỳ gồm các điểm khác nhau. Do tính $j$-bắc cầu, có một $g$ gửi $j$ điểm đầu của dãy tới $y_1, \dots, y_j$. Khi đó một phần tử của $G_{(Y)}$ gửi $k - j$ ảnh còn lại tới các điểm tùy ý cho trước nằm ngoài $Y$. Vậy mọi dãy chuyển được tới một dãy cố định, và do đó tới mọi dãy khác.

Với phần 2, $G$ tác động bắc cầu lên $n(n - 1) \cdots (n - k + 1)$ dãy gồm $k$ điểm khác nhau. Theo định lý quỹ đạo-nhóm con ổn định, số này chia hết $|G|$. Thương là cấp của nhóm con ổn định của một dãy. Tác động lên các dãy là chính quy khi và chỉ khi cấp này bằng 1.
:::

Nhóm $S_n$ là $n$-bắc cầu chính xác trên $n$ điểm. Nó cũng $(n - 1)$-bắc cầu chính xác, vì ảnh của điểm cuối cùng không còn lựa chọn nào. Nhóm $A_n$ với $n \ge 3$ là $(n - 2)$-bắc cầu chính xác. Trong hai hoán vị của $n$ điểm gửi $n - 2$ điểm cho trước tới các ảnh cho trước, một là hoán vị chẵn và một là hoán vị lẻ. Theo Mục 1.1, nhóm của hai cách tráo $r$ và $s$ là 5-bắc cầu chính xác trên 12 điểm.

Đây là những đòi hỏi mạnh, và các ví dụ rất hiếm. Vào thập niên 1870, Jordan chứng minh rằng với $k \ge 4$, một nhóm $k$-bắc cầu chính xác là $S_k$, $S_{k+1}$ hoặc $A_{k+2}$, hoặc $k = 4$ và $n = 11$, hoặc $k = 5$ và $n = 12$ [@dixon1996, Chapter 7]. Định lý phân loại các nhóm đơn hữu hạn cho ta nhiều hơn: một nhóm 6-bắc cầu trên $n$ điểm chứa $A_n$ [@dixon1996, Chapter 7]. Người ta chưa biết chứng minh nào không dùng định lý phân loại. Cả hai kết quả chỉ được phát biểu ở đây, và ta không dùng chúng. @exr:prim-sharply-four bàn về bước đầu tiên của định lý Jordan.

## Các ánh xạ phân tuyến tính

Với $k = 3$, có một họ vô hạn. Cho $\mathbb{F}_q$ là trường có $q$ phần tử, trong đó $q$ là một lũy thừa của một số nguyên tố. Không gian $\mathbb{F}_q^2$ có $q^2 - 1$ vectơ khác không, và mỗi đường thẳng qua 0 chứa $q - 1$ vectơ trong số đó. Vậy có $q + 1$ đường thẳng qua 0. Tập các đường thẳng này là *đường thẳng xạ ảnh* trên $\mathbb{F}_q$. Gọi đường thẳng của vectơ $(x, 1)$ là $x \in \mathbb{F}_q$, và gọi đường thẳng của $(1, 0)$ là $\infty$. Một ma trận khả nghịch hoán vị các đường thẳng, theo

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix} \colon \ x \mapsto \frac{ax + b}{cx + d} , \qquad ad - bc \ne 0 .
$$ {#eq:prim-fractional}

Ở đây $x = -d/c$ đi tới $\infty$, và $\infty$ đi tới $a/c$, là $\infty$ khi $c = 0$. Một ma trận giữ cố định mọi đường thẳng khi và chỉ khi nó là một bội của ma trận đơn vị: nếu $(1, 0)$, $(0, 1)$ và $(1, 1)$ đi tới các bội của chính chúng, thì ma trận là ma trận chéo với các phần tử trên đường chéo bằng nhau. Nhóm $\mathrm{PGL}_2(q)$ là nhóm thương của $\mathrm{GL}_2(q)$ theo $q - 1$ ma trận này. Nó tác động trung thành lên $q + 1$ đường thẳng.

::: proposition prop:prim-pgl2 (Một nhóm 3-bắc cầu chính xác) {lean="none: không có trong Mathlib"}
Nhóm $\mathrm{PGL}_2(q)$ là 3-bắc cầu chính xác trên $q + 1$ đường thẳng qua $0$ trong $\mathbb{F}_q^2$. Cấp của nó là $(q + 1)q(q - 1)$.
:::

::: proof
Cho $\ell_1, \ell_2, \ell_3$ là ba đường thẳng khác nhau, và cho $w \in \ell_3$ là một vectơ khác không. Một vectơ khác không của $\ell_1$ và một vectơ khác không của $\ell_2$ tạo thành một cơ sở, nên $w = u_1 + u_2$ với $u_1 \in \ell_1$ và $u_2 \in \ell_2$. Cả $u_1$ và $u_2$ đều khác 0, vì $\ell_3$ khác $\ell_1$ và $\ell_2$. Vậy ba đường thẳng cho một cơ sở $u_1, u_2$ sao cho $u_1 + u_2$ sinh ra đường thẳng thứ ba. Một cách chọn $w$ khác là một bội $tw$, và nó cho cơ sở $tu_1, tu_2$. Vậy cơ sở là duy nhất, sai khác một nhân tử chung.

Cho $\ell_1', \ell_2', \ell_3'$ là ba đường thẳng khác nhau nữa, với cơ sở $u_1', u_2'$. Ánh xạ tuyến tính với $u_i \mapsto u_i'$ gửi $\ell_i$ tới $\ell_i'$ với $i = 1, 2, 3$. Nếu $A$ là một ánh xạ tuyến tính bất kỳ làm được điều này, thì $Au_1, Au_2$ là một cơ sở thuộc loại tương ứng với $\ell_1', \ell_2', \ell_3'$. Vậy $Au_i = tu_i'$ với cùng một nhân tử $t$, và mọi $A$ như vậy cho cùng một phần tử của $\mathrm{PGL}_2(q)$. Cấp được suy ra từ @lem:prim-one-point-more.
:::

Với $q$ nhỏ, ta gặp lại các nhóm đã biết. Với $q = 2$ và $q = 3$, các cấp là 6 và 24, nên $\mathrm{PGL}_2(2) \cong S_3$ và $\mathrm{PGL}_2(3) \cong S_4$. Nhóm $\mathrm{PGL}_2(4)$ có 60 phần tử và tác động trung thành lên 5 điểm. Nó có chỉ số 2 trong $S_5$, nên nó là $A_5$ theo @cor:alt-normal-sn. Nhóm mới đầu tiên là $\mathrm{PGL}_2(5)$.

::: example ex:prim-pgl-five (Sáu điểm và 120 phần tử)
Nhóm $\mathrm{PGL}_2(5)$ tác động lên $0, 1, 2, 3, 4, \infty$ và có $6 \cdot 5 \cdot 4 = 120$ phần tử. Ta tìm phần tử có $0 \mapsto 1$, $1 \mapsto 3$ và $\infty \mapsto 0$. Vì $\infty$ đi tới $0$, ánh xạ có dạng $x \mapsto b/(cx + d)$, và ta có thể lấy $b = 1$. Từ $0 \mapsto 1$ ta được $d = 1$, và từ $1 \mapsto 3$ ta được $c + 1 = 1/3 = 2$. Vậy ánh xạ là $x \mapsto 1/(x + 1)$. Bây giờ các ảnh khác bị xác định hoàn toàn: $2 \mapsto 2$, $3 \mapsto 4$ và $4 \mapsto \infty$, xem @fig:prim-projective-line.

Ánh xạ $x \mapsto x + 1$ là một 5-chu trình giữ cố định $\infty$. Ánh xạ $x \mapsto 2x$ là một 4-chu trình giữ cố định $0$ và $\infty$. Không phần tử nào khác 1 giữ cố định ba điểm. Nói riêng, nhóm không chứa chuyển vị nào và không chứa 3-chu trình nào. Theo cấp của nó, nhóm có chỉ số 6 trong $S_6$. Nó không phải là một trong sáu nhóm con ổn định của các điểm, vì nó bắc cầu. @exr:prim-s5-in-s6 chứng minh rằng nó đẳng cấu với $S_5$.
:::

::: figure fig:prim-projective-line {fig=a15-prim-projective-line width=0.85}
Đường thẳng xạ ảnh trên $\mathbb{F}_5$ với sáu điểm của nó, và phần tử $x \mapsto 1/(x + 1)$ của $\mathrm{PGL}_2(5)$. Ba mũi tên nét liền vẽ các ảnh $0 \mapsto 1$, $1 \mapsto 3$ và $\infty \mapsto 0$ mà ta chọn. Chúng xác định ánh xạ. Các mũi tên nét đứt và khuyên nét đứt tại 2 vẽ ba ảnh còn lại.
:::

::: example ex:prim-shuffles-pgl (Sáu cặp của hai cách tráo hoàn hảo)
Hai cách tráo hoàn hảo $o$ và $i$ của @eq:prim-perfect-shuffles hoán vị sáu cặp $\{t, 11 - t\}$ với $0 \le t \le 5$. Từ các công thức, $o$ giữ cố định cặp của $0$ và chuyển các cặp khác theo chu trình $1 \to 2 \to 4 \to 3 \to 5 \to 1$. Cách tráo $i$ chuyển các cặp theo chu trình $0 \to 1 \to 3 \to 4 \to 2 \to 5 \to 0$. Hãy đặt tên mới $\infty$ cho cặp của 0, và đặt các tên $0, 1, 2, 3, 4$ cho các cặp của $1, 2, 4, 3, 5$. Khi đó $o$ trở thành $x \mapsto x + 1$. Theo các tên mới, $i$ là $\infty \to 0 \to 3 \to 2 \to 1 \to 4 \to \infty$, và đây là $x \mapsto 3/(x + 1)$. Vậy nhóm trên sáu cặp nằm trong $\mathrm{PGL}_2(5)$. Chương trình cho thấy nó có 120 phần tử, nên nó là cả $\mathrm{PGL}_2(5)$.
:::

## Nhóm con chuẩn tắc chính quy

Một nhóm 2-bắc cầu là nguyên thủy theo @prop:prim-two-transitive. Vậy mỗi nhóm con chuẩn tắc tối tiểu của nó thuộc một trong các loại ở @thm:prim-two-minimal. Nếu nhóm con ấy chính quy, thì tính bắc cầu cao để lại rất ít khả năng.

::: theorem thm:prim-regular-normal (Nhóm con chuẩn tắc chính quy) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hoán vị $k$-bắc cầu trên $X$ với $k \ge 2$, và cho $N$ là một nhóm con chuẩn tắc chính quy của $G$.

1. $N$ là một $p$-nhóm abel sơ cấp với một số nguyên tố $p$.
2. Nếu $k \ge 3$, thì $p = 2$ hoặc $|N| = 3$.
3. Nếu $k \ge 4$, thì $|X| = 4$ và $G = \operatorname{Sym}(X) \cong S_4$.
:::

::: proof
Cố định một điểm $x$ và đặt tên $u \in N$ cho điểm $ux$. Như trong chứng minh của @thm:prim-affine, một phần tử $g \in G_x$ gửi $ux$ tới $(gug^{-1})x$. Vậy theo các tên mới, $G_x$ tác động lên $N$ bằng các tự đẳng cấu. Theo @lem:prim-one-point-more, nó là $(k - 1)$-bắc cầu trên tập $N \setminus \{1\}$. Một tự đẳng cấu bảo toàn các đẳng thức, và từ đó ta có các hạn chế.

Với phần 1, với hai phần tử bất kỳ của $N \setminus \{1\}$, có một tự đẳng cấu biến phần tử này thành phần tử kia, nên chúng có cùng cấp. Cấp này là một số nguyên tố $p$, vì một phần tử có cấp là hợp số thì có một lũy thừa khác 1 với cấp nhỏ hơn. Vậy $N$ là một $p$-nhóm, và $Z(N) \ne 1$ theo @prop:act-p-group-center. Tâm là nhóm con đặc trưng, nên khi chứa một phần tử của $N \setminus \{1\}$ thì nó chứa mọi phần tử của tập đó. Do đó $N$ abel.

Với phần 2, cho $u \ne 1$ và $p \ne 2$. Khi đó $u^{-1} \ne u$. Một phần tử của $G_x$ giữ cố định $u$ thì cũng giữ cố định $u^{-1}$. Nhưng nhóm con ổn định của $u$ trong $G_x$ bắc cầu trên $N \setminus \{1, u\}$. Vậy tập này là $\{u^{-1}\}$, và $|N| = 3$.

Với phần 3, $|N| = |X| \ge 4$, nên $p = 2$ theo phần 2. Cho $u \ne v$ nằm trong $N \setminus \{1\}$. Một phần tử của $G_x$ giữ cố định $u$ và $v$ thì cũng giữ cố định $uv$, và $uv$ khác cả $1, u, v$. Nhóm con ổn định của $u$ và $v$ trong $G_x$ bắc cầu trên $N \setminus \{1, u, v\}$. Vậy tập này là $\{uv\}$, và $|X| = 4$. Một nhóm 4-bắc cầu trên 4 điểm là cả nhóm đối xứng.
:::

Mọi trường hợp đều xảy ra. Các ánh xạ afin $x \mapsto ax + b$ của $\mathbb{F}_q$ với $a \ne 0$ tạo thành một nhóm 2-bắc cầu chính xác, và các phép tịnh tiến là nhóm con chuẩn tắc chính quy. Nhóm $\mathrm{AGL}(V)$ của một không gian trên $\mathbb{F}_2$ có số chiều ít nhất 2 là 3-bắc cầu (@exr:prim-agl-two). Ngoại lệ $|N| = 3$ là $S_3$ trên ba điểm.

## Một phép kiểm tra cho nhóm đơn

Nếu một nhóm không có nhóm con chuẩn tắc chính quy, thì chỉ cần nhóm con ổn định của một điểm là nhóm đơn, cả nhóm cũng là nhóm đơn.

::: proposition prop:prim-simple-stabilizer (Nhóm con ổn định là nhóm đơn) {lean="none: không có trong Mathlib ở dạng này"}
Cho $G$ là một nhóm hoán vị nguyên thủy trên $X$ không có nhóm con chuẩn tắc chính quy. Nếu $G_x$ là nhóm đơn với một điểm $x$ nào đó, thì $G$ là nhóm đơn.
:::

::: proof
Cho $N \ne 1$ là một nhóm con chuẩn tắc của $G$. Theo @thm:prim-normal-transitive nó bắc cầu, nên $G = NG_x$ theo @lem:prim-transitive. Nhóm $N \cap G_x$ chuẩn tắc trong $G_x$. Nếu nó là 1, thì $N$ chính quy, và điều này đã bị loại trừ. Vậy nó là $G_x$, và khi đó $G_x \le N$ và $G = NG_x = N$.
:::

::: example ex:prim-an-simple (Trở lại các nhóm thay phiên)
Giả sử ta biết $A_5$ là nhóm đơn (@thm:alt-a5-simple). Nhóm $A_6$ là 4-bắc cầu trên 6 điểm, và nhóm con ổn định của một điểm là $A_5$. Theo @thm:prim-regular-normal, một nhóm 4-bắc cầu có một nhóm con chuẩn tắc chính quy thì có bậc 4. Vậy $A_6$ không có nhóm con nào như thế, và nó là nhóm đơn. Cũng như vậy, $A_7$ là nhóm đơn vì $A_6$ là nhóm đơn, và cứ thế với mọi $n \ge 6$. Đây là một chứng minh thứ hai của @thm:alt-an-simple. Bước từ $A_4$ lên $A_5$ không làm được, vì $A_4$ không phải là nhóm đơn.
:::

::: check chk:prim-multiple
1. Có bao nhiêu phần tử của $\mathrm{PGL}_2(7)$ không giữ cố định điểm nào, giữ cố định đúng một điểm, đúng hai điểm trong tám điểm của đường thẳng xạ ảnh? Hãy dùng việc nhóm là 3-bắc cầu chính xác, và việc các phần tử chỉ có một điểm bất động là các liên hợp của $x \mapsto x + b$ với $b \ne 0$.
2. Tìm phần tử của $\mathrm{PGL}_2(5)$ đổi chỗ $0$ và $\infty$ và giữ cố định $1$.
3. Một nhóm 4-bắc cầu bậc 9 có thể có một nhóm con chuẩn tắc cấp 9 không?
:::
