---
title: Lời giải
source: content/F2-logic/11-incompleteness/solutions.md
source_hash: "03406a9d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inc-numbering
1. Xâu $\neg \neg \bot$ cho $\langle 2, 2, 1 \rangle = 2^3 \cdot 3^3 \cdot 5^2$. Xâu $< 0 \, 0$ cho $\langle 16, 12, 12 \rangle = 2^{17} \cdot 3^{13} \cdot 5^{13}$.
2. Không: $7$ chia hết số đó còn $5$ thì không. Có: $2 \cdot 3 \cdot 5 = \langle 0, 0, 0 \rangle$.
3. Chương trình kiểm tra còn phải trả lời “không” khi một giả thiết mở không thuộc $T$. Một chương trình liệt kê $T$ in ra mỗi tiên đề sau một thời gian hữu hạn, nhưng nó không bao giờ nói rằng một câu không phải là tiên đề, nên chương trình kiểm tra có thể phải chờ mãi mãi.
:::

::: answer chk:inc-beta
1. Các môđun là $3, 5, 7, 9$, và các số dư của $100$ là $1, 0, 2, 1$.
2. Chứng minh chỉ ra rằng một ước nguyên tố chung $p$ của $m_i$ và $m_j$ chia hết $j - i$, nên $p \leq k$, và nó cần $p$ chia hết $d = s!$. Điều này đúng khi $k \leq s$. Khi $s < k$, một số nguyên tố nằm giữa $s$ và $k$ có thể chia hết hai môđun.
3. Công thức là $\exists c \, \exists d \; \bigl( B(c, d, 0, \bar{1}) \wedge \forall i < x \; \exists w < S(c) \; ( B(c, d, i, w) \wedge B(c, d, S(i), w \cdot S(i)) ) \wedge B(c, d, x, y) \bigr)$.
:::

::: answer chk:inc-representable
1. Theo phần 1 của @prop:pa-numerals, $\mathsf{Q} \vdash \bar{n} \cdot \bar{n} = \overline{n^2}$. Với các quy tắc cho đẳng thức, $\mathsf{Q} \vdash \bar{n} \cdot \bar{n} = y \leftrightarrow y = \overline{n^2}$, và ${\forall}\mathrm{I}$ cho bao đóng phổ dụng theo $y$.
2. $\mathrm{num}(2) = \langle 13, 13, 12 \rangle = 2^{14} \cdot 3^{14} \cdot 5^{13}$. Xâu $\neg = v_0 \, 0$ cho $m = \langle 2, 9, 17, 12 \rangle = 2^3 \cdot 3^{10} \cdot 5^{18} \cdot 7^{13}$. Số $\mathrm{diag}(m)$ là số của câu $\neg (\bar{m} = 0)$, câu chứa số hạng số của chính $m$ này.
3. Nói chung là không. Sự biểu diễn còn đòi hỏi $\mathsf{Q} \vdash \neg \varphi(\bar{n})$ với mỗi $n \notin R$, và việc $\neg \varphi(\bar{n})$ đúng trong $\mathfrak{N}$ không cho một chứng minh trong $\mathsf{Q}$.
:::

::: answer chk:inc-diagonal
1. Điểm bất động $\sigma$ có $\mathsf{Q} \vdash \sigma \leftrightarrow \overline{\ulcorner \sigma \urcorner} = \overline{\ulcorner \sigma \urcorner}$, nên nó nói rằng số của nó bằng chính nó. $\mathsf{Q}$ chứng minh được nó, và nó đúng trong $\mathfrak{N}$.
2. Ở chiều ngược lại, nó đặt số hạng số $\overline{\ulcorner \sigma \urcorner}$ vào chỗ $y$ trong $\mathrm{Diag}(\bar{m}, y) \wedge \psi(y)$.
3. Ở bước “$\mathrm{Diag}(\bar{m}, y)$, nên $y = \overline{\ulcorner \sigma \urcorner}$”, bước này nằm bên trong $\mathsf{Q}$ và do đó phải đúng trong mỗi mô hình của $\mathsf{Q}$. Nếu $\mathrm{Diag}$ chỉ định nghĩa đồ thị trong $\mathfrak{N}$, lập luận sẽ cho $\mathfrak{N} \models \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ chứ không cho một phép suy dẫn từ $\mathsf{Q}$.
:::

