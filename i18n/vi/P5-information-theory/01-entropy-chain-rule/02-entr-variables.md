---
title: "Bảng chữ cái, phân phối và từ"
source: content/P5-information-theory/01-entropy-chain-rule/02-entr-variables.md
source_hash: "7e6a9e8e"
translator: agent
reviewed_by: ""
---

Kết quả của một cuộc đua là một con ngựa ngẫu nhiên, và một con ngựa không phải là một số. Trong P1 một biến ngẫu nhiên nhận giá trị thực. Lý thuyết thông tin nói về các chữ cái, các từ, các màu và các con ngựa, và entropy chỉ phụ thuộc vào các xác suất. Mục này cố định các từ ngữ cho cả cuốn sách.

::: definition def:entr-law (Bảng chữ cái, phân phối, giá) {lean="none: Mathlib có sẵn khái niệm này dưới tên hàm khối xác suất"}
Một bảng chữ cái là một tập hữu hạn không rỗng $\mathcal{X}$, và các phần tử của tập này là các chữ cái. Một phân phối trên $\mathcal{X}$ là một hàm $p : \mathcal{X} \to [0, 1]$ với $\sum_{x \in \mathcal{X}} p(x) = 1$. Giá của $p$ là tập các chữ cái $x$ với $p(x) > 0$. Một biến ngẫu nhiên $X$ nhận giá trị trong $\mathcal{X}$ có phân phối $p_X(x) = \mathbb{P}(X = x)$.
:::

Ta viết $|\mathcal{X}|$ cho số chữ cái. Phân phối đều cho mỗi chữ cái xác suất $1/|\mathcal{X}|$. Khi đã rõ ta nói về biến nào, ta viết $p(x)$ thay cho $p_X(x)$ và $p(y)$ thay cho $p_Y(y)$.

Cách nói này khớp với P1. Hãy đánh số các chữ cái bằng một ánh xạ đơn ánh $\nu : \mathcal{X} \to \{1, \ldots, |\mathcal{X}|\}$. Khi đó $\nu(X)$ là một biến ngẫu nhiên rời rạc như trong @def:rv-discrete, và hàm khối xác suất của nó nhận giá trị $p_X(x)$ tại điểm $\nu(x)$. Biến cố $\{X = x\}$ chính là biến cố $\{\nu(X) = \nu(x)\}$, nên không điều gì ta nói về các biến cố phụ thuộc vào cách đánh số. Theo cách đó, mỗi kết quả của P1 về các biến rời rạc cũng đúng với các biến nhận giá trị là chữ cái.

Một số ví dụ cần một bảng chữ cái vô hạn, chẳng hạn số lần tung cho đến mặt ngửa đầu tiên. Mỗi lần như vậy ta sẽ nói rõ: một bảng chữ cái đếm được là một tập hữu hạn hoặc vô hạn đếm được, và các định nghĩa giữ nguyên. Khi đó ta luôn dùng hai kết quả. Một chuỗi có các số hạng không âm có tổng trong $[0, \infty]$ (@prop:ser-nonneg-bounded), và tổng này không phụ thuộc vào thứ tự của các số hạng. Ta cũng có thể cộng các số hạng theo nhóm, trước hết trong mỗi nhóm rồi theo các nhóm. Mỗi cách đều cho cận trên đúng của cùng các tổng hữu hạn, như trong @sec:exp-discrete.

## Các cặp

Một cặp $(X, Y)$ gồm hai biến là một biến nhận giá trị trong tích $\mathcal{X} \times \mathcal{Y}$. Phân phối $p(x, y) = \mathbb{P}(X = x, Y = y)$ của nó là phân phối đồng thời. Các phân phối của $X$ và $Y$ là các tổng theo hàng và theo cột của phân phối này, $p(x) = \sum_y p(x, y)$ và $p(y) = \sum_x p(x, y)$, như trong @prop:jd-marginal-pmf. Với mỗi $x$ có $p(x) > 0$, phân phối có điều kiện của $Y$ khi biết $X = x$ là $p(y \mid x) = p(x, y)/p(x)$. Đây là một phân phối trên $\mathcal{Y}$. Với $p(x) = 0$ ta không định nghĩa phân phối này, và không công thức nào của cuốn sách dùng đến nó trong trường hợp đó. Các biến $X$ và $Y$ độc lập khi và chỉ khi $p(x, y) = p(x) p(y)$ với mọi $x$ và $y$. Đây chính là @def:independent-random-variables: hãy cộng các tích theo các chữ cái trong hai tập cho trước.

