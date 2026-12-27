---
title: "Chứng minh cho ta chương trình nhanh"
source: content/F13-proof-theory/09-bounded-arithmetic/07-barm-witnessing.md
source_hash: "f2d91101"
translator: agent
reviewed_by: ""
---

Ta đã chứng minh rằng mỗi số có một căn bậc hai nguyên, bằng một phép quy nạp có một bước cho mỗi chữ số. Chứng minh ấy trông giống một chương trình: lấy căn của một số ngắn hơn, nhân đôi nó, thử, và có thể cộng thêm một. Trong mục này ta chỉ ra rằng mọi chứng minh trong $\mathsf{S}^1_2$ của một mệnh đề “với mỗi $x$ có một $y$” đều giấu một chương trình như vậy, và rằng chương trình ấy nhanh.

::: theorem thm:barm-witnessing (Buss) {lean="none: Mathlib không có các lý thuyết của số học bị chặn và không có phép khử các phép cắt tự do"}
Cho $A(\vec{x}, y)$ là một công thức $\Sigma^b_1$ không có biến tự do nào khác. Nếu $\mathsf{S}^1_2 \vdash \forall \vec{x} \, \exists y \, A(\vec{x}, y)$ thì có một hàm $f$ thuộc $\mathsf{FP}$ sao cho $A(\vec{x}, f(\vec{x}))$ đúng với mọi số $\vec{x}$.
:::

Định lý này nói về ngôn ngữ của ta, ngôn ngữ có một ký hiệu cho mỗi hàm thuộc $\mathsf{FP}$. Điều này thay đổi gì đối với lý thuyết mà Buss đã định nghĩa với ít ký hiệu? Các công thức $\Sigma^b_1$ của ông còn có thể chứa những lượng từ với cận $|t|$. Lý thuyết $\mathsf{S}^1_2$ của ông chứng minh rằng $\forall u \le |t|$ có thể chuyển vào bên trong, qua $\exists y \le s$, nếu khi đó một số được dùng để mã hóa tất cả các $y$ [@buss1998fragments, Mục 1.3.3 và 1.3.8]. Ở vị trí mới, nó đứng trước một công thức không có lượng từ, và ký hiệu của một hàm tìm kiếm thay thế nó. Vậy $\mathsf{S}^1_2$ của ta chứng minh rằng mỗi công thức $\Sigma^b_1$ của ông tương đương với một công thức $\Sigma^b_1$ của ta. Nó cũng chứng minh mỗi định lý trong lý thuyết của ông, và hàm $f$ cũng tồn tại cho các định lý ấy.

Chiều ngược lại cũng đúng, và ở đây nó dễ. Nếu $f$ thuộc $\mathsf{FP}$ thì $f$ có một ký hiệu, và $\mathsf{BFP}$ chứng minh $\forall \vec{x} \, \exists y \; y = f(\vec{x})$. Vậy $\mathsf{FP}$ chính là tập các hàm mà $\mathsf{S}^1_2$ chứng minh sự tồn tại theo cách này.

## Những gì ta lấy từ Chương 8

Kế hoạch là kế hoạch của @sec:frag-parsons. Hãy viết chứng minh thành một phép suy dẫn gồm các dãy suy diễn, khử các phép cắt không cần thiết, và mang theo các hàm tìm ra nhân chứng. Đối với $\mathsf{I}\Sigma_1$, các hàm ấy là đệ quy nguyên thủy. Bây giờ ta phải giữ chúng trong $\mathsf{FP}$.

