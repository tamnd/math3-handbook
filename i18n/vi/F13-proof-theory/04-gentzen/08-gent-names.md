---
title: "Một chứng minh tính phi mâu thuẫn với các đối tượng hữu hạn"
source: content/F13-proof-theory/04-gentzen/08-gent-names.md
source_hash: "c3925258"
translator: agent
reviewed_by: ""
---

Chứng minh trong Mục 4.5 chỉ ra rằng $\mathsf{PA}$ phi mâu thuẫn, nhưng nó nói về các cây vô hạn. Một chứng minh hữu hạn luận không được phép làm như vậy. Tuy nhiên, mọi cây vô hạn của ta đều được tạo ra từ các chứng minh hữu hạn bằng một vài phép toán. Vậy ta có thể viết ra các phép toán chứ không viết ra cây. Một biểu thức hữu hạn cho biết cây đã được tạo ra như thế nào, và từ biểu thức ấy một cái máy có thể tính ra quy tắc cuối và các dãy suy diễn tiếp theo mỗi khi cần. Ý tưởng này là của G. Mints, và W. Buchholz đã đưa ra dạng mà ta dùng ở đây [@mints1978; @buchholz1997].

## Một tên nhỏ

Trong mục này ta theo dõi một phép suy dẫn, đó là phép cắt của @ex:gent-one-cut. Đặt $C = \forall x \, X(x)$ và $E = \exists x \, (X(x) \wedge \neg X(S(x)))$. Phép suy dẫn này có một phép cắt trên $C$. Bên trái là cái lược với các răng $\neg X(0), E, X(n)$, và bên phải $C$ được dùng một lần, cho số 3. Ta viết *tên* của phép suy dẫn này là
$$ h \; = \; \mathsf{K}_C \bigl( \mathsf{Comb}(X) , \; \mathsf{Ex}^3 ( \mathsf{Id}(X(3)) ) \bigr) . $$ {#eq:gent-small-name}
Ký hiệu $\mathsf{K}_C$ thay cho một phép cắt trên $C$. Ký hiệu $\mathsf{Comb}(X)$ thay cho cả cái lược, và nó là một ký hiệu hữu hạn cho vô hạn răng. Tên $\mathsf{Id}(X(3))$ là tiên đề $X(3), \neg X(3)$, và $\mathsf{Ex}^3$ là một bước cho $\exists$ với số 3.

Ta có thể hỏi gì về một tên? Ta hỏi về dãy suy diễn cuối, quy tắc cuối, tiền đề số $n$ và số thứ tự. Với $h$, mọi câu trả lời đều đọc ra được ngay. Dãy suy diễn là $\neg X(0), E, X(3)$. Quy tắc là một phép cắt, và hai phần là các tên trong dấu ngoặc. Số thứ tự là $\omega + 1$. Nếu ta hỏi $\mathsf{Comb}(X)$ về phần số 1000 của nó, nó trả lời bằng một tên của răng có chiều cao 2000.

Bây giờ hãy khử phép cắt. Ta đặt một ký hiệu $\mathsf{E}$ trước $h$, và thế là xong. Tên $\mathsf{E} h$ thay cho phép suy dẫn nhận được sau một bước của @thm:gent-cut-elimination. Nhưng quy tắc cuối của nó là gì? Chứng minh của định lý xét quy tắc cuối của $h$, một phép cắt trên $C$. Chứng minh ấy khử các phép cắt trong cả hai tiền đề rồi dùng bổ đề rút gọn. Vậy kết quả có tên $\mathsf{R}_C(\mathsf{E} h_0, \mathsf{E} h_1)$, trong đó $h_0$ và $h_1$ là các phần của $h$, còn $\mathsf{R}_C$ là một ký hiệu cho bổ đề ấy. Để tìm quy tắc cuối của $\mathsf{E} h$, ta sẽ phải xét tên mới này, và nó có thể lại chuyển ta đến một tên khác nữa. Việc tìm kiếm có thể kéo dài.

Một mẹo nhỏ làm cho việc tìm kiếm dừng lại. Ta cho phép thêm một quy tắc trong phép tính vô hạn, đó là *quy tắc lặp*: từ $\Gamma$ suy ra $\Gamma$. Quy tắc này không thay đổi dãy suy diễn, cũng không thay đổi tính đúng của dãy. Đối với một cái máy, đó là một cách để nói “tôi vẫn đang làm việc, hãy hỏi phần của tôi”. Bây giờ quy tắc cuối của $\mathsf{E} h$ là một phép lặp, và phần duy nhất của nó là $\mathsf{R}_C(\mathsf{E} h_0, \mathsf{E} h_1)$. Ta có thể đưa ra câu trả lời này ngay lập tức. Số thứ tự phải nhỏ hơn ở tiền đề của mỗi quy tắc, và ta đòi hỏi điều này cho cả phép lặp. Vì vậy một cái máy không thể làm việc mãi mãi. Đây sẽ là chứng minh của tính phi mâu thuẫn.

## Các tên và các phần của chúng

Với một công thức $C$ là một phép hội hoặc bắt đầu bằng $\forall$, gọi $C_k$ là phần số $k$ của nó: nếu $C = C_0 \wedge C_1$ thì $k$ là 0 hoặc 1, và nếu $C = \forall x \, B(x)$ thì $C_k = B(k)$. Khi đó $\neg C$ là một phép tuyển hoặc một công thức với $\exists$, và $\neg C_k$ là các phần của nó.

::: definition def:gent-names (Các tên) {lean="none: chương trình trong examples/F13/omegaproofs có các tên dưới dạng một kiểu của Go, còn trong Lean thì chưa có bản nào"}
Một *tên* là một biểu thức hữu hạn $h$. Nó có một dãy suy diễn cuối $\operatorname{End}(h)$, một mã $o(h)$ và một số $c(h)$ là một cận cho hạng cắt của nó. Nó có một quy tắc cuối $\operatorname{rule}(h)$ cùng với công thức chính hoặc công thức cắt của quy tắc này, và các phần $h[n]$ cho các tiền đề của quy tắc này. Các *tên cơ bản* ở trong bảng sau.

| Tên | Dãy suy diễn cuối | $o(h)$ | Quy tắc cuối và các phần |
| --- | --- | --- | --- |
| $\mathsf{F}(d, \sigma)$ | dạng giá trị $\Gamma\sigma$ | chiều cao của $d$ | như trong @lem:gent-finite |
| $\mathsf{T}(A)$ | $A$ | $\operatorname{rk}(A)$ | như trong @thm:gent-omega-complete |
| $\mathsf{Id}(A)$ | $A, \neg A$ | $2 \operatorname{rk}(A)$ | như trong @lem:gent-identity |
| $\mathsf{Comb}(A)$ | $\neg A(0), E, \forall x \, A(x)$ | $\omega$ | quy tắc ω, các răng của @lem:gent-induction |
| $\mathsf{Ind}(B)$ | $B$ | $\omega + 4 + k$ | như trong @lem:gent-induction |

Ở đây $d$ là một phép suy dẫn hữu hạn của $\Gamma$ trong phép tính của Chương 2, và $\sigma$ cho mỗi biến tự do trong đó một số. Công thức $A$ trong $\mathsf{T}(A)$ là một tiên đề của $\mathsf{Q}$ hoặc là một công thức đúng mà ta đi tới từ tiên đề ấy bằng cách chuyển sang các phần. Công thức $B$ là một tiên đề quy nạp với $k$ lượng từ ở phía trước. Số $c(\mathsf{F}(d, \sigma))$ là hạng cắt của $d$, và các tên cơ bản khác có $c(h) = 0$.

Nếu $h_0$ và $h_1$ là các tên thì có các tên $\mathsf{And}(h_0, h_1)$, $\mathsf{Or}^i(h_0)$, $\mathsf{Ex}^n(h_0)$ và $\mathsf{K}_C(h_0, h_1)$ cho thêm một bước theo một quy tắc. Công thức chính của bước này thuộc về tên, và ta bỏ nó đi khi lời văn đã cho thấy nó. Dãy suy diễn cuối của $\mathsf{K}_C(h_0, h_1)$ gồm các công thức của $\operatorname{End}(h_0)$ trừ $C$ và các công thức của $\operatorname{End}(h_1)$ trừ $\neg C$. Với ba loại tên kia, ta lấy các công thức của các phần, bỏ các công thức phụ, rồi thêm công thức chính. Số thứ tự lớn hơn số thứ tự lớn nhất của các phần một đơn vị, và $c$ là số lớn nhất trong các số $c$ của các phần. Với $\mathsf{K}_C$, số $c$ còn phải ít nhất là $\operatorname{rk}(C) + 1$.

Có ba *phép toán* trên các tên.

1. *Phép nghịch đảo* $\mathsf{I}_C^k(h)$, trong đó $C$ là một phép hội hoặc bắt đầu bằng $\forall$. Dãy suy diễn cuối gồm $C_k$ và mọi công thức của $\operatorname{End}(h)$ trừ $C$, còn $o$ và $c$ là của $h$. Nếu $\operatorname{rule}(h)$ có công thức chính $C$ thì quy tắc cuối là một phép lặp với phần $\mathsf{I}_C^k(h[k])$. Trong mọi trường hợp khác, quy tắc cuối là $\operatorname{rule}(h)$ với các phần $\mathsf{I}_C^k(h[n])$.
2. *Phép rút gọn* $\mathsf{R}_C(h_0, h_1)$, trong đó $C$ là một phép hội, một công thức với $\forall$, một literal $X(m)$ hoặc một literal đúng không có $X$. Dãy suy diễn cuối của nó gồm các công thức của $\operatorname{End}(h_0)$ trừ $C$ và các công thức của $\operatorname{End}(h_1)$ trừ $\neg C$. Ta đặt
$$ o = o(h_0) \oplus o(h_1) , \qquad c = \max \bigl( c(h_0), c(h_1), \operatorname{rk}(C) \bigr) . $$
Quy tắc cuối được cho bởi trường hợp đầu tiên áp dụng được trong các trường hợp sau.

   (a) Nếu dãy suy diễn cuối là một tiên đề thì quy tắc là tiên đề này.

   (b) Nếu $\operatorname{rule}(h_1)$ có công thức chính $\neg C$ và công thức phụ $\neg C_k$ thì quy tắc là một phép cắt trên $C_k$ với các phần $\mathsf{I}_C^k(h_0)$ và $\mathsf{R}_C(h_0, h_1[0])$.

   (c) Nếu $\operatorname{rule}(h_1)$ là một tiên đề thì quy tắc và các phần là của $h_0$.

   (d) Trong mọi trường hợp còn lại, quy tắc là $\operatorname{rule}(h_1)$ với các phần $\mathsf{R}_C(h_0, h_1[n])$.
3. *Phép khử* $\mathsf{E} h$. Dãy suy diễn cuối là $\operatorname{End}(h)$, ta có $o(\mathsf{E} h) = \omega^{o(h)}$, và $c(\mathsf{E} h)$ là $c(h) - 1$, hoặc là 0 nếu $c(h) = 0$. Nếu $\operatorname{rule}(h)$ là một phép cắt trên $C$ thì quy tắc cuối là một phép lặp với phần $\mathsf{R}_C(\mathsf{E} h[0], \mathsf{E} h[1])$. Trong mọi trường hợp khác, quy tắc cuối là $\operatorname{rule}(h)$ với các phần $\mathsf{E} h[n]$.

Nếu $C$ không có dạng nào trong các dạng ở điểm 2 thì $\neg C$ có một trong các dạng ấy, và $\mathsf{R}_C(h_0, h_1)$ thay cho $\mathsf{R}_{\neg C}(h_1, h_0)$.
:::

Ba phép toán này là các chứng minh của @lem:gent-inversion, @lem:gent-reduction và @thm:gent-cut-elimination, đọc như các chương trình. Các trường hợp từ (a) đến (d) là các trường hợp của bổ đề rút gọn. Trong trường hợp (c), tiên đề $\operatorname{End}(h_1)$ cần đến công thức $\neg C$ của nó, nên $C$ là một literal $X(m)$, và $h_0$ là đủ tốt cho kết quả.

Trong Mục 4.5, một lần khử đi từ $\alpha$ đến $2^\alpha$, còn ở đây một lần khử đi đến $\omega^\alpha$. Ở một phép cắt, các phần có số thứ tự $\gamma < \alpha$, và $2^\gamma \oplus 2^\gamma = 2^{\gamma + 1}$ có thể bằng $2^\alpha$. Phép lặp cần một tiền đề có số thứ tự nhỏ hơn, và $\omega^\gamma \oplus \omega^\gamma$ luôn nhỏ hơn $\omega^\alpha$. Trong cả hai trường hợp, các cận nhận được sau nhiều lần khử vẫn ở dưới $\varepsilon_0$.

@fig:gent-names cho thấy các tên đầu tiên ở trên $\mathsf{E} h$ với $h$ nhỏ của ta.

::: figure fig:gent-names {fig=f13-gent-names width=1.0}
Tên $\mathsf{E} h$ của ví dụ nhỏ cùng với các phần của nó, từ dưới lên trên. Mỗi khung có một tên, quy tắc cuối và số thứ tự của tên đó. Càng đi lên, các khung có số thứ tự càng nhỏ. Khung $\mathsf{I}_C^3(\mathsf{E} \, \mathsf{Comb}(X))$ chọn răng số 3 của cái lược.
:::

::: theorem thm:gent-names (Các phần của một tên) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Các hàm $\operatorname{End}$, $o$, $c$, $\operatorname{rule}$ và $h, n \mapsto h[n]$ là đệ quy nguyên thủy. Lý thuyết $\mathsf{PRA}$ chứng minh rằng với mỗi tên $h$:

1. nếu $\operatorname{rule}(h)$ là một tiên đề thì $\operatorname{End}(h)$ là một tiên đề;
2. trong mọi trường hợp khác, $\operatorname{End}(h)$ chứa công thức chính, nếu quy tắc có công thức chính, và các công thức của $\operatorname{End}(h[n])$ đều thuộc $\operatorname{End}(h)$, trừ công thức phụ của tiền đề số $n$;
3. ta có $o(h[n]) \prec o(h)$ và $c(h[n]) \le c(h)$ với mỗi tiền đề $n$, và một công thức cắt có hạng nhỏ hơn $c(h)$.
:::

::: proof
*Các hàm.* Các hàm $\operatorname{End}$, $o$ và $c$ được cho bằng đệ quy theo biểu thức $h$, còn $\operatorname{rule}(h)$ cần $\operatorname{End}(h)$ và các quy tắc của các phần của biểu thức. Giá trị của một hạng thức với các ký hiệu $0, S, +, \cdot$ là đệ quy nguyên thủy theo mã của hạng thức. Trong $\mathsf{T}(A)$, ta phải biết phần nào của $A$ đúng. Ngoài các lượng từ ở phía trước các tiên đề, các công thức có lượng từ xuất hiện ở đây có các dạng $\exists y \, (n = S(y))$, $\exists z \, (n + S(z) = m)$ và $\forall z \, (n + S(z) \ne m)$. Công thức thứ nhất đúng nếu $n \ne 0$, công thức thứ hai đúng nếu $n < m$, công thức thứ ba đúng nếu $m \le n$, và nhân chứng duy nhất là $n - 1$ hoặc $m - n - 1$. Để tính $h[n]$, phép đệ quy cần các phần $h'[m]$ của những biểu thức $h'$ nhỏ hơn, trong đó $m$ là $n$, 0, 1 hoặc một số được viết trong $h$. Vì vậy ta tính một bảng của mọi $h'[m]$ với $h' \le h$ và $m \le \max(n, h, 1)$, và đây là một phép đệ quy nguyên thủy.

*Các tên cơ bản.* Với bốn dòng cuối của bảng và với các bước theo một quy tắc, các khẳng định là các phép tính trong những chứng minh mà bảng dẫn ra. Đó là các phép quy nạp theo số và theo công thức. Ta kiểm tra $\mathsf{F}(d, \sigma)$ tại một tiên đề, vì ở đó chứng minh của @lem:gent-finite đã dùng một cấu trúc $(\mathbb{N}, M)$. Gọi $\Lambda$ là tập các literal của tiên đề, và giả sử không dạng giá trị nào của một literal trong $\Lambda$ là một literal đúng không có $X$. Khi đó $t$ và $u$ có giá trị bằng nhau mỗi khi $t \ne u$ thuộc $\Lambda$. Bằng quy nạp theo các bước xây dựng quan hệ $\sim$ của @lem:focl-axioms, mọi hạng thức với $t \sim u$ có giá trị bằng nhau. Điều kiện thứ nhất của bổ đề đó không thể xảy ra, vì $\top$ đúng. Trong điều kiện thứ hai, $t = u$ sẽ là một literal đúng. Vậy có $P(\vec t\,)$ và $\neg P(\vec u)$ với các giá trị bằng nhau. Nếu $P$ là ký hiệu $<$ thì một trong hai literal này đúng. Vậy $P$ là $X$, và dạng giá trị chứa $X(n)$ và $\neg X(n)$. Với các quy tắc khác của $d$, các khẳng định đều rõ từ @lem:gent-finite.

Bây giờ ta đi qua các phép toán. Chứng minh là một phép quy nạp theo biểu thức $h$, nên các khẳng định đúng cho các tên ở dưới ký hiệu đầu tiên. Một phép quy nạp trong $\mathsf{PRA}$ không cho phép lượng từ không bị chặn. Vì vậy ta cố định một cận $H$ cho các biểu thức và một số $N$, rồi chứng minh các khẳng định với mọi $h \le H$ và mọi $n \le \max(N, H, 1)$. Phép quy nạp chỉ dùng các phần với những số như vậy, như trong bảng ở trên.

*Phép nghịch đảo.* Đặt $h' = \mathsf{I}_C^k(h)$. Nếu $\operatorname{rule}(h)$ là một tiên đề thì $\operatorname{End}(h)$ là một tiên đề, và tiên đề này không cần $C$, vì $C$ không phải là một literal. Vậy $\operatorname{End}(h')$ là một tiên đề. Nếu công thức chính là $C$ thì $\operatorname{End}(h[k])$ chỉ có các công thức của $\operatorname{End}(h)$ và $C_k$. Sau phép nghịch đảo chỉ còn lại các công thức của $\operatorname{End}(h')$. Số thứ tự là $o(h[k]) \prec o(h) = o(h')$. Trong mọi trường hợp khác, công thức chính không phải là $C$, nên nó thuộc $\operatorname{End}(h')$, và các khẳng định cho $h[n]$ và $h$ cho ta các khẳng định cho $h'[n]$ và $h'$.

*Phép rút gọn.* Đặt $h' = \mathsf{R}_C(h_0, h_1)$. Lưu ý rằng $c(h_0)$ và $c(h_1)$ đều nhiều nhất là $c(h')$.

