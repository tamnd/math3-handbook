---
title: "Các mô hình với các số chuẩn"
source: content/F13-proof-theory/10-second-order-arithmetic/03-soar-omega-models.md
source_hash: "6ac5009b"
translator: agent
reviewed_by: ""
---

Làm thế nào để chỉ ra rằng $\mathsf{RCA}_0$ *không* chứng minh một định lý nào đó? Ta đưa ra một mô hình trong đó định lý ấy sai. Một mô hình có các số và các tập hợp, và không ai bắt ta phải lấy các số không chuẩn. Trong mục này, ta giữ các số chuẩn $\mathbb{N}$ và chỉ chọn các tập hợp.

## Các họ tập hợp

::: definition def:soar-omega-model (ω-mô hình) {lean="none: dự kiến làm trong mô đun Lean của chương này, và chưa được làm"}
Một **ω-mô hình** là một họ khác rỗng $\mathcal{S}$ gồm các tập con của $\mathbb{N}$. Một câu của $\mathcal{L}_2$ đúng trong $\mathcal{S}$ nếu nó đúng trong cấu trúc $(\mathbb{N}, \mathcal{S})$. Trong cấu trúc này, các biến dành cho số chạy trên $\mathbb{N}$ với $S$, $+$, $\cdot$ và $<$ thông thường, và các biến tập hợp chạy trên $\mathcal{S}$.
:::

Chữ ω là tên cũ của tập các số tự nhiên. Ở đây, từ “mô hình” được dùng cho mỗi họ như vậy, chứ không chỉ khi có một lý thuyết đúng trong họ ấy. Ta nói “một ω-mô hình *của* $T$” nếu mọi tiên đề của $T$ đều đúng.

Một câu không có biến tập hợp có cùng một giá trị chân lý trong mọi ω-mô hình, vì các số là như nhau. Tiên đề quy nạp cũng đúng trong mỗi ω-mô hình, và phép quy nạp cho mỗi công thức cũng vậy. Thật vậy, nếu có một $n$ nào đó không thỏa mãn $A(n)$ thì có một $n$ nhỏ nhất như vậy trong số các số tự nhiên chuẩn. Số này khác 0, và do đó bước từ $n - 1$ đến $n$ thất bại. Lập luận này diễn ra ở bên ngoài lý thuyết. Nó dùng việc mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất, đối với *mọi* tập, kể cả những tập không thuộc $\mathcal{S}$.

Vậy với một ω-mô hình, chỉ có tiên đề nội hàm là điều phải xét. Đối với tiên đề nội hàm đệ quy, câu trả lời mang tên của A. Turing.

::: definition def:soar-turing-ideal (Iđêan Turing) {lean="none: dự kiến làm trong mô đun Lean của chương này, và chưa được làm"}
Một **iđêan Turing** là một họ khác rỗng $\mathcal{S}$ gồm các tập con của $\mathbb{N}$ với hai tính chất:

1. nếu $X \in \mathcal{S}$ và $Y \le_T X$ thì $Y \in \mathcal{S}$;
2. nếu $X \in \mathcal{S}$ và $Y \in \mathcal{S}$ thì $X \oplus Y \in \mathcal{S}$.
:::

Nhắc lại từ F5 rằng $Y \le_T X$ có nghĩa là: có một chương trình quyết định $Y$ nếu nó được phép hỏi một [[oracle-machine|lời sấm]] về các phần tử của $X$ (@def:ahier-turing-reducible). Tính chất thứ nhất nói rằng họ này chứa tất cả những gì tính được từ một phần tử của nó. Tính chất thứ hai cho phép ta hỏi hai phần tử cùng một lúc.

::: example ex:soar-three-ideals (Ba iđêan và một họ không phải là iđêan)

1. Họ $\mathrm{REC}$ gồm mọi tập tính được là một iđêan Turing. Đó là iđêan nhỏ nhất: một iđêan có một phần tử $X$ nào đó, và mỗi tập tính được $Y$ thỏa mãn $Y \le_T X$.
2. Với mỗi tập $X$, họ gồm mọi $Y$ với $Y \le_T X$ là một iđêan, vì $Y \oplus Z \le_T X$ nếu $Y \le_T X$ và $Z \le_T X$. Đó là một họ đếm được, vì chỉ có đếm được chương trình.
3. Họ gồm mọi tập con của $\mathbb{N}$ là một iđêan.
4. Các tập c.e. không tạo thành một iđêan. Tập $K$ là một trong số đó, và phần bù của nó tính được từ $K$, nhưng phần bù ấy không là c.e.
:::

@fig:soar-ideals vẽ một iđêan như một vùng.