*Phép tính.* Ta lấy phép tính dãy suy diễn cùng với các tiên đề của $\mathsf{BFP}$ và cùng với quy tắc sau, cho mỗi công thức $A$ không có lượng từ hoặc có dạng $\exists v \le s \, B$ với $B$ không có lượng từ:
$$ \frac{\Gamma, \; \neg A(\lfloor y / 2 \rfloor), \; A(y)}{\Gamma, \; \neg A(0), \; A(t)} \qquad (y \text{ không tự do trong } \Gamma) . $$ {#eq:barm-pind-rule}
Quy tắc này cùng với logic suy ra tiên đề @eq:barm-pind, như trong chứng minh của @prop:frag-induction-rule. Ở đó người ta đặt $\exists x \, (A(x) \wedge \neg A(S(x)))$ vào $\Gamma$. Ở đây ta lấy $\exists x \, (A(\lfloor x / 2 \rfloor) \wedge \neg A(x))$.

*Các phép cắt tự do.* Gọi $\Phi$ là tập các công thức $B$, $\exists v \, B$ và $\forall u \, B$ với $B$ không có lượng từ, như trong @eq:frag-simple-class. Tập này đóng đối với phép phủ định, đối với việc lấy công thức con và đối với phép thế, như @def:frag-free-cut đòi hỏi. Công thức $\exists v \le s \, B$ là $\exists v \, (v \le s \wedge B)$, nên nó thuộc $\Phi$. @thm:frag-free-cut nói rằng: ta biến đổi được một phép suy dẫn sao cho không có công thức cắt nào nằm ngoài $\Phi$. Định lý ấy được phát biểu cho một quy tắc quy nạp khác. Nhưng chứng minh của nó chỉ dùng một điều về quy tắc ấy: các công thức chính thuộc $\Phi$, nên một công thức cắt $C$ nằm ngoài $\Phi$ chỉ có thể là một công thức ngữ cảnh. Khi đó ta có thể thực hiện bước cho $C$ trong tiền đề trước, rồi cùng quy tắc ấy theo sau. Điều này cũng đúng cho @eq:barm-pind-rule, và cũng đúng cho các tiên đề của $\mathsf{BFP}$ và các tiên đề của đẳng thức, vì chúng không có lượng từ. Vậy định lý ấy đúng cho phép tính của ta, với cùng chứng minh.

*Dãy suy diễn cuối.* Cho $A(\vec{x}, y)$ là $\exists z \le s(\vec{x}, y) \, B(\vec{x}, y, z)$. Một số $w$ có thể chứa cả $y$ và $z$: cho $C(\vec{x}, w)$ là công thức không có lượng từ $r(w) \le s(\vec{x}, \ell(w)) \wedge B(\vec{x}, \ell(w), r(w))$. Khi đó $\mathsf{S}^1_2$ chứng minh $\exists w \, C(\vec{x}, w)$, và công thức này thuộc $\Phi$. Vậy nó có một phép suy dẫn trong đó mọi công thức đều thuộc $\Phi$. Nếu $f$ tìm ra $w$ thì $\ell(f(\vec{x}))$ là số $y$ mà ta muốn.

## Bước quy nạp

Như trong @eq:frag-witness-sequent, mỗi dãy suy diễn của phép suy dẫn gồm các công thức $\forall u \, A_i(u)$, các công thức $\exists v \, B_j(v)$ và một tập $D$ các công thức không có lượng từ. Ta viết $\vec{z}$ cho các biến tự do, và viết $\vec{u}$ cho các số $u_i$, mỗi công thức với $\forall$ ứng với một số.

::: lemma lem:barm-witnessing (Nhân chứng trong thời gian đa thức) {lean="none: Mathlib không có các lý thuyết của số học bị chặn và không có phép khử các phép cắt tự do"}
Với mỗi phép suy dẫn trong phép tính của $\mathsf{S}^1_2$ mà mọi công thức đều thuộc $\Phi$, có các hàm $f_1, \dots, f_q$ thuộc $\mathsf{FP}$ với tính chất sau. Với mọi số $\vec{z}$ và $\vec{u}$, một trong các công thức sau đúng: một $A_i(u_i)$ nào đó, một $B_j(f_j(\vec{z}, \vec{u}))$ nào đó, hoặc một công thức trong $D$.
:::

::: proof
Ta chứng minh bằng quy nạp theo chiều cao của phép suy dẫn. Với mọi quy tắc trừ quy tắc quy nạp, ta lấy các hàm trong chứng minh của @lem:frag-witnessing: với $\exists$ là một hạng thức, và với $\forall$, $\wedge$ và $\vee$ là các hàm của các tiền đề cùng với một phép thử. Với một phép cắt trên $\exists v \, B$, tiền đề thứ nhất tính ra một số, và tiền đề thứ hai nhận số ấy vào. Các hàm này được tạo ra từ các hàm trước đó bằng phép hợp và bằng các phép thử những công thức không có lượng từ. Theo @cor:barm-tools, chúng thuộc $\mathsf{FP}$.

*Quy tắc quy nạp.* Cho công thức chính là $\exists v \, E(y, v)$, trong đó $E(y, v)$ là $v \le s(y) \wedge B(y, v)$. Tiền đề là
$$ \Gamma, \;\; \forall v \, \neg E(\lfloor y / 2 \rfloor, v), \;\; \exists v \, E(y, v) . $$
Tiền đề này có hàm $g(y, v)$ cho công thức cuối và các hàm $g_j(y, v)$ cho các công thức $\exists v \, B_j$ trong $\Gamma$. Ở đây $v$ là số mà công thức thứ hai nhận vào, và ta không viết các đối số khác. Kết luận là $\Gamma, \forall v \, \neg E(0, v), \exists v \, E(t, v)$. Đặt
$$ h(0, v) = v , \qquad h(y, v) = \min \bigl( g(y, h(\lfloor y / 2 \rfloor, v)), \; s(y) \bigr) \quad \text{với } y > 0 . $$ {#eq:barm-witness-recursion}
Đây là một phép đệ quy bị chặn theo ký hiệu. Cận của nó chính là cận $s$ của công thức quy nạp. Vậy $h$ thuộc $\mathsf{FP}$, và ta lấy $h(t, v)$ cho công thức $\exists v \, E(t, v)$.

Với các công thức ngữ cảnh, gọi $t_u = \mathrm{top}(t, u)$ là số do $u$ chữ số đầu của $t$ tạo thành. Phép quy nạp đi qua $t_0 = 0, t_1, \dots, t_{|t|} = t$. Gọi $m$ là số $u < |t|$ nhỏ nhất sao cho một $g_i(t_{u + 1}, h(t_u, v))$ nào đó là nhân chứng cho công thức $\exists v \, B_i$ của nó, và đặt $m = 0$ nếu không có số $u$ nào như vậy. Lấy $f_j = g_j(t_{m + 1}, h(t_m, v))$. Phép tìm kiếm $m$ có nhiều nhất $|t|$ bước, nên theo phần 3 của @cor:barm-tools, các hàm $f_j$ thuộc $\mathsf{FP}$.

Bây giờ giả sử rằng, với một số giá trị nào đó của các biến, không có công thức nào của kết luận đúng với các hàm này. Khi đó $\neg E(0, v)$ sai, nên $E(0, v)$ đúng. Và không công thức ngữ cảnh nào có nhân chứng tại $m$, nên theo cách chọn $m$, không có nhân chứng nào tại bất kỳ $u < |t|$ nào. Ta chỉ ra bằng quy nạp rằng $E(t_u, h(t_u, v))$ đúng với mọi $u \le |t|$. Với $u = 0$, ta đã biết điều này. Giả sử nó đúng với một $u < |t|$. Số $t_{u + 1}$ khác $0$, và một nửa của nó là $t_u$. Trong tiền đề với $y = t_{u + 1}$, và với $h(t_u, v)$ cho số $v$, mọi công thức trừ công thức cuối đều sai. Vậy $E(t_{u + 1}, g)$ đúng với $g = g(t_{u + 1}, h(t_u, v))$. Nói riêng, $g \le s(t_{u + 1})$. Do đó phép cắt giá trị không làm gì cả, $h(t_{u + 1}, v) = g$, và khẳng định đúng với $u + 1$. Với $u = |t|$, ta được $E(t, h(t, v))$, mâu thuẫn.

Nếu công thức chính không có lượng từ, hãy bỏ $h$ và các số $v$ đi.
:::

::: proof {of=thm:barm-witnessing}
Lấy phép suy dẫn của $\exists w \, C(\vec{x}, w)$ mà mọi công thức đều thuộc $\Phi$. Bổ đề cho một hàm $f$ thuộc $\mathsf{FP}$ sao cho $C(\vec{x}, f(\vec{x}))$ đúng với mọi $\vec{x}$. Vậy $A(\vec{x}, \ell(f(\vec{x})))$ đúng.
:::

@fig:barm-witness đặt các quy tắc, các hàm và thời gian cạnh nhau. Hãy so sánh điều này với chứng minh cho $\mathsf{I}\Sigma_1$. Có hai thứ giữ cho thời gian nhỏ. Công thức quy nạp có một *cận*, và đó là thứ mà phép đệ quy cần. Và phép quy nạp chỉ có $|t|$ *bước*. Với quy tắc của $\mathsf{T}^1_2$, hàm $h$ sẽ cần $t$ bước, và phép tìm kiếm $m$ cũng vậy. Đối với $\mathsf{T}^1_2$, chứng minh của ta không cho hàm nào thuộc $\mathsf{FP}$. Chứng minh của bổ đề chỉ nói về các số tự nhiên thật sự: ta không khẳng định rằng có một lý thuyết chứng minh được $f$ là đúng.

::: figure fig:barm-witness {fig=f13-barm-witness width=1.0}
Từ một chứng minh đến một chương trình. Bên trái là ba quy tắc của một phép suy dẫn, và ở giữa là việc mà mỗi quy tắc làm với các hàm. Bên phải là một cận của thời gian.
:::

## Hai chương trình từ các chứng minh

::: example ex:barm-root-program (Căn bậc hai)
Trong @ex:barm-square-root, công thức quy nạp nói rằng $x$ và $\lfloor x / 2 \rfloor$ có căn bậc hai nguyên. Một nhân chứng là một cặp $(a, b)$ với $a$ là căn của $x$ và $b$ là căn của $\lfloor x / 2 \rfloor$. Bước từ $\lfloor x / 2 \rfloor$ đến $x$ nhận một cặp $(a, b)$, trong đó $b$ là căn của $\lfloor x / 4 \rfloor$, và cho
$$ g(x, (a, b)) = \begin{cases} (2b + 1, \; a) & \text{nếu } (2b + 1)^2 \le x , \\ (2b, \; a) & \text{nếu không đúng.} \end{cases} $$
Với $x = 99$, ba cặp cuối là $(4, 3)$, $(7, 4)$ và $(9, 7)$. Chúng ứng với 24, 49 và 99. Trong bước cuối, $b = 4$ và $9^2 \le 99$. Đây là thuật toán nhanh thường dùng để tính căn bậc hai trong hệ nhị phân, và ta đã không phải tự nghĩ ra nó. Với $x = 99999$, thuật toán mất 17 bước. Một phép tìm kiếm từ 0 trở đi sẽ phải thử 317 số.
:::

::: example ex:barm-gcd (Ước chung lớn nhất)
Ta muốn một chứng minh trong $\mathsf{S}^1_2$ rằng mọi $a \ge b$ có một ước chung lớn nhất. Mệnh đề “mỗi ước chung đều là ước của $g$” có một lượng từ phổ dụng. Vì vậy ta đòi hỏi nhiều nhân chứng hơn. Nếu
$$ a = p g , \quad b = p' g , \quad \text{và} \quad q' a = q b + g \;\text{ hoặc }\; q b = q' a + g , $$ {#eq:barm-gcd}
thì $g$ là ước của $a$ và của $b$, và mỗi ước chung của $a$ và $b$ đều là ước của $g$. Đây là một công thức không có lượng từ theo $g, p, p', q, q'$.

Thuật toán Euclid đi từ một cặp $(r, s)$ đến $(s, \mathrm{rem}(r, s))$. Cho $H(w)$ nói rằng: có các số $r, s, p, q, p', q' \le a + b + 1$ với
$$ a = p r + q s , \quad b = p' r + q' s , \quad | p q' - q p' | = 1 , \quad r \ge s , \quad r \cdot s \cdot 2^{|w|} \le a \cdot b . $$ {#eq:barm-gcd-invariant}
Sau khi gộp sáu số thành một, đây là một công thức $\Sigma^b_1$. Ta có $H(0)$ với $r = a$, $s = b$, $p = q' = 1$, $q = p' = 0$. Với bước quy nạp, cho $s > 0$ và $r = k s + r'$ với $r' = \mathrm{rem}(r, s) < s$. Khi đó $a = (p k + q) s + p r'$, và tương tự cho $b$. Hiệu trong điều kiện thứ ba chỉ đổi dấu. Và từ $r \ge s + r' > 2 r'$ ta suy ra $s \cdot r' \cdot 2 \le r \cdot s$. Vậy $H(\lfloor w / 2 \rfloor)$ kéo theo $H(w)$. Nếu $s = 0$, hãy giữ nguyên các số. Cận $a + b + 1$ cũng đúng: với $r > 0$ ta có $p \le a$ và $p' \le b$, còn $q$ và $q'$ là các giá trị trước đó của $p$ và $p'$, hoặc là 0 và 1.

Bây giờ lấy $w = a \cdot b$. Vì $2^{|w|} > a \cdot b$ nên $r \cdot s = 0$, do đó $s = 0$. Khi đó @eq:barm-gcd đúng với $g = r$. Hàm nhân chứng là thuật toán Euclid cùng với các hệ số của nó, có nhiều nhất $|a \cdot b| \le |a| + |b|$ bước. Với $a = 252$ và $b = 198$, các cặp là $(252, 198)$, $(198, 54)$, $(54, 36)$, $(36, 18)$, $(18, 0)$. Cận là 16 bước, và 4 bước là đủ. Kết quả là $g = 18$ với $4 \cdot 252 = 5 \cdot 198 + 18$.
:::

Cận của số bước trong ví dụ thứ hai không phải là một lập luận bổ sung về chương trình. Nó nằm trong công thức quy nạp, vì nếu không có nó thì chứng minh sẽ không đi đến được $s = 0$.

::: check chk:barm-witnessing

1. Chứng minh của @lem:barm-witnessing dùng việc công thức quy nạp có cận $s(y)$ ở chỗ nào?
2. Giả sử $\mathsf{S}^1_2$ chứng minh $\forall x \, \exists y \, (x < y \wedge y \text{ là số nguyên tố})$. Điều gì sẽ suy ra được? Ở đây “số nguyên tố” là một công thức không có lượng từ, theo phép thử mà @sec:barm-formulas nhắc đến.
3. Tính các cặp của @ex:barm-root-program với $x = 37$.
:::
