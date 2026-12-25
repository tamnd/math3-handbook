---
title: "Hai định lý về không gian"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/07-ldim-borsuk.md
source_hash: "b2b34fb4"
translator: agent
reviewed_by: ""
---

## Các phần có đường kính nhỏ hơn

[[set-diameter|Đường kính]] của một tập trong $\mathbb{R}^d$ là cận trên đúng của các khoảng cách giữa hai điểm của nó. Với một tập hữu hạn, đó là khoảng cách lớn nhất. Bây giờ cho $X$ là một tập bị chặn trong $\mathbb{R}^d$ có đường kính $D > 0$. **Bài toán Borsuk** hỏi liệu $X$ có luôn là hợp của $d + 1$ tập có đường kính nhỏ hơn $D$ hay không. Borsuk nêu câu hỏi này năm 1933 [@borsuk1933]. Nói chung, ít phần hơn thì không đủ. Các đỉnh của một đơn hình đều, gồm $d + 1$ điểm, có mọi khoảng cách bằng nhau, nên mỗi phần chứa không quá một đỉnh.

Với $d = 2$, câu trả lời là có. Mỗi tập có đường kính 1 trong mặt phẳng nằm trong một lục giác đều có hai cạnh đối diện cách nhau 1. Phần bên trái của @fig:ldim-borsuk cắt lục giác này thành ba phần có đường kính $\frac12 \sqrt 3$. Với $d = 3$, câu trả lời cũng là có. Ta phát biểu cả hai điều này mà không chứng minh [@aigner2018]. Với $d \ge 4$, câu hỏi còn mở trong sáu mươi năm. Sau đó Kahn và Kalai dùng định lý Frankl-Wilson để cho thấy câu trả lời là không khi số chiều lớn [@kahnkalai1993].

::: figure fig:ldim-borsuk {fig=d7-ldim-borsuk width=1}
Bên trái: một lục giác đều có hai cạnh đối diện cách nhau 1. Ba đoạn thẳng từ tâm đến trung điểm của ba cạnh cắt nó thành ba phần bằng nhau. Đoạn nét đứt cho thấy đường kính $\frac12 \sqrt 3 \approx 0.866$ của một phần. Ở giữa và bên phải: ánh xạ từ $x$ đến $x \otimes x$ trong mặt phẳng, được vẽ cho các vectơ đơn vị, sai khác một phép co giãn. Góc của một vectơ được nhân đôi, nên $x$ và $-x$ đi đến cùng một điểm. Hai vectơ vuông góc $x$ và $y$ đi đến hai điểm đối nhau, và đó là khoảng cách lớn nhất.
:::

Ta cần một tập hữu hạn mà mỗi phần lớn của nó chứa hai điểm ở khoảng cách lớn nhất. @thm:ldim-frankl-wilson nói rằng một họ tập lớn chứa hai tập có giao với kích thước cho trước. Vậy ta tìm một ánh xạ từ các tập đến các điểm sao cho giao này trở thành khoảng cách lớn nhất.

Cho $p$ là một số nguyên tố và $n = 4p$. Một *tập nửa* là một tập con $A$ của $[4p]$ có $2p$ phần tử và có $1 \in A$. *Vectơ dấu* $x = x_A \in \mathbb{R}^{4p}$ của nó có thành phần $1$ ở các vị trí thuộc $A$ và thành phần $-1$ ở các vị trí khác. Vậy $x_1 = 1$ và $\sum_i x_i = 0$. Với hai tập nửa $A$ và $B$, đặt $c = \lvert A \cap B \rvert$. Khi đó có $2p - c$ phần tử chỉ thuộc $A$, và $2p - c$ phần tử chỉ thuộc $B$. Hai vectơ khác nhau ở $4p - 2c$ vị trí này, nên

