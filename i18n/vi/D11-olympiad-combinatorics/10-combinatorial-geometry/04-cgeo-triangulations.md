---
title: Đa giác và phép tam giác phân
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/04-cgeo-triangulations.md
source_hash: "d52ce75b"
translator: agent
reviewed_by: ""
---

Một đa giác là một đường gấp khúc khép kín gồm các đoạn thẳng, gọi là các cạnh, sao cho hai cạnh chỉ gặp nhau khi chúng kề nhau, và khi đó chỉ gặp nhau tại đỉnh chung. Theo định lý đường cong Jordan cho đa giác (@thm:col-jordan), một đa giác có một phần trong và một phần ngoài. Một đường chéo của một đa giác là một đoạn thẳng nối hai đỉnh nằm bên trong đa giác, trừ hai đầu mút của nó. Đa giác lồi là trường hợp dễ: ở đó mọi đoạn thẳng nối hai đỉnh không kề nhau đều là một đường chéo. Trong trường hợp tổng quát, nhiều đoạn thẳng như vậy đi ra ngoài đa giác.

## Mọi đa giác đều có một đường chéo

::: lemma lem:cgeo-diagonal (Đường chéo tồn tại)
Mọi đa giác có $n \ge 4$ đỉnh đều có một đường chéo.
:::

::: proof
Cho $v$ là đỉnh có tọa độ $x$ nhỏ nhất, và có tọa độ $y$ nhỏ nhất trong số những đỉnh đó. Toàn bộ đa giác nằm bên phải đường thẳng đứng qua $v$ hoặc nằm trên nó, nên góc của đa giác tại $v$ nhỏ hơn $180°$. Cho $u$ và $w$ là hai đỉnh kề của $v$. Ở gần $v$, tam giác $uvw$ nằm bên trong đa giác.

Nếu không có đỉnh nào khác $u$, $v$, $w$ nằm trong tam giác $uvw$, thì không có cạnh nào đi vào được tam giác mà không kết thúc trong nó, và $uw$ là một đường chéo. Ngược lại, trong các đỉnh nằm trong tam giác, lấy một đỉnh $x$ ở xa đường thẳng $uw$ nhất có thể. Đường thẳng qua $x$ song song với $uw$ cắt ra một tam giác nhỏ hơn tại $v$, và không có đỉnh nào nằm hẳn bên trong nó. Một cạnh gặp đoạn thẳng $vx$ tại một điểm khác $x$ sẽ phải đi vào tam giác nhỏ này qua đường thẳng song song và kết thúc tại một đỉnh nằm hẳn bên trong nó. Không có đỉnh nào như vậy. Vậy $vx$ không gặp cạnh nào, nó bắt đầu đi vào phần trong tại $v$, và nó là một đường chéo.
:::

@fig:cgeo-diagonal cho thấy cả hai trường hợp. Lưu ý rằng $uw$ không phải là một đường chéo trong trường hợp thứ hai, nên cách chọn $x$ là quan trọng.

::: figure fig:cgeo-diagonal {fig=d11-cgeo-diagonal}
Trong cả hai đa giác, $v$ là đỉnh ở bên trái nhất và $u$, $w$ là hai đỉnh kề của nó. Trái: tam giác $uvw$ không chứa đỉnh nào khác, và $uw$ là một đường chéo. Phải: bốn đỉnh nằm trong tam giác $uvw$, và đoạn thẳng $uw$ đi ra ngoài đa giác. Đỉnh $x$ ở xa đường thẳng $uw$ nhất, và $vx$ là một đường chéo.
:::

Một phép tam giác phân của một đa giác là một tập các đường chéo, không có hai đường nào gặp nhau trừ tại các đầu mút, cắt đa giác thành các tam giác.

::: theorem thm:cgeo-triangulation (Phép tam giác phân)
Mọi đa giác có $n \ge 3$ đỉnh đều có một phép tam giác phân. Mọi phép tam giác phân của nó dùng $n - 3$ đường chéo và có $n - 2$ tam giác.
:::

