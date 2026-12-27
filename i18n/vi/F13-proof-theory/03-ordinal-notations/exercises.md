---
title: "Bài tập"
source: content/F13-proof-theory/03-ordinal-notations/exercises.md
source_hash: "587165c5"
translator: agent
reviewed_by: ""
---

::: exercise exr:onot-level-three {level=1}
Trong trò chơi của @fig:onot-opening, đặt vào hai hộp mới thay vì ba. Một hộp mức 3 gây ra bao nhiêu nước đi? Viết số thứ tự của mỗi trạng thái, nếu người chơi luôn lấy một hộp ở mức nhỏ nhất, cho đến trạng thái đầu tiên trong đó không hộp nào có mức lớn hơn 1.
:::

::: exercise exr:onot-sort {level=1}
Sắp sáu mã sau theo thứ tự: $\omega^\omega$, $\ \omega^5 \cdot 9 + \omega^4$, $\ \omega^\omega + \omega^5$, $\ \omega^{\omega \cdot 2}$, $\ \omega^{\omega + 3} \cdot 2$, $\ \omega^\omega \cdot 2$.
:::

::: exercise exr:onot-add {level=1}
Cho $\alpha = \omega^{\omega + 1} + \omega^2 \cdot 2 + 3$ và $\beta = \omega^{\omega + 1} \cdot 2 + \omega^3 + \omega$. Tính $\alpha \oplus \beta$, $\alpha + \beta$ và $\beta + \alpha$.
:::

::: exercise exr:onot-tower-norm {level=1}
Tính chuẩn của $\omega^{\omega^\omega} + \omega^2$, và vẽ cây của mã này. Trong các mã có cùng chuẩn, mã nào lớn nhất và mã nào nhỏ nhất?
:::

::: exercise exr:onot-sum-below {level=2}
Cho $\alpha$ và $\beta$ là các mã. Chỉ ra rằng $\alpha + \beta \le \alpha \oplus \beta$ và $\beta \le \alpha + \beta$.
:::

::: exercise exr:onot-sums-equal {level=2}
Cho $\alpha$ và $\beta$ là các mã, cả hai khác $0$. Chỉ ra rằng $\alpha + \beta = \alpha \oplus \beta$ khi và chỉ khi số mũ cuối của $\alpha$ ít nhất bằng số mũ đầu tiên của $\beta$. Khi nào cả ba mã $\alpha + \beta$, $\beta + \alpha$ và $\alpha \oplus \beta$ bằng nhau?
:::

::: exercise exr:onot-natural-product {level=2}
Cho $\alpha$ và $\beta$ là các mã với các số mũ $\alpha_1, \dots, \alpha_k$ và $\beta_1, \dots, \beta_l$. *Tích tự nhiên* $\alpha \otimes \beta$ của chúng là mã có $k \cdot l$ số mũ $\alpha_i \oplus \beta_j$, đã được sắp.

1. Tính $(\omega + 1) \otimes (\omega + 1)$ và tích thông thường $(\omega + 1) \cdot (\omega + 1)$.
2. Chỉ ra rằng $\alpha \otimes \beta = \beta \otimes \alpha$ và $\alpha \otimes (\beta \oplus \gamma) = (\alpha \otimes \beta) \oplus (\alpha \otimes \gamma)$.
3. Chỉ ra rằng $\alpha \otimes \beta < \alpha \otimes \gamma$ nếu $\alpha \ne 0$ và $\beta < \gamma$.
:::

::: exercise exr:onot-number-exponents {level=2}

1. Chỉ ra rằng một mã nhỏ hơn $\omega^\omega$ khi và chỉ khi mọi số mũ của nó là số tự nhiên. Kết luận rằng các mã có dạng này có kiểu thứ tự $\omega^\omega$.
2. Tập các mã có nhiều nhất hai số hạng, với các số mũ là số tự nhiên, có kiểu thứ tự nào?
:::

::: exercise exr:onot-finite-splits {level=2}
Cho $\alpha$ là một mã. Chỉ ra rằng chỉ có hữu hạn cặp $(\beta, \gamma)$ với $\beta \oplus \gamma = \alpha$, và tìm một công thức cho số các cặp này. Có bao nhiêu cặp với $\omega^2 + \omega \cdot 3 + 1$? Điều tương tự có đúng với tổng thông thường không?
:::

