---
title: Hàm biểu diễn được
source: content/F2-logic/11-incompleteness/03-inc-representable.md
source_hash: "1856fe99"
translator: agent
reviewed_by: ""
---

@sec:inc-beta đã chỉ ra rằng các hàm định nghĩa bằng đệ quy có đồ thị được các công thức định nghĩa trong $\mathfrak{N}$. Với các định lý bất toàn, ta cần nhiều hơn: các tiên đề của một lý thuyết, chứ không chỉ cấu trúc $\mathfrak{N}$, phải chứng minh được các giá trị của hàm. Ta dùng lý thuyết yếu $\mathsf{Q}$, để các kết quả đúng với mọi lý thuyết chứa nó.

::: definition def:inc-representable (Hàm và tập biểu diễn được)
1. Một công thức $\varphi(x_1, \dots, x_k, y)$ **biểu diễn** một hàm $f : \mathbb{N}^k \to \mathbb{N}$ trong $\mathsf{Q}$ khi với mọi $n_1, \dots, n_k \in \mathbb{N}$,
$$ \mathsf{Q} \vdash \forall y \, \bigl( \varphi(\bar{n}_1, \dots, \bar{n}_k, y) \leftrightarrow y = \overline{f(n_1, \dots, n_k)} \bigr) . $$
Một **hàm biểu diễn được** là một hàm được một công thức nào đó biểu diễn trong $\mathsf{Q}$.
2. Một công thức $\varphi(x_1, \dots, x_k)$ biểu diễn một tập $R \subseteq \mathbb{N}^k$ trong $\mathsf{Q}$ khi với mọi $n_1, \dots, n_k$: nếu $(n_1, \dots, n_k) \in R$, thì $\mathsf{Q} \vdash \varphi(\bar{n}_1, \dots, \bar{n}_k)$, và ngược lại thì $\mathsf{Q} \vdash \neg \varphi(\bar{n}_1, \dots, \bar{n}_k)$.
:::

Một công thức biểu diễn $f$ thì cũng định nghĩa đồ thị của $f$ trong $\mathfrak{N}$, vì $\mathfrak{N} \models \mathsf{Q}$. Chiều ngược lại nói chung không đúng: một công thức có thể định nghĩa đồ thị trong $\mathfrak{N}$ trong khi $\mathsf{Q}$ không chứng minh được gì về nó. Sự biểu diễn đòi hỏi các chứng minh, một chứng minh cho mỗi đầu vào.

::: example ex:inc-representable (Các hàm và tập biểu diễn được)
1. Công thức $x_1 + x_2 = y$ biểu diễn phép cộng. Theo phần 1 của @prop:pa-numerals, $\mathsf{Q} \vdash \bar{n} + \bar{m} = \overline{n + m}$, và khi đó các quy tắc cho đẳng thức cho $\mathsf{Q} \vdash \forall y \, (\bar{n} + \bar{m} = y \leftrightarrow y = \overline{n + m})$. Phép nhân được biểu diễn theo cùng cách.
2. Mỗi tập mà một công thức bị chặn định nghĩa trong $\mathfrak{N}$ đều được công thức đó biểu diễn, theo @prop:pa-delta-zero-absolute. Vậy các số chẵn, các số nguyên tố và đồ thị của $\beta$ là các tập biểu diễn được.
3. Công thức $y = x_1$ biểu diễn hàm đồng nhất, và $y = \bar{7}$ biểu diễn hàm hằng có giá trị $7$.
:::

Trong ví dụ thứ hai, công thức bị chặn, nên một phép tìm kiếm hữu hạn quyết định mỗi trường hợp riêng, và chứng minh trong $\mathsf{Q}$ đi theo phép tìm kiếm này. Một chương trình tính một hàm cũng thực hiện một phép tìm kiếm, nhưng các vòng lặp của nó không nhất thiết có cận biết trước. Dù vậy, phép tính của nó trên một đầu vào cho trước là một đối tượng hữu hạn, một dãy các bước. Hàm $\beta$ mã hóa dãy này, và sự tồn tại của dãy là một câu $\Sigma_1$ đúng, mà $\mathsf{Q}$ chứng minh được. Đây là ý tưởng của định lý tiếp theo. Chứng minh của nó cần một định nghĩa chính xác về chương trình, và F5 Tính toán được cho cả hai.

