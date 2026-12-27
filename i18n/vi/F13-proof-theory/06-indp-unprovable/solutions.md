---
title: "Lời giải"
source: content/F13-proof-theory/06-indp-unprovable/solutions.md
source_hash: "45f39fc8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:indp-opening

1. Cơ số 2: số $2$ với $\omega$. Cơ số 3: số $3 - 1 = 2$ với $2$. Cơ số 4: số $1$. Cơ số 5: số $0$. Cơ số cuối là 5.
2. Ta có $19 = 2^{2^2} + 2 + 1$ và $19 = 3^2 \cdot 2 + 1$.
3. Trong cơ số 11, ta được $11^2 \cdot 2 + 11 + 1 - 1 = 253$. Trong cơ số 12, ta được $12^2 \cdot 2 + 12 - 1 = 299$, tức là $12^2 \cdot 2 + 11$.
4. Đó là $2 + 1000 = 1002$.
:::

::: answer chk:indp-cichon

1. Số thứ tự là $\omega^2 \cdot 2 + \omega \cdot 2$, một số thứ tự giới hạn. Một bước giới hạn với số 5 cho $\omega^2 \cdot 2 + \omega + 6$, và bước kế tiếp cho $\omega^2 \cdot 2 + \omega + 5$ với số 6. Đây là $83 = 6^2 \cdot 2 + 6 + 5$. Số thứ tự của 41 là một số thứ tự kế tiếp, nên không có bước giới hạn nào.
2. Chỉ có $\omega^\omega = o_2(4)$. Trong cơ số 2, mọi hệ số ở mọi độ sâu đều là 1. Mã thứ nhất có hệ số 2, và mã thứ ba có hệ số 2 trong số mũ.
3. Ta có $4 = 3 + 1$, nên $o_3(4) = \omega + 1$ và $H_{\omega + 1}(3) = H_\omega(4) = 9$. Dãy là $4, 4, 4, 3, 2, 1, 0$ trong các cơ số $3, 4, \dots, 9$.
4. Để có $K(\gamma') \le b$. Nếu $\omega^\eta$ xuất hiện trong $\gamma$ thì hệ số của nó ở đó sẽ được cộng với $b$ số hạng mới, và tổng có thể lớn hơn $b$.
:::

::: answer chk:indp-goodstein

1. Ta có $t(0) = 2_2 + 2_1 = 4 + 2 = 6$ với $\omega^\omega + \omega = e_1 + e_0$, và $t(1) = 2_3 + 2_2 = 16 + 4 = 20$ với $\omega^{\omega^\omega} + \omega^\omega = e_2 + e_1$.
2. Cơ số cuối sẽ là $F_{e_n}(2)$. Với $n > 2$, số này nhỏ hơn $F_{e_n}(n)$, và phép so sánh với $F_{\varepsilon_0}(n)$ không thành công.
3. Số hạng tiếp theo $m'$ đứng trong cơ số $b + 1$. Giả thiết được dùng cho số thứ tự $\hat{o}(b + 1, m')$ trong cơ số này.
4. Cần $\alpha = o_2(16) = \omega^{\omega^\omega}$. Mọi số bắt đầu dưới 16 có số thứ tự nhỏ hơn.
:::

::: answer chk:indp-hydra

1. Gốc có hai con. Con bên trái có ba con: một cổ với một đầu, và hai đầu. Con bên phải có một đầu. Vậy có 4 đầu.
2. Trong tổng tại gốc, nhánh này có số thứ tự $\omega^3$. Sau nhát chặt có 4 nhánh, mỗi nhánh có hai đầu, nên $\omega^3$ được thay bằng $\omega^2 \cdot 4$.
3. Trong tổng thông thường, các số hạng bên trái có thể mất đi: $1 + \omega = \omega$. Với tổng này, việc chặt một đầu nằm trên gốc có thể không làm thay đổi số thứ tự.
4. Có. Mỗi nhát chặt làm cho số thứ tự nhỏ đi, và điều này cũng đúng với nhát chặt thứ hai của một bước. Nếu chỉ còn một đầu thì anh ta chỉ cần một nhát chặt.
:::

::: answer chk:indp-hydra-unprovable

1. Ta có $(\omega + 1, 1) \to (\omega, 2) \to (3, 3) \to (2, 4) \to (1, 5) \to (0, 6)$. Đó là 5 bước.
2. Ta có $B_{\omega \cdot 2 + 1}(1) = B_{\omega \cdot 2}(2) = 2^2 \cdot 4 - 2 = 14$.
3. Ở chỗ bắt đầu phép quy nạp: $B_0(n) = n$ còn $H_0(n + 1) = n + 1$.
4. Không. Đẳng thức này chỉ nói về đầu bên phải, và một nhát chặt ở bên trái cho một mã khác. Trận đấu kết thúc theo @thm:indp-hydra-ends, là định lý đúng với mỗi chiến lược.
:::

::: answer chk:indp-ramsey