::: answer chk:inc-tarski
1. Ở bước đi từ $\mathsf{Q} \vdash \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner})$ tới việc mệnh đề tương đương này đúng trong $\mathfrak{N}$, theo tính đúng đắn.
2. Các câu bị chặn đúng tạo thành một tập con thực sự của $\mathrm{Tr}$. Định lý nói rằng toàn bộ tập $\mathrm{Tr}$ không định nghĩa được, còn một tập con của nó thì có thể định nghĩa được.
3. Không. Tập các số Gödel của các câu là quyết định được, nên có một công thức $\mathrm{Sent}(y)$ định nghĩa nó. Nếu $\theta(y)$ định nghĩa $X$, thì $\mathrm{Sent}(y) \wedge \neg \theta(y)$ sẽ định nghĩa $\mathrm{Tr}$.
:::

::: answer chk:inc-statements
1. Mỗi tiên đề của $\mathsf{PA}$ đúng trong $\mathfrak{N}$, nên $\mathsf{PA}$ là $\omega$-phi mâu thuẫn, và phần 2 áp dụng được.
2. $T$ đúng trong $\mathfrak{N}$, vì $G_{\mathsf{Q}}$ đúng theo phần 1 cho $\mathsf{Q}$. Vậy $T$ là $\omega$-phi mâu thuẫn, và nó không quyết định được câu riêng $G_T$ của nó, câu được dựng từ $\mathrm{Prf}_T$ và khác $G_{\mathsf{Q}}$.
3. Một lý thuyết mâu thuẫn chứng minh $\bot$, và từ $\bot$ mọi câu đều suy ra được theo ${\bot}\mathrm{E}$. Giả thiết $T$ phi mâu thuẫn loại trừ trường hợp này trong cả hai định lý.
:::

::: answer chk:inc-road
1. Ngôn ngữ của nó không có phép nhân, nên nó không chứa $\mathsf{Q}$.
2. $\mathfrak{M} \models \neg G_{\mathsf{PA}}$, nên $\mathfrak{M} \models \mathrm{Prov}_{\mathsf{PA}}(\overline{\ulcorner G_{\mathsf{PA}} \urcorner})$, và có một $c$ như vậy. Theo phần 1 của @thm:inc-first, $\mathsf{PA} \nvdash G_{\mathsf{PA}}$, nên $\mathsf{Q} \vdash \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{n}, \overline{\ulcorner G_{\mathsf{PA}} \urcorner})$ với mỗi $n$. Các câu này đúng trong $\mathfrak{M}$, nên $c \neq \bar{n}^{\mathfrak{M}}$ với mỗi $n$.
3. Chứng minh của @cor:inc-church bắt đầu từ một chương trình quyết định $T \vdash \sigma$, và nó biểu diễn trực tiếp tập các định lý. Chứng minh của @thm:inc-first cần công thức $\mathrm{Prf}_T$, công thức biểu diễn các phép suy dẫn từ $T$, và chương trình kiểm tra phép suy dẫn cần một tập tiên đề quyết định được.
:::

## Bài tập

::: solution exr:inc-code
1. $\forall v_0 = v_0 \, v_0$ cho $\langle 7, 17, 9, 17, 17 \rangle = 2^8 \cdot 3^{18} \cdot 5^{10} \cdot 7^{18} \cdot 11^{18}$. $< 0 \, S \, 0$ cho $\langle 16, 12, 13, 12 \rangle = 2^{17} \cdot 3^{13} \cdot 5^{14} \cdot 7^{13}$. $(\bot \to \bot)$ cho $\langle 10, 1, 5, 1, 11 \rangle = 2^{11} \cdot 3^2 \cdot 5^6 \cdot 7^2 \cdot 11^{12}$.
2. Các số mũ cho $\langle 2, 9, 12, 12 \rangle$, xâu $\neg = 0 \, 0$, tức là $\neg (0 = 0)$.
:::

