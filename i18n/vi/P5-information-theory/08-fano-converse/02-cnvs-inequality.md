---
title: "Bất đẳng thức Fano"
source: content/P5-information-theory/08-fano-converse/02-cnvs-inequality.md
source_hash: "67015a56"
translator: agent
reviewed_by: ""
---

Bạn đoán một chữ cái $X$, và sau phép đoán bạn hỏi còn lại bao nhiêu độ bất định. Lấy bốn chữ cái, và giả sử chữ cái thứ nhất có xác suất 0.7, còn mỗi chữ cái khác có xác suất 0.1. Bạn đoán chữ cái thứ nhất và sai với xác suất 0.3. Entropy đếm theo hai bước. Trước hết một người cho bạn biết bạn có sai hay không, và câu trả lời này đáng giá $h(0.3) = 0.881$ bit. Nếu bạn sai, thì còn lại ba chữ cái có xác suất bằng nhau, đáng giá $\log 3 = 1.585$ bit. Vậy
$$ H(X) = 0.881 + 0.3 \cdot 1.585 = 1.357 . $$
Với các phân phối khác có cùng sai số, ba chữ cái không nhất thiết có xác suất bằng nhau, và khi đó số hạng cuối nhỏ hơn. Đó là toàn bộ chứng minh. Ta chỉ còn phải xét trường hợp phép đoán phụ thuộc vào một quan sát.

