---
title: "Các kiểu của một công thức và hạng của chúng"
source: content/F8-model-theory/12-stability-forking/03-stbl-local-rank.md
source_hash: "6f14b05e"
translator: agent
reviewed_by: ""
---

Một kiểu đầy đủ quyết định mỗi công thức. Trong mục này ta cố định một công thức $\varphi(x, y)$ và xét phần của một kiểu chỉ nói về $\varphi$. Phần này có cách đếm, hạng và định nghĩa của riêng nó. Hóa ra cả ba đều cho cùng một điều kiện: $\varphi$ ổn định.

::: definition def:stbl-phi-type (Các kiểu của một công thức)
Cho $\mathfrak{M} \models T$ và $A \subseteq M$. Một **φ-kiểu** trên $A$ là một tập tối đại $p(x)$ gồm các công thức $\varphi(x, b)$ và $\neg \varphi(x, b)$, với các bộ $b$ trong $A$, sao cho mỗi tập con hữu hạn của $p$ có một nghiệm trong $\mathfrak{M}$. Tập các φ-kiểu trên $A$ là $S_\varphi(A)$.
:::

Theo @prop:mtyp-realize, một φ-kiểu được thực hiện bởi một bộ $a$ nào đó trong một mở rộng sơ cấp. Vậy với mỗi $b$ trong $A$, φ-kiểu ấy chứa đúng một trong hai công thức $\varphi(x, b)$ và $\neg \varphi(x, b)$. Biết $p$ nghĩa là biết tập các bộ $b$ trong $A$ có $\varphi(x, b) \in p$. Mỗi kiểu đầy đủ trên $A$ chứa đúng một φ-kiểu trên $A$, và mỗi φ-kiểu là tập con của một kiểu đầy đủ.

::: example ex:stbl-phi-types (Đếm hai loại φ-kiểu)
Cho $\varphi$ là công thức $x = y$ và cho $A$ là một tập con của một tập vô hạn. Với mỗi $b \in A$, có φ-kiểu chứa $x = b$. Còn một φ-kiểu nữa chứa $x \neq b$ với mọi $b \in A$. Vậy $\lvert S_\varphi(A) \rvert = \lvert A \rvert + 1$.

Cho $\varphi$ là $x < y$ và $A = \mathbb{Q}$. Một φ-kiểu cho biết với mỗi số hữu tỉ $b$ rằng $x < b$ hay không. Vậy nó là một lát cắt của $\mathbb{Q}$, và $\lvert S_\varphi(\mathbb{Q}) \rvert = 2^{\aleph_0}$.
:::

## Hạng của một công thức

Ta viết $\varphi^0$ cho $\varphi$ và $\varphi^1$ cho $\neg \varphi$. Ta dùng các cây trong chứng minh của @lem:morr-type-definable. Cho $\theta(x)$ là một công thức có tham số trong $\mathfrak{M}$, và cho $h \in \mathbb{N}$. Một *φ-cây có chiều cao* $h$ cho $\theta$ gồm các bộ $b_s$ trong $\mathfrak{M}$ ứng với các xâu nhị phân $s$ có độ dài nhỏ hơn $h$, sao cho với mỗi xâu nhị phân $t = t_0 t_1 \cdots t_{h-1}$, công thức
$$ \theta(x) \wedge \bigwedge_{i < h} \varphi^{t_i}(x, b_{t_0 \cdots t_{i-1}}) $$
có một nghiệm trong $\mathfrak{M}$. Vậy mỗi $b_s$ là một câu hỏi. Tại xâu $s$, ta hỏi $\varphi(x, b_s)$ có đúng không, rồi đi tới $s0$ nếu câu trả lời là “có” và tới $s1$ nếu câu trả lời là “không”. Mỗi cách trả lời trong $2^h$ cách phải có thể xảy ra.