::: example ex:entr-table (Bảng của chương này)
Cho $X$ nhận các giá trị $a$ và $b$, và $Y$ nhận các giá trị 1, 2 và 3, với phân phối đồng thời

| | $Y = 1$ | $Y = 2$ | $Y = 3$ | $p(x)$ |
| --- | --- | --- | --- | --- |
| $X = a$ | 0.3 | 0.1 | 0.1 | 0.5 |
| $X = b$ | 0.05 | 0.25 | 0.2 | 0.5 |
| $p(y)$ | 0.35 | 0.35 | 0.3 | 1 |

Khi biết $Y = 1$, chữ cái $a$ có xác suất $0.3/0.35 = \frac67$. Khi biết $Y = 2$, chữ cái này có xác suất $0.1/0.35 = \frac27$, và khi biết $Y = 3$, xác suất ấy là $0.1/0.3 = \frac13$. Hai biến không độc lập: ta có $p(a, 1) = 0.3$, nhưng $p(a) p(1) = 0.175$.
:::

Một hàm $f : \mathcal{X} \to \mathcal{Z}$ tạo ra một biến mới $f(X)$, với phân phối $p_{f(X)}(z) = \sum_{x : f(x) = z} p(x)$. Với một hàm thực $g$, trung bình là $\mathbb{E}[g(X)] = \sum_x p(x) g(x)$ (@thm:lotus). Nếu $g$ không có giá trị hữu hạn ở ngoài giá, thì tổng chỉ lấy trên giá. Biến $X$ nằm trong giá của nó với xác suất 1, nên việc này không làm thay đổi trung bình nào.

## Các từ

Một từ có độ dài $n$ là một danh sách $x_1 x_2 \ldots x_n$ các chữ cái. Ta viết $x^n$ cho từ này, và $x_i^j$ cho phần $x_i x_{i+1} \ldots x_j$. Tương tự, $X^n$ là từ ngẫu nhiên $X_1 X_2 \ldots X_n$, và đó là một biến nhận giá trị trong bảng chữ cái $\mathcal{X}^n$. Từ $x^0$ là từ rỗng. Hãy đọc $x^{i-1}$ là “quá khứ của vị trí $i$”.

Nếu $p(x^n) > 0$, thì mỗi phần của từ cũng có xác suất dương, và định nghĩa của phân phối có điều kiện cho ta, từng bước một,
$$ p(x^n) = p(x_1) \, p(x_2 \mid x_1) \, p(x_3 \mid x_1 x_2) \cdots p(x_n \mid x^{n-1}) = \prod_{i=1}^{n} p(x_i \mid x^{i-1}) . $$ {#eq:entr-word}
Thừa số ứng với $i = 1$ là $p(x_1)$, vì quá khứ rỗng không nói lên điều gì. Nếu các $X_i$ là các bản sao độc lập của $X$, thì $p(x^n) = p(x_1) p(x_2) \cdots p(x_n)$.

::: example ex:entr-word (Xác suất của một từ)
Cho các chữ cái độc lập với $p(a) = \frac23$ và $p(b) = \frac13$. Từ $aab$ có xác suất $\frac23 \cdot \frac23 \cdot \frac13 = \frac4{27}$, và các từ $aba$ và $baa$ cũng vậy. Trong các từ có cùng độ dài, xác suất của một từ chỉ phụ thuộc vào số chữ cái $b$ trong từ đó.
:::

::: check chk:entr-variables
1. Trong @ex:entr-table, tính phân phối có điều kiện của $Y$ khi biết $X = a$.
2. Cho $\mathcal{X}$ chỉ có một chữ cái. Các phân phối trên $\mathcal{X}$ là gì? Một biến như vậy có độc lập với mỗi biến khác không?
3. Vì sao @eq:entr-word cần điều kiện $p(x^n) > 0$?
:::
