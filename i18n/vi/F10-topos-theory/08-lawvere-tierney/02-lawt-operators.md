---
title: "Chân lý địa phương"
source: content/F10-topos-theory/08-lawvere-tierney/02-lawt-operators.md
source_hash: "92192dad"
translator: agent
reviewed_by: ""
---

Trong chương này $\mathcal{E}$ là một topos với bộ phân loại vật con $\top \colon 1 \to \Omega$. Với một vật con $A$ của $X$, ta viết $\chi_A \colon X \to \Omega$ cho ánh xạ phân loại của nó (@def:etop-classifier), và viết $\wedge, \vee, \Rightarrow \colon \Omega \times \Omega \to \Omega$ và $\bot \colon 1 \to \Omega$ cho các ánh xạ của @prop:etop-internal-heyting. Một ánh xạ $T \to \Omega$ là một *giá trị chân lý tại giai đoạn* $T$. Ta viết $\top_T = \top \, !_T$ cho giá trị chân lý “đúng” tại $T$.

Hai sự kiện về các ánh xạ phân loại được dùng nhiều lần. Thứ nhất, với $f \colon Y \to X$ ta có $\chi_A f = \chi_{f^{-1} A}$, vì một kéo lùi của một kéo lùi là một kéo lùi. Thứ hai, một ánh xạ $g \colon T \to X$ phân tích qua $A$ khi và chỉ khi $\chi_A g = \top_T$. Đặc biệt, hai ánh xạ $\phi, \psi \colon X \to \Omega$ bằng nhau khi $\phi g = \top_T$ và $\psi g = \top_T$ đúng với cùng các ánh xạ $g \colon T \to X$. Để thấy điều này, lấy $g$ là đơn cấu của $\phi^{-1}(\top)$, rồi lấy $g$ là đơn cấu của $\psi^{-1}(\top)$. Kết quả là $\phi^{-1}(\top) = \psi^{-1}(\top)$.

## Các toán tử và các bao đóng

::: definition def:lawt-topology (Tôpô Lawvere-Tierney) {lean="none: chương này không có liên kết với Lean"}
Một **tôpô Lawvere-Tierney** trên $\mathcal{E}$, gọi tắt là một *toán tử*, là một ánh xạ $j \colon \Omega \to \Omega$ với
$$ j \top = \top , \qquad j j = j , \qquad j \circ \wedge = \wedge \circ (j \times j) . $$
Với một vật con $A$ của $X$, *bao đóng* $\overline{A}$ của $A$ đối với $j$ là vật con của $X$ với $\chi_{\overline{A}} = j \chi_A$. Vật con $A$ là một **vật con trù mật** của $X$ nếu $\overline{A} = X$, và là một **vật con đóng** nếu $\overline{A} = A$.

Một **toán tử bao đóng phổ dụng** trên $\mathcal{E}$ cho mỗi vật con $A$ của mỗi vật $X$ một vật con $\overline{A}$ của $X$ sao cho, với mọi $A, B \in \operatorname{Sub}(X)$ và mỗi ánh xạ $f \colon Y \to X$:
$$ A \le \overline{A} , \qquad \overline{\overline{A}} = \overline{A} , \qquad \overline{A \wedge B} = \overline{A} \wedge \overline{B} , \qquad f^{-1} (\overline{A}) = \overline{f^{-1} A} . $$
:::

Quy tắc thứ ba của một toán tử bao đóng làm cho nó đơn điệu: nếu $A \le B$, thì $A = A \wedge B$, nên $\overline{A} = \overline{A} \wedge \overline{B} \le \overline{B}$. Quy tắc thứ tư, *tính ổn định*, nói rằng bao đóng giao hoán với mỗi phép đổi giai đoạn. Một vật con trù mật là một vật con “đúng hầu khắp nơi” theo nghĩa của $j$, như khoảng bỏ đi điểm giữa trong Mục 8.1.

Mỗi topos đều có hai toán tử sau. Ánh xạ đồng nhất $1_\Omega$ có $\overline{A} = A$: mỗi vật con là đóng, và chỉ $X$ là trù mật trong $X$. Ánh xạ $\top \, !_\Omega$ có $\overline{A} = X$: mỗi vật con là trù mật, và chỉ $X$ là đóng trong $X$. Trong topos tầm thường, nơi $0 \cong 1$, hai toán tử này là cùng một ánh xạ.

## Ba dạng của một khái niệm

