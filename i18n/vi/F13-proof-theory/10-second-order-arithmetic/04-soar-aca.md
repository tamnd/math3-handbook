---
title: "Tiên đề nội hàm số học"
source: content/F13-proof-theory/10-second-order-arithmetic/04-soar-aca.md
source_hash: "70dfa98d"
translator: agent
reviewed_by: ""
---

Tập $K$ được định nghĩa bằng một công thức có một lượng từ: có một lần chạy kết thúc sau $t$ bước. Lý thuyết $\mathsf{RCA}_0$ không cho ta tập này. Ta được gì nếu cho phép những công thức như vậy trong tiên đề nội hàm? Và đó có phải là điều mà định lý về các dãy không giảm cần đến không?

## Lý thuyết

::: definition def:soar-aca (Lý thuyết ACA₀) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
**Tiên đề nội hàm số học** là lược đồ
$$ \exists X \, \forall n \, \bigl( n \in X \leftrightarrow A(n) \bigr) $$
cho mọi công thức số học $A(n)$, tức là công thức không có lượng từ trên các tập hợp, mà trong đó $X$ không tự do. Các tham số cho số và cho tập hợp là được phép. Lý thuyết $\mathsf{ACA}_0$ là $\mathsf{RCA}_0$ cùng với lược đồ này.
:::

Trong $\mathsf{ACA}_0$, ta có phép quy nạp cho mỗi công thức số học $A(n)$: hãy lập tập $X$ gồm mọi $n$ với $A(n)$, rồi dùng quy nạp cho công thức $n \in X$. Vậy toàn bộ Chương 8 cho các lý thuyết $\mathsf{I}\Sigma_n$ đúng ở đây, chẳng hạn lược đồ thu thập (@thm:frag-collection), và ở đây các tham số cũng có thể là tập hợp.

Một ω-mô hình $\mathcal{S}$ của $\mathsf{ACA}_0$ là một iđêan Turing chứa [[turing-jump|bước nhảy]] $X'$ của mỗi phần tử $X$ của nó, vì bước nhảy được định nghĩa bằng một công thức $\Sigma^0_1$ với tham số $X$. Nói riêng, iđêan ấy chứa $\emptyset'$ và $K$. Họ các tập tính được không phải là một mô hình như vậy.

::: example ex:soar-range-of-f (Tập giá trị của một hàm)
Cho $f$ là một hàm. *Tập giá trị* của nó là tập $\{ n : \exists j \; f(j) = n \}$. Công thức này là $\Sigma^0_1$, nên $\mathsf{ACA}_0$ cho ta tập giá trị. Trong $\mathsf{RCA}_0$, ta sẽ cần một công thức $\Pi^0_1$ cho cùng tập ấy, và không có lý do gì để một công thức như vậy tồn tại. Nếu ta tìm $n$ trong dãy $f(0), f(1), f(2), \dots$ và chưa thấy nó, ta không biết liệu nó còn đến sau hay không.

Các chương trình của @ex:soar-eight-programs cho ta một hàm có khó khăn này. Hãy liệt kê các chương trình theo thứ tự mà chúng dừng: $f(0) = 2$, $f(1) = 0$, $f(2) = 5$, $f(3) = 3$. Về sau, không chương trình nào khác của bảng dừng. Để có một danh sách vô hạn, ta viết tiếp với $f(j) = 2j$ khi $j \ge 4$. Hàm này là một *đơn ánh*: nó không nhận giá trị nào hai lần.
:::

## Từ tập giá trị trở về tiên đề nội hàm

Các hàm thuộc loại của ví dụ này trông có vẻ đặc biệt. Nhưng nếu mỗi hàm như vậy có một tập giá trị thì *toàn bộ* lược đồ tiên đề nội hàm số học được suy ra.

::: lemma lem:soar-range (Các tập giá trị cho ta ACA₀) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Lý thuyết $\mathsf{RCA}_0$ cùng với tiên đề “mỗi đơn ánh có một tập giá trị” chứng minh mọi tiên đề của $\mathsf{ACA}_0$.
:::

::: proof
Ta làm việc trong $\mathsf{RCA}_0$ cùng với tiên đề này.

