---
title: "Tiên đề chọn và luật bài trung"
source: content/F10-topos-theory/06-internal-logic/09-intl-choice.md
source_hash: "e4323dfd"
translator: agent
reviewed_by: ""
---

Trong lý thuyết tập hợp với logic cổ điển, luật bài trung là một phần của logic, còn tiên đề chọn là một tiên đề thêm vào. Trong một topos, tiên đề chọn kéo theo luật bài trung. Đây là **định lý Diaconescu về tiên đề chọn**, và chứng minh của nó ngắn trong ngôn ngữ nội tại.

## Hai dạng của tiên đề chọn

::: definition def:intl-choice (Tiên đề chọn ngoại tại và nội tại) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos.

1. $\mathcal{E}$ thỏa mãn **tiên đề chọn ngoại tại** nếu mỗi toàn cấu $e \colon X \twoheadrightarrow Y$ có một nghịch đảo phải, tức là một mũi tên $s \colon Y \to X$ với $e s = 1_Y$.
2. $\mathcal{E}$ thỏa mãn **tiên đề chọn nội tại** nếu với mỗi vật $A$ và mỗi toàn cấu $e \colon X \twoheadrightarrow Y$, mũi tên $e^A \colon X^A \to Y^A$ là một toàn cấu.
:::

Hai mũi tên $s, s' \colon T \to Y^A$ bằng nhau khi các chuyển vị $T \times A \to Y$ của chúng bằng nhau. Vậy dãy suy diễn $\forall a \, (\operatorname{ev}(s, a) = \operatorname{ev}(s', a)) \vdash_{s, s'} s = s'$ đúng, và theo phần 2 của @prop:intl-mono-epi, tiên đề nội tại nói rằng câu sau là hằng đúng:
$$ \forall h \colon Y^A \;\, \exists s \colon X^A \;\, \forall a \colon A \;\; e(\operatorname{ev}(s, a)) = \operatorname{ev}(h, a) . $$
Nói bằng lời: nếu mỗi $y$ có một tạo ảnh, thì mỗi họ các $y$ có một họ các tạo ảnh.

*Tiên đề chọn đếm được* là tiên đề chọn nội tại chỉ cho vật $A = N$. Nó có hệ quả sau: cho $R \rightarrowtail N \times X$ là một quan hệ mà $\forall n \, \exists x \, R(n, x)$ là hằng đúng. Khi đó phép chiếu $e \colon R \to N$ là một toàn cấu. Câu ở trên, với $h$ là tên của $1_N$, cho câu hằng đúng $\exists s \colon R^N \; \forall n \, ( e(\operatorname{ev}(s, n)) = n )$. Cho $f(n)$ là thành phần thứ hai của $\operatorname{ev}(s, n)$. Khi đó $\exists f \colon X^N \; \forall n \, R(n, f(n))$ là hằng đúng.

Cùng lập luận đó dùng được với một tham số $p \colon P$. Cho $R \rightarrowtail P \times N \times X$ là một quan hệ mà $\forall p \, \forall n \, \exists x \, R(p, n, x)$ là hằng đúng. Lấy toàn cấu $e \colon R \to P \times N$, và cho $h$ là tên của $n \mapsto (p, n)$ trong ngữ cảnh $p$. Điều này chỉ ra rằng $\forall p \, \exists f \colon X^N \; \forall n \, R(p, n, f(n))$ là hằng đúng.

Dạng ngoại tại cho dạng nội tại. Một nghịch đảo phải $s$ của $e$ cho nghịch đảo phải $s^A$ của $e^A$, và một mũi tên có nghịch đảo phải là một toàn cấu. Chiều ngược lại không đúng, như các ví dụ dưới đây cho thấy.

## Định lý Diaconescu

Cho $2 = 1 + 1$, với hai điểm $0$ và $1$. Vì các tổng là rời và hai phép nhúng phủ $2$ (@prop:etop-exactness), các dãy suy diễn $\top \vdash_{x \colon 2} x = 0 \vee x = 1$ và $0 = 1 \vdash \bot$ đúng. Cho $I \rightarrowtail P2$, với phép bao hàm $i$, là nghĩa của $\exists x \, (x \in u)$ trong ngữ cảnh $u \colon P2$, và cho $M \rightarrowtail I \times 2$ là nghĩa của $x \in i(v)$ trong ngữ cảnh $v \colon I, x \colon 2$. Phép chiếu $e \colon M \to I$ là một toàn cấu, vì ảnh của nó là nghĩa của $\exists x \, (x \in i(v))$, tức là toàn bộ $I$.

::: theorem thm:intl-diaconescu (Định lý Diaconescu) {lean="none: chương này không có liên kết với Lean"}
Một topos thỏa mãn tiên đề chọn ngoại tại là topos Boole.
:::

::: proof
*Kế hoạch.* Một cách chọn một phần tử từ mỗi tập con có phần tử của $2$ quyết định mỗi giá trị chân lý $p$. Ta so sánh hai tập con bằng nhau khi và chỉ khi $p$ đúng.

Cho $e$ có một nghịch đảo phải, và cho $s \colon I \to 2$ là hợp thành của nó với phép chiếu $M \to 2$. Khi đó $\top \vdash_v s(v) \in i(v)$ đúng. Làm việc trong ngữ cảnh $p \colon \Omega$, và cho
$$ U_0 = \{ x \colon 2 \mid x = 0 \vee p \} , \qquad U_1 = \{ x \colon 2 \mid x = 1 \vee p \} . $$
Theo @prop:intl-comprehension, $0 \in U_0$ và $1 \in U_1$. Vậy các mũi tên $\Omega \to P2$ của các hạng thức này phân tích qua $I$, bởi các mũi tên $u_0, u_1 \colon \Omega \to I$. Cho $a = s(u_0(p))$ và $b = s(u_1(p))$, cả hai đều có kiểu $2$. Khi đó $a \in U_0$ và $b \in U_1$, tức là $a = 0 \vee p$ và $b = 1 \vee p$. Theo tính phân phối, $p \vee (a = 0 \wedge b = 1)$.

Trong trường hợp thứ nhất, $p \vee \neg p$ được suy ra. Trong trường hợp thứ hai, giả sử $p$. Khi đó $x \in U_0$ và $x \in U_1$ cùng đúng với mỗi $x$, và @prop:intl-comprehension cho $U_0 = U_1$. Vì $i$ là một đơn cấu, phần 1 của @prop:intl-mono-epi cho $u_0(p) = u_1(p)$. Vậy $a = b$, và khi đó $0 = 1$, điều này cho $\bot$. Vậy $\neg p$ đúng, và lại có $p \vee \neg p$.

Vậy $\top \vdash_p p \vee \neg p$ là suy dẫn được từ các dãy suy diễn đúng. Theo @thm:intl-soundness và @prop:intl-excluded-middle, topos là topos Boole.
:::

@fig:intl-diaconescu vẽ hai tập con. Nơi $p$ đúng, chúng như nhau, và các điểm được chọn trùng nhau. Nơi $p$ không đúng, chúng là $\{0\}$ và $\{1\}$, và các điểm được chọn khác nhau.

::: figure fig:intl-diaconescu {fig=f10-intl-diaconescu width=0.9}
Các tập con $U_0$ và $U_1$ của $2 = \{ 0, 1 \}$ trong hai trường hợp. Bên trái: $p$ đúng, và $U_0 = U_1 = \{ 0, 1 \}$. Bên phải: $p$ không đúng, và $U_0 = \{ 0 \}$, $U_1 = \{ 1 \}$. Một hàm chọn lấy một điểm trong mỗi tập. Nếu nó lấy hai điểm khác nhau, thì $p$ không đúng. Chương trình dựng cả hai trường hợp và kiểm tra từng khẳng định của hình vẽ.
:::

Dạng nội tại là đủ.

::: corollary cor:intl-internal-choice (Tiên đề chọn nội tại cho luật bài trung) {lean="none: chương này không có liên kết với Lean"}
Một topos thỏa mãn tiên đề chọn nội tại là topos Boole.
:::

::: proof
Áp dụng tiên đề nội tại cho $e \colon M \twoheadrightarrow I$ với $A = I$, và lấy $h$ là tên của $1_I$, sao cho $\operatorname{ev}(h, v) = v$. Điều này cho câu hằng đúng $\exists t \colon M^I \; \forall v \, ( e(\operatorname{ev}(t, v)) = v )$. Làm việc trong ngữ cảnh $p \colon \Omega, t \colon M^I$ với giả thiết $\forall v \, (e(\operatorname{ev}(t, v)) = v)$. Cho $s(v)$ là thành phần thứ hai của $\operatorname{ev}(t, v)$. Khi đó $s(v) \in i(v)$, và chứng minh của @thm:intl-diaconescu cho $p \vee \neg p$. Biến $t$ không tự do trong $p \vee \neg p$, nên quy tắc 6 và câu hằng đúng cho $\top \vdash_p p \vee \neg p$.
:::

Diaconescu chứng minh kết quả này cho các topos [@diaconescu1975], còn Goodman và Myhill chứng minh nó cho lý thuyết tập hợp trực giác [@goodmanmyhill1978]. Chứng minh trong Mục 7.2 của [@barrwells1985] chẻ ánh xạ thương $1 + 1 \to 1 +_A 1$ thay cho việc dùng hai tập con.

## Tiên đề chọn trong các ví dụ

::: example ex:intl-group-choice (Một topos Boole không có tiên đề chọn ngoại tại)
Cho $G$ là một nhóm có nhiều hơn một phần tử, và lấy các $G$-tập. Topos này là topos Boole (@thm:pshf-boolean). $G$-tập $G$, với $G$ tác động lên chính nó, có một ánh xạ toàn ánh lên tập một điểm $1$. Một nghịch đảo phải sẽ là một điểm của $G$ được mọi $g$ giữ cố định, và không có điểm nào như vậy. Vậy tiên đề chọn ngoại tại không đúng. @exr:intl-group-iac chỉ ra rằng tiên đề chọn nội tại đúng.

Với trường hợp nhỏ nhất, cho $\mathbb{Z} / 2$ tác động lên một cặp điểm bằng cách đổi chỗ chúng. Câu $\exists x \, \top$ là hằng đúng, vì ánh xạ đến $1$ là toàn ánh. Nhưng không có phần tử toàn cục nào, vì không điểm nào được giữ cố định. “Có một $x$” là đúng, và nó không chỉ ra $x$ nào.
:::

::: example ex:intl-countable-choice (Tiên đề chọn đếm được không đúng trên đường thẳng)
Trong $\mathsf{Sh}(\mathbb{R})$, cho $N = L \mathbb{N}$ và $2 = L \{ 0, 1 \}$. Cho $R \subseteq N \times 2$ là bó con gồm các cặp $(n, i)$ các hàm hằng địa phương trên $V$ sao cho với mỗi $t \in V$,
$$ \big( i(t) = 0 \wedge \lvert t \rvert < 1/(n(t) + 1) \big) \vee \big( i(t) = 1 \wedge t \neq 0 \big) . $$
Điều kiện được kiểm tra tại từng điểm, nên $R$ đóng đối với phép hạn chế và phép dán.

*Mỗi $n$ có một phần tử tương ứng.* Như trong chứng minh của @thm:intl-dedekind-reals, chỉ cần lấy một hằng $n$. Các tập mở $V \cap (-1/(n + 1), 1/(n + 1))$ với $i = 0$ và $V \setminus \{ 0 \}$ với $i = 1$ phủ $V$. Vậy $\forall n \, \exists i \, R(n, i)$ là hằng đúng.

*Không có phép chọn gần $0$.* Giả sử $\exists f \colon 2^N \, \forall n \, R(n, f(n))$ đúng tại một tập mở chứa $0$. Khi đó có một tập mở $W \ni 0$ mang một $f$ như vậy. Với mỗi hằng $n$, $f(n)$ là một hàm hằng địa phương trên $W$, nên nó là hằng trên khoảng $W'$ của $W$ chứa $0$. Tại $t = 0$, chỉ trường hợp thứ nhất của điều kiện là có thể xảy ra, nên $f(n) = 0$ trên $W'$. Khi đó $W' \subseteq (-1/(n + 1), 1/(n + 1))$ với mỗi $n$, nên $W' = \{ 0 \}$, mà tập này không mở. Vậy tiên đề chọn đếm được không phải là hằng đúng. Ở đây $\mathsf{Sh}(\mathbb{R})$ không phải là topos Boole, nên @cor:intl-internal-choice đã cho biết rằng tiên đề chọn nội tại đầy đủ không đúng.
:::

::: pitfall
Trong một chứng minh trong ngôn ngữ, “có $x$ với $\phi$, nên cho $x$ là một phần tử như thế” là hợp lệ: đó là quy tắc 6. “Với mỗi $y$ có $x$, nên cho $x = f(y)$ với một hàm $f$” là tiên đề chọn, và nó không phải là một quy tắc. Nó chỉ hợp lệ khi $x$ là duy nhất, theo @thm:intl-unique-choice.
:::

::: check chk:intl-choice
1. Chỉ ra rằng mỗi toàn cấu trong $\mathsf{Set}$ có một nghịch đảo phải, nên $\mathsf{Set}$ thỏa mãn cả hai dạng của tiên đề chọn.
2. Trong chứng minh của @thm:intl-diaconescu, vì sao $U_0$ và $U_1$ có phần tử với mỗi $p$?
3. @ex:intl-group-choice có mâu thuẫn với @thm:intl-diaconescu không?
:::
