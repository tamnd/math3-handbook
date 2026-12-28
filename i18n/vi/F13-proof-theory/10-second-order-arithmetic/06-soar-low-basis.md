---
title: "Những đường đi biết ít"
source: content/F13-proof-theory/10-second-order-arithmetic/06-soar-low-basis.md
source_hash: "02719237"
translator: agent
reviewed_by: ""
---

Cây Kleene không có đường đi nào tính được. Vậy một đường đi phải biết bao nhiêu? Chứng minh của bổ đề König tìm được một đường đi nếu ta hỏi được những nút nào có vô hạn nút ở trên chúng. Với bài toán dừng $\emptyset'$ làm lời sấm, ta làm được việc đó. Ta tìm một đường đi biết ít hơn.

## Các tập bậc thấp

Với mỗi tập $X$, ta có $\emptyset' \le_T X'$, vì $\emptyset \le_T X$ và bước nhảy là đơn điệu (@prop:ahier-jump-monotone). Vậy $\emptyset'$ là giá trị nhỏ nhất mà một bước nhảy có thể có.

::: definition def:soar-low (Tập bậc thấp) {lean="none: bước nhảy của một tập, dùng làm lời sấm, không có tên trong Mathlib"}
Một **tập bậc thấp** là một tập $X$ các số tự nhiên với $X' \le_T \emptyset'$. Ta cũng nói rằng $X$ có bậc thấp.
:::

F5 có từ này trong @exr:ahier-low. Mỗi tập tính được đều có bậc thấp. Một tập bậc thấp có thể không tính được, nhưng các câu hỏi có dạng “chương trình này có dừng không, nếu nó được phép hỏi về $X$?” không khó hơn cùng những câu hỏi ấy khi không có $X$. Đối với ta, có một điều quan trọng.

Nếu $\emptyset' \le_T X$ thì $X$ không có bậc thấp. Thật vậy, khi đó $\emptyset'' \le_T X'$. Nếu $X$ có bậc thấp thì ta sẽ suy ra $\emptyset'' \le_T \emptyset'$, và điều này mâu thuẫn với @thm:ahier-jump.

## Quyết định bước nhảy trong lúc tìm đường đi

C. Jockusch và R. Soare chứng minh **định lý cơ sở bậc thấp** năm 1972: mỗi cây 0-1 vô hạn tính được có một đường đi bậc thấp [@jockuschsoare1972]. Ta cần một dạng có thể dùng hết lần này đến lần khác, nên ta bắt đầu từ một tập bậc thấp $X$ thay cho một tập tính được.

::: theorem thm:soar-low-basis (Định lý cơ sở bậc thấp) {lean="none: bước nhảy của một tập, dùng làm lời sấm, không có tên trong Mathlib"}
Cho $X$ là một tập bậc thấp, và cho $T$ là một cây 0-1 vô hạn với $T \le_T X$. Khi đó $T$ có một đường đi $P$ sao cho $X \oplus P$ có bậc thấp.
:::

Vậy $P$ cũng có bậc thấp, vì $P \le_T X \oplus P$. Mệnh đề cho các cây tính được là trường hợp $X = \emptyset$. “Cơ sở” là một từ cũ: mỗi cây thuộc loại này có một đường đi thuộc họ các tập bậc thấp.

Ý tưởng là quyết định bước nhảy *trước khi* ta biết đường đi. Lấy một chương trình $e$ hỏi về $X$ và về đường đi. Chương trình ấy có dừng trên $e$ không? Điều này phụ thuộc vào đường đi. Vì vậy ta thử chỉ giữ lại những nút mà trên đó chương trình không dừng. Hoặc còn lại vô hạn nút, và ta đi tiếp với các nút này. Hoặc chỉ còn lại hữu hạn nút, và khi đó chương trình dừng trên mỗi đường đi. Trong cả hai trường hợp, câu hỏi cho $e$ đã được trả lời đối với mọi đường đi mà ta còn có thể chọn.