::: proof
Ta dùng quy nạp theo $n$. Một tam giác không cần đường chéo nào. Với $n \ge 4$, một đường chéo từ @lem:cgeo-diagonal cắt đa giác thành hai đa giác có $n_1$ và $n_2$ đỉnh, trong đó $n_1, n_2 < n$ và $n_1 + n_2 = n + 2$, vì hai đầu mút của đường chéo thuộc cả hai đa giác. Tam giác phân cả hai phần theo giả thiết quy nạp.

Về các số đếm, lấy một phép tam giác phân bất kỳ với $n \ge 4$; nó có ít nhất một đường chéo, và đường chéo này tách nó thành các phép tam giác phân của hai phần. Theo quy nạp, số đường chéo là $(n_1 - 3) + (n_2 - 3) + 1 = n - 3$, và số tam giác là $(n_1 - 2) + (n_2 - 2) = n - 2$.
:::

Các góc của $n - 2$ tam giác lấp đầy các góc của đa giác, nên tổng các góc của một đa giác có $n$ đỉnh bằng $(n - 2) \cdot 180°$.

## Ba màu và phòng tranh

Năm 1973, V. Klee hỏi cần bao nhiêu người canh để trông một phòng tranh có sàn là một đa giác có $n$ đỉnh. Một người canh đứng tại một điểm và nhìn thấy mọi điểm mà đoạn thẳng từ người canh tới được mà không ra khỏi đa giác. Chvátal trả lời câu hỏi này hai năm sau [@chvatal1975], và Fisk tìm ra chứng minh dưới đây [@fisk1978].

::: lemma lem:cgeo-three-colours (Ba màu cho một phép tam giác phân)
Các đỉnh của một đa giác đã được tam giác phân có thể được tô bằng ba màu sao cho mọi tam giác có một đỉnh mỗi màu.
:::

::: proof
Ta dùng quy nạp theo số đỉnh. Với một tam giác, tô ba đỉnh của nó bằng ba màu. Ngược lại, lấy một đường chéo của phép tam giác phân. Nó tách đa giác thành hai đa giác đã được tam giác phân có ít đỉnh hơn. Tô màu mỗi phần theo giả thiết quy nạp. Trong mỗi phần, hai đầu mút của đường chéo có màu khác nhau, vì chúng nằm trong một tam giác chung. Đổi tên các màu của phần thứ hai sao cho hai đầu mút nhận cùng các màu như trong phần thứ nhất. Khi đó các cách tô màu khớp nhau trên các đỉnh chung, và mọi tam giác có ba màu.
:::

::: theorem thm:cgeo-art-gallery (Định lý phòng tranh)
Mọi đa giác có $n \ge 3$ đỉnh đều có thể được trông bởi $\lfloor n/3 \rfloor$ người canh. Với mọi $n \ge 3$, có một đa giác có $n$ đỉnh cần $\lfloor n/3 \rfloor$ người canh.
:::

::: proof
Tam giác phân đa giác theo @thm:cgeo-triangulation, và tô màu các đỉnh của nó theo @lem:cgeo-three-colours. Ba lớp màu có tổng cộng $n$ đỉnh, nên lớp nhỏ nhất có nhiều nhất $\lfloor n/3 \rfloor$ đỉnh. Đặt một người canh tại mỗi đỉnh của lớp này. Mọi tam giác đều có một đỉnh màu này, và một người canh tại một đỉnh của một tam giác nhìn thấy toàn bộ tam giác, vì tam giác lồi. Các tam giác phủ đa giác, nên các người canh nhìn thấy toàn bộ đa giác.

Với khẳng định thứ hai, cho $k = \lfloor n/3 \rfloor$ và lấy cái lược của @fig:cgeo-gallery có $k$ răng và $3k$ đỉnh. Đế của nó là một dải mỏng. Một điểm nhìn thấy đầu mút của một răng nằm trong răng đó hoặc trong phần của dải nằm sát bên dưới nó. Với một dải đủ mỏng, các phần này rời nhau đối với các răng khác nhau. Vậy mỗi răng cần một người canh riêng. Với $n = 3k + 1$ hoặc $3k + 2$, uốn cạnh đáy của cái lược một chút tại một hoặc hai điểm để có $n$ đỉnh.
:::