Bao đóng của vật con $\top \colon 1 \rightarrowtail \Omega$ là vật con $J$ của $\Omega$ với $\chi_J = j \chi_\top = j$, vì $\chi_\top = 1_\Omega$. Với một giá trị chân lý $p \colon T \to \Omega$, ta viết $p \in J$ khi $p$ phân tích qua $J$, tức là khi $j p = \top_T$. Đây là các *giá trị chân lý trù mật*. Nếu $p = \chi_P$, thì $j p = \chi_{\overline{P}}$, nên $p \in J$ khi và chỉ khi $P$ trù mật trong $T$. @fig:lawt-three-forms cho thấy ba dạng và các ánh xạ giữa chúng.

::: figure fig:lawt-three-forms {fig=f10-lawt-three-forms width=0.9}
Ba dạng của một tôpô Lawvere-Tierney và các ánh xạ của @thm:lawt-closure. Một toán tử $j$ cho bao đóng với $\chi_{\overline{A}} = j \chi_A$. Một bao đóng cho $J$, bao đóng của $\top$ trong $\Omega$. Một vật con $J$ cho lại $j = \chi_J$. Chương trình kiểm tra trên các tiền bó trên xích $0 < 1 < 2$ rằng mỗi toán tử trong $8$ toán tử đi trọn vòng qua bao đóng của các tiền bó con của $\Omega$ rồi trở về.
:::

::: theorem thm:lawt-closure (Các toán tử, các bao đóng và các giá trị chân lý trù mật) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos. Các ánh xạ sau là các song ánh giữa ba tập dưới đây.

1. Các toán tử $j$ trên $\mathcal{E}$.
2. Các toán tử bao đóng phổ dụng trên $\mathcal{E}$.
3. Các vật con $J$ của $\Omega$ sao cho, với mỗi vật $T$ và mọi $p, q \colon T \to \Omega$:
   (D1) $\top_T \in J$; (D2) $\wedge(p, q) \in J$ khi và chỉ khi $p \in J$ và $q \in J$; (D3) nếu $\chi_J \, p \in J$, thì $p \in J$.

Một toán tử $j$ đi đến bao đóng với $\chi_{\overline{A}} = j \chi_A$. Một bao đóng đi đến $J = \overline{\{\top\}}$, bao đóng của $\top \colon 1 \rightarrowtail \Omega$. Một vật con $J$ đi đến $\chi_J$. Hợp thành của ba ánh xạ, từ một tập bất kỳ trong ba tập trở về chính nó, là ánh xạ đồng nhất.
:::

::: proof
*Từ một toán tử đến một bao đóng.* Cho $j$ là một toán tử, và cho $\overline{A}$ là vật con mà $j \chi_A$ phân loại. Với $f \colon Y \to X$,
$$ \chi_{f^{-1} \overline{A}} = j \chi_A f = j \chi_{f^{-1} A} = \chi_{\overline{f^{-1} A}} , $$
đây là tính ổn định. Với $A, B \in \operatorname{Sub}(X)$, @prop:etop-internal-heyting cho
$$ \chi_{\overline{A \wedge B}} = j \circ \wedge (\chi_A, \chi_B) = \wedge (j \chi_A, j \chi_B) = \chi_{\overline{A} \wedge \overline{B}} . $$
Tiếp theo, $\chi_{\overline{\overline{A}}} = j j \chi_A = j \chi_A$. Cuối cùng, cho $m \colon A \rightarrowtail X$ là đơn cấu. Khi đó $\chi_A m = \top_A$, nên $\chi_{\overline{A}} m = j \top \, !_A = \top_A$, và $m$ phân tích qua $\overline{A}$. Vậy $A \le \overline{A}$.

*Từ một bao đóng đến một toán tử.* Cho $A \mapsto \overline{A}$ là một toán tử bao đóng phổ dụng, cho $J = \overline{\{\top\}}$, và cho $j = \chi_J$. Vì $A = \chi_A^{-1}(\top)$, tính ổn định cho
$$ \overline{A} = \chi_A^{-1} (\overline{\{\top\}}) = \chi_A^{-1} (J) , \qquad \text{nên} \qquad \chi_{\overline{A}} = \chi_J \chi_A = j \chi_A . \tag{$\ast$} $$
Ta kiểm tra ba quy tắc cho $j$. Thứ nhất, $\top^{-1}(J) = \overline{\top^{-1} \{\top\}} = \overline{1} = 1$, theo tính ổn định và $1 \le \overline{1}$. Vậy $j \top = \chi_1 = \top$. Thứ hai, theo $(\ast)$ với $A = J$, ta được $j j = \chi_J \chi_J = \chi_{\overline{J}} = \chi_J = j$, vì $\overline{J} = \overline{\overline{\{\top\}}} = J$. Thứ ba, trong $\Omega \times \Omega$ cho $P_i$ là vật con mà phép chiếu $\pi_i$ phân loại, với $i = 1, 2$. Khi đó $\wedge = \wedge(\pi_1, \pi_2)$ phân loại $P_1 \wedge P_2$, và $(\ast)$ cho
$$ j \circ \wedge = \chi_{\overline{P_1 \wedge P_2}} = \chi_{\overline{P_1} \wedge \overline{P_2}} = \wedge (j \pi_1, j \pi_2) = \wedge \circ (j \times j) . $$