Hạng $R_\varphi(\theta)$ là số $h$ lớn nhất sao cho $\theta$ có một φ-cây có chiều cao $h$. Hạng này là $\infty$ nếu với mỗi $h$ đều có một cây như vậy, và là $-\infty$ nếu $\theta$ không có nghiệm. Một cây có chiều cao $h + 1$ cho $\theta$ gồm một bộ $b$ ở gốc và hai cây có chiều cao $h$, một cây cho $\theta \wedge \varphi(x, b)$ và một cây cho $\theta \wedge \neg \varphi(x, b)$. Với một $h$ cố định, điều kiện “$\theta(x, c)$ có một φ-cây có chiều cao $h$” là một công thức bậc nhất theo $c$, vì nó nói về hữu hạn bộ. Vậy $R_\varphi(x = x)$ như nhau trong mọi mô hình của $T$. @fig:stbl-tree cho thấy một cây.

::: figure fig:stbl-tree {fig=f8-stbl-tree width=0.9}
Một φ-cây có chiều cao $3$ cho công thức $x < y$ trong $(\mathbb{Z}, <)$. Bên dưới mỗi câu hỏi, cạnh trái nghĩa là “có” và cạnh phải nghĩa là “không”. Hàng cuối cho thấy một nghiệm ứng với mỗi đường đi. Đường đi được đánh dấu ứng với $x = 6$. Hình vẽ cho thấy một cây. Còn có những cây khác, với những câu hỏi khác.
:::

Cây trong hình tìm một số từ $1$ đến $8$ bằng cách chia đôi. Phương pháp này dùng được cho mỗi bậc thang. Cho $a_1, \dots, a_n$ và $b_1, \dots, b_n$ là một bậc thang độ dài $n = 2^h$. Trước hết hãy hỏi về $b_{n/2 + 1}$. Câu trả lời là “có” với nửa đầu của các $a_i$ và “không” với nửa sau. Tiếp tục như vậy trong mỗi nửa. Vậy một công thức có tính chất thứ tự có hạng $\infty$. Chiều ngược lại là một phần của định lý tiếp theo.

::: example ex:stbl-local-ranks (Các hạng nhỏ)
Cho $\varphi$ là $x = y$ trong một tập vô hạn. Một câu hỏi có thể có cả hai câu trả lời, nên $R_\varphi(x = x) \geq 1$. Sau câu trả lời $x = b$, không còn câu hỏi nào có thể có hai câu trả lời. Vậy hạng là $1$. Cùng lập luận ấy cho ta hạng $1$ đối với một quan hệ tương đương có ít nhất hai lớp: sau $x \mathrel{E} b$, ta đã biết lớp của $x$.

Cho $\varphi$ nói rằng điểm $x$ nằm trên đường thẳng $y$ trong mặt phẳng $K^2$ trên một trường vô hạn $K$. Hỏi về một đường thẳng $b$. Nếu câu trả lời là “có”, hỏi về một đường thẳng cắt $b$ tại một điểm. Nếu câu trả lời là “không”, hỏi về bất kỳ đường thẳng nào khác. Cả bốn đường đi đều có thể xảy ra, nên hạng ít nhất là $2$. Sau hai câu trả lời “có” ứng với hai đường thẳng khác nhau, ta đã biết điểm ấy. Vậy không có cây nào có chiều cao $3$, và hạng là $2$.
:::

## Nhiều kiểu cho ta một thứ tự

Bổ đề tiếp theo là một phát biểu chỉ về các tập hợp. Nó tìm ra một thứ tự trong một họ lớn các tập con.

::: lemma lem:stbl-erdos-makkai (Erdős và Makkai)
Cho $B$ là một tập vô hạn và cho $\mathcal{S}$ là một tập các tập con của $B$ thỏa mãn $\lvert \mathcal{S} \rvert > \lvert B \rvert$. Khi đó có $b_0, b_1, \dots$ trong $B$ và $S_0, S_1, \dots$ trong $\mathcal{S}$ sao cho một trong hai điều sau đúng với mọi $i, j$:

1. ta có $b_i \in S_j$ khi và chỉ khi $j < i$;
2. ta có $b_i \in S_j$ khi và chỉ khi $i < j$.
:::