::: example ex:soar-three-questions (Ba câu hỏi cho một chương trình)
Lấy cây $T$ của @ex:soar-level-five, và giả sử không chương trình nào sau chương trình số 7 dừng. Cho $e$ là chương trình đọc các chữ số ở vị trí 3, 4, 5, ... của một đường đi, mỗi bước một chữ số, và dừng ngay khi thấy một chữ số 1. Có ba câu hỏi.

1. *Đối với một nút $\sigma$: chương trình $e$ có dừng trong vòng $|\sigma|$ bước không, nếu $\sigma$ đưa ra các câu trả lời?* Một phép thử hữu hạn quyết định điều này. Trên nút 00101, nó dừng sau 2 bước, vì chữ số ở vị trí 4 là 1. Trên nút 00100, nó không dừng: nó hỏi chữ số ở vị trí 5, và nút này quá ngắn.
2. *Cây gồm mọi nút mà trên đó $e$ không dừng có còn vô hạn không?* Các nút như vậy chỉ có chữ số 0 kể từ vị trí 3 trở đi. Các mức từ 0 đến 7 của cây này có 1, 2, 4, 2, 2, 2, 2 và 0 nút. Cây này hữu hạn, vì chương trình 3 buộc chữ số ở vị trí 3 phải là 1.
3. *Chương trình $e$ có dừng trên đường đi $P$ mà cuối cùng ta chọn không?* Có, dù ta chọn đường đi nào. Ta giữ cả cây và đã có câu trả lời.

Bây giờ cho $e$ bắt đầu từ chữ số ở vị trí 4. Khi đó các mức từ 0 đến 10 của cây nhỏ hơn có 1, 2, 4, 2, 4, 4, 4, 2, 2, 2 và 2 nút, và cứ tiếp tục với 2. Cây này vô hạn. Ta đi tiếp với cây nhỏ hơn này. Trên mỗi đường đi của nó, chương trình không bao giờ dừng, và điều này lại trả lời câu hỏi 3.
:::

Câu hỏi 2 là câu hỏi quan trọng. “Cây hữu hạn” là một mệnh đề $\Sigma^0_1$: có một mức nào đó rỗng. Vậy lời sấm $X'$ trả lời được câu hỏi này. @fig:soar-low-basis cho thấy cả hai câu trả lời.

::: figure fig:soar-low-basis {fig=f13-soar-low-basis width=0.95}
Hai bước của chứng minh. Đối với chương trình thứ nhất, các nút mà trên đó nó không dừng (màu đậm) kết thúc ở một mức hữu hạn. Ta giữ cả cây. Đối với chương trình thứ hai, các nút ấy đi tiếp mãi mãi, và ta chỉ đi tiếp với chúng. Ở trên mức 7, các nút màu nhạt không được vẽ.
:::

::: proof {of=thm:soar-low-basis}
Ta lập luận về $\mathbb{N}$, ở bên ngoài các lý thuyết, theo bốn bước. Với một xâu $\sigma$ gồm các số 0 và 1, gọi $X \oplus \sigma$ là lời sấm trả lời các câu hỏi về $2i$ bằng $X$ và các câu hỏi về $2i + 1$ bằng chữ số $\sigma(i)$. Nếu một lần chạy hỏi một chữ số vượt quá điểm cuối của $\sigma$, ta nói rằng nó chưa dừng.

