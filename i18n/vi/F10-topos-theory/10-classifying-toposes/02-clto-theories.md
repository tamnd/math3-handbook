---
title: "Các lý thuyết hình học"
source: content/F10-topos-theory/10-classifying-toposes/02-clto-theories.md
source_hash: "7f6faa3b"
translator: agent
reviewed_by: ""
---

Các lý thuyết của chương này có nhiều loại, và chúng chỉ dùng một tập hạn chế các phép nối. Với các phép nối này, nghĩa của một công thức được chuyển qua ảnh ngược của mỗi cấu xạ hình học. Mục này định nghĩa các công thức, các lý thuyết và các mô hình của chúng trong một topos Grothendieck.

## Bộ ký hiệu và cấu trúc

Một *bộ ký hiệu* (signature) $\Sigma$ có ba phần.

1. Một tập các *loại* $A, B, \dots$.
2. Một tập các *ký hiệu hàm* $f \colon A_1 \cdots A_n \to B$, mỗi ký hiệu đi kèm một danh sách các loại và một loại. Nếu $n = 0$, ký hiệu đó là một *hằng* thuộc loại $B$.
3. Một tập các *ký hiệu quan hệ* $R \subseteq A_1 \cdots A_n$, mỗi ký hiệu đi kèm một danh sách các loại.

Với mỗi loại có vô hạn biến $x \colon A$. Các hạng thức được dựng từ các biến bằng các ký hiệu hàm, như trong F2 (@def:fol-term) nhưng có thêm các loại. Một *ngữ cảnh* là một danh sách $\vec{x} = (x_1 \colon A_1, \dots, x_n \colon A_n)$ các biến đôi một khác nhau, như trong Chương 6. Một hạng thức trong ngữ cảnh $\vec{x}$ có mọi biến của nó nằm trong $\vec{x}$.

Cho $\mathcal{E}$ là một topos Grothendieck. Một *$\Sigma$-cấu trúc* $M$ trong $\mathcal{E}$ cho một vật $MA$ với mỗi loại $A$, một mũi tên $Mf \colon MA_1 \times \dots \times MA_n \to MB$ với mỗi ký hiệu hàm, và một vật con $MR \rightarrowtail MA_1 \times \dots \times MA_n$ với mỗi ký hiệu quan hệ. Với một ngữ cảnh $\vec{x}$, viết $M\vec{x} = MA_1 \times \dots \times MA_n$, với $M() = 1$. Một *đồng cấu* $h \colon M \to N$ là một họ các mũi tên $h_A \colon MA \to NA$ giao hoán với mỗi cặp $Mf$ và $Nf$, sao cho $MR \le (h_{A_1} \times \dots \times h_{A_n})^{-1}(NR)$ với mỗi $R$.

## Công thức hình học