1. Các tập $\{1\}$, $\{2, 3\}$ và $\{0\}$ lớn tương đối. Tập $\{5, 6, 7, 8\}$ chỉ có 4 phần tử và không lớn tương đối.
2. Đó là $N = 5$. Với $N = 4$, hãy tô 2 bằng một màu và tô 3, 4 bằng màu kia. Với $N = 5$, nếu có một số cùng màu với 2 thì hai số ấy lập thành một tập lớn tương đối. Nếu không thì $\{3, 4, 5\}$ có cùng một màu.
3. Màu của $\{x_i\} \cup s$ phải chỉ phụ thuộc vào $x_i$. Đây là một mệnh đề về các tập có phần tử nhỏ nhất $x_i$, mà $f_0$ chỉ biết các tập có phần tử nhỏ nhất $x_0$.
4. Ở bước 4. Phần tử nhỏ nhất $a$ của $H$ có thể là một số bất kỳ, và $H$ phải có ít nhất $a$ phần tử.
:::

::: answer chk:indp-paris-harrington

1. Số mũ thứ nhất là 3: tại $\omega^\omega$ các hệ số bằng nhau, và tại $\omega^3$ chúng là 2 và 1. Số mũ thứ hai là $\omega + 1$, có hệ số 1 trong mã thứ nhất và hệ số 0 trong mã thứ hai.
2. Với $\{5, 6, 7\}$, các chỗ sai khác là 1 và 0, nên màu là $>$. Với $\{3, 5, 6\}$, chúng là 0 và 1, nên màu là $<$.
3. Mã cho cơ số $n$ là $e_d$, và mã này không ở dưới $e_d$. Khẳng định trong bước 2 của bổ đề sẽ sai đối với hàng 0.
4. Chỉ những tập $\{x_j, x_{j + 1}, \dots, x_{j + d + 1}\}$ gồm các phần tử đứng cạnh nhau trong $H$.
:::

::: answer chk:indp-outlook

1. Cây này không nhúng được vào hình sao. Ảnh của ba nút phải nằm nối tiếp nhau trên một đường đi từ gốc, mà một đường đi như vậy trong hình sao chỉ có hai nút. Nó nhúng được vào đường đi có năm nút.
2. Ta có $|1000|_1 = 10$, $|1000|_2 = 4$ và $|1000|_3 = 3$. Giá trị tiếp theo là 2, nên $\operatorname{inv}(1000) = 4$.
3. Câu thứ hai và câu thứ ba. Với các số nguyên tố sinh đôi: với mỗi $x$ có một $y > x$ sao cho $y$ và $y + 2$ là số nguyên tố. Không ai có thể cho trước một cận của số $y$ này, vì giả thuyết còn mở. Trong giả thuyết Goldbach, hai số nguyên tố nhỏ hơn số chẵn. Vậy một chương trình có thể kiểm tra mọi cặp, và câu này có dạng “với mọi $x$, $R(x)$”.
:::

::: answer chk:indp-computing

1. Cơ số. Nó có mặt ở các bước giới hạn, nơi $\omega$ được thay bằng cơ số cộng 1.
2. Số thứ tự không bị ảnh hưởng, vì tổng tự nhiên không phụ thuộc vào thứ tự các số hạng. Đẳng thức @eq:indp-right-cut thì bị ảnh hưởng: nếu $q$ có các nhánh khác thì con hydra mới không nhất thiết được sắp thứ tự. Trước hết, Hercules dùng hết nhánh bị thương, vẫn đứng ở bên phải. Sau đó, đầu bên phải thuộc về một nhánh cũ hơn và lớn hơn, chứ không thuộc về một bản sao.
3. Có 21 cặp và $2^{21} = 2\,097\,152$ phép tô màu.
:::

## Bài tập

::: solution exr:indp-from-five

| Cơ số | Số | Số thứ tự |
| --- | --- | --- |
| 2 | $5 = 2^2 + 1$ | $\omega^\omega + 1$ |
| 3 | $27 = 3^3$ | $\omega^\omega$ |
| 4 | $255 = 4^3 \cdot 3 + 4^2 \cdot 3 + 4 \cdot 3 + 3$ | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 3$ |
| 5 | $467 = 5^3 \cdot 3 + 5^2 \cdot 3 + 5 \cdot 3 + 2$ | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 2$ |
| 6 | $775 = 6^3 \cdot 3 + 6^2 \cdot 3 + 6 \cdot 3 + 1$ | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 1$ |
:::

::: solution exr:indp-small-ordinals
Số $5 = 2^2 + 1$ cho $\omega^\omega + 1$, và $6 = 2^2 + 2$ cho $\omega^\omega + \omega$. Số $7$ cho $\omega^\omega + \omega + 1$. Số $8 = 2^{2 + 1}$ cho $\omega^{\omega + 1}$, số $9$ cho $\omega^{\omega + 1} + 1$, và $10$ cho $\omega^{\omega + 1} + \omega$. Các số chẵn 6, 8 và 10 cho các số thứ tự giới hạn.
:::

