---
title: Các ứng dụng của tính compact
source: content/F2-logic/08-compactness-lowenheim-skolem/02-lsk-uses.md
source_hash: "aa8d100f"
translator: agent
reviewed_by: ""
---

Mục này áp dụng khuôn của @sec:lsk-compactness bốn lần. Hai kết quả đầu nói về cỡ của miền. Kết quả thứ ba chuyển câu từ các trường đặc số $0$ sang các trường có đặc số nguyên tố lớn. Kết quả thứ tư dựng một mô hình của các câu đúng của số học mà không phải là các số tự nhiên.

## Mô hình hữu hạn và mô hình vô hạn

::: proposition prop:lsk-large-finite-models (Các mô hình hữu hạn lớn cho một mô hình vô hạn)
Cho $T$ là một tập câu sao cho với mỗi $n$ có một mô hình hữu hạn của $T$ có ít nhất $n$ phần tử. Khi đó $T$ có một mô hình vô hạn.
:::

::: proof
Đặt $T' = T \cup \{\lambda_n : n \geq 1\}$, với các câu $\lambda_n$ của @prop:fol-at-least-n. Một tập con hữu hạn $T_0$ của $T'$ chỉ chứa $\lambda_n$ với $n$ không vượt quá một cận $m$ nào đó. Theo giả thiết, $T$ có một mô hình hữu hạn có ít nhất $m$ phần tử, và theo @prop:fol-at-least-n nó thỏa $\lambda_n$ với mỗi $n \leq m$. Vậy nó là một mô hình của $T_0$. Theo @thm:lsk-compactness, $T'$ có một mô hình $\mathfrak{A}$. Nó là một mô hình của $T$, và nó thỏa mỗi $\lambda_n$, nên miền của nó vô hạn theo phần 3 của @prop:fol-at-least-n. @fig:lsk-finite-models cho thấy trường hợp của @ex:lsk-infinite.
:::

::: lean prop:lsk-large-finite-models
:::

::: figure fig:lsk-finite-models {fig=f2-lsk-finite-models width=0.95}
Các mô hình của lý thuyết trong @ex:lsk-infinite. Các mô hình hữu hạn của nó có $2$, $4$, $6$, $\dots$ phần tử, theo từng cặp. Một tập con hữu hạn của $T \cup \{\lambda_n : n \geq 1\}$ nhắc tới hữu hạn câu $\lambda_n$, và một trong các mô hình hữu hạn thỏa chúng. Bên phải là mô hình vô hạn mà @prop:lsk-large-finite-models cho, với vô hạn cặp.
:::

@fig:lsk-finite-models cho thấy chứng minh với lý thuyết của @ex:lsk-infinite. Một hệ quả là “hữu hạn” không nói được trong logic bậc nhất, dù bằng một câu hay bằng nhiều câu.

::: proposition prop:lsk-finite-not-axiomatizable (Tính hữu hạn không phải bậc nhất)
Cho $\mathcal{L}$ là một ngôn ngữ. Không có tập câu $T$ nào của $\mathcal{L}$ mà các mô hình của nó đúng là các $\mathcal{L}$-cấu trúc có miền hữu hạn. Không có câu đơn lẻ nào mà các mô hình của nó đúng là các cấu trúc có miền vô hạn.
:::

::: proof
Giả sử các mô hình của $T$ là các cấu trúc hữu hạn. Với mỗi $n$, một cấu trúc có $n$ phần tử với một cách diễn giải bất kỳ các ký hiệu của $\mathcal{L}$ là một mô hình của $T$. Theo @prop:lsk-large-finite-models, $T$ có một mô hình vô hạn, trái với giả thiết. Tiếp theo, giả sử các mô hình của một câu $\sigma$ là các cấu trúc vô hạn. Khi đó các mô hình của $\{\neg \sigma\}$ là các cấu trúc hữu hạn, điều mà phần thứ nhất đã loại trừ.
:::

::: lean prop:lsk-finite-not-axiomatizable
:::

Vậy tập $\{\lambda_n : n \geq 1\}$ nói “vô hạn”, nhưng không phần hữu hạn nào của nó nói được điều đó. Một lý thuyết không có mô hình hữu hạn vẫn có thể nói một điều gì đó về mỗi cỡ hữu hạn. Đây là nội dung của @prop:lsk-large-finite-models: các mô hình hữu hạn của một lý thuyết hoặc dừng ở một cỡ nào đó, hoặc lý thuyết đó cũng có một mô hình vô hạn.

## Trường đặc số 0 và trường đặc số p

