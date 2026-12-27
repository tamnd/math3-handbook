---
title: "Sự phân loại"
source: content/F13-proof-theory/05-provably-total/07-ptot-classification.md
source_hash: "ce6e327c"
translator: agent
reviewed_by: ""
---

Mục này ghép hai nửa của chương lại. Một bên, $\mathsf{PA}$ chứng minh rằng mỗi $F_\alpha$ với $\alpha < \varepsilon_0$ là toàn phần. Bên kia là mọi chứng minh trong $\mathsf{PA}$, và mỗi chứng minh trong số đó có một tên theo nghĩa của @sec:gent-names. Ta sẽ đọc ra một thời gian chạy từ một tên như vậy.

## Tìm một nhân chứng trong một chứng minh

Giả sử $\mathsf{PA}$ chứng minh $\forall x \, \exists y \, \theta(x, y)$, trong đó $\theta$ chỉ có các lượng từ bị chặn. Với một $x$ cho trước, làm thế nào để tìm được một $y$? Một cách là thử $y = 0, 1, 2, \dots$ Cách này dùng được, nhưng nó không cho biết ta phải đợi bao lâu. Một cách khác là nhìn vào chứng minh. Chứng minh phải chứa một lý do cho mỗi trường hợp riêng, nên nó phải biết một nhân chứng.

Một phép suy dẫn không có phép cắt là thích hợp nhất cho việc này. Sau đây là một phép suy dẫn nhỏ.

::: example ex:ptot-ladder (Cái thang kết thúc ở đâu?)
Số 0 nhỏ hơn 2, còn số 5 thì không. Vậy có một $x$ sao cho $x < 2$ nhưng $x + 1 < 2$ là sai. Viết dưới dạng một dãy suy diễn, điều này là
$$ \neg \, 0 < 2 , \quad \exists x \, (x < 2 \wedge \neg \, x + 1 < 2) , \quad 5 < 2 . $$
Một răng của cái lược trong @lem:gent-induction suy ra dãy này. Răng ấy có năm bước cho $\exists$, với các số 4, 3, 2, 1, 0 từ dưới lên trên. Sau bước với số $m$ là một phép hội, với hai phần là $m < 2$ và $\neg \, m + 1 < 2$.

Ta đi lên từ dãy suy diễn cuối và tìm xem công thức nào đúng. Công thức thứ nhất và công thức thứ ba sai, nên lý do phải nằm ở công thức thứ hai. Bước cuối nói “lấy $x = 4$”. Công thức $4 < 2 \wedge \neg \, 5 < 2$ có đúng không? Không, vì phần đầu của nó sai. Vậy ta đi đến tiền đề có $4 < 2$. Ở đó bước cuối nói “lấy 3”, và một lần nữa phần đầu $3 < 2$ sai. Cũng theo cách ấy, ta bỏ lại số 2 phía sau. Sau đó bước tiếp theo nói “lấy 1”, và $1 < 2 \wedge \neg \, 2 < 2$ đúng. Ta dừng với nhân chứng 1. @fig:ptot-false-path cho thấy con đường này.
:::

::: figure fig:ptot-false-path {fig=f13-ptot-false-path width=1.0}
Con đường đi qua răng của @ex:ptot-ladder, từ dưới lên trên. Mỗi khung chỉ ghi các công thức không chung cho tất cả các dãy suy diễn, cùng với số thứ tự của khung. Các khung bên trái là các bước cho công thức tồn tại, và các khung bên phải là các phép hội có một phần sai. Khung trên cùng có số 1, và trường hợp riêng cho số này là đúng.
:::

Điều gì làm cho cách này thành công? Tại mỗi dãy suy diễn, mọi công thức đều sai, trừ công thức có $\exists x$. Nếu một quy tắc có một công thức sai ở dưới thì nó có một tiền đề mà trong đó công thức mới cũng sai. Vậy ta luôn đi tiếp được. Ta không thể đến một tiên đề, vì một tiên đề chứa một công thức đúng. Và các số thứ tự giảm, nên ta không thể đi mãi mãi. Lối ra duy nhất là một bước cho $\exists x$ với một số thích hợp.

