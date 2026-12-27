---
title: "Lời giải"
source: content/F8-model-theory/04-quantifier-elimination/solutions.md
source_hash: "ce55d10e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qelm-opening
1. Cái bóng thứ nhất là tập mọi $y \neq 0$. Cái bóng thứ hai là $-1 \leq y \wedge y \leq 1$, hay $y^2 \leq 1$.
2. Biệt thức $9 - 4c$ phải là bình phương của một số hữu tỉ, và biệt thức này là một số nguyên lẻ. Với $-10 \leq c \leq 2$, biệt thức nhận các giá trị $1, 5, \dots, 49$, và các số chính phương trong đó là $1, 9, 25, 49$. Chúng cho ta $c = 2, 0, -4, -10$. Với $c > 2$, biệt thức là số âm.
3. Với mọi cặp, trừ $(1, 1)$. Các giá trị $x = 0$ và $x = 1$ cho ta $c$ và $1 + b + c$, và cả hai khác $0$ chỉ khi $b = c = 1$. Công thức nghiệm có được nhờ bổ sung thành bình phương. Cách làm này chia cho $2$, mà $2 = 0$ trong trường này.
:::

::: answer chk:qelm-meaning
1. “Không”. Câu không có lượng từ $c = d$ đúng trong một số mô hình và sai trong những mô hình khác. Một cấu trúc có $c = d$ không nhúng được vào một mô hình có $c \neq d$, và @prop:qelm-complete không áp dụng được.
2. Công thức tương đương với $\neg \exists y \, (y < a \wedge \neg y < b)$. Có một $y$ thỏa mãn $b \leq y < a$ khi và chỉ khi $b < a$. Vậy kết quả là $\neg b < a$.
3. Không phải lúc nào cũng vậy, vì $\mathfrak{A}$ không nhất thiết là một mô hình của $T$. Ví dụ, một tập con hữu hạn của một tập vô hạn không phải là một cấu trúc con sơ cấp. Nếu $\mathfrak{A}$ là một mô hình của $T$, câu trả lời là “có”, theo @prop:qelm-elementary.
:::

::: answer chk:qelm-test
1. Lấy $0 < x \wedge x < 2$ với các tham số $0$ và $2$. Trong $\mathfrak{N}$, hai điểm $0$ và $2$ kề nhau, nên không có nghiệm. Trong $\mathfrak{M}$, điểm $1$ là một nghiệm.
2. Ở chỗ dùng điều kiện 2 cho $\mathfrak{M}$ và $\mathfrak{N}$. Điều kiện này chỉ nói về các mô hình của $T$, và vì thế tập các câu mà ta tìm một mô hình phải chứa cả các câu của $T$.
3. Vì $\exists x$ phân phối qua phép tuyển: công thức $\exists x \, (\varphi_1 \vee \varphi_2)$ tương đương với $\exists x \, \varphi_1 \vee \exists x \, \varphi_2$. Mỗi công thức không có lượng từ tương đương với một tuyển của các hội các literal, như trong @lem:dfn-qe-one.
:::

::: answer chk:qelm-model-complete
1. “Không”. Thứ tự $[0, 2]$ đẳng cấu với $[0, 1]$, nên là một mô hình của cùng lý thuyết ấy, và $[0, 1] \subseteq [0, 2]$. Điểm $1$ là điểm cuối cùng trong $[0, 1]$, nhưng không phải là điểm cuối cùng trong $[0, 2]$. Vậy cấu trúc con này không phải là sơ cấp.
2. Cho $\mathfrak{N} \supseteq \mathfrak{M}$ là một mô hình của $T$. Khi đó $\mathfrak{M} \preccurlyeq \mathfrak{N}$, nên mỗi công thức có tham số trong $M$ và đúng trong $\mathfrak{N}$ thì đúng trong $\mathfrak{M}$. Nói riêng, điều này đúng với các công thức nguyên thủy.
3. “Không”. Công thức $\exists y \, (y + y = 1)$ đúng trong $\mathbb{Q}$ và sai trong $\mathbb{Z}$.
:::