::: proof
*Một phần nhỏ của* $\mathcal{S}$. Ta nói rằng $S$ *tách* một cặp $(F, G)$ gồm hai tập con hữu hạn rời nhau của $B$ nếu $F \subseteq S$ và $G \cap S = \emptyset$. Với mỗi cặp được một phần tử nào đó của $\mathcal{S}$ tách, chọn một phần tử như vậy. Gọi $\mathcal{S}'$ là tập các phần tử được chọn. Một tập vô hạn $B$ có $\lvert B \rvert$ tập con hữu hạn, nên $\lvert \mathcal{S}' \rvert \leq \lvert B \rvert$. Xét các tập mà ta nhận được từ hữu hạn phần tử của $\mathcal{S}'$ bằng phép hợp, phép giao và phép lấy phần bù, cùng với $\emptyset$ và $B$. Số các tập này vẫn nhiều nhất là $\lvert B \rvert$. Vậy ta có thể cố định một tập $S^* \in \mathcal{S}$ không thuộc số đó.

*Cách xây dựng.* Ta chọn $b'_n \in S^*$, $b''_n \in B \setminus S^*$ và $S_n \in \mathcal{S}'$ với $n = 0, 1, 2, \dots$ sao cho

1. với mỗi $i < n$, tập $S_i$ chứa cả $b'_n$ lẫn $b''_n$, hoặc không chứa phần tử nào trong hai phần tử này;
2. ta có $b'_0, \dots, b'_n \in S_n$ và $b''_0, \dots, b''_n \notin S_n$.

Giả sử đã có $S_0, \dots, S_{n-1}$. Ta gọi hai phần tử của $B$ là tương đương nếu chúng thuộc cùng những tập trong số các tập này. Có hữu hạn lớp, và mỗi lớp là một tổ hợp Boole của $S_0, \dots, S_{n-1}$. Nếu mỗi lớp là tập con của $S^*$ hoặc rời với $S^*$, thì $S^*$ sẽ là một hợp các lớp, trái với cách chọn $S^*$. Vậy có một lớp chứa một phần tử $b'_n \in S^*$ và một phần tử $b''_n \notin S^*$. Đây là điều kiện 1. Bây giờ $S^*$ tách cặp gồm $\{b'_0, \dots, b'_n\}$ và $\{b''_0, \dots, b''_n\}$. Vậy một $S_n \in \mathcal{S}'$ nào đó cũng tách cặp này. Đây là điều kiện 2.

*Một màu.* Tô đỏ $\{i, n\}$ với $i < n$ nếu $b'_n \in S_i$, và tô xanh trong trường hợp còn lại. Theo @thm:cpct-infinite-ramsey, có một tập chỉ số vô hạn mà trên đó mọi cặp có cùng màu. Cả hai điều kiện vẫn đúng nếu ta chỉ giữ lại các chỉ số này và đánh số lại chúng.

Nếu màu ấy là đỏ, thì $b'_n \in S_i$ với mọi $i < n$, và do đó $b''_n \in S_i$ với mọi $i < n$ theo điều kiện 1. Với $i \geq n$, ta có $b''_n \notin S_i$ theo điều kiện 2. Vậy $b''_n \in S_i$ khi và chỉ khi $i < n$, và các $b''_n$ thỏa mãn trường hợp thứ nhất.

Nếu màu ấy là xanh, thì $b'_n \notin S_i$ với mọi $i < n$, và $b'_n \in S_i$ với mọi $i \geq n$. Đặt $b_n = b'_{n+1}$. Khi đó $b_n \in S_i$ khi và chỉ khi $n + 1 \leq i$, tức là khi và chỉ khi $n < i$. Đây là trường hợp thứ hai.
:::

## Năm điều kiện tương đương

::: theorem thm:stbl-equivalents (Các công thức ổn định)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn và cho $\varphi(x, y)$ là một công thức. Các khẳng định sau tương đương.

1. Công thức $\varphi$ ổn định.
2. Ta có $\lvert S_\varphi(A) \rvert \leq \lvert A \rvert$ với mỗi tập con vô hạn $A$ của mỗi mô hình của $T$.
3. Không có mô hình nào của $T$ có một φ-cây vô hạn, tức là các bộ $b_s$ ứng với mọi xâu nhị phân hữu hạn $s$ mà phần của chúng ứng với mỗi chiều cao hữu hạn $h$ là một φ-cây cho $x = x$.
4. Hạng $R_\varphi(x = x)$ hữu hạn.
5. Với mỗi mô hình $\mathfrak{M}$ của $T$, mỗi $A \subseteq M$ và mỗi $p \in S_\varphi(A)$, có một $\mathcal{L}(A)$-công thức $\delta(y)$ sao cho với mọi bộ $b$ trong $A$
$$ \varphi(x, b) \in p \quad \text{khi và chỉ khi} \quad \mathfrak{M} \models \delta(b) . $$
:::