*Hai tập đầu.* Bắt đầu với một toán tử $j$. Bao đóng của nó cho $J = \overline{\{\top\}}$ với $\chi_J = j \chi_\top = j$, nên ta trở về $j$. Bắt đầu với một bao đóng. Theo $(\ast)$, toán tử $\chi_J$ cho lại cùng bao đóng đó. Vậy các ánh xạ giữa hai tập đầu là các song ánh ngược nhau.

*Tập thứ ba.* Các vật con $J$ của $\Omega$ và các ánh xạ $j \colon \Omega \to \Omega$ tương ứng với nhau qua $J \mapsto \chi_J$, với nghịch đảo $j \mapsto j^{-1}(\top)$. Cố định $J$ và $j = \chi_J$. Khi đó $p \in J$ có nghĩa là $j p = \top_T$. Ta chỉ ra rằng $j$ là một toán tử khi và chỉ khi $J$ thỏa mãn (D1), (D2) và (D3).

Cho $j$ là một toán tử. (D1): $j \top_T = j \top \, !_T = \top_T$. (D2): $j \circ \wedge(p, q) = \wedge(j p, j q)$, và $\wedge(a, b) = \top_T$ đúng khi và chỉ khi $a = \top_T$ và $b = \top_T$, vì $\wedge$ phân loại vật con $(\top, \top) \colon 1 \rightarrowtail \Omega \times \Omega$. (D3): $j (j p) = j p$, nên $j p \in J$ cho $p \in J$.

Ngược lại, cho $J$ thỏa mãn (D1), (D2) và (D3). Lấy $T = 1$ trong (D1), ta được $j \top = \top$. Với quy tắc thứ ba, cho $g = (p, q) \colon T \to \Omega \times \Omega$. Khi đó $j \circ \wedge \circ g = \top_T$ có nghĩa là $\wedge(p, q) \in J$, và $\wedge \circ (j \times j) \circ g = \top_T$ có nghĩa là $j p = \top_T$ và $j q = \top_T$. Theo (D2), hai điều kiện này đúng với cùng các $g$, nên hai ánh xạ bằng nhau. Với quy tắc thứ hai, cho $p \colon T \to \Omega$. Nếu $j j p = \top_T$, thì $p \in J$ theo (D3), nên $j p = \top_T$. Nếu $j p = \top_T$, thì $j j p = j \top_T = \top_T$ theo (D1). Vậy $j j = j$.
:::

Chứng minh cho ta nhiều hơn. Mỗi toán tử là đơn điệu, $j p \le j q$ khi $p \le q$, vì bao đóng của nó đơn điệu. Mỗi toán tử có $p \le j p$, vì $A \le \overline{A}$. Ta cũng cần các bao đóng trong một vật con. Cho $B$ là một vật con của $X$ và $A \le B$. Bao đóng của $A$ trong $B$ là $B \wedge \overline{A}$, trong đó $\overline{A}$ là bao đóng trong $X$, theo tính ổn định dọc theo đơn cấu $B \rightarrowtail X$. Vậy nếu $A$ trù mật trong $B$ và $B$ trù mật trong $X$, thì $B \le \overline{A}$ và $X = \overline{B} \le \overline{\overline{A}} = \overline{A}$, và $A$ trù mật trong $X$. Nếu $A$ đóng trong $B$ và $B$ đóng trong $X$, thì $\overline{A} \le \overline{B} = B$, nên $\overline{A} = B \wedge \overline{A} = A$, và $A$ đóng trong $X$.

## Các ví dụ

