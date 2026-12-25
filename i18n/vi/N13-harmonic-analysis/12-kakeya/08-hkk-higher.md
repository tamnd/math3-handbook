---
title: "Nhiều chiều hơn"
source: content/N13-harmonic-analysis/12-kakeya/08-hkk-higher.md
source_hash: "f24a610c"
translator: agent
reviewed_by: ""
---

## Giả thuyết

::: definition def:hkk-conjecture (Giả thuyết tập Kakeya) {lean="none: a conjecture, and Mathlib has no Besicovitch sets"}
**Giả thuyết tập Kakeya** trong $\mathbb{R}^n$ nói rằng mỗi tập compact chứa một đoạn thẳng đơn vị theo mọi phương có số chiều Hausdorff $n$.
:::

Với $n = 2$ đây là @thm:hkk-davies. Trong nhiều chiều hơn, lập luận của Córdoba về các phần chồng nhau quá yếu, vì có nhiều ống hơn hẳn tạo một góc nhỏ với một ống cho trước. Nhưng một phép đếm đơn giản vẫn cho được nửa chặng đường. Hợp của các ống qua cùng một điểm là một *bụi* (@fig:hkk-bush). Ở xa điểm này các ống của một bụi gần như rời nhau. Vậy nếu nhiều ống gặp nhau tại một điểm thì hợp của chúng lớn, và nếu ở mỗi điểm chỉ có ít ống gặp nhau thì hợp cũng lớn.

::: figure fig:hkk-bush {fig=n13-hkk-bush width=0.7}
Một bụi gồm $19$ ống trong không gian có độ dài $1$ và bề rộng $\delta = 0.05$. Các hướng của chúng cách nhau ít nhất $0.2$. Ở khoảng cách $r$ đến điểm chung, một điểm chỉ có thể thuộc hai ống nếu hướng của hai ống khác nhau nhiều nhất vào khoảng $\frac{\delta}{r}$.
:::

