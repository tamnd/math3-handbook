---
title: "Đạo hàm yếu"
source: content/N11-elliptic-equations/01-sobolev-spaces/02-esb-weak.md
source_hash: "d1504dac"
translator: agent
reviewed_by: ""
---

## Định nghĩa

::: definition def:esb-weak-derivative (Đạo hàm yếu)
Cho $u \in L^1_{\mathrm{loc}}(U)$, và cho $\alpha$ là một đa chỉ số. Hàm $g \in L^1_{\mathrm{loc}}(U)$ là **đạo hàm yếu** cấp $\alpha$ của $u$, viết là $g = \partial^\alpha u$, nếu
$$ \int_U u \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U g \, \varphi \, dx \qquad \text{với mọi } \varphi \in C_c^\infty(U) . $$ {#eq:esb-weak-derivative}
Nếu các đạo hàm yếu $\partial_i u$ tồn tại với $i = 1, \dots, n$ thì $\nabla u = (\partial_1 u, \dots, \partial_n u)$.
:::

Theo ngôn ngữ của N7, hàm $u$ là một phân bố, và nó luôn có đạo hàm $\partial^\alpha u$ theo nghĩa phân bố (@def:lcvx-derivative). Nó có đạo hàm *yếu* nếu phân bố này là một hàm. Dấu và ký hiệu là như nhau. Từ đó suy ra ngay các điều sau.

- **Đạo hàm là duy nhất.** Hai hàm $g$ thỏa mãn @eq:esb-weak-derivative chỉ khác nhau trên một tập không (@prop:lcvx-function-determined). Ta không phân biệt chúng.
- **Đạo hàm cổ điển là đạo hàm yếu.** Nếu $u \in C^k(U)$ và $|\alpha| \le k$ thì phép lấy tích phân từng phần, mỗi lần theo một biến, cho @eq:esb-weak-derivative, vì $\varphi$ bằng $0$ ngoài một tập con compact của $U$.
- **Đạo hàm có tính địa phương.** Nếu $g = \partial^\alpha u$ trên $U$ thì điều này đúng trên mọi tập con mở của $U$, vì tập con đó có ít hàm thử hơn.
- **Thứ tự không quan trọng.** Nếu $\partial^\alpha u$ và $\partial^\beta(\partial^\alpha u)$ tồn tại thì đạo hàm sau là $\partial^{\alpha + \beta} u$. Hãy thay $\varphi$ bằng $\partial^\beta \varphi$.
- **Được phép dùng hàm thử kém trơn hơn.** Nếu @eq:esb-weak-derivative đúng với các hàm thử thì nó đúng với mọi $\varphi$ lớp $C^{|\alpha|}$ có giá compact trong $U$. Thật vậy, $\varphi * \rho_\varepsilon \to \varphi$ đều cùng với mọi đạo hàm tới cấp này, và các giá đều nằm trong cùng một tập compact.

::: example ex:esb-abs (Hàm $|x|$)
Cho $u(x) = |x|$ trên $(-1, 1)$. Ta tách tích phân tại $0$ và lấy tích phân từng phần ở mỗi bên:
$$ \int_{-1}^1 |x| \, \varphi' \, dx = -\int_0^1 \varphi \, dx + \int_{-1}^0 \varphi \, dx = -\int_{-1}^1 \operatorname{sgn}(x) \, \varphi \, dx . $$
Các số hạng biên tại $0$ bằng $0$, vì $|x| = 0$ ở đó. Vậy $u' = \operatorname{sgn}$, hàm nhận các giá trị $\pm 1$.

Không có đạo hàm yếu cấp hai. Nếu $g$ là một đạo hàm như vậy thì $\int g \varphi \, dx = -\int \operatorname{sgn}(x) \, \varphi' \, dx = 2 \varphi(0)$ với mọi hàm thử. Với các $\varphi$ bằng $0$ gần $0$, điều này cho $g = 0$ hầu khắp nơi trên $(-1, 0)$ và trên $(0, 1)$. Khi đó $2\varphi(0) = 0$ với mọi $\varphi$, và điều này sai. Theo nghĩa phân bố thì $|x|'' = 2\delta$, và $\delta$ không phải là một hàm.
:::

@fig:esb-weak cho thấy hai vế của định nghĩa dưới dạng diện tích.

::: figure fig:esb-weak {fig=n11-esb-weak width=0.95}
(a) Hàm lều $u(x) = \max(1 - |x|, 0)$ và một hàm thử $\varphi$. (b) Tích $u \varphi'$. (c) Tích $u' \varphi$, với đạo hàm yếu $u' = -\operatorname{sgn} x$ trên $(-1, 1)$. Các diện tích tô bóng, tính cả dấu, có tổng bằng $0$.
:::

## Các hàm được làm trơn

Cho $u \in L^1_{\mathrm{loc}}(U)$ và $V \Subset U$, và cho $\varepsilon$ nhỏ hơn một nửa khoảng cách từ $V$ tới $\mathbb{R}^n \setminus U$. Với $x \in V$, tích chập
$$ u_\varepsilon(x) = (u * \rho_\varepsilon)(x) = \int_{B_\varepsilon(x)} u(y) \, \rho_\varepsilon(x - y) \, dy $$
chỉ cần các giá trị của $u$ trong $U$. Ta có thể đặt $u = 0$ ngoài một tập con compact của $U$, và khi đó @thm:lcvx-mollifier-density nói rằng $u_\varepsilon$ trơn trên $V$.

::: lemma lem:esb-mollify (Đạo hàm của một hàm được làm trơn)
Nếu $u$ có đạo hàm yếu $\partial^\alpha u$ trên $U$ thì $\partial^\alpha u_\varepsilon = (\partial^\alpha u) * \rho_\varepsilon$ trên $V$.
:::

::: proof
Cố định $x \in V$. Hàm $y \mapsto \rho_\varepsilon(x - y)$ là một hàm thử trên $U$, và $\partial_y^\alpha [\rho_\varepsilon(x - y)] = (-1)^{|\alpha|} (\partial^\alpha \rho_\varepsilon)(x - y)$. Vậy @eq:esb-weak-derivative cho
$$ \partial^\alpha u_\varepsilon(x) = \int_U u(y) \, (\partial^\alpha \rho_\varepsilon)(x - y) \, dy = \int_U \partial^\alpha u(y) \, \rho_\varepsilon(x - y) \, dy . $$
:::

Phần lớn các tính chất của đạo hàm yếu đến từ bổ đề này: hãy chứng minh chúng cho các hàm trơn rồi cho $\varepsilon \to 0$.

::: proposition prop:esb-constant (Gradient bằng không)
Cho $U$ liên thông, và cho $u \in L^1_{\mathrm{loc}}(U)$ có gradient yếu $\nabla u = 0$. Khi đó có một hằng số $c$ sao cho $u = c$ hầu khắp nơi trên $U$.
:::

Trên một hình cầu $B \Subset U$, các hàm trơn $u_\varepsilon$ có gradient $0$, nên chúng là hằng số, và chúng hội tụ tới $u$ trong $L^1(B)$. @exr:esb-constant hoàn tất chứng minh.

## Hàm Cantor

Một hàm khả vi hầu khắp nơi không nhất thiết có đạo hàm yếu. Hàm bậc thang của @pit:esb-almost có một bước nhảy. Ví dụ tiếp theo là một hàm liên tục.

::: example ex:esb-cantor (Liên tục, và phẳng hầu khắp nơi)
Hàm Cantor $c$ trên $(0, 1)$ liên tục và tăng từ $0$ tới $1$, và nó là hằng số trên mỗi khoảng bị bỏ đi trong phép dựng tập Cantor. Các khoảng này có tổng độ dài bằng $1$, nên $c' = 0$ hầu khắp nơi (@prop:ldiff-cantor).

Giả sử $c$ có một đạo hàm yếu $g$. Trên mỗi khoảng bị bỏ đi, $c$ là hằng số, nên $g = 0$ ở đó. Do đó $g = 0$ hầu khắp nơi trên $(0, 1)$, và $c$ là hằng số theo @prop:esb-constant. Điều này sai. Vậy $c$ không có đạo hàm yếu, và đạo hàm cổ điển của nó không mô tả được sự tăng của nó.
:::

Khi số chiều là $1$, lý thuyết của N6 trả lời trọn vẹn câu hỏi này. Một hàm trên một khoảng bị chặn có đạo hàm yếu thuộc $L^1$ khi và chỉ khi nó bằng hầu khắp nơi một hàm liên tục tuyệt đối (@thm:ldiff-ftc và @exr:esb-interval). Khi số chiều lớn hơn, một hàm có các đạo hàm yếu thuộc $L^p$ thì liên tục tuyệt đối trên hầu hết mọi đường thẳng song song với các trục (@exr:esb-lines). Nhưng nó không nhất thiết liên tục, như mục sau cho thấy.

::: check chk:esb-weak
1. Hàm $u(x) = |x|^{1/2}$ có đạo hàm yếu trên $(-1, 1)$ không? Còn $u(x) = |x|^{-1/2}$?
2. Cho $u(x, y) = f(x)$ trên hình vuông đơn vị, trong đó $f$ là hàm bậc thang với $f = 0$ khi $x < \frac12$ và $f = 1$ khi $x > \frac12$. Trong $\partial_1 u$, $\partial_2 u$ và $\partial_1 \partial_2 u$, những đạo hàm nào tồn tại theo nghĩa yếu?
3. Chứng minh trong @ex:esb-cantor dùng việc các khoảng bị bỏ đi có tổng độ dài bằng $1$ ở đâu?
:::