1. *Tiên đề nội hàm cho các công thức $\Sigma^0_1$.* Cho $A(n)$ là $\exists m \, \theta(n, m)$ với một $\theta$ bị chặn (với nhiều biến, một cận chung $m$ là đủ). Đặt
$$ f(j) = \begin{cases} 2n + 1 & \text{nếu } j \text{ mã hóa cặp } (n, m) \text{ và } m \text{ là số nhỏ nhất với } \theta(n, m) , \\ 2j & \text{trong trường hợp còn lại.} \end{cases} $$
Điều kiện này là một công thức bị chặn, nên hàm $f$ tồn tại. Nó là một đơn ánh. Một giá trị chẵn $2j$ chỉ đến từ $j$. Một giá trị lẻ $2n + 1$ chỉ đến từ mã của $(n, m)$ với $m$ nhỏ nhất. Gọi $R$ là tập giá trị của $f$. Nếu $A(n)$ đúng thì có một $m$ nhỏ nhất với $\theta(n, m)$, và do đó $2n + 1 \in R$. Nếu $2n + 1 \in R$ thì $A(n)$ đúng. Vậy $\{ n : A(n) \} = \{ n : 2n + 1 \in R \}$, và tập này tồn tại theo tiên đề nội hàm $\Delta^0_1$ với tham số $R$.

2. *Tiên đề nội hàm cho mọi công thức số học.* Hãy viết công thức với tất cả các lượng từ ở phía trước, kể cả các lượng từ bị chặn. Việc này chỉ dùng các quy tắc của logic, không dùng lược đồ thu thập, và để lại một công thức không có lượng từ ở phía sau chúng. Các lượng từ cùng một loại đứng cạnh nhau tạo thành một khối. Vậy chỉ cần xét $\exists \vec{y}_1 \, \forall \vec{y}_2 \, \exists \vec{y}_3 \dots \theta$ với $k$ khối và $\theta$ không có lượng từ. Nếu một công thức bắt đầu bằng $\forall$, ta lấy phần bù của tập ứng với phủ định của nó. Ta dùng quy nạp theo $k$. Phép quy nạp này là của ta. Nó diễn ra ở bên ngoài lý thuyết, và với mỗi $k$ nó cho ta một chứng minh khác trong lý thuyết. Trường hợp $k = 1$ là bước 1. Cho $A(n)$ là $\exists \vec{y} \, B(n, \vec{y})$, trong đó $B$ bắt đầu bằng $\forall$ và có $k$ khối. Theo giả thiết quy nạp cho công thức $\neg B$, tập $Y$ gồm các mã của mọi $(n, \vec{y})$ với $\neg B(n, \vec{y})$ tồn tại. Vậy $A(n)$ tương đương với $\exists \vec{y} \; (n, \vec{y}) \notin Y$. Đây là một công thức $\Sigma^0_1$ với tham số $Y$, và ta áp dụng được bước 1.
:::

Bước 2 là điển hình cho $\mathsf{ACA}_0$. Một lượng từ mạnh không kém gì nhiều lượng từ, vì kết quả của một bước là một tập hợp, và một tập hợp có thể là một tham số trong bước kế tiếp.

## Bốn mệnh đề có cùng độ mạnh

Một *cây* là một tập $T$ gồm các dãy hữu hạn các số, chứa mỗi đoạn đầu của mỗi phần tử của nó. Các phần tử là các *nút* của cây, và các nút $\sigma n$, có thêm một số $n$ ở cuối, là các *con* của $\sigma$. Một *đường đi* của $T$ là một hàm $P$ sao cho $P(0), \dots, P(k - 1)$ là một nút với mỗi $k$. [[konig-lemma|Bổ đề König]] đã được chứng minh trong F2 cho các cây 0-1 (@thm:psc-konig). Ở đây một nút có thể có một số hữu hạn con tùy ý.

::: theorem thm:soar-aca (Bốn mệnh đề tương đương) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Trên $\mathsf{RCA}_0$, các mệnh đề sau tương đương.

1. Lý thuyết $\mathsf{ACA}_0$.
2. Mỗi đơn ánh có một tập giá trị.
3. Mỗi dãy số thực $x_0 \le x_1 \le x_2 \le \dots$ có một cận trên thì có giới hạn.
4. Mỗi cây vô hạn mà trong đó mỗi nút chỉ có hữu hạn con thì có một đường đi.
:::