::: solution exr:indp-two-heads
Con hydra có số thứ tự $\omega^2$. Ở giai đoạn 1, Hercules chặt một trong hai đầu, và ở giai đoạn 2, con hydra có hai cổ: $\omega \cdot 2$. Nhát chặt ở giai đoạn 2 cho $\omega + 3$ ở giai đoạn 3. Ba nhát chặt các đầu nằm trên gốc dẫn đến $\omega$ ở giai đoạn 6. Nhát chặt ở giai đoạn 6 cho 7 đầu nằm trên gốc ở giai đoạn 7, và sau 7 bước nữa, trận đấu đã xong ở giai đoạn 14. Vậy trận đấu có 13 bước. Ba nhát chặt trúng một đầu không nằm trên gốc là ở các giai đoạn 1, 2 và 6.
:::

::: solution exr:indp-large-subsets
Với phần tử nhỏ nhất 1, mọi tập đều được tính: 16 tập. Với 2, phải có ít nhất một phần tử nữa trong số 3, 4, 5: 7 tập. Với 3, chỉ $\{3, 4, 5\}$ đủ lớn: 1 tập. Với 4 hoặc 5, không còn đủ số. Tổng là 24.
:::

::: solution exr:indp-last-phase

1. Nếu số hạng $g$ ít nhất bằng $b$ thì một lũy thừa $b^e$ với $e \ge 1$ xuất hiện trong biểu diễn của nó. Phép nâng cơ số làm cho lũy thừa này lớn lên, nên $B_b(g) \ge g + 1$, và số hạng tiếp theo ít nhất bằng $g$. Nếu $0 < g < b$ thì $g$ là một chữ số, $B_b(g) = g$, và số hạng tiếp theo là $g - 1$.
2. Gọi $g \ge b$ là số hạng này. Số hạng tiếp theo $B_b(g) - 1$ nhỏ hơn cơ số $b + 1$ của nó, nên $B_b(g) \le b + 1$. Phép nâng cơ số tăng ngặt theo @lem:oar-hereditary, và $B_b(b) = b + 1$. Vậy $g \le b$, và $g = b$.
3. Số hạng tiếp theo là $b$ trong cơ số $b + 1$. Từ đó mỗi bước trừ 1, và số hạng 0 xuất hiện ở cơ số $2b + 1$. Nếu một số hạng nhỏ hơn cơ số của nó thì mọi số hạng về sau cũng vậy. Vậy theo phần 1, các số hạng không giảm cho đến cơ số $b$, và sau cơ số $b + 1$ chúng giảm. Do đó $b$ là số hạng lớn nhất. Với số bắt đầu 4, ta có $L = 3 \cdot 2^{402\,653\,211} - 1$, và số hạng lớn nhất là $(L - 1)/2 = 3 \cdot 2^{402\,653\,210} - 1$.
:::

::: solution exr:indp-other-bases

1. Đặt $\alpha = o_{b_i}(m_i)$, trong đó $m_i > 0$ là số hạng. Các hệ số của nó nhiều nhất bằng $b_i - 1 \le b_{i + 1} - 1$. Vậy theo @eq:indp-back, số $v_{b_{i + 1}}(\alpha)$ có số thứ tự $\alpha$ trong cơ số $b_{i + 1}$. Số hạng tiếp theo nhỏ hơn số này 1 đơn vị, và vì $o_{b_{i + 1}}$ tăng ngặt nên số thứ tự của nó nhỏ hơn $\alpha$. Vậy các số thứ tự giảm cho đến khi số hạng là 0.
2. Với cơ số không đổi 2, mỗi bước chỉ trừ 1, và có 3 bước. Với $b_i = 2^{i + 1}$, các số hạng là $3 = 2 + 1$ trong cơ số 2, rồi $4$ trong cơ số 4, rồi $8 - 1 = 7$ trong cơ số 8. Từ đó mỗi bước trừ 1. Vậy có $2 + 7 = 9$ bước.
3. Không. Sau một bước, số hạng là $b_1$ trong cơ số $b_1$, và sau hai bước, số hạng là $b_2 - 1$. Đây là một chữ số, nên có $b_2 + 1$ bước, và đối thủ có thể chọn $b_2$ lớn tùy ý. Mỗi dãy riêng lẻ thuộc loại này đều hữu hạn, và không có cận chung nào.
:::

::: solution exr:indp-hardy-omega-one

