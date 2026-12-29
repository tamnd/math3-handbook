---
title: "Dàn đại số"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/07-ltc-algebraic.md
source_hash: "d4826f3a"
translator: agent
reviewed_by: ""
---

Các dàn trong @sec:ltc-closure-operators đều đầy đủ, nhưng chúng không giống nhau hoàn toàn. Lấy một họ các nhóm con $H_i$ của một nhóm $G$. Một phần tử của hội $\bigvee H_i$ là tích của hữu hạn phần tử thuộc các $H_i$. Vậy nó nằm trong hội của hữu hạn nhóm con trong số đó. Các tập đóng của đường thẳng thực không có tính chất này. Điểm $0$ nằm trong bao đóng của $(0, 1)$, nhưng nó không nằm trong bao đóng của bất kỳ tập con hữu hạn nào của $(0, 1)$. Mục này biến sự khác nhau đó thành một tính chất của dàn.

## Phần tử compact

::: definition def:ltc-compact (Phần tử compact, dàn đại số) {lean="none: Mathlib has IsCompactElement and IsCompactlyGenerated at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $L$ là một dàn đầy đủ. Một phần tử $k \in L$ là một **phần tử compact** khi với mỗi $S \subseteq L$ mà $k \le \bigvee S$ thì có một tập hữu hạn $T \subseteq S$ với $k \le \bigvee T$. Ta viết $K(L)$ cho tập các phần tử compact của $L$. Dàn $L$ là một **dàn đại số** khi mỗi phần tử của $L$ là hội của một tập các phần tử compact.
:::

Mathlib phát biểu tính compact bằng các tập có hướng thay cho các tập con hữu hạn, và nó chứng minh hai dạng là tương đương trong bổ đề `isCompactElement_iff_exists_le_sSup_of_le_sSup`.

Một số sự kiện suy ra ngay từ định nghĩa.

1. Phần tử nhỏ nhất $0$ là compact: lấy $T = \varnothing$, vì $0 \le \bigvee \varnothing$.
2. Nếu $k_1$ và $k_2$ là compact thì $k_1 \vee k_2$ là compact. Nếu $k_1 \vee k_2 \le \bigvee S$, lấy các tập hữu hạn $T_1, T_2 \subseteq S$ với $k_1 \le \bigvee T_1$ và $k_2 \le \bigvee T_2$. Khi đó $k_1 \vee k_2 \le \bigvee (T_1 \cup T_2)$.
3. Trong một dàn hữu hạn, mỗi tập con $S$ là hữu hạn, nên mỗi phần tử là compact, và mỗi dàn hữu hạn là dàn đại số.

Trong một dàn đại số, mỗi phần tử $a$ là hội của tập $K(L) \cap \mathord{\downarrow} a$ gồm các phần tử compact nằm dưới nó. Nếu $a = \bigvee A$ với $A \subseteq K(L)$ thì $A \subseteq K(L) \cap \mathord{\downarrow} a$, nên $a \le \bigvee (K(L) \cap \mathord{\downarrow} a) \le a$.

::: example ex:ltc-compact-examples (Phần tử compact trong hai dàn)
1. *Tập lũy thừa.* Trong $\mathcal{P}(X)$, các phần tử compact là các tập con hữu hạn. Cho $A$ hữu hạn, và cho $A \subseteq \bigcup \mathcal{S}$. Mỗi điểm của $A$ nằm trong một thành viên nào đó của $\mathcal{S}$. Chọn một thành viên cho mỗi điểm; hữu hạn thành viên này phủ $A$. Bây giờ cho $A$ vô hạn. Khi đó $A$ là hợp của các tập con một điểm của nó, và hợp của hữu hạn tập trong số đó là hữu hạn, nên nó không chứa $A$. Mỗi tập là hợp của các tập con hữu hạn của nó, nên $\mathcal{P}(X)$ là dàn đại số.
2. *Đoạn đơn vị.* Trong $[0, 1]$, phần tử compact duy nhất là $0$. Với $0 < a \le 1$, số $a$ là hội của tập $\{a - a/n : n \ge 1\}$, và hội của mỗi phần hữu hạn của tập này nhỏ hơn $a$. Vậy $[0, 1]$ không là dàn đại số. @exr:ltc-unit-interval yêu cầu các chi tiết.
:::

## Toán tử bao đóng đại số

Ví dụ nhóm con trong đoạn mở đầu có một dạng cho toán tử bao đóng.

::: definition def:ltc-algebraic-closure (Toán tử bao đóng đại số) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Một toán tử bao đóng $C$ trên một tập $X$ là một **toán tử bao đóng đại số** khi với mỗi $A \subseteq X$
$$ C(A) = \bigcup \{C(F) : F \subseteq A, \ F \text{ hữu hạn}\} . $$ {#eq:ltc-algebraic}
:::

Bao hàm $\supseteq$ đúng với mỗi toán tử bao đóng, vì $F \subseteq A$ cho $C(F) \subseteq C(A)$. Vậy điều kiện nói rằng mỗi phần tử của $C(A)$ đến từ một phần hữu hạn của $A$.

Toán tử nhóm con $A \mapsto \langle A \rangle$ trên một nhóm $G$ là đại số. Nhóm con $\langle A \rangle$ là tập các tích hữu hạn $a_1^{\pm 1} a_2^{\pm 1} \cdots a_r^{\pm 1}$ với $a_i \in A$, cùng với $e$. Mỗi tích như vậy nằm trong $\langle F \rangle$ với tập hữu hạn $F = \{a_1, \dots, a_r\}$. Toán tử bao đóng của một không gian tôpô nói chung không là đại số. Trong $\mathbb{R}$, bao đóng của $(0, 1)$ chứa $0$, nhưng mỗi tập con hữu hạn $F$ của $(0, 1)$ là đóng, nên $0 \notin \overline{F}$.

::: theorem thm:ltc-algebraic-lattice (Dàn đại số là dàn các tập đóng) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
1. Cho $C$ là một toán tử bao đóng đại số trên một tập $X$. Khi đó dàn $L_C$ các tập đóng của $C$ là dàn đại số, và các phần tử compact của nó chính là các tập $C(F)$ với $F$ hữu hạn, và chỉ những tập đó.
2. Cho $L$ là một dàn đại số, và cho $K = K(L)$. Với $A \subseteq K$, đặt $C(A) = \{k \in K : k \le \bigvee A\}$. Khi đó $C$ là một toán tử bao đóng đại số trên $K$, và ánh xạ $\varphi(a) = K \cap \mathord{\downarrow} a$ là một đẳng cấu từ $L$ lên $L_C$.
:::

Chứng minh có bốn bước.

1. Chứng minh rằng $C(F)$ là compact trong $L_C$ khi $F$ hữu hạn.
2. Chứng minh rằng mỗi tập đóng là hội của các tập như vậy, và mỗi tập đóng compact là một trong các tập đó.
3. Với một dàn đại số $L$, kiểm tra rằng ánh xạ $C$ của phần 2 là một toán tử bao đóng đại số.
4. Chứng minh rằng $\varphi$ và ánh xạ $Z \mapsto \bigvee Z$ là các ánh xạ bảo toàn thứ tự ngược nhau.

::: proof
Trong $L_C$, hội của một họ $\mathcal{S}$ các tập đóng là $C(\bigcup \mathcal{S})$, theo phần 4 của @thm:ltc-closure-correspondence.

*Bước 1.* Cho $F$ hữu hạn, và cho $\mathcal{S}$ là một họ các tập đóng với $C(F) \subseteq C(\bigcup \mathcal{S})$. Mỗi $x \in F$ nằm trong $C(F)$, nên nó nằm trong $C(\bigcup \mathcal{S})$. Theo @eq:ltc-algebraic, có một tập hữu hạn $G_x \subseteq \bigcup \mathcal{S}$ với $x \in C(G_x)$. Tập $G = \bigcup_{x \in F} G_x$ là hữu hạn, và $G \subseteq \bigcup \mathcal{S}$. Mỗi điểm của $G$ nằm trong một thành viên của $\mathcal{S}$, nên có một họ hữu hạn $\mathcal{T} \subseteq \mathcal{S}$ với $G \subseteq \bigcup \mathcal{T}$. Khi đó mỗi $x \in F$ nằm trong $C(G_x) \subseteq C(\bigcup \mathcal{T})$. Vậy $F \subseteq C(\bigcup \mathcal{T})$, và $C(F) \subseteq C(\bigcup \mathcal{T}) = \bigvee \mathcal{T}$. Vậy $C(F)$ là compact.

*Bước 2.* Cho $Z$ là tập đóng, và cho $\mathcal{F}$ là họ các tập $C(F)$ với $F \subseteq Z$ hữu hạn. Mỗi thành viên của $\mathcal{F}$ nằm trong $Z$, nên $\bigvee \mathcal{F} \subseteq Z$. Theo @eq:ltc-algebraic, $Z = C(Z) = \bigcup \mathcal{F} \subseteq \bigvee \mathcal{F}$. Vậy $Z = \bigvee \mathcal{F}$, và cùng với bước 1, điều này chứng minh rằng $L_C$ là dàn đại số.

Bây giờ cho $Z$ là compact. Khi đó $Z \le \bigvee \mathcal{F}$ cho hữu hạn tập $F_1, \dots, F_m \subseteq Z$, tất cả đều hữu hạn, với $Z \subseteq C(C(F_1) \cup \dots \cup C(F_m))$. Đặt $F = F_1 \cup \dots \cup F_m$. Khi đó $C(F_1) \cup \dots \cup C(F_m) \subseteq C(F)$, nên $Z \subseteq C(C(F)) = C(F)$. Ngoài ra $F \subseteq Z$ cho $C(F) \subseteq Z$. Vậy $Z = C(F)$ với $F$ hữu hạn.

*Bước 3.* Cho $L$ là dàn đại số. Với mỗi $A \subseteq K$, mỗi $k \in A$ thỏa mãn $k \le \bigvee A$, nên $A \subseteq C(A)$. Nếu $A \subseteq B$ thì $\bigvee A \le \bigvee B$, nên $C(A) \subseteq C(B)$. Mỗi phần tử của $C(A)$ nằm dưới $\bigvee A$, và $A \subseteq C(A)$. Vậy $\bigvee C(A) = \bigvee A$, và khi đó $C(C(A)) = C(A)$. Vậy $C$ là một toán tử bao đóng. Cho $k \in C(A)$. Khi đó $k \le \bigvee A$, và $k$ là compact. Vậy $k \le \bigvee F$ với một tập hữu hạn $F \subseteq A$ nào đó, tức là $k \in C(F)$. Điều này cho bao hàm $\subseteq$ của @eq:ltc-algebraic, nên $C$ là đại số.

*Bước 4.* Với $a \in L$, tập $\varphi(a)$ có hội là $a$, vì $L$ là dàn đại số. Vậy $C(\varphi(a)) = K \cap \mathord{\downarrow} a = \varphi(a)$, và $\varphi(a)$ là tập đóng. Đặt $\psi(Z) = \bigvee Z$ với mỗi tập đóng $Z$. Khi đó $\psi(\varphi(a)) = a$. Với một tập đóng $Z$, $\varphi(\psi(Z)) = \{k \in K : k \le \bigvee Z\} = C(Z) = Z$. Vậy $\varphi$ là một song ánh từ $L$ lên $L_C$, với ánh xạ ngược $\psi$. Nếu $a \le b$ thì $\varphi(a) \subseteq \varphi(b)$. Nếu $Z \subseteq Z'$ thì $\bigvee Z \le \bigvee Z'$. Vậy $\varphi$ và ánh xạ ngược của nó đều bảo toàn thứ tự, và $\varphi$ là một đẳng cấu dàn theo @prop:ltc-order-iso.
:::

Burris và Sankappanavar trình bày cả hai phần với các chứng minh ngắn [@burrissankappanavar1981, Theorems I.5.5 and I.5.8]. Theo phần 1, dàn $\operatorname{Sub}(G)$ các nhóm con của một nhóm $G$ là dàn đại số.

## Các nhóm con của tập số nguyên

::: example ex:ltc-sub-z (Dàn các nhóm con của tập số nguyên)
Theo @thm:cos-subgroups-of-z, các nhóm con của $\mathbb{Z}$ là các tập $n\mathbb{Z}$ với $n \ge 0$, và các $n$ khác nhau cho các nhóm con khác nhau. Với $m, n \ge 0$ ta có
$$ m\mathbb{Z} \subseteq n\mathbb{Z} \iff n \mid m . $$ {#eq:ltc-divides}
Vậy dàn $\operatorname{Sub}(\mathbb{Z})$ là tập $\{0, 1, 2, \dots\}$ sắp thứ tự theo quan hệ chia hết, rồi lật ngược. Phần tử nhỏ nhất của nó là $0\mathbb{Z} = \{0\}$, và phần tử lớn nhất của nó là $1\mathbb{Z} = \mathbb{Z}$. Hội $m\mathbb{Z} \vee n\mathbb{Z} = m\mathbb{Z} + n\mathbb{Z}$ là $d\mathbb{Z}$ với $d = \gcd(m, n)$, và giao $m\mathbb{Z} \cap n\mathbb{Z}$ là $l\mathbb{Z}$ với $l$ là bội chung nhỏ nhất của $m$ và $n$. Mỗi nhóm con $n\mathbb{Z} = \langle \{n\} \rangle$ được sinh bởi một phần tử, nên mỗi phần tử của $\operatorname{Sub}(\mathbb{Z})$ là compact.

@fig:ltc-compact cho thấy một phần hữu hạn của $\operatorname{Sub}(\mathbb{Z})$ bên cạnh đoạn đơn vị. Trong $\operatorname{Sub}(\mathbb{Z})$, mỗi phần tử là compact. Trong $[0, 1]$, một dãy tăng chỉ đạt tới $1/2$ ở giới hạn, nên $1/2$ không là compact.
:::

::: figure fig:ltc-compact {fig=a14-ltc-compact width=0.8}
Trái: các nhóm con $n\mathbb{Z}$ của $\mathbb{Z}$ với các ước $n$ của $12$, cùng với $\{0\}$ ở dưới chúng, sắp thứ tự theo bao hàm. Tất cả chúng đều là compact. Phải: đoạn đơn vị như một xích, với các điểm $1/2 - 1/(2n)$ tăng tới $1/2$. Không có tập hữu hạn nào gồm các điểm này có hội là $1/2$, nên $1/2$ không là compact.
:::

::: check chk:ltc-algebraic

1. Trong $\mathcal{P}(\mathbb{N})$, tập $\{0, 1, 2\}$ có compact không? Tập các số chẵn có compact không?
2. Trong $\operatorname{Sub}(\mathbb{Z})$, hãy tìm $12\mathbb{Z} \vee 18\mathbb{Z}$ và $12\mathbb{Z} \wedge 18\mathbb{Z}$.
3. Cho $L$ là xích $\{0, 1, 2, \dots\} \cup \{\infty\}$ với thứ tự thông thường. Những phần tử nào của $L$ là compact? $L$ có là dàn đại số không?
:::
