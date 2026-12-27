---
title: "Các số làm bằng chứng"
source: content/F13-proof-theory/07-dialectica/03-dial-realizability.md
source_hash: "3b52504b"
translator: agent
reviewed_by: ""
---

Bằng chứng cho câu $E$ của @eq:dial-even là gì? Với mỗi $x$, nó phải cho ta biết một vế, “chẵn” hoặc “lẻ”, và một số $y$ là một nửa. Một chương trình có thể làm việc này. Năm 1945, Kleene hiểu điều đó theo đúng nghĩa đen: bằng chứng là một số, và bằng chứng cho “với mọi” và cho “nếu, thì” là số của một chương trình.

## Định nghĩa

Gọi $\langle a, b \rangle$ là mã của một cặp số và $(c)_0$, $(c)_1$ là hai phần của $c$, tất cả đều cho bởi các hàm đệ quy nguyên thủy. Như trong F5, $\varphi_e$ là hàm bộ phận mà chương trình có số $e$ tính. Câu “$\varphi_e(a)$ hiện thực hóa $B$” bao gồm cả khẳng định rằng $\varphi_e(a)$ xác định.

::: definition def:dial-realizability (Tính hiện thực hóa được) {lean="none: dự kiến làm trong math3-lean trên kiểu các mã của Mathlib"}
Cho $A$ là một câu trong ngôn ngữ của $\mathsf{HA}$ và $e$ là một số. **Tính hiện thực hóa được** (realizability) là quan hệ “$e$ hiện thực hóa $A$”, viết bằng ký hiệu là $e \mathrel{\mathbf{r}} A$. Quan hệ này được định nghĩa bằng đệ quy theo số phép nối và lượng từ trong $A$, như sau.

1. Ta có $e \mathrel{\mathbf{r}} (t = u)$ nếu đẳng thức $t = u$ đúng, và không có $e$ nào với $e \mathrel{\mathbf{r}} \bot$.
2. Ta có $e \mathrel{\mathbf{r}} (A \wedge B)$ nếu $(e)_0 \mathrel{\mathbf{r}} A$ và $(e)_1 \mathrel{\mathbf{r}} B$.
3. Ta có $e \mathrel{\mathbf{r}} (A \vee B)$ nếu $(e)_0 = 0$ và $(e)_1 \mathrel{\mathbf{r}} A$, hoặc $(e)_0 \ne 0$ và $(e)_1 \mathrel{\mathbf{r}} B$.
4. Ta có $e \mathrel{\mathbf{r}} (A \rightarrow B)$ nếu với mỗi số $a$ có $a \mathrel{\mathbf{r}} A$, số $\varphi_e(a)$ hiện thực hóa $B$.
5. Ta có $e \mathrel{\mathbf{r}} \forall x \, A(x)$ nếu với mỗi số $n$, số $\varphi_e(n)$ hiện thực hóa $A(\bar{n})$.
6. Ta có $e \mathrel{\mathbf{r}} \exists x \, A(x)$ nếu $(e)_1 \mathrel{\mathbf{r}} A(\bar{n})$ với $n = (e)_0$.

Một công thức $A(x_1, \dots, x_k)$ là *hiện thực hóa được* nếu có một hàm toàn phần tính được $g \colon \mathbb{N}^k \to \mathbb{N}$ sao cho $g(\vec{n})$ hiện thực hóa $A(\bar{n}_1, \dots, \bar{n}_k)$ với mọi $\vec{n}$. Với một câu, điều này có nghĩa là có một số nào đó hiện thực hóa câu ấy.
:::

Câu $\neg A$ là $A \rightarrow \bot$. Mệnh đề 4 nói rằng $e$ hiện thực hóa $\neg A$ nếu không có số nào hiện thực hóa $A$, và khi đó *mỗi* số $e$ đều hiện thực hóa $\neg A$. Vậy một vật hiện thực hóa (realizer) của một phủ định không mang thông tin nào. Điều này phù hợp với những gì ta đã thấy trong @ex:dial-even-negative.

::: example ex:dial-even-realizer (Một chương trình cho “chẵn hoặc lẻ”)
Mệnh đề 5 đòi hỏi một chương trình nhận $x$ và cho ra một vật hiện thực hóa của $\exists y \, (x = 2y) \vee \exists y \, (x = 2y + 1)$. Theo các mệnh đề 3 và 6, đầu ra có dạng $\langle s, \langle y, c \rangle \rangle$. Ở đây $s$ là vế, $y$ là nhân chứng, và $c$ hiện thực hóa một đẳng thức đúng, nên $c = 0$ là đủ. Gọi $\operatorname{rem}(x)$ là số dư của phép chia $x$ cho 2 và $\operatorname{half}(x)$ là thương. Mỗi chương trình $e$ có
$$ \varphi_e(x) = \bigl\langle \operatorname{rem}(x), \langle \operatorname{half}(x), 0 \rangle \bigr\rangle $$
hiện thực hóa $E$. Với $x = 7$, nó cho $\langle 1, \langle 3, 0 \rangle \rangle$: số 7 là lẻ, và $7 = 2 \cdot 3 + 1$.
:::