::: theorem thm:hkk-bush (Bụi) {lean="none: new; Mathlib has no maximal function over tubes"}
Cho $n \ge 2$. Có $c > 0$ sao cho với mọi tập Borel $E \subseteq \mathbb{R}^n$, $0 < \delta < 1$, $0 < \lambda \le 1$ và $S = \{e : K_\delta 1_E(e) \ge \lambda\}$
$$ |E| \ge c \, \delta^{(n-1)/2} \, \lambda^{(n+1)/2} \, \sigma(S)^{1/2} . $$ {#eq:hkk-bush}
Vậy mỗi tập trong $\mathbb{R}^n$ chứa một đoạn thẳng đơn vị theo mọi phương có số chiều Hausdorff ít nhất là $\frac{n+1}{2}$.
:::

::: proof
*Các ống.* Cho $\sigma(S) > 0$ và $|E| < \infty$. Cho $e_1, \dots, e_N$ là một tập tối đại các hướng trong $S$ với $|e_j - e_k| \ge \delta$ khi $j \ne k$. Các chỏm bán kính $\delta$ quanh chúng phủ $S$, nên $N \ge c \, \delta^{-(n-1)} \sigma(S)$. Với mỗi $j$ có một ống $T_j$ theo hướng $e_j$ với $|T_j \cap E| \ge \frac\lambda2 |T_j|$, và $|T_j| = c_n \delta^{n-1}$.

*Một bụi.* Tổng các độ đo $|T_j \cap E|$ ít nhất là $c N \lambda \delta^{n-1}$. Đây là tích phân của $\sum_j 1_{T_j}$ trên $E$. Vậy $|E| > 0$, và có một điểm $x \in E$ thuộc ít nhất $\mu$ ống, trong đó
$$ \mu = \frac{c N \lambda \delta^{n-1}}{|E|} . $$ {#eq:hkk-multiplicity}

*Phần bên ngoài.* Lấy các ống $T_j$ chứa $x$, và cho $r = \frac\lambda8$. Phần của $T_j$ trong hình cầu bán kính $r$ quanh $x$ có độ dài nhiều nhất là $2r$ theo hướng $e_j$. Vậy độ đo của nó không quá $2r |T_j| = \frac\lambda4 |T_j|$, và phần của $T_j \cap E$ ở ngoài hình cầu có độ đo ít nhất là $\frac\lambda4 |T_j|$.

*Sự chồng nhau.* Cho $y$ là một điểm với $|y - x| \ge r$. Nếu $x$ và $y$ thuộc $T_j$, thì thành phần của $y - x$ trực giao với $e_j$ không quá $\delta$. Vậy góc giữa $y - x$ và đường thẳng $\mathbb{R} e_j$ có sin không quá $\frac\delta r = \frac{8\delta}{\lambda}$. Các hướng $e_j$ cách nhau ít nhất $\delta$, nên nhiều nhất $C\lambda^{-(n-1)}$ hướng trong số chúng thỏa mãn điều này. Do đó
$$ C \lambda^{-(n-1)} \, |E| \ge \sum_{T_j \ni x} \big| \{ y \in T_j \cap E : |y - x| \ge r \} \big| \ge \mu \, \tfrac\lambda4 \, c_n \delta^{n-1} . $$ {#eq:hkk-outer}
Cùng với @eq:hkk-multiplicity điều này cho $|E|^2 \ge c \lambda^{n+1} \delta^{2(n-1)} N \ge c \lambda^{n+1} \delta^{n-1} \sigma(S)$, và đây là @eq:hkk-bush.

*Số chiều.* Với $M = \frac{n+1}{2}$ ta có $\sigma(S)^{1/2} \ge c \, \sigma(S)^M$. Vậy @eq:hkk-dimension đúng với $n - s_0 = \frac{n-1}{2}$, tức là $s_0 = \frac{n+1}{2}$, và @lem:hkk-dimension áp dụng được.
:::

::: example ex:hkk-bush (Độ lớn của một bụi)
Cho $n = 3$, và cho mỗi hướng của một tập $\delta$-tách tối đại có một ống đi qua $0$. Có khoảng $\delta^{-2}$ ống, mỗi ống có thể tích khoảng $\delta^2$. Chúng lấp đầy một phần cố định của hình cầu bán kính $\frac12$, và ở khoảng cách $r$ có khoảng $r^{-2}$ ống chồng lên nhau. Vậy một bụi đầy đủ lớn hết mức có thể. Nếu mỗi điểm thuộc nhiều nhất $\delta^{-1}$ ống, thì hợp có thể tích ít nhất là $c \, \delta$. Nếu có một điểm thuộc nhiều hơn $\delta^{-1}$ ống, thì chỉ riêng bụi của nó đã có thể tích lớn hơn $c \, \delta$. Sự dung hòa này cho mất mát $\delta^{(n-1)/2} = \delta$, và cho số chiều $2$.
:::

## Điều đã biết

Wolff thay bụi bằng một *bàn chải* (hairbrush), tức là các ống gặp một ống cho trước. Năm 1995 ông chứng minh rằng số chiều ít nhất là $\frac{n+2}{2}$ [@wolff1995].

Sau đây là phép đếm với $n = 3$ ở dạng thô, cho khoảng $\delta^{-2}$ ống có các hướng tách nhau. Cho $V$ là thể tích của hợp của chúng. Tổng các thể tích vào khoảng $1$, nên một điểm điển hình của hợp thuộc $\mu = \frac1V$ ống. Ta đi theo một ống $T$ từ đầu này đến đầu kia. Nó gồm $\delta^{-1}$ mảnh có độ dài $\delta$, và ở mỗi mảnh có khoảng $\mu$ ống khác cắt nó. Vậy bàn chải của $T$ có $\frac\mu\delta$ ống. Mỗi ống này ở gần một mặt phẳng chứa trục của $T$, và có $\delta^{-1}$ mặt phẳng như vậy với các $\delta$-lân cận khác nhau. Bên trong một lân cận đó các ống giống như trong mặt phẳng, và ở đấy cận @eq:hkk-overlap của Córdoba nói rằng chúng rời nhau, sai khác một lôgarit. Các mặt phẳng khác nhau chỉ gặp nhau ở gần $T$. Vậy bàn chải có thể tích khoảng $\frac\mu\delta \, \delta^2 = \mu\delta$, sai khác lôgarit đó. Từ $V \ge \mu\delta$ và $\mu = \frac1V$ ta được $V \ge \delta^{1/2}$, và số chiều $3 - \frac12 = \frac52$. Một bụi chỉ cho $V \ge \delta$. Phép đếm này giả sử rằng phần lớn các ống cắt $T$ theo một góc lớn. Trường hợp tổng quát cần cẩn thận hơn, và @exr:hkk-wolff trình bày đầy đủ trường hợp đặc biệt này.

Ta phát biểu các kết quả hiện nay mà không chứng minh.

::: remark rem:hkk-known (Các cận dưới cho số chiều) {lean="none: results without proof here"}
1. Với $n = 3$ cận của Wolff là $\frac52$. Trong một bản thảo năm 2025, Wang và Zahl chứng minh rằng mỗi tập như vậy trong $\mathbb{R}^3$ có số chiều Hausdorff $3$ [@wangzahl2025]. Guth, Wang và Zahl có một chứng minh ngắn hơn [@guthwangzahl2026]. Vậy giả thuyết đã được chứng minh với $n = 3$.
2. Với $n = 4$ Katz và Zahl chứng minh cận $3.059$ [@katzzahl2021]. Một bản thảo năm 2026 của Choudhuri cho $3.073$ [@choudhuri2026].
3. Với $n \ge 4$, tính đến tháng 12 năm 2026 chưa có chứng minh nào của giả thuyết đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 24 tháng 9 năm 2026, tuyên bố một chứng minh cho $n = 4$ [@openai2026af]. Cận $\lVert K_\delta f \rVert_n \le C_\varepsilon \delta^{-\varepsilon} \lVert f \rVert_n$ cho hàm cực đại mạnh hơn giả thuyết này. Với $n = 2$ nó suy ra từ @thm:hkk-cordoba. Với $n = 3$ nó là một bài toán mở trong bài tổng quan [@zahl2025] tháng 12 năm 2025. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố một chứng minh cho $n = 3$ [@openai2026ae]. Một bản thảo của OpenAI, đề ngày 25 tháng 10 năm 2026, tuyên bố một chứng minh của cả giả thuyết lẫn cận này với mọi $n \ge 2$ [@openai2026aj]. Vào lúc viết sách, ba bản thảo này của OpenAI chưa được bình duyệt, và chương này không dùng đến chúng.
:::

Trên một trường hữu hạn, Dvir đã giải bài toán tương tự trong mọi số chiều bằng một trang đại số (@exr:hkk-finite-fields).

## Bài toán hạn chế và các ống

Vì sao bài toán hạn chế của Chương 11 cần đến các ống? Trong mục này $E$ là toán tử thác triển của Chương 11, không phải tập của @thm:hkk-bush. Nó biến một chỏm nhỏ của mặt cầu thành một sóng có độ lớn không đổi trên một ống (@eq:hrs-knapp). Với một chỏm cho mỗi hướng ta có thể đặt các ống ở đâu tùy ý. Vậy một cận cho toán tử thác triển là một cận cho sự chồng nhau của các ống tùy ý.

::: proposition prop:hkk-restriction-kakeya (Từ hạn chế suy ra Kakeya) {lean="none: new; Mathlib has no restriction estimates"}
Cho $n \ge 2$, và giả sử giả thuyết hạn chế của @rem:hrs-conjectures đúng trong $\mathbb{R}^n$. Khi đó mỗi tập bị chặn trong $\mathbb{R}^n$ chứa một đoạn thẳng đơn vị theo mọi phương có số chiều đếm hộp $n$.
:::

Ý tưởng như sau, và @exr:hkk-box trình bày các chi tiết. Nói riêng, theo giả thuyết thì $E$ ánh xạ $L^\infty(\sigma)$ vào $L^s(\mathbb{R}^n)$ với mỗi $s > \frac{2n}{n-1}$ (@eq:hrs-restriction-conjecture). Ta lấy $g = \sum_j \pm g_j$ với một chỏm được điều biến có bán kính $\delta$ cho mỗi hướng $e_j$. Khi đó $|g| \le 1$ với mọi cách chọn dấu. Theo bất đẳng thức Khinchin, trung bình trên các dấu cho một cận của $\int (\sum_j |E g_j|^2)^{s/2} \, dx$. Các hàm $|E g_j|$ ít nhất là $c \, \delta^{n-1}$ trên các ống có độ dài $\delta^{-2}$ và bề rộng $\delta^{-1}$. Sau phép co giãn với hệ số $\delta^2$ các ống này có độ dài $1$ và bề rộng $\delta$, và ta được
$$ \int \Big( \sum_j 1_{T_j} \Big)^{s/2} dx \le C \, \delta^{2n - (n-1)s} . $$ {#eq:hkk-square-tubes}
Với $s$ gần $\frac{2n}{n-1}$ số mũ gần $0$. Vậy các ống không thể chồng lên nhau nhiều.

Năm 1999 Tao chứng minh rằng giả thuyết Bochner-Riesz kéo theo giả thuyết hạn chế [@tao1999]. Vậy nó có cùng hệ quả cho các tập chứa một đoạn thẳng đơn vị theo mọi phương.

Bourgain dùng các cận cho những ống như vậy theo chiều ngược lại, để cải tiến số mũ của Stein và Tomas trong $\mathbb{R}^3$ [@bourgain1991]. Từ đó bài toán hạn chế và bài toán Kakeya được nghiên cứu cùng nhau.

::: check chk:hkk-higher
1. Với $n = 2$, $3$ và $10$, @thm:hkk-bush và định lý của Wolff cho những cận nào?
2. Chứng minh của @thm:hkk-bush dùng ở đâu việc các hướng tách nhau?
3. Vì sao số mũ $s = \frac{2n}{n-1}$ là giới hạn tự nhiên trong @eq:hkk-square-tubes?
:::
