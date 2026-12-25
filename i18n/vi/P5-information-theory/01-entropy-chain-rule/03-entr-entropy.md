---
title: "Entropy"
source: content/P5-information-theory/01-entropy-chain-rule/03-entr-entropy.md
source_hash: "2a082a42"
translator: agent
reviewed_by: ""
---

Bạn bất ngờ đến mức nào khi một chữ cái $x$ xuất hiện? Một chữ cái chắc chắn xuất hiện không gây bất ngờ. Một chữ cái có xác suất $\frac12$ gây bất ngờ như một lần tung đồng xu, còn một chữ cái có xác suất $\frac1{64}$ gây bất ngờ như sáu lần tung đều khớp với dự đoán của bạn. Số $\log(1/p(x))$ nói lên điều này với mỗi xác suất. Entropy là trung bình của số đó.

::: definition def:entr-entropy (Entropy) {lean="none: Mathlib có số hạng của tổng này với lôgarit tự nhiên, và không có tên cho tổng"}
Cho $X$ là một biến ngẫu nhiên nhận giá trị trong một bảng chữ cái hữu hạn hoặc đếm được và có phân phối $p$. **Entropy Shannon** của $X$, hay của $p$, là
$$ H(X) = H(p) = \sum_{x : p(x) > 0} p(x) \log \frac1{p(x)} . $$
:::