(a) Không có gì phải chỉ ra.

(b) Dãy $\operatorname{End}(\mathsf{I}_C^k(h_0))$ gồm các công thức của $\operatorname{End}(h')$ và $C_k$. Dãy $\operatorname{End}(h_1[0])$ gồm các công thức của $\operatorname{End}(h_1)$ và $\neg C_k$, nên dãy suy diễn cuối của $\mathsf{R}_C(h_0, h_1[0])$ chỉ có các công thức của $\operatorname{End}(h')$ và $\neg C_k$. Đó đúng là điều cần cho một phép cắt trên $C_k$. Vì $o(h_1[0]) \prec o(h_1)$ nên $o(h_1) \ne 0$. Do đó
$$ o(h_0) \prec o(h_0) \oplus o(h_1) \qquad \text{và} \qquad o(h_0) \oplus o(h_1[0]) \prec o(h_0) \oplus o(h_1) , $$
theo phần 2 của @prop:onot-arithmetization. Các số $c$ không tăng, và $\operatorname{rk}(C_k) < \operatorname{rk}(C) \le c(h')$.

(c) Dãy $\operatorname{End}(h_1)$ là một tiên đề, còn $\operatorname{End}(h')$ thì không. Vậy tiên đề ấy cần công thức $\neg C$. Nếu $C$ là một literal đúng thì $\neg C$ sai, và không tiên đề nào cần nó. Do đó $C = X(m)$, và $X(m)$ thuộc $\operatorname{End}(h_1)$. Công thức này không phải là $\neg C$, nên nó thuộc $\operatorname{End}(h')$. Vậy mọi công thức của $\operatorname{End}(h_0)$ đều thuộc $\operatorname{End}(h')$, kể cả $C$. Khi đó $\operatorname{End}(h_0)$ không phải là tiên đề, nên $\operatorname{rule}(h_0)$ cũng không phải là tiên đề. Phần 2 và phần 3 cho $h_0$ cho ta hai phần này cho $h'$, vì $o(h_0) \preceq o(h')$ và $c(h_0) \le c(h')$.

(d) Công thức chính của $\operatorname{rule}(h_1)$, nếu có, không phải là $\neg C$. Vậy nó thuộc $\operatorname{End}(h')$. Các công thức của $\operatorname{End}(h'[n])$ đều thuộc $\operatorname{End}(h')$, trừ công thức phụ. Số thứ tự giảm vì $o(h_1[n]) \prec o(h_1)$. Một công thức cắt của $\operatorname{rule}(h_1)$ có hạng nhỏ hơn $c(h_1) \le c(h')$.

*Phép khử.* Đặt $h' = \mathsf{E} h$. Trước hết giả sử $\operatorname{rule}(h)$ là một phép cắt trên $C$. Khi đó $\operatorname{rk}(C) < c(h)$, nên $c(h') = c(h) - 1$ và $\operatorname{rk}(C) \le c(h')$. Phần của $h'$ là $g = \mathsf{R}_C(\mathsf{E} h[0], \mathsf{E} h[1])$, và
$$ c(g) = \max \bigl( c(\mathsf{E} h[0]), \; c(\mathsf{E} h[1]), \; \operatorname{rk}(C) \bigr) \le c(h') . $$
Dãy $\operatorname{End}(h[0])$ gồm các công thức của $\operatorname{End}(h)$ và $C$, còn dãy $\operatorname{End}(h[1])$ gồm các công thức của $\operatorname{End}(h)$ và $\neg C$. Vậy $\operatorname{End}(g)$ chỉ có các công thức của $\operatorname{End}(h)$. Hai số thứ tự $\omega^{o(h[0])}$ và $\omega^{o(h[1])}$ đều nhỏ hơn $\omega^{o(h)}$, và tổng tự nhiên của chúng cũng vậy (phần 3 của @prop:onot-arithmetization). Trong mọi trường hợp khác, quy tắc là quy tắc của $h$ và không phải là phép cắt. Số thứ tự giảm vì $\omega^x$ tăng ngặt.
:::

Phép khử tác động lên mọi phép cắt, dù hạng của phép cắt ấy là bao nhiêu. Một phép cắt trên một công thức có hạng nhỏ cũng biến mất, và trường hợp (b) đặt vào chỗ của nó các phép cắt có hạng còn nhỏ hơn nữa. Một phép cắt trên một literal không để lại phép cắt mới nào, vì trường hợp (b) không thể xảy ra. Vậy số $c$ giảm một đơn vị với mỗi ký hiệu $\mathsf{E}$, cho đến khi nó bằng 0. Nếu $c(h) = 0$ thì không tên nào ở trên $h$ có quy tắc là một phép cắt.

::: example ex:gent-names (Tên nhỏ không còn phép cắt)
Tên $h$ trong @eq:gent-small-name có $c(h) = 2$, vì $\operatorname{rk}(C) = 1$. Vậy $\mathsf{E}\mathsf{E} h$ không có phép cắt nào. Ta đi lên từ tên này và ở mỗi quy tắc ta lấy tiền đề đầu tiên. Chương trình của mục tiếp theo cho ra danh sách này.

| Bước | Quy tắc cuối | Số thứ tự |
| --- | --- | --- |
| 0 | phép lặp | $\omega^{\omega^{\omega + 1}}$ |
| 1 | phép lặp | $\omega^{\omega^\omega + \omega}$ |
| 2 | phép lặp | $\omega^{\omega^\omega + 1} + \omega^{\omega^\omega}$ |
| 3 | tồn tại, số 2 | $\omega^{\omega^6}$ |
| 4 | và | $\omega^{\omega^5}$ |
| 5 | tồn tại, số 1 | $\omega^{\omega^4}$ |
| 6 | và | $\omega^{\omega^3}$ |
| 7 | tồn tại, số 0 | $\omega^{\omega^2}$ |
| 8 | và | $\omega^\omega$ |
| 9 | tiên đề | $\omega$ |

Bước 0 có tên $\mathsf{E}\mathsf{E} h$. Quy tắc cuối của $\mathsf{E} h$ là một phép lặp, và ký hiệu $\mathsf{E}$ ở ngoài chuyển tiếp phép lặp ấy. Vậy bước 1 có tên $\mathsf{E} \, \mathsf{R}_C(\mathsf{E} \, \mathsf{Comb}(X), \mathsf{E} \, \mathsf{Ex}^3(\mathsf{Id}(X(3))))$. Bây giờ ở dưới ký hiệu $\mathsf{E}$ bên ngoài có một phép cắt trên $X(3)$, theo trường hợp (b). Ký hiệu $\mathsf{E}$ bên ngoài biến phép cắt này thành thêm một phép rút gọn, và bước 2 có tên
$$ \mathsf{R}_{X(3)} \bigl( \mathsf{E} \, \mathsf{I}_C^3 (\mathsf{E} \, \mathsf{Comb}(X)) , \; \mathsf{E} \, \mathsf{R}_C(\mathsf{E} \, \mathsf{Comb}(X), \mathsf{E} \, \mathsf{Id}(X(3))) \bigr) . $$
Tên bên phải trong dấu ngoặc có dãy suy diễn cuối là một tiên đề, và tiên đề này cần $\neg X(3)$. Đây là trường hợp (c), nên quy tắc và các phần đến từ tên bên trái. Ở đó phép nghịch đảo gặp quy tắc ω và trả lời bằng một phép lặp. Phần của phép lặp này thuộc về răng số 3. Các bước từ 3 đến 9 đi qua răng này, với các chiều cao vốn là $6, 5, \dots, 0$. Dãy suy diễn cuối của bước 9 là $X(0), X(3), \neg X(0)$.
:::

Các số thứ tự này lớn hơn nhiều so với chiều cao của cây. Điều này không gây hại. Chúng chỉ cần giảm ở mỗi bước, và một cái máy phải tính được chúng.

## Tính phi mâu thuẫn của số học Peano

Công thức $\mathrm{Prf}_{\mathsf{PA}}(p, \ulcorner A \urcorner)$ nói rằng $p$ là mã của một chứng minh của $A$ trong $\mathsf{PA}$ (@eq:hilp-prf). Như trong Chương 1, ta có thể dùng $0 = 1$ ở chỗ của $\bot$ trong $\mathrm{Con}_{\mathsf{PA}}$.

::: theorem thm:gent-consistency (Định lý Gentzen) {lean="none: Mathlib không có lý thuyết PRA"}
Có một ký hiệu hàm $d$ của $\mathsf{PRA}$ sao cho
$$ \mathsf{PRA} \vdash \; \mathrm{Prf}_{\mathsf{PA}}(p, \ulcorner 0 = 1 \urcorner) \rightarrow \operatorname{Code}(d(p, i)) \wedge d(p, i + 1) \prec d(p, i) . $$ {#eq:gent-descent}
Vậy $\mathsf{PRA}$ cùng với nguyên lý giảm cho $d$ (@def:onot-descent) chứng minh $\mathrm{Con}_{\mathsf{PA}}$.
:::

::: proof
Cho $p$ là một chứng minh của $0 = 1$ trong $\mathsf{PA}$. Theo nhận xét sau @prop:gent-calculus, một hàm đệ quy nguyên thủy tìm được các tiên đề $B_1, \dots, B_k$ của $\mathsf{PA}$ và một phép suy dẫn hữu hạn $e$ của $\neg B_1, \dots, \neg B_k, 0 = 1$. Giả sử $\sigma$ đặt 0 vào chỗ của mỗi biến tự do xuất hiện trong $e$. Như trong chứng minh của @thm:gent-embedding, ta cắt lần lượt từng tiên đề, với các tên $\mathsf{T}(B_j)$ và $\mathsf{Ind}(B_j)$. Như vậy ta được một tên $g$ mà dãy suy diễn cuối của nó không có công thức nào khác ngoài $\bar{0} = \bar{1}$. Bây giờ ta định nghĩa
$$ h_0 = \mathsf{E} \cdots \mathsf{E} \, g \;\; \text{với } c(g) \text{ ký hiệu } \mathsf{E} , \qquad h_{i + 1} = h_i[0] , \qquad d(p, i) = o(h_i) . $$
Nếu $p$ không phải là một chứng minh của $0 = 1$ thì đặt $d(p, i) = 0$. Theo @thm:gent-names, $d$ là đệ quy nguyên thủy.

Ta chỉ ra bằng quy nạp theo $i$ rằng $c(h_i) = 0$ và $\operatorname{End}(h_i)$ không có công thức nào khác ngoài $\bar{0} = \bar{1}$. Với $i = 0$, điều này đúng theo cách chọn $h_0$. Giả sử điều này đúng với $i$, và hãy xét $\operatorname{rule}(h_i)$.

1. Quy tắc này không phải là một tiên đề, vì $\bar{0} = \bar{1}$ là một literal sai không có $X$.
2. Nó không phải là một quy tắc cho $\wedge$, $\vee$, $\forall$ hay $\exists$. Nếu không thế, công thức chính của nó sẽ thuộc $\operatorname{End}(h_i)$, mà ở đó chỉ có literal.
3. Nó không phải là một phép cắt. Nếu không thế, công thức cắt sẽ có hạng nhỏ hơn $c(h_i) = 0$.

Vậy nó là quy tắc lặp. Theo @thm:gent-names, tên $h_{i + 1} = h_i[0]$ lại thỏa mãn khẳng định này, và $o(h_{i + 1}) \prec o(h_i)$. Khẳng định là đệ quy nguyên thủy theo $p$ và $i$, nên đây là một phép quy nạp mà $\mathsf{PRA}$ cho phép. Như vậy @eq:gent-descent được chứng minh.

Nguyên lý giảm cho $d$ nói rằng với mỗi $p$ có một $i$ mà ở đó $d(p, i)$ hoặc $d(p, i + 1)$ không phải là mã, hoặc $d(p, i + 1) \prec d(p, i)$ sai. Vậy không có $p$ nào là một chứng minh của $0 = 1$.
:::

Một chứng minh của $0 = 1$ sẽ cho ta một cái máy nói “phép lặp” ở mỗi bước, mãi mãi, trong khi các số thứ tự giảm. Chứng minh này không dùng đối tượng vô hạn nào, và nó không dùng tính đúng của các công thức có nhiều lượng từ. Những công thức như vậy chỉ là các biểu thức hữu hạn mà một chương trình xử lý. Điều duy nhất vượt ra ngoài $\mathsf{PRA}$ là câu nói rằng dãy các mã này không thể giảm mãi mãi. Chứng minh cũng dùng được cho $\mathsf{PA}(X)$ theo cùng một cách.

::: corollary cor:gent-not-provable (Điều mà $\mathsf{PA}$ không chứng minh) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Giả sử $\mathsf{PA}$ phi mâu thuẫn.

1. Lý thuyết $\mathsf{PA}$ không chứng minh nguyên lý giảm cho hàm $d$ của @thm:gent-consistency. Lý thuyết $\mathsf{PRA}$ cũng không chứng minh nguyên lý ấy.
2. Có một công thức $D(x)$ của số học, không có $X$ nhưng có thể có thêm một biến tự do, sao cho $\mathsf{PA}$ không chứng minh $\mathrm{TI}(\varepsilon_0, D)$.
:::

::: proof

1. Lý thuyết $\mathsf{PA}$ chứa $\mathsf{PRA}$ theo nghĩa của @def:hilp-contains-pra. Nếu $\mathsf{PA}$ chứng minh bản dịch của nguyên lý giảm cho $d$ thì nó sẽ chứng minh $\mathrm{Con}_{\mathsf{PA}}^{\circ}$, theo @thm:gent-consistency. Điều này mâu thuẫn với @thm:hilp-second. Nếu $\mathsf{PRA}$ chứng minh nguyên lý ấy thì $\mathsf{PA}$ sẽ chứng minh bản dịch của nó.
2. Lấy công thức $D$ của @lem:onot-ti-descent cho hàm $d$. Lý thuyết $\mathsf{PA}$ với tiên đề $\mathrm{TI}(\varepsilon_0, D)$ chứng minh nguyên lý giảm cho $d$. Theo phần 1, tiên đề này không phải là một định lý.
:::

Hãy so sánh điều này với các phần khác của chương. @thm:gent-lower nói rằng với mỗi $\alpha$ riêng lẻ nhỏ hơn $\varepsilon_0$, $\mathsf{PA}$ chứng minh $\mathrm{TI}(\alpha, D)$. @thm:gent-ordinal nói rằng $\mathsf{PA}(X)$ không chứng minh $\mathrm{TI}(\varepsilon_0, X)$, và chứng minh của nó không dùng định lý bất toàn. Hệ quả trên nói về một công thức $D$ của số học, và điều này nhiều hơn điều mà định lý ấy nói. @fig:gent-square đặt các kết quả cạnh nhau.

::: figure fig:gent-square {fig=f13-gent-square width=1.0}
Những gì $\mathsf{PA}$ chứng minh và những gì nó không chứng minh. Ở hàng trên, $\mathsf{PA}$ chứng minh từng trường hợp riêng lẻ, theo @thm:gent-lower ở bên trái và theo @lem:hilp-computes ở bên phải. Ở hàng dưới, tất cả các trường hợp được đặt vào một câu, và $\mathsf{PA}$ không chứng minh câu ấy. Lý do là @cor:gent-not-provable và @thm:hilp-second. Mũi tên là @thm:gent-consistency.
:::

::: pitfall pit:gent-what-is-proved (Điều gì đã được chứng minh?)
@thm:gent-consistency không nói rằng $\mathsf{PA}$ phi mâu thuẫn một cách vô điều kiện. Định lý nói rằng tính phi mâu thuẫn suy ra được từ một nguyên lý, và một phần lớn của định lý được chứng minh trong $\mathsf{PRA}$. Trong @thm:onot-order-type, ta đã chứng minh rằng các mã được sắp thứ tự tốt, nhưng đó là một chứng minh trong lý thuyết tập hợp. Theo hệ quả trên, không chứng minh nào của nguyên lý ấy thực hiện được trong $\mathsf{PA}$, nếu $\mathsf{PA}$ phi mâu thuẫn. Theo @thm:hilp-second, mỗi chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn đều dùng một điều gì đó mà $\mathsf{PA}$ không chứng minh. Chứng minh của Gentzen cho thấy chính xác điều gì là đủ: một câu về một hàm tính được.
:::

::: check chk:gent-names

1. Nêu quy tắc cuối và các phần của $\mathsf{E}\mathsf{E}\,\mathsf{Id}(\forall x \, X(x))$. Tên này có số thứ tự nào?
2. Vì sao trường hợp (b) không thể xảy ra nếu $C$ là một literal?
3. Trong chứng minh của @thm:gent-consistency, vì sao $\operatorname{End}(h_0)$ không chứa phủ định của tiên đề nào của $\mathsf{PA}$?
4. Bước nào của chứng minh sẽ hỏng nếu $o(\mathsf{E} h)$ là $o(h)$?
:::