::: exercise exr:onot-other-choice {level=2}
Một cuốn sách khác có thể chọn một dãy khác cho số thứ tự giới hạn $\omega^\omega$, chẳng hạn
$$ 1, \quad 2, \quad \omega, \quad \omega \cdot 2, \quad \omega^2, \quad \omega^2 \cdot 2, \quad \omega^3, \quad \omega^3 \cdot 2, \quad \dots $$
với các vị trí $0, 1, 2, \dots$ Dãy này tăng ngặt, và cận trên nhỏ nhất của nó là $\omega^\omega$.

1. Chỉ ra rằng phần 2 và phần 3 của @lem:onot-norm-step không còn đúng với cách chọn này.
2. Giả sử ta có một cách chọn dãy bất kỳ, với $\lambda[0] < \lambda[1] < \dots < \lambda$ và cận trên nhỏ nhất $\lambda$ cho mỗi mã giới hạn $\lambda$. Chỉ ra rằng có các hàm $g_\lambda$ từ $\mathbb{N}$ vào $\mathbb{N}$ sao cho các dãy $\lambda[g_\lambda(0)], \lambda[g_\lambda(1)], \dots$ thỏa mãn các phần 1, 2 và 3.
:::

::: exercise exr:onot-norm-sums {level=2}
Chỉ ra rằng $N(\alpha \oplus \beta) = N(\alpha) + N(\beta)$ và $N(\alpha + \beta) \le N(\alpha) + N(\beta)$. Khi nào dấu bằng xảy ra trong khẳng định thứ hai? Tìm các mã $\alpha < \beta$ sao cho $N(\alpha)$ lớn gấp 1000 lần $N(\beta)$.
:::

::: exercise exr:onot-walks {level=2}
Viết $\alpha \to_n \beta$ nếu đường đi từ $\alpha$ với số $n$ gặp $\beta$. (Vậy $\alpha \to_n \alpha$.)

1. Cho $\gamma + \xi$ là một tổng trong đó số mũ cuối của $\gamma$ ít nhất bằng số mũ đầu tiên của $\xi$. Chỉ ra rằng $\xi \to_n \eta$ kéo theo $\gamma + \xi \to_n \gamma + \eta$.
2. Chỉ ra rằng $\xi \to_n \eta$ kéo theo $\omega^\xi \to_n \omega^\eta$.
3. Chỉ ra rằng $\lambda[n + 1] \to_{n + 1} \lambda[n]$ với mỗi mã giới hạn $\lambda$.
4. Kết luận rằng $\alpha \to_n \beta$ kéo theo $\alpha \to_{n + 1} \beta$.
:::

::: exercise exr:onot-count-codes {level=2 compute=true}
Tính số mã có chuẩn 9, 10, 11 và 12 theo hai cách: bằng hàm `Codes` của `examples/F13/ordinals`, hàm này liệt kê các mã, và bằng một chương trình dùng @eq:onot-trees và không liệt kê gì. Số các mã có chuẩn 100 có bao nhiêu chữ số?
:::

::: exercise exr:onot-lean-compare {level=2 lean=true}
Viết các biểu thức của @def:onot-code trong Lean thành một kiểu quy nạp với một hằng cho $0$ và một hàm tạo cho $\omega^a + u$. Định nghĩa phép so sánh của @alg:onot-compare và một phép kiểm tra xem một biểu thức có phải là mã không. Hãy để Lean kiểm tra bằng `decide` rằng $\omega^{\omega^2 + 1} + \omega^2 \cdot 5 < \omega^{\omega^2 + 1} + \omega^3$ và rằng $1 + \omega$ không phải là mã. Chứng minh rằng phép so sánh chỉ trả lời “bằng nhau” với các biểu thức bằng nhau, và rằng kết quả của nó đảo ngược nếu hai đối số đổi chỗ cho nhau.
:::