::: figure fig:cgeo-gallery {fig=d11-cgeo-gallery}
Trái: một đa giác có 11 đỉnh, được cắt thành 9 tam giác bởi 8 đường chéo. Các đỉnh mang ba màu, và mọi tam giác có một đỉnh mỗi màu. Lớp màu nhỏ nhất có 3 đỉnh, được khoanh tròn, và các người canh ở đó trông toàn bộ đa giác. Phải: một cái lược có 4 răng và 12 đỉnh, cần 4 người canh.
:::

Chứng minh là một lập luận chuồng bồ câu trên một cách tô màu, như trong Chương 5 và Chương 8: ba lớp chia nhau $n$ đỉnh, nên một lớp có nhiều nhất một phần ba số đỉnh. Cách tô màu làm phần việc hình học.

## Đa giác 2006 cạnh

::: example ex:cgeo-imo2006 (IMO 2006, Bài 2)
Cho $P$ là một đa giác đều 2006 cạnh. Một đường chéo của $P$ được gọi là tốt nếu hai đầu mút của nó chia biên của $P$ thành hai phần, mỗi phần gồm một số lẻ cạnh của $P$. Các cạnh của $P$ cũng được gọi là tốt. Giả sử $P$ được chia thành các tam giác bởi 2003 đường chéo, không có hai đường chéo nào có điểm chung ở bên trong $P$. Tìm số lớn nhất các tam giác cân có hai cạnh tốt có thể xuất hiện trong một cấu hình như vậy.

Đây là Bài 2 của kỳ thi Olympic tổ chức tại Ljubljana [@imo2006]. Câu trả lời là 1003. Ta giải bài toán cho một đa giác đều có $2m$ đỉnh, với câu trả lời là $m$.
:::

Các đỉnh của một đa giác đều $2m$ cạnh nằm trên một đường tròn. Cho một tam giác của phép chia có các đỉnh tại các đỉnh của đa giác. Ba cạnh của nó cắt biên, và với mỗi cạnh ta đếm các cạnh của đa giác trên phần biên không chứa đỉnh thứ ba. Gọi ba số này là các cung $a$, $b$, $c$ của tam giác; khi đó $a + b + c = 2m$.

Một cạnh có cung $a$ tách biên thành hai phần có $a$ và $2m - a$ cạnh, hai số này cùng tính chẵn lẻ. Vậy cạnh là tốt đúng khi $a$ lẻ. Hai cạnh của tam giác bằng nhau đúng khi các cung của chúng bằng nhau, vì các dây cung của một đường tròn bằng nhau khi các cung của chúng bằng nhau, và $a = 2m - b$ sẽ buộc $c = 0$. Vì $a + b + c$ chẵn, hoặc không có cung nào lẻ hoặc có đúng hai cung lẻ. Vậy một tam giác là cân có hai cạnh tốt, mà ta gọi là cân tốt, đúng khi hai cung của nó bằng nhau và lẻ. Khi đó cung thứ ba chẵn.

::: lemma lem:cgeo-iso-region (Cận cho một miền)
Cho $AB$ là một cạnh hoặc một đường chéo của phép chia, và cho $L$ là một trong hai phần của biên giữa $A$ và $B$, có $s$ cạnh, trong đó $s \le m$. Khi đó có nhiều nhất $s/2$ tam giác cân tốt của phép chia nằm trong miền giữa $AB$ và $L$.
:::

::: proof
Ta dùng quy nạp theo $s$. Nếu $s = 1$, thì $AB$ là một cạnh và miền không chứa tam giác nào. Cho $s \ge 2$. Tam giác của phép chia nằm trên $AB$ bên trong miền có đỉnh thứ ba $C$ nằm trên $L$. Cho $a$ và $b$ là số cạnh của $L$ từ $A$ đến $C$ và từ $C$ đến $B$, nên $a + b = s$ và $a, b \ge 1$. Các tam giác khác trong miền nằm trong các miền của $AC$ và của $CB$, và theo giả thiết quy nạp, các miền này chứa nhiều nhất $\lfloor a/2 \rfloor$ và $\lfloor b/2 \rfloor$ tam giác cân tốt.