$$ x_A \cdot x_B = 4p - 2(4p - 2c) = 4 \lvert A \cap B \rvert - 4p . $$ {#eq:ldim-half-product}

Vậy hai vectơ vuông góc đúng khi $\lvert A \cap B \rvert = p$.

::: lemma lem:ldim-half-sets (Các tập nửa không có cặp vuông góc)
Cho $p$ là một số nguyên tố, và cho $\mathcal{F}$ là một họ các tập nửa của $[4p]$ sao cho $\lvert A \cap B \rvert \ne p$ với mọi $A, B \in \mathcal{F}$. Khi đó $\lvert \mathcal{F} \rvert \le \binom{4p-1}{p-1}$.
:::

::: proof
Hãy bỏ phần tử 1 khỏi mỗi thành viên. Ta được các tập có $k = 2p - 1$ phần tử trong một tập nền gồm $4p - 1$ phần tử. Với $A \ne B$, giao mới có $\lvert A \cap B \rvert - 1$ phần tử. Số này nằm giữa $0$ và $2p - 2$, và khác $p - 1$. Trong khoảng này, $p - 1$ là số duy nhất đồng dư với $-1$ modulo $p$. Vậy lớp của kích thước giao mới thuộc $L = \{0, 1, \dots, p - 2\}$. Lớp của $k = 2p - 1$ là lớp của $-1$, nên không thuộc $L$. Ngoài ra $s = p - 1 \le k$. Theo @thm:ldim-frankl-wilson, có không quá $\binom{4p-1}{p-1}$ tập.
:::

Với $x \in \mathbb{R}^n$, gọi $x \otimes x \in \mathbb{R}^{n^2}$ là vectơ có $n^2$ thành phần $x_i x_j$. Khi đó

$$ (x \otimes x) \cdot (y \otimes y) = \sum_{i,j} x_i x_j y_i y_j = (x \cdot y)^2 . $$ {#eq:ldim-square}

Đây là ý chính. Một tích $x \cdot y$ có thể âm, nhưng bình phương của nó nhỏ nhất khi $x \cdot y = 0$. Nếu mọi vectơ có cùng độ dài, thì tích nhỏ hơn nghĩa là khoảng cách lớn hơn. Vậy các vectơ vuông góc đi đến các điểm ở khoảng cách lớn nhất.

Bổ đề tiếp theo chuyển một ví dụ từ một số chiều sang số chiều kế tiếp.

::: lemma lem:ldim-apex (Thêm một chiều)
Cho $X \subset \mathbb{R}^d$ là một tập hữu hạn có đường kính $D > 0$ và nằm trên một mặt cầu có bán kính $\rho \le D / \sqrt 2$. Giả sử $X$ không phải là hợp của $m$ tập có đường kính nhỏ hơn $D$. Khi đó có một tập hữu hạn $X'$ trong $\mathbb{R}^{d+1}$ có đường kính $D$, nằm trên một mặt cầu có bán kính không quá $D / \sqrt 2$, và không phải là hợp của $m + 1$ tập có đường kính nhỏ hơn $D$.
:::

::: proof
Lấy 0 là tâm của mặt cầu. Đặt $h = \sqrt{D^2 - \rho^2}$, nên $h \ge D / \sqrt 2 > 0$. Gọi $X'$ là tập gồm các điểm $(x, 0)$ với $x \in X$ và điểm $z = (0, h)$. Mỗi điểm $(x, 0)$ cách $z$ một khoảng $\sqrt{\rho^2 + h^2} = D$. Vậy $X'$ có đường kính $D$.

Giả sử $X'$ là hợp của $m + 1$ tập có đường kính nhỏ hơn. Một tập chứa $z$ không chứa điểm nào khác của $X'$. Vậy $m$ tập còn lại phủ $X$, mâu thuẫn.

Điểm $(0, t)$ với $t = (h^2 - \rho^2)/(2h)$ cách $z$ một khoảng $h - t = (h^2 + \rho^2)/(2h) = D^2/(2h)$. Khoảng cách từ nó đến $(x, 0)$ là $\sqrt{\rho^2 + t^2}$, và $\rho^2 + t^2 = (h - t)^2$ theo cách chọn $t$. Vậy $X'$ nằm trên một mặt cầu có bán kính $D^2/(2h) \le D / \sqrt 2$.
:::

::: theorem thm:ldim-borsuk (Kahn-Kalai)
Với mỗi số nguyên $d \ge 1325$, có một tập hữu hạn trong $\mathbb{R}^d$ có đường kính $D > 0$ mà không phải là hợp của $d + 1$ tập có đường kính nhỏ hơn $D$.
:::

::: proof
Trước hết, cho $p$ là một số nguyên tố bất kỳ và $n = 4p$. Gọi $X$ là tập các điểm $x_A \otimes x_A$ với mọi tập nửa $A$ của $[4p]$.

*Số điểm.* Nếu $x \otimes x = y \otimes y$, thì các thành phần có $i = 1$ cho $x_1 x_j = y_1 y_j$. Vì $x_1 = y_1 = 1$, ta được $x = y$. Vậy $X$ có $\binom{4p-1}{2p-1}$ điểm.

*Đường kính.* Mỗi vectơ dấu có $x \cdot x = 4p$. Theo @eq:ldim-square,

$$ \lvert x \otimes x - y \otimes y \rvert^2 = 2 (4p)^2 - 2 (x \cdot y)^2 \le 2 (4p)^2 , $$

với dấu bằng đúng khi $x \cdot y = 0$. Điều này xảy ra với các tập nửa $\{1, \dots, 2p\}$ và $\{1, \dots, p\} \cup \{2p + 1, \dots, 3p\}$. Vậy đường kính là $D = 4p \sqrt 2$.

*Các phần.* Một tập con của $X$ có đường kính nhỏ hơn không chứa hai điểm nào sinh ra từ hai vectơ vuông góc. Theo @eq:ldim-half-product và @lem:ldim-half-sets, nó có không quá $\binom{4p-1}{p-1}$ điểm. Vậy nếu $X$ là hợp của $m$ tập con như thế, thì

$$ m \ge \binom{4p-1}{2p-1} \Big/ \binom{4p-1}{p-1} . $$ {#eq:ldim-parts}

*Số chiều.* Các thành phần của $x \otimes x$ tại $(i, j)$ và tại $(j, i)$ bằng nhau, và các thành phần tại $(i, i)$ bằng 1. Vậy $\binom{4p}{2}$ thành phần với $i < j$ xác định điểm, theo một cách tuyến tính. Chúng còn thỏa mãn một phương trình tuyến tính nữa: từ $\sum_i x_i = 0$ ta được $\sum_{i < j} x_i x_j = \frac12 (0 - 4p) = -2p$. Vậy $X$ nằm trong một không gian con afin có số chiều $\binom{4p}{2} - 1$.

*Trường hợp $p = 13$.* Ở đây $\binom{52}{2} - 1 = 1325$, và thương trong @eq:ldim-parts là

$$ \binom{51}{25} \Big/ \binom{51}{12} = \frac{247\,959\,266\,474\,052}{158\,753\,389\,900} = 1561.9\dots $$

Vậy $X$ là một tập trong không gian 1325 chiều mà không phải là hợp của 1561 tập có đường kính nhỏ hơn. Mọi điểm của $X$ cách gốc của $\mathbb{R}^{n^2}$ một khoảng $4p = D / \sqrt 2$. Vậy chúng nằm trên một mặt cầu trong không gian con afin nói trên. Tâm của mặt cầu này là chân đường vuông góc hạ từ gốc, và bán kính của nó không quá $D / \sqrt 2$. Ta có thể áp dụng @lem:ldim-apex, rồi áp dụng nó lần nữa cho kết quả. Với mỗi $j \ge 0$, ta được một tập trong không gian $1325 + j$ chiều mà không phải là hợp của $1561 + j$ tập có đường kính nhỏ hơn. Vì $1561 + j \ge 1326 + j$, định lý được suy ra với $d = 1325 + j$.
:::

::: example ex:ldim-borsuk-numbers (Tại sao chọn $p = 13$)
Với một số nguyên tố $p$, gọi $m(p)$ là thương trong @eq:ldim-parts, được làm tròn lên. Ta cần $m(p) > d + 1$ với $d = \binom{4p}{2} - 1$.

| $p$ | số chiều $d$ | $d + 1$ | $m(p)$ |
|---|---|---|---|
| 7 | 377 | 378 | 68 |
| 11 | 945 | 946 | 549 |
| 13 | 1325 | 1326 | 1562 |
| 17 | 2277 | 2278 | 12660 |

Với $p = 11$, cận 549 nhỏ hơn 946, nên trường hợp này không chứng minh được gì. Với $p = 13$, ta có $1562 > 1326$. Từ đây trở đi, số phần tăng theo hàm mũ của $p$, còn số chiều chỉ tăng như $8 p^2$. @fig:ldim-borsuk-count cho thấy hai số này.
:::

::: figure fig:ldim-borsuk-count {fig=d7-ldim-borsuk-count width=1}
Số phần $m(p)$ mà chứng minh buộc phải có (đường nét liền), và số phần $d + 1 = \binom{4p}{2}$ mà bài toán Borsuk cho phép (đường nét đứt), với các số nguyên tố $p = 7, 11, 13, 17$. Trục tung có thang lôgarit. Số phần buộc phải có vượt số phần được phép giữa $p = 11$ và $p = 13$.
:::

Tập $X$ thậm chí nằm trong một không gian nhỏ hơn. Với mỗi $i$, phương trình $\sum_{j \ne i} x_i x_j = x_i (0 - x_i) = -1$ được thỏa mãn. Với $p = 13$, đó là 52 phương trình độc lập cho 1326 thành phần, nên số chiều afin không quá 1274, và định lý đúng với mọi $d \ge 1274$. Các vectơ tốt hơn cho những số chiều nhỏ hơn nhiều. Các kết quả đã được bình duyệt đạt đến số chiều 64 [@jenrich2014]. Trang ghi chú nói thêm về điều này.

Với $d$ lớn, số phần lớn hơn $d + 1$ rất nhiều. Trong @eq:ldim-parts, số $\binom{4p-1}{2p-1}$ là $16^p$ và số $\binom{4p-1}{p-1}$ là $(256/27)^p$, nếu bỏ qua những nhân tử không quá một lũy thừa của $p$. Vậy thương là $(27/16)^{(1 + o(1)) p}$ với $p \approx \sqrt{d/8}$. Số này vào khoảng $1.203^{\sqrt d}$, và gần mỗi số lớn đều có một số nguyên tố $p$, như ta dùng ở dưới. Các cận trên mà chúng tôi biết có dạng hàm mũ của $d$, không phải của $\sqrt d$, nên tốc độ tăng thật sự còn là câu hỏi mở.

## Sắc số của không gian

Hãy tô màu mọi điểm của $\mathbb{R}^n$ sao cho hai điểm có khoảng cách 1 luôn có màu khác nhau. Số màu nhỏ nhất được viết là $\chi(\mathbb{R}^n)$. Số này hữu hạn: hãy cắt không gian thành các hình lập phương nhỏ và lặp lại một mẫu màu hữu hạn. Trong mặt phẳng, ta cần ít nhất 4 màu (@exr:ldim-plane), và thực ra cần ít nhất 5 màu [@degrey2018]. Số này tăng thế nào theo $n$?

Trong Chương 3 của tập này, ta đã gặp đồ thị khoảng cách đơn vị của một tập điểm hữu hạn. Một tập hữu hạn các điểm trong $\mathbb{R}^n$ mà đồ thị khoảng cách đơn vị của nó không có tập độc lập lớn thì cần nhiều màu. Các tập trong @thm:ldim-frankl-wilson cho những điểm như vậy.

::: theorem thm:ldim-chromatic-space (Sắc số của không gian)
Với mỗi số thực $c$ thỏa mãn $0 < c < \frac12 (1 + \sqrt 2) = 1.2071\dots$, có một số $n_0$ chỉ phụ thuộc vào $c$ sao cho $\chi(\mathbb{R}^n) \ge c^n$ với mọi $n \ge n_0$.
:::

::: proof
*Một cận cho một số nguyên tố.* Cho $p$ là một số nguyên tố với $2p - 1 \le n$. Lấy các vectơ liên thuộc $v_A \in \mathbb{R}^n$ của mọi tập con $A$ có $2p-1$ phần tử của $[n]$. Với hai vectơ trong số đó,

$$ \lvert v_A - v_B \rvert^2 = 2 (2p - 1 - \lvert A \cap B \rvert) . $$

Vậy khoảng cách là $\sqrt{2p}$ đúng khi $\lvert A \cap B \rvert = p - 1$. Hãy chia mọi vectơ cho $\sqrt{2p}$, và tô màu không gian bằng $\chi(\mathbb{R}^n)$ màu như trên. Khi đó hai tập $A \ne B$ cùng một màu có $\lvert A \cap B \rvert \ne p - 1$. Kích thước của giao không quá $2p - 2$, nên nó không đồng dư với $-1$ modulo $p$. Kích thước $2p - 1$ đồng dư với $-1$. Như trong @lem:ldim-half-sets, @thm:ldim-frankl-wilson với $s = p - 1$ cho thấy mỗi màu xuất hiện không quá $\binom{n}{p-1}$ lần. Vậy

$$ \chi(\mathbb{R}^n) \ge \binom{n}{2p-1} \Big/ \binom{n}{p-1} . $$ {#eq:ldim-chi-prime}

*Cỡ của thương.* Đặt $h(x) = -x \log x - (1 - x) \log (1 - x)$ với $0 < x < 1$, dùng lôgarit tự nhiên. (Trong Chương 7, hàm $h$ dùng lôgarit cơ số 2.) Với $0 < k < n$, khai triển nhị thức của $\bigl( \frac kn + \frac{n-k}{n} \bigr)^n = 1$ có $n + 1$ số hạng, và số hạng lớn nhất là $\binom{n}{k} (\frac kn)^k (\frac{n-k}{n})^{n-k} = \binom nk e^{-n h(k/n)}$. Vậy $\frac{1}{n+1} e^{n h(k/n)} \le \binom{n}{k} \le e^{n h(k/n)}$, và $\frac1n \log \binom nk = h(k/n) + o(1)$ khi $n \to \infty$.

*Cách chọn $p$.* Đặt $\alpha = \frac14 (2 - \sqrt 2) = 0.1464\dots$, và gọi $p$ là số nguyên tố lớn nhất với $p \le \alpha n$. Như trong chứng minh của @thm:tur-c4, ta dùng tính chất sau: với mỗi $\varepsilon > 0$ và mọi $x$ đủ lớn, có một số nguyên tố nằm giữa $(1 - \varepsilon) x$ và $x$. Điều này suy ra từ định lý số nguyên tố, và ta không chứng minh ở đây. Vậy $p / n \to \alpha$ khi $n \to \infty$, và $2p - 1 \le n$ với $n$ lớn. Hàm $h$ liên tục, nên @eq:ldim-chi-prime cho

$$ \tfrac1n \log \chi(\mathbb{R}^n) \ge h(2 \alpha) - h(\alpha) + o(1) . $$

*Giá trị.* Ta viết $h(x) = -\log(1 - x) + x \log \frac{1-x}{x}$. Số $\alpha$ là một nghiệm của $8 \alpha^2 - 8 \alpha + 1 = 0$, tức là $(1 - 2 \alpha)^2 = 4 \alpha (1 - \alpha)$. Chia cho $4 \alpha^2$ và lấy lôgarit: $2 \log \frac{1 - 2\alpha}{2 \alpha} = \log \frac{1 - \alpha}{\alpha}$. Vậy $2 \alpha \log \frac{1 - 2\alpha}{2\alpha} = \alpha \log \frac{1-\alpha}{\alpha}$, và hai số hạng này triệt tiêu nhau trong hiệu:

$$ h(2 \alpha) - h(\alpha) = \log \frac{1 - \alpha}{1 - 2 \alpha} = \log \frac{(2 + \sqrt 2)/4}{\sqrt 2 / 2} = \log \frac{1 + \sqrt 2}{2} . $$

Vậy $\frac1n \log \chi(\mathbb{R}^n) \ge \log \frac{1 + \sqrt 2}{2} + o(1)$. Với $0 < c < \frac12 (1 + \sqrt 2)$, vế phải ít nhất là $\log c$ khi $n$ lớn.
:::

Phương trình của $\alpha$ không phải là một mẹo. Nó nói rằng đạo hàm của $h(2x) - h(x)$ bằng 0 tại $x = \alpha$, nên cách chọn $p$ này là tốt nhất cho cận @eq:ldim-chi-prime.

Sắc số này tăng theo hàm mũ, và không thể tăng nhanh hơn hàm mũ: ta có $\chi(\mathbb{R}^n) \le (3 + o(1))^n$ khi $n \to \infty$ [@larmanrogers1972]. Cơ số 1.2071 có thể được cải thiện. Bằng các vectơ có thành phần $-1, 0, 1$, Raigorodskii đạt được cơ số 1.239 [@raigorodskii2000], xem @exr:ldim-raigorodskii.

::: pitfall pit:ldim-large (Một phát biểu cho $n$ lớn)
Định lý không nói rằng $\chi(\mathbb{R}^n) \ge 1.2^n$ với mỗi $n$. Nhân tử $\frac{1}{n+1}$ và khoảng trống giữa $\alpha n$ và số nguyên tố lớn nhất $p \le \alpha n$ bị che đi trong $o(1)$. Với một $n$ cho trước, hãy dùng @eq:ldim-chi-prime. Với $n = 10$, số nguyên tố $p = 2$ cho $\binom{10}{3} / \binom{10}{1} = 12$ màu, nhiều hơn $1.2071^{10} \approx 6.6$, nhưng các phương pháp khác tốt hơn trong các số chiều nhỏ.
:::

::: check chk:ldim-borsuk
1. Với $p = 2$, có bao nhiêu tập nửa của $[8]$, và @lem:ldim-half-sets nói gì?
2. Tại sao ta lấy $x \otimes x$ mà không lấy chính $x$?
3. @eq:ldim-chi-prime cho gì với $n = 5$ và $p = 2$?
:::