1. Ta có $(\omega + 1, 2) \to (\omega, 3) \to (4, 3) \to (3, 4) \to (2, 5) \to (1, 6) \to (0, 7)$. Các số hạng của dãy là $\omega + 1$, $\omega$, $3$, $2$, $1$, $0$ trong các cơ số từ 2 đến 7. Trạng thái $(4, 3)$ còn thừa. Nó đến từ bước giới hạn, mà bước này chỉ chuẩn bị cho phép trừ trong bước từ cơ số 3 sang cơ số 4.
2. Ta có $o_b(m) = \omega \cdot a + c$. Theo @thm:indp-cichon, cơ số cuối là $H_{\omega \cdot a}(H_c(b))$ với $H_c(b) = b + c$. Vì $H_\omega(x) + 1 = 2(x + 1)$, hàm $H_{\omega \cdot a}$ nhân đôi $x + 1$ tất cả $a$ lần. Vậy cơ số cuối là $2^a (b + c + 1) - 1$.
3. Với $a = c = 9$ và $b = 10$, cơ số cuối là $2^9 \cdot 20 - 1 = 10\,239$. Số bước là $10\,229$.
:::

::: solution exr:indp-star-hydra

1. Việc chặt đầu trên một cổ ở giai đoạn $n_i$ biến cổ này thành $n_i + 1$ đầu nằm trên gốc. Mọi đầu này đều phải bị chặt, và không có gì mọc ra từ chúng. Vậy số bước là $c + (n_1 + 1) + \dots + (n_c + 1)$.
2. Ta luôn có $n_i \ge i$. Nếu Hercules chặt các đầu trên các cổ trước thì $n_i = i$ với mọi $i$, và đây là trận đấu ngắn nhất, với $2c + c(c + 1)/2 = c(c + 5)/2$ bước. Với trận dài nhất, ta cần một cận trên cho các $n_i$. Trước giai đoạn $n_{i + 1}$, Hercules đã chặt $i$ nhát trên các cổ, và nhiều nhất $n_1 + 1, \dots, n_i + 1$ nhát vào các đầu mới nằm trên gốc. Vậy
$$ n_{i + 1} \le 1 + i + \sum_{j = 1}^i (n_j + 1) = 1 + \sum_{j = 1}^i (n_j + 2) . $$
Từ đó suy ra $n_i + 2 \le 3 \cdot 2^{i - 1}$ bằng quy nạp theo $i$: vế phải nhiều nhất bằng $1 + 3(2^i - 1) = 3 \cdot 2^i - 2$. Dấu bằng xảy ra với mọi $i$ nếu anh ta luôn dọn sạch gốc trước. Khi đó số bước là
$$ \sum_{i = 1}^c (n_i + 2) = 3 (2^c - 1) = 3 \cdot 2^c - 3 . $$
:::

::: solution exr:indp-stupid

1. Nhát chặt đầu tiên là bắt buộc. Nó cho hai cổ ở giai đoạn 2, và ở giai đoạn 2 chỉ có các đầu trên các cổ. Vậy $n_1 = 2$ theo ký hiệu của @exr:indp-star-hydra, và sau nhát chặt này có ba đầu nằm trên gốc và một cổ. Đầu trên cổ thứ hai bị chặt ở giai đoạn $n_2 \in \{3, 4, 5, 6\}$, sau khi 0, 1, 2 hoặc 3 đầu trong số ba đầu ấy đã bị chặt. Số bước là $1 + (n_1 + 2) + (n_2 + 2) = n_2 + 7$. Vậy các độ dài là 10, 11, 12 và 13. Với trận dài nhất, anh ta dọn sạch gốc trước khi động đến một cổ.
2. Sau nhát chặt đầu tiên có $s + 1$ cổ ở giai đoạn $s + 1$. Công thức của bài tập trước trở thành $1 + \sum_{i = 1}^{s + 1} (n_i + 2)$ với $n_1 = s + 1$. Trong trận đấu ngắn nhất, $n_i = s + i$, và số bước là
$$ 1 + (s + 1)(s + 2) + \frac{(s + 1)(s + 2)}{2} = 1 + \frac{3 (s + 1)(s + 2)}{2} . $$
Với trận dài nhất, cận của bài tập trước trở thành $n_i + 2 \le (s + 3) 2^{i - 1}$, và dấu bằng xảy ra nếu anh ta luôn dọn sạch gốc trước. Số bước là
$$ 1 + (s + 3)(2^{s + 1} - 1) = 2^{s + 1}(s + 3) - s - 2 = B_{\omega^2}(s) - s . $$
Với $s = 1$, ta được 10 và 13. Độ dài của trận ngắn nhất tăng như một đa thức bậc 2, còn độ dài của trận dài nhất tăng nhanh hơn $2^s$.
:::

::: solution exr:indp-embedding

