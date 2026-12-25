---
title: "BPP trong hệ phân cấp đa thức"
source: content/D14-computational-complexity/05-randomized-classes/05-bppr-sigma-two.md
source_hash: "52fbd8fc"
translator: agent
reviewed_by: ""
---

Ta đã biết $\mathrm{RP} \subseteq \mathrm{NP}$: một từ gồm các kết quả tung làm cho máy chấp nhận là một chứng chỉ. Với $\mathrm{BPP}$, một từ như vậy không chứng minh được gì, vì một đầu vào không thuộc tập cũng có thể có một vài từ như vậy. Vào ngày 25 tháng 12 năm 2026, chưa ai biết quan hệ $\mathrm{BPP} \subseteq \mathrm{NP}$ có đúng hay không. Nhưng hai lượng từ là đủ.

::: theorem thm:bppr-sigma-two (Sipser, Gács và Lautemann) {lean="none: Mathlib chưa có các lớp định nghĩa bằng đồng xu và chưa có hệ phân cấp đa thức"}
Ta có $\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p$.
:::

M. Sipser chứng minh rằng $\mathrm{BPP}$ nằm trong hệ phân cấp, và P. Gács tìm ra mức [@sipser1983]. Chứng minh ngắn ở đây là của C. Lautemann [@lautemann1983]. Các lớp của hệ phân cấp được định nghĩa ở @def:phie-hierarchy.

Ý tưởng: gọi $S_x \subseteq \{0, 1\}^m$ là tập các từ gồm $m$ kết quả tung mà với các từ đó máy chấp nhận $x$. Nếu $x \in A$, thì $S_x$ là gần như toàn bộ không gian. Nếu $x \notin A$, thì $S_x$ là một phần rất nhỏ. Với $u \in \{0, 1\}^m$, đặt
$$ S_x \oplus u = \{ s \oplus u : s \in S_x \} $$
là tập $S_x$ được *tịnh tiến* theo $u$, trong đó $\oplus$ cộng các chữ cái ở mỗi vị trí theo modulo $2$. Một vài phép tịnh tiến của một tập lớn phủ cả không gian (@fig:bppr-shifts). Cùng số phép tịnh tiến ấy của một tập nhỏ không thể phủ cả không gian. Câu “có các phép tịnh tiến phủ mọi điểm” có dạng $\exists \forall$.

::: figure fig:bppr-shifts {fig=d14-bppr-shifts width=0.95}
Tập $16$ từ có độ dài $4$, vẽ dưới dạng các ô. Bên trái là một tập gồm $14$ từ và tập được tịnh tiến theo một từ $u$: cả hai cùng nhau phủ mọi ô. Bên phải là một tập gồm $2$ từ và bốn phép tịnh tiến của tập này: chúng phủ không quá $8$ ô.
:::

::: example ex:bppr-shifts (Mười bốn từ trong mười sáu từ)
Cho $m = 4$ và cho $S$ gồm $14$ từ, tức là mọi từ trừ $a$ và $b$ (@fig:bppr-shifts). Tập $S \oplus u_1$ chỉ thiếu $a \oplus u_1$ và $b \oplus u_1$, còn tập $S \oplus u_2$ chỉ thiếu $a \oplus u_2$ và $b \oplus u_2$. Hai tập này cùng thiếu một từ khi và chỉ khi $u_1 \oplus u_2$ là $0$ hoặc $a \oplus b$. Vậy với mỗi $u_1$, có $14$ từ $u_2$ trong $16$ từ cho hai phép tịnh tiến phủ tất cả.

Một tập chỉ gồm $2$ từ phủ được không quá $4 \cdot 2 = 8$ từ bằng bốn phép tịnh tiến.
:::

Sẽ có $m$ phép tịnh tiến, nên xác suất sai phải nhỏ hơn $\frac1m$. Cuộc bỏ phiếu của @sec:bppr-amplify làm $m$ lớn lên $k$ lần, nhưng xác suất sai giảm theo hàm mũ của $k$.

::: proof
*Một máy có xác suất sai nhỏ.* Cho $M$ là một máy cho $A \in \mathrm{BPP}$, dùng $p = p(n) \geq 1$ đồng xu trên các đầu vào có độ dài $n$. Chạy $M$ tất cả $k = 90p$ lần và lấy câu trả lời của đa số. Việc này cần $m = 90 p^2$ đồng xu. Như trong @thm:bppr-amplification, với độ lợi $\frac16$, xác suất sai không vượt quá
$$ e^{-2k/36} = e^{-5p} < \frac{1}{90 p^2} = \frac1m . $$
Bất đẳng thức này đúng vì $90 p^2 e^{-5p}$ là $0.606\ldots$ với $p = 1$. Khi đi từ $p$ đến $p + 1$, giá trị này được nhân với $\bigl( 1 + \frac1p \bigr)^2 e^{-5} \leq 4 e^{-5} < 1$.