Công thức $\delta$ là một *định nghĩa* của $p$. Ta chứng minh định lý bằng cách đi quanh một vòng tròn. @fig:stbl-circle cho thấy con đường này và nêu tên công cụ cho mỗi bước.

::: figure fig:stbl-circle {fig=f8-stbl-circle width=0.95}
Chứng minh của @thm:stbl-equivalents. Mỗi mũi tên mang tên công cụ của bước tương ứng. Hình vẽ không cho thấy con đường trực tiếp từ tính chất thứ tự tới một cây bằng cách chia đôi.
:::

::: proof {of=thm:stbl-equivalents}
*Từ 1 suy ra 2.* Giả sử $A \subseteq M$ là một tập vô hạn thỏa mãn $\lvert S_\varphi(A) \rvert > \lvert A \rvert$. Gọi $B$ là tập các bộ trong $A$ có cùng độ dài với $y$. Khi đó $\lvert B \rvert = \lvert A \rvert$. Theo @prop:mtyp-realize, một mở rộng sơ cấp $\mathfrak{N}$ nào đó thực hiện mỗi $p \in S_\varphi(A)$ bằng một bộ $e_p$. Các tập $\{b \in B : \mathfrak{N} \models \varphi(e_p, b)\}$ khác nhau với các $p$ khác nhau. Vậy @lem:stbl-erdos-makkai áp dụng được cho chúng. Bổ đề cho ta các $b_i$ trong $B$ và các $e_i$ trong $\mathfrak{N}$ với $i \in \mathbb{N}$. Trong trường hợp thứ nhất, $\varphi(e_j, b_i)$ đúng khi và chỉ khi $j < i$. Đây là một bậc thang vô hạn cho $\varphi$. Trong trường hợp thứ hai, $\varphi(e_j, b_i)$ đúng khi và chỉ khi $i < j$. Đây là một bậc thang vô hạn cho công thức đối $\varphi^*$, với các đối tượng $b_i$ và các tham số $e_j$. Trong cả hai trường hợp, $\varphi$ không ổn định, theo @lem:stbl-staircases và phần 1 của @prop:stbl-boolean.

*Từ 2 suy ra 3.* Giả sử $(b_s)$ là một φ-cây vô hạn trong $\mathfrak{M}$. Cho $A$ là một tập con vô hạn đếm được của $M$ chứa mọi thành phần của các $b_s$. Với một dãy nhị phân vô hạn $f = f_0 f_1 \cdots$, xét tập các công thức $\varphi^{f_i}(x, b_{f_0 \cdots f_{i-1}})$ với $i \in \mathbb{N}$. Mỗi tập con hữu hạn có một nghiệm, nên tập ấy là tập con của một φ-kiểu $p_f$ trên $A$. Nếu $f \neq g$, gọi $i$ là vị trí đầu tiên mà chúng khác nhau. Khi đó $p_f$ và $p_g$ cho hai câu trả lời khác nhau đối với cùng một câu hỏi. Vậy $\lvert S_\varphi(A) \rvert \geq 2^{\aleph_0} > \lvert A \rvert$.

*Từ 3 suy ra 4.* Giả sử $R_\varphi(x = x) = \infty$ và $\mathfrak{M} \models T$. Ta dùng tính compact. Lấy các hằng mới cho các thành phần của những bộ $c_s$, với mọi xâu nhị phân hữu hạn $s$. Cho $\Sigma$ gồm $T$ và, với mỗi xâu $t$ có độ dài hữu hạn $h$, câu
$$ \exists x \bigwedge_{i < h} \varphi^{t_i}(x, c_{t_0 \cdots t_{i-1}}) . $$
Một phần hữu hạn của $\Sigma$ chỉ dùng các xâu $t$ có độ dài nhiều nhất là một $h$ nào đó. Một φ-cây có chiều cao $h$ trong $\mathfrak{M}$ thỏa mãn phần này. Vậy $\Sigma$ có một mô hình, và mô hình này có một φ-cây vô hạn.

