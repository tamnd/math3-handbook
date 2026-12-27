---
title: "Từng bước một"
source: content/F13-proof-theory/05-provably-total/04-ptot-hardy.md
source_hash: "19f65227"
translator: agent
reviewed_by: ""
---

Để tính $F_3(2)$, ta phải lặp lại một hàm, hàm ấy lặp lại một hàm khác, và hàm này lại lặp lại một hàm nữa. Phép đệ quy này ngắn trên giấy, nhưng khó thấy một cái máy làm gì trong khi nó tính. Mục này tách hệ thống phân cấp thành những bước nhỏ nhất có thể. Trạng thái của máy là một cặp gồm một mã $\alpha$ và một số $n$, và có hai loại bước:
$$ (\alpha + 1, \; n) \; \longrightarrow \; (\alpha, \; n + 1) , \qquad (\lambda, \; n) \; \longrightarrow \; (\lambda[n], \; n) \; \text{ với mã giới hạn } \lambda . $$ {#eq:ptot-hardy-step}
Trong cả hai trường hợp, mã đi xuống một bước, như trong các đường đi của @def:onot-fundamental-sequence. Ở đó số $n$ được cố định. Ở đây số ấy tăng thêm 1 tại mỗi bước kế tiếp. Máy dừng khi mã là 0, và số mà máy giữ lúc ấy là kết quả.

::: definition def:ptot-hardy (Hệ thống phân cấp Hardy) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
**Hệ thống phân cấp Hardy** là họ các hàm $H_\alpha \colon \mathbb{N} \to \mathbb{N}$, mỗi mã $\alpha$ dưới $\varepsilon_0$ ứng với một hàm, với
$$ H_0(n) = n , \qquad H_{\alpha + 1}(n) = H_\alpha(n + 1) , \qquad H_\lambda(n) = H_{\lambda[n]}(n) \; \text{ với mã giới hạn } \lambda . $$ {#eq:ptot-hardy}
:::

Các hàm đầu tiên tăng chậm. Ta có $H_k(n) = n + k$ với $k$ hữu hạn, và $H_\omega(n) = H_{n + 1}(n) = 2n + 1$.

::: example ex:ptot-hardy-walk (Mọi bước của một giá trị nhỏ)
Ta tính $H_{\omega^2}(1)$. Bước đầu tiên dùng $\omega^2[1] = \omega \cdot 2$, và bước thứ hai dùng $(\omega \cdot 2)[1] = \omega + 2$.

| Bước | Mã | Số | Loại của bước tiếp theo |
| --- | --- | --- | --- |
| 0 | $\omega^2$ | 1 | giới hạn |
| 1 | $\omega \cdot 2$ | 1 | giới hạn |
| 2 | $\omega + 2$ | 1 | kế tiếp |
| 3 | $\omega + 1$ | 2 | kế tiếp |
| 4 | $\omega$ | 3 | giới hạn |
| 5 | $4$ | 3 | kế tiếp |
| 6 | $3$ | 4 | kế tiếp |
| 7 | $2$ | 5 | kế tiếp |
| 8 | $1$ | 6 | kế tiếp |
| 9 | $0$ | 7 | không có |

Vậy $H_{\omega^2}(1) = 7$. Hãy nhìn bước 4. Máy đến $\omega$ với số 3, nên nó đi tiếp đến $\omega[3] = 4$. Hai bước từ $\omega + 2$ đã làm cho số này lớn lên. @fig:ptot-hardy cho thấy toàn bộ đường đi. Kết quả cũng là $F_2(1)$, và đây không phải là ngẫu nhiên.
:::

::: figure fig:ptot-hardy {fig=f13-ptot-hardy width=0.95}
Đường đi cho $H_{\omega^2}(1)$ gồm mười trạng thái. Mỗi trạng thái có mã ở hàng trên và số ở hàng dưới. Tại một mã giới hạn, mã giảm và số giữ nguyên. Tại một mã kế tiếp, mã giảm một đơn vị và số tăng một đơn vị.
:::

::: theorem thm:ptot-hardy (Hardy và tăng nhanh) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}

1. Nếu $\gamma + \xi$ là tổng chuẩn thì $H_{\gamma + \xi}(n) = H_\gamma(H_\xi(n))$ với mọi $n$.
2. Ta có $H_{\omega^\alpha}(n) = F_\alpha(n)$ với mọi mã $\alpha$ và mọi $n$.
3. Giá trị $H_\alpha(n)$ bằng $n$ cộng với số bước kế tiếp trên đường đi từ $(\alpha, n)$ đến mã 0.
:::

::: proof

1. Ta dùng quy nạp theo $\xi$. Với $\xi = 0$, cả hai vế là $H_\gamma(n)$. Nếu $\xi = \eta + 1$ thì $\gamma + \eta$ là tổng chuẩn, và
$$ H_{\gamma + \eta + 1}(n) = H_{\gamma + \eta}(n + 1) = H_\gamma(H_\eta(n + 1)) = H_\gamma(H_{\eta + 1}(n)) . $$
Cho $\xi$ là một mã giới hạn. Số hạng cuối của $\gamma + \xi$ là số hạng cuối của $\xi$, nên $(\gamma + \xi)[n] = \gamma + \xi[n]$. Tổng này cũng là tổng chuẩn, vì $\xi[n]$ là 0 hoặc số mũ đầu của nó nhỏ hơn hoặc bằng số mũ đầu của $\xi$. Vậy $H_{\gamma + \xi}(n) = H_{\gamma + \xi[n]}(n) = H_\gamma(H_{\xi[n]}(n)) = H_\gamma(H_\xi(n))$.

2. Ta dùng quy nạp theo $\alpha$. Trước hết, $H_{\omega^0}(n) = H_1(n) = H_0(n + 1) = n + 1 = F_0(n)$. Tiếp theo, $\omega^{\alpha + 1}[n] = \omega^\alpha \cdot (n + 1)$ là một tổng gồm $n + 1$ số hạng bằng nhau. Phần 1 lần lượt tách ra từng số hạng, nên
$$ H_{\omega^{\alpha + 1}}(n) = H_{\omega^\alpha \cdot (n + 1)}(n) = H_{\omega^\alpha}^{(n + 1)}(n) = F_\alpha^{(n + 1)}(n) = F_{\alpha + 1}(n) . $$
Với $\alpha$ là mã giới hạn, ta có $\omega^\alpha[n] = \omega^{\alpha[n]}$. Vậy $H_{\omega^\alpha}(n) = H_{\omega^{\alpha[n]}}(n) = F_{\alpha[n]}(n) = F_\alpha(n)$.

3. Giá trị $H_\alpha(n)$ không thay đổi dọc theo đường đi, và ở cuối đường đi, nó bằng số mà máy đang giữ. Số này bắt đầu là $n$ và tăng thêm 1 tại mỗi bước kế tiếp.
:::

Vậy $F_\alpha(n) - n$ là số bước kế tiếp trên một đường đi xuống từ $\omega^\alpha$. Theo nghĩa này, $F_\alpha$ đếm. Hàm khó tính toán ấy không là gì khác ngoài độ dài của một đường đi, và số thứ tự cho biết đường đi ấy diễn ra như thế nào.

::: pitfall pit:ptot-normal-sum (Chỉ với các tổng chuẩn)
Phần 1 cần điều kiện không có gì bị hấp thụ. Tổng $1 + \omega$ không phải là tổng chuẩn, và nó bằng $\omega$. Vậy $H_{1 + \omega}(3) = H_\omega(3) = 7$, nhưng $H_1(H_\omega(3)) = 8$.
:::

Phần của hệ thống phân cấp nằm giữa $\omega$ và $\omega^2$ có các công thức đơn giản. Theo phần 1, $H_{\omega \cdot k}$ lặp lại hàm $n \mapsto 2n + 1$ tổng cộng $k$ lần, và điều này cho ta $H_{\omega \cdot k}(n) = 2^k (n + 1) - 1$. Với $k = n + 1$, ta được $H_{\omega^2}(n) = 2^{n + 1}(n + 1) - 1$, chính là công thức của $F_2$.

Các hàm $H_\alpha$ có tính chất giống các hàm $F_\alpha$, nhưng các bất đẳng thức yếu hơn.

::: lemma lem:ptot-hardy-monotone (Thứ tự của hệ thống phân cấp Hardy) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Với mọi mã $\alpha$, $\beta$ và mọi $n$:

1. ta có $H_\alpha(n) \ge n$ và $H_\alpha(n) < H_\alpha(n + 1)$;
2. nếu $\alpha \to_n \beta$ thì $H_\beta(n) \le H_\alpha(n)$;
3. nếu $\beta \le \alpha$ và $N(\beta) \le n$ thì $H_\beta(n) \le H_\alpha(n)$.
:::

::: proof
Phần 1 và phần 2 được chứng minh cùng nhau bằng quy nạp theo $\alpha$, và trường hợp $\alpha = 0$ là rõ ràng. Cho $\alpha = \gamma + 1$. Khi đó $H_\alpha(n) = H_\gamma(n + 1) > H_\gamma(n) \ge n$, và $H_\alpha(n) = H_\gamma(n + 1) < H_\gamma(n + 2) = H_\alpha(n + 1)$. Nếu $\alpha \to_n \beta$ và $\beta \ne \alpha$ thì $\gamma \to_n \beta$, nên $H_\beta(n) \le H_\gamma(n) < H_\alpha(n)$. Với $\alpha$ là mã giới hạn, chứng minh là chứng minh của @thm:ptot-domination, với $H$ thay cho $F$ trong @eq:ptot-limit-step. Phần 3 suy ra từ phần 2 và @lem:onot-norm-step.
:::

Trong phần 3, điều kiện về chuẩn là cần thiết. Giá trị $H_5(0) = 5$ lớn hơn $H_\omega(0) = 1$. @exr:ptot-hardy-increasing yêu cầu chứng minh với đầy đủ các bước, và hỏi vị trí đầu tiên mà tại đó $H_\omega$ vượt qua $H_5$.

::: check chk:ptot-hardy

1. Đường đi cho $H_{\omega + 2}(1)$ có bao nhiêu bước, và bao nhiêu bước trong số đó là bước kế tiếp? Hãy đọc điều này từ bảng.
2. Viết $H_{\omega^2 + \omega}(1)$ thành một giá trị của $F_2$.
3. Bước nào trong chứng minh phần 1 của @thm:ptot-hardy hỏng khi $\gamma = 1$ và $\xi = \omega$?
:::
