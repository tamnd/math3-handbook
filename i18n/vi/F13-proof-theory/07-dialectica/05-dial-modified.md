---
title: "Các phiếm hàm làm bằng chứng"
source: content/F13-proof-theory/07-dialectica/05-dial-modified.md
source_hash: "6867030d"
translator: agent
reviewed_by: ""
---

Một vật hiện thực hóa theo nghĩa của Kleene là một số, và có thể đưa bất kỳ số nào vào bất kỳ chương trình nào. Chương trình cho “nếu $A$ thì $B$” có thể gặp một đầu vào không phải là bằng chứng cho $A$, và khi đó nó có thể chạy mãi mãi. Ta có thể có một loại bằng chứng an toàn ngay nhờ hình thức của nó không? F7 có sẵn công cụ: các kiểu. Một hạng thức có kiểu $\mathbb{N} \to \mathbb{N}$ chỉ áp dụng được cho các số, và mỗi phép tính trong Hệ T đều kết thúc (@thm:indt-system-t-sn). Vậy ta lấy các hạng thức của Hệ T làm bằng chứng, và ta cần một lý thuyết nói về các hàm.

## Số học trong mọi kiểu hữu hạn

Các kiểu và các hạng thức là của Hệ T (@def:indt-system-t). Một kiểu là $\mathbb{N}$ hoặc $\sigma \to \tau$, và các hạng thức được lập từ các biến nhờ $0$, $S$, các hàm đệ quy nguyên thủy $R_\sigma$ (recursor), phép áp dụng và $\lambda$. *Bậc* của $\mathbb{N}$ là 0, và bậc của $\sigma \to \tau$ là số lớn hơn trong hai số: bậc của $\tau$, và bậc của $\sigma$ cộng một. Vậy các hàm trên các số có bậc 1, và một đối tượng nhận một hàm như vậy làm đối số có bậc 2 trở lên (@fig:dial-types).

::: figure fig:dial-types {fig=f13-dial-types width=0.95}
Các kiểu dưới dạng cây. Nhánh phải dẫn đến giá trị, nhánh trái dẫn đến đối số. Bậc của một kiểu là số nhánh trái lớn nhất trên một đường đi từ gốc đến một lá. Dưới mỗi cây là một đối tượng của chương này có kiểu ấy.
:::

Hai hạng thức *chuyển đổi được* cho nhau nếu ta đi được từ hạng thức này đến hạng thức kia bằng các bước β, các bước η (tức là $\lambda x . \, t x \to t$ với $x$ không tự do trong $t$) và các bước của hàm đệ quy nguyên thủy $R_\sigma$, theo chiều xuôi hoặc chiều ngược, tại bất kỳ chỗ nào bên trong hạng thức.

::: definition def:dial-ha-omega (Số học Heyting trong mọi kiểu hữu hạn) {lean="none: Mathlib không có số học trực giác"}
Lý thuyết $\mathsf{HA}^\omega$ có một danh sách biến cho mỗi kiểu và có các hạng thức của Hệ T. Các công thức nguyên tử của nó là $\bot$ và các đẳng thức $s = t$ giữa các hạng thức có kiểu $\mathbb{N}$. Các công thức được lập bằng $\wedge$, $\vee$, $\rightarrow$ và bằng các lượng từ $\forall x^\sigma$ và $\exists x^\sigma$ cho mỗi kiểu $\sigma$. Các quy tắc và tiên đề là của @def:dial-heyting-arithmetic với những thay đổi sau.

1. Các quy tắc cho lượng từ dùng được cho mỗi kiểu. Trong $\forall$E và $\exists$I, hạng thức phải có cùng kiểu với biến.
2. Các quy tắc cho đẳng thức và quy tắc quy nạp chỉ liên quan đến các hạng thức và các biến có kiểu $\mathbb{N}$.
3. Các công thức chỉ khác nhau ở những hạng thức chuyển đổi được cho nhau được xem là cùng một công thức. Quy ước này thay cho các đẳng thức định nghĩa.
:::