## Đường đi qua các công thức sai

Bây giờ ta làm cho điều này chính xác đối với các tên. Nhắc lại từ @def:gent-names rằng một tên $h$ là một mã hữu hạn của một phép suy dẫn vô hạn. Từ $h$, ta tính được quy tắc cuối $\operatorname{rule}(h)$, dãy suy diễn cuối $\operatorname{End}(h)$, một số thứ tự $o(h)$, một số $c(h)$ chỉ bằng 0 khi không có phép cắt nào, và các tên $h[j]$ cho các tiền đề.

Cố định một công thức bị chặn $\theta(x, y)$ của $\mathcal{L}_A$, không có biến tự do nào khác, ở dạng chuẩn phủ định. Một lượng từ bị chặn $\forall z < t$ thay cho $\forall z \, (\neg \, z < t \vee \dots)$, và $\exists z < t$ thay cho $\exists z \, (z < t \wedge \dots)$. Ta gọi là một *công thức nhỏ* mỗi công thức đóng có được từ một công thức con của $\theta$ khi ta đặt các số vào chỗ của các biến tự do của nó, viết ở dạng giá trị. Có hữu hạn công thức con, và mỗi công thức con, đọc như một quan hệ giữa các số, là đệ quy nguyên thủy. Vậy có một hàm đệ quy nguyên thủy quyết định từ mã của một công thức nhỏ xem công thức ấy có đúng hay không.

Cho $n$ là một số. Một tên $h$ là *tốt cho* $n$ nếu $c(h) = 0$ và nếu mỗi công thức của $\operatorname{End}(h)$ là $\exists y \, \theta(n, y)$ hoặc là một công thức nhỏ sai. *Đường đi qua các công thức sai*, gọi tắt là *đường đi sai*, của một tên tốt $h$ là dãy $h_0 = h, h_1, h_2, \dots$ theo quy tắc sau. Nếu $\operatorname{rule}(h_i)$ là một bước cho $\exists$ với công thức chính $\exists y \, \theta(n, y)$ và một số $k$ sao cho $\theta(n, k)$ đúng thì đường đi kết thúc, và $k$ là *nhân chứng* của nó. Trong trường hợp ngược lại, $h_{i + 1} = \operatorname{next}(h_i)$, trong đó $\operatorname{next}$ chọn một tiền đề theo quy tắc cuối:

| $\operatorname{rule}(h)$ | $\operatorname{next}(h)$ |
| --- | --- |
| phép lặp, $\vee$, $\exists$ | phần duy nhất $h[0]$ |
| $\wedge$ với công thức chính $A \wedge B$ | $h[0]$ nếu $A$ sai, và $h[1]$ nếu $A$ đúng |
| quy tắc ω với công thức chính $\forall z \, (\neg \, z < t \vee A(z))$ | $h[j]$ với $j$ nhỏ nhất sao cho $A(j)$ sai và $j < t$ |

Trong mọi trường hợp khác, đặt $\operatorname{next}(h) = h$. Định nghĩa này cho thấy vì sao bên cạnh công thức $\exists y \, \theta(n, y)$, ta chỉ muốn có các lượng từ bị chặn. Tại quy tắc ω có vô hạn tiền đề, và một trong số đó có một trường hợp riêng sai. Ta tìm ra nó bằng một phép tìm kiếm ở dưới $t$.