1. Ta dùng quy nạp theo số nút của $S$. Nếu $S$ có một nút thì số thứ tự của nó là 0. Cho $S$ có gốc $r$ với các nhánh $S_1, \dots, S_k$, gọi $f$ là phép nhúng, và đặt $t = f(r)$. Mỗi nút $x$ của $S$ có $r \wedge x = r$, nên $t \wedge f(x) = t$. Vậy $f(x)$ nằm phía trên $t$ hoặc chính là $t$. Nếu $x$ và $y$ thuộc hai nhánh khác nhau thì $f(x) \wedge f(y) = f(x \wedge y) = t$. Vậy $f(x)$ và $f(y)$ thuộc hai nhánh khác nhau tại $t$. Nếu $x$ và $y$ thuộc cùng một nhánh thì $x \wedge y \ne r$ và $f(x) \wedge f(y) \ne t$, nên ảnh của chúng thuộc cùng một nhánh. Vậy $f$ nhúng các cây $S_i$ vào các nhánh khác nhau $T_1, \dots, T_k$ tại $t$. Theo giả thiết quy nạp, $\operatorname{ord}(S_i) \le \operatorname{ord}(T_i)$, trong đó $\operatorname{ord}$ là số thứ tự. Tổng tự nhiên tăng theo từng chỗ, nên
$$ \operatorname{ord}(S) = \omega^{\operatorname{ord}(S_1)} \oplus \dots \oplus \omega^{\operatorname{ord}(S_k)} \le \omega^{\operatorname{ord}(T_1)} \oplus \dots \oplus \omega^{\operatorname{ord}(T_k)} \le \beta , $$
   trong đó $\beta$ là số thứ tự của nút $t$ trong $T$. Nếu $y$ là một con của $x$ và có số thứ tự $\eta$ thì số thứ tự của $x$ ít nhất bằng $\omega^\eta \ge \eta$. Vậy khi đi từ $t$ xuống gốc, các số thứ tự không giảm, và $\beta \le \operatorname{ord}(T)$.
2. Lấy $S$ là một gốc với hai đầu, và lấy $T$ là một đường đi có ba nút với gốc ở một đầu. Các số thứ tự là $2$ và $\omega$. Trong $T$ không có nút nào có hai nhánh, nên $S$ không nhúng được.
3. Theo @thm:indp-hydra-ends, một con hydra đứng sau trong trận đấu có số thứ tự nhỏ hơn. Theo phần 1, không con hydra nào đứng trước nhúng được vào nó.
:::

::: solution exr:indp-finite-ramsey

1. Giả sử với một số $k$, $c$ và $m$ nào đó, mỗi $N$ có một phép tô màu không có tập thuần nhất nào với $m$ phần tử. Các bước 1 đến 3 trong chứng minh của @thm:indp-paris-harrington-true vẫn dùng được với nghĩa này của từ “xấu”, vì thu hẹp của một phép tô màu xấu lại là xấu. Vậy có một phép tô màu $F$ của mọi tập con $k$ phần tử của $\{1, 2, 3, \dots\}$ sao cho mỗi thu hẹp trên $\{1, \dots, N\}$ đều xấu. Theo @thm:indp-ramsey, có một tập vô hạn thuần nhất đối với $F$. Tập gồm $m$ phần tử đầu tiên của nó thuần nhất đối với một thu hẹp nào đó. Đây là một mâu thuẫn.
2. Một số $N$ với $[1, N] \to_* (m)^k_c$ có tính chất này, vì tập thuần nhất ở đó có ít nhất $m$ phần tử, và mỗi tập con của một tập thuần nhất đều thuần nhất.
:::

::: solution exr:indp-pigeonhole-formulas
Ta làm việc trong $\mathsf{PA}$. Giả sử các giả thiết đúng và không có $i < c$ nào mà công thức $A(x) \wedge F(x, i)$ không bị chặn. Vậy với mỗi $i < c$ có một $y$ sao cho không có $x > y$ nào thỏa mãn $A(x) \wedge F(x, i)$. Ta chỉ ra bằng quy nạp theo $j$ rằng: *nếu $j \le c$ thì có một $y$ chung sao cho với mọi $i < j$, không có $x > y$ nào thỏa mãn $A(x) \wedge F(x, i)$.* Với $j = 0$, lấy $y = 0$. Từ $j$ đến $j + 1$, lấy số lớn hơn trong hai số: số $y$ cho $j$ và số $y$ cho riêng $i = j$.

Với $j = c$, có một $y$ dùng được cho mọi $i < c$. Vì $A$ không bị chặn, có một $x > y$ với $A(x)$. Số này có một $i < c$ với $F(x, i)$, và đó là một mâu thuẫn.

Phép quy nạp là cho công thức “$j \le c \rightarrow \exists y \, \forall i < j \, \forall x > y \; \neg ( A(x) \wedge F(x, i) )$”, một công thức chứa $A$ và $F$. Vậy phép tô màu có càng nhiều lượng từ thì phép quy nạp càng mạnh.
:::

::: solution exr:indp-smallest-member

1. Lấy $n = 2$. Mỗi tập $H \subseteq \{2, \dots, N\}$ có nhiều nhất $\max H - 1$ phần tử. Vậy không tập nào thỏa mãn điều kiện, và không $N$ nào dùng được.
2. Chỉ bước 4 trong chứng minh của @thm:indp-paris-harrington-true thay đổi. Đặt $a = \min H$, và cho $H'$ gồm $\max(f(a), m, 1)$ phần tử đầu tiên của $H$.
3. Có. Gọi $a_2$ là phần tử nhỏ thứ hai của $H$. Lấy $\max(a_2, m, 2)$ phần tử đầu tiên của $H$. Cỡ được phép phụ thuộc vào bất kỳ phần hữu hạn nào ở đầu của $H$, vì $H$ vô hạn.
4. Không có điều kiện nào về các phần tử, chỉ có $|H| \ge m$. Lý thuyết $\mathsf{PA}$ chứng minh định lý này, như @sec:indp-ramsey đã nói.
:::