Mỗi hàm đệ quy nguyên thủy theo nghĩa thông thường được cho bởi một hạng thức của Hệ T có dùng $R_{\mathbb{N}}$, và khi đó các đẳng thức định nghĩa của nó đúng nhờ phép chuyển đổi. Vậy ta có thể đọc mỗi công thức của $\mathsf{HA}$ như một công thức của $\mathsf{HA}^\omega$, và mỗi định lý của $\mathsf{HA}$ là một định lý của $\mathsf{HA}^\omega$. Ta cũng viết $s + t$, $s \le t$ và những cách viết tương tự cho các hạng thức. Mọi câu của $\mathsf{HA}^\omega$ đều có một nghĩa trong *mô hình chuẩn*, trong đó $\sigma \to \tau$ là tập mọi hàm từ $\sigma$ đến $\tau$. Các định lý đều đúng trong mô hình này.

Một đẳng thức giữa các hàm không phải là một công thức. Ta có thể viết $\forall x^{\mathbb{N}} \, (f x = g x)$ thay cho nó. Nhưng $\mathsf{HA}^\omega$ không nói rằng các hàm bằng nhau cho các kết quả bằng nhau: *tiên đề ngoại diên* (extensionality)
$$ \forall F^{(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}} \; \forall f, g \; \bigl( \forall x^{\mathbb{N}} \, (f x = g x) \rightarrow F f = F g \bigr) $$ {#eq:dial-extensionality}
không nằm trong số các tiên đề. Trong @sec:dial-soundness ta sẽ thấy vì sao.

## Các danh sách hạng thức và định nghĩa theo trường hợp

Từ đây trở đi, một chữ cái như $u$ có thể đại diện cho một danh sách hữu hạn các biến $u_1, \dots, u_k$ có kiểu bất kỳ, kể cả danh sách rỗng. Khi đó $\forall u$ là một danh sách lượng từ. Nếu $t$ là một danh sách $t_1, \dots, t_m$ thì $t u$ là danh sách các hạng thức $t_i u_1 \cdots u_k$. Với mỗi kiểu $\sigma$ có một hạng thức đóng $0^\sigma$, là hàm hằng có giá trị 0. Ta dùng nó ở những chỗ mà giá trị không quan trọng.

::: lemma lem:dial-lists (Phân biệt trường hợp và đệ quy cho các danh sách) {lean="none: Mathlib không có Hệ T"}

1. Với mỗi danh sách kiểu, có một hạng thức $\operatorname{if}(z, a, b)$, trong đó $z$ có kiểu $\mathbb{N}$ còn $a$, $b$ là các danh sách có các kiểu này, sao cho $\operatorname{if}(0, a, b)$ chuyển đổi được thành $a$ và $\operatorname{if}(S z, a, b)$ chuyển đổi được thành $b$.
2. Với các danh sách $a$ và $g$ có các kiểu thích hợp, có một danh sách hạng thức $r(z)$ sao cho $r(0)$ chuyển đổi được thành $a$ và $r(S z)$ chuyển đổi được thành $g z \, r(z)$.
:::

::: proof
*Phần 1.* Với một kiểu $\sigma$, lấy $R_\sigma \, a \, (\lambda k . \lambda r . \, b) \, z$. Với một danh sách, hãy làm như vậy cho từng phần tử.

*Phần 2.* Nếu danh sách chỉ có một phần tử thì lấy $R_\sigma \, a \, g \, z$. Trong trường hợp tổng quát, phần tử $r_i(S z)$ có thể cần mọi phần tử của $r(z)$. Ta gói danh sách vào một hàm. Mỗi kiểu $\sigma_i$ có dạng $\rho_{i} \to \mathbb{N}$ với một danh sách $\rho_i$ gồm các kiểu của các đối số. Một danh sách $b_1, \dots, b_k$ có các kiểu này được gói thành hàm
$$ \lambda j \, w_1 \cdots w_k . \, (b_1 w_1 \text{ nếu } j = 1, \ b_2 w_2 \text{ nếu } j = 2, \ \dots) , $$
trong đó mỗi $w_i$ là một danh sách biến có các kiểu $\rho_i$. Giá trị của hàm này là một số, nên phần 1 với kiểu $\mathbb{N}$ cho ta việc phân biệt trường hợp. Từ một danh sách đã gói $h$, ta lấy lại phần tử thứ $i$ dưới dạng $\lambda w_i . \, h \, \underline{i} \, 0 \cdots w_i \cdots 0$. Nếu $h$ là danh sách $b$ đã gói thì hạng thức này chuyển đổi được thành $\lambda w_i . \, b_i w_i$, và nhờ các bước η, thành $b_i$. Bây giờ hãy dùng hàm đệ quy nguyên thủy $R$ cho kiểu duy nhất của các danh sách đã gói. Trong mỗi bước, hãy lấy các phần tử ra, áp dụng $g$, rồi gói các kết quả lại.
:::

Một công thức $P$ không có lượng từ và không có $\vee$ có một *hạng thức đặc trưng* $\chi_P$ có kiểu $\mathbb{N}$, như trong @lem:hilp-indicator: giá trị của nó là 1 nếu $P$ đúng và là 0 nếu $P$ sai. Vậy $\operatorname{if}(\chi_P, a, b)$ là $a$ nếu $P$ sai, và là $b$ nếu $P$ đúng. Trong $\mathsf{HA}^\omega$, ta sẽ chỉ dùng cụm từ “không có lượng từ” cho các công thức mà cũng không có $\vee$. Việc này không làm mất gì, vì với các $P$ và $Q$ như vậy, $P \vee Q$ tương đương với $\neg P \rightarrow Q$.

## Tính hiện thực hóa được cải biên

::: definition def:dial-modified-realizability (Tính hiện thực hóa được cải biên) {lean="none: Mathlib không có số học trực giác"}
Với mỗi công thức $A$ của $\mathsf{HA}^\omega$ và một danh sách hạng thức $t$ có các kiểu chỉ phụ thuộc vào $A$, **tính hiện thực hóa được cải biên** (modified realizability) cho ta công thức “$t$ *hiện thực hóa cải biên* $A$”, viết bằng ký hiệu là $t \mathrel{\mathbf{mr}} A$, theo các mệnh đề sau.

1. Với một công thức nguyên tử $A$, danh sách là rỗng, và công thức là chính $A$.
2. Công thức $s, t \mathrel{\mathbf{mr}} (A \wedge B)$ là $(s \mathrel{\mathbf{mr}} A) \wedge (t \mathrel{\mathbf{mr}} B)$.
3. Công thức $z, s, t \mathrel{\mathbf{mr}} (A \vee B)$ là $(z = 0 \rightarrow s \mathrel{\mathbf{mr}} A) \wedge (\neg \, z = 0 \rightarrow t \mathrel{\mathbf{mr}} B)$.
4. Công thức $t \mathrel{\mathbf{mr}} (A \rightarrow B)$ là $\forall u \, (u \mathrel{\mathbf{mr}} A \rightarrow t u \mathrel{\mathbf{mr}} B)$.
5. Công thức $t \mathrel{\mathbf{mr}} \forall x \, A(x)$ là $\forall x \, (t x \mathrel{\mathbf{mr}} A(x))$.
6. Công thức $s, t \mathrel{\mathbf{mr}} \exists x \, A(x)$ là $t \mathrel{\mathbf{mr}} A(s)$.
:::

Hãy so sánh mệnh đề 4 với mệnh đề của Kleene. Ở đây một đầu vào $u$ có đúng kiểu cần thiết, và $t u$ luôn có một giá trị. Nhưng giá trị này chỉ chắc chắn là bằng chứng cho $B$ khi $u$ là bằng chứng cho $A$. Công thức $t \mathrel{\mathbf{mr}} A$ không chứa $\vee$ và cũng không chứa $\exists$. Ta gọi các công thức như vậy là các công thức *phi $\exists$* ($\exists$-free). Với một công thức $A$ phi $\exists$, danh sách là rỗng và $\mathrel{\mathbf{mr}} A$ là chính $A$, như bạn thấy từ các mệnh đề.

::: example ex:dial-even-modified (Chẵn hoặc lẻ, có kiểu)
Một vật hiện thực hóa cải biên của $E$ trong @eq:dial-even là một danh sách ba hàm $z, h, k$ có kiểu $\mathbb{N} \to \mathbb{N}$ với
$$ \forall x \, \bigl( (z x = 0 \rightarrow x = 2 \cdot h x) \wedge (\neg \, z x = 0 \rightarrow x = 2 \cdot k x + 1) \bigr) . $$
Lấy lần lượt các hạng thức cho $\operatorname{rem}$, $\operatorname{half}$ và $\operatorname{half}$. Với $x = 7$, chúng có các giá trị 1, 3 và 3. Giá trị của $h$ không được dùng khi $x$ lẻ, nhưng nó phải tồn tại, vì mỗi hạng thức đều có một giá trị.
:::

Với hai nguyên lý vượt ra ngoài $\mathsf{HA}^\omega$, ta có ngay các vật hiện thực hóa mà không mất gì. *Tiên đề chọn* và *tính độc lập của các tiền đề phi $\exists$* là các lược đồ
$$ \mathsf{AC}: \ \forall x \, \exists y \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x) , \qquad \mathsf{IP}_{\mathrm{ef}}: \ (B \rightarrow \exists y \, A(y)) \rightarrow \exists y \, (B \rightarrow A(y)) , $$ {#eq:dial-choice}
với $x$ và $y$ có kiểu bất kỳ, $B$ không có $\exists$ và $\vee$, và $y$ không tự do trong $B$.

::: theorem thm:dial-modified (Tính đúng của tính hiện thực hóa được cải biên) {lean="none: Mathlib không có số học trực giác"}
Nếu $\mathsf{HA}^\omega$ với $\mathsf{AC}$ và $\mathsf{IP}_{\mathrm{ef}}$ chứng minh $A$ thì có một danh sách $t$ gồm các hạng thức của Hệ T, không có biến tự do nào ngoài các biến tự do của $A$, sao cho $\mathsf{HA}^\omega$ chứng minh $t \mathrel{\mathbf{mr}} A$.
:::

::: proof
Ta chỉ ra nhiều hơn. *Giả sử $A_1, \dots, A_m \vdash B$ trong lý thuyết lớn hơn. Khi đó có các hạng thức $t(\vec{u})$ sao cho $\mathsf{HA}^\omega$ chứng minh $t(\vec{u}) \mathrel{\mathbf{mr}} B$ từ các giả thiết $u_i \mathrel{\mathbf{mr}} A_i$.* Nếu các hạng thức cho một tiền đề có những biến tự do không xuất hiện trong kết luận thì ta đặt $0^\sigma$ vào chỗ của chúng.

Các hạng thức chính là các hạng thức trong chứng minh của @thm:dial-realizability, được viết với các kiểu. Với giả thiết $A_i$, lấy $u_i$. Với $\wedge$, nối hai danh sách hoặc lấy một phần. Với quy tắc đưa vào $\vee$, lấy $0, t, 0^\sigma$ hoặc $\underline{1}, 0^\sigma, t$. Với quy tắc loại bỏ $\vee$, cho $z, a, b$ ứng với $A \vee B$, và cho $t_1(v)$ và $t_2(w)$ ứng với hai phép suy dẫn của $C$. Lấy $\operatorname{if}(z, t_1(a), t_2(b))$. Trong $\mathsf{HA}^\omega$, ta có $z = 0$ hoặc $z = S(z')$ với một $z'$ nào đó. Trong cả hai trường hợp, @lem:dial-lists và mệnh đề cho $\vee$ cho thấy rằng danh sách này hiện thực hóa $C$. Với $\rightarrow$, lấy $\lambda v . \, t_1(v)$ và phép áp dụng $t_1 t_2$. Với $\forall$, lấy $\lambda x . \, t$ và phép áp dụng $t s$. Với quy tắc đưa vào $\exists$, lấy $s, t$, và với quy tắc loại bỏ $\exists$, đặt hai phần vào $t_1$. Với quy tắc cho $\bot$, các giả thiết của khẳng định dẫn đến $\bot$ trong $\mathsf{HA}^\omega$, nên $0^\sigma$ hiện thực hóa kết luận. Với các quy tắc cho đẳng thức, lấy danh sách rỗng và $t_2$. Ở đây, quy tắc cho đẳng thức của $\mathsf{HA}^\omega$ dẫn từ $t_2 \mathrel{\mathbf{mr}} A(s)$ đến $t_2 \mathrel{\mathbf{mr}} A(s')$. Các hạng thức chuyển đổi được cho nhau trong một công thức dẫn đến các hạng thức chuyển đổi được cho nhau trong khẳng định. Các tiên đề về $S$ là phi $\exists$, nên chúng tự hiện thực hóa chính mình với danh sách rỗng.

*Quy nạp.* Cho $a$ ứng với $A(0)$ và $t_2(x, v)$ ứng với phép suy dẫn của $A(S(x))$ từ $A(x)$. Theo phần 2 của @lem:dial-lists, có một danh sách $r(x)$ với $r(0) = a$ và $r(S x) = t_2(x, r(x))$. Quy tắc quy nạp cho công thức $r(x) \mathrel{\mathbf{mr}} A(x)$ cho ta $r(s) \mathrel{\mathbf{mr}} A(s)$.

*Hai nguyên lý.* Một vật hiện thực hóa của $\forall x \, \exists y \, A(x, y)$ là một danh sách $Y, T$ với $\forall x \, (T x \mathrel{\mathbf{mr}} A(x, Y x))$. Giống nhau đến từng ký hiệu, đây cũng chính là điều kiện để $Y, T$ hiện thực hóa $\exists Y \, \forall x \, A(x, Y x)$. Vậy hàm đồng nhất hiện thực hóa $\mathsf{AC}$. Với $\mathsf{IP}_{\mathrm{ef}}$, danh sách cho $B$ là rỗng. Một vật hiện thực hóa của tiền đề là một danh sách $s, t$ với $B \rightarrow t \mathrel{\mathbf{mr}} A(s)$, và công thức này cũng nói rằng $s, t$ hiện thực hóa kết luận.
:::

Trong lý thuyết tập hợp, tiên đề chọn khẳng định rằng một hàm tồn tại, và không đưa ra quy tắc nào cho hàm ấy. Ở đây, bằng chứng cho “với mọi $x$ có một $y$” đã *là* một hàm rồi, nên không còn gì để chọn.

Còn các chứng minh cổ điển thì sao? Với $\mathsf{PA}$, ta cần một cách đọc $\neg \neg \exists y \, P(y)$ giữ lại được nhân chứng. Tính hiện thực hóa được cải biên không làm được việc này. Công thức $\neg A$ luôn có danh sách rỗng làm bằng chứng, nên một nhân chứng ở bên trong bị mất. Và nguyên lý Markov không có vật hiện thực hóa cải biên nào (@exr:dial-markov-modified). Mục tiếp theo sửa chữa điều này bằng một danh sách hạng thức thứ hai.

::: check chk:dial-modified

1. Các hạng thức trong một vật hiện thực hóa cải biên của $\forall x^{\mathbb{N}} \, \exists y^{\mathbb{N}} \, A(x, y) \rightarrow \exists z^{\mathbb{N}} \, B(z)$ có những kiểu nào, nếu $A$ và $B$ là các đẳng thức?
2. Bậc của kiểu $((\mathbb{N} \to \mathbb{N}) \to \mathbb{N}) \to \mathbb{N}$ là bao nhiêu? Hãy vẽ cây của nó.
3. Vì sao một hạng thức hiện thực hóa cải biên một công thức luôn có một giá trị, còn một vật hiện thực hóa của Kleene có thể chạy mãi mãi trên một số đầu vào?
:::