::: answer chk:qelm-examples
1. Kết quả là $3a < 2b$. Điều kiện nói rằng $3a < 6x < 2b$. Nếu $3a < 2b$, lấy $y$ là điểm chính giữa hai phần tử này, và lấy $x$ thỏa mãn $6x = y$.
2. Nhóm $0$ thỏa mãn mọi tiên đề khác, nhưng $\exists x \, \neg x = 0$ sai trong nhóm này. Vậy lý thuyết sẽ không đầy đủ. Tiêu chuẩn cũng không được thỏa mãn: $0$ là một cấu trúc con chung của $0$ và $\mathbb{Q}$, và $0 < x$ chỉ có nghiệm trong $\mathbb{Q}$.
3. Ví dụ, tập mọi $g > 0$. Không có đường thẳng nào định nghĩa được. Theo @cor:qelm-doag-line, một tập định nghĩa được và vô hạn chứa mọi điểm nằm giữa $g$ và $h$ với một cặp $g < h$ nào đó. Trong số các điểm ấy có hai điểm có cùng tọa độ thứ nhất, ở gần $g$. Vậy chỉ còn lại các đường thẳng có tọa độ thứ nhất không đổi. Một đường thẳng như vậy có các cận trên trong nhóm, nhưng không có cận trên nhỏ nhất. Một hợp hữu hạn không rỗng của các khoảng và các điểm, nếu có một cận trên, thì có một cận trên nhỏ nhất.
:::

::: answer chk:qelm-presburger
1. Ta cần một bội của $6$ nằm hẳn giữa $15$ và $2b$. Bội đầu tiên là $18$, nên $2b > 18$, và số nguyên nhỏ nhất là $b = 10$. Nghiệm là $x = 3$.
2. Tập $B$ rỗng và $\Delta = 2$. Công thức $\varphi_{-\infty}(r)$ là $\neg \bot \wedge D_2(r)$. Công thức này đúng với $r = 2$, nên kết quả là $\neg \bot$.
3. Các tiên đề 1 và 2 đúng: không có phần tử nào nằm giữa $(0, 0)$ và $(0, 1)$. Tiên đề 3 sai với $n = 2$, vì cả $(1, 0)$ lẫn $(1, 0) - (0, 1)$ đều không phải là hai lần một phần tử. Trong $\mathbb{Q} \times \mathbb{Z}$, tọa độ thứ nhất luôn chia được, nên cả ba tiên đề đều đúng. Với $D_n$ như trong tiên đề 4, đó là một mô hình của $T_{\mathbb{Z}}$.
:::

::: answer chk:qelm-existentially-closed
1. Giả sử thứ tự này hữu hạn. Khi đó có một điểm cuối cùng $a$ (một thứ tự thì không rỗng). Trong một thứ tự lớn hơn có một điểm nằm trên $a$, nên $\exists y \, (a < y)$ đúng trong thứ tự ấy và sai trong thứ tự đã cho.
2. Mọi mô hình của $T$, theo @thm:qelm-robinson-test hoặc theo câu hỏi thứ hai của @chk:qelm-model-complete.
3. Các không gian có đúng $8$ phần tử. Một không gian như vậy không có mô hình nào lớn hơn của lý thuyết này. Một không gian $V$ có ít phần tử hơn là một không gian con của một không gian có $8$ phần tử. Công thức nói rằng có một $y$ khác mọi phần tử của $V$ thì đúng trong không gian lớn hơn nhưng sai trong $V$.
:::

::: answer chk:qelm-companions
1. Lý thuyết các thứ tự tuyến tính trù mật có phần tử đầu tiên $c$ và không có phần tử cuối cùng. Lý thuyết này có tính chất khử lượng từ trong ngôn ngữ ấy (@exr:qelm-first-element), nên đầy đủ theo mô hình. Mỗi thứ tự tuyến tính $L$ có phần tử đầu tiên $c$ nhúng được vào phần $\{z \geq (c, 0)\}$ của $L \times \mathbb{Q}$ qua $m \mapsto (m, 0)$.
2. Chính $T$. Lý thuyết này đầy đủ theo mô hình, và mỗi mô hình là một cấu trúc con của chính nó.
3. “Không”. Một tập vô hạn không phải là tập con của một tập có nhiều nhất $5$ phần tử. Bạn mô hình của lý thuyết đang xét là lý thuyết các tập có đúng $5$ phần tử.
:::

::: answer chk:qelm-computing
1. Ta có $l = 2$. Khi viết $x$ thay cho $2x$, công thức là $y < x \wedge x < z \wedge D_2(x)$. Vậy $\Delta = 2$ và $B = \{y\}$, còn $\varphi_{-\infty}$ là $\bot$. Kết quả là $(y + 1 < z \wedge D_2(y + 1)) \vee (y + 2 < z \wedge D_2(y + 2))$. Các phần $y < y + r$ đúng và có thể bỏ đi.
2. Ví dụ, $x < y$, hoặc $x < y \wedge D_3(x)$. Không có cận dưới, nhưng có nghiệm.
3. “Có”. Ánh xạ $x \mapsto -x$ đổi chỗ hai loại cận cho nhau. Khi đó các điểm thử là $t - r$ với các hạng thức $t$ trong các phần $x < t$, và ta cần một công thức $\varphi_{+\infty}$. Nên chọn phía có ít cận hơn.
:::