::: solution exr:indp-good-colourings
Có 24 phép tô màu xấu. Phép kiểm thử của `examples/F13/largesets` tìm ra con số này.

Mỗi phép trong số đó ứng với hai số khác nhau $a$ và $b$ lấy từ 4, 5, 6, 7. Gọi hai màu là đỏ và xanh thì khuôn mẫu là như sau.

- Cặp $\{2, 3\}$ có màu đỏ.
- Hai cặp $\{2, a\}$ và $\{3, b\}$ có màu đỏ, và mọi cặp khác có dạng $\{2, x\}$ hoặc $\{3, x\}$ với $x \ge 4$ có màu xanh.
- Cặp $\{a, b\}$ có màu xanh, và mọi cặp khác của 4, 5, 6, 7 có màu đỏ.

Có $4 \cdot 3 = 12$ cách chọn $(a, b)$ và 2 cách chọn tên cho các màu. Như vậy có 24 phép.

*Chứng minh.* Một bộ ba có phần tử nhỏ nhất 2 hoặc 3 thì lớn tương đối, nên không bộ ba nào như vậy được phép thuần nhất. Trong các số 4, 5, 6, 7, một bộ ba thuần nhất thì được phép, còn cả tập thì không được phép thuần nhất. Cho $\{2, 3\}$ có màu đỏ, gọi $R_2$ là tập các $x \ge 4$ mà $\{2, x\}$ có màu đỏ, và gọi $R_3$ là tập tương tự cho 3. Các bộ ba $\{2, 3, x\}$ cho thấy $R_2$ và $R_3$ không có phần tử chung nào. Các bộ ba $\{2, x, y\}$ cho thấy mọi cặp trong $R_2$ có màu xanh và mọi cặp nằm ngoài $R_2$ có màu đỏ. Điều tương tự đúng với $R_3$. Mà $R_2$ nằm ngoài $R_3$, nên các cặp của $R_2$ vừa đỏ vừa xanh. Vậy $R_2$ có nhiều nhất một phần tử, và $R_3$ cũng vậy. Nếu $R_2$ rỗng thì mọi cặp của các số từ 4 đến 7 có màu đỏ, và như vậy là không được phép. Vậy $R_2 = \{a\}$ và $R_3 = \{b\}$ với $a \ne b$. Mọi cặp không chứa $a$ có màu đỏ, và mọi cặp không chứa $b$ có màu đỏ. Chỉ còn lại $\{a, b\}$, và cặp này phải có màu xanh. Theo chiều ngược lại, một phép tô màu có dạng này không có bộ ba thuần nhất nào chứa 2 hoặc 3, và $\{4, 5, 6, 7\}$ có hai màu. Vậy phép tô màu ấy là xấu.
:::

::: solution exr:indp-lean-values
Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib. Nó không có `sorry` nào và chỉ dùng các tiên đề chuẩn của Lean. Phép đệ quy cho phép nâng cơ số đi vào các chữ số và vào các số mũ. Ta cho nó một giới hạn độ sâu, để Lean thấy ngay rằng nó kết thúc. Giới hạn $2n$ đủ lớn với mỗi cơ số từ 2 trở đi. Nếu $n$ có một chữ số khác 0 tại số mũ $i$ thì $n \ge 2^i$. Phép đệ quy cần $i + 1$ lần gọi để đến chữ số này và đến số mũ của nó, và nhiều nhất $2i$ lần gọi nữa cho phép nâng cơ số của $i$. Và $3i + 1 \le 2 \cdot 2^i \le 2n$.

```lean
import Mathlib.Data.Nat.Notation

/-- The second argument is a limit for the depth of the recursion. The digits of `n` in base `b`
stand at the exponents `i`, `i + 1`, and so on. -/
def bumpFrom (b : ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, _, _ => 0
  | d + 1, n, i =>
    if n = 0 then 0
    else n % b * (b + 1) ^ bumpFrom b d i 0 + bumpFrom b d (n / b) (i + 1)

def bump (b n : ℕ) : ℕ := bumpFrom b (2 * n) n 0

/-- The first `k` terms of the sequence from `m` in base `b`. -/
def goodstein : ℕ → ℕ → ℕ → List ℕ
  | 0, _, _ => []
  | k + 1, b, m => m :: goodstein k (b + 1) (bump b m - 1)

example : goodstein 8 2 4 = [4, 26, 41, 60, 83, 109, 139, 173] := by decide

example : goodstein 6 2 3 = [3, 3, 3, 2, 1, 0] := by decide

example : bump 2 100 = 3 ^ (3 ^ 3 + 3) + 3 ^ (3 ^ 3 + 1) + 3 ^ 3 := by decide

theorem bumpFrom_zero (b d i : ℕ) : bumpFrom b d 0 i = 0 := by
  cases d <;> simp [bumpFrom]

theorem bump_of_lt {b n : ℕ} (h : n < b) : bump b n = n := by
  cases n with
  | zero => exact bumpFrom_zero b _ 0
  | succ n =>
    have e : 2 * (n + 1) = 2 * n + 1 + 1 := by omega
    simp [bump, e, bumpFrom, Nat.mod_eq_of_lt h, Nat.div_eq_of_lt h]
```
:::