::: exercise exr:onot-two-power {level=3}
Mỗi mã có thể viết thành $\alpha = \omega^{\alpha_1} + \dots + \omega^{\alpha_k} + n$ với $\alpha_1 \ge \dots \ge \alpha_k \ge 1$ và một số $n$. Với một số mũ $\xi \ge 1$, đặt $\xi^- = \xi - 1$ nếu $\xi$ là một số, và $\xi^- = \xi$ nếu không. Đặt
$$ 2^\alpha = \omega^{\alpha'} \cdot 2^n \quad \text{với} \quad \alpha' = \omega^{\alpha_1^-} + \dots + \omega^{\alpha_k^-} . $$ {#eq:onot-two-power}

1. Tính $2^{\omega + 5}$, $2^{\omega \cdot 32}$, $2^{\omega^2 + \omega \cdot 3 + 1}$ và $2^{\omega^\omega + \omega \cdot 2}$.
2. Chỉ ra rằng $2^\alpha \oplus 2^\alpha = 2^{\alpha + 1}$.
3. Chỉ ra rằng $\alpha < \beta$ kéo theo $2^\alpha < 2^\beta$.
4. Chỉ ra rằng giá trị của mã này là lũy thừa số thứ tự $2^{o(\alpha)}$ của F3.
5. Lý thuyết $\mathsf{PRA}$ chứng minh những khẳng định nào trong số này?
:::

::: exercise exr:onot-no-next {level=3}
Tìm một thứ tự tuyến tính tính được $\sqsubset$ trên $\mathbb{N}$ có kiểu $\omega$ với tính chất sau: không chương trình nào tìm được với mỗi $x$ phần tử lớn hơn kế tiếp trong thứ tự $\sqsubset$.
:::

::: exercise exr:onot-computable-types {level=3}
Một *thứ tự tốt tính được* là một tập quyết định được $D \subseteq \mathbb{N}$ cùng với một quan hệ quyết định được $\sqsubset$ sắp $D$ thành một tập được sắp thứ tự tốt.

1. Chỉ ra rằng các kiểu của các thứ tự tốt tính được tạo thành một đoạn đầu của các số thứ tự: nếu $\alpha$ là một kiểu như vậy và $\beta < \alpha$ thì $\beta$ cũng là một kiểu như vậy.
2. Chỉ ra rằng $\varepsilon_0$ và $\varepsilon_0 + 1$ là các kiểu như vậy.
3. Chỉ ra rằng có một số thứ tự đếm được không phải là kiểu như vậy, và số nhỏ nhất trong các số thứ tự đó là một số thứ tự giới hạn.
:::

::: exercise exr:onot-descent-back {level=4 source=hirst1994}
Cho $L$ là một thứ tự tuyến tính trên một tập các số tự nhiên. Ta viết một đa tập hữu hạn trên $L$ thành một danh sách $x_1 \ge x_2 \ge \dots \ge x_l$, và ta so sánh các danh sách như trong phần 2 của @def:onot-code. Theo chứng minh của @prop:onot-multiset-type, đây là thứ tự trên các đa tập ứng với $L$. Cho $M_0, M_1, M_2, \dots$ là một dãy vô hạn các danh sách giảm ngặt. Mục tiêu là một dãy vô hạn giảm ngặt trong $L$. Chứng minh cần gọi tên mỗi tập mà nó dùng. *Tiên đề nội hàm số học* là lược đồ tiên đề nói rằng mỗi công thức của số học, có thể nói cả về các tập cho trước, định nghĩa một tập các số.

1. Cho $p \ge 1$ là một vị trí và $s$ là một giai đoạn. Giả sử $p - 1$ phần tử đầu tiên không thay đổi kể từ giai đoạn $s$, còn các phần tử ở vị trí $p$ thay đổi mãi không thôi. Chỉ ra rằng mỗi $M_i$ với $i \ge s$ có ít nhất $p$ phần tử, và tìm dãy cần tìm trong $L$.
2. Bây giờ giả sử không có vị trí nào như vậy. Chỉ ra rằng với mỗi $p$, mọi danh sách kể từ một giai đoạn nào đó có ít nhất $p$ phần tử, và phần tử ở vị trí $p$ là cùng một số $c_p$ kể từ một giai đoạn nào đó. Công thức nào định nghĩa dãy $c_1, c_2, \dots$?
3. Gọi $q_i$ là vị trí đầu tiên mà $M_i$ và dãy $c$ khác nhau. Chỉ ra rằng vị trí này tồn tại, rằng ở đó $M_i$ có một phần tử lớn hơn phần tử của $c$, và rằng $q_i$ tiến tới vô cùng.
4. Chỉ ra rằng $c$ giảm ngặt ở vô hạn vị trí.
5. Bạn cần dãy $c$ với tư cách một tập ở chỗ nào, và dãy này cách dãy $(M_i)$ bao xa theo nghĩa của @def:ahier-jump? Chứng minh nói gì về mệnh đề “nếu $X$ là một thứ tự tốt thì $\omega^X$ là một thứ tự tốt”?
:::