::: definition def:clto-geometric-formula (Công thức hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $\Sigma$ là một bộ ký hiệu. Các **công thức hình học** trong một ngữ cảnh $\vec{x}$ được định nghĩa bởi các quy tắc sau.

1. Nếu $s$ và $t$ là các hạng thức cùng một loại trong ngữ cảnh $\vec{x}$, thì $s = t$ là một công thức hình học. Nếu $R \subseteq A_1 \cdots A_n$ và $t_1, \dots, t_n$ là các hạng thức thuộc các loại này, thì $R(t_1, \dots, t_n)$ là một công thức hình học. Đó là các công thức *nguyên tử*.
2. $\top$ là một công thức hình học, và nếu $\varphi$ và $\psi$ là công thức hình học thì $\varphi \wedge \psi$ cũng vậy.
3. Nếu $I$ là một tập và mỗi $\varphi_i$, $i \in I$, là một công thức hình học trong ngữ cảnh $\vec{x}$, thì $\bigvee_{i \in I} \varphi_i$ là một công thức hình học. Với $I = \varnothing$ ta viết $\bot$.
4. Nếu $\varphi$ là một công thức hình học trong ngữ cảnh $\vec{x}, y$, thì $\exists y \, \varphi$ là một công thức hình học trong ngữ cảnh $\vec{x}$.

Một công thức hình học là *mạch lạc* nếu mỗi phép hợp trong nó là hữu hạn, và là *chính quy* nếu nó không có phép hợp nào.
:::

Không có $\Rightarrow$, không có $\forall$ và không có $\neg$. Ta viết $\{\vec{x} . \varphi\}$ cho công thức $\varphi$ trong ngữ cảnh $\vec{x}$. Quy tắc 3 cho phép lấy hợp trên mỗi tập, nên các công thức hình học trong một ngữ cảnh tạo thành một lớp thực sự. Mục 10.3 chứng minh rằng, sai khác một tương đương chứng minh được, chúng tạo thành một tập (@lem:clto-normal-form). @fig:clto-fragments cho thấy các mảnh của logic hình học.

::: figure fig:clto-fragments {fig=f10-clto-fragments width=0.85}
Bốn mảnh lồng nhau của logic hình học, cùng các phép nối mà mỗi mảnh thêm vào: đại số (các phương trình), chính quy ($\top$, $\wedge$, $\exists$), mạch lạc ($\bigvee$ hữu hạn cùng $\bot$) và hình học ($\bigvee$ trên mỗi tập). Cạnh mỗi mảnh có một lý thuyết mà các tiên đề của nó cần đến mảnh đó: các nhóm, các ánh xạ lên, các vành địa phương và các nhóm xoắn. Chương trình kiểm tra rằng mỗi tiên đề mẫu chỉ dùng các phép nối của mảnh của nó, và không nằm trong mảnh nhỏ hơn kế tiếp.
:::

Cho $M$ là một $\Sigma$-cấu trúc trong $\mathcal{E}$. Một công thức $\{\vec{x} . \varphi\}$ nhận một vật con $[\![ \vec{x} . \varphi ]\!]_M$ của $M\vec{x}$. Dịch $\varphi$ sang ngôn ngữ nội tại của $\mathcal{E}$ (@def:intl-language): loại $A$ trở thành kiểu $MA$, ký hiệu $f$ trở thành mũi tên $Mf$, và $R(\vec{t})$ trở thành $\vec{t} \in MR$. Khi đó @def:intl-interpretation cho nghĩa của $\top$, $\wedge$, $=$ và $\exists$. Theo @prop:intl-substitution, $R(\vec{t})$ có nghĩa là $[\![ \vec{t} ]\!]^{-1}(MR)$. Chỉ có $\bigvee$ là mới. Nó có nghĩa là phép hợp trong $\operatorname{Sub}(M\vec{x})$:
$$ [\![ \vec{x} . \textstyle\bigvee_i \varphi_i ]\!]_M = \operatorname{im} \Bigl( \coprod_{i} [\![ \vec{x} . \varphi_i ]\!]_M \to M\vec{x} \Bigr) . $$
Ảnh này là cận trên nhỏ nhất của các $[\![ \vec{x} . \varphi_i ]\!]_M$. Thật vậy, một vật con $B$ chứa mỗi vật con đó thì nhận ánh xạ từ đối tích, nên nó chứa ảnh. Với một phép hợp hữu hạn, điều này khớp với $\vee$ trong Chương 6. Ta viết $[\![ \varphi ]\!]$ khi $M$ và $\vec{x}$ đã rõ.

## Lý thuyết và mô hình

::: definition def:clto-geometric-theory (Lý thuyết hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $\Sigma$ là một bộ ký hiệu. Một *dãy suy diễn hình học* là một biểu thức $\varphi \vdash_{\vec{x}} \psi$, trong đó $\varphi$ và $\psi$ là các công thức hình học trong ngữ cảnh $\vec{x}$. Một **lý thuyết hình học** $\mathbb{T}$ trên $\Sigma$ là một tập các dãy suy diễn hình học, gọi là các *tiên đề* của nó. Nó là một **lý thuyết mạch lạc** nếu mỗi công thức trong các tiên đề của nó là mạch lạc.

Một dãy suy diễn $\varphi \vdash_{\vec{x}} \psi$ là *hằng đúng* trong một $\Sigma$-cấu trúc $M$ nếu $[\![ \vec{x} . \varphi ]\!]_M \le [\![ \vec{x} . \psi ]\!]_M$ trong $\operatorname{Sub}(M\vec{x})$. Một **mô hình trong một topos** $\mathcal{E}$ của $\mathbb{T}$ là một $\Sigma$-cấu trúc mà trong đó mỗi tiên đề là hằng đúng. Các mô hình và các đồng cấu giữa chúng tạo thành phạm trù $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$.
:::

Một dãy suy diễn nói “với mọi $\vec{x}$, nếu $\varphi$ thì $\psi$”. Vậy một phép kéo theo và một khối các lượng từ phổ dụng đứng ở bên ngoài, và không ở đâu bên trong. Trong $\mathsf{Set}$, một mô hình của một lý thuyết mạch lạc có một loại và có tập nền khác rỗng là một mô hình theo nghĩa của F2 (@def:fol-model) của các câu $\forall \vec{x} \, (\varphi \to \psi)$. Trong chương này, từ “mô hình” luôn có nghĩa là một mô hình của một lý thuyết hình học trong một topos.

Mỗi dãy suy diễn mang theo ngữ cảnh của nó, và các loại có thể rỗng. Lấy một loại $A$. Dãy suy diễn $\top \vdash_{x} \bot$ nói rằng $MA$ là một vật đầu. Dãy suy diễn $\top \vdash_{()} \bot$ nói rằng $1 \le 0$ trong $\operatorname{Sub}(1)$, nên topos là tầm thường. Dãy suy diễn thứ nhất không cho dãy suy diễn thứ hai: tập rỗng là một mô hình của dãy thứ nhất trong $\mathsf{Set}$. Vậy các quy tắc của Mục 10.3 không cho phép bỏ một biến khỏi một ngữ cảnh. Một biến chỉ ra khỏi ngữ cảnh qua phép thế hoặc dưới $\exists$, như trong Chương 6 (@def:intl-deduction).

Bảng sau cho năm lý thuyết. Trong mỗi lý thuyết, các biến của một tiên đề tạo thành ngữ cảnh của tiên đề đó.

| Lý thuyết | Bộ ký hiệu | Các tiên đề ngoài những tiên đề hiển nhiên |
| --- | --- | --- |
| nhóm | một loại, $m$, $e$, $i$ | các phương trình nhóm, chẳng hạn $\top \vdash_{x} m(x, i(x)) = e$ |
| nhóm xoắn | như cho nhóm | $\top \vdash_{x} \bigvee_{n \ge 1} x^n = e$ |
| vành địa phương | một loại, $0$, $1$, $+$, $-$, $\cdot$ | các phương trình vành; $0 = 1 \vdash_{()} \bot$; $\top \vdash_{x} \exists y \, (x y = 1) \vee \exists y \, ((1 - x) y = 1)$ |
| thứ tự tuyến tính | một loại, $\le$ | phản xạ, bắc cầu; $x \le y \wedge y \le x \vdash_{x, y} x = y$; $\top \vdash_{x, y} x \le y \vee y \le x$ |
| tập quyết định được vô hạn | một loại, $\#$ | $x \# x \vdash_{x} \bot$; $\top \vdash_{x, y} x = y \vee x \# y$; với mỗi $n \ge 0$, $\top \vdash_{x_1, \dots, x_n} \exists y \, \bigwedge_{i} y \# x_i$ |

Ở đây $x^n$ là hạng thức $m(x, m(x, \dots))$ với $n$ bản sao của $x$. Lý thuyết nhóm là một lý thuyết đại số. Lý thuyết vành địa phương và lý thuyết thứ tự tuyến tính là các lý thuyết mạch lạc. Lý thuyết nhóm xoắn cần một phép hợp vô hạn. Lý thuyết cuối cùng là mạch lạc, nhưng nó có vô hạn tiên đề. Trong $\mathsf{Set}$, các mô hình của nó là các tập vô hạn với $\#$ là quan hệ khác nhau. Mục 10.9 phân loại lý thuyết này.

## Ảnh ngược bảo toàn mô hình

Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học, và cho $M$ là một $\Sigma$-cấu trúc trong $\mathcal{E}$. Hàm tử $f^\ast$ bảo toàn các tích hữu hạn và các đơn cấu, nên $f^\ast M$ là một $\Sigma$-cấu trúc trong $\mathcal{F}$, với $(f^\ast M) A = f^\ast(MA)$. Ta đồng nhất $f^\ast(M\vec{x})$ với $(f^\ast M)\vec{x}$.

::: proposition prop:clto-inverse-image (Ảnh ngược của các mô hình) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học và cho $M$ là một $\Sigma$-cấu trúc trong $\mathcal{E}$. Với mỗi công thức hình học $\{\vec{x} . \varphi\}$, vật con $[\![ \vec{x} . \varphi ]\!]_{f^\ast M}$ là $f^\ast [\![ \vec{x} . \varphi ]\!]_M$. Vậy $f^\ast$ gửi các mô hình của một lý thuyết hình học $\mathbb{T}$ đến các mô hình, và nó cho một hàm tử $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \to \mathsf{Mod}_{\mathbb{T}}(\mathcal{F})$.
:::

::: proof
*Kế hoạch.* Hàm tử $f^\ast$ là một liên hợp trái bảo toàn các giới hạn hữu hạn. Vậy nó bảo toàn các giới hạn hữu hạn, mọi đối giới hạn, các đơn cấu và các toàn cấu. Mỗi mục trong định nghĩa về nghĩa của công thức đều là một trong các phép dựng này.

Nghĩa của một hạng thức được dựng từ các phép chiếu, các tích của các mũi tên và các mũi tên $Mf$, nên $f^\ast$ gửi nó đến nghĩa trong $f^\ast M$. Một phương trình có nghĩa là một bộ cân bằng, và $R(\vec{t})$ có nghĩa là một kéo lùi của $MR$. Cả hai đều là giới hạn hữu hạn. Công thức $\top$ có nghĩa là vật con lớn nhất, và $\wedge$ có nghĩa là một tích thớ. Với $\exists$ và với $\bigvee$, nghĩa của công thức là ảnh của một mũi tên, cụ thể là của một phép chiếu hoặc của một ánh xạ đi ra từ một đối tích. Hàm tử $f^\ast$ bảo toàn các tích và các đối tích. Nó cũng bảo toàn các phân tích ảnh, vì nó gửi toàn cấu đến toàn cấu và đơn cấu đến đơn cấu. Bây giờ một phép quy nạp theo công thức cho khẳng định thứ nhất.

Cho $\varphi \vdash_{\vec{x}} \psi$ là hằng đúng trong $M$. Hàm tử $f^\ast$ bảo toàn thứ tự của các vật con, nên $f^\ast[\![ \varphi ]\!] \le f^\ast[\![ \psi ]\!]$, và dãy suy diễn là hằng đúng trong $f^\ast M$. Một đồng cấu $h$ cho $f^\ast h$. Nó giao hoán với các mũi tên $f^\ast(Mf)$, và $f^\ast$ giữ bất đẳng thức $MR \le h^{-1}(NR)$, vì nó bảo toàn các kéo lùi.
:::

Ảnh trực tiếp không bảo toàn mô hình. Cho $\mathbb{T}$ có một loại và tiên đề $\top \vdash_{()} \exists x \, \top$, nói rằng “loại này có phần tử”. Cho $G = \mathbb{Z}/2$, và cho $\mathsf{B}G$ là topos các $G$-tập (@def:shfs-continuous-g-set, với tôpô rời rạc). Tập $G$ với tác động bằng phép nhân bên trái là một mô hình, vì $G \to 1$ là một toàn ánh và do đó là một toàn cấu trong $\mathsf{B}G$. Ảnh trực tiếp của $\gamma \colon \mathsf{B}G \to \mathsf{Set}$ là $\gamma_\ast X = \mathsf{B}G(1, X)$, tập các điểm bất động. Tác động trên $G$ không có điểm bất động nào, nên $\gamma_\ast G = \varnothing$, và tập này không phải là một mô hình.

## Các thứ tự đầy đủ không có lý thuyết hình học

Một cấu trúc con của một $\Sigma$-cấu trúc $M$ trong $\mathsf{Set}$ là một họ các tập con đóng với các hàm, với các quan hệ được hạn chế lên đó.

::: lemma lem:clto-directed-unions (Hợp định hướng của các mô hình) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết hình học và $M$ là một $\Sigma$-cấu trúc trong $\mathsf{Set}$. Cho $(M_i)_{i \in I}$ là các cấu trúc con, với $I$ là một tập định hướng khác rỗng, $M_i \subseteq M_j$ khi $i \le j$, và $M = \bigcup_i M_i$. Nếu mỗi $M_i$ là một mô hình của $\mathbb{T}$, thì $M$ là một mô hình.
:::

::: proof
*Bước 1.* Cho $N \subseteq N'$ là các cấu trúc con của $M$, và cho $\vec{a}$ nằm trong $N$. Nếu $N \models \varphi(\vec{a})$, thì $N' \models \varphi(\vec{a})$. Một hạng thức có cùng giá trị trong $N$ và trong $N'$, nên điều này đúng với các công thức nguyên tử. Mỗi phép $\top$, $\wedge$, $\bigvee$ và $\exists$ giữ nguyên tính chất này, vì một nhân chứng trong $N$ là một nhân chứng trong $N'$.

*Bước 2.* Ta chứng minh bằng quy nạp theo $\varphi$ rằng $M \models \varphi(\vec{a})$ cho $M_i \models \varphi(\vec{a})$ với một $i$ nào đó mà $\vec{a}$ nằm trong $M_i$. Hữu hạn phần tử luôn nằm trong một $M_i$ chung, vì $I$ là định hướng và khác rỗng. Điều này cho khẳng định với các công thức nguyên tử và $\top$. Với $\varphi \wedge \psi$, lấy một cận trên $k$ của hai chỉ số và dùng bước 1 cho $M_i \subseteq M_k$. Với $\bigvee$, dùng một vế tuyển đúng. Với $\exists y \, \varphi$, chọn một nhân chứng $b$ trong $M$, và dùng giả thiết quy nạp cho $\varphi(\vec{a}, b)$.

*Bước 3.* Cho $\varphi \vdash_{\vec{x}} \psi$ là một tiên đề và $M \models \varphi(\vec{a})$. Theo bước 2, $M_i \models \varphi(\vec{a})$ với một $i$ nào đó. Vậy $M_i \models \psi(\vec{a})$, và $M \models \psi(\vec{a})$ theo bước 1.
:::

Một thứ tự tuyến tính là *đầy đủ* nếu mỗi tập con có một cận trên nhỏ nhất. Một thứ tự tuyến tính hữu hạn khác rỗng là đầy đủ, và tập con rỗng có phần tử nhỏ nhất làm cận của nó. Các thứ tự $\{0, \dots, n\}$ tạo thành một xích các cấu trúc con có hợp là $\mathbb{N}$, và bản thân $\mathbb{N}$ không có cận trên nào. Vậy theo @lem:clto-directed-unions, không có lý thuyết hình học nào trên bộ ký hiệu $\{\le\}$ mà các mô hình của nó trong $\mathsf{Set}$ đúng là các thứ tự tuyến tính đầy đủ.

::: check chk:clto-theories
1. Nêu một dãy suy diễn hình học nói rằng một ánh xạ $f \colon A \to B$ của một bộ ký hiệu có hai loại là toàn ánh.
2. Lý thuyết các trường với tiên đề $\top \vdash_{x} x = 0 \vee \exists y \, (x y = 1)$ có phải là một lý thuyết hình học không? Nó có phải là một lý thuyết mạch lạc không?
:::
