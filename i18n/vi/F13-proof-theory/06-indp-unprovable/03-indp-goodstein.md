---
title: "Không có chứng minh nào trong số học Peano"
source: content/F13-proof-theory/06-indp-unprovable/03-indp-goodstein.md
source_hash: "549f1508"
translator: agent
reviewed_by: ""
---

Bây giờ ta biết chính xác cơ số cuối, và từ Chương 5 ta biết $\mathsf{PA}$ có thể chứng minh những hàm nào là toàn phần. Mục này ghép hai điều đó lại. Trước hết ta phải nói cẩn thận $\mathsf{PA}$ được yêu cầu chứng minh điều gì.

## Câu cần chứng minh

Một lý thuyết số học không biết từ “dãy”. Nhưng một bước của dãy Goodstein là một phép tính đơn giản. Các chữ số của $m$ trong cơ số $b$, phép nâng cơ số $B_b(m)$ và số thứ tự $o_b(m)$ xem như một mã đều có được từ các phép đệ quy trong đó các số mũ nhỏ hơn số đang xét. Vậy các hàm này đệ quy nguyên thủy. Gọi $g$ là ký hiệu hàm của $\mathsf{PRA}$ với
$$ g(m, 0) = m , \qquad g(m, k + 1) = B_{k + 2}(g(m, k)) \mathbin{\dot{-}} 1 , $$
trong đó $x \mathbin{\dot{-}} 1$ là $x - 1$ với $x > 0$, và $0 \mathbin{\dot{-}} 1 = 0$. Vậy $g(m, k)$ là số hạng trong cơ số $k + 2$ của dãy bắt đầu từ $m$, và sau số 0 đầu tiên, mọi giá trị đều là 0. Câu
$$ \forall m \, \exists k \; g(m, k) = 0 $$ {#eq:indp-goodstein}
nói rằng mỗi dãy Goodstein đều kết thúc. Trong $\mathsf{PA}$, câu này được đọc nhờ bản dịch của $g$, như mỗi công thức của $\mathsf{PRA}$ trong cuốn sách này. Theo @thm:oar-goodstein, câu này đúng.

Một câu đúng thì không thể bị bác bỏ trong $\mathsf{PA}$, vì mọi tiên đề của $\mathsf{PA}$ đều đúng trong $\mathbb{N}$. Vậy nếu $\mathsf{PA}$ không chứng minh câu này thì $\mathsf{PA}$ không quyết định nó. Một **kết quả độc lập** đối với một lý thuyết $T$ là một định lý nói rằng $T$ không chứng minh và cũng không bác bỏ một câu nào đó. Với mọi câu của chương này, một nửa là dễ theo cách vừa nêu, và công việc nằm ở nửa kia.

## Các số bắt đầu thích hợp

Ta cần các số bắt đầu $m$ có cơ số cuối lớn hơn $F_{\varepsilon_0}(n) = F_{e_n}(n)$. Hãy nhớ lại các tháp $e_0 = \omega$, $e_{k + 1} = \omega^{e_k}$ và $2_0 = 1$, $2_{k + 1} = 2^{2_k}$. Trong cơ số 2, số $2_{k + 1}$ là một tháp gồm các số 2, và $\omega$ đứng vào chỗ của chúng:
$$ o_2(2_1) = o_2(2) = \omega = e_0 , \qquad o_2(2_{k + 2}) = o_2(2^{2_{k + 1}}) = \omega^{o_2(2_{k + 1})} , \quad \text{nên} \quad o_2(2_{k + 1}) = e_k . $$ {#eq:indp-towers}
Số bắt đầu $2_{n + 2}$ có số thứ tự $e_{n + 1} = \omega^{e_n}$, và cơ số cuối của nó là $F_{e_n}(2)$. Chỉ số đã đúng, nhưng đối số quá nhỏ. Vì vậy ta đặt một tháp thứ hai vào sau tháp thứ nhất. Phần đường đi ứng với tháp thứ hai đến trước, vì một đường đi làm việc từ bên phải, và phần này làm cho cơ số trở nên lớn.

| $k$ | Số bắt đầu $2_k + 2_{k - 1}$ | Số thứ tự | Cơ số cuối |
| --- | --- | --- | --- |
| 1 | $2 + 1 = 3$ | $\omega + 1$ | $7$ |
| 2 | $4 + 2 = 6$ | $\omega^\omega + \omega$ | $F_\omega(5)$ |
| 3 | $16 + 4 = 20$ | $\omega^{\omega^\omega} + \omega^\omega$ | $F_{\omega^\omega}(F_\omega(2))$ |
| 4 | $65\,536 + 16$ | $\omega^{\omega^{\omega^\omega}} + \omega^{\omega^\omega}$ | $F_{e_2}(F_{\omega^\omega}(2))$ |

::: theorem thm:indp-goodstein (Định lý Goodstein không có chứng minh trong $\mathsf{PA}$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với mỗi $n$, đặt $t(n) = 2_{n + 2} + 2_{n + 1}$. Cơ số cuối của dãy Goodstein bắt đầu từ $t(n)$ lớn hơn $F_{\varepsilon_0}(n)$.

Câu @eq:indp-goodstein đúng, và $\mathsf{PA}$ không chứng minh nó. Lý thuyết $\mathsf{PA}$ thậm chí không chứng minh $\forall n \, \exists k \; g(t(n), k) = 0$.
:::

::: proof
Trước hết ta tính cơ số cuối, trong toán học thông thường. Sau đó ta biến một chứng minh trong $\mathsf{PA}$ thành một chương trình mà $\mathsf{PA}$ chứng minh là toàn phần, và chương trình ấy quá chậm cho việc này.

*Cơ số cuối.* Ta có $t(n) = 2^{2_{n + 1}} + 2^{2_n}$ với $2_{n + 1} > 2_n$. Vậy theo @eq:indp-towers, số thứ tự của $t(n)$ là $e_{n + 1} + e_n$, và tổng này là tổng chuẩn. Gọi $c$ là cơ số cuối của dãy Goodstein bắt đầu từ $2_{n + 1}$, có số thứ tự là $e_n$. Vậy $c = H_{e_n}(2)$. Theo @thm:indp-cichon và @thm:ptot-hardy, cơ số cuối của dãy bắt đầu từ $t(n)$ là
$$ H_{e_{n + 1} + e_n}(2) = H_{e_{n + 1}}(H_{e_n}(2)) = H_{\omega^{e_n}}(c) = F_{e_n}(c) . $$ {#eq:indp-exact}
Số $c$ lớn đến đâu? Một phép nâng cơ số không bao giờ làm cho một số nhỏ đi, nên một bước lấy đi nhiều nhất là 1. Dãy bắt đầu từ $2_{n + 1}$ cần ít nhất $2_{n + 1}$ bước, và $c \ge 2 + 2_{n + 1} > n$. Theo phần 2 của @thm:ptot-domination, $F_{e_n}$ tăng ngặt. Vậy
$$ F_{e_n}(c) > F_{e_n}(n) = F_{\varepsilon_0}(n) . $$

*Không có chứng minh.* Giả sử $\mathsf{PA}$ chứng minh $\forall n \, \exists k \; g(t(n), k) = 0$. Hàm $t$ đệ quy nguyên thủy, nên $R(n, k) = \bigl( g(t(n), k) = 0 \bigr)$ là một công thức không có lượng từ của $\mathsf{PRA}$. Theo @lem:ptot-search, với $u(n, k) = k + 2$, có một chương trình $e$ tìm một $k$ như vậy và cho ra $k + 2$, và $\mathsf{PRA}$ chứng minh
$$ \exists s \, \mathrm{Run}(\bar{e}, n, s) \leftrightarrow \exists k \, R(n, k) . $$
Vậy $\mathsf{PA}$ chứng minh rằng $e$ dừng với mỗi $n$. Gọi $h$ là hàm mà $e$ tính. Hàm này toàn phần chứng minh được trong $\mathsf{PA}$, và theo phần 1 của @cor:ptot-epsilon, có một mã $\alpha$ dưới $\varepsilon_0$ với $h(n) \le F_\alpha(n + 1)$ cho mọi $n$.

Số $h(n)$ là một cơ số $k + 2$ mà ở đó số hạng là 0. Vậy nó ít nhất bằng cơ số cuối, và $h(n) > F_{\varepsilon_0}(n)$ với mọi $n$. Nhưng theo phần 2 của @cor:ptot-epsilon, hàm $F_{\varepsilon_0}$ lớn hơn $F_\alpha(n + 1)$ khi $n$ lớn. Đây là một mâu thuẫn.

Nếu $\mathsf{PA}$ chứng minh @eq:indp-goodstein thì nó cũng chứng minh câu ấy cho các số bắt đầu $t(n)$. Theo @thm:oar-goodstein, cả hai câu đều đúng.
:::

Trong chứng minh này, $\mathsf{PA}$ đã phải biết gì về các số thứ tự? Không gì cả. Lý thuyết $\mathsf{PA}$ chứng minh rằng một chương trình dừng, và đó là tất cả những gì ta lấy từ nó. Việc so sánh với hệ thống phân cấp diễn ra ở bên ngoài, nơi ta được phép dùng việc các mã được sắp thứ tự tốt. Đây là khuôn mẫu cho mọi chứng minh về tính không chứng minh được của chương này:

1. Mệnh đề có dạng “với mỗi $x$ có một $y$ với $R(x, y)$”, và một chương trình có thể kiểm tra $R(x, y)$.
2. Nếu $\mathsf{PA}$ chứng minh mệnh đề thì chương trình tìm $y$ là toàn phần chứng minh được.
3. Với các điểm bắt đầu $x$ thích hợp, có được từ một hàm đệ quy nguyên thủy của $n$, mỗi $y$ như vậy đều lớn hơn $F_{\varepsilon_0}(n)$.

Chỉ điểm thứ ba cần một ý tưởng mới cho từng mệnh đề.

## Một chứng minh cho mỗi số bắt đầu

Có một câu hỏi thứ hai, và rất dễ lẫn nó với câu hỏi thứ nhất. Lấy một số bắt đầu, chẳng hạn 4. Câu $\exists k \; g(\bar{4}, k) = 0$ đúng. Lý thuyết $\mathsf{PA}$ có chứng minh câu này không?

Có, vì một lý do ngớ ngẩn. Số $k = 3 \cdot 2^{402\,653\,211} - 3$ là một nhân chứng, và một đẳng thức đúng giữa các hạng thức đóng thì chứng minh được bằng cách tính cả hai vế. Chứng minh này dài đến mức không thể viết ra. Nhưng có một chứng minh khác, và nó ngắn. Lý thuyết $\mathsf{PA}$ biết quy nạp siêu hạn dọc theo các mã dưới $\alpha$, nếu $\alpha$ là một mã cố định dưới $\varepsilon_0$. Một $\alpha$ như vậy là đủ cho dãy bắt đầu từ 4, và thậm chí cho mọi dãy có số thứ tự ở dưới $\alpha$.

Gọi $G(b, m, j)$ là ký hiệu hàm cho số hạng mang số $j$ của dãy bắt đầu từ $m$ trong cơ số $b$. Vậy $G(b, m, 0) = m$, $G(b, m, j + 1) = B_{b + j}(G(b, m, j)) \mathbin{\dot{-}} 1$, và $g(m, k) = G(2, m, k)$. Gọi $\hat{o}(b, m)$ là ký hiệu hàm cho mã của $o_b(m)$.

::: proposition prop:indp-each-start (Một chứng minh cho mỗi số bắt đầu) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}

1. Với mỗi mã $\alpha$ dưới $\varepsilon_0$, $\mathsf{PA}$ chứng minh
$$ \forall b \ge 2 \; \forall m \, \bigl( \hat{o}(b, m) \prec \alpha \rightarrow \exists j \; G(b, m, j) = 0 \bigr) . $$

2. Với mỗi số $m$, $\mathsf{PA}$ chứng minh rằng dãy Goodstein bắt đầu từ $m$ kết thúc.
:::

::: proof
Gọi $A(a)$ là công thức $\forall b \ge 2 \; \forall m \, \bigl( \hat{o}(b, m) = a \rightarrow \exists j \; G(b, m, j) = 0 \bigr)$. Công thức này nói rằng mọi dãy có số thứ tự đầu tiên là $a$ đều kết thúc. Kế hoạch là: $\mathsf{PA}$ chứng minh rằng $A$ lũy tiến, và sau đó @thm:gent-lower làm phần còn lại.

*Các tính chất của một bước.* Lý thuyết $\mathsf{PA}$ chứng minh các điều sau đây với mọi $b \ge 2$ và mọi $m$.

- Giá trị $\hat{o}(b, m)$ là một mã, và nếu nó là 0 thì $m = 0$.
- Nếu $m < m'$ thì $\hat{o}(b, m) \prec \hat{o}(b, m')$. Hơn nữa, $\hat{o}(b + 1, B_b(m)) = \hat{o}(b, m)$, và $B_b(m) \ge m$.
- Nếu $m > 0$ và $m' = B_b(m) \mathbin{\dot{-}} 1$ thì $G(b, m, j + 1) = G(b + 1, m', j)$ với mọi $j$.

Hai điều đầu là các khẳng định của @lem:oar-hereditary, trừ $B_b(m) \ge m$, là điều suy ra được bằng cùng phép quy nạp ấy. Các chứng minh của chúng trong F3 dùng quy nạp mạnh trên các số, các tính chất của chữ số, và việc so sánh hai dạng chuẩn ở chỗ đầu tiên mà chúng khác nhau. Đây là những phép quy nạp thông thường, cho các công thức số học, và việc so sánh các mã nằm trong @prop:onot-arithmetization. Điều thứ ba là một phép quy nạp theo $j$ với các đẳng thức của $G$.

*Công thức $A$ lũy tiến.* Ta làm việc trong $\mathsf{PA}$. Cho $a$ là một mã sao cho $A(a')$ đúng với mọi $a' \prec a$, và giả sử $\hat{o}(b, m) = a$. Nếu $m = 0$ thì $j = 0$ là một nhân chứng. Nếu $m > 0$, đặt $m' = B_b(m) \mathbin{\dot{-}} 1$. Khi đó $m' < B_b(m)$, nên
$$ \hat{o}(b + 1, m') \prec \hat{o}(b + 1, B_b(m)) = \hat{o}(b, m) = a . $$
Theo $A(\hat{o}(b + 1, m'))$, có một $j$ với $G(b + 1, m', j) = 0$, và khi đó $G(b, m, j + 1) = 0$. Vậy $A(a)$ đúng, và $\mathsf{PA} \vdash \mathrm{Prog}(A)$.

*Phần 1.* Theo @thm:gent-lower, $\mathsf{PA} \vdash \mathrm{TI}(\alpha, A)$. Cùng với $\mathrm{Prog}(A)$, điều này cho ta $A(a)$ với mọi $a \prec \alpha$, và đây là điều phải chứng minh.

*Phần 2.* Đặt $\alpha = o_2(m) + 1$. Đây là một mã dưới $\varepsilon_0$, và $\mathsf{PA}$ chứng minh $\hat{o}(2, \bar{m}) \prec \alpha$ bằng một phép tính. Phần 1 với $b = 2$ cho ta $\exists j \; g(\bar{m}, j) = 0$.
:::

Vậy $\mathsf{PA}$ chứng minh câu ấy cho số bắt đầu 0, cho số bắt đầu 1, cho số bắt đầu 2, và cứ thế tiếp tục. Nó không chứng minh câu “với mọi $m$”. Với các $m$ khác nhau, các chứng minh dùng quy nạp siêu hạn đến các số thứ tự $o_2(m) + 1$ khác nhau, và các số thứ tự này không có cận nào ở dưới $\varepsilon_0$. Một chứng minh cho mọi $m$ sẽ phải gói tất cả chúng vào một chứng minh hữu hạn duy nhất. Nếu ta cho $\mathsf{PA}$ thêm một tiên đề, là công thức $\mathrm{TI}(\varepsilon_0, A)$ cho riêng công thức $A$ này, thì chứng minh trên cho ta ngay @eq:indp-goodstein.

::: pitfall pit:indp-for-each (Với từng số, và với mọi số)
“Với mỗi $m$, $\mathsf{PA}$ chứng minh $\varphi(\bar{m})$” là một khẳng định về vô hạn chứng minh. “Lý thuyết $\mathsf{PA}$ chứng minh $\forall m \, \varphi(m)$” là một khẳng định về một chứng minh. Khẳng định thứ hai kéo theo khẳng định thứ nhất. Câu @eq:indp-goodstein cho thấy khẳng định thứ nhất không kéo theo khẳng định thứ hai.
:::

Hãy so sánh điều này với tính phi mâu thuẫn của $\mathsf{PA}$ trong Chương 4. Ở đó $\mathsf{PA}$ cũng có thể kiểm tra từng số $p$ riêng lẻ và chứng minh rằng $p$ không phải là một chứng minh của một mâu thuẫn. Nó không thể chứng minh điều đó cho mọi $p$ cùng một lúc. Nhưng lý do thì khác. Chứng minh ở đó đi qua một câu mà nội dung là về các chứng minh của chính câu ấy. Ở đây lý do là sự tăng trưởng: một chứng minh của câu này sẽ cho ta một cận cho cơ số cuối, mà cơ số cuối thì không tuân theo cận nào như vậy.

::: check chk:indp-goodstein

1. Tính $t(0)$, $t(1)$ và các số thứ tự của chúng.
2. Chứng minh dùng $c > n$. Điều gì sẽ không ổn với các số bắt đầu $2_{n + 2}$, khi không có tháp thứ hai?
3. Trong công thức $A(a)$ có một lượng từ cho cơ số. Phần chứng minh tính lũy tiến của $A$ cần lượng từ này ở chỗ nào?
4. Bạn cần $\alpha$ nào trong phần 1 để xử lý mọi dãy Goodstein có số bắt đầu dưới 16 bằng một chứng minh chung?
:::