::: solution exr:indp-square-by-hand

1. Trong cơ số $x$, số hạng là $M + x$, trong đó $M$ thuộc về $\gamma$. Số hạng tiếp theo là $M' + x$ trong cơ số $x + 1$, trong đó $M'$ có được từ $M$ bằng phép nâng cơ số, và bây giờ $x$ là một chữ số. Sau $x$ bước nữa, chữ số này là 0. Vậy số thứ tự $\gamma$ xuất hiện ở cơ số $x + 1 + x = 2x + 1$.
2. Ta áp dụng phần 1 tất cả $e$ lần, và mỗi lần $x + 1$ được nhân đôi. Vậy $\gamma$ xuất hiện ở cơ số $2^e (x + 1) - 1$.
3. Trong cơ số $x$, số hạng là $M + x^2$. Số hạng tiếp theo là $M' + (x + 1)^2 - 1 = M' + x (x + 1) + x$ trong cơ số $x + 1$. Số thứ tự của nó là $\gamma + \omega \cdot x + x$. Sau $x$ bước, chữ số $x$ được dùng hết, và số thứ tự là $\gamma + \omega \cdot x$ trong cơ số $2x + 1$. Theo phần 2, số thứ tự $\gamma$ xuất hiện ở cơ số $2^x (2x + 2) - 1 = 2^{x + 1}(x + 1) - 1$.
4. Số 26 trong cơ số 3 có số thứ tự $\omega^2 \cdot 2 + \omega \cdot 2 + 2$. Sau hai bước, chữ số được dùng hết, và ta có $\omega^2 \cdot 2 + \omega \cdot 2$ trong cơ số 5. Theo phần 1, $\omega^2 \cdot 2 + \omega$ xuất hiện ở cơ số 11 và $\omega^2 \cdot 2$ xuất hiện ở cơ số 23. Theo phần 3, $\omega^2$ xuất hiện ở cơ số
$$ 2^{24} \cdot 24 - 1 = 3 \cdot 2^{27} - 1 = 402\,653\,183 , $$
   và 0 xuất hiện ở cơ số
$$ 2^{402\,653\,184} \cdot 402\,653\,184 - 1 = 3 \cdot 2^{27} \cdot 2^{402\,653\,184} - 1 = 3 \cdot 2^{402\,653\,211} - 1 . $$
:::

::: solution exr:indp-ph-pairs

1. Từ “giàu” trong chứng minh của @thm:indp-paris-harrington-true viết được thành một công thức về các mã số của các phép tô màu hữu hạn. Bước 2 của chứng minh ấy dùng các cận cho hữu hạn số $M_f$. Lý thuyết $\mathsf{PA}$ tìm được một cận chung bằng một phép quy nạp như trong @exr:indp-pigeonhole-formulas. Vậy $\mathsf{PA}$ chứng minh rằng có một phép tô màu giàu cho $n$, và mỗi phép tô màu giàu cho $N$ có một mở rộng giàu cho $N + 1$. Cho $s$ là một dãy $(f_n, \dots, f_N)$ sao cho $f_n$ là phép tô màu giàu cho $n$ có mã số nhỏ nhất và mỗi $f_{i + 1}$ là mở rộng giàu của $f_i$ có mã số nhỏ nhất. Bằng quy nạp theo $N$, có đúng một dãy như vậy. Cho $F(x, y, i)$ nói rằng: trong dãy với $N = y$, phép tô màu cuối cùng cho cặp $\{x, y\}$ màu $i$, trong đó $x < y$. Đây là công thức cần tìm.
2. Một danh sách hữu hạn $x_0, c_0, x_1, c_1, \dots, x_{i - 1}, c_{i - 1}$ mô tả tập
$$ X_i = \{ x \ge n : x > x_j \text{ và } F(x_j, x, c_j) \text{ với mọi } j < i \} . $$
   Cho $P(s)$ nói rằng: $s$ là một danh sách như vậy, mỗi $x_j$ là phần tử nhỏ nhất của $X_j$, và $c_j$ là màu nhỏ nhất mà với màu ấy $X_{j + 1}$ không bị chặn. Ta chỉ ra bằng quy nạp theo $i$ rằng có đúng một danh sách như vậy với $i$ cặp, và tập $X_i$ của danh sách này không bị chặn. Nếu $X_i$ không bị chặn, gọi $x_i$ là phần tử nhỏ nhất của nó. Mỗi phần tử $x$ của $X_i$ lớn hơn $x_i$ được tô bằng màu của $\{x_i, x\}$. Theo @exr:indp-pigeonhole-formulas, có một màu xuất hiện ở một tập không bị chặn các phần tử này. Công thức của phép quy nạp là cố định, và nó chứa $F$ và từ “không bị chặn”.