*Từ 4 suy ra 5.* Cho $p \in S_\varphi(A)$. Xét các phép hội $\theta$ của hữu hạn công thức của $p$. Công thức $x = x$ là phép hội của không công thức nào. Mỗi $\theta$ có một nghiệm, và $R_\varphi(\theta) \leq R_\varphi(x = x)$ là hữu hạn. Chọn $\theta$ sao cho $h = R_\varphi(\theta)$ nhỏ nhất có thể, và gọi $\delta(y)$ là $\mathcal{L}(A)$-công thức “$\theta(x) \wedge \varphi(x, y)$ có một φ-cây có chiều cao $h$”. Cho $b$ là một bộ trong $A$. Nếu $\varphi(x, b) \in p$, thì $\theta \wedge \varphi(x, b)$ lại là một phép hội của các công thức của $p$. Vậy hạng của nó ít nhất là $h$, và $\delta(b)$ đúng. Nếu $\neg \varphi(x, b) \in p$, thì $\theta \wedge \neg \varphi(x, b)$ có một φ-cây có chiều cao $h$ vì cùng lý do. Nếu $\delta(b)$ đúng, thì hai cây ở dưới gốc $b$ sẽ cho ta một cây có chiều cao $h + 1$ cho $\theta$. Điều này vô lý, nên $\delta(b)$ sai.

*Từ 5 suy ra 1.* Giả sử $\varphi$ có tính chất thứ tự. Theo @lem:stbl-staircases, có một mô hình $\mathfrak{M}$ và một dãy không phân biệt được gồm các bộ $a_q b_q$ với $q \in \mathbb{Q}$, sao cho $\varphi(a_q, b_r)$ đúng khi và chỉ khi $q < r$. Gọi $A$ là tập các thành phần của mọi $b_q$. Ta lấy φ-kiểu của lát cắt tại $\sqrt{2}$. Trong tập
$$ \{\varphi(x, b_r) : r > \sqrt{2}\} \cup \{\neg \varphi(x, b_r) : r < \sqrt{2}\} $$
mỗi phần hữu hạn đều có nghiệm: với hữu hạn số $r$, lấy $a_q$ với một số hữu tỉ $q$ nhỏ hơn các số $r$ ở trên $\sqrt{2}$ và lớn hơn các số $r$ ở dưới $\sqrt{2}$ trong đó. Vậy tập ấy là tập con của một $p \in S_\varphi(A)$ nào đó. Giả sử $\delta(y)$ định nghĩa $p$. Các tham số của nó là các thành phần của hữu hạn bộ $b_{q_1}, \dots, b_{q_m}$. Chọn các số hữu tỉ $r < \sqrt{2} < s$ sao cho không có $q_i$ nào nằm trong khoảng từ $r$ đến $s$. Khi đó $r$ và $s$ có cùng vị trí đối với $q_1, \dots, q_m$. Dãy ấy không phân biệt được, nên $\delta(b_r)$ đúng khi và chỉ khi $\delta(b_s)$ đúng. Nhưng $\varphi(x, b_s) \in p$ và $\varphi(x, b_r) \notin p$. Điều này vô lý.
:::

Bước từ 4 đến 5 là chứng minh của @lem:morr-type-definable. Ở đó lý thuyết là ω-ổn định, và số các kiểu trên một tập đếm được cho ta cận của các cây. Ở đây cận đến từ chỉ một công thức $\varphi$. Vậy định nghĩa của một kiểu không cần một lý thuyết có hạng.

::: check chk:stbl-local-rank

1. Trong một tập $M$ có $5$ phần tử, cho $\varphi$ là $x = y$. Có bao nhiêu φ-kiểu trên $M$? (Một tập như vậy không phải là mô hình của một lý thuyết trong chương này, nhưng định nghĩa vẫn có nghĩa.)
2. Cho $\varphi$ là $x < y$ trong $(\mathbb{Q}, <)$ và $A = \{1, 2, 3\}$. Liệt kê các φ-kiểu trên $A$.
3. Tìm $\delta$ cho φ-kiểu trên $\mathbb{Q}$ trong $(\mathbb{Q}, <)$ của một phần tử lớn hơn mọi số hữu tỉ, với $\varphi$ như trong câu hỏi 2. Vì sao điều này không mâu thuẫn với @thm:stbl-equivalents?
:::