Với một số nguyên $k \ge 2$ và $0 \le e \le 1$, đặt
$$ \varphi_k(e) = h(e) + e \log (k - 1) . $$ {#eq:cnvs-phi}

::: theorem thm:cnvs-fano (Bất đẳng thức Fano) {lean="none: Mathlib có hàm này, đó là hàm entropy q phân, nhưng không có bất đẳng thức"}
Cho $X$ nhận giá trị trong một bảng chữ cái hữu hạn $\mathcal{X}$ với $k \ge 2$ chữ cái. Cho $\hat X$ là một phép đoán với giá trị trong $\mathcal{X}$, được đưa ra từ một quan sát $Y$, tức là $X \to Y \to \hat X$ là một bộ ba Markov (@def:mutu-markov-triple). Đặt $e = \mathbb{P}(\hat X \ne X)$. Khi đó ta có **bất đẳng thức Fano**:
$$ H(X \mid Y) \le H(X \mid \hat X) \le \varphi_k(e) = h(e) + e \log (k - 1) . $$ {#eq:cnvs-fano}
Nếu phép đoán có thể nhận cả các giá trị ngoài $\mathcal{X}$, thì khẳng định vẫn đúng khi thay $\log (k - 1)$ bằng $\log k$.
:::

::: proof
Theo @thm:mutu-data-processing, $I(X; \hat X) \le I(X; Y)$. Theo @prop:mutu-forms, cả hai vế đều bằng $H(X)$ trừ đi một entropy có điều kiện. Từ đó ta được bất đẳng thức thứ nhất.

Đặt $E = 1$ nếu $\hat X \ne X$, và $E = 0$ trong trường hợp ngược lại. Ta khai triển $H(X, E \mid \hat X)$ theo hai cách bằng phần 3 của @thm:entr-chain-rule:
$$ H(X \mid \hat X) + H(E \mid X, \hat X) = H(X, E \mid \hat X) = H(E \mid \hat X) + H(X \mid E, \hat X) . $$
Cặp $(X, \hat X)$ xác định $E$, nên $H(E \mid X, \hat X) = 0$. Theo @thm:entr-conditioning, $H(E \mid \hat X) \le H(E) = h(e)$. Còn phải chặn số hạng cuối. Nếu $E = 0$ và $\hat X = \hat x$, thì $X = \hat x$, và không còn entropy nào. Nếu $E = 1$ và $\hat X = \hat x$, thì $X$ là một trong $k - 1$ chữ cái khác $\hat x$, nên entropy của $X$ không vượt quá $\log (k - 1)$ theo @thm:entr-bounds. Lấy trung bình theo các giá trị của $(E, \hat X)$, ta được
$$ H(X \mid E, \hat X) \le \mathbb{P}(E = 1) \log (k - 1) = e \log (k - 1) . $$
Nếu $\hat X$ có một giá trị ngoài $\mathcal{X}$, thì $X$ có thể là bất kỳ chữ cái nào trong cả $k$ chữ cái, và ta được $\log k$.
:::

Phép đoán có thể dùng sự ngẫu nhiên của riêng mình, như trong bộ ba Markov. Nếu không có quan sát nào, hãy lấy $Y$ là một hằng số. Khi đó định lý chặn $H(X)$ bằng sai số của một phép đoán mò. Với hai chữ cái, $\log (k - 1) = 0$, và cận là $h(e)$.

Hàm $\varphi_k$ là một độ phân kỳ trá hình. Viết rõ $d(e \,\Vert\, 1 - \frac1k)$ và gom các số hạng có $\log k$ và $\log (k - 1)$:
$$ \varphi_k(e) = \log k - d\big(e \,\big\Vert\, 1 - \tfrac1k \big) . $$ {#eq:cnvs-phi-divergence}
Vậy $\varphi_k \le \log k$, và dấu bằng chỉ xảy ra với $e = 1 - \frac1k$. Đây là sai số của một phép đoán ngẫu nhiên, và tại giá trị đó bất đẳng thức không cho biết gì. Với $0 < e < 1$, đạo hàm của $\varphi_k$ là $\log \frac{(1 - e)(k - 1)}{e}$. Đạo hàm này dương với $e < 1 - \frac1k$, nên $\varphi_k$ tăng cho đến điểm này và giảm sau đó.

::: example ex:cnvs-four-letters (Một phép đoán trong bốn chữ cái)
Lấy $k = 4$, nên $\varphi_4(e) = h(e) + 1.585 \, e$. Cận có các giá trị
$$ \varphi_4(0.1) = 0.627 , \qquad \varphi_4(0.3) = 1.357 , \qquad \varphi_4(0.75) = 2 . $$
Phân phối $(0.7, 0.1, 0.1, 0.1)$ với phép đoán 1 có sai số 0.3 và entropy 1.357, nên ở đây bất đẳng thức Fano là một đẳng thức. Phân phối $(0.7, 0.3, 0, 0)$ có cùng sai số và có entropy $h(0.3) = 0.881$.

Bây giờ hãy đọc cận theo chiều kia. Một quan sát để lại $H(X \mid Y) = 1.5$ bit. Khi đó $\varphi_4(e) \ge 1.5$, và vì $\varphi_4$ tăng cho đến $\frac34$, nên một máy tính bỏ túi cho $e \ge 0.354$. Không có cách đoán nào từ quan sát này có sai số nhỏ hơn.
:::

@fig:cnvs-fano cho thấy các cặp sai số và entropy với bốn chữ cái. Phép đoán tốt nhất khi không có quan sát là chữ cái có xác suất lớn nhất, nên $e = 1 - \max_x p(x)$. Mỗi số hạng của entropy có $\log \frac1{p(x)} \ge \log \frac1{1 - e}$. Vậy các điểm nằm giữa đường cong Fano và đường cong $\log \frac1{1 - e}$.

::: figure fig:cnvs-fano {fig=p5-cnvs-fano width=1.0}
Sai số và entropy với bốn chữ cái. Mỗi chấm là một phân phối ngẫu nhiên $p$ trên bốn chữ cái. Sai số của phân phối đó là $e = 1 - \max p(x)$, và độ cao của chấm là entropy. Đường cong trên là $\varphi_4(e)$, đường cong dưới là $\log \frac1{1 - e}$.
:::

Trong hầu hết các ứng dụng, chữ cái chưa biết có phân phối đều và bảng chữ cái lớn. Khi đó ta muốn có một cận cho sai số mà có thể đọc ra ngay.

::: corollary cor:cnvs-uniform-guess (Đoán một trong $M$ giá trị có xác suất bằng nhau) {lean="none: chưa có trong Mathlib"}
Cho $X$ có phân phối đều trên một tập có $M \ge 2$ phần tử, và cho $X \to Y \to \hat X$ là một bộ ba Markov. Phép đoán có thể nhận các giá trị ngoài tập đó. Khi đó
$$ \mathbb{P}(\hat X \ne X) \ge 1 - \frac{I(X; Y) + 1}{\log M} . $$ {#eq:cnvs-uniform-guess}
:::

::: proof
Gọi $e$ là sai số. Theo @prop:mutu-forms và @thm:cnvs-fano,
$$ \log M - I(X; Y) = H(X \mid Y) \le h(e) + e \log M \le 1 + e \log M . $$
Chia cho $\log M > 0$ và giải theo $e$.
:::

Với 1000 số và gợi ý mang 3 bit, cận này là $1 - \frac4{9.97} = 0.599$. Cận có một cái giá, đó là số hạng $\frac1{\log M}$. Với $M = 2$ cận chỉ nói rằng $e \ge -I(X; Y)$, nên cận vô dụng đối với một tập nhỏ.

## Các phân phối gần nhau có entropy gần nhau

Kết quả tiếp theo so sánh hai phân phối. Cho $p$ và $q$ là các phân phối trên $\mathcal{X}$ với khoảng cách biến phân toàn phần $t = d_{TV}(p, q)$. Nếu $X$ có phân phối $p$ và $X'$ có phân phối $q$, và cả hai được xác định trên cùng một không gian xác suất, thì $\mathbb{P}(X \ne X') \ge t$ theo @lem:coupling-inequality. Ta cần một cặp đạt được cận này, một *ghép cặp tốt nhất*.

::: lemma lem:cnvs-best-coupling (Một ghép cặp tốt nhất) {lean="none: chưa có trong Mathlib"}
Cho $p$ và $q$ là các phân phối trên một bảng chữ cái hữu hạn với khoảng cách $t = d_{TV}(p, q)$. Có các biến ngẫu nhiên $X$ với phân phối $p$ và $X'$ với phân phối $q$ sao cho $\mathbb{P}(X \ne X') = t$.
:::

::: proof
Đặt $r(x) = \min(p(x), q(x))$. Ta có $p(x) - r(x) = \max(p(x) - q(x), 0)$. Theo @prop:markov-tv-formula, các số này có tổng bằng $t$, và do tính đối xứng, các số $q(x) - r(x)$ cũng có tổng bằng $t$. Nếu $t = 0$, thì $p = q$ và ta lấy $X' = X$. Nếu $t > 0$, ta gán cho cặp $(x, x')$ xác suất
$$ J(x, x') = r(x) \mathbf{1}_{x = x'} + \frac{(p(x) - r(x)) (q(x') - r(x'))}t . $$ {#eq:cnvs-coupling}
Tổng theo $x'$ là $r(x) + (p(x) - r(x)) = p(x)$, và tổng theo $x$ là $q(x')$. Với mỗi $x$, một trong hai số $p(x) - r(x)$ và $q(x) - r(x)$ bằng 0. Vậy số hạng thứ hai bằng 0 khi $x = x'$, và $\mathbb{P}(X = X') = \sum_x r(x) = 1 - t$.
:::