Các cung của $ABC$ là $a$, $b$ và $2m - s$, và $2m - s \ge m \ge s > a, b$. Nếu $ABC$ là cân tốt, hai cung lẻ bằng nhau của nó phải là $a$ và $b$. Khi đó tổng nhiều nhất là $\frac{a-1}{2} + \frac{b-1}{2} + 1 = \frac{s}{2}$. Nếu $ABC$ không cân tốt, tổng nhiều nhất là $\frac{a}{2} + \frac{b}{2} = \frac{s}{2}$.
:::

::: proposition prop:cgeo-isosceles (Đa giác 2006 cạnh)
Trong mọi phép chia một đa giác đều $2m$ cạnh thành các tam giác bởi $2m - 3$ đường chéo không cắt nhau, có nhiều nhất $m$ tam giác cân tốt, và có một phép chia có đúng $m$ tam giác như vậy.
:::

::: proof
Cho $O$ là tâm của đa giác. Nếu $O$ nằm trên một đường chéo của phép chia, đường chéo này tách biên thành hai phần, mỗi phần có $m$ cạnh, và @lem:cgeo-iso-region cho nhiều nhất $\frac{m}{2} + \frac{m}{2} = m$ tam giác cân tốt.

Ngược lại, $O$ nằm bên trong một tam giác $ABC$ của phép chia có các cung $a$, $b$, $c$. Một tam giác nội tiếp đường tròn chứa tâm chỉ khi mỗi cung của nó nhỏ hơn nửa đường tròn, nên $a, b, c < m$. Bổ đề áp dụng được cho ba miền nằm ngoài các cạnh của $ABC$. Nếu $ABC$ là cân tốt, chẳng hạn với $a = b$ lẻ và $c$ chẵn, tổng nhiều nhất là $\frac{a-1}{2} + \frac{b-1}{2} + \frac{c}{2} + 1 = m$. Nếu không, tổng nhiều nhất là $\frac{a + b + c}{2} = m$.

Về ví dụ, đánh số các đỉnh $P_0, P_1, \dots, P_{2m-1}$ vòng quanh đa giác. $m$ đường chéo $P_{2i} P_{2i+2}$, với chỉ số lấy theo modulo $2m$, cắt ra $m$ tam giác $P_{2i} P_{2i+1} P_{2i+2}$ có các cung 1, 1 và $2m - 2$; mỗi tam giác đều cân tốt. Phần còn lại là đa giác $m$ cạnh $P_0 P_2 \dots P_{2m-2}$, được tam giác phân bởi thêm $m - 3$ đường chéo. Tổng cộng cách này dùng $2m - 3$ đường chéo, như bài toán đòi hỏi, và @fig:cgeo-2006 cho thấy nó với $m = 6$.
:::

::: figure fig:cgeo-2006 {fig=d11-cgeo-2006}
Trái: một đa giác đều 12 cạnh được chia bởi 9 đường chéo. Sáu tam giác tô đậm là cân tốt, nên cận $m = 6$ đạt được. Phải: bước của @lem:cgeo-iso-region. Đường chéo $AB$ cắt ra một phần có 6 cạnh, và tam giác $ABC$ có các cung $a = b = 3$ trên phần này, nên $AC = CB$ và cả hai đều tốt.
:::

Chương trình vẽ hình cũng kiểm tra cận bằng máy tính: với $m = 2, \dots, 9$, một quy hoạch động trên mọi phép chia của đa giác đều $2m$ cạnh tìm số lớn nhất các tam giác cân tốt, và mỗi lần nó đều bằng $m$.

::: check chk:cgeo-triangulations
1. Một phép tam giác phân của một đa giác có 10 đỉnh có bao nhiêu đường chéo và bao nhiêu tam giác?
2. Một ngũ giác lồi có bao nhiêu phép tam giác phân?
3. Một lục giác lồi $v_1 \dots v_6$ được tam giác phân bởi các đường chéo $v_1 v_3$, $v_1 v_4$ và $v_1 v_5$. Tô màu nó theo @lem:cgeo-three-colours. Ba lớp lớn bao nhiêu, và người canh nên đứng ở đâu?
4. Trong một đa giác đều 12 cạnh, những tam giác nào trong số tam giác có các cung $3, 3, 6$, tam giác có các cung $2, 2, 8$ và tam giác có các cung $1, 5, 6$ là cân tốt?
:::