*Bước 1: các cây.* Với mỗi chương trình có lời sấm $e$, đặt
$$ U_e = \{ \sigma : \text{chương trình } e \text{ với lời sấm } X \oplus \sigma \text{ không dừng trên } e \text{ trong vòng } |\sigma| \text{ bước} \} . $$
Nếu $\sigma \in U_e$ thì mỗi đoạn đầu $\rho$ của nó thuộc $U_e$. Thật vậy, một lần chạy dừng trong vòng $|\rho|$ bước với các câu trả lời của $\rho$ thì cũng dừng như thế với các câu trả lời của $\sigma$. Bây giờ đặt $T_0 = T$ và
$$ T_{e + 1} = \begin{cases} T_e \cap U_e & \text{nếu tập này vô hạn,} \\ T_e & \text{nếu tập này hữu hạn.} \end{cases} $$ {#eq:soar-thinner-trees}
Theo quy nạp, mọi $T_e$ đều là cây vô hạn, và $T_0 \supseteq T_1 \supseteq T_2 \supseteq \dots$.

*Bước 2: đường đi.* Gọi $T_\infty$ là tập mọi nút nằm trong tất cả các $T_e$. Đó là một cây. Nó có một nút trên mỗi mức $n$: mỗi $T_e$ có ít nhất một trong số nhiều nhất $2^n$ xâu có độ dài $n$, và tập các xâu này chỉ nhỏ đi khi $e$ tăng. Vậy kể từ một $e$ nào đó trở đi, các tập này không thay đổi nữa, và những gì ở lại không rỗng. Theo bổ đề König (@thm:psc-konig), $T_\infty$ có một đường đi $P$. Đó là một đường đi của mỗi $T_e$, và do đó của $T$.

*Bước 3: bước nhảy của $X \oplus P$.* Ta khẳng định:
$$ e \in (X \oplus P)' \iff T_e \cap U_e \text{ là hữu hạn} . $$ {#eq:soar-forced-jump}
Giả sử $T_e \cap U_e$ vô hạn. Khi đó $T_{e + 1} \subseteq U_e$, nên mọi đoạn đầu của $P$ thuộc $U_e$. Nếu chương trình $e$ dừng trên $e$ với lời sấm $X \oplus P$ thì nó dừng sau $t$ bước nào đó, và nó chỉ hỏi hữu hạn câu hỏi (@prop:ahier-use). Một đoạn đầu của $P$ đủ dài, và có độ dài ít nhất $t$, khi đó sẽ không thuộc $U_e$. Vậy $e \notin (X \oplus P)'$. Bây giờ giả sử $T_e \cap U_e$ hữu hạn. Mọi đoạn đầu của $P$ thuộc $T_e$. Vậy một đoạn đầu $\sigma$ trong số đó không thuộc $U_e$. Khi đó chương trình $e$ dừng trên $e$ với lời sấm $X \oplus \sigma$, và nó cũng dừng như thế với $X \oplus P$.

*Bước 4: lời sấm $\emptyset'$ là đủ.* Với lời sấm $\emptyset'$, ta tính lần lượt với $e = 0, 1, 2, \dots$ xem $T_e \cap U_e$ có hữu hạn hay không. Ta mang theo một chương trình quyết định $T_e$ với lời sấm $X$. Từ chương trình này và từ $e$, ta viết ra được hai chương trình khác, theo một quy tắc không cần lời sấm nào. Một chương trình quyết định $T_e \cap U_e$ với lời sấm $X$. Chương trình kia dùng chương trình ấy để tìm một mức rỗng của $T_e \cap U_e$, và nó dừng nếu tìm được. Hỏi xem chương trình thứ hai có dừng hay không là một câu hỏi cho $X'$ (@thm:ahier-jump), và $X' \le_T \emptyset'$ vì $X$ có bậc thấp. Câu trả lời cho ta biết chương trình nào quyết định $T_{e + 1}$, chương trình mang theo cho $T_e$ hay chương trình cho $T_e \cap U_e$, và ta đi tiếp.

Theo @eq:soar-forced-jump, các câu trả lời này quyết định $(X \oplus P)'$. Vậy $(X \oplus P)' \le_T \emptyset'$, và $X \oplus P$ có bậc thấp.
:::

Theo định lý này, cây Kleene có một đường đi bậc thấp, và đường đi ấy không tính được. Vậy có những tập bậc thấp mà không chương trình nào quyết định được.

## WKL₀ yếu hơn ACA₀

Bây giờ ta dùng định lý hết lần này đến lần khác. Trong mỗi bước, ta thêm một đường đi trong một cây.

::: corollary cor:soar-wkl-not-aca (Bổ đề König yếu không cho ta bước nhảy) {lean="none: chứng minh dựa trên định lý cơ sở bậc thấp, mà thư viện này chưa phát biểu"}
Có một ω-mô hình của $\mathsf{WKL}_0$ mà trong đó mọi tập đều có bậc thấp. Mô hình ấy không chứa $\emptyset'$. Vậy $\mathsf{WKL}_0$ không chứng minh $\mathsf{ACA}_0$.
:::

::: proof
Lập luận nói về các ω-mô hình.

*Xích các tập.* Ta dựng các tập bậc thấp $X_0 \le_T X_1 \le_T X_2 \le_T \dots$. Đặt $X_0 = \emptyset$. Trong bước $s$, cho $s$ là mã của cặp $(i, e)$. Mã của một cặp không nhỏ hơn số nào trong hai số của cặp, nên $i \le s$, và lúc này đã có $X_i$. Nếu chương trình có lời sấm $e$ với lời sấm $X_i$ quyết định một cây 0-1 vô hạn $T$ thì $T \le_T X_i \le_T X_s$. Theo @thm:soar-low-basis, có một đường đi $P$ của $T$ sao cho $X_{s + 1} = X_s \oplus P$ có bậc thấp. Trong mọi trường hợp còn lại, đặt $X_{s + 1} = X_s$.

*Mô hình.* Gọi $\mathcal{S}$ là họ gồm mọi $Y$ với $Y \le_T X_s$ ứng với một $s$ nào đó. Đó là một iđêan Turing. Tính chất thứ nhất đúng vì $\le_T$ có tính bắc cầu. Nếu $Y \le_T X_s$ và $Z \le_T X_r$ với $s \le r$ thì $Y \oplus Z \le_T X_r$. Vậy $\mathcal{S}$ là một mô hình của $\mathsf{RCA}_0$, theo @thm:soar-turing-ideals. Cho $T \in \mathcal{S}$ là một cây 0-1 vô hạn. Có một chương trình $e$ nào đó quyết định $T$ với một lời sấm $X_i$ nào đó. Lấy mã $s$ của $(i, e)$. Trong bước $s$, ta đã thêm một đường đi của $T$, nên $\mathcal{S}$ chứa một đường đi của $T$. Do đó bổ đề König yếu đúng trong $\mathcal{S}$.

*Không có bước nhảy.* Mỗi $Y \in \mathcal{S}$ có bậc thấp, vì $Y' \le_T X_s' \le_T \emptyset'$. Ta đã thấy rằng $\emptyset'$ không có bậc thấp. Vậy $\emptyset' \notin \mathcal{S}$. Nhưng mỗi ω-mô hình của $\mathsf{ACA}_0$ chứa $\emptyset'$ (@sec:soar-aca). Vậy $\mathcal{S}$ là một mô hình của $\mathsf{WKL}_0$ và không phải là một mô hình của $\mathsf{ACA}_0$.
:::

Cùng với mục trước, ta có hai khoảng cách. Họ $\mathrm{REC}$ là một mô hình của $\mathsf{RCA}_0$ và không phải là một mô hình của $\mathsf{WKL}_0$. Họ $\mathcal{S}$ là một mô hình của $\mathsf{WKL}_0$ và không phải là một mô hình của $\mathsf{ACA}_0$. Nói riêng, trên $\mathsf{RCA}_0$, định lý về các dãy không giảm bị chặn trên không chứng minh được từ định lý Heine và Borel.

::: check chk:soar-low-basis

1. Trong @ex:soar-three-questions, cho chương trình tìm một chữ số 0 kể từ vị trí 3 trở đi. Cây nhỏ hơn có hữu hạn không?
2. Chứng minh của @thm:soar-low-basis dùng ở đâu việc $X$ có bậc thấp?
3. Vì sao đối với hệ quả, chỉ biết rằng mỗi cây 0-1 vô hạn *tính được* có một đường đi bậc thấp thì chưa đủ?
:::