## Bài tập

::: solution exr:qelm-between
1. Kết quả là $b < a$. Nếu $x$ là một nghiệm, thì $b < x < a$, nên $b < a$. Nếu $b < a$, thì có một điểm nằm giữa, vì thứ tự là trù mật.
2. Kết quả là $c < a \wedge c < b$. Một nghiệm $x$ thỏa mãn $c < x < a$ và $c < x < b$. Ngược lại, cho $c < a$ và $c < b$, và gọi $e$ là phần tử nhỏ hơn trong $a$ và $b$. Vì thứ tự là trù mật, có vô hạn điểm nằm giữa $c$ và $e$. Một trong các điểm ấy khác $d$.
:::

::: solution exr:qelm-two-points
1. Một tập vô hạn luôn có một điểm thứ ba, nên kết quả là $\neg \bot$.
2. Trong một tập có hai phần tử, có một điểm khác $a$ và khác $b$ khi và chỉ khi $a = b$. Vậy kết quả là $a = b$.
:::

::: solution exr:qelm-binary-space
Lý thuyết $T_K$ có tính chất khử lượng từ, nên một tập định nghĩa được trên $\{v\}$ có một định nghĩa không có lượng từ với tham số $v$. Các hạng thức theo $x$ và $v$ là $0$, $v$, $x$ và $x + v$, nếu coi các hạng thức tương đương là một. Một phương trình giữa hai hạng thức trong số đó luôn đúng, luôn sai, hoặc tương đương với $x = 0$ hoặc $x = v$, hoặc là $v = 0$, một công thức không chứa $x$.

Nếu $v \neq 0$, các tập định nghĩa được là các hợp của ba tập $\{0\}$, $\{v\}$ và $V \setminus \{0, v\}$. Như vậy có $8$ tập. Nếu $v = 0$, đó là các hợp của $\{0\}$ và $V \setminus \{0\}$, và có $4$ tập: $\emptyset$, $\{0\}$, $V \setminus \{0\}$ và $V$.
:::

::: solution exr:qelm-three-x
Có một nghiệm khi và chỉ khi bội đầu tiên của $3$ sau $a$ nhỏ hơn $b$. Nếu $D_3(a)$ đúng, bội này là $a + 3$. Nếu $a \equiv 1 \pmod 3$, bội này là $a + 2$, và nếu $a \equiv 2 \pmod 3$, bội này là $a + 1$. Vậy kết quả là
$$ (a + 3 < b \wedge D_3(a)) \vee (a + 2 < b \wedge D_3(a + 2)) \vee (a + 1 < b \wedge D_3(a + 1)) . $$
Với $b > a + 3$, luôn có một nghiệm.
:::

::: solution exr:qelm-integer-order
1. Các cặp $(0, 1)$ và $(0, 2)$ thỏa mãn cùng các công thức nguyên tử $x < y$, $y < x$, $x = y$, $x < x$ và các công thức tương tự. Vậy hai cặp này thỏa mãn cùng các công thức không có lượng từ. Nhưng $\exists z \, (x < z \wedge z < y)$ chỉ đúng với cặp thứ hai.
2. Gọi $T$ là lý thuyết này. Trong các mô hình của $T$, hàm $S$ là một song ánh bảo toàn thứ tự theo cả hai chiều, $S^{-1}$ là hàm ngược của hàm này, và $S(x)$ là điểm kề sau của $x$. Theo @lem:dfn-qe-one, ta khử $\exists x$ khỏi một hội các literal. Mỗi hạng thức là $S^k(y)$ với $k \in \mathbb{Z}$, và $S^k(x) < t$ tương đương với $x < S^{-k}(t)$. Một công thức nguyên tử có $x$ ở cả hai vế, $S^k(x) < S^j(x)$ hoặc $S^k(x) = S^j(x)$, thì luôn đúng hoặc luôn sai. Vậy mỗi literal khác có $x$ đều so sánh $x$ với một hạng thức $t$ không chứa $x$. Thay $\neg x < t$ bằng $x = t \vee t < x$, thay $\neg t < x$ bằng $x = t \vee x < t$ và thay $\neg x = t$ bằng $x < t \vee t < x$, rồi phân phối. Nếu một hội chứa $x = t$, đặt $t$ vào chỗ của $x$. Trong các hội khác, còn lại $\bigwedge t_i < x \wedge \bigwedge x < u_j$ cùng với các literal không chứa $x$. Nếu không có $t_i$ nào hoặc không có $u_j$ nào, thì có một nghiệm, vì không mô hình nào có điểm đầu tiên hoặc điểm cuối cùng. Trong trường hợp còn lại, ứng viên nhỏ nhất là $S(t)$ với $t = t_i$ lớn nhất. Vậy $\exists x$ tương đương với hội của mọi $S(t_i) < u_j$.
:::