Đặt $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$ với các ký hiệu hằng $0$ và $1$, một ký hiệu hàm một ngôi $-$ và các ký hiệu hàm hai ngôi $+$ và $\cdot$. Các tiên đề trường là các câu của ngôn ngữ này. Gọi $F$ là tập các câu sau, với $x + y$ thay cho $+(x, y)$, v.v.:
$$ \forall x \, \forall y \, \forall z \, ((x + y) + z = x + (y + z)), \quad \forall x \, \forall y \, (x + y = y + x), \quad \forall x \, (x + 0 = x), \quad \forall x \, (x + (-x) = 0), $$
$$ \forall x \, \forall y \, \forall z \, ((x \cdot y) \cdot z = x \cdot (y \cdot z)), \quad \forall x \, \forall y \, (x \cdot y = y \cdot x), \quad \forall x \, (x \cdot 1 = x), $$
$$ \forall x \, \forall y \, \forall z \, (x \cdot (y + z) = x \cdot y + x \cdot z), \quad \neg (0 = 1), \quad \forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1)) . $$
Một mô hình của $F$ là một trường, và mỗi trường, với $0$, $1$, phép lấy đối, phép cộng và phép nhân của nó, là một mô hình của $F$. Với $n \geq 1$, gọi $\chi_n$ là câu $1 + 1 + \cdots + 1 = 0$ với $n$ số hạng $1$. Một trường có *đặc số* $p$, với $p$ nguyên tố, khi nó thỏa $\chi_p$, và có *đặc số* $0$ khi nó thỏa $\neg \chi_n$ với mỗi $n \geq 1$. Trong một trường, số $n$ nhỏ nhất có $\chi_n$, nếu có, là một số nguyên tố. Nếu $n = ab$ với $a, b < n$, thì tích của $a \cdot 1$ và $b \cdot 1$ là $n \cdot 1 = 0$, nhưng một trường không có hai phần tử khác không nào có tích bằng $0$. Vậy mỗi trường có đặc số $0$ hoặc một đặc số nguyên tố. Trường $\mathbb{Q}$ có đặc số $0$, và các số nguyên modulo một số nguyên tố $p$ tạo thành một trường $\mathbb{F}_p$ có đặc số $p$.

::: proposition prop:lsk-char-p (Từ đặc số 0 tới đặc số lớn)
Cho $\sigma$ là một câu của $\mathcal{L}_{\mathrm{ring}}$ đúng trong mỗi trường đặc số $0$. Khi đó có một số $N$ sao cho $\sigma$ đúng trong mỗi trường đặc số $p$, với mỗi số nguyên tố $p > N$.
:::

::: proof
Các trường đặc số $0$ là các mô hình của $F \cup \{\neg \chi_n : n \geq 1\}$. Vậy $F \cup \{\neg \chi_n : n \geq 1\} \models \sigma$. Theo @cor:lsk-compactness-consequence có một tập con hữu hạn có cùng hệ quả này, và nó chứa trong $F \cup \{\neg \chi_n : n \leq N\}$ với một $N$ nào đó. Cho $K$ là một trường đặc số $p > N$. Khi đó $K$ thỏa $\neg \chi_n$ với mỗi $n \leq N$, vì số $n$ nhỏ nhất có $\chi_n$ trong $K$ là $p$. Vậy $K$ là một mô hình của $F \cup \{\neg \chi_n : n \leq N\}$, và $K \models \sigma$.
:::

::: lean prop:lsk-char-p
:::

Chiều ngược lại không đúng. Câu
$$ \exists x \, \exists y \, (x \cdot x + y \cdot y + 1 = 0) $$
đúng trong mỗi trường có đặc số nguyên tố $p$. Thật vậy, $\mathbb{F}_p$ chứa trong một trường như vậy, và trong $\mathbb{F}_p$, với $p$ lẻ, $(p + 1)/2$ bình phương $x^2$ và $(p + 1)/2$ giá trị $-1 - y^2$ không thể đôi một khác nhau. Với $p = 2$, lấy $x = 1$ và $y = 0$. Nhưng câu này sai trong $\mathbb{Q}$, nơi $x^2 + y^2 + 1 > 0$. @exr:lsk-compute cho thêm dữ liệu kiểu này.

## Một mô hình không chuẩn của số học