Mỗi số hạng ít nhất là 0, vì $p(x) \le 1$. Vậy tổng có một giá trị trong $[0, \infty]$, dù ta cộng theo thứ tự nào. Với một bảng chữ cái hữu hạn, tổng là hữu hạn. Các chữ cái ở ngoài giá không đóng góp gì, và ta viết điều này thành quy tắc $0 \log 0 = 0$. Quy tắc này khớp với hàm $t \log(1/t)$. Vì $\ln s \le s - 1 < s$ với $s > 0$ (@prop:log-rules), nên với $0 < t \le 1$ và $s = 1/\sqrt t$ ta có
$$ 0 \le t \ln \frac1t = 2 t \ln \frac1{\sqrt t} \le 2 \sqrt t . $$ {#eq:entr-small}
Vậy $t \log(1/t)$ dần tới 0 khi $t \to 0$, và khi lấy giá trị 0 tại 0, đây là một hàm liên tục trên $[0, 1]$.

Entropy là một trung bình: $H(X) = \mathbb{E}\big[\log(1/p(X))\big]$, trong đó $p(X)$ là xác suất của chữ cái xuất hiện. Entropy chỉ phụ thuộc vào các xác suất. Nếu bạn đặt tên mới cho các chữ cái, thì entropy giữ nguyên.

Đơn vị là **bit thông tin**: entropy của một lần tung đồng xu cân đối là $\frac12 \log 2 + \frac12 \log 2 = 1$. Một chữ cái 0 hoặc 1 trong máy tính cũng được gọi là một bit. Entropy của chữ cái đó chỉ bằng một bit khi hai giá trị có xác suất bằng nhau. Với một cơ số khác, chỉ có đơn vị thay đổi, vì $\log t = \log e \cdot \ln t$.

@fig:entr-surprise cho thấy các số hạng của tổng.

::: figure fig:entr-surprise {fig=p5-entr-surprise width=0.9}
Độ bất ngờ $\log(1/p)$ của một chữ cái có xác suất $p$. Một chữ cái đóng góp vào entropy diện tích hình chữ nhật của nó. Với $p = \frac18$ diện tích là $\frac38$, với $p = \frac12$ diện tích là $\frac12$, và với $p = 0.9$ diện tích chỉ là 0.137.
:::

Trong chương trình, định nghĩa này là một vòng lặp.

```go file=examples/P5/entropy/entropy.go region=entropy
// H is the entropy of the law p in bits. A letter with chance 0 adds nothing.
func H(p []float64) float64 {
    sum := 0.0
    for _, px := range p {
        if px > 0 {
            sum += px * math.Log2(1/px)
        }
    }
    return sum
}
```

## Ví dụ

Với hai chữ cái có các xác suất $p$ và $1 - p$, entropy là một hàm của số $p$. Đó là hàm entropy nhị phân
$$ h(p) = p \log \frac1p + (1 - p) \log \frac1{1 - p} , \qquad 0 \le p \le 1 . $$
Khi đó $h(0) = h(1) = 0$ và $h(\frac12) = 1$, và $h(1 - p) = h(p)$. @fig:entr-binary cho thấy đồ thị. Một đồng xu ra mặt ngửa trung bình một lần trong mười lần tung có entropy $h(0.1) = 0.469$. Gần 0 đồ thị rất dốc. Một bóng đèn hỏng với xác suất 0.01 có entropy 0.081, lớn gấp tám lần bản thân xác suất đó.

::: figure fig:entr-binary {fig=p5-entr-binary width=0.8}
Hàm entropy nhị phân. Các giá trị được đánh dấu là $h(0.1) = 0.469$, $h(0.2) = 0.722$ và $h(0.5) = 1$. Đồ thị đối xứng qua đường thẳng đứng tại $\frac12$, và các tiếp tuyến tại hai đầu là thẳng đứng.
:::

::: example ex:entr-dice (Hai con xúc xắc)
Gieo hai con xúc xắc cân đối, và gọi $S$ là tổng. Biến $S$ nhận các giá trị từ 2 đến 12 với các xác suất $\frac1{36}, \frac2{36}, \ldots, \frac6{36}, \ldots, \frac1{36}$. Entropy là $H(S) = 3.274$ bit. Nếu mười một giá trị của tổng có xác suất bằng nhau, thì entropy sẽ là $\log 11 = 3.459$ bit. Bản thân hai con xúc xắc là một biến có phân phối đều trên 36 cặp, với entropy $\log 36 = 5.170$. Tổng quên mất con xúc xắc nào cho kết quả nào, và điều này làm mất 1.896 bit.
:::

::: example ex:entr-first-success (Mặt ngửa đầu tiên)
Tung một đồng xu cân đối cho đến mặt ngửa đầu tiên, và gọi $T$ là số lần tung. Khi đó $\mathbb{P}(T = k) = 2^{-k}$ với $k = 1, 2, \ldots$, tức là phân phối hình học của @def:geometric với tham số $\frac12$. Vậy
$$ H(T) = \sum_{k=1}^{\infty} 2^{-k} \log 2^k = \sum_{k=1}^{\infty} k \, 2^{-k} = \mathbb{E}[T] = 2 . $$
Bảng chữ cái là vô hạn, và entropy bằng 2 bit. Bạn có thể biết giá trị của $T$ bằng các câu hỏi “đó có phải là 1 không?”, “đó có phải là 2 không?”, và cứ thế tiếp tục. Cách này cần $T$ câu hỏi, tức là trung bình 2 câu.
:::

::: example ex:entr-copies (Các bản sao độc lập)
Cho $H(X)$ hữu hạn, và cho $X_1, \ldots, X_n$ là các bản sao độc lập của $X$. Khi đó $p(X^n) = p(X_1) \cdots p(X_n)$, nên $\log(1/p(X^n))$ là tổng của các số $\log(1/p(X_i))$. Lấy trung bình, theo tính tuyến tính (@thm:linearity-expectation) ta được $H(X^n) = n H(X)$. Một từ gồm 1000 lần tung một đồng xu ra mặt ngửa với xác suất 0.1 có entropy 469 bit.
:::

## Bất đẳng thức Gibbs

Bạn nghĩ rằng các chữ cái có các xác suất $q(x)$, nhưng các xác suất đúng là $p(x)$. Khi đó độ bất ngờ của bạn khi gặp $x$ là $\log(1/q(x))$, và trung bình của nó là $\sum p(x) \log(1/q(x))$. Một niềm tin sai làm cho độ bất ngờ trung bình lớn hơn. Nhiều bất đẳng thức của cuốn sách này dựa trên kết quả đó.

::: lemma lem:entr-gibbs (Bất đẳng thức Gibbs) {lean="none: đã dự kiến, từ bất đẳng thức giữa lôgarit tự nhiên của x và x trừ 1 trong Mathlib"}
Cho $p$ là một phân phối trên một bảng chữ cái hữu hạn hoặc đếm được $\mathcal{X}$, và cho $q : \mathcal{X} \to [0, \infty)$ là một hàm với $\sum_x q(x) \le 1$. Khi đó
$$ \sum_{x} p(x) \log \frac1{p(x)} \le \sum_{x} p(x) \log \frac1{q(x)} , $$
trong đó cả hai tổng lấy trên giá của $p$, và một số hạng có $q(x) = 0$ bằng $\infty$. Nếu vế trái hữu hạn, thì dấu bằng xảy ra khi và chỉ khi $q(x) = p(x)$ với mỗi $x$ trong $\mathcal{X}$.
:::

Đây là **bất đẳng thức Gibbs**. Mọi số hạng ở cả hai vế ít nhất là 0, vì $q(x) \le 1$, nên cả hai tổng đều có nghĩa. Chứng minh dùng phần 4 của @prop:log-rules: ta có $\ln t \le t - 1$ với $t > 0$, và dấu bằng chỉ xảy ra tại $t = 1$.

::: proof
Gọi $S$ là giá của $p$. Nếu $q(x) = 0$ với một $x \in S$ nào đó, thì vế phải là $\infty$, và bất đẳng thức đúng. Trong trường hợp này $q \ne p$, và dấu bằng không xảy ra khi vế trái hữu hạn.

Bây giờ giả sử $q(x) > 0$ với mỗi $x \in S$. Lấy $t = q(x)/p(x)$ trong $\ln t \le t - 1$, và nhân với $p(x) \log e$. Ta được $p(x) \log \frac{q(x)}{p(x)} \le (\log e)\big(q(x) - p(x)\big)$, tức là
$$ p(x) \log \frac1{p(x)} + (\log e) \, p(x) \le p(x) \log \frac1{q(x)} + (\log e) \, q(x) . $$ {#eq:entr-gibbs-term}
Dấu bằng chỉ xảy ra khi $q(x) = p(x)$. Cả bốn số hạng ít nhất là 0, nên ta có thể lấy tổng trên $S$ kể cả khi $S$ vô hạn. Gọi $A$ và $B$ là vế trái và vế phải của bổ đề, và gọi $q(S)$ là tổng của $q$ trên $S$. Khi đó
$$ A + \log e \le B + (\log e) \, q(S) \le B + \log e . $$
Trừ đi số hữu hạn $\log e$, ta được $A \le B$. Bất đẳng thức này cũng đúng khi $A = \infty$, và khi đó $B = \infty$.

Giả sử $A$ hữu hạn và $A = B$. Khi đó mọi tổng ở trên đều hữu hạn, và cả hai bất đẳng thức đều là đẳng thức. Với @eq:entr-gibbs-term, các hiệu của vế phải và vế trái ít nhất là 0 và có tổng bằng 0, nên mỗi hiệu bằng 0, và $q(x) = p(x)$ trên $S$. Vậy $q(S) = 1$. Vì $q$ có tổng không vượt quá 1, nên $q$ bằng 0 ở ngoài $S$, nơi $p$ cũng bằng 0. Vậy $q = p$. Ngược lại, với $q = p$ thì hai vế là cùng một tổng.
:::

Bổ đề cho phép tổng của $q$ nhỏ hơn 1. Điều này có ích ngay lập tức.

::: example ex:entr-no-fewer (Không có phương pháp nào hỏi ít câu hơn)
Một phương pháp dùng các câu hỏi có/không tìm ra con ngựa thắng cuộc $X$, và phương pháp hỏi $d(x)$ câu nếu con ngựa thắng cuộc là $x$. Ta khẳng định rằng $\mathbb{E}[d(X)] \ge H(X)$.

Câu hỏi tiếp theo của một phương pháp chỉ phụ thuộc vào các câu trả lời đã có, và quyết định dừng lại cũng vậy. Hãy để một đồng xu cân đối đưa ra các câu trả lời thay cho bạn của bạn. Biến cố “$d(x)$ lần tung đầu tiên là $d(x)$ câu trả lời đúng cho ngựa $x$” có xác suất $q(x) = 2^{-d(x)}$. Với hai con ngựa khác nhau, hai biến cố này loại trừ nhau: các câu trả lời giống nhau dẫn tới các câu hỏi giống nhau, và cuối cùng phương pháp nêu tên một con ngựa. (Các lần tung cũng có thể không khớp với con ngựa nào.) Vậy $\sum_x q(x) \le 1$, và bất đẳng thức Gibbs cho
$$ H(X) \le \sum_x p(x) \log \frac1{q(x)} = \sum_x p(x) \, d(x) = \mathbb{E}[d(X)] . $$
Dấu bằng xảy ra khi và chỉ khi $d(x) = \log(1/p(x))$ với mỗi con ngựa có $p(x) > 0$. Với cuộc đua của @sec:entr-opening, cận này là 2, và phương pháp B đạt tới cận này.
:::

## Entropy lớn nhất và nhỏ nhất

::: theorem thm:entr-bounds (Các cận của entropy) {lean="none: đã dự kiến; với hai chữ cái, Mathlib có cận trên cho entropy nhị phân tính bằng lôgarit tự nhiên"}
Cho $X$ nhận giá trị trong một bảng chữ cái hữu hạn $\mathcal{X}$. Khi đó
$$ 0 \le H(X) \le \log |\mathcal{X}| . $$
Bên trái xảy ra dấu bằng khi và chỉ khi một chữ cái có xác suất 1. Bên phải xảy ra dấu bằng khi và chỉ khi phân phối của $X$ là phân phối đều.
:::

::: proof
Mỗi số hạng $p(x) \log(1/p(x))$ với $p(x) > 0$ ít nhất là 0, và nó chỉ bằng 0 khi $p(x) = 1$. Vậy $H(X) \ge 0$. Nếu $H(X) = 0$, thì mỗi chữ cái của giá có xác suất 1, nên có đúng một chữ cái như vậy. Chiều ngược lại là $1 \cdot \log 1 = 0$.

Để chứng minh cận trên, lấy $q(x) = 1/|\mathcal{X}|$ trong @lem:entr-gibbs:
$$ H(X) \le \sum_x p(x) \log |\mathcal{X}| = \log |\mathcal{X}| . $$
Vế trái hữu hạn, nên dấu bằng xảy ra khi và chỉ khi $p = q$.
:::

Cận dưới và trường hợp dấu bằng của nó cũng đúng với các bảng chữ cái đếm được, theo cùng một chứng minh. Với các bảng chữ cái vô hạn thì không có cận trên.

@fig:entr-simplex cho thấy các phân phối với ba chữ cái. Một phân phối $(p_1, p_2, p_3)$ là một điểm của một tam giác, với ba phân phối tập trung tại một chữ cái nằm ở các đỉnh. Entropy bằng 0 tại các đỉnh và tăng dần tới $\log 3 = 1.585$ tại tâm. Trên một cạnh, một chữ cái có xác suất 0, và entropy là entropy nhị phân của hai chữ cái còn lại.

::: figure fig:entr-simplex {fig=p5-entr-simplex width=0.75}
Các đường mức của entropy trên các phân phối với ba chữ cái. Các mức là 0.5, 0.8, 1, 1.2, 1.4 và 1.5 bit. Đường mức 1 chạm mỗi cạnh tại trung điểm của cạnh đó. Chấm ở tâm là phân phối đều, với $\log 3 = 1.585$ bit.
:::

::: example ex:entr-infinite (Một phân phối có entropy vô hạn)
Cho $p(k) = \dfrac{c}{k (\log k)^2}$ với $k = 2, 3, \ldots$ Các số hạng $\frac1{k (\log k)^2}$ giảm dần, nên theo @prop:ser-condensation tổng của chúng hội tụ cùng với
$$ \sum_{j \ge 1} 2^j \cdot \frac1{2^j j^2} = \sum_{j \ge 1} \frac1{j^2} . $$
Vậy có một số $c > 0$ làm cho $p$ là một phân phối. Bây giờ $\log \frac1{p(k)} = \log k + 2 \log \log k + \log \frac1c$, và $\log \log k \ge 0$ với $k \ge 2$. Do đó
$$ H(p) \ge \sum_{k \ge 2} \frac{c}{k \log k} + \log \frac1c , $$
và chuỗi này phân kỳ, vì dạng thu gọn của chuỗi theo các lũy thừa của 2 là $\sum c/j$. Vậy $H(p) = \infty$.
:::

::: check chk:entr-entropy
1. Tính entropy của phân phối $(\frac12, \frac14, \frac18, \frac18)$ mà không dùng máy tính.
2. Trong @lem:entr-gibbs, cho $p$ là phân phối đều trên hai trong bốn chữ cái và $q$ là phân phối đều trên cả bốn. Hai vế là bao nhiêu?
3. Một biến có 100 giá trị và entropy bằng 0. Bạn biết gì về biến này?
4. Một biến có hai giá trị có thể có entropy lớn hơn một biến có một nghìn giá trị không?
:::
