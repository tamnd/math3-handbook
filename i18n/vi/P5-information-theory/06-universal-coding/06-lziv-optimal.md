---
title: "Mã Lempel-Ziv đạt tới tốc độ entropy"
source: content/P5-information-theory/06-universal-coding/06-lziv-optimal.md
source_hash: "93ff9be8"
translator: agent
reviewed_by: ""
---

Mã của @sec:lziv-parsing không biết gì về nguồn. Bây giờ ta chứng minh rằng, trên từng văn bản riêng lẻ, mã này tốt ngang với mỗi mô hình chỉ nhớ hữu hạn chữ cái, sai khác một phần mất thêm mà tính trên mỗi chữ cái thì dần tới 0. Đối với các nguồn ergodic, điều này cho tốc độ entropy.

## Các cụm có cùng khởi đầu

Cho $k \ge 0$, và với mỗi khối $s$ gồm $k$ chữ cái, cho $Q(\cdot \mid s)$ là một phân phối trên $\mathcal{X}$. Một họ như vậy là một mô hình bậc $k$. Với một văn bản $x^n$ có $n > k$, chi phí của mô hình là
$$ C_Q(x^n) = \sum_{i=k+1}^n \log \frac1{Q(x_i \mid x_{i-k} \ldots x_{i-1})} , $$ {#eq:lziv-model-cost}
với giá trị $\infty$ nếu có một thừa số bằng 0. Phần gồm $k$ chữ cái đầu tiên được miễn phí.

Làm sao so sánh được một mô hình với một danh sách các cụm? Lấy hai cụm khác nhau có cùng độ dài và bắt đầu ngay sau cùng một khối $s$. Đối với mô hình, đây là hai cách khác nhau để tiếp tục $s$. Các xác suất của mọi cách tiếp tục $s$ bằng $\ell$ chữ cái có tổng bằng 1. Vậy nếu nhiều cụm có cùng độ dài và cùng khối đứng ngay trước, thì mô hình không thể cho tất cả các cụm đó một xác suất lớn.

Trạng thái của một cụm là khối gồm $k$ chữ cái đứng ngay trước chữ cái đầu tiên của cụm. Ta chỉ đếm các cụm có một khối như vậy và là cụm mới. Vậy ta bỏ qua các cụm bắt đầu tại một trong $k$ vị trí đầu tiên, và bỏ qua cụm cuối cùng nếu đó là cụm cũ. Với $\ell \ge 1$ và một khối $s$, gọi $c_{\ell, s}$ là số các cụm được đếm có $\ell$ chữ cái và trạng thái $s$. Trong @fig:lziv-states, cặp $\ell = 2$, $s = 0$ có ba cụm.

::: figure fig:lziv-states {fig=p5-lziv-states width=1.0}
Các cụm của 1011010100010 với trạng thái của chúng khi $k = 1$. Cụm đầu tiên không có trạng thái. Sáu cụm còn lại chia thành bốn nhóm. Mỗi cụm trong ba cụm 11, 00 và 10 có hai chữ cái, và mỗi cụm đó bắt đầu ngay sau một số 0. Một mô hình cho ba cụm này tổng xác suất không vượt quá 1.
:::

::: lemma lem:lziv-ziv-inequality (Bất đẳng thức Ziv) {lean="none: chưa có trong Mathlib"}
Với mỗi văn bản $x^n$ và mỗi mô hình $Q$ có bậc $k < n$,
$$ C_Q(x^n) \ge \sum_{\ell, s} c_{\ell, s} \log c_{\ell, s} , $$ {#eq:lziv-ziv}
trong đó tổng lấy theo các cặp có $c_{\ell, s} \ge 1$.
:::

::: proof
Nếu có một thừa số bằng 0, thì vế trái là $\infty$. Trong trường hợp còn lại, mọi số hạng của @eq:lziv-model-cost ít nhất bằng 0, nên ta có thể chỉ giữ các số hạng của những chữ cái thuộc các cụm được đếm. Với một cụm $y = y_1 \ldots y_\ell$ có trạng thái $s$, gọi $Q(y \mid s)$ là tích các thừa số của các chữ cái của cụm. Các chữ cái đứng ngay trước $y_j$ là $s y_1 \ldots y_{j-1}$, nên tích này chỉ phụ thuộc vào $s$ và $y$. Tổng của tích này theo mọi từ $y$ có độ dài $\ell$ bằng 1: lấy tổng theo chữ cái cuối cùng trước.

Các cụm được đếm là những từ đôi một khác nhau. Vậy với $\ell$ và $s$ cố định, tổng của $Q(y \mid s)$ theo nhóm không vượt quá 1. Hàm lôgarit là hàm lõm. Áp dụng bất đẳng thức Jensen (@thm:jensen) cho trung bình trên nhóm, ta được
$$ \frac1{c_{\ell, s}} \sum_y \log Q(y \mid s) \le \log \Big( \frac1{c_{\ell, s}} \sum_y Q(y \mid s) \Big) \le \log \frac1{c_{\ell, s}} . $$
Nhân với $-c_{\ell, s}$ và cộng theo tất cả các nhóm.
:::

Trong @fig:lziv-states, vế phải của @eq:lziv-ziv là $3 \log 3 = 4.75$. Vậy mỗi mô hình bậc 1, kể cả một mô hình mà ai đó đã làm riêng cho văn bản này, cần ít nhất 4.75 bit cho văn bản. Với các văn bản ngắn, đây là một phát biểu yếu. Với các văn bản dài, gần như toàn bộ $c \log c$ vẫn còn lại sau khi chia thành các nhóm.

::: proposition prop:lziv-individual (Một văn bản, mọi mô hình) {lean="none: chưa có trong Mathlib"}
Cho $m \ge 2$, $k \ge 0$ và $n > \max(k, m^4)$. Với số $\delta_n$ của @lem:lziv-phrase-count, đặt $t_n = \frac{1 + \delta_n}{\log_m n}$, và giả sử $t_n \le 1$. Với mỗi văn bản $x^n$ có $c$ cụm và mỗi mô hình $Q$ bậc $k$,
$$ c \log c \le C_Q(x^n) + n \, \eta_k(n) , $$ {#eq:lziv-individual}
trong đó
$$ \eta_k(n) = t_n \Big( \log \frac1{t_n} + \log e + k \log m \Big) + \frac{(k + 1)(\log n + \log e)}n . $$
Với $k$ cố định, ta có $\eta_k(n) \to 0$ khi $n \to \infty$.
:::

::: proof
Gọi $c'$ là số các cụm được đếm. Có nhiều nhất $k$ cụm bắt đầu tại $k$ vị trí đầu tiên, và nhiều nhất một cụm là cụm cũ. Vậy $c - c' \le k + 1$. Hàm $t \log t$ có đạo hàm $\log t + \log e$, nên
$$ c \log c - c' \log c' \le (k + 1)(\log n + \log e) . $$ {#eq:lziv-few-lost}
Với $c' = 0$, ta có $c \le k + 1$, và bất đẳng thức này đúng với $0 \log 0 = 0$. Khi đó khẳng định đã được chứng minh. Bây giờ giả sử $c' \ge 1$.

Chọn ngẫu nhiên một cụm được đếm, mỗi cụm với xác suất $\frac1{c'}$. Gọi $\Lambda$ là độ dài và $S$ là trạng thái của cụm này. Cặp $(\Lambda, S)$ có phân phối $\frac{c_{\ell, s}}{c'}$, nên
$$ \sum_{\ell, s} c_{\ell, s} \log c_{\ell, s} = c' \log c' - c' H(\Lambda, S) . $$
Có nhiều nhất $m^k$ trạng thái. Vậy $H(\Lambda, S) = H(\Lambda) + H(S \mid \Lambda) \le H(\Lambda) + k \log m$, theo @thm:entr-chain-rule và @thm:entr-bounds.

Tổng cộng các cụm được đếm có không quá $n$ chữ cái, nên $\mu = \mathbb{E} \Lambda \le \frac n{c'}$. Với $\mu > 1$, hãy so sánh $\Lambda$ với phân phối hình học $q(\ell) = \frac1\mu (1 - \frac1\mu)^{\ell - 1}$. Theo @lem:entr-gibbs,
$$ H(\Lambda) \le \log \mu + (\mu - 1) \log \Big( 1 + \frac1{\mu - 1} \Big) \le \log \mu + \log e . $$
Với $\mu = 1$, ta có $H(\Lambda) = 0$. Vậy với @lem:lziv-ziv-inequality,
$$ c' \log c' \le C_Q(x^n) + n \cdot \frac{c'}n \Big( \log \frac n{c'} + \log e + k \log m \Big) . $$
Hàm $t \, (\log \frac1t + \log e + k \log m)$ có đạo hàm $\log \frac1t + k \log m \ge 0$ với $0 < t \le 1$, nên hàm này không giảm trên khoảng đó. Theo @lem:lziv-phrase-count, $\frac{c'}n \le t_n \le 1$, và ta có thể đặt $t_n$ vào vị trí của $\frac{c'}n$. Cộng thêm @eq:lziv-few-lost. Vì $t_n \to 0$, ta cũng có $t_n \log \frac1{t_n} \to 0$.
:::

Đây là một phát biểu về mỗi văn bản, hoàn toàn không có xác suất. Hãy chọn mô hình bậc $k$ tốt nhất sau khi bạn đã nhìn thấy văn bản. Mã Lempel-Ziv vẫn chỉ cần thêm không quá $n \eta_k(n)$ bit, cộng với các số hạng nhỏ hơn của @eq:lziv-length. Theo nghĩa này, mã Lempel-Ziv học được mọi sự phụ thuộc vào một số hữu hạn chữ cái đứng trước.

## Giới hạn

::: theorem thm:lziv-optimal (Tính tối ưu của mã Lempel-Ziv) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một nguồn ergodic với một bảng chữ cái hữu hạn gồm $m \ge 2$ chữ cái và tốc độ entropy $\overline H$. Khi đó:

1. với xác suất một, $\limsup_{n \to \infty} \frac1n L(X^n) \le \overline H$;
2. ta có $\frac1n \, \mathbb{E} \, L(X^n) \to \overline H$, nên mã Lempel-Ziv phổ dụng cho các nguồn ergodic trên bảng chữ cái này;
3. ta có $\frac1n L(X^n) \to \overline H$ theo xác suất.
:::

Chứng minh có bốn bước.

- Ta so sánh mã với mô hình bậc $k$ tốt nhất bằng @prop:lziv-individual.
- Tần suất của các khối trong một văn bản ergodic cho thấy mô hình này tốn $H(X_{k+1} \mid X^k)$ bit cho mỗi chữ cái.
- Ta cho $k$ tăng, và chi phí của mô hình giảm xuống $\overline H$.
- Không mã nào có trung bình nhỏ hơn $\overline H$. Từ một cận trên đối với gần như mọi văn bản và một cận dưới đối với trung bình, ta suy ra giới hạn.

::: proof
*Mô hình tốt nhất.* Cố định $k \ge 0$. Với mỗi khối $s$ có $\mathbb{P}(X^k = s) > 0$, đặt $Q(a \mid s) = \mathbb{P}(X_{k+1} = a \mid X^k = s)$. Với các khối khác, lấy một phân phối tùy ý. Với một từ $w = sa$ gồm $k + 1$ chữ cái, gọi $N_w$ là số các vị trí $i \le n - k$ mà tại đó $w$ bắt đầu trong văn bản. Khi đó
$$ \frac1n C_Q(X^n) = \sum_w \frac{N_w}n \log \frac1{Q(a \mid s)} , $$
trong đó tổng lấy theo các từ $w$ có $N_w > 0$. Với xác suất một, một từ có xác suất 0 không bao giờ xuất hiện, vì tập các vị trí là đếm được. Với các từ khác, ta có $Q(a \mid s) > 0$, và $\frac{N_w}n \to \mathbb{P}(X^{k+1} = w)$ với xác suất một theo @eq:aepr-ergodic. Vậy, với xác suất một,
$$ \frac1n C_Q(X^n) \to \sum_{s, a} \mathbb{P}(X^{k+1} = sa) \log \frac1{Q(a \mid s)} = H(X_{k+1} \mid X^k) . $$

*Phần 1.* Theo @eq:lziv-length, @prop:lziv-individual và @lem:lziv-phrase-count, với mọi $n$ đủ lớn,
$$ \frac1n L(x^n) \le \frac{c \log c}n + \frac cn (1 + \lceil \log m \rceil) \le \frac1n C_Q(x^n) + \eta_k(n) + t_n (1 + \lceil \log m \rceil) . $$ {#eq:lziv-final}
Hai số hạng cuối cùng dần tới 0. Vậy với xác suất một, giới hạn trên không vượt quá $H(X_{k+1} \mid X^k)$. Tập các số $k$ là đếm được, nên với xác suất một, điều này đúng với mọi $k$ cùng một lúc. Theo @thm:aepr-rate-exists, các số này giảm xuống $\overline H$.

*Phần 2.* Đặt $Y_n = \frac1n L(X^n)$. Với $n$ cố định, mã này là mã tiền tố. Vậy $\mathbb{E} \, Y_n \ge \frac1n H(X^n) \ge \overline H$ theo @thm:srcd-entropy-bound và @thm:aepr-rate-exists. Theo @eq:lziv-worst và @eq:lziv-length, có một số $B$, như nhau với mọi $n$ và mọi văn bản, sao cho $0 \le Y_n \le B$. Với $n \le m^4$, ở đây ta dùng $\frac{c \log c}n \le \log n \le 4 \log m$. Cho $\varepsilon > 0$, và gọi $D_n$ là biến cố $Y_j > \overline H + \varepsilon$ với một $j \ge n$ nào đó. Các biến cố này giảm, và theo phần 1, giao của chúng có xác suất 0. Vậy $\mathbb{P}(D_n) \to 0$ theo @thm:continuity-of-probability. Viết $z^+ = \max(z, 0)$. Khi đó
$$ \mathbb{E} (Y_n - \overline H)^+ \le \varepsilon + B \, \mathbb{P}(D_n) , $$
và vế phải nhỏ hơn $2 \varepsilon$ với $n$ đủ lớn. Vậy $\mathbb{E}(Y_n - \overline H)^+ \to 0$. Cùng với $\mathbb{E} \, Y_n \ge \overline H$, đây là phần 2.

*Phần 3.* Với mỗi số $z$, ta có $\lvert z \rvert = 2 z^+ - z$. Với $z = Y_n - \overline H$ và $\mathbb{E} z \ge 0$, ta được $\mathbb{E} \lvert Y_n - \overline H \rvert \le 2 \, \mathbb{E} (Y_n - \overline H)^+ \to 0$. Bất đẳng thức Markov (@thm:markov-inequality) cho sự hội tụ theo xác suất.
:::

::: corollary cor:lziv-chains (Đồng xu và xích) {lean="none: chưa có trong Mathlib"}
Giả sử nguồn có các chữ cái độc lập với cùng một phân phối, hoặc là một xích Markov dừng tối giản, với $m \ge 2$ chữ cái. Khi đó $\frac1n L(X^n) \to \overline H$ với xác suất một.
:::

::: proof
Cả hai loại nguồn đều ergodic (@prop:aepr-chains-ergodic), nên phần 1 của định lý cho cận trên. Theo phần 2 của @thm:srcd-competitive, với xác suất một, $L(X^n) > \log \frac1{p(X^n)} - 2 \log n$ với mọi $n$ trừ hữu hạn giá trị. Theo @thm:aepr-iid hoặc @thm:aepr-markov-aep, vế phải chia cho $n$ dần tới $\overline H$.
:::

Cùng lập luận này với @thm:aepr-smb cho giới hạn với xác suất một đối với mỗi nguồn ergodic. Ta đã phát biểu định lý đó mà không chứng minh, nên điều này cũng chỉ được phát biểu. Ta cũng có thể lật ngược lập luận. Phần 1 và @thm:srcd-competitive chứng minh rằng $\limsup \frac1n \log \frac1{p(X^n)} \le \overline H$ với xác suất một đối với mỗi nguồn ergodic. Đây là một nửa của @thm:aepr-smb, và ta thu được nó từ một chương trình tách văn bản thành các cụm.

## Nhanh đến mức nào

Chứng minh cho ta các con số, và chúng không tốt. Với $k = 1$, $m = 2$ và $n = 10^6$, các số hạng đứng sau $\frac1n C_Q$ trong @eq:lziv-final là 0.74 bit cho mỗi chữ cái. Ở đây phần mất thêm có cỡ $\frac{\log \log n}{\log n}$, và số này tiến chậm tới 0.

Mã này tốt hơn cận đó, nhưng cũng chậm. @fig:lziv-rate cho thấy một văn bản của một đồng xu có xác suất 0.1 và một văn bản của xích trong @ex:aepr-chain, có tốc độ 0.569. Với xích này và $n = 10^6$, mã Lempel-Ziv cần 0.676 bit cho mỗi chữ cái. Ước lượng với bậc đúng $k = 1$ cần 0.569, và ước lượng với $k = 3$ cũng vậy. Ước lượng không có ngữ cảnh dừng lại ở 0.722, vì nó không thấy được sự phụ thuộc giữa các chữ cái.

::: figure fig:lziv-rate {fig=p5-lziv-rate panels=2 width=1.0}
Số bit cho mỗi chữ cái; mỗi độ dài có một văn bản. Các điểm: mã Lempel-Ziv. Các vòng tròn: ước lượng không có ngữ cảnh. Các ô vuông: ước lượng với $k = 1$. Các đường nét đứt là các tốc độ entropy. Bên trái: một đồng xu có xác suất 0.1. Bên phải: xích của Mục 4.7. Ở hình bên phải, ước lượng không có ngữ cảnh luôn nằm cao hơn hẳn đường nét đứt. Mã Lempel-Ziv kém hơn ước lượng này với các văn bản ngắn và tốt hơn từ $10^5$ chữ cái trở đi.
:::

::: remark rem:lziv-choice (Nên dùng mã nào)
Nếu bạn biết một lớp nhỏ chứa nguồn của mình, hãy dùng một ước lượng có ngữ cảnh và bộ mã hóa số học. Phần mất thêm của cách này là khoảng $\frac{\log n}{2n}$ cho mỗi số chưa biết, ít hơn hẳn phần mất thêm của các cụm. Nếu bạn không biết gì, mã Lempel-Ziv là lựa chọn an toàn: mã này đúng ở giới hạn cho mọi nguồn ergodic, và chỉ cần vài bước cho mỗi chữ cái.
:::

Với một nguồn dừng nhưng không ergodic, giới hạn không nhất thiết là số $\overline H$. Nguồn chọn một trong hai đồng xu lúc bắt đầu rồi giữ nguyên đồng xu đó là một ví dụ (@ex:aepr-mixture). Trên mỗi văn bản, mã đạt tới entropy của đồng xu đã được chọn. Trung bình trên cả hai đồng xu là $\overline H$, nên mã này cũng phổ dụng cho nguồn đó.

::: check chk:lziv-optimal
1. Tính vế phải của @eq:lziv-ziv cho văn bản 1011010100010 và $k = 0$.
2. Chứng minh của @thm:lziv-optimal dùng tính ergodic của nguồn ở bước nào?
3. Mã cho một văn bản gồm $n$ số 0 cần khoảng $\sqrt{2n} \log \sqrt{2n}$ bit. Mô hình bậc 0 nào có chi phí 0 trên văn bản này, và @prop:lziv-individual nói gì về mô hình đó?
:::