Đặt $\mathcal{L}_A = \{0, S, +, \cdot, <\}$ với một ký hiệu hằng $0$, một ký hiệu hàm một ngôi $S$, hai ký hiệu hàm hai ngôi và một ký hiệu quan hệ hai ngôi. Gọi $\mathfrak{N}$ là $\mathcal{L}_A$-cấu trúc có miền $\mathbb{N}$, với số $0$, ánh xạ $n \mapsto n + 1$, phép cộng, phép nhân và thứ tự thông thường. Với mỗi $n \in \mathbb{N}$, *số hạng số* $\bar{n}$ là hạng thức đóng $S(S(\cdots S(0) \cdots))$ với $n$ ký hiệu $S$, và giá trị của nó trong $\mathfrak{N}$ là $n$. Với một cấu trúc $\mathfrak{A}$, *lý thuyết* của $\mathfrak{A}$ là tập $\operatorname{Th}(\mathfrak{A})$ gồm mọi câu đúng trong $\mathfrak{A}$. Vậy $\operatorname{Th}(\mathfrak{N})$ là tập các câu đúng của số học.

::: definition def:lsk-nonstandard-model (Mô hình không chuẩn)
Một **mô hình không chuẩn** của số học là một mô hình của $\operatorname{Th}(\mathfrak{N})$ không đẳng cấu với $\mathfrak{N}$.
:::

::: proposition prop:lsk-nonstandard-n (Mô hình không chuẩn tồn tại)
Có một mô hình $\mathfrak{M}$ của $\operatorname{Th}(\mathfrak{N})$ với một phần tử $c$ sao cho $\bar{n}^{\mathfrak{M}} <^{\mathfrak{M}} c$ với mỗi $n \in \mathbb{N}$. Mỗi $\mathfrak{M}$ như vậy là một mô hình không chuẩn, và có thể chọn nó đếm được.
:::

::: proof
Thêm một ký hiệu hằng mới $c$ vào $\mathcal{L}_A$, và đặt $T = \operatorname{Th}(\mathfrak{N}) \cup \{\bar{n} < c : n \in \mathbb{N}\}$. Một tập con hữu hạn của $T$ chỉ chứa $\bar{n} < c$ với $n$ không vượt quá một $m$ nào đó. Cấu trúc $\mathfrak{N}$ với $c$ được diễn giải là $m + 1$ là một mô hình của tập con này. Theo @thm:lsk-compactness, $T$ có một mô hình, và vì ngôn ngữ đếm được, nó có một mô hình đếm được theo @cor:henk-countable-model. Bỏ cách diễn giải của $c$ đi, và gọi kết quả là $\mathfrak{M}$, với $c$ chỉ phần tử $c^{\mathfrak{M}}$.

Giả sử $h$ là một đẳng cấu từ $\mathfrak{N}$ tới $\mathfrak{M}$. Bằng quy nạp theo $n$, $h(n) = \bar{n}^{\mathfrak{M}}$: $h(0) = 0^{\mathfrak{M}}$, và $h(n + 1) = S^{\mathfrak{M}}(h(n))$. Vậy mỗi phần tử của $\mathfrak{M}$ là giá trị của một số hạng số. Nhưng $c$ thì không: nếu $c = \bar{n}^{\mathfrak{M}}$, thì $\bar{n}^{\mathfrak{M}} <^{\mathfrak{M}} \bar{n}^{\mathfrak{M}}$, trong khi $\neg (\bar{n} < \bar{n})$ đúng trong $\mathfrak{N}$ và do đó đúng trong $\mathfrak{M}$.
:::

Mô hình $\mathfrak{M}$ thỏa mỗi câu đúng của số học. Chẳng hạn, $\forall x \, (x = 0 \vee \exists y \, (x = S(y)))$ đúng trong $\mathfrak{N}$, nên $c$ có một phần tử liền trước trong $\mathfrak{M}$, và phần tử liền trước đó cũng nằm trên mọi số hạng số. Câu nói rằng “$<$ là một thứ tự tuyến tính với phần tử nhỏ nhất $0$, và $S(x)$ là phần tử ngay sau $x$” cũng đúng. Chương 10 nghiên cứu thứ tự của các mô hình như vậy. Ngay cả tập mọi câu đúng cũng không xác định riêng được $\mathbb{N}$.

::: check chk:lsk-uses
1. Lý thuyết các thứ tự tuyến tính có mô hình ở mỗi cỡ hữu hạn. @prop:lsk-large-finite-models cho ta điều gì? Trước đó bạn đã biết một mô hình như vậy chưa?
2. Cho $\sigma$ là $\forall x \, (x + x = 0 \to x = 0)$. Nó có đúng trong mỗi trường đặc số $0$ không? Với những số nguyên tố $p$ nào thì nó đúng trong $\mathbb{F}_p$? So sánh với @prop:lsk-char-p.
3. Trong mô hình $\mathfrak{M}$ của @prop:lsk-nonstandard-n, $c + c$ có nằm trên mọi số hạng số không? Có phần tử $d$ nào với $d + d = c$ hoặc $d + d = S(c)$ không? Dùng một câu đúng trong $\mathfrak{N}$.
:::