Gọi $S_x \subseteq \{0, 1\}^m$ là tập các từ gồm các kết quả tung mà với các từ đó máy mới chấp nhận $x$. Ta khẳng định rằng
$$ x \in A \iff \exists u_1, \dots, u_m \; \forall r \; \; r \oplus u_i \in S_x \text{ với ít nhất một } i , $$ {#eq:bppr-shifts}
trong đó mọi từ có độ dài $m$. Lưu ý rằng $r \oplus u_i \in S_x$ có cùng nghĩa với $r \in S_x \oplus u_i$.

*Các từ thuộc $A$.* Cho $x \in A$. Chọn $u_1, \dots, u_m$ độc lập và theo phân phối đều. Cố định $r$. Khi đó mỗi từ $r \oplus u_i$ có phân phối đều, nên xác suất để từ này không thuộc $S_x$ nhỏ hơn $\frac1m$. Các từ này, với $i = 1, \dots, m$, độc lập, nên xác suất để tất cả đều nằm ngoài $S_x$ nhỏ hơn $m^{-m}$. Theo cận hợp, xác suất để có một $r$ không được phủ nhỏ hơn
$$ 2^m \cdot m^{-m} = \Bigl( \frac2m \Bigr)^m < 1 . $$
Vậy có một cách chọn $u_1, \dots, u_m$ phủ mọi $r$.

*Các từ không thuộc $A$.* Cho $x \notin A$. Khi đó $|S_x| < \frac{2^m}{m}$. Cả $m$ tập $S_x \oplus u_i$ cộng lại có ít hơn $2^m$ phần tử. Vậy với mỗi cách chọn các phép tịnh tiến, có một $r$ không được phủ.

*Mức.* Khi biết $x$, các từ $u_1, \dots, u_m$ và $r$, một máy tất định tính $m$ từ $r \oplus u_i$ và chạy máy mới với mỗi từ này làm các kết quả tung. Việc này mất thời gian đa thức. Khối thứ nhất có $m^2$ chữ cái. Ta cũng cho $r$ có $m^2$ chữ cái và bỏ qua mọi chữ cái trừ $m$ chữ cái đầu tiên. Vậy @eq:bppr-shifts có dạng của @def:phie-hierarchy với $k = 2$, và $A \in \Sigma_2^p$.

*Lớp còn lại.* Phần bù $\overline{A}$ cũng thuộc $\mathrm{BPP}$: chỉ cần đổi hai câu trả lời của $M$ cho nhau. Vậy $\overline{A} \in \Sigma_2^p$, tức là $A \in \Pi_2^p$.
:::

Bây giờ một định lý về lượng từ cho một định lý về đồng xu.

::: corollary cor:bppr-p-np (Nếu P = NP thì các đồng xu không giúp được gì) {lean="none: Mathlib chưa có những lớp như vậy"}
Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{BPP} = \mathrm{P}$.
:::

::: proof
Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{NP}$ đóng với phép lấy phần bù, nên $\Sigma_1^p \subseteq \Pi_1^p$. Theo @thm:phie-collapse với $k = 1$, toàn bộ hệ phân cấp là $\mathrm{NP}$, tức là $\mathrm{P}$. Theo định lý, $\mathrm{BPP} \subseteq \mathrm{P}$.
:::

@fig:bppr-classes tập hợp những gì ta đã chứng minh về các lớp. Với phần lớn các cặp lớp, ta không biết quan hệ bao hàm có phải là thực sự hay không. Chẳng hạn, vào ngày 25 tháng 12 năm 2026, ta chưa biết đẳng thức $\mathrm{BPP} = \mathrm{NEXP}$ có đúng hay không.

::: figure fig:bppr-classes {fig=d14-bppr-classes width=0.8}
Các lớp ngẫu nhiên hóa và các lớp lân cận. Một đường nối đi lên từ một lớp tới một lớp lớn hơn. Các lớp được tô nền là các lớp định nghĩa bằng đồng xu.
:::

::: check chk:bppr-sigma-two
1. Cho $S$ gồm $15$ từ trong $16$ từ có độ dài $4$. Có bao nhiêu cặp $(u_1, u_2)$ không phủ mọi từ?
2. Trong chứng minh, ta dùng việc xác suất sai nhỏ hơn $\frac1m$ ở đâu với các từ thuộc $A$? Còn với các từ không thuộc $A$ thì ở đâu?
3. Dùng định lý để chỉ ra rằng nếu $\mathrm{NP} \subseteq \mathrm{BPP}$ thì $\mathrm{NP} \subseteq \Pi_2^p$. Vì sao điều này không có gì mới?
:::
