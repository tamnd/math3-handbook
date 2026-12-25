---
title: "Phép bổ sung đầy đủ giữ lại những gì"
source: content/T5-local-fields/02-completions/02-lcmp-completion.md
source_hash: "649de74d"
translator: agent
reviewed_by: ""
---

## Các giá trị và các lớp thặng dư

Cho $K$ là một trường có giá trị tuyệt đối, và gọi $\hat K$ là [[completion|bổ sung đầy đủ]] của nó. Theo @lem:padl-completion, các phép toán và giá trị tuyệt đối thác triển lên $\hat K$ bằng cách lấy giới hạn, và $\hat K$ là một trường mà trong đó $K$ trù mật. Ta cũng viết $\lvert x \rvert$ cho giá trị tuyệt đối đã thác triển.

Phép bổ sung đầy đủ có thể làm thay đổi nhiều. Nhóm giá trị của $\mathbb{Q}$ với giá trị tuyệt đối thông thường là nhóm đếm được các số hữu tỉ dương, còn nhóm giá trị của bổ sung đầy đủ $\mathbb{R}$ là nhóm tất cả các số thực dương. Trong trường hợp phi Archimedes, không xuất hiện giá trị mới nào, và cũng không xuất hiện lớp thặng dư mới nào.

::: proposition prop:lcmp-invariants (Nhóm giá trị và trường thặng dư của bổ sung đầy đủ) {lean="none: Mathlib có bổ sung đầy đủ của một trường có giá trị tuyệt đối, nhưng không có nhóm giá trị và trường thặng dư của nó"}
Giả sử giá trị tuyệt đối của $K$ là phi Archimedes.

1. $\hat K$ có cùng nhóm giá trị với $K$: với mỗi $x \in \hat K$ khác 0 và mỗi $a \in K$ có $\lvert x - a \rvert < \lvert x \rvert$, ta có $\lvert a \rvert = \lvert x \rvert$.
2. $\mathcal{O}_{\hat K}$ là bao đóng của $\mathcal{O}_K$ trong $\hat K$, và $\mathfrak{m}_{\hat K}$ là bao đóng của $\mathfrak{m}_K$.
3. Phép bao hàm $\mathcal{O}_K \to \mathcal{O}_{\hat K}$ cho một đẳng cấu giữa các trường thặng dư. Với mỗi $c \in \mathcal{O}_K$ khác 0, nó cho một đẳng cấu $\mathcal{O}_K/c\mathcal{O}_K \cong \mathcal{O}_{\hat K}/c\mathcal{O}_{\hat K}$.
:::

::: proof
1. Vì $K$ trù mật, có $a \in K$ với $\lvert x - a \rvert < \lvert x \rvert$. Khi đó $a = x - (x - a)$ là một tổng mà các số hạng có giá trị tuyệt đối khác nhau, nên $\lvert a \rvert = \lvert x \rvert$ theo @eq:padl-isosceles.

2. Tập các $x \in \hat K$ có $\lvert x \rvert \leq 1$ là đóng, và tập các $x$ có $\lvert x \rvert < 1$ cũng vậy (@prop:labs-discs). Ngược lại, lấy $x \in \hat K$ và $a_n \in K$ với $a_n \to x$. Nếu $x \neq 0$ thì theo phần 1, $\lvert a_n \rvert = \lvert x \rvert$ với mọi $n$ đủ lớn. Nếu $x = 0$ thì $\lvert a_n \rvert < 1$ với mọi $n$ đủ lớn. Vậy mỗi phần tử của $\mathcal{O}_{\hat K}$ là giới hạn của các phần tử của $\mathcal{O}_K$, và điều tương tự đúng với $\mathfrak{m}_{\hat K}$ và $\mathfrak{m}_K$.

3. Một phần tử $a \in \mathcal{O}_K$ có ảnh 0 trong $\mathcal{O}_{\hat K}/c\mathcal{O}_{\hat K}$ khi và chỉ khi $\lvert a \rvert \leq \lvert c \rvert$, và khi đó $\frac ac \in \mathcal{O}_K$. Vậy ánh xạ từ $\mathcal{O}_K/c\mathcal{O}_K$ là đơn ánh. Lấy $x \in \mathcal{O}_{\hat K}$ và chọn $a \in K$ với $\lvert x - a \rvert \leq \lvert c \rvert$. Khi đó $\lvert a \rvert \leq 1$ và $x - a \in c\mathcal{O}_{\hat K}$. Vậy ánh xạ là toàn ánh. Đối với các trường thặng dư, ta dùng $<1$ thay cho $\leq \lvert c \rvert$.
:::