@fig:dial-realizability so sánh các mệnh đề này với hai cách đọc sẽ đến sau.

::: figure fig:dial-realizability {fig=f13-dial-realizability width=1.0}
Bằng chứng cho mỗi loại công thức, trong ba cách đọc của chương này. Cột thứ hai thuộc về mục này. Trong cột thứ ba (@sec:dial-modified), bằng chứng có một kiểu. Trong cột cuối (@sec:dial-interpretation), mỗi khẳng định có một nhân chứng và một thách thức.
:::

## Mỗi chứng minh cho ta một chương trình

Ta muốn chỉ ra rằng một phép suy dẫn trong $\mathsf{HA}$ chứa một vật hiện thực hóa. Để làm việc này, ta cần viết được các chương trình có biến. Cho $t(\vec{n}, a)$ là một hàm bộ phận tính được. Theo định lý s-m-n (@thm:halt-smn), có một hàm toàn phần tính được của $\vec{n}$, mà ta viết là $\Lambda a . \, t(\vec{n}, a)$, sao cho
$$ \varphi_{\Lambda a . \, t(\vec{n}, a)}(a) \simeq t(\vec{n}, a) . $$
Giá trị của hàm này là số của chương trình trong đó $\vec{n}$ đã được cố định. Ký hiệu $\simeq$ có nghĩa là hai vế đều không xác định, hoặc hai vế đều xác định và bằng nhau.

::: theorem thm:dial-realizability (Các định lý của số học Heyting hiện thực hóa được) {lean="none: Mathlib không có số học trực giác"}
Giả sử $A_1, \dots, A_m \vdash_{\mathsf{HA}} B$, và cho $\vec{x}$ là một danh sách biến chứa mọi biến tự do của $A_1, \dots, A_m$ và $B$. Khi đó có một hàm bộ phận tính được $t(\vec{n}, \vec{a})$ với tính chất sau: nếu $a_i \mathrel{\mathbf{r}} A_i(\bar{\vec{n}})$ với $i = 1, \dots, m$ thì $t(\vec{n}, \vec{a})$ xác định và hiện thực hóa $B(\bar{\vec{n}})$.

Nói riêng, mỗi định lý của $\mathsf{HA}$ đều hiện thực hóa được.
:::

::: proof
Trước hết là một nhận xét về các hạng thức. Nếu một hạng thức đóng $t$ có giá trị $n$ thì $A(t)$ và $A(\bar{n})$ có cùng các vật hiện thực hóa. Điều này được chứng minh bằng quy nạp theo $A$, vì mệnh đề 1 chỉ nhìn vào các giá trị.

Bây giờ ta quy nạp theo phép suy dẫn. Ta viết $\vec{a}$ cho các vật hiện thực hóa của các giả thiết mở và bỏ $\vec{n}$ đi ở những chỗ nó không có vai trò gì. Một tiền đề của một quy tắc có thể có những biến tự do không nằm trong $\vec{x}$. Ta cho các biến ấy giá trị 0. Giả thiết quy nạp cho ta các hàm $t$, $t_1$, $t_2$ ứng với các tiền đề.