::: figure fig:soar-ideals {fig=f13-soar-ideals width=0.8}
Một iđêan Turing giữa tất cả các tập hợp. Một tập đứng ở trên một tập khác nếu từ tập thứ nhất tính được tập thứ hai. Các tập tính được ở dưới cùng. Một tập thuộc vùng này kéo theo tất cả những gì ở dưới nó, và hai tập thuộc vùng này kéo theo phép nối của chúng. Vùng này không nhất thiết có một điểm cao nhất.
:::

## Tiên đề nội hàm là sự tính toán

Bổ đề tiếp theo dịch qua lại giữa công thức và chương trình. Ta nói rằng một tập $Y \subseteq \mathbb{N}$ là *$\Delta^0_1$ theo $X$* nếu có một công thức $\Sigma^0_1$ và một công thức $\Pi^0_1$ cùng định nghĩa $Y$ trong $\mathbb{N}$. Hai công thức này có thể có các số và tập $X$ làm tham số. Ta gọi chúng là $A(n)$ và $B(n)$.

::: lemma lem:soar-delta-computable (Hai cách mô tả một lớp) {lean="none: Mathlib không nối các lần chạy của máy có lời sấm với các công thức"}
Tập $Y$ là $\Delta^0_1$ theo $X$ khi và chỉ khi $Y \le_T X$.
:::

::: proof
Đây là một chứng minh về $\mathbb{N}$, ở bên ngoài các lý thuyết.

*Từ các công thức đến một chương trình.* Cho $A(n)$ là $\exists \vec{y} \, \theta$ và $B(n)$ là $\forall \vec{y} \, \theta'$. Với các số cho trước, một chương trình có lời sấm $X$ quyết định được các công thức bị chặn $\theta$ và $\theta'$, vì một lượng từ bị chặn chỉ cần hữu hạn phép thử, và một công thức $t \in X$ là một câu hỏi cho lời sấm. Trên đầu vào $n$, chương trình duyệt qua mọi danh sách số $\vec{y}$, cho đến khi tìm được một danh sách với $\theta$ hoặc một danh sách với $\neg \theta'$. Trong trường hợp thứ nhất nó trả lời “$n \in Y$”, trong trường hợp thứ hai nó trả lời “$n \notin Y$”. Một trong hai trường hợp phải xảy ra, vì $A(n)$ hoặc $\neg B(n)$ đúng.

*Từ một chương trình đến các công thức.* Giả sử chương trình có lời sấm $e$ quyết định $Y$ từ $X$. Một lần chạy chỉ hỏi hữu hạn câu hỏi. Vậy $n \in Y$ đúng khi và chỉ khi có một xâu hữu hạn $\sigma$ gồm các số 0 và 1 và một số $t$ sao cho

1. với mỗi $i$ nhỏ hơn độ dài của $\sigma$, chữ số $\sigma(i)$ là 1 khi và chỉ khi $i \in X$;
2. lần chạy của $e$ trên $n$ dừng trong vòng $t$ bước với đầu ra 1, nếu $\sigma$ trả lời các câu hỏi (@prop:ahier-use).

Cho số $s$ mã hóa $\sigma$. Theo @prop:ahier-contraction, mỗi quan hệ quyết định được trên $\mathbb{N}$ được định nghĩa bằng một công thức $\Sigma_1$, và phần bù của nó cũng vậy. Điều kiện 2 là một quan hệ quyết định được của $n$, $s$ và $t$. Trong điều kiện 1, “$\sigma(i) = 1$” là một quan hệ quyết định được của $s$ và $i$, và lượng từ “với mỗi $i$ nhỏ hơn độ dài” không gây trở ngại: với hữu hạn số $i$, một cận chung cho mọi nhân chứng là đủ. Vậy “$n \in Y$” là $\Sigma^0_1$ theo $X$. Cùng cách ấy với đầu ra 0 cho ta một công thức $\Sigma^0_1$ cho $n \notin Y$, và phủ định của nó là một công thức $\Pi^0_1$ cho $Y$.
:::

::: theorem thm:soar-turing-ideals (Các ω-mô hình của RCA₀) {lean="none: dự kiến làm trong mô đun Lean của chương này, và chưa được làm"}
Một họ $\mathcal{S}$ gồm các tập con của $\mathbb{N}$ là một ω-mô hình của $\mathsf{RCA}_0$ khi và chỉ khi nó là một iđêan Turing.
:::

::: proof
Ở đây ta cũng lập luận ở bên ngoài các lý thuyết.