::: solution exr:inc-decode
1. $72 = \langle 2, 1 \rangle$, công thức $\neg \bot$.
2. $100$ không phải là một mã: $5$ chia hết nó còn $3$ thì không.
3. $108 = \langle 1, 2 \rangle$ là xâu $\bot \neg$, không phải một công thức.
4. $6 = \langle 0, 0 \rangle$ là một mã, nhưng không ký hiệu nào có số $0$, nên nó không phải là số của một xâu.
5. Số này là $\langle 9, 17, 12 \rangle$, xâu $= v_0 \, 0$, tức là công thức $x = 0$.
:::

::: solution exr:inc-beta-values
1. Các môđun là $4, 7, 10, 13$, và các số dư của $1000$ là $0, 6, 0, 12$.
2. $763\,101 = 7 \cdot 109\,014 + 3 = 13 \cdot 58\,700 + 1 = 19 \cdot 40\,163 + 4 = 25 \cdot 30\,524 + 1 = 31 \cdot 24\,616 + 5$.
3. Với $d = 0$, mỗi môđun bằng $1$, và mỗi số dư theo môđun $1$ đều bằng $0$.
:::

::: solution exr:inc-injective
1. Cả hai mã đều là $2^1 = 2^1 \cdot 3^0$.
2. Nếu mỗi phần tử ít nhất bằng $1$, thì mỗi số $p_1, \dots, p_k$ chia hết mã, nên $k$ là chỉ số của số nguyên tố lớn nhất chia hết mã, và các phần tử là các số mũ. Mỗi số của ký hiệu đều ít nhất bằng $1$.
3. Nếu phần tử cuối khác $0$, thì $p_k$ chia hết mã và là số nguyên tố lớn nhất chia hết mã. Vậy $k$ được xác định, và các phần tử là các số mũ. Phần tử cuối của mã một phép suy dẫn là số của một công thức hoặc của một tiền đề, nên nó ít nhất bằng $2$. Bằng quy nạp trên cây, các mã vẫn xác định các phép suy dẫn.
:::

::: solution exr:inc-find-beta
1. $s = 2$, $d = 2! = 2$, và các môđun là $3, 5, 7$. Bước $i = 0$: $t = 2$, nên $c = 2$ và $M = 3$. Bước $i = 1$: $2 + 3t \equiv 0 \pmod 5$ cho $t = 1$, nên $c = 5$ và $M = 15$. Bước $i = 2$: $5 + 15 t \equiv 1 \pmod 7$, và $15 \equiv 1$, nên $t = 3$, $c = 50$ và $M = 105$.
2. Đúng. Theo định lý phần dư Trung Hoa, các số có ba số dư này tạo thành một lớp theo môđun $105$, và $50$ là số nhỏ nhất trong chúng.
:::

::: solution exr:inc-double
1. Theo phần 1 của @prop:pa-numerals, $\mathsf{Q} \vdash \bar{n} + \bar{n} = \overline{2n}$. Với các quy tắc cho đẳng thức, $\mathsf{Q} \vdash y = \bar{n} + \bar{n} \leftrightarrow y = \overline{2n}$ với một biến $y$, và ${\forall}\mathrm{I}$ cho khẳng định.
2. Đây là phần 4 của @prop:pa-numerals.
3. Dùng một dãy $a_0, \dots, a_{x + 1}$ với $a_i = F_i$:
$$ \begin{aligned} \exists c \, \exists d \; \Bigl( &B(c, d, 0, 0) \wedge B(c, d, \bar{1}, \bar{1}) \\ &\wedge \forall i < x \; \exists u < S(c) \; \exists w < S(c) \; \bigl( B(c, d, i, u) \wedge B(c, d, S(i), w) \wedge B(c, d, S(S(i)), u + w) \bigr) \\ &\wedge B(c, d, x, y) \Bigr) . \end{aligned} $$
:::