::: solution exr:qelm-first-element
Lấy mô hình $\{q \in \mathbb{Q} : q \geq 0\}$. Các điểm $0$ và $1$ thỏa mãn cùng các công thức không có lượng từ theo một biến $x$, vì với cả hai điểm, $x = x$ đúng và $x < x$ sai. Nhưng $\exists y \, (y < x)$ đúng với $1$ và sai với $0$. Vậy $T$ không có tính chất khử lượng từ.

Thêm một hằng $c$ cho phần tử đầu tiên. Theo @lem:dfn-qe-one, ta khử $\exists x$ khỏi một hội các literal. Như trong lời giải trước, ta có thể giả sử hội ấy là $\bigwedge t_i < x \wedge \bigwedge x < u_j$ cùng với các literal không chứa $x$, trong đó $c$ có thể là một trong các hạng thức. Nếu có ít nhất một $t_i$, thì $\exists x$ tương đương với hội của mọi $t_i < u_j$, vì thứ tự là trù mật và không có phần tử cuối cùng. Nếu không có $t_i$ nào, ứng viên tốt nhất là $x = c$, và kết quả là hội của mọi $c < u_j$.
:::

::: solution exr:qelm-divisible
*Phép khử lượng từ.* Cho $G$ là một mô hình. Với $g \in G$ và $n \geq 1$, có đúng một $h$ thỏa mãn $nh = g$, vì $G$ không xoắn. Vậy $G$ là một không gian vectơ trên $\mathbb{Q}$ theo đúng một cách, với $\frac{m}{n} g = m h$. Không gian này vô hạn, vì khác $0$. Vậy các mô hình của $T$ và các mô hình của $T_{\mathbb{Q}}$ là những nhóm như nhau. Cho $\varphi$ là một công thức của $\{+, -, 0\}$. Theo @thm:qelm-examples, công thức này tương đương modulo $T_{\mathbb{Q}}$ với một công thức $\theta$ không có lượng từ của $\mathcal{L}_{\mathbb{Q}}$. Mỗi công thức nguyên tử của $\theta$ nói rằng một tổng của các hạng tử $\lambda_i x_i$ bằng $0$. Nhân công thức ấy với một mẫu số chung của các $\lambda_i$. Kết quả là một phương trình có hệ số nguyên, và đó là một công thức của $\{+, -, 0\}$.

*Bạn mô hình.* Lý thuyết $T$ đầy đủ theo mô hình, theo @prop:qelm-elementary, và mỗi mô hình của $T$ là một nhóm abel không xoắn. Bây giờ cho $A$ là một nhóm abel không xoắn. Trên các cặp $(a, n)$ với $a \in A$ và $n \geq 1$, cho $(a, n) \sim (b, m)$ có nghĩa là $ma = nb$. Quan hệ này có tính bắc cầu: nếu $ma = nb$ và $kb = mc$, thì $m k a = n k b = n m c$, và $ka = nc$, vì $A$ không xoắn. Các lớp $\frac{a}{n}$ tạo thành một nhóm abel chia được không xoắn với phép cộng phân số, và $a \mapsto \frac{a}{1}$ là một phép nhúng. Nếu $A = 0$, lấy $\mathbb{Q}$ thay cho nhóm này.
:::

::: solution exr:qelm-even
Cho $\theta(x)$ là một công thức không có lượng từ với tham số trong $\mathbb{Z}$. Mỗi công thức nguyên tử trong đó tương đương với $kx + b = 0$ hoặc với $0 < kx + b$, trong đó $k$ và $b$ là các số nguyên. Với $k = 0$, chân trị của công thức nguyên tử không phụ thuộc vào $x$. Với $k \neq 0$, chân trị ấy không đổi với mọi $x > \lvert b \rvert$. Vậy có một $N$ sao cho $\theta(x)$ có cùng một chân trị với mọi $x > N$. Tập các số chẵn không có tính chất này.
:::