Nói riêng, nếu $K$ có định giá rời rạc với phần tử đơn trị hóa $\pi$ thì $\hat K$ có định giá rời rạc, và $\pi$ cũng là một phần tử đơn trị hóa của $\hat K$. Số 5 là một phần tử đơn trị hóa của $\mathbb{Q}$ với giá trị tuyệt đối 5-adic và của $\mathbb{Q}_5$. @fig:lcmp-completion so sánh hai trường này. Phép bổ sung đầy đủ lấp các khe hở trên mỗi mức của $v$, và nó không thêm mức nào.

::: figure fig:lcmp-completion {fig=t5-lcmp-completion width=0.95}
(a) $\mathbb{Q}$ với định giá 5-adic và (b) bổ sung đầy đủ $\mathbb{Q}_5$ của nó. Mỗi hàng là một mức của $v$, và mỗi ô là một trong bốn lớp các phần tử khả nghịch, nhân với $5^v$. Trong $\mathbb{Q}$, một ô chứa một tập đếm được và trù mật, trong đó bốn phần tử được vẽ. Bổ sung đầy đủ có cùng các hàng và cùng các ô, và các ô đều đầy.
:::

::: example ex:lcmp-same-level (Một phần tử và các xấp xỉ của nó)
Gọi $x \in \mathbb{Q}_7$ là nghiệm của $x^2 = 2$ có các chữ số @eq:lcmp-root-two. Khi đó $x - 3$ có các chữ số $0, 1, 2, 6, \ldots$, nên $\lvert x - 3 \rvert = \frac17$. Các số nguyên 10, 108, 2166 ở gần $x$ hơn. Mỗi số đó khác 3 một lượng $7u$ với $u$ khả nghịch, nên $\lvert 10 - 3 \rvert = \lvert 108 - 3 \rvert = \lvert 2166 - 3 \rvert = \frac17$. Khoảng cách tới 3 không tiến dần tới giới hạn $\frac17$ của nó. Nó bằng giới hạn này ngay từ bước đầu tiên.
:::

## Các ánh xạ vào một trường đầy đủ

Một bổ sung đầy đủ là một tập các lớp dãy Cauchy. Mệnh đề sau đây cho phép ta nhận ra nó bên trong một trường mà ta đã biết.

::: proposition prop:lcmp-extension (Thác triển một phép nhúng)
Cho $K$ và $L$ là các trường có giá trị tuyệt đối, trong đó $L$ đầy đủ. Cho $\sigma \colon K \to L$ là một đồng cấu trường thỏa mãn $\lvert \sigma(x) \rvert = \lvert x \rvert$ với mọi $x \in K$. Khi đó có đúng một ánh xạ liên tục $\hat\sigma \colon \hat K \to L$ thác triển $\sigma$. Ánh xạ này là một đồng cấu trường với $\lvert \hat\sigma(x) \rvert = \lvert x \rvert$, và ảnh của nó là bao đóng của $\sigma(K)$ trong $L$.
:::

::: proof
Ánh xạ $\sigma$ bảo toàn khoảng cách, vì $\lvert \sigma(x) - \sigma(y) \rvert = \lvert \sigma(x - y) \rvert = \lvert x - y \rvert$. Vậy nó liên tục đều, và @thm:cmpl-extension cho đúng một thác triển liên tục đều $\hat\sigma$, với $\hat\sigma(x) = \lim \sigma(a_n)$ cho mỗi dãy $a_n \to x$ trong $K$. Hai thác triển liên tục trùng nhau trên tập trù mật $K$, do đó trùng nhau khắp nơi.

Giả sử $a_n \to x$ và $b_n \to y$. Khi đó $a_n + b_n \to x + y$ và $a_nb_n \to xy$, và các phép toán của $L$ liên tục. Vậy $\hat\sigma(x + y) = \hat\sigma(x) + \hat\sigma(y)$ và $\hat\sigma(xy) = \hat\sigma(x)\hat\sigma(y)$. Ngoài ra, $\hat\sigma(1) = 1$ và $\lvert \hat\sigma(x) \rvert = \lim \lvert a_n \rvert = \lvert x \rvert$.