::: solution exr:inc-formula-codes
1. Chạy @alg:inc-decode. Bước 1 dùng phần 2 của @prop:inc-coding-injective để kiểm tra xem số đó có phải là một mã không. Mỗi bước đều dừng, nên thuật toán quyết định được.
2. Giải mã số đó, rồi tính các biến tự do của công thức bằng đệ quy theo cách dựng nó, và trả lời có nếu không có biến tự do nào.
3. Tính một lần tám số Gödel của các tiên đề, rồi so sánh. Theo phần 3 của @prop:inc-coding-injective, một số là số của một tiên đề khi và chỉ khi nó là một trong tám số đó.
:::

::: solution exr:inc-con-pa
1. Nếu $T \vdash \bot$, thì $\mathsf{PA} \vdash \neg \neg \mathrm{Con}_{\mathsf{PA}}$ theo ${\neg}\mathrm{I}$, và do đó $\mathsf{PA} \vdash \mathrm{Con}_{\mathsf{PA}}$. Điều này mâu thuẫn với @thm:inc-second, vì $\mathsf{PA}$ phi mâu thuẫn.
2. Đặt $\varphi(x) = \mathrm{Prf}_{\mathsf{PA}}(x, \bar{4})$. Vì $\neg \mathrm{Con}_{\mathsf{PA}}$ là $\neg \neg \exists x \, \varphi(x)$, ta có $T \vdash \exists x \, \varphi(x)$. Không $n$ nào mã hóa một phép suy dẫn của $\bot$ từ $\mathsf{PA}$, nên $\mathsf{Q} \vdash \neg \varphi(\bar{n})$ với mỗi $n$.
3. Không: $\mathsf{PA}$ phi mâu thuẫn, nên $\neg \mathrm{Con}_{\mathsf{PA}}$ sai trong $\mathfrak{N}$. Vậy $T$ phi mâu thuẫn, chứa $\mathsf{Q}$, có tập tiên đề quyết định được, và không $\omega$-phi mâu thuẫn. Phi mâu thuẫn không kéo theo $\omega$-phi mâu thuẫn, và phần 2 của @thm:inc-first không áp dụng được cho $T$.
:::

::: solution exr:inc-compute
1. Xâu chính thức là $\forall v_0 \, \neg = S v_0 \, 0$, với số $\langle 7, 17, 2, 9, 13, 17, 12 \rangle = 2^8 \cdot 3^{18} \cdot 5^3 \cdot 7^{10} \cdot 11^{14} \cdot 13^{18} \cdot 17^{13}$. Nó có $73$ chữ số và bắt đầu bằng $148\,124\,492\,391$. Giải mã trả lại tiên đề.
2. $\mathrm{num}(0) = 2^{13} = 8192$ và $\mathrm{num}(1) = 2^{14} \cdot 3^{13}$. Số chữ số với $n = 0, \dots, 5$ là $4, 11, 20, 32, 47, 62$.
3. Thuật toán trả về $d = 120$ và $c = 1\,041\,664\,367\,186$. Cả hai cặp đều mã hóa dãy. Chứng minh lấy $d = s!$, lớn hơn nhiều so với mức cần ở đây.
:::

::: solution exr:inc-beta-lcm
1. Cho $d$ là bội chung nhỏ nhất của $1, \dots, s$. Nếu một số nguyên tố $p$ chia hết $m_i$ và $m_j$ với $i < j$, thì $p$ chia hết $j - i$ như trước, nên $p \leq s$ và $p$ chia hết $d$. Khi đó $p$ chia hết $m_i - (i + 1) d = 1$, điều này sai. Ngoài ra $a_i \leq s \leq d < m_i$. Phần còn lại của chứng minh không đổi.
2. Các môđun là $4, 7, 10, 13$. Phần tử $\beta(c, 3, 0) = 1$ cần $c$ lẻ, còn $\beta(c, 3, 2) = 0$ cần $10$ chia hết $c$. Không $c$ nào có cả hai tính chất.
:::