::: proposition prop:inc-representability (Định lý biểu diễn, phát biểu)
1. Mỗi hàm $f : \mathbb{N}^k \to \mathbb{N}$ mà một chương trình tính được đều biểu diễn được trong $\mathsf{Q}$.
2. Mỗi tập $R \subseteq \mathbb{N}^k$ sao cho có một chương trình quyết định tính thuộc vào $R$ đều biểu diễn được trong $\mathsf{Q}$.
:::

Ở đây “một chương trình tính $f$” nghĩa là có một chương trình dừng trên mỗi đầu vào $(n_1, \dots, n_k)$ với đầu ra $f(n_1, \dots, n_k)$. Bất kỳ ngôn ngữ lập trình nào có các số với kích thước bất kỳ cũng dùng được, chẳng hạn Go. F5 chỉ ra rằng các định nghĩa chính xác thông thường cho cùng một lớp hàm, các *hàm tính được*. Một tập là *quyết định được* khi có một chương trình quyết định tính thuộc vào nó, và *liệt kê được* khi có một chương trình in ra đúng các phần tử của nó.

## Các hàm mã hóa là tính được

Dưới đây cần hai hàm của @sec:inc-numbering. Chúng tính được, nên @prop:inc-representability áp dụng được cho chúng.

1. *Hàm số hạng số* $\mathrm{num}(n) = \ulcorner \bar{n} \urcorner$. Số hạng số $\bar{n}$ là xâu chính thức $S S \cdots S \, 0$ với $n$ bản sao của $S$, nên $\mathrm{num}(n) = \langle 13, \dots, 13, 12 \rangle$, với $n$ phần tử $13$.
2. *Hàm đường chéo* $\mathrm{diag}$. Với số Gödel $m$ của một công thức $\chi(x)$, với $x = v_0$, đặt $\mathrm{diag}(m) = \ulcorner \chi(\bar{m}) \urcorner$, số của công thức nhận được khi đặt số hạng số của $m$ vào chỗ các lần xuất hiện tự do của $x$. Với các $m$ khác, đặt $\mathrm{diag}(m) = 0$.

Có một chương trình tính $\mathrm{diag}$: giải mã $m$ bằng @alg:inc-decode, thay các lần xuất hiện tự do của $v_0$ bằng số hạng số $\bar{m}$, và mã hóa kết quả bằng @alg:inc-encode. Không biến nào của $\bar{m}$ có thể bị bắt, vì $\bar{m}$ là đóng. Theo phần 1 của @prop:inc-representability, có một công thức $\mathrm{Diag}(x, y)$ biểu diễn $\mathrm{diag}$ trong $\mathsf{Q}$.

Quan hệ của @prop:inc-derivation-check cũng quyết định được, với mỗi lý thuyết $T$ có tập tiên đề quyết định được. Theo phần 2 của @prop:inc-representability, có một công thức biểu diễn nó. @sec:inc-statements dùng công thức này.

::: check chk:inc-representable
1. Chỉ ra rằng công thức $x_1 \cdot x_1 = y$ biểu diễn hàm $n \mapsto n^2$ trong $\mathsf{Q}$.
2. Tính $\mathrm{num}(2)$, và số Gödel của công thức $\neg (x = 0)$. Công thức nào có số $\mathrm{diag}(\ulcorner \neg (x = 0) \urcorner)$?
3. Một công thức $\varphi(x)$ định nghĩa một tập $R$ trong $\mathfrak{N}$, và $\mathsf{Q} \vdash \varphi(\bar{n})$ với mỗi $n \in R$. $\varphi$ có biểu diễn $R$ trong $\mathsf{Q}$ không?
:::