- *Giả thiết $A_i$.* Lấy $t(\vec{a}) = a_i$.
- *Các quy tắc cho $\wedge$.* Với quy tắc đưa vào, lấy $\langle t_1, t_2 \rangle$. Với hai quy tắc loại bỏ, lấy $(t)_0$ và $(t)_1$.
- *Các quy tắc cho $\vee$.* Với các quy tắc đưa vào, lấy $\langle 0, t \rangle$ và $\langle 1, t \rangle$. Với quy tắc loại bỏ, cho $t$ ứng với tiền đề $A \vee B$, cho $t_1(\vec{a}, b)$ ứng với phép suy dẫn của $C$ từ $A$, và $t_2(\vec{a}, b)$ ứng với phép suy dẫn của $C$ từ $B$. Hãy tính $t(\vec{a})$. Nếu phần đầu của nó là 0 thì tính $t_1(\vec{a}, (t)_1)$. Nếu không thì tính $t_2(\vec{a}, (t)_1)$. Chỉ một trong hai giá trị được tính, vì giá trị kia có thể không xác định.
- *Các quy tắc cho $\rightarrow$.* Nếu $t_1(\vec{a}, b)$ ứng với một phép suy dẫn của $B$ từ giả thiết mở $A$ và các giả thiết khác thì lấy $\Lambda b . \, t_1(\vec{a}, b)$ cho $A \rightarrow B$. Với quy tắc loại bỏ, lấy $\varphi_{t_1(\vec{a})}(t_2(\vec{a}))$. Mệnh đề 4 nói rằng giá trị này xác định.
- *Quy tắc cho $\bot$.* Nếu mọi $a_i$ đều hiện thực hóa công thức của mình thì theo giả thiết quy nạp, $t(\vec{a})$ hiện thực hóa $\bot$. Không số nào làm được điều này. Vậy không có $\vec{a}$ nào như thế, và ta có thể lấy hằng số 0.
- *Các quy tắc cho $\forall$.* Nếu $t_1(\vec{n}, n, \vec{a})$ ứng với $A(x)$, trong đó $x$ có giá trị $n$, thì lấy $\Lambda n . \, t_1(\vec{n}, n, \vec{a})$. Cách lấy này đúng với mỗi $n$, vì $x$ không tự do trong các giả thiết mở. Với quy tắc loại bỏ có hạng thức $s$, lấy $\varphi_{t(\vec{a})}(s(\vec{n}))$, trong đó $s(\vec{n})$ là giá trị của $s$, và dùng nhận xét về các hạng thức.
- *Các quy tắc cho $\exists$.* Nếu $t$ ứng với $A(s)$ thì lấy $\langle s(\vec{n}), t \rangle$. Với quy tắc loại bỏ, cho $t$ ứng với $\exists x \, A(x)$ và $t_1(n, \vec{a}, b)$ ứng với phép suy dẫn của $C$ từ $A(x)$. Lấy $t_1((t)_0, \vec{a}, (t)_1)$.
- *Các quy tắc cho đẳng thức.* Với $s = s$, lấy 0. Nếu $t_1$ ứng với $s = s'$ và $t_2$ ứng với $A(s)$ thì lấy $t_2$: đẳng thức này đúng, nên các vật hiện thực hóa của $A(s)$ và của $A(s')$ là như nhau.
- *Các tiên đề.* Các đẳng thức định nghĩa đều đúng, và số 0 hiện thực hóa chúng. Hai tiên đề còn lại có dạng $P \rightarrow Q$ với một đẳng thức $P$, và mỗi khi $P$ đúng, mọi số đều hiện thực hóa $Q$. Vậy $\Lambda a . \, 0$ hiện thực hóa chúng.
- *Quy nạp.* Cho $t_1(\vec{a})$ ứng với $A(0)$ và $t_2(n, \vec{a}, b)$ ứng với phép suy dẫn của $A(S(x))$ từ $A(x)$. Đặt
$$ r(0, \vec{a}) = t_1(\vec{a}) , \qquad r(n + 1, \vec{a}) \simeq t_2(n, \vec{a}, r(n, \vec{a})) . $$ {#eq:dial-realizer-induction}
Hàm này là hàm bộ phận tính được. Nếu các $\vec{a}$ là các vật hiện thực hóa thì $r(n, \vec{a})$ xác định và hiện thực hóa $A(\bar{n})$ với mỗi $n$, bằng quy nạp theo $n$. Với kết luận $A(s)$, lấy $r(s(\vec{n}), \vec{a})$.

Với một định lý $B(\vec{x})$ không có giả thiết mở, hàm $t(\vec{n})$ là toàn phần và cho thấy rằng $B$ hiện thực hóa được.
:::

Chứng minh này là một cái bảng. Mỗi quy tắc của logic chuyển thành một bộ phận cơ bản của một ngôn ngữ lập trình: một cặp, một phép rẽ nhánh, một lời gọi hàm và, với quy nạp, một vòng lặp. Đây là tương ứng Curry-Howard (F7, Chương 3), lần này cho số học.

::: corollary cor:dial-church-rule (Quy tắc Church) {lean="none: Mathlib không có số học trực giác"}
Cho $\forall x \, \exists y \, A(x, y)$ là một câu mà $\mathsf{HA}$ chứng minh. Khi đó có các hàm toàn phần tính được $f$ và $g$ sao cho $g(n)$ hiện thực hóa $A(\bar{n}, \overline{f(n)})$ với mỗi $n$. Nếu $A$ không có lượng từ thì $A(\bar{n}, \overline{f(n)})$ đúng với mỗi $n$.
:::

::: proof
Giả sử $e$ hiện thực hóa câu này. Với mỗi $n$, số $c = \varphi_e(n)$ xác định, và $(c)_1$ hiện thực hóa $A(\bar{n}, \bar{y})$ với $y = (c)_0$. Vậy $f(n) = (\varphi_e(n))_0$ và $g(n) = (\varphi_e(n))_1$ là các hàm cần tìm. Nếu $A$ không có lượng từ thì một câu $A(\bar{n}, \bar{y})$ hiện thực hóa được là một câu đúng. Nếu nó sai thì $\mathsf{HA}$ sẽ chứng minh phủ định của nó bằng một phép tính (@lem:hilp-computes), và phủ định ấy sẽ hiện thực hóa được. Hai vật hiện thực hóa kết hợp lại sẽ cho một vật hiện thực hóa của $\bot$.
:::

Quy tắc Church thường nói nhiều hơn: có một chương trình $e$ sao cho chính $\mathsf{HA}$ chứng minh rằng $e$ tìm được một $y$ tốt với mỗi $x$. Chứng minh thường gặp dùng một dạng của tính hiện thực hóa được có kèm tính đúng, được hình thức hóa trong $\mathsf{HA}$.

Với $\mathsf{PA}$ ở chỗ của $\mathsf{HA}$, hệ quả này sai. Lý thuyết $\mathsf{PA}$ chứng minh rằng với mỗi chương trình $e$ có một $y$ sao cho “$y = 0$ và $e$ dừng trên $e$, hoặc $y = 1$ và $e$ không dừng trên $e$”. Một hàm tính được $f$ cho câu này sẽ quyết định bài toán dừng.

## Điều mà số học Heyting không chứng minh

Gọi $H(e)$ là công thức $\exists s \, \mathrm{Run}(e, e, s)$. Công thức này nói rằng chương trình $e$ dừng trên đầu vào $e$ (Mục 5.2).

::: corollary cor:dial-no-excluded-middle (Luật bài trung không đúng) {lean="none: Mathlib không có số học trực giác"}
Lý thuyết $\mathsf{HA}$ không chứng minh câu $D = \forall e \, \bigl( H(e) \vee \neg H(e) \bigr)$. Nhưng $\mathsf{PA}$ chứng minh câu này. Hơn nữa, $\mathsf{HA}$ với tiên đề $\neg D$ phi mâu thuẫn.
:::

::: proof
Giả sử một số $d$ hiện thực hóa $D$. Khi đó với mỗi $e$, số $c = \varphi_d(e)$ xác định. Nếu $(c)_0 = 0$ thì $(c)_1$ hiện thực hóa $H(\bar{e})$. Vậy phần đầu $s$ của $(c)_1$ làm cho $\mathrm{Run}(e, e, s)$ đúng, và $e$ dừng trên $e$. Nếu $(c)_0 \ne 0$ thì $(c)_1$ hiện thực hóa $\neg H(\bar{e})$, nên không số nào hiện thực hóa $H(\bar{e})$. Nếu $e$ dừng trên $e$ thì $\mathrm{Run}(e, e, s)$ sẽ đúng với một $s$ nào đó. Là một câu đúng không có lượng từ, nó là một định lý của $\mathsf{HA}$, nên nó có một vật hiện thực hóa $a$, và $\langle s, a \rangle$ sẽ hiện thực hóa $H(\bar{e})$. Vậy $e$ không dừng trên $e$. Ta thấy rằng $e \mapsto (\varphi_d(e))_0$ quyết định bài toán dừng, trái với @thm:halt-halting.

Vậy không số nào hiện thực hóa $D$, và theo @thm:dial-realizability, $\mathsf{HA}$ không chứng minh $D$. Theo mệnh đề 4, mỗi số đều hiện thực hóa $\neg D$. Nếu $\neg D \vdash_{\mathsf{HA}} \bot$ thì định lý sẽ cho một vật hiện thực hóa của $\bot$. Do đó $\mathsf{HA}$ với $\neg D$ phi mâu thuẫn.
:::

::: pitfall pit:dial-realized-true (Hiện thực hóa được không có nghĩa là đúng)
Câu $\neg D$ hiện thực hóa được, và nó sai đối với các số. Vậy “hiện thực hóa được” không có nghĩa là “đúng”. Nó có nghĩa là “đúng nếu mọi bằng chứng đều phải tính được”. Với các câu không có $\rightarrow$, $\neg$ và $\forall$, hai khái niệm này trùng nhau. Nếu bạn muốn có cả hai cùng một lúc, hãy thay đổi mệnh đề 4: một vật hiện thực hóa của $A \rightarrow B$ phải như ở trên, và ngoài ra $A \rightarrow B$ phải đúng. @exr:dial-disjunction-property dùng một phiên bản mạnh hơn, trong đó $\mathsf{HA}$ phải chứng minh $A \rightarrow B$.
:::

::: check chk:dial-realizability

1. Mô tả một vật hiện thực hóa của $\forall x \, \exists y \, (y = x \cdot x)$.
2. Cho $A$ là một đẳng thức sai. Những số nào hiện thực hóa $A \rightarrow B$? Mệnh đề nào cho câu trả lời?
3. Chứng minh của @thm:dial-realizability dùng việc một hàm có thể là hàm bộ phận ở chỗ nào?
:::