“Tương đương trên $\mathsf{RCA}_0$” có nghĩa là: nếu ta thêm một trong bốn mệnh đề vào $\mathsf{RCA}_0$ thì ta chứng minh được ba mệnh đề còn lại. Hãy xem 1 như một lược đồ tiên đề, và xem 2, 3, 4 mỗi mệnh đề như một câu. @fig:soar-aca cho thấy kế hoạch. Mọi mũi tên đều đi qua 1 và 2.

::: figure fig:soar-aca {fig=f13-soar-aca width=0.9}
Kế hoạch của chứng minh. Từ tiên đề nội hàm số học, ta chứng minh ba định lý. Từ mỗi định lý trong hai định lý ở bên phải, ta lấy lại được tập giá trị của một đơn ánh cho trước, và từ các tập giá trị, ta lấy lại được tiên đề nội hàm. Các số ở các mũi tên là các bước của chứng minh.
:::

::: proof
Mỗi bước diễn ra trong $\mathsf{RCA}_0$ cùng với mệnh đề ở điểm đầu của mũi tên.

*Bước 1, từ 1 đến 2.* Tập giá trị được định nghĩa bằng công thức $\Sigma^0_1$ là $\exists j \, f(j) = n$.

*Bước 2, từ 2 đến 1.* Đây là @lem:soar-range.

