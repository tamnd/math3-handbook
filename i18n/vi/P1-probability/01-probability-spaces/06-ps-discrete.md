---
title: Không gian xác suất rời rạc
source: content/P1-probability/01-probability-spaces/06-ps-discrete.md
source_hash: "81174b61"
translator: agent
reviewed_by: ""
---

Đồng xu được tung cho đến khi ra mặt ngửa đầu tiên cho ta các trọng số $2^{-n}$ trên $\Omega = \{1, 2, 3, \ldots\}$, và ta đã tính khả năng mặt ngửa đầu tiên rơi vào một lần tung chẵn bằng một tổng các trọng số. Dãy vô hạn lần tung và phi tiêu không khớp với cách làm này, vì không gian mẫu của chúng không đếm được. Trên một không gian mẫu đếm được, cách làm này dùng được, và mục này chứng minh điều đó. Đây là khung của phần lớn môn toán rời rạc, chỉ khác là “hữu hạn” được thay bằng “đếm được”.

## Tổng trên tập đếm được

Nói chung, một tập đếm được không có thứ tự tự nhiên, nên một tổng trên tập đó không phải là một chuỗi với thứ tự cho trước. Trước hết ta phải nói rõ $\sum_{\omega \in A} p(\omega)$ có nghĩa gì khi $A$ vô hạn. Với các số hạng không âm, thứ tự không quan trọng, và ta có thể dùng các tổng hữu hạn.

Với $p : \Omega \to [0, \infty)$ và $A \subseteq \Omega$ bất kỳ, ta định nghĩa
$$ \sum_{\omega \in A} p(\omega) = \sup \left\{ \sum_{\omega \in E} p(\omega) : E \subseteq A, \ E \text{ hữu hạn} \right\} , $$
một số thuộc $[0, \infty]$. Nếu $A = \{a_1, a_2, a_3, \ldots\}$ được liệt kê không lặp lại, thì đây là tổng của [[series|chuỗi]] $\sum_k p(a_k)$. Thật vậy, mỗi tổng riêng là một tổng trên một tập hữu hạn $E$, nên tổng của chuỗi không vượt quá cận trên đúng. Ngược lại, mỗi tập hữu hạn $E \subseteq A$ nằm trong $\{a_1, \ldots, a_K\}$ với một $K$ nào đó, nên tổng của nó không vượt quá một tổng riêng. Nói riêng, chuỗi có cùng một tổng với mọi thứ tự liệt kê, đúng như @prop:ser-rearrange-absolute khẳng định.

::: definition def:discrete-probability-space (Không gian xác suất rời rạc)
Cho $\Omega$ là một tập đếm được, và cho $p : \Omega \to [0, \infty)$ là các trọng số có tổng bằng 1: $\sum_{\omega \in \Omega} p(\omega) = 1$. Với mỗi $A \subseteq \Omega$ ta đặt
$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) . $$
Bộ ba $(\Omega, \mathcal{P}(\Omega), \mathbb{P})$ là một **không gian xác suất rời rạc**, và $p$ là hàm trọng số của nó.
:::

::: lean def:discrete-probability-space
:::

Định nghĩa gọi bộ ba này là một không gian xác suất. Mệnh đề sau cho thấy nó xứng đáng với tên gọi đó.

::: proposition prop:ps-discrete-is-space (Trọng số cho một xác suất)
Bộ ba của @def:discrete-probability-space là một không gian xác suất, và $\mathbb{P}(\{\omega\}) = p(\omega)$ với mỗi $\omega \in \Omega$.
:::

::: proof
$\mathcal{P}(\Omega)$ là một σ-đại số. Với mỗi $A$, mọi tổng hữu hạn trên một tập $E \subseteq A$ cũng là một tổng hữu hạn trên một tập con của $\Omega$, nên $0 \le \mathbb{P}(A) \le \mathbb{P}(\Omega) = 1$. Với một kết cục đơn lẻ, các tập con hữu hạn duy nhất là $\varnothing$ và $\{\omega\}$, nên $\mathbb{P}(\{\omega\}) = p(\omega)$.

Cho $A_1, A_2, \ldots$ đôi một rời nhau, với hợp là $A$. Ta chứng minh hai bất đẳng thức.

Thứ nhất, $\mathbb{P}(A) \le \sum_n \mathbb{P}(A_n)$. Cho $E \subseteq A$ là một tập hữu hạn. Vì các tập $A_n$ rời nhau, $E$ tách thành các tập hữu hạn rời nhau $E \cap A_n$, và chỉ có hữu hạn tập trong số đó khác rỗng, chẳng hạn với $n \le N$. Do đó
$$ \sum_{\omega \in E} p(\omega) = \sum_{n=1}^{N} \sum_{\omega \in E \cap A_n} p(\omega) \le \sum_{n=1}^{N} \mathbb{P}(A_n) \le \sum_{n=1}^{\infty} \mathbb{P}(A_n) . $$
Bất đẳng thức này đúng với mọi tập hữu hạn $E \subseteq A$, nên nó đúng với cận trên đúng $\mathbb{P}(A)$.