::: solution exr:qelm-inductive
Cho $T$ là một lý thuyết đầy đủ theo mô hình, và cho $(\mathfrak{M}_i)_{i \in I}$ là một xích các mô hình của $T$ ứng với một thứ tự tuyến tính $I$. Với $i < j$, ta có $\mathfrak{M}_i \subseteq \mathfrak{M}_j$, nên $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_j$. Xích này là sơ cấp, và theo @thm:mstr-elementary-chain, hợp của xích là một mở rộng sơ cấp của mỗi $\mathfrak{M}_i$. Vậy hợp ấy là một mô hình của $T$, và $T$ là lý thuyết quy nạp.

Lý thuyết các thứ tự tuyến tính là phổ dụng, nên là quy nạp. Lý thuyết này không đầy đủ theo mô hình: thứ tự gồm các điểm $0$ và $1$ là một cấu trúc con của thứ tự $0 < 2 < 1$, nhưng chỉ trong thứ tự thứ hai mới có một điểm nằm giữa $0$ và $1$.
:::

::: solution exr:qelm-not-model-complete
Đặt $T = \operatorname{Th}(\mathbb{Z}, <)$. Lý thuyết này đầy đủ, vì là lý thuyết của một cấu trúc. Tập $2\mathbb{Z}$ các số chẵn với thứ tự của chúng đẳng cấu với $\mathbb{Z}$ qua $x \mapsto 2x$, nên là một mô hình của $T$, và là một cấu trúc con của $\mathbb{Z}$. Công thức $\exists y \, (0 < y \wedge y < 2)$ đúng trong $\mathbb{Z}$ và sai trong $2\mathbb{Z}$. Vậy $2\mathbb{Z}$ không phải là một cấu trúc con sơ cấp.
:::

::: solution exr:qelm-fields
Cho $K$ là một trường đóng tồn tại và $f = a_n X^n + \dots + a_0$ là một đa thức với $n \geq 1$, có hệ số trong $K$ và $a_n \neq 0$. Theo @thm:splf-existence, $K$ có một mở rộng trường $L$ trong đó $f$ có một nghiệm. Vậy công thức nguyên thủy $\exists y \, (a_n y^n + \dots + a_1 y + a_0 = 0)$ với tham số trong $K$ đúng trong $L$. Trường $L$ là một mô hình lớn hơn của lý thuyết các trường, nên công thức này đúng trong $K$. Mỗi đa thức có bậc dương có một nghiệm trong $K$, và $K$ đóng đại số.
:::

::: solution exr:qelm-frobenius
1. Với $y$ cố định, có một $x \geq 0$ thỏa mãn $4x = c - 7y$ khi và chỉ khi $7y \leq c$ và $D_4(c - 7y)$, tức là $D_4(c + y)$. Số $y \geq 0$ nhỏ nhất thỏa mãn $D_4(c + y)$ là một trong các số $0, 1, 2, 3$, và đó là cách chọn tốt nhất. Vậy kết quả là $\bigvee_{r = 0}^{3} (7r \leq c \wedge D_4(c + r))$. Trong lớp các số $c$ thỏa mãn $D_4(c + r)$, các số nhỏ hơn $7r$ còn thiếu. Số lớn nhất trong các số ấy là $7r - 4$, và với $r = 3$, đó là $17$.
2. Với $c \geq 0$, gọi $r \in \{0, \dots, a - 1\}$ là số thỏa mãn $a \mid c - br$. Số này tồn tại và duy nhất, vì $b$ khả nghịch theo môđun $a$. Có một nghiệm khi và chỉ khi $br \leq c$. Số lớn nhất còn thiếu trong lớp này là $br - a$. Với $r = a - 1$, đó là số lớn nhất trong tất cả, $b(a - 1) - a = ab - a - b$. Số này dương, vì $(a - 1)(b - 1) \geq 2$ với hai số như vậy.
:::