@fig:cnvs-coupling cho thấy cách xây dựng này. Hai phân phối có chung phần $r$ với trọng số $1 - t$. Với xác suất đó, cả hai biến cùng nhận một chữ cái từ phần chung. Trong trường hợp ngược lại, $X$ được lấy từ phần còn lại của $p$, và $X'$ từ phần còn lại của $q$.

::: figure fig:cnvs-coupling {fig=p5-cnvs-coupling width=1.0}
Hai phân phối trên năm chữ cái, được vẽ chồng lên nhau. Phần tô màu thuộc về cả hai phân phối, và có trọng số $1 - t$. Phần còn lại của $p$ và phần còn lại của $q$ đều có trọng số $t$, và hai phần này nằm trên các chữ cái khác nhau.
:::

::: theorem thm:cnvs-continuity (Entropy liên tục, với một cận) {lean="none: chưa có trong Mathlib"}
Cho $p$ và $q$ là các phân phối trên một bảng chữ cái với $k \ge 2$ chữ cái, và đặt $t = d_{TV}(p, q)$. Khi đó
$$ | H(p) - H(q) | \le \varphi_k(t) = h(t) + t \log (k - 1) . $$ {#eq:cnvs-continuity}
Nếu bạn chỉ biết rằng $t \le s$ với một số $s \le 1 - \frac1k$, thì $|H(p) - H(q)| \le \varphi_k(s)$.
:::

::: proof
Lấy $X$ và $X'$ từ @lem:cnvs-best-coupling. Theo @thm:entr-chain-rule, $H(X) \le H(X, X') = H(X') + H(X \mid X')$. Hãy xem $X'$ là một phép đoán cho $X$. Sai số của phép đoán này là $t$, nên @thm:cnvs-fano với $Y = \hat X = X'$ cho $H(X \mid X') \le \varphi_k(t)$. Do đó $H(p) - H(q) \le \varphi_k(t)$, và điều tương tự đúng khi đổi chỗ $p$ và $q$. Khẳng định cuối cùng đúng vì $\varphi_k$ tăng trên đoạn từ 0 đến $1 - \frac1k$.
:::

::: example ex:cnvs-ten-letters (Hai phân phối trên mười chữ cái)
Lấy $k = 10$ và $t = 0.1$. Khi đó hai entropy khác nhau không quá
$$ \varphi_{10}(0.1) = 0.469 + 0.1 \cdot \log 9 = 0.469 + 0.317 = 0.786 . $$
Cận này đạt được. Phân phối gán cho chữ cái thứ nhất xác suất 1 có entropy 0. Phân phối với 0.9 tại chữ cái thứ nhất và $\frac{0.1}9$ tại mỗi chữ cái khác cách phân phối vừa nêu một khoảng bằng 0.1 và có entropy 0.786.

Vậy một thay đổi 10 phần trăm có thể tạo ra hơn ba phần tư bit. Với $t$ nhỏ, phần lớn của lượng này đến từ $h(t)$, một số lớn hơn nhiều so với chính $t$. Với $t = 0.001$, cận là 0.0146.
:::

Cận tăng theo bảng chữ cái, và điều đó là tất yếu. Nếu $k$ không bị chặn, thì một số $t$ rất nhỏ có thể che giấu một entropy lớn, vì $t \log (k - 1)$ tăng vô hạn theo kích thước của bảng chữ cái. Trên một bảng chữ cái vô hạn, entropy không liên tục đối với khoảng cách biến phân toàn phần, và @exr:cnvs-best-error có một ví dụ.

::: pitfall pit:cnvs-wrong-direction (Sai số nhỏ, nhưng độ bất định không nhỏ)
Với một chữ cái trong $2^{1000}$ giá trị, bất đẳng thức Fano cho phép $H(X \mid Y) = 10$ bit khi sai số là 0.01. Vậy câu “sai số nhỏ” không nói rằng độ bất định nhỏ khi tính bằng bit. Độ bất định này nhỏ so với $\log |\mathcal{X}|$.
:::

::: check chk:cnvs-inequality
1. Một chữ cái có phân phối đều trên 32 giá trị, và một quan sát mang 2 bit về chữ cái đó. @cor:cnvs-uniform-guess cho cận nào đối với sai số?
2. Cho $X$ là một bit cân đối và $e = \frac14$ là sai số của phép đoán tốt nhất từ $Y$. Số $H(X \mid Y)$ có thể lớn đến đâu?
3. Vì sao trường hợp $e > 1 - \frac1k$ có thể xảy ra trong @thm:cnvs-fano, và bạn sẽ làm gì với một phép đoán như vậy khi $k = 2$?
4. Tìm $t$ và cận của @thm:cnvs-continuity cho các phân phối $(\frac12, \frac12, 0)$ và $(\frac12, 0, \frac12)$. So sánh với hiệu của hai entropy.
:::