*Một iđêan là một mô hình.* Các tiên đề của $\mathsf{Q}$ và các tiên đề quy nạp đúng trong mỗi ω-mô hình. Xét một tiên đề nội hàm @eq:soar-delta-comprehension. Hãy cho các tham số của nó các giá trị, là vài số tự nhiên và các tập $X_1, \dots, X_r$ thuộc $\mathcal{S}$. Giả sử $A(n)$ và $B(n)$ có cùng giá trị chân lý với mọi $n$, và gọi $Y$ là tập mà chúng định nghĩa. Gọi $X = X_1 \oplus (X_2 \oplus \dots)$ là phép nối của các tham số. (Nếu $r = 0$, hãy lấy một $X \in \mathcal{S}$ nào đó.) Theo tính chất 2, $X \in \mathcal{S}$. Một công thức nguyên tử $t \in X_i$ là một mệnh đề về $X$, nên $Y$ là $\Delta^0_1$ theo $X$. Theo @lem:soar-delta-computable, ta có $Y \le_T X$, và theo tính chất 1, ta có $Y \in \mathcal{S}$.

*Một mô hình là một iđêan.* Cho $\mathcal{S}$ là một ω-mô hình của $\mathsf{RCA}_0$. Họ này khác rỗng theo định nghĩa. Nếu $X, Y \in \mathcal{S}$ thì công thức bị chặn
$$ \exists m \le n \, \bigl( ( n = m + m \wedge m \in X ) \vee ( n = S(m + m) \wedge m \in Y ) \bigr) $$
định nghĩa $X \oplus Y$, nên $X \oplus Y \in \mathcal{S}$. Nếu $X \in \mathcal{S}$ và $Y \le_T X$ thì theo bổ đề, $Y$ là $\Delta^0_1$ theo $X$, và tiên đề nội hàm với tham số $X$ cho ta $Y \in \mathcal{S}$.
:::

## Những gì RCA₀ không chứng minh

Bây giờ ta có công cụ cho câu hỏi của @sec:soar-opening.

::: example ex:soar-no-limit (Một mô hình không có giới hạn ấy)
Trong ω-mô hình $\mathrm{REC}$ của $\mathsf{RCA}_0$, lấy dãy $c_0, c_1, \dots$ của @eq:soar-specker. Dãy này tính được, nên nó thuộc mô hình, dưới dạng một hàm từ các số đến các số hữu tỉ. Trong mô hình, mệnh đề nói rằng dãy không bao giờ giảm và luôn ở dưới 1 là đúng. Giả sử một số thực $x$ nào đó của mô hình là giới hạn của dãy. Dãy biểu diễn $x$ tính được, và do đó $x$ sẽ là một số thực tính được. Điều này mâu thuẫn với @prop:soar-specker.

Vậy “mỗi dãy không giảm bị chặn trên có giới hạn” sai trong một mô hình của $\mathsf{RCA}_0$, và $\mathsf{RCA}_0$ không chứng minh mệnh đề này.
:::

Hãy để ý lập luận này làm gì. Ta biết rằng giới hạn tồn tại. *Mô hình* thì không biết, vì tập biểu diễn giới hạn không nằm trong số các tập của nó.

Có hai điều cần lưu ý. Thứ nhất, một mệnh đề đúng trong $\mathrm{REC}$, hay trong mọi iđêan Turing, không nhất thiết chứng minh được trong $\mathsf{RCA}_0$. Mọi ω-mô hình đều thỏa mãn phép quy nạp cho mọi công thức, còn $\mathsf{RCA}_0$ chỉ có phép quy nạp cho các công thức $\Sigma^0_1$. Chẳng hạn, $\mathsf{RCA}_0$ không chứng minh phép quy nạp cho mọi công thức $\Sigma^0_2$, như ta sẽ thấy từ @thm:soar-rca-conservative. Vậy với một chứng minh *trong* $\mathsf{RCA}_0$, ta phải xem xét từng phép quy nạp. Thứ hai, không phải mô hình nào cũng là một ω-mô hình. Trong @sec:soar-conservation, ta cần các mô hình có những số không thuộc $\mathbb{N}$.

::: check chk:soar-omega-models

1. Họ gồm mọi tập hữu hạn có phải là một ω-mô hình của $\mathsf{RCA}_0$ không?
2. Câu “có một tập không tính được” có đúng trong họ gồm mọi $Y \le_T K$ không? Câu ấy có đúng trong $\mathrm{REC}$ không? (Bạn được phép thừa nhận rằng câu này viết được trong $\mathcal{L}_2$.)
3. Trong chứng minh của @thm:soar-turing-ideals, ta dùng ở đâu việc các tham số có thể là các tập hợp?
:::