::: solution exr:qelm-equivalence
1. Theo @lem:dfn-qe-one, ta khử $\exists x$ khỏi một hội các literal. Ta bỏ $x = x$ và $E(x, x)$, vì chúng luôn đúng. Một hội chứa phủ định của một trong hai công thức này tương đương với $\bot$. Nếu $x = t$ xuất hiện, đặt $t$ vào chỗ của $x$. Nếu $x = t$ không xuất hiện, các literal có $x$ là một số literal $E(x, t_i)$, $\neg E(x, u_j)$ và $\neg x = w_k$. Nếu có ít nhất một $E(x, t_1)$ xuất hiện, thì $\exists x$ tương đương với $\bigwedge_i E(t_1, t_i) \wedge \bigwedge_j \neg E(t_1, u_j)$. Thật vậy, lớp của $t_1$ vô hạn, nên hữu hạn phần tử $w_k$ không lấp đầy lớp này. Nếu không có $E(x, t_i)$ nào xuất hiện, thì luôn có một nghiệm: lấy một điểm trong một lớp không chứa $u_j$ nào và không chứa $w_k$ nào. Vậy $T$ có tính chất khử lượng từ. Trong một ngôn ngữ không có hằng, các câu không có lượng từ chỉ được dựng từ $\bot$, nên với mỗi câu, câu ấy hoặc phủ định của câu ấy suy ra từ $T$, và $T$ đầy đủ.
2. Lớp của $a$ có một phần tử khác là $a'$, và $x = a'$ là ứng viên duy nhất. Phần tử này là một nghiệm khi và chỉ khi $b \neq a'$. Điều kiện ấy tương đương với $a = b \vee \neg E(a, b)$.
:::

::: solution exr:qelm-no-product
Giả sử một công thức với tham số định nghĩa tập mọi $(x, y, z)$ thỏa mãn $xy = z$ trong $(\mathbb{R}, +, -, 0, <)$. Đặt $x$ vào chỗ của $y$. Khi đó một công thức với tham số định nghĩa $P = \{(x, z) : z = x^2\}$.

Nhóm $\mathbb{R}$ là một mô hình của $\operatorname{DOAG}$. Theo @thm:qelm-doag, có một công thức $\theta(x, z)$ không có lượng từ, với tham số, định nghĩa $P$. Mỗi công thức nguyên tử trong đó tương đương với $f_i(x, z) = 0$ hoặc với $0 < f_i(x, z)$, trong đó $f_i(x, z) = m_i x + n_i z + b_i$ với các số nguyên $m_i, n_i$ và $b_i \in \mathbb{R}$. Nếu $m_i = n_i = 0$, chân trị của công thức ấy không đổi. Trong các trường hợp khác, $f_i = 0$ là một đường thẳng. Một đường thẳng cắt parabol tại nhiều nhất hai điểm. Vậy có một điểm $p \in P$ không nằm trên đường thẳng nào trong hữu hạn đường thẳng này.

Tại $p$, mọi $f_i$ này đều khác $0$. Các hàm này liên tục, nên có một hình tròn quanh $p$ mà trên đó không hàm nào đổi dấu. Vậy $\theta$ có cùng một chân trị trên toàn bộ hình tròn. Công thức này đúng tại $p$, nên toàn bộ hình tròn là tập con của $P$. Điều này sai, vì $P$ chỉ có một điểm trên mỗi đường thẳng đứng.
:::

::: solution exr:qelm-dense-codense
1. Lấy $\mathbb{Q}$, và gọi $P$ là tập các phân số $k / 2^n$. Giữa hai số hữu tỉ có một phân số như vậy, và cũng có một phân số dạng $k / 3^n$ với $3 \nmid k$ và $n \geq 1$, và phân số này không thuộc $P$.

   Để khử lượng từ, lấy một hội các literal. Nếu $x = t$ xuất hiện, đặt $t$ vào chỗ của $x$. Bỏ các phủ định của $<$ và $=$ như với các thứ tự trù mật. Còn lại $\bigwedge t_i < x$, $\bigwedge x < u_j$, có thể có $P(x)$ hoặc $\neg P(x)$, và các literal không chứa $x$. Nếu cả $P(x)$ và $\neg P(x)$ đều xuất hiện, kết quả là $\bot$. Trong trường hợp còn lại, kết quả là hội của mọi $t_i < u_j$. Nếu các bất đẳng thức này đúng, thì có hai điểm nằm giữa $t_i$ lớn nhất và $u_j$ nhỏ nhất, và giữa hai điểm ấy có một điểm thuộc $P$ và một điểm không thuộc $P$. Nếu không có $t_i$ nào hoặc không có $u_j$ nào, hãy dùng việc không có điểm đầu tiên và không có điểm cuối cùng. Ngôn ngữ không có hằng, nên các câu không có lượng từ chỉ được dựng từ $\bot$, và $T$ đầy đủ.