Thứ hai, $\sum_n \mathbb{P}(A_n) \le \mathbb{P}(A)$. Cố định $N$ và $\varepsilon > 0$. Theo định nghĩa của cận trên đúng, với mỗi $n \le N$ ta chọn được một tập hữu hạn $E_n \subseteq A_n$ với $\sum_{E_n} p > \mathbb{P}(A_n) - \varepsilon / N$. Các tập $E_1, \ldots, E_N$ rời nhau và nằm trong $A$, nên hợp $E$ của chúng là một tập con hữu hạn của $A$, và
$$ \sum_{n=1}^{N} \mathbb{P}(A_n) - \varepsilon < \sum_{n=1}^{N} \sum_{\omega \in E_n} p(\omega) = \sum_{\omega \in E} p(\omega) \le \mathbb{P}(A) . $$
Vì $\varepsilon > 0$ tùy ý, mỗi tổng riêng $\sum_{n \le N} \mathbb{P}(A_n)$ không vượt quá $\mathbb{P}(A)$, và giới hạn của chúng cũng vậy.
:::

::: lean prop:ps-discrete-is-space
:::

Vậy một xác suất trên một tập đếm được cũng chính là một hàm trọng số. Ngược lại, mỗi độ đo xác suất $\mathbb{P}$ trên $(\Omega, \mathcal{P}(\Omega))$ với $\Omega$ đếm được đều sinh ra từ các trọng số $p(\omega) = \mathbb{P}(\{\omega\})$: mỗi tập $A$ là hợp rời nhau đếm được của các điểm của nó, nên tính cộng tính đếm được cho $\mathbb{P}(A) = \sum_{\omega \in A} p(\omega)$.

## Ví dụ

::: example ex:ps-discrete-examples (Các không gian xác suất rời rạc)
1. Mọi không gian hữu hạn của @prop:finite-space-is-probability-space đều là không gian rời rạc.
2. Mặt ngửa đầu tiên: $\Omega = \{1, 2, \ldots\}$ với $p(n) = 2^{-n}$. Tổng quát hơn, với một đồng xu có xác suất ra mặt ngửa là $q \in (0, 1]$, ta có $p(n) = (1 - q)^{n-1} q$. Theo chuỗi hình học, tổng các trọng số này là $q \cdot \frac{1}{1 - (1 - q)} = 1$.
3. Các biến cố hiếm: $\Omega = \{0, 1, 2, \ldots\}$ với $p(n) = e^{-\lambda} \lambda^n / n!$, trong đó $\lambda > 0$ là một số cho trước. Theo chuỗi của hàm mũ, tổng các trọng số này là $e^{-\lambda} e^{\lambda} = 1$. Chương 5 cho thấy chúng từ đâu mà có.
4. Một kết cục chắc chắn: cố định $a \in \Omega$ và đặt $p(a) = 1$, $p(\omega) = 0$ với $\omega \ne a$. Khi đó $\mathbb{P}(A) = 1$ khi $a \in A$, và $\mathbb{P}(A) = 0$ trong trường hợp ngược lại. Đây là khối lượng điểm tại $a$.
:::

::: example ex:ps-discrete-worked (Một ví dụ mẫu với trọng số)
Trên $\Omega = \{1, 2, 3, \ldots\}$, cho $p(n) = c / (n(n + 1))$. Tìm $c$, và tìm xác suất của biến cố $\{n \ge 10\}$.

Các số hạng triệt tiêu dần: $\frac{1}{n(n + 1)} = \frac1n - \frac{1}{n + 1}$, nên các tổng riêng bằng $1 - \frac{1}{N + 1}$, và tổng của cả chuỗi bằng 1. Vậy $c = 1$. Tương tự,
$$ \mathbb{P}(\{n \ge 10\}) = \sum_{n=10}^{\infty} \left(\frac1n - \frac{1}{n + 1}\right) = \frac{1}{10} . $$
:::

Một phản ví dụ: không có cách chọn công bằng một số tự nhiên. Giả sử $\mathbb{P}$ là một xác suất trên $\mathbb{N} = \{0, 1, 2, \ldots\}$ gán cùng một trọng số $c$ cho mọi số. Nếu $c = 0$ thì $\mathbb{P}(\mathbb{N}) = 0 + 0 + \cdots = 0$. Nếu $c > 0$ thì $\mathbb{P}(\{0, \ldots, n\}) = (n + 1) c > 1$ khi $n$ đủ lớn. Cả hai trường hợp đều mâu thuẫn với $\mathbb{P}(\mathbb{N}) = 1$. Một câu như “chọn ngẫu nhiên một số tự nhiên” không có nghĩa chừng nào chưa ai cho biết các trọng số.

::: pitfall pit:ps-weights-not-density (Các trọng số không nhất thiết bằng nhau)
Trên một tập hữu hạn, ta thường lấy các trọng số bằng nhau. Trên một tập vô hạn đếm được, các trọng số bằng nhau là không thể, như phản ví dụ trên cho thấy. Vì vậy một mô hình rời rạc trên một tập vô hạn bao giờ cũng ưu tiên một số kết cục. Khi một bài toán nói đến “một số nguyên ngẫu nhiên”, hãy hỏi xem đó là những trọng số nào, hay bài toán muốn nói đến giới hạn của các cách chọn công bằng trên $\{1, \ldots, n\}$.
:::

::: check chk:ps-discrete
1. Trên $\{1, 2, 3, \ldots\}$ với $p(n) = 2^{-n}$, tìm xác suất để mặt ngửa đầu tiên xuất hiện ở một lần tung có số thứ tự chia hết cho 3.
2. Với những giá trị nào của $c$ thì $p(n) = c \cdot 3^{-n}$, $n = 0, 1, 2, \ldots$, là một hàm trọng số?
3. Vì sao @def:discrete-probability-space không dùng được cho dãy vô hạn lần tung đồng xu ở @sec:ps-beyond-finite?
:::