::: solution exr:inc-diagonal-parameters
Đổi tên các biến để $x$ và $y$ khác $z_1, \dots, z_j$ và $x$ không xuất hiện trong $\psi$. Với số $m$ của một công thức có các biến tự do nằm trong số $x, z_1, \dots, z_j$, đặt $\mathrm{diag}(m)$ là số của công thức có $\bar{m}$ thay vào chỗ các lần xuất hiện tự do của $x$, và đặt $\mathrm{diag}(m) = 0$ trong các trường hợp khác. Có một chương trình tính hàm này, nên có một công thức $\mathrm{Diag}$ biểu diễn nó. Đặt $\chi_0(x, z_1, \dots, z_j) = \exists y \, (\mathrm{Diag}(x, y) \wedge \psi(y, z_1, \dots, z_j))$, $m = \ulcorner \chi_0 \urcorner$ và $\chi = \chi_0(\bar{m}, z_1, \dots, z_j)$. Khi đó $\mathrm{diag}(m) = \ulcorner \chi \urcorner$ và $\mathsf{Q} \vdash \forall y \, (\mathrm{Diag}(\bar{m}, y) \leftrightarrow y = \overline{\ulcorner \chi \urcorner})$. Hai phép suy dẫn trong chứng minh của @thm:inc-diagonal vẫn đi qua được với $z_1, \dots, z_j$ là các biến tự do, vì không quy tắc nào trong đó buộc các biến này.
:::

::: solution exr:inc-tarski-models
1. Cho $\lambda$ là một điểm bất động của $\neg \mathrm{True}(y)$. Vì $\mathfrak{M} \models \mathsf{Q}$, tính đúng đắn cho $\mathfrak{M} \models \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner})$. Cùng với tính chất của $\mathrm{True}$, $\mathfrak{M} \models \lambda$ khi và chỉ khi $\mathfrak{M} \not\models \lambda$.
2. Một công thức như vậy sẽ có tính chất của phần 1 trong $\mathfrak{N}$, một mô hình của $\mathsf{Q}$.
:::

::: solution exr:inc-th-not-listable
1. Giả sử có một chương trình liệt kê $\operatorname{Th}(\mathfrak{N})$. Với một số $n$, giải mã nó. Nếu nó không phải là một câu, trả lời không. Nếu nó là một câu $\sigma$, chạy danh sách cho tới khi $\sigma$ hoặc $\neg \sigma$ xuất hiện, điều này chắc chắn xảy ra vì một trong hai câu là đúng, và trả lời có nếu $\sigma$ xuất hiện. Cách này quyết định được $\mathrm{Tr}$. Theo phần 2 của @prop:inc-representability, có một công thức $\theta$ biểu diễn $\mathrm{Tr}$ trong $\mathsf{Q}$, và vì $\mathfrak{N} \models \mathsf{Q}$, $\theta$ định nghĩa $\mathrm{Tr}$ trong $\mathfrak{N}$. Điều này mâu thuẫn với @thm:inc-tarski.
2. Duyệt mọi cặp $(n, k)$ theo một thứ tự cố định. Với mỗi cặp, giải mã $n$ và kiểm tra xem nó có phải là một câu $\exists x \, \varphi(x)$ với $\varphi$ bị chặn không. Nếu phải, quyết định $\mathfrak{N} \models \varphi(\bar{k})$ bằng @alg:pa-delta-zero, và in ra $n$ khi câu trả lời là có. Một câu $\Sigma_1$ đúng có một phần tử chứng $k$, nên số của nó được in ra, và không số nào khác được in ra.
:::