3. Các số $x_i$ lập thành một tập không bị chặn, và $x_i$ có màu $c_i$. Theo @exr:indp-pigeonhole-formulas, có một màu $d$ sao cho tập các $x_i$ với $c_i = d$ không bị chặn. Mọi cặp các số như vậy có màu $d$. Gọi $a$ là số nhỏ nhất trong chúng, và gọi $H'$ là tập gồm $\max(a, m, 1)$ số đầu tiên trong chúng. Bằng quy nạp, tập hữu hạn này tồn tại dưới dạng một mã số. Nó lớn tương đối, có ít nhất $m$ phần tử, và thuần nhất đối với thu hẹp của $F$ về $N = \max H'$. Đây là một mâu thuẫn, vì thu hẹp ấy xấu.

   Với một $k$ cố định, ta dùng $k - 1$ vòng thuộc loại này, và mỗi vòng làm cho các công thức dài hơn. Với mọi $k$ cùng một lúc thì không có một công thức chung nào cho phép quy nạp. Nếu có một chứng minh chung thì đó sẽ là một chứng minh của nguyên lý Paris-Harrington, trái với @thm:indp-paris-harrington.
:::

::: solution exr:indp-ph-goodstein

1. Theo các tính chất của một bước trong chứng minh của @prop:indp-each-start, $B_b$ là hàm tăng: nếu $m \le m'$ thì các số thứ tự trong cơ số $b + 1$ của hai số sau phép nâng cơ số là $\hat{o}(b, m) \preceq \hat{o}(b, m')$, và do đó $B_b(m) \le B_b(m')$. Hàm $x \mathbin{\dot{-}} 1$ cũng tăng. Khẳng định suy ra bằng quy nạp theo $j$.
2. Gọi $\alpha_x$ là mã của số hạng trong cơ số $x$, với mọi $x \ge n$. Theo giả thiết, không số hạng nào là 0. Vậy theo các tính chất của một bước, $\mathsf{PA}$ chứng minh rằng $\alpha_{x + 1} \prec \alpha_x$ với mọi $x \ge n$. Bằng quy nạp theo $m$, mọi hệ số trong $\hat{o}(x, m)$ nhỏ hơn $x$, và bằng quy nạp theo $d$, mã ở chỗ bắt đầu là $e_d$. Với mỗi $M$, ta có phép tô màu các tập con có $d + 2$ phần tử của $\{n + 1, \dots, M\}$, và phép tô màu này có một mã số. Các hàm $\delta$ và $K$ đệ quy nguyên thủy, còn (D1) và (D2) suy ra từ định nghĩa của phép so sánh (@prop:onot-arithmetization). Chứng minh của bổ đề dùng một phép quy nạp theo $r$ cho khẳng định của bước 2, với một công thức chỉ có các lượng từ bị chặn. Nó dùng các phép quy nạp theo $j$ cho việc “tăng ngặt” và cho các hệ số. Và nó dùng việc $q + 1$ số khác nhau không thể đều ở dưới $q$. Tất cả những thứ này đều có trong $\mathsf{PA}$. Việc các mã được sắp thứ tự tốt không được dùng ở đâu cả. Trong bài, việc ấy chỉ cho ta cơ số cuối $L$, còn ở đây không có cơ số cuối nào.
3. Theo nguyên lý, có một $N$ với
$$ [n + 1 + 2d, \; N] \to_* (d + 3)^{d + 2}_{c} , \qquad c = 3^d . $$
   Ta có thể lấy $N$ lớn tùy ý, nên đặt $M = N - 2d > n$. Tô màu các tập con có $d + 2$ phần tử của $\{n + 1 + 2d, \dots, N\}$ bằng phép tô màu đã dịch. Theo @eq:indp-too-short, một tập thuần nhất có ít nhất $d + 2$ phần tử thì không lớn tương đối. Điều này mâu thuẫn với cách chọn $N$.
4. Cho $m$ là một số tùy ý. Số $E(2, d)$ là một tháp gồm $d + 1$ số hai, nên có một $d \ge 1$ với $E(2, d) \ge m$. Theo phần 3, có một $j$ với $G(2, E(2, d), j) = 0$. Theo phần 1, $g(m, j) = G(2, m, j) = 0$. Vậy $\mathsf{PA}$ cùng với nguyên lý chứng minh @eq:indp-goodstein. Nếu $\mathsf{PA}$ chứng minh nguyên lý thì nó sẽ chứng minh @eq:indp-goodstein, trái với @thm:indp-goodstein.
:::