2. Lý thuyết $T$ có tính chất khử lượng từ, nên đầy đủ theo mô hình theo @prop:qelm-elementary, và các mô hình của $T$ là các thứ tự tuyến tính có một vị từ. Cho $\mathfrak{M}$ là một thứ tự tuyến tính có một vị từ $P$. Lấy thứ tự từ điển trên $M \times \mathbb{Q}$. Cho $(m, 0)$ thuộc vị từ mới khi và chỉ khi $m \in P$, và với $q \neq 0$, cho $(m, q)$ thuộc vị từ mới khi và chỉ khi $q$ là một phân số $k / 2^n$. Khi đó $m \mapsto (m, 0)$ là một phép nhúng. Giữa hai điểm của $M \times \mathbb{Q}$ có một khoảng của một bản sao $\{m\} \times \mathbb{Q}$ nào đó không chứa $(m, 0)$, và khoảng này có các điểm của cả hai loại. Vậy $M \times \mathbb{Q}$ là một mô hình của $T$.
:::

::: solution exr:qelm-steps
1. Gọi $k_i$ là giá trị tuyệt đối của hệ số của $x$ trong công thức nguyên tử thứ $i$, và $l$ là bội chung nhỏ nhất của các $k_i$. Khi đó $l \leq k_1 \cdots k_n \leq A^n$. Trong bước 2, một công thức $D_{m_i}$ trở thành $D_{m_i l / k_i}$, và $D_l$ được thêm vào. Mọi số này là ước của $l \cdot \prod m_i$, nên $\Delta \leq A^n M^n$. Tập $B$ có nhiều nhất $n$ phần tử, nên bước 5 kết hợp nhiều nhất $(n + 1)(AM)^n$ công thức.
2. Ở đây $l = p_1 \cdots p_n$, và tính chia hết duy nhất sau bước 2 là $D_l(x)$. Vậy $\Delta = p_1 \cdots p_n \geq 2^n$, và $B$ có $n$ phần tử. Nhưng mỗi $x$ đủ lớn đều thỏa mãn $\varphi$, nên $\exists x \, \varphi$ tương đương với $\neg \bot$. Thuật toán không thấy điều này trước khi có các phép thử.
3. Mọi $k_i$ là ước của $\operatorname{lcm}(1, \dots, A)$, và mọi $m_i$ là ước của $\operatorname{lcm}(1, \dots, M)$. Vậy $\Delta$ là ước của $\operatorname{lcm}(1, \dots, A) \cdot \operatorname{lcm}(1, \dots, M)$.
:::

::: solution exr:qelm-groups
1. Cho $k$ là một bộ trong $K$ thỏa mãn $K \models \psi(k)$. Trong $G \times K$, nhóm con $G \times \{1\}$ là một bản sao của $G$, và $\{1\} \times K$ là một bản sao của $K$. Công thức $\psi$ không có lượng từ, nên đúng với bộ $(1, k)$ trong $G \times K$. Vậy $\exists x \, \psi(x)$ đúng trong một nhóm chứa $G$. Viết $\psi$ thành một tuyển của các hội các literal. Một trong các câu nguyên thủy thu được đúng trong $G \times K$, nên đúng trong $G$.

   Với một nhóm hữu hạn $F$, cho $\psi$ nói, với một biến $x_f$ cho mỗi $f \in F$, rằng $x_f x_g = x_{fg}$ với mọi $f, g$ và rằng mọi $x_f$ khác nhau. Nhóm $F$ thỏa mãn $\psi$, nên $G$ chứa một bản sao của $F$.