::: solution exr:inc-rosser
1. Khẳng định thứ nhất, quy nạp theo $n$. Cho $v + z = 0$. Nếu $z \neq 0$, thì $z = S(w)$ theo Q3, và $v + S(w) = S(v + w) \neq 0$ theo Q5 và Q1, mâu thuẫn. Với $n + 1$, cho $v + z = S(\bar{n})$. Nếu $z \neq 0$, thì $z = S(w)$, $S(v + w) = S(\bar{n})$, và $v + w = \bar{n}$ theo Q2. Theo khẳng định cho $n$, $w$ là một trong các $\bar{0}, \dots, \bar{n}$, nên $z$ là một trong các $\bar{1}, \dots, \overline{n + 1}$. Khẳng định thứ hai: với $n = 0$, $x + 0 = x$ theo Q4, nên $\bar{0} \leq x$. Với $n + 1$, nếu $x \neq 0$, thì $x = S(y)$. Theo khẳng định cho $n$, $y$ là một trong các $\bar{0}, \dots, \bar{n}$, hoặc $v + \bar{n} = y$ với một $v$ nào đó, và khi đó $x = S(v + \bar{n}) = v + S(\bar{n})$ theo Q5.
2. Vì $\mathrm{Neg}$ biểu diễn phép phủ định, $\mathsf{Q} \vdash R_T \leftrightarrow \forall x \, (\mathrm{Prf}_T(x, \overline{\ulcorner R_T \urcorner}) \to \exists z \, (z \leq x \wedge \mathrm{Prf}_T(z, \overline{\ulcorner \neg R_T \urcorner})))$. Giả sử $T \vdash R_T$ với một phép suy dẫn có mã $n$. Vì $T$ phi mâu thuẫn, $T \nvdash \neg R_T$, nên $\mathsf{Q} \vdash \neg \mathrm{Prf}_T(\bar{k}, \overline{\ulcorner \neg R_T \urcorner})$ với mỗi $k$. Đặt $x = \bar{n}$: một phần tử chứng $z \leq \bar{n}$ là một trong các $\bar{0}, \dots, \bar{n}$ theo phần 1, và mỗi trường hợp đều bị bác bỏ. Vậy $T \vdash \neg R_T$, và $T$ mâu thuẫn. Giả sử $T \vdash \neg R_T$ với một phép suy dẫn có mã $n$. Khi đó $T \nvdash R_T$, nên $\mathsf{Q}$ bác bỏ $\mathrm{Prf}_T(\bar{k}, \overline{\ulcorner R_T \urcorner})$ với mỗi $k$, và $\mathsf{Q} \vdash \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \neg R_T \urcorner})$. Lấy $x$ với $\mathrm{Prf}_T(x, \overline{\ulcorner R_T \urcorner})$. Theo phần 1, $x$ là một trong các $\bar{0}, \dots, \bar{n}$, trường hợp bị bác bỏ, hoặc $\bar{n} \leq x$, và khi đó $z = \bar{n}$ là một phần tử chứng. Vậy $\mathsf{Q} \vdash R_T$, và $T$ mâu thuẫn.
:::

::: solution exr:inc-godel-paper
Bài báo làm việc trong một hệ kiểu dựng trên các số tự nhiên, không phải trong $\mathcal{L}_A$. Nó gán cho các ký hiệu cơ bản các số lẻ từ $1$ đến $13$, và cho các biến các lũy thừa của các số nguyên tố lớn hơn $13$. Một dãy $n_1, \dots, n_k$ nhận số $2^{n_1} \cdot 3^{n_2} \cdots p_k^{n_k}$, với số mũ $n_i$: mỗi ký hiệu có số ít nhất bằng $1$, nên không mất thông tin gì. Một chứng minh là một dãy công thức, được mã hóa thành một dãy các mã. Sau đó một chuỗi định nghĩa, mỗi định nghĩa dựng từ các định nghĩa trước bằng đệ quy và lượng từ bị chặn, đi tới tính chia hết, số nguyên tố và các phép toán trên dãy. Chuỗi này tiếp tục với biến, công thức, phép thế, tiên đề, hệ quả trực tiếp và quan hệ “$x$ là một chứng minh của $y$”. Định nghĩa cuối cùng, “$y$ chứng minh được”, thêm một lượng từ không bị chặn theo $x$.
:::

::: solution exr:inc-smith
D1 là mục thứ nhất của @sec:inc-statements. Nó chỉ dùng việc $\mathrm{Prf}_T$ biểu diễn các phép suy dẫn từ $T$ trong $\mathsf{Q}$, nên nó đúng với mỗi $T$ chứa $\mathsf{Q}$. D3 là D1 được thực hiện bên trong $T$: nó đòi $T$ chứng minh rằng mỗi câu $\Sigma_1$ đúng đều chứng minh được. Chứng minh của sự kiện này là một phép quy nạp theo cách dựng công thức, và bên trong $T$ nó trở thành một lần dùng lược đồ quy nạp. $\mathsf{Q}$ không có tiên đề quy nạp nào, và đó là lý do @prop:inc-derivability-conditions đòi $T$ chứa $\mathsf{PA}$.
:::