Theo cách dựng, ảnh nằm trong bao đóng của $\sigma(K)$. Vì $\hat\sigma$ bảo toàn khoảng cách, ảnh là một không gian đầy đủ, nên nó đóng trong $L$. Nó chứa $\sigma(K)$, nên nó là toàn bộ bao đóng.
:::

::: lean prop:lcmp-extension
:::

::: corollary cor:lcmp-recognize (Cách nhận ra một bổ sung đầy đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $L$ là một trường đầy đủ và $K$ là một trường con trù mật, với giá trị tuyệt đối của $L$. Khi đó phép bao hàm thác triển thành một đẳng cấu $\hat K \cong L$ bảo toàn giá trị tuyệt đối.
:::

::: proof
Theo @prop:lcmp-extension, phép bao hàm thác triển thành $\hat K \to L$, và ảnh là bao đóng của $K$, tức là $L$. Ánh xạ này là đơn ánh, như mọi đồng cấu trường.
:::

Ta thay giá trị tuyệt đối $\lvert x \rvert$ của $K$ bằng $\lvert x \rvert^s$ với $s > 0$, khi hàm này là một giá trị tuyệt đối. Các dãy Cauchy và các giới hạn của chúng không đổi. Vậy bổ sung đầy đủ, xem như một trường có tôpô, chỉ phụ thuộc vào chỗ. Với một chỗ $v$ của $K$, ta viết $K_v$ cho bổ sung đầy đủ đó.

::: example ex:lcmp-gaussian (Hai phép nhúng của $\mathbb{Q}(i)$ vào $\mathbb{Q}_5$)
Theo bổ đề Hensel, đa thức $x^2 + 1$ có hai nghiệm trong $\mathbb{Q}_5$. Một nghiệm là $\iota \equiv 2 \pmod 5$ và nghiệm kia là $-\iota \equiv 3$. Chúng cho hai đồng cấu $\sigma, \tau \colon \mathbb{Q}(i) \to \mathbb{Q}_5$ với $\sigma(i) = \iota$ và $\tau(i) = -\iota$, và do đó cho hai giá trị tuyệt đối $\lvert \sigma(x) \rvert_5$ và $\lvert \tau(x) \rvert_5$ trên $\mathbb{Q}(i)$. Hai giá trị tuyệt đối này không tương đương. Với $x = 2 - i$, ta có $\sigma(x) = 2 - \iota \equiv 0$ và $\tau(x) = 2 + \iota \equiv 4 \pmod 5$. Vậy giá trị thứ nhất nhỏ hơn 1 và giá trị thứ hai bằng 1.

Trong cả hai trường hợp, ảnh chứa tập trù mật $\mathbb{Q}$. Theo @cor:lcmp-recognize, bổ sung đầy đủ của $\mathbb{Q}(i)$ cả hai lần đều là $\mathbb{Q}_5$. Hai chỗ có các bổ sung đầy đủ đẳng cấu với nhau, nhưng chúng đến từ hai ánh xạ khác nhau vào cùng một trường.
:::

::: pitfall pit:lcmp-abstract (Một phép nhúng trường là chưa đủ)
@prop:lcmp-extension cần điều kiện $\lvert \sigma(x) \rvert = \lvert x \rvert$, hoặc ít nhất là $\sigma$ liên tục. Phép bao hàm $\mathbb{Q} \to \mathbb{R}$ là một đồng cấu trường, và $\mathbb{R}$ đầy đủ. Với giá trị tuyệt đối 5-adic trên $\mathbb{Q}$, nó không thác triển được thành một ánh xạ liên tục $\mathbb{Q}_5 \to \mathbb{R}$. Các số $5^n$ tiến tới 0 trong $\mathbb{Q}_5$, còn ảnh của chúng thì không.
:::

::: check chk:lcmp-completion
1. Cho $x \in \mathbb{Q}_5$ với $\lvert x - 50 \rvert \leq \frac{1}{125}$. Tìm $\lvert x \rvert$.
2. Vành $\mathcal{O}_K/9\mathcal{O}_K$ có bao nhiêu phần tử khi $K = \mathbb{Q}$ với giá trị tuyệt đối 3-adic?
3. Bổ sung đầy đủ của $\mathbb{Q}(\sqrt 2)$ theo một giá trị tuyệt đối thác triển giá trị tuyệt đối 7-adic có bằng $\mathbb{Q}_7$ không? Dùng @sec:lcmp-opening.
:::
