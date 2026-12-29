---
title: "Khung và locale"
source: content/F10-topos-theory/02-topologies-sites/05-gtop-frames.md
source_hash: "a0a52957"
translator: agent
reviewed_by: ""
---

Tôpô phủ mở trên $\mathsf{Open}(X)$ chỉ dùng thứ tự của các tập mở. Một họ phủ $U$ khi hợp $\bigvee$ của họ ấy là $U$. Mục này hỏi những tập sắp thứ tự bộ phận nào mang một tôpô như thế. Câu trả lời là các khung, và các khung mang theo một logic.

## Khung

::: definition def:gtop-frame (Khung) {lean="none: Mathlib có các khung dưới tên lớp Order.Frame, và chương này không có liên kết với Lean"}
Một **khung** (frame) là một dàn đầy đủ $L$ (@prop:lim-complete-lattice) trong đó các giao hữu hạn phân phối đối với mọi hợp: với mỗi $a \in L$ và mỗi họ $(b_i)_{i \in I}$ trong $L$,
$$ a \wedge \bigvee_{i \in I} b_i = \bigvee_{i \in I} (a \wedge b_i) . $$
Một *ánh xạ khung* $L \to M$ là một ánh xạ bảo toàn các giao hữu hạn và mọi hợp.
:::

Phạm trù các *locale* là phạm trù đối của phạm trù các khung. Một ánh xạ liên tục $X \to Y$ cho ánh xạ khung $\mathsf{Open}(Y) \to \mathsf{Open}(X)$ lấy ảnh ngược, nên một locale hành xử như một không gian. Chương này không cần locale. Chương 7 dùng chúng.

::: example ex:gtop-frames (Các khung và một dàn không phải là khung)
1. *Tập mở.* Trong $\mathsf{Open}(X)$, hợp $\bigvee$ của một họ chính là hợp của các tập trong họ, và giao $\wedge$ của hai tập mở chính là giao của hai tập ấy. Luật phân phối là $U \cap \bigcup_i V_i = \bigcup_i (U \cap V_i)$. Giao $\bigwedge$ của một họ vô hạn là phần trong của giao các tập trong họ, và luật phân phối không nói gì về nó.
2. *Sàng.* Theo @prop:pshf-omega-forced, các sàng trên một vật $c$ là các tiền bó con của $\mathsf{y}(c)$. Theo @prop:pshf-sub-lattice, chúng tạo thành một khung, trong đó hợp $\bigvee$ là hợp của các tập và giao $\bigwedge$ là giao của các tập.
3. *Xích và dàn hữu hạn.* Một xích đầy đủ, chẳng hạn khoảng $[0, 1]$, là một khung, vì $\min(a, \sup_i b_i) = \sup_i \min(a, b_i)$. Một dàn hữu hạn là đầy đủ, nên nó là một khung khi và chỉ khi nó là dàn phân phối.
4. *Một dàn không phải là khung.* Cho $M_3$ có các phần tử $0$, $a$, $b$, $c$, $1$, trong đó $a$, $b$ và $c$ đôi một không so sánh được. Khi đó $a \wedge (b \vee c) = a$, nhưng $(a \wedge b) \vee (a \wedge c) = 0$.
:::

## Tôpô hợp

Một khung là một tập sắp thứ tự bộ phận, nên nó là một phạm trù nhỏ, và một sàng trên $a$ là một tập dưới gồm các phần tử nằm dưới $a$.

::: proposition prop:gtop-join-topology (Tôpô hợp của một khung) {lean="none: chứng minh là một phép kiểm tra ngắn ba tiên đề, và chương này không có liên kết với Lean"}
Cho $L$ là một khung. Với mỗi $a \in L$, cho $J(a)$ là tập các sàng $S$ trên $a$ với $\bigvee S = a$. Khi đó $J$ là một tôpô Grothendieck trên $L$, gọi là *tôpô hợp*. Trên $\mathsf{Open}(X)$, nó là tôpô phủ mở.
:::

::: proof
Ta kiểm tra các tiên đề của @def:gtop-topology. *Tính cực đại.* Hợp của mọi phần tử nằm dưới $a$ là $a$. *Tính ổn định.* Cho $S \in J(a)$ và $b \le a$. Kéo lùi $b^* S$ là tập các $s \in S$ với $s \le b$. Vì $S$ là một tập dưới, $b^* S$ cũng là tập các $s \wedge b$ với $s \in S$. Luật khung cho
$$ \bigvee b^* S = \bigvee_{s \in S} (b \wedge s) = b \wedge \bigvee S = b \wedge a = b . $$
*Tính bắc cầu.* Cho $S \in J(a)$, và cho $R$ là một sàng trên $a$ với $s^* R \in J(s)$ cho mỗi $s \in S$. Khi đó $s = \bigvee s^* R \le \bigvee R$ với mỗi $s \in S$, nên $a = \bigvee S \le \bigvee R \le a$. Trong $\mathsf{Open}(X)$, hợp $\bigvee$ là hợp của các tập, nên $J$ là tôpô của @ex:gtop-open-cover.
:::

