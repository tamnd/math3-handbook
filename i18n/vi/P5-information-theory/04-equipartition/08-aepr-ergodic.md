---
title: "Các nguồn ergodic"
source: content/P5-information-theory/04-equipartition/08-aepr-ergodic.md
source_hash: "b5bcc973"
translator: agent
reviewed_by: ""
---

Ta đã có tính chất phân hoạch đều cho các chữ cái độc lập và cho các xích tối giản. Có phải mỗi nguồn dừng đều có tính chất này không? Không. Nguồn chọn một bit cân đối $B$ rồi lặp lại bit đó mãi mãi là nguồn dừng với tốc độ entropy $0$, và ở nguồn này số mũ đúng là tiến tới $0$. Nhưng một thay đổi nhỏ làm hỏng định lý.

::: example ex:aepr-mixture (Một hỗn hợp của hai đồng xu)
Một người chọn một trong hai đồng xu với xác suất bằng nhau, rồi tung mãi mãi đồng xu đã chọn. Đồng xu thứ nhất cho $1$ với xác suất $0.1$, đồng xu thứ hai với xác suất $0.5$. Ta thấy các lần tung mà không thấy sự lựa chọn. Một từ $x^n$ có $k$ chữ số $1$ có xác suất
$$ p(x^n) = \tfrac12 \cdot 0.1^k \, 0.9^{n - k} + \tfrac12 \cdot 2^{-n} . $$ {#eq:aepr-mixture}
Xác suất này chỉ phụ thuộc vào $k$ và $n$. Vậy với mỗi từ $w$ gồm $n$ bit ta có $\mathbb{P}(X_2^{n+1} = w) = p(0w) + p(1w) = p(w0) + p(w1) = p(w)$, và nguồn là nguồn dừng. Mỗi lần tung cho $1$ với xác suất $\frac12 (0.1 + 0.5) = 0.3$.

Nếu đồng xu thứ nhất được chọn, thì $\frac kn \to 0.1$ với xác suất một. Nếu đồng xu thứ hai được chọn, thì $\frac kn \to 0.5$. Vậy tỉ lệ các chữ số $1$ tiến tới $0.1$ hoặc tới $0.5$, mỗi trường hợp với xác suất $\frac12$, và không bao giờ tiến tới $0.3$.

*Số mũ.* Nếu không kể thừa số $\frac12$, thì số hạng thứ nhất trong @eq:aepr-mixture có số mũ tính trên mỗi chữ cái là $\frac kn \log 10 + (1 - \frac kn) \log \frac{10}9$. Số hạng thứ hai có số mũ $1$. Số hạng lớn hơn quyết định, và tổng không vượt quá hai lần số hạng lớn hơn. Vậy $\frac1n \log \frac1{p(x^n)}$ và số nhỏ hơn trong hai số mũ chênh nhau không quá $\frac1n$. Nếu $\frac kn \to 0.1$, thì số mũ thứ nhất tiến tới $h(0.1) = 0.469$, nhỏ hơn $1$. Nếu $\frac kn \to 0.5$, thì số mũ thứ nhất tiến tới $1.737$, lớn hơn $1$. Do đó, với xác suất một,
$$ \frac1n \log \frac1{p(X^n)} \to \begin{cases} 0.469 & \text{nếu đồng xu thứ nhất được chọn,} \\ 1 & \text{nếu đồng xu thứ hai được chọn,} \end{cases} $$ {#eq:aepr-two-limits}
và mỗi giới hạn có xác suất $\frac12$.

*Tốc độ entropy.* Gọi $B$ là sự lựa chọn. Khi đó $H(X^n \mid B) = \frac12 n h(0.1) + \frac12 n$. Quy tắc dây chuyền cho $H(X^n \mid B) \le H(X^n) \le H(X^n \mid B) + H(B)$, và $H(B) = 1$. Chia cho $n$. Tốc độ entropy là $\overline H = \frac12 (0.469 + 1) = 0.734$. Không có dãy riêng lẻ nào có số mũ này.
:::

@fig:aepr-mixture cho thấy một số quỹ đạo. Chúng tách thành hai nhóm, và không quỹ đạo nào tiến về tốc độ entropy.

::: figure fig:aepr-mixture {fig=p5-aepr-mixture width=1.0}
Mười sáu dãy từ hỗn hợp của hai đồng xu $0.1$ và $0.5$. Mỗi đường cho thấy $\frac1n \log \frac1{p(X^n)}$. Các quỹ đạo với đồng xu thứ nhất tiến tới $0.469$, còn các quỹ đạo với đồng xu thứ hai tiến tới $1$ và trông như một đường. Đường nét đứt là tốc độ entropy $0.734$.
:::

Với việc lưu trữ, nguồn này là một tin xấu. Một xác suất lỗi nhỏ hơn $\frac12$ cần khoảng $n$ bit cho $n$ chữ cái, vì danh sách cũng phải dùng được cho đồng xu cân đối. Con số $0.734$ chỉ thích hợp cho độ dài trung bình của một mã, điều mà Chương 5 nghiên cứu.

Điều gì đã hỏng? Một dãy dài của hỗn hợp không cho thấy phân phối của nguồn. Nó cho thấy phân phối của một trong hai phần của nguồn. Với một nguồn không tách ra theo cách này, các tần suất trong một dãy dài tiến tới các xác suất.

::: definition def:aepr-ergodic (Nguồn ergodic) {lean="none: Mathlib có tính ergodic của một ánh xạ, chẳng hạn phép dịch chuyển, nhưng không có dạng này với các tần suất"}
Cho $X_1, X_2, \ldots$ là một nguồn dừng với bảng chữ cái hữu hạn $\mathcal{X}$. Đó là một **nguồn ergodic** nếu với mỗi $k \ge 1$ và mỗi từ $w \in \mathcal{X}^k$, với xác suất một,
$$ \frac1n \bigl\lvert \{ i : 1 \le i \le n, \ X_i^{i+k-1} = w \} \bigr\rvert \to \mathbb{P}(X^k = w) \qquad (n \to \infty) . $$ {#eq:aepr-ergodic}
:::

Ở đây $k$ cố định trong khi $n$ tăng, và các chỗ xuất hiện của $w$ được phép chồng lên nhau. Trong $0111$, từ $11$ xuất hiện hai lần. Hỗn hợp trên không phải là nguồn ergodic: ngay với $k = 1$ và $w = 1$, tần suất tiến tới $0.1$ hoặc $0.5$ chứ không tiến tới $0.3$.

::: proposition prop:aepr-chains-ergodic (Các chữ cái độc lập và các xích) {lean="none: chưa có trong Mathlib"}
Các chữ cái độc lập có cùng phân phối trên $\mathcal{X}$ là một nguồn ergodic. Mỗi xích Markov dừng tối giản trên $\mathcal{X}$ cũng là một nguồn ergodic.
:::

::: proof
Các chữ cái độc lập có phân phối $p$ là một xích với $P(x, y) = p(y)$. Với xác suất một, chúng ở lại trong giá của $p$, và trên giá này mỗi $P(x, y)$ đều dương, nên xích tối giản trên giá. Một từ có một chữ cái nằm ngoài giá có xác suất $0$, và với xác suất một, từ đó không bao giờ xuất hiện. Vậy chỉ cần xét một xích dừng tối giản với phân phối dừng $\pi$.

Cố định $k \ge 1$, và gọi $\mathcal{W}$ là tập các từ $w \in \mathcal{X}^k$ có $P(w_1, w_2) \cdots P(w_{k-1}, w_k) > 0$. Với $k = 1$, tập này là $\mathcal{X}$. Theo @thm:stationary-exists-unique, mọi $\pi(x)$ đều dương, nên $\mathcal{W}$ là tập các từ có $\mathbb{P}(X^k = w) > 0$. Mọi từ khác có xác suất $0$ ở mỗi vị trí, và với xác suất một, chúng không bao giờ xuất hiện.

Các khối $W_i = X_i^{i+k-1}$ lập thành một xích trên $\mathcal{W}$, như các cặp trong chứng minh của @thm:aepr-markov-aep. Xuất phát từ khối $w$, xích này đi đến $w_2 \ldots w_k z$ với xác suất $P(w_k, z)$. Xích này tối giản: để đi từ $w$ đến $w'$, lấy một đường đi của $X$ từ $w_k$ đến $w'_1$, không có bước nào nếu hai chữ cái này bằng nhau, rồi thêm các chữ cái $w'_2, \ldots, w'_k$. Sau chữ cái cuối cùng, khối là $w'$. Xích $(X_i)$ là xích dừng, nên mọi khối có cùng phân phối $\pi_k(w) = \mathbb{P}(X^k = w)$. Đây là một phân phối dừng của xích các khối. Áp dụng @thm:markov-ergodic cho hàm bằng $1$ tại $w$ và bằng $0$ ở những chỗ khác, ta thấy với xác suất một, tần suất của $w$ tiến tới $\pi_k(w)$.
:::

Một xích có chu kỳ vẫn có thể là ergodic theo nghĩa này. Xích luôn đi từ $0$ sang $1$ rồi trở lại, với điểm bắt đầu cân đối, là một ví dụ. Bây giờ xét một xích dừng có hai nhóm trạng thái tách biệt, và xích không bao giờ rời khỏi được nhóm mà nó đang ở. Xích này không ergodic nếu cả hai nhóm có xác suất dương. Đó là một hỗn hợp như @ex:aepr-mixture.

## Định lý tổng quát

Với các nguồn ergodic, tính chất phân hoạch đều đúng mà không cần thêm điều kiện nào. Đây là dạng tổng quát nhất mà ta cần, và ta phát biểu nó mà không chứng minh.

::: theorem thm:aepr-smb (Shannon, McMillan và Breiman) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một nguồn ergodic với bảng chữ cái hữu hạn và tốc độ entropy $\overline H$. Khi đó $\frac1n \log \frac1{p(X^n)} \to \overline H$ với xác suất một.
:::

Ý tưởng gần với những gì ta đã làm. Với một $k$ cố định, hãy so sánh $p(x^n)$ với xác suất của $x^n$ dưới một xích nhớ $k$ chữ cái gần nhất. Với xích này, số mũ là một tổng lấy theo các khối gồm $k + 1$ chữ cái. Theo @eq:aepr-ergodic, số mũ này tiến tới $H(X_{k+1} \mid X^k)$, và giá trị đó gần $\overline H$ khi $k$ lớn. Phần khó là kiểm soát, trên hầu hết mọi quỹ đạo, mối liên hệ giữa hai xác suất đó. Tập N16 về lý thuyết ergodic chứng minh định lý này.

Các sách về lý thuyết ergodic định nghĩa từ “ergodic” theo một cách khác: mỗi biến cố không thay đổi dưới phép dịch chuyển của dãy có xác suất $0$ hoặc $1$. Với các nguồn dừng có bảng chữ cái hữu hạn, hai định nghĩa trùng nhau. Ta cũng phát biểu điều này mà không chứng minh. Trong sách này ta chỉ dùng @eq:aepr-ergodic, và không chứng minh nào dựa vào @thm:aepr-smb.

## Tiếng Anh in

Tiếng Anh có phải là một nguồn dừng ergodic không? Theo nghĩa chính xác thì chắc chắn là không. Nhưng tốc độ entropy của một mô hình dừng của tiếng Anh là một con số có ích, và Shannon đã ước lượng nó vào năm 1951 [@shannon1951]. Ông dùng một bảng chữ cái gồm $27$ ký tự: các chữ cái và dấu cách.

Trước hết ông dùng các bảng tần suất đã in sẵn. Phân phối đều trên $27$ ký tự có $4.76$ bit. Các tần suất của từng chữ cái cho $4.03$ bit. Khi biết một chữ cái đứng trước, ký tự tiếp theo có $3.32$ bit, và khi biết hai chữ cái đứng trước, ký tự đó có $3.1$ bit. Đây là các số $H(X_n \mid X^{n-1})$ với $n = 1, 2, 3$. Không có sẵn các bảng cho những khối dài hơn.

Sau đó ông để một người đoán. Người này thấy văn bản cho đến một chỗ nào đó và đoán ký tự tiếp theo, hết lần này đến lần khác, cho đến khi đoán đúng. Với một người có cùng thói quen, các số lần đoán chứa cùng một thông tin như văn bản. Từ các tần suất của $1, 2, 3, \ldots$ lần đoán, Shannon tính các cận cho entropy của ký tự tiếp theo. Khi đã biết $100$ ký tự, các cận là $0.6$ và $1.3$ bit. Ông viết rằng tốc độ entropy của tiếng Anh văn chương thông thường vào cỡ một bit cho mỗi chữ cái.

Vậy một văn bản gồm một triệu ký tự, tốn $4.76$ triệu bit nếu được ghi như một danh sách các ký tự tùy ý, chứa khoảng một triệu bit. Chương 6 cho thấy cách một chương trình tiến gần đến một con số như vậy mà không cần hiểu biết gì về ngôn ngữ.

::: check chk:aepr-ergodic
1. Nguồn của @ex:aepr-two-extremes lặp lại một bit cân đối mãi mãi. Nguồn này có ergodic không? Dãy $\frac1n \log \frac1{p(X^n)}$ có hội tụ tới tốc độ entropy không?
2. Cho $X_1$ có phân phối đều trên $\{0, 1\}$ và $X_{i+1} = 1 - X_i$. Kiểm tra @eq:aepr-ergodic với $w = 0$ và với $w = 01$.
3. Hai giới hạn là gì, và xác suất của chúng là bao nhiêu, với một hỗn hợp lấy đồng xu $0.1$ với xác suất $\frac14$ và đồng xu $0.9$ với xác suất $\frac34$?
:::