*Bước 3, từ 1 đến 3.* Cho $b$ là một cận trên hữu tỉ của mọi $x_k$. Với mỗi $n$, hãy xét các số nguyên $i$ sao cho $i \cdot 2^{-n - 1} < x_k$ với một $k$ nào đó. Có những số nguyên như vậy, và chúng bị chặn trên, vì $i \cdot 2^{-n - 1} < b$. Theo quy nạp cho các công thức số học, trong đó có một số lớn nhất, gọi là $i(n)$. Hàm $n \mapsto i(n)$ có một định nghĩa số học, nên nó tồn tại. Đặt $q_n = i(n) \cdot 2^{-n - 1}$. Khi đó
$$ q_n < x_k \; \text{ với ít nhất một } k , \qquad \text{và} \qquad x_k \le q_n + 2^{-n - 1} \; \text{ với mọi } k . $$ {#eq:soar-limit-steps}
Cho $n \le m$, và lấy $k$ đủ lớn để $x_k$ vượt qua cả $q_n$ lẫn $q_m$. Khi đó $q_n < x_k \le q_m + 2^{-m - 1}$ và $q_m < x_k \le q_n + 2^{-n - 1}$. Vậy $|q_n - q_m| < 2^{-n - 1}$. Điều này làm cho $q$ là một số thực $x$, với $|x - q_n| \le 2^{-n - 1}$. Theo @eq:soar-limit-steps, ta có $|x_k - q_n| \le 2^{-n - 1}$ ngay khi $x_k > q_n$. Vậy $|x - x_k| \le 2^{-n}$ kể từ một $k$ nào đó trở đi. Do đó $x$ là giới hạn.

*Bước 4, từ 3 đến 2.* Cho $f$ là một đơn ánh. Như trong @sec:soar-opening, ta cộng thêm một số nhỏ cho mỗi giá trị:
$$ c_k = \sum_{i \le k} 2^{-f(i) - 1} . $$
Các tổng này tồn tại theo @lem:soar-recursion, và chúng không giảm. Chúng có cận trên là 1. Để thấy điều này, hãy cố định $k$, và từ tổng $c_k$ chỉ lấy các số hạng với $f(i) \le j$. Bằng quy nạp theo $j$, tổng của chúng nhiều nhất là $2^{-1} + 2^{-2} + \dots + 2^{-j - 1} < 1$. Trong mỗi bước, có nhiều nhất một số hạng mới, vì $f$ nhận giá trị $j + 1$ nhiều nhất một lần. (Ta so sánh hai tổng hữu hạn, và đây là một công thức $\Delta^0_1$.) Với giá trị lớn nhất $j$ trong các số $f(0), \dots, f(k)$, ta được $c_k < 1$.

Gọi $c$ là giới hạn, khi đó $c_k \le c$ với mọi $k$. Ta khẳng định rằng $n$ thuộc tập giá trị của $f$ khi và chỉ khi
$$ \forall k \, \bigl( c - c_k < 2^{-n - 1} \rightarrow \exists i \le k \; f(i) = n \bigr) . $$ {#eq:soar-range-from-limit}
Trước hết giả sử $n = f(i)$, và $i > k$. Khi đó $c - c_k \ge c_i - c_k \ge 2^{-n - 1}$. Vậy nếu $c - c_k < 2^{-n - 1}$ thì $i \le k$. Bây giờ giả sử @eq:soar-range-from-limit đúng. Vì $c$ là giới hạn, có một $k$ với $c - c_k < 2^{-n - 1}$, và do đó có một $i \le k$ với $f(i) = n$.

Trong @eq:soar-range-from-limit, phép so sánh $c < c_k + 2^{-n - 1}$ là $\Sigma^0_1$ (@def:soar-real). Nó đứng ở vế trái của một phép kéo theo, nên cả công thức là $\Pi^0_1$, với các tham số $c$ và $f$. Định nghĩa của tập giá trị là $\Sigma^0_1$. Vậy tiên đề nội hàm $\Delta^0_1$ cho ta tập giá trị.

*Bước 5, từ 1 đến 4.* Cho $T$ là một cây như vậy. Tập
$$ E = \{ \sigma \in T : \text{có vô hạn nút của } T \text{ mở rộng } \sigma \} $$
có một định nghĩa số học, nên nó tồn tại. Dãy rỗng thuộc $E$. Ta khẳng định rằng mỗi $\sigma \in E$ có một con thuộc $E$. Giả sử không phải vậy. Khi đó $\sigma$ chỉ có hữu hạn con, và mỗi con chỉ có hữu hạn mở rộng trong $T$. Theo lược đồ thu thập, có một cận chung cho mã của tất cả các mở rộng này. Vậy $\sigma$ có hữu hạn mở rộng, mâu thuẫn. Bây giờ hãy bắt đầu với dãy rỗng, và từ mỗi $\sigma \in E$ đi đến con đầu tiên của nó thuộc $E$. Theo @lem:soar-recursion, cách này cho ta một đường đi.

*Bước 6, từ 4 đến 2.* Cho $f$ là một đơn ánh. Ta dựng một cây có đường đi là một cái bảng: ở vị trí $n$, bảng nói $n$ có phải là một giá trị của $f$ hay không, và ở đâu. Cho $T$ là tập các dãy hữu hạn $\tau$ sao cho

- với mọi $m$ và $n$ nhỏ hơn độ dài của $\tau$: $f(m) = n$ khi và chỉ khi $\tau(n) = m + 1$;
- với mỗi $n$ nhỏ hơn độ dài của $\tau$: nếu $\tau(n) > 0$ thì $f(\tau(n) - 1) = n$.

Vậy $\tau(n) = 0$ có nghĩa là “$n$ không nằm trong số các giá trị đầu tiên của $f$”. Tập $T$ được cho bởi một công thức bị chặn, và cùng với $\tau$, nó chứa mỗi đoạn đầu của dãy này, vì khi đó có ít số $m$ và $n$ phải thử hơn. Một nút có độ dài $n$ có nhiều nhất hai con: $\tau(n)$ là 0 hoặc là $m + 1$ với $f(m) = n$, và có nhiều nhất một $m$ như vậy.

*Cây $T$ vô hạn.* Cho trước $k$. Theo @lem:soar-bounded-sets, tập các $n < k$ thuộc tập giá trị của $f$ tồn tại. Theo @lem:frag-coding, có một dãy $\tau$ có độ dài $k$ với $\tau(n) = m + 1$ và $f(m) = n$ đối với các số $n$ này, và $\tau(n) = 0$ đối với các số $n < k$ còn lại. Đó là một nút.

Cho $P$ là một đường đi. Nếu $P(n) > 0$ thì $n$ thuộc tập giá trị. Nếu $n = f(m)$, hãy xét nút của đường đi có độ dài lớn hơn $m$ và $n$. Nút ấy nói rằng $P(n) = m + 1 > 0$. Vậy tập giá trị của $f$ là $\{ n : P(n) > 0 \}$, và nó tồn tại.
:::

::: example ex:soar-back-and-forth (Từ hàm đến giới hạn và ngược lại)
Lấy $f$ của @ex:soar-range-of-f, với các giá trị 2, 0, 5, 3 rồi 8, 10, 12 và cứ thế tiếp tục. Các tổng đầu tiên là
$$ c_0 = \tfrac{1}{8} , \quad c_1 = \tfrac{5}{8} , \quad c_2 = \tfrac{41}{64} , \quad c_3 = \tfrac{45}{64} , \qquad \text{và giới hạn là} \quad c = \tfrac{45}{64} + \tfrac{1}{384} = \tfrac{271}{384} . $$
Bây giờ hãy quên $f(4), f(5), \dots$ và chỉ dùng $c$. Số 4 có phải là một giá trị không? Ta cần một $k$ với $c - c_k < 2^{-5}$. Với $k = 3$, hiệu ấy là $\frac{1}{384}$. Các giá trị cho đến $f(3)$ là 2, 0, 5, 3. Vậy 4 không phải là một giá trị, bây giờ cũng như về sau. Số 1 có phải là một giá trị không? Ở đây $k = 1$ là đủ: $c - c_1 = \frac{31}{384} < \frac{1}{4}$, và 1 không nằm trong hai số 2 và 0.

Trong cây của bước 6, đường đi bắt đầu bằng $2, 0, 1, 4, 0, 3$. Nó nói: 0 là giá trị $f(1)$, 1 không phải là giá trị, 2 là giá trị $f(0)$, 3 là giá trị $f(3)$, 4 không phải là giá trị, 5 là giá trị $f(2)$. Dãy $0$ có độ dài 1 cũng là một nút. Nó khẳng định rằng 0 không phải là giá trị, và phép thử chỉ nhìn vào $f(0)$. Ở độ dài 2, phép thử thấy $f(1) = 0$, nên nút này không có con.
:::

Cây của bước 6 có nhiều nhất hai con ở mỗi nút. Vì sao nó lại mạnh như vậy, trong khi các cây 0-1 của mục tiếp theo yếu hơn? Trong một cây 0-1, ta biết rằng các con của $\sigma$ nằm trong hai dãy $\sigma 0$ và $\sigma 1$. Trong bước 6, ta chỉ biết rằng một con $\sigma (m + 1)$, nếu có, là con duy nhất thuộc loại này. Không chương trình nào tìm được một cận cho $m$. Cái cận còn thiếu ấy là nơi tập giá trị của $f$ ẩn náu.

## Toán học đảo ngược

Trong một giáo trình nhập môn, ta chứng minh một định lý từ các tiên đề. Ở đây ta còn chứng minh một *tiên đề* từ một định lý, trên một lý thuyết nền yếu. Việc nghiên cứu những sự tương đương như vậy được gọi là **toán học đảo ngược**. H. Friedman khởi đầu nó trong những năm 1970 [@friedman1975], và cuốn sách của Simpson là tài liệu chuẩn [@simpson2009].

Lý thuyết nền phải yếu. Trên một lý thuyết chứng minh cả bốn mệnh đề, chúng tương đương vì một lý do tầm thường. Trên $\mathsf{RCA}_0$, định lý trên cho ta thông tin: một chứng minh của định lý về các dãy không giảm không thể chỉ dùng những gì yếu hơn tiên đề nội hàm số học. Mỗi lý thuyết chứa $\mathsf{RCA}_0$ và chứng minh định lý về các dãy không giảm cũng chứng minh mọi tiên đề của $\mathsf{ACA}_0$.

::: check chk:soar-aca

1. Trong @ex:soar-back-and-forth, số $k$ nào cho thấy rằng 6 không phải là một giá trị của $f$? (Dùng $c - c_3 = \frac{1}{384}$.)
2. Bước 4 dùng ở đâu việc $f$ là một đơn ánh?
3. Trong bước 5, phần nào không làm được trong $\mathsf{RCA}_0$?
4. Lý thuyết $\mathsf{ACA}_0$ có lược đồ cho vô hạn công thức, còn mệnh đề 2 là một câu. Điều này kéo theo điều gì cho các tiên đề của $\mathsf{ACA}_0$?
:::