::: lemma lem:ptot-false-path (Đường đi qua các công thức sai) {lean="none: dự kiến làm trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $h$ là một tên tốt cho $n$.

1. Mọi tên trên đường đi sai của $h$ đều tốt cho $n$. Đường đi này hữu hạn, và nó kết thúc với một nhân chứng $k$ sao cho $\theta(n, k)$ đúng.
2. Ta có $o(h_{i + 1}) < o(h_i)$ với mọi $i$ nhỏ hơn độ dài của đường đi.
3. Có một hàm đệ quy nguyên thủy tăng ngặt $g$, chỉ phụ thuộc vào $\theta$, với tính chất sau. Nếu $m$ là mã của $h$ thì với mỗi $i \ge 1$ trên đường đi, mã của $h_i$ và chuẩn của $o(h_i)$ đều nhiều nhất bằng $g^{(i)}(m)$.
:::

::: proof

1. Cho $h_i$ là một tên tốt cho $n$, và giả sử đường đi không kết thúc tại $h_i$. Ta xét lần lượt các quy tắc và dùng @thm:gent-names. Các công thức của $\operatorname{End}(h_i[j])$ đều thuộc $\operatorname{End}(h_i)$, trừ công thức phụ. Vậy ta chỉ phải xét công thức phụ này.

   - *Tiên đề.* Trường hợp này không thể xảy ra. Ở đây không có $X$, nên một tiên đề chứa một literal đúng. Công thức $\exists y \, \theta(n, y)$ không phải là literal, và mọi công thức khác đều sai.
   - *Phép cắt.* Trường hợp này không thể xảy ra, vì $c(h_i) = 0$.
   - *Phép lặp.* Không có công thức phụ nào.
   - *Quy tắc cho $\vee$.* Công thức chính $A \vee B$ là một công thức nhỏ sai. Vậy $A$ và $B$ sai, và chúng là các công thức nhỏ.
   - *Quy tắc cho $\wedge$.* Công thức chính $A \wedge B$ sai. Vậy $A$ hoặc $B$ sai, và $\operatorname{next}$ lấy tiền đề có một công thức phụ sai.
   - *Quy tắc cho $\exists$.* Nếu công thức chính là một công thức nhỏ sai thì mỗi trường hợp riêng của nó là một công thức nhỏ sai. Nếu công thức chính là $\exists y \, \theta(n, y)$ với số $k$ thì công thức phụ là $\theta(n, k)$. Đó là một công thức nhỏ, và nó sai vì đường đi không kết thúc ở đây.
   - *Quy tắc ω.* Công thức chính là một công thức nhỏ sai $\forall z \, (\neg \, z < t \vee A(z))$. Vậy có một $j < t$ mà $A(j)$ sai. Khi đó $\neg \, j < t \vee A(j)$ là một công thức nhỏ sai, và nó là công thức phụ của tiền đề số $j$.

   Trong mỗi trường hợp, $h_{i + 1}$ là một phần của $h_i$, nó tốt cho $n$, và số thứ tự của nó nhỏ hơn. Các mã được sắp thứ tự tốt, nên đường đi hữu hạn. Nó chỉ có thể kết thúc với một nhân chứng.

2. Điều này đã được chỉ ra trong chứng minh của phần 1.
3. Các hàm $\operatorname{rule}$, $\operatorname{End}$, $o$ và $h, j \mapsto h[j]$ là đệ quy nguyên thủy, và tính đúng của các công thức nhỏ cũng vậy. Do đó $\operatorname{next}$, xem như một hàm trên mã của các tên, là đệ quy nguyên thủy. (Đặt $\operatorname{next}(z) = 0$ nếu $z$ không phải là mã của một tên.) Đặt
$$ g(x) = x + 1 + \sum_{z \le x} \bigl( \operatorname{next}(z) + N(o(\operatorname{next}(z))) \bigr) . $$ {#eq:ptot-speed}
Giả sử mã $z$ của $h_i$ nhiều nhất bằng $g^{(i)}(m)$. Điều này đúng với $i = 0$. Mã của $h_{i + 1}$ và chuẩn của số thứ tự của tên này là hai số hạng trong tổng của $g(z)$. Vậy cả hai đều nhiều nhất bằng $g(z) \le g^{(i + 1)}(m)$.
:::

Vậy $o(h) > o(h_1) > o(h_2) > \dots$ là một dãy giảm có kiểm soát đối với $g$ và $m$. Chứng minh của bổ đề lại là cái thang ở trên. Điều mới là các phép lặp, ở đó không có gì xảy ra ngoài việc số thứ tự giảm. Một tên không có phép cắt mà được tạo ra từ một tên có phép cắt thì có nhiều phép lặp.

## Một định lý và tên của nó

Trước khi gom các cận lại, ta hãy theo dõi một định lý từ chứng minh của nó đến một nhân chứng. Hàm được xét là $n \mapsto \lfloor n / 2 \rfloor$. Định lý nói rằng mỗi số là chẵn hoặc lẻ:
$$ \forall x \, \exists y \; \bigl( x = 2 \cdot y \; \vee \; x = S(2 \cdot y) \bigr) . $$ {#eq:ptot-half}

::: example ex:ptot-half (Một nửa của một số)
Lý thuyết $\mathsf{PA}$ chứng minh @eq:ptot-half bằng quy nạp theo $x$. Với $x = 0$, lấy $y = 0$. Nếu $x = 2y$ thì $S(x) = S(2y)$, và cùng số $y$ ấy dùng được cho $S(x)$. Nếu $x = S(2y)$ thì $S(x) = 2 \cdot S(y)$, và $S(y)$ dùng được. Chứng minh này dùng tiên đề quy nạp cho công thức $\exists y \, (\dots)$ và bốn tiên đề về $+$ và $\cdot$.

*Tên $g$ của chứng minh.* Trước hết là một phép suy dẫn hữu hạn của định lý từ các phủ định của năm tiên đề này. Sau đó năm tiên đề được cắt đi, với các tên $\mathsf{Ind}(B)$ và $\mathsf{T}(B_j)$. Kết quả có dãy suy diễn cuối @eq:ptot-half, số thứ tự $\omega + 9$ và hạng cắt 7. Công thức cắt lớn nhất là tiên đề quy nạp. Nó có hạng 6, và số $c$ của một tên lớn hơn hạng của các công thức cắt của tên ấy.

*Tên không có phép cắt.* Ta đặt bảy ký hiệu $\mathsf{E}$ ở phía trước. Tên $g_0 = \mathsf{E}^7 g$ có $c(g_0) = 0$, và số thứ tự của nó là một tháp gồm bảy lũy thừa của $\omega$ với $\omega + 9$ ở trên cùng.

*Đầu vào.* Cho đến lúc này chưa có đầu vào nào. Với đầu vào $n$, ta lấy phép nghịch đảo $h = \mathsf{I}^n_C(g_0)$ với $C$ là công thức @eq:ptot-half. Dãy suy diễn cuối của nó là $\exists y \, (n = 2 \cdot y \vee n = S(2 \cdot y))$, và không có gì khác. Vậy $h$ tốt cho $n$. Một phép nghịch đảo không thay đổi số thứ tự. Do đó $o(h)$ là cùng một tháp với mọi $n$, và chỉ mã của $h$ tăng theo $n$.

*Đường đi.* Ta theo dõi đường đi sai bằng một chương trình. Với $n = 0, 1, \dots, 6$, đường đi này có $16 n + 23$ tên. Mọi quy tắc trước quy tắc cuối đều là phép lặp, và quy tắc cuối là một bước cho $\exists$ với số $\lfloor n / 2 \rfloor$. Với $n = 6$, ta được nhân chứng 3 sau 119 tên. Phần việc nằm ẩn trong các phép lặp. Số lượng của chúng tăng theo $n$, vì răng số $n$ của cái lược dùng bước quy nạp $n$ lần.
:::

Chương trình không biết rằng hàm này là phép lấy một nửa. Nó chỉ có cái tên và các quy tắc về các phần. Cũng theo cách ấy, mỗi chứng minh trong $\mathsf{PA}$ của một câu $\forall x \, \exists y \, \theta$ là một chương trình cho một hàm. Số thứ tự chặn thời gian chạy của chương trình ấy.

## Định lý

*Thời gian chạy* của một chương trình thanh ghi trên một đầu vào là số bước của lần chạy, cho đến cấu hình dừng đầu tiên.

::: theorem thm:ptot-classification (Các hàm toàn phần chứng minh được của $\mathsf{PA}$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với một hàm $f \colon \mathbb{N} \to \mathbb{N}$, các điều sau tương đương.

1. Hàm $f$ là toàn phần chứng minh được trong $\mathsf{PA}$.
2. Có một chương trình tính $f$ và một mã $\alpha$ dưới $\varepsilon_0$ sao cho với mỗi $n$, thời gian chạy trên đầu vào $n$ nhiều nhất bằng $F_\alpha(n + 1)$.

Hơn nữa, nếu $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$ thì chính chương trình $e$ có một $\alpha$ như vậy.
:::

Con đường từ một chứng minh đến một cận có năm bước:

1. một chứng minh của $\mathrm{Tot}(\bar{e})$ trong $\mathsf{PA}$;
2. một tên không có phép cắt cho chứng minh ấy;
3. phép nghịch đảo của tên này cho đầu vào $n$;
4. đường đi sai của tên mới, với các số thứ tự có kiểm soát;
5. cận cho độ dài của đường đi này, và từ đó một cận cho thời gian chạy.

::: proof
*Từ một chứng minh đến một cận.* Giả sử $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$. Bản dịch của $\mathrm{Run}(\bar{e}, x, s)$ sang $\mathcal{L}_A$ là một công thức $\Sigma_1$, sai khác một phép tương đương trong $\mathsf{PA}$, và nó đúng với cùng những số ấy. Gọi công thức này là $\exists \vec{w} \, \rho(x, s, \vec{w})$ với $\rho$ là một công thức bị chặn. Ta đặt một cận chung cho tất cả các biến này:
$$ \theta(x, y) \; = \; \exists s < S(y) \; \exists \vec{w} < S(y) \; \rho(x, s, \vec{w}) . $$
Khi đó $\mathsf{PA}$ chứng minh $\forall x \, \exists y \, \theta(x, y)$: lấy $y$ là số lớn nhất trong các số $s, \vec{w}$. Và nếu $\theta(n, k)$ đúng thì có một $s \le k$ mã hóa lần chạy của $e$ trên đầu vào $n$.

*Tên.* Gọi $C$ là câu $\forall x \, \exists y \, \theta(x, y)$. Theo @prop:gent-calculus, có các tiên đề $B_1, \dots, B_r$ của $\mathsf{PA}$ và một phép suy dẫn hữu hạn của $\neg B_1, \dots, \neg B_r, C$. Như trong chứng minh của @thm:gent-consistency, ta cắt các tiên đề, với các tên $\mathsf{T}(B_j)$ và $\mathsf{Ind}(B_j)$, rồi đặt các ký hiệu $\mathsf{E}$ ở phía trước cho đến khi hạng cắt là 0. Ta được một tên $g_0$ với $\operatorname{End}(g_0) = C$ và $c(g_0) = 0$. Với mỗi $n$, đặt
$$ h(n) = \mathsf{I}_C^n(g_0) . $$
Theo @def:gent-names, dãy suy diễn cuối của $h(n)$ là $\exists y \, \theta(n, y)$, và $c(h(n)) = 0$. Vậy $h(n)$ tốt cho $n$. Số thứ tự của nó là $\gamma = o(g_0)$. Đây là một mã dưới $\varepsilon_0$, và nó không phụ thuộc vào $n$. Mã $m(n)$ của tên $h(n)$ là một hàm đệ quy nguyên thủy của $n$.

*Các cận.* Gọi $l(n)$ là số bước trên đường đi sai của $h(n)$, gọi $k(n)$ là nhân chứng của đường đi ấy, và gọi $g$ là hàm của @lem:ptot-false-path. Các số thứ tự trên đường đi lập thành một dãy giảm có kiểm soát từ $\gamma$ đối với $g$ và $m(n)$. Theo @thm:ptot-controlled, có một $\beta < \varepsilon_0$, chỉ phụ thuộc vào $\gamma$ và $g$, sao cho
$$ l(n) \le F_\beta(m(n) + 1) . $$ {#eq:ptot-path-length}
Mã của tên cuối trên đường đi nhiều nhất bằng $G(l(n), m(n))$, trong đó $G(i, m) = g^{(i)}(m)$ là một hàm đệ quy nguyên thủy của $i$ và $m$. Nhân chứng $k(n)$ là một phần của quy tắc cuối, và nó đệ quy nguyên thủy theo mã của tên này. Cuối cùng, có một $s \le k(n)$ mã hóa lần chạy, và độ dài của lần chạy là một hàm đệ quy nguyên thủy của $s$. Vậy thời gian chạy nhiều nhất bằng $t(k(n))$, với hàm đệ quy nguyên thủy $t(k) = \max \{ \operatorname{lh}(s) : s \le k \}$. Ta đã tìm được một cận cho thời gian chạy, và cận này là một phép hợp của các hàm đệ quy nguyên thủy với một lần dùng $F_\beta$. (Hãy thay mỗi hàm đệ quy nguyên thủy ở đây bằng một hàm lớn hơn và tăng theo mọi đối số.) Theo @lem:ptot-bounds, hàm hợp này có một cận $F_\alpha(n + 1)$ với $\alpha < \varepsilon_0$.

*Từ một cận đến một chứng minh.* Cho $e$ là một chương trình tính $f$ với thời gian chạy nhiều nhất bằng $F_\alpha(n + 1)$. Có thể $\mathsf{PA}$ không chứng minh $\mathrm{Tot}(\bar{e})$, theo @prop:ptot-other-program. Vì vậy ta lấy một chương trình khác cho $f$. Chương trình này có một đồng hồ. Trên đầu vào $n$, trước hết nó đi theo quy tắc @eq:ptot-hardy-step từ $(\omega^\alpha, n + 1)$ cho đến khi mã là 0. Gọi $b$ là số ở cuối đường đi. Sau đó nó chạy $e$ trên $n$ trong $b$ bước. Nếu đến lúc ấy $e$ đã dừng thì nó in ra đầu ra của $e$, còn nếu $e$ chưa dừng thì nó in ra 0.

Theo @thm:ptot-hardy, $b = F_\alpha(n + 1)$. Vậy thời gian luôn đủ dài, và chương trình mới tính $f$. Đó là chương trình tìm kiếm của @lem:ptot-search cho
$$ R(n, i) \colon \; \operatorname{cd}(\hat{\omega}^{\bar{\alpha}}, n + 1, i) = 0 , \qquad u(n, i) = \text{đầu ra của } e \text{ trên } n \text{ sau } \operatorname{nb}(\hat{\omega}^{\bar{\alpha}}, n + 1, i) \text{ bước, hoặc } 0 . $$
Cấu hình sau $b$ bước đệ quy nguyên thủy theo $n$ và $b$, nên $u$ là một ký hiệu hàm. Theo @thm:ptot-fast-total, $\mathsf{PA}$ chứng minh $\forall n \, \exists i \, R(n, i)$. Vậy theo @lem:ptot-search, chương trình mới là toàn phần chứng minh được trong $\mathsf{PA}$.
:::

Hãy nhìn lại phần thứ hai một lần nữa. Lý thuyết $\mathsf{PA}$ không cần biết rằng đồng hồ chạy đủ lâu. Nó chỉ chứng minh rằng đồng hồ dừng. Việc đầu ra là $f(n)$ là một điều đúng về chương trình, và @def:ptot-provably-total không đòi hỏi một chứng minh của điều này.

Định lý nói về thời gian chứ không nói về độ lớn. Một hàm có các giá trị nhỏ có thể cần một thời gian dài, và khi đó $\mathsf{PA}$ thất bại với hàm ấy mặc dù không có gì tăng lên. Mặt khác, định lý không phụ thuộc nhiều vào loại máy. Giả sử một loại máy khác làm được công việc của một chương trình thanh ghi trong một thời gian đệ quy nguyên thủy theo đầu vào và thời gian cũ, và ngược lại cũng vậy. Khi đó ta được cùng một lớp hàm, theo @lem:ptot-bounds.

Với các số tự nhiên $k$ ở chỗ của $\alpha$, định lý mô tả một lớp mà ta đã biết. Một hàm là đệ quy nguyên thủy khi và chỉ khi có một chương trình nào đó tính nó trong thời gian $F_k(n + 1)$ với một $k$ nào đó. Theo chiều từ trái sang phải, chương trình $P_f$ trong chứng minh của @lem:ptot-search có thời gian chạy đệ quy nguyên thủy, và @prop:ptot-primitive-recursive chặn thời gian này như trong phần 3 của @lem:ptot-bounds. Theo chiều từ phải sang trái, chương trình có đồng hồ là đệ quy nguyên thủy, vì $F_k$ cũng vậy. Đây là chiều “nếu” còn thiếu trong @sec:ptot-fast. @fig:ptot-classes cho thấy các lớp này.

::: figure fig:ptot-classes {fig=f13-ptot-classes width=0.95}
Các lớp hàm toàn phần, lớp này nằm trong lớp kia. Từ trong ra ngoài: các hàm đệ quy nguyên thủy, các hàm có một cận thời gian dưới $\omega^\omega$, các hàm toàn phần chứng minh được của $\mathsf{PA}$, và mọi hàm toàn phần tính được. Trên biên của mỗi lớp trong ba lớp đầu là một hàm của hệ thống phân cấp nằm ngoài lớp đó: $F_\omega$, $F_{\omega^\omega}$ và $F_{\varepsilon_0}$.
:::

## Hàm đầu tiên nằm ngoài

@fig:ptot-classes có một hàm mà ta chưa định nghĩa. Số thứ tự $\varepsilon_0$ là giới hạn của các tháp $e_0 = \omega$, $e_{k + 1} = \omega^{e_k}$. Ta lấy các tháp này làm dãy cơ bản của nó, tức là $\varepsilon_0[n] = e_n$, và đặt
$$ F_{\varepsilon_0}(n) = F_{e_n}(n) . $$ {#eq:ptot-epsilon}

::: corollary cor:ptot-epsilon ($\mathsf{PA}$ dừng lại ở $\varepsilon_0$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}

1. Nếu $f$ là toàn phần chứng minh được trong $\mathsf{PA}$ thì có một mã $\alpha$ dưới $\varepsilon_0$ sao cho $f(n) \le F_\alpha(n + 1)$ với mọi $n$.
2. Hàm $F_{\varepsilon_0}$ toàn phần và tính được, và nó trội hơn $F_\alpha$ và $n \mapsto F_\alpha(n + 1)$ với mỗi mã $\alpha$ dưới $\varepsilon_0$.
3. Hàm $F_{\varepsilon_0}$ không phải là toàn phần chứng minh được trong $\mathsf{PA}$: không có chương trình nào tính hàm này mà $\mathsf{PA}$ chứng minh được rằng nó dừng với mỗi đầu vào.
4. Câu $\forall a \, D(a)$, với $D$ của @eq:ptot-ends và với $a$ chạy trên mọi mã, là đúng, và $\mathsf{PA}$ không chứng minh câu này.
:::

::: proof

1. Một bước của một chương trình thanh ghi cộng nhiều nhất 1 vào một thanh ghi. Vậy đầu ra của nó nhiều nhất bằng đầu vào cộng thời gian chạy. Theo định lý, $f(n) \le n + F_\alpha(n + 1)$ với một $\alpha$ nào đó, và @lem:ptot-bounds cho ta khẳng định.
2. Với mỗi $n$, số $F_{e_n}(n)$ tồn tại, vì $e_n$ là một mã. Mã $e_n$ tính được từ $n$, và sau đó đường đi Hardy tính giá trị. Cho $\alpha < \varepsilon_0$, và lấy $r$ sao cho $\alpha < e_r$. Nếu $n \ge \max(1, r, N(\alpha))$ thì $\alpha < e_r \le e_n$, và $F_\alpha(n) < F_{e_n}(n) = F_{\varepsilon_0}(n)$ theo @thm:ptot-domination. Với $n \ge 1$, ta còn có
$$ F_\alpha(n + 1) \le F_\alpha(F_\alpha(n)) \le F_{\alpha + 1}(n) , $$ {#eq:ptot-shift}
và $F_{\varepsilon_0}$ trội hơn $F_{\alpha + 1}$.

3. Nếu $F_{\varepsilon_0}$ là toàn phần chứng minh được thì theo phần 1, nó nhiều nhất bằng $F_\alpha(n + 1)$ với một $\alpha$ nào đó và với mọi $n$. Theo phần 2, nó lớn hơn số này khi $n$ lớn.
4. Câu $D(a)$ đúng với mỗi mã $a$, vì mỗi đường đi Hardy đều kết thúc. Hàm $n \mapsto \hat{\omega}^{e_n}$ đệ quy nguyên thủy trên các mã. Giả sử $\mathsf{PA}$ chứng minh $\forall a \, D(a)$. Khi đó nó chứng minh $\forall n \, \exists i \, \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$. Vậy theo @lem:ptot-search, chương trình đi từ $(\omega^{e_n}, n)$ là toàn phần chứng minh được. Chương trình này tính $F_{\varepsilon_0}$, và điều này mâu thuẫn với phần 3.
:::

Ta đã giả sử điều gì? Hệ quả này không có giả thiết nào như “$\mathsf{PA}$ phi mâu thuẫn”. Ta đã làm việc trong toán học thông thường, tức là trong lý thuyết tập hợp. Ở đó các mã được sắp thứ tự tốt (@thm:onot-order-type), nên các đường đi sai và các đường đi Hardy đều kết thúc. Chứng minh của ta rằng $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$ kéo theo tính đúng của $\mathrm{Tot}(e)$ chỉ dùng điều này. Ta cũng có thể nói rằng mọi tiên đề của $\mathsf{PA}$ đều đúng trong $\mathbb{N}$, và do đó các định lý của nó cũng đúng. Cả hai lập luận đều dùng một điều mà $\mathsf{PA}$ không chứng minh.

Hãy so sánh kết quả này với Chương 4. Ở đó câu không chứng minh được là $\mathrm{Con}_{\mathsf{PA}}$, một câu nói về các chứng minh. Ở đây ta có một câu về một phép đệ quy mà ta có thể giải thích cho một người lập trình trong ba dòng. Câu này nói rằng một chương trình cụ thể luôn dừng. Chương trình ấy dừng thật, và $\mathsf{PA}$ không chứng minh được điều đó. Trong Chương 6, cũng hàm này ẩn sau các câu về số, về cây và về các phép tô màu.

::: check chk:ptot-classification

1. Giả sử $\operatorname{End}(h)$ có các công thức $\exists y \, \theta(2, y)$ và $\forall z \, (\neg \, z < 3 \vee z < 1)$, và quy tắc cuối của $h$ là quy tắc ω. Đường đi sai chọn tiền đề nào?
2. Vì sao số thứ tự đầu tiên của đường đi không phụ thuộc vào đầu vào $n$? Trong cận @eq:ptot-path-length, $n$ xuất hiện ở đâu?
3. Chương trình $e$ tính $f$ trong thời gian $F_{\omega^2}(n + 1)$. Lý thuyết $\mathsf{PA}$ có chứng minh $\mathrm{Tot}(\bar{e})$ không?
4. Hàm $f$ chỉ có các giá trị 0 và 1, và mỗi chương trình cho $f$ cần nhiều hơn $F_{\varepsilon_0}(n)$ bước khi $n$ lớn. Hàm $f$ có phải là toàn phần chứng minh được trong $\mathsf{PA}$ không?
:::