Chỉ có tính ổn định dùng luật khung. Trong @exr:gtop-frame-iff, bạn chứng minh chiều ngược lại. Nếu các sàng có hợp là $a$ tạo thành một tôpô trên một dàn đầy đủ, thì dàn ấy là một khung.

## Logic của một khung

Theo @prop:pshf-complete-heyting, mỗi khung là một đại số Heyting, với
$$ a \Rightarrow b = \bigvee \{ x \in L : x \wedge a \le b \} . $$
Vậy $\neg a = a \Rightarrow 0$ là phần tử $x$ lớn nhất với $x \wedge a = 0$. Trong $\mathsf{Open}(X)$, phủ định $\neg U$ là phần trong của $X \setminus U$. Một phần tử $a$ là *chính quy* nếu $\neg\neg a = a$. Trong @fig:gtop-regular, tập $U = (0, 1) \cup (1, 2) \cup (3, 4)$ không chính quy, và $\neg\neg U = (0, 2) \cup (3, 4)$.

::: figure fig:gtop-regular {fig=f10-gtop-regular width=0.9}
Một tập mở $U$ của đường thẳng, phủ định $\neg U$ của nó, và phủ định kép $\neg\neg U$ của nó. Phủ định là phần trong của phần bù. Điểm $1$ không nằm trong $U$, nhưng nó trở lại trong $\neg\neg U$. Chương trình tính ba tập từ các khoảng và kiểm tra rằng $\neg\neg\neg U = \neg U$.
:::

::: proposition prop:gtop-regular-elements (Các phần tử chính quy tạo thành một đại số Boole) {lean="none: Mathlib có các phần tử chính quy của một đại số Heyting dưới tên Heyting.Regular, và chương này không có liên kết với Lean"}
Cho $L$ là một khung, và cho $L_{\neg\neg}$ là tập các phần tử chính quy của nó. Khi đó $L_{\neg\neg}$ là một dàn đầy đủ. Các giao của nó là các giao trong $L$, và hợp của một họ $(a_i)$ là $\neg\neg \bigvee_i a_i$. Với phần bù $a' = \neg a$, nó là một đại số Boole (@def:bool-algebra), trừ việc $0 = 1$ khi $L$ có một phần tử.
:::

::: proof
Trước hết ta tập hợp năm quy tắc cho các phần tử $a$, $b$, $x$, $y$ của $L$.

1. $a \le \neg\neg a$, vì $a \wedge \neg a = 0$.
2. Nếu $a \le b$, thì $\neg b \le \neg a$, vì nếu $x \wedge b = 0$ thì $x \wedge a = 0$.
3. $\neg\neg\neg a = \neg a$. Áp dụng quy tắc 1 cho $\neg a$, ta được $\neg a \le \neg\neg\neg a$. Áp dụng quy tắc 2 cho quy tắc 1, ta được bất đẳng thức còn lại.
4. $\neg \bigvee_i a_i = \bigwedge_i \neg a_i$, vì theo luật khung, $x \wedge \bigvee_i a_i = 0$ khi và chỉ khi $x \wedge a_i = 0$ với mỗi $i$.
5. $\neg\neg(x \wedge y) = \neg\neg x \wedge \neg\neg y$. Quy tắc 2 cho $\le$. Với $\ge$, đặt $z = \neg(x \wedge y)$. Khi đó $z \wedge x \wedge y = 0$, nên theo quy tắc 3, $z \wedge x \le \neg y = \neg\neg\neg y$. Vậy $z \wedge x \wedge \neg\neg y = 0$, và theo cùng cách đó $z \wedge \neg\neg y \wedge \neg\neg x = 0$. Do đó $\neg\neg x \wedge \neg\neg y \le \neg z$.

*Giao.* Cho $a_i \in L_{\neg\neg}$ và $m = \bigwedge_i a_i$ trong $L$. Quy tắc 2 cho $\neg\neg m \le \neg\neg a_i = a_i$ với mỗi $i$, nên $\neg\neg m \le m$, và theo quy tắc 1, $m$ là chính quy. Vậy $L_{\neg\neg}$ chứa mọi giao của $L$, kể cả giao rỗng $1$. Theo @prop:lim-complete-lattice, nó là một dàn đầy đủ.

