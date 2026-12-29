---
title: "Tôpô Grothendieck"
source: content/F10-topos-theory/02-topologies-sites/03-gtop-topologies.md
source_hash: "cb857596"
translator: agent
reviewed_by: ""
---

Bây giờ ta phát biểu ba sự kiện của Mục 2.1 cho các sàng. Một phủ trở thành sàng của nó, và vết của một phủ trên $V \subseteq U$ trở thành kéo lùi theo $V \subseteq U$.

## Định nghĩa

::: definition def:gtop-topology (Tôpô Grothendieck và site) {lean="none: Mathlib có khái niệm này dưới tên CategoryTheory.GrothendieckTopology, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Một **tôpô Grothendieck** $J$ trên $\mathcal{C}$ gán cho mỗi vật $c$ một tập $J(c)$ các sàng trên $c$, với ba tính chất.

1. *Tính cực đại.* $\top_c \in J(c)$.
2. *Tính ổn định.* Nếu $S \in J(c)$ và $f \colon d \to c$, thì $f^* S \in J(d)$.
3. *Tính bắc cầu.* Cho $S \in J(c)$, và cho $R$ là một sàng trên $c$ sao cho $f^* R \in J(d)$ với mỗi $f \colon d \to c$ trong $S$. Khi đó $R \in J(c)$.

Các sàng trong $J(c)$ là các **sàng phủ** của $c$, và ta nói rằng chúng *phủ* $c$. Một **site** là một phạm trù nhỏ cùng với một tôpô Grothendieck.
:::

Tiên đề bắc cầu nói điều này: nếu $R$ phủ $c$ một cách địa phương trên một sàng phủ, thì $R$ phủ $c$. @fig:gtop-transitivity minh họa nó cho các khoảng.

::: figure fig:gtop-transitivity {fig=f10-gtop-transitivity width=0.95}
Tiên đề bắc cầu cho các khoảng. (a) Sàng $S$ do $U_1$ và $U_2$ sinh ra phủ $U$. (b) Sàng $R$ được sinh bởi bốn khoảng $V_1, \dots, V_4$. Kéo lùi của nó về $U_1$ gồm các tập mở nằm trong $U_1$ và nằm trong một $V_k$ nào đó, và kéo lùi ấy phủ $U_1$. (c) Kéo lùi của nó về $U_2$ phủ $U_2$. Vậy $R$ phủ $U$. Chương trình kiểm tra mỗi hợp.
:::

Định nghĩa đòi hỏi một phạm trù nhỏ, để $J(c)$ là một tập con của tập mọi sàng trên $c$. Mọi phạm trù của các site trong tập sách này đều nhỏ, và tại mỗi site ta nói vì sao. Các vật của $\mathcal{C}$ thường được gọi là các *giai đoạn* của site, như trong Chương 1.

Các hệ quả đầu tiên nói rằng các sàng phủ hành xử như một bộ lọc các sàng.

::: proposition prop:gtop-saturation (Sàng lớn hơn và giao) {lean="none: Mathlib có các sự kiện này dưới tên GrothendieckTopology.superset_covering và GrothendieckTopology.intersection_covering, và chương này không có liên kết với Lean"}
Cho $J$ là một tôpô Grothendieck trên $\mathcal{C}$, và cho $c$ là một vật.

1. Nếu $S \in J(c)$ và $S \subseteq R$ với một sàng $R$, thì $R \in J(c)$.
2. Nếu $S, R \in J(c)$, thì $S \cap R \in J(c)$.
3. Cho $R \in J(c)$, và với mỗi $f \colon d \to c$ trong $R$ cho $S_f \in J(d)$. Khi đó sàng $\{ f g : f \in R, \ g \in S_f \}$ phủ $c$.
4. Nếu $\varnothing \in J(c)$, thì mỗi sàng trên $c$ phủ $c$.
:::

::: proof
1. Với $f \in S$ ta có $f \in R$, nên $f^* R = \top_d$ theo @prop:gtop-sieve-pullback. Sàng này phủ $d$ theo tính cực đại. Áp dụng tính bắc cầu với sàng phủ $S$, ta được $R \in J(c)$.
2. Với $f \colon d \to c$ trong $S$, theo @prop:gtop-sieve-pullback ta có $f^* (S \cap R) = f^* S \cap f^* R = \top_d \cap f^* R = f^* R$. Sàng này phủ $d$ theo tính ổn định. Áp dụng tính bắc cầu với $S$, ta được $S \cap R \in J(c)$.
3. Gọi tập này là $T$. Nếu $fg \in T$ và $h$ là một mũi tên đi vào nguồn của $g$, thì $gh \in S_f$, nên $fgh \in T$. Vậy $T$ là một sàng. Với $f \in R$ và $g \in S_f$ ta có $fg \in T$, nên $g \in f^* T$. Do đó $S_f \subseteq f^* T$, và $f^* T$ phủ theo phần 1. Áp dụng tính bắc cầu với $R$, ta được $T \in J(c)$.
4. Đây là phần 1, vì $\varnothing$ nằm trong mỗi sàng.
:::

Phần 3 là sự kiện thứ ba của Mục 2.1: các phủ của các thành viên của một phủ cho một phủ. Phần 2 không có tương tự trong danh sách của Mục 2.1, nhưng nó cũng đúng cho các tập mở. Nếu hai họ phủ $U$, thì các giao $U_i \cap V_j$ phủ $U$.

## Các ví dụ đầu tiên

::: example ex:gtop-extremes (Tôpô nhỏ nhất và tôpô lớn nhất)
Cho $\mathcal{C}$ là một phạm trù nhỏ.

1. *Tôpô tầm thường* có $J(c) = \{\top_c\}$. Ba tiên đề đúng, vì $f^* \top_c = \top_d$, và vì trong tiên đề bắc cầu, nếu $f^* R = \top_d$ với $f = 1_c$ thì $R = \top_c$. Theo tính cực đại, mỗi tôpô chứa tôpô tầm thường.
2. Tôpô trong đó mỗi sàng đều phủ là tôpô lớn nhất. Các tiên đề đúng, vì chúng chỉ đòi hỏi rằng một số sàng phủ.
:::

::: example ex:gtop-open-cover (Tôpô phủ mở)
Cho $X$ là một không gian tôpô (@def:tsp-topology), và cho $\mathsf{Open}(X)$ là tập sắp thứ tự bộ phận các tập mở của nó (@def:shv-open-sets). Nó là một phạm trù nhỏ, vì các vật của nó là các tập con của $X$. Một sàng $S$ trên $U$ là một tập các tập con mở của $U$ chứa mỗi tập con mở của mỗi thành viên của nó. Đặt $S \in J(U)$ nếu $\bigcup S = U$.

Ta kiểm tra các tiên đề. Tính cực đại đúng, vì $U \in \top_U$. Với tính ổn định, cho $\bigcup S = U$ và $V \subseteq U$. Kéo lùi của $S$ theo $V \subseteq U$ là tập các thành viên của $S$ nằm trong $V$. Mỗi điểm của $V$ nằm trong một $W \in S$ nào đó, và do đó nằm trong $W \cap V$, là một phần tử của kéo lùi. Vậy kéo lùi phủ $V$. Với tính bắc cầu, cho $\bigcup S = U$, và cho $R$ là một sàng sao cho với mỗi $W \in S$, các thành viên của $R$ nằm trong $W$ phủ $W$. Khi đó $\bigcup R \supseteq \bigcup S = U$, và $R$ phủ $U$.

Vậy một sàng phủ $U$ khi và chỉ khi nó là sàng sinh bởi một phủ mở của $U$. Đây là *tôpô phủ mở*, và site $(\mathsf{Open}(X), J)$ là site đầu tiên của tập sách.
:::

::: example ex:gtop-chain-two (Mọi tôpô trên một xích có hai phần tử)
Cho $[2]$ là xích $0 < 1$, với mũi tên $i \colon 0 \to 1$. Vật $0$ có các sàng $\varnothing$ và $\top_0$. Vật $1$ có các sàng $\varnothing$, $\{i\}$ và $\top_1$. Ta tìm mọi tôpô.

Nếu $\varnothing$ phủ $0$, thì mỗi sàng trên $0$ phủ $0$. Nếu thêm vào đó $\{i\}$ phủ $1$, thì mỗi sàng $R$ trên $1$ thỏa mãn điều kiện của tính bắc cầu với $S = \{i\}$, vì $i^* R$ là một sàng trên $0$. Vậy mọi sàng phủ $1$. Nếu $\varnothing$ phủ $1$, thì theo @prop:gtop-saturation điều tương tự đúng. Ta được hai tôpô: tôpô có $J(0)$ là mọi sàng và $J(1)$ là $\{\top_1\}$, và tôpô trong đó mọi sàng đều phủ.

Nếu $\varnothing$ không phủ $0$, thì $\varnothing$ không thể phủ $1$, vì $i^* \varnothing = \varnothing$. Sàng $\{i\}$ có thể phủ $1$, vì $i^* \{i\} = \top_0$. Ta được tôpô tầm thường và tôpô có $J(1) = \{ \{i\}, \top_1 \}$. Tổng cộng, $[2]$ có bốn tôpô. Mục 2.9 chỉ ra rằng một tập sắp thứ tự bộ phận hữu hạn có $n$ phần tử có đúng $2^n$ tôpô.
:::

## Tôpô trù mật

Trong một tập sắp thứ tự bộ phận $P$, hãy đọc $q \le p$ là “giai đoạn $q$ đến sau giai đoạn $p$”. Một tập các giai đoạn về sau là *trù mật dưới* $p$ nếu từ mỗi giai đoạn về sau ta có thể đi tiếp tới một giai đoạn nằm trong tập ấy.

::: definition def:gtop-dense (Tôpô trù mật) {lean="none: Mathlib có một tôpô trù mật trên một phạm trù dưới tên CategoryTheory.GrothendieckTopology.dense, và chương này không có liên kết với Lean"}
Cho $P$ là một tập sắp thứ tự bộ phận mà các phần tử tạo thành một tập. Một sàng $S$ trên $p$ là *trù mật dưới* $p$ nếu với mỗi $q \le p$ có $r \le q$ với $r \in S$. **Tôpô trù mật** trên $P$ lấy các sàng trù mật dưới $p$ làm các sàng phủ của $p$.
:::

Ta kiểm tra các tiên đề. Sàng $\top_p = \mathord{\downarrow} p$ trù mật dưới $p$, vì ta có thể lấy $r = q$. Với tính ổn định, cho $S$ trù mật dưới $p$ và $q \le p$. Kéo lùi của $S$ theo $q \le p$ là $S \cap \mathord{\downarrow} q$. Với $q' \le q$ có $r \le q'$ nằm trong $S$, và $r \le q$. Vậy kéo lùi trù mật dưới $q$. Với tính bắc cầu, cho $S$ trù mật dưới $p$, và cho $R$ là một sàng trên $p$ sao cho $R \cap \mathord{\downarrow} q$ trù mật dưới $q$ với mỗi $q \in S$. Với $q' \le p$, chọn $q \le q'$ nằm trong $S$, rồi chọn $r \le q$ nằm trong $R$. Khi đó $r \le q'$, và $R$ trù mật dưới $p$.

::: example ex:gtop-binary-words (Tôpô trù mật trên các từ nhị phân)
Cho $P$ là tập các từ hữu hạn trên hai chữ cái $0$ và $1$, với $w \le v$ nếu $w$ bắt đầu bằng $v$. Vậy một giai đoạn về sau là một từ dài hơn, và từ rỗng $\varepsilon$ là phần tử lớn nhất. Một sàng trên $v$ là một tập các từ bắt đầu bằng $v$, đóng với phép thêm chữ cái vào cuối.

Cho $S = \langle 00, 010, 011 \rangle$ trên $0$. Một từ $q$ bắt đầu bằng $0$ thì là $0$, là $01$, hoặc bắt đầu bằng $00$, $010$ hoặc $011$. Với $q = 0$ lấy $r = 00$, với $q = 01$ lấy $r = 010$, và trong các trường hợp còn lại $q \in S$. Vậy $S$ trù mật dưới $0$ và phủ $0$. Sàng $R = \langle 00, 010 \rangle$ không chứa từ nào bắt đầu bằng $011$, nên không có từ nào bên dưới $011$ nằm trong $R$. Vậy $R$ không trù mật dưới $0$. @fig:gtop-dense cho thấy cả hai sàng, với các từ có độ dài đến $4$.
:::

::: figure fig:gtop-dense {fig=f10-gtop-dense width=0.95}
Cây các từ nhị phân có độ dài đến $4$, với từ rỗng $\varepsilon$ ở trên cùng. (a) Sàng trên $0$ sinh bởi $00$, $010$ và $011$ trù mật dưới $0$. Các từ $0$ và $01$, vẽ bằng nút rỗng, không nằm trong sàng, nhưng từ mỗi từ ấy ta có thể đi tiếp vào sàng. (b) Sàng sinh bởi $00$ và $010$ không trù mật dưới $0$, vì không có từ nào bên dưới $011$ nằm trong nó. Chương trình kiểm tra tính trù mật trên các từ có độ dài đến $4$.
:::

F9 dùng các tập điều kiện trù mật để dựng các bộ lọc generic. Mục 8.8 chỉ ra rằng trên một tập sắp thứ tự bộ phận, tôpô trù mật là tôpô phủ định kép, tức là tôpô của “không không”, và Chương 9 dùng nó để dựng mô hình của chương ấy.

## Tôpô nguyên tử

Trong một phạm trù tùy ý, lựa chọn đơn giản nhất là cho mỗi sàng khác rỗng đều phủ. Lựa chọn này chỉ hợp lệ dưới một điều kiện.

::: definition def:gtop-atomic (Tôpô nguyên tử) {lean="none: định nghĩa này là một trường hợp đặc biệt của định nghĩa tôpô Grothendieck, và chương này không có liên kết với Lean"}
Một phạm trù nhỏ $\mathcal{C}$ thỏa mãn *điều kiện hình vuông* nếu với hai mũi tên bất kỳ $f \colon d \to c$ và $g \colon e \to c$ có các mũi tên $h \colon b \to d$ và $k \colon b \to e$ với $f h = g k$. Khi điều kiện này đúng, **tôpô nguyên tử** trên $\mathcal{C}$ lấy các sàng khác rỗng trên $c$ làm các sàng phủ của $c$.
:::

::: proposition prop:gtop-atomic (Khi nào các sàng khác rỗng tạo thành một tôpô) {lean="none: chứng minh là một phép kiểm tra ngắn ba tiên đề, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Các sàng khác rỗng tạo thành một tôpô Grothendieck trên $\mathcal{C}$ khi và chỉ khi $\mathcal{C}$ thỏa mãn điều kiện hình vuông.
:::

::: proof
Tính cực đại luôn đúng, vì $1_c \in \top_c$. Tính bắc cầu cũng luôn đúng. Cho $S$ khác rỗng, và cho $f^* R$ khác rỗng với mỗi $f \in S$. Lấy $f \in S$ và $h \in f^* R$. Khi đó $fh \in R$, nên $R$ khác rỗng.

Vậy các sàng khác rỗng tạo thành một tôpô khi và chỉ khi tính ổn định đúng. Giả sử điều kiện hình vuông đúng, và cho $S$ là một sàng khác rỗng trên $c$ với $g \in S$. Với $f \colon d \to c$, chọn $h$ và $k$ với $fh = gk$. Khi đó $fh \in S$, nên $h \in f^* S$, và $f^* S$ khác rỗng. Ngược lại, giả sử tính ổn định đúng, và cho $f \colon d \to c$ và $g \colon e \to c$. Sàng $\langle g \rangle$ khác rỗng, nên $f^* \langle g \rangle$ có một phần tử $h$. Khi đó $fh \in \langle g \rangle$, nên $fh = gk$ với một $k$ nào đó.
:::

::: example ex:gtop-atomic (Các tôpô nguyên tử)
1. Một tập sắp thứ tự bộ phận thỏa mãn điều kiện hình vuông khi và chỉ khi hai phần tử bất kỳ nằm dưới cùng một phần tử có một cận dưới chung. Một xích thỏa mãn điều kiện này, và mỗi tập sắp thứ tự bộ phận có phần tử nhỏ nhất cũng vậy. Trên xích $[2]$, tôpô nguyên tử là tôpô có $J(1) = \{ \{i\}, \top_1 \}$ của @ex:gtop-chain-two.
2. Trong một nhóm $G$, mỗi sàng khác rỗng chính là $G$, vì nếu $s \in S$ thì $g = s (s^{-1} g) \in S$. Điều kiện hình vuông được thỏa mãn khi lấy $h = 1$ và $k = g^{-1} f$, và tôpô nguyên tử là tôpô tầm thường.
3. Trong vị nhóm $\{1, e\}$ với $ee = e$, các sàng là $\varnothing$, $\{e\}$ và $\top$. Điều kiện hình vuông được thỏa mãn khi lấy $h = k = e$, vì $f e = e$ với mỗi $f$. Tôpô nguyên tử có các sàng phủ $\{e\}$ và $\top$.
4. Phạm trù $\mathbb{G}$ của Chương 1, mà các tiền bó trên nó là các đồ thị có hướng, không thỏa mãn điều kiện này. Với các mũi tên $s, t \colon V \to E$, không có mũi tên $h$, $k$ nào với $sh = tk$, vì mũi tên duy nhất đi vào $V$ là $1_V$.
:::

Một site nguyên tử sẽ trở lại trong Chương 3 và Chương 10. Cố định một tập vô hạn đếm được $A$ các tên. Cho $\mathsf{FinInj}$ là phạm trù có các vật là các tập con hữu hạn của $A$ và có các mũi tên là các đơn ánh giữa chúng. Nó là một phạm trù nhỏ, vì các tập con hữu hạn của $A$ tạo thành một tập hợp. Site là phạm trù đối $\mathsf{FinInj}^{\mathrm{op}}$. Một mũi tên $d \to c$ của site là một đơn ánh $c \to d$: một giai đoạn về sau $d$ có các tên của $c$ và có thể có thêm tên khác.

::: example ex:gtop-fininj (Tôpô nguyên tử trên các tập hữu hạn với các đơn ánh)
Trong $\mathsf{FinInj}^{\mathrm{op}}$, hai mũi tên $d \to c$ và $e \to c$ là hai đơn ánh $i \colon c \to d$ và $j \colon c \to e$. Điều kiện hình vuông đòi hỏi một tập $b$ và các đơn ánh $i' \colon d \to b$ và $j' \colon e \to b$ với $i' i = j' j$. Vậy hai đơn ánh đi ra từ cùng một tập phải được nối lại. Ta nối chúng như sau. Chọn một tập hữu hạn $b \subseteq A$ và một song ánh giữa $b$ và hợp rời của $d$ và $e \setminus j(c)$. Cho $i'$ đưa $d$ tới bản sao của nó trong $b$. Cho $j'$ đưa $j(x)$ tới bản sao của $i(x)$ với $x \in c$, và đưa mỗi phần tử khác của $e$ tới bản sao của nó trong $b$. Khi đó $j'$ là đơn ánh, vì $i$ là đơn ánh và hai phần của $b$ rời nhau. Ngoài ra $j' j = i' i$. @fig:gtop-atomic cho thấy trường hợp nhỏ nhất. Vậy $\mathsf{FinInj}^{\mathrm{op}}$ có tôpô nguyên tử.
:::

::: figure fig:gtop-atomic {fig=f10-gtop-atomic width=0.6}
Hình vuông nối hai đơn ánh đi ra từ cùng một tập, vẽ trong $\mathsf{FinInj}$. Các đơn ánh $i$ và $j$ thêm các tên mới $y$ và $z$ vào $\{x\}$. Các phép bao hàm $i'$ và $j'$ vào $\{x, y, z\}$ thỏa mãn $i' i = j' j$. Trong site $\mathsf{FinInj}^{\mathrm{op}}$, cả bốn mũi tên đều chỉ theo hướng ngược lại. Chương trình kiểm tra rằng các ánh xạ là đơn ánh và hình vuông giao hoán.
:::

Hình vuông trong hình không phải là một đối tích thớ: $\{x, y\}$ và $\{x, z\}$ cũng có thể được nối vào $\{x, y\}$, với $z \mapsto y$. Mục 2.4 đưa ra hai mũi tên của $\mathsf{FinInj}$ không có đối tích thớ, nên site không có mọi tích thớ. Mục 2.6 tính các bó trên chính $\mathsf{FinInj}$, và ở đó câu trả lời nhỏ hơn nhiều.

::: check chk:gtop-topologies
1. Cho $J$ là một tôpô với $S \in J(c)$ và $f \in S$. Chỉ ra rằng $f^* S \in J(d)$ mà không dùng tiên đề ổn định.
2. Trong tôpô phủ mở trên $\mathsf{Open}(X)$, những sàng nào phủ tập mở rỗng?
3. Những sàng nào trên từ $01$ trù mật dưới $01$? Sàng rỗng có phải là một trong số chúng không?
4. Trên xích $[3] = \{0 < 1 < 2\}$, những sàng nào phủ $2$ trong tôpô nguyên tử?
:::