Mỗi ví dụ dưới đây là một bao đóng trên các đại số Heyting $\operatorname{Sub}(X)$ giao hoán với $f^{-1}$. Theo @thm:lawt-closure, nó đến từ đúng một toán tử $j = \chi_J$, với $J = \overline{\{\top\}}$. Theo @prop:etop-internal-heyting, $\chi_J$ là cùng công thức đó áp dụng cho $\chi_\top = 1_\Omega$.

::: example ex:lawt-not-not (Toán tử “không không”)
Cho $\overline{A} = \neg\neg A$ trong $\operatorname{Sub}(X)$. Trong mỗi đại số Heyting $a \le \neg\neg a$, vì $a \wedge \neg a = 0$. Ánh xạ $\neg$ đảo ngược thứ tự, nên $\neg\neg\neg a \le \neg a$, và $\neg a \le \neg\neg(\neg a)$; do đó $\neg\neg\neg a = \neg a$ và $\neg\neg\neg\neg a = \neg\neg a$. Với các giao, $\neg\neg(a \wedge b) \le \neg\neg a \wedge \neg\neg b$ theo tính đơn điệu. Với bất đẳng thức còn lại, cho $c = \neg(a \wedge b)$:

1. $a \wedge b \wedge c = 0$, nên $b \wedge c \le \neg a$;
2. vậy $\neg\neg a \wedge b \wedge c \le \neg\neg a \wedge \neg a = 0$, và $\neg\neg a \wedge c \le \neg b$;
3. vậy $\neg\neg a \wedge \neg\neg b \wedge c \le \neg b \wedge \neg\neg b = 0$;
4. vậy $\neg\neg a \wedge \neg\neg b \le \neg c = \neg\neg(a \wedge b)$.

Ánh xạ $f^{-1}$ bảo toàn $\Rightarrow$ và $0$, nên nó bảo toàn $\neg$, theo @prop:etop-internal-heyting. Vậy $\neg\neg$ là một toán tử bao đóng phổ dụng, và toán tử của nó là $j = \neg\neg \colon \Omega \to \Omega$, trong đó $\neg = {\Rightarrow} \circ (1_\Omega, \bot \, !_\Omega)$. Một vật con $A$ là trù mật đối với nó khi $\neg A = 0$.
:::

::: example ex:lawt-u-or (Các toán tử “u hoặc” và “u kéo theo”)
Cho $u$ là một vật con của $1$, và với mỗi $X$ cho $u_X = X \times u$, vật con $!_X^{-1}(u)$ của $X$. Khi đó $f^{-1}(u_X) = u_Y$ với mỗi $f \colon Y \to X$. Cho $\overline{A} = u_X \vee A$. Khi đó $A \le \overline{A}$ và $\overline{\overline{A}} = \overline{A}$. Một đại số Heyting có tính phân phối (@def:pshf-heyting-algebra), nên $u_X \vee (A \wedge B) = (u_X \vee A) \wedge (u_X \vee B)$. Ánh xạ $f^{-1}$ bảo toàn $\vee$. Vậy $A \mapsto u_X \vee A$ là một toán tử bao đóng phổ dụng. Toán tử của nó là $p \mapsto \vee(\chi_u \, !, p)$, mà ta viết là $u \vee {-}$. Một vật con $A$ là trù mật đối với nó khi $u_X \vee A = X$.

Tương tự, $A \mapsto (u_X \Rightarrow A)$ cho toán tử $u \Rightarrow {-}$. @exr:lawt-implies yêu cầu bạn kiểm tra ba quy tắc của nó. Một vật con $A$ là trù mật đối với nó khi $u_X \le A$.
:::

Với $u = 1$ ta được $1 \vee {-} = \top \, !_\Omega$ và $1 \Rightarrow {-} = 1_\Omega$. Với $u = 0$ ta được $0 \vee {-} = 1_\Omega$ và $0 \Rightarrow {-} = \top \, !_\Omega$. Trong một topos Boole, $\neg\neg = 1_\Omega$ (@thm:etop-boolean-forms), nên ở đó “không không” không cho gì mới.

::: check chk:lawt-operators
Chỉ ra rằng một vật con của $X$ vừa trù mật vừa đóng thì chính là $X$. Sau đó lấy $\neg\neg$ trên các bó trên $\mathbb{R}$, nơi các vật con của $1$ là các tập mở của $\mathbb{R}$ (@ex:shfs-closed-spaces). Tập $U = (0, 1) \setminus \{\tfrac12\}$ có trù mật trong $(0, 1)$ không? Tập $U$ có đóng trong $1$ không?
:::