*Hợp.* Phần tử $\neg\neg \bigvee_i a_i$ là chính quy theo quy tắc 3 và nằm trên mỗi $a_i$ theo quy tắc 1. Nếu $b$ là chính quy và $b \ge a_i$ với mỗi $i$, thì theo quy tắc 2, $b = \neg\neg b \ge \neg\neg \bigvee_i a_i$. Vậy $\neg\neg \bigvee_i a_i$ là hợp trong $L_{\neg\neg}$. Ta viết $a \sqcup b$ cho hợp của hai phần tử.

*Các luật.* Các luật giao hoán và các luật cho $0$ và $1$ đúng trong mỗi dàn, và $0 = \neg 1$ là chính quy. Với $a$ chính quy, $\neg a$ là chính quy theo quy tắc 3. Khi đó $a \wedge \neg a = 0$, và theo quy tắc 4, $a \sqcup \neg a = \neg(\neg a \wedge \neg\neg a) = \neg 0 = 1$. Với $a$, $b$, $c$ chính quy, quy tắc 5 và luật khung cho
$$ a \wedge (b \sqcup c) = \neg\neg a \wedge \neg\neg(b \vee c) = \neg\neg\bigl((a \wedge b) \vee (a \wedge c)\bigr) = (a \wedge b) \sqcup (a \wedge c) . $$
Luật phân phối còn lại suy ra từ luật này trong mỗi dàn: $(a \sqcup b) \wedge (a \sqcup c) = a \sqcup (a \wedge c) \sqcup (b \wedge c) = a \sqcup (b \wedge c)$. Cuối cùng, $0 = 1$ trong $L_{\neg\neg}$ chỉ khi $0 = 1$ trong $L$.
:::

Vậy mỗi khung có một phần Boole, và phép toán $\neg\neg$ đưa mỗi phần tử vào phần ấy. Trong $\mathsf{Open}(X)$ ta có $\neg\neg U = \operatorname{int}(\overline{U})$, nên các phần tử chính quy là phần trong của các tập đóng. Chương 8 biến $\neg\neg$ thành tôpô phủ định kép, tôpô “không không”. Các tập mở chính quy của đường thẳng cũng cho một khung không đến từ một không gian nào.

::: example ex:gtop-pointless (Một khung không có điểm)
Cho $L$ là khung các tập con mở chính quy của $\mathbb{R}$. Theo @prop:gtop-regular-elements, nó là một đại số Boole, và nó không có *nguyên tử* nào, tức là không có phần tử khác $0$ nào tối tiểu trong các phần tử khác $0$. Thật vậy, một tập chính quy $U \ne \varnothing$ chứa một khoảng $(a, b)$, và với $c = (a + b)/2$, tập $\operatorname{int}(\overline{(a, c)}) = (a, c)$ là một tập chính quy khác rỗng nhỏ hơn.

Giả sử $L$ đẳng cấu với $\mathsf{Open}(Y)$ với một không gian $Y$. Khi đó $\mathsf{Open}(Y)$ là một đại số Boole, nên mỗi tập mở $U$ thỏa mãn $U \cup \neg U = Y$, và mỗi tập mở là tập đóng. Vì $L \ne \{0\}$, có một điểm $y \in Y$. Bao đóng $C = \overline{\{y\}}$ của nó là tập đóng, nên là tập mở. Mỗi tập mở gặp $C$ thì chứa $y$, vì $C$ là bao đóng của $\{y\}$. Cho $U \subseteq C$ là một tập mở khác rỗng. Khi đó $y \in U$. Tập $C \setminus U$ là tập mở, vì $U$ là tập đóng. Nó không chứa $y$, nên nó rỗng, và $U = C$. Vậy $C$ là một nguyên tử của $\mathsf{Open}(Y)$. Một đẳng cấu bảo toàn các nguyên tử, nên $L$ có một nguyên tử. Điều này sai, nên $L$ không phải là khung các tập mở của một không gian nào.
:::

Mục 7.7 chỉ ra rằng các bó trên khung này không có điểm.

::: check chk:gtop-frames
1. Xích $0 < a < 1$ là một khung. Hãy tính $\neg a$ và $\neg\neg a$, và liệt kê các phần tử chính quy.
2. Trong $\mathsf{Open}(\mathbb{R})$, hãy tìm $\neg U$ và $\neg\neg U$ với $U = \mathbb{R} \setminus \{0\}$.
3. Vì sao bước bắc cầu trong @prop:gtop-join-topology không dùng luật khung?
:::