2. *Các ký hiệu mới:* tên cho các phần tử của $G$ và hai hằng $a$ và $c$. *Các câu:* sơ đồ sơ cấp của $G$, $a \neq 1$, $\chi(a, c)$, và $c \neq a^j$ với mỗi $j \in \mathbb{Z}$. *Một phần hữu hạn* chỉ có các câu $c \neq a^j$ với $\lvert j \rvert \leq m$, trong đó $m \geq 1$ là một số nào đó. *Một mô hình của phần này:* theo phần 1, $G$ có một phần tử $g$ có cấp $2m + 2$. Cho $a$ nhận giá trị $g$ và $c$ nhận giá trị $g^{m + 1}$. Mọi phần tử giao hoán với $g$ đều giao hoán với lũy thừa này, nên $\chi(a, c)$ đúng. Nếu $g^{m + 1} = g^j$, thì $2m + 2$ là ước của $m + 1 - j$. Điều này không thể xảy ra với $\lvert j \rvert \leq m$, vì khi đó $1 \leq m + 1 - j \leq 2m + 1$. Theo tính compact, tất cả các câu cùng có một mô hình, và đó là một mở rộng sơ cấp $G'$ của $G$ (@prop:mstr-diagram).
3. Gọi $\langle a \rangle$ là tập các lũy thừa của $a$. Đặt $t(x) = ax$ với $x \in \langle a \rangle$ và $t(x) = x$ với mọi $x \in G'$ khác. Đây là một hoán vị của $G'$. Hoán vị này giao hoán với ánh xạ $x \mapsto ax$: cả hai hợp thành đưa $x \in \langle a \rangle$ tới $a^2 x$, và đưa mọi $x$ khác tới $ax$, một phần tử không thuộc $\langle a \rangle$. Hoán vị này không giao hoán với $x \mapsto cx$. Hãy bắt đầu từ $1$. Vì $c \notin \langle a \rangle$, ta có $t(c \cdot 1) = c$. Nhưng $c \cdot t(1) = ca \neq c$. Phép đồng nhất nói trên là một phép nhúng nhóm, vì $g(hx) = (gh)x$ và $g \cdot 1 = g$.
4. Lấy $G'$, $a$, $c$ từ phần 2 và $H$, $t$ từ phần 3. Ta chỉ ra rằng $H$ là một cấu trúc con của một mô hình $K$ của $\operatorname{Th}(G)$. Theo @thm:cpct-universal-part, chỉ cần chỉ ra rằng mỗi câu phổ dụng đúng trong $G$ cũng đúng trong $H$. Giả sử $\forall x \, \theta(x)$ sai trong $H$, với $\theta$ không có lượng từ. Khi đó một bộ nào đó trong $H$ thỏa mãn $\neg \theta$. Theo phần 1, một bộ nào đó trong $G$ thỏa mãn công thức này, và câu đang xét sai trong $G$.

   Bây giờ $G' \subseteq H \subseteq K$, và $G'$ cùng $K$ là các mô hình của $\operatorname{Th}(G)$. Công thức $\chi(a, c)$ đúng trong $G'$. Công thức này sai trong $K$, vì $t \in K$ giao hoán với $a$ và không giao hoán với $c$. Vậy $G'$ không phải là một cấu trúc con sơ cấp của $K$, và $\operatorname{Th}(G)$ không đầy đủ theo mô hình.
:::

::: solution exr:qelm-three-coins
Lệnh `Eliminate(Combination(Var("c"), 6, 10, 15))` cho ta một công thức chỉ có một biến là $c$. Dùng `Sub` để đặt vào các số $c = 0, 1, 2, \dots$. Công thức này sai với $1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14, 17, 19, 23, 29$, và đúng với mọi $c$ khác cho tới $58$. Sau đó `Decide` cho biết câu $\forall c \, (c \leq 29 \vee \theta(c))$ đúng, trong đó $\theta$ là công thức này. Vậy mọi số lớn hơn đều có nghiệm, và danh sách đã đủ. Phép thử `TestCombinations` thực hiện các bước này.

Làm bằng tay: với $c = 29$, số $z$ phải lẻ, vì $6x + 10y$ là số chẵn. Vậy $z = 1$, và $6x + 10y = 14$ không có nghiệm: $y = 0$ và $y = 1$ để lại $14$ và $4$, không số nào là bội của $6$. Mặt khác, $30 = 5 \cdot 6$, $31 = 6 + 10 + 15$, $32 = 2 \cdot 6 + 2 \cdot 10$, $33 = 3 \cdot 6 + 15$, $34 = 4 \cdot 6 + 10$ và $35 = 2 \cdot 10 + 15$. Cộng thêm các số $6$, ta được mọi số từ $30$ trở đi.
:::

::: solution exr:qelm-lean
Trong trường hợp thứ nhất, đẳng thức cho ta ứng viên duy nhất. Trong trường hợp thứ hai, một kiểu vô hạn có một phần tử nằm ngoài mỗi tập hữu hạn.

```lean
import Mathlib.Data.Set.Finite.Basic

theorem exists_eq_and {X : Type*} (a : X) (s : Finset X) :
    (∃ x, x = a ∧ ∀ b ∈ s, x ≠ b) ↔ a ∉ s := by
  constructor
  · rintro ⟨x, rfl, h⟩ hx
    exact h x hx rfl
  · exact fun ha => ⟨a, rfl, fun b hb hab => ha (hab ▸ hb)⟩

theorem exists_forall_ne {X : Type*} [Infinite X] (s : Finset X) :
    ∃ x, ∀ b ∈ s, x ≠ b := by
  obtain ⟨x, hx⟩ := Infinite.exists_notMem_finset s
  exact ⟨x, fun b hb hxb => hx (hxb ▸ hb)⟩
```
:::
