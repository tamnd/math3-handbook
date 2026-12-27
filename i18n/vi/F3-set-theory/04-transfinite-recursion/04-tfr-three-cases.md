---
title: Đệ quy với ba trường hợp
source: content/F3-set-theory/04-transfinite-recursion/04-tfr-three-cases.md
source_hash: "af141638"
translator: agent
reviewed_by: ""
---

Phần lớn các định nghĩa bằng đệ quy siêu hạn không dùng toàn bộ $F \restriction \alpha$ ở mỗi bước. Chúng cho $F(0)$, cho $F(\alpha + 1)$ từ $F(\alpha)$, và cho $F(\lambda)$ tại một giới hạn $\lambda$ từ mọi giá trị trước đó, thường là cận trên nhỏ nhất của chúng. Mục này cho thấy một định nghĩa như thế là một trường hợp của @thm:tfr-recursion.

## Ba trường hợp

::: proposition prop:tfr-three-cases (Đệ quy với ba trường hợp)
Cho $a$ là một tập, và $G_1$ và $G_2$ là các hàm lớp trên mọi tập. Có đúng một hàm lớp $F$ trên các số thứ tự sao cho

1. $F(0) = a$;
2. $F(\alpha + 1) = G_1(F(\alpha))$ với mọi số thứ tự $\alpha$;
3. $F(\lambda) = G_2(F \restriction \lambda)$ với mọi số thứ tự giới hạn $\lambda$.
:::

::: proof
Định nghĩa một hàm lớp $G$ theo các trường hợp của một tập $g$:
$$ G(g) = \begin{cases} a & \text{nếu } g = \emptyset , \\ G_1(g(\beta)) & \text{nếu } g \text{ là một hàm có tập xác định } \beta + 1 , \\ G_2(g) & \text{nếu } g \text{ là một hàm có tập xác định là một số thứ tự giới hạn} , \\ \emptyset & \text{trong trường hợp khác} . \end{cases} $$
Các trường hợp không chồng lên nhau, theo @prop:wo-three-kinds, nên một công thức của lý thuyết tập hợp định nghĩa $G$. Gọi $F$ là hàm của @thm:tfr-recursion ứng với $G$. Khi đó $F \restriction 0 = \emptyset$, nên $F(0) = a$. Hàm $F \restriction (\alpha + 1)$ có tập xác định $\alpha + 1$, nên $F(\alpha + 1) = G_1(F(\alpha))$. Với một giới hạn $\lambda$, $F(\lambda) = G_2(F \restriction \lambda)$. Tính duy nhất suy ra từ @prop:tfr-induction-three, như trong @prop:tfr-recursion-unique.
:::

::: lean prop:tfr-three-cases
:::

@fig:tfr-three-cases vẽ quy tắc giới hạn hay gặp nhất, $G_2(g) = \sup \operatorname{ran} g$, cho một hàm có giá trị là các số thứ tự. Khi đó $F(\lambda) = \sup_{\beta < \lambda} F(\beta)$, số thứ tự nhỏ nhất lớn hơn hoặc bằng mọi giá trị trước đó.

::: figure fig:tfr-three-cases {fig=f3-tfr-three-cases width=0.7}
Một hàm $F$ định nghĩa với ba trường hợp, trên các số thứ tự đến $\omega + 2$. Các giá trị $F(0), F(1), F(2), \dots$ tăng dần. Tại giới hạn $\omega$, giá trị là cận trên nhỏ nhất của chúng, tô màu, và nó dùng cùng lúc mọi giá trị trước đó. Sau giới hạn, mỗi giá trị lại được tính từ giá trị ngay trước nó.
:::

## Ví dụ

::: example ex:tfr-iterates (Các lần lặp của một hàm)
Cho $f$ là một hàm lớp từ các số thứ tự vào các số thứ tự, và $\alpha_0$ là một số thứ tự. Theo @prop:tfr-three-cases có đúng một $F$ với
$$ F(0) = \alpha_0 , \qquad F(\beta + 1) = f(F(\beta)) , \qquad F(\lambda) = \sup_{\beta < \lambda} F(\beta) . $$
Với một số tự nhiên $n$, $F(n) = f^n(\alpha_0)$, kết quả của việc áp dụng $f$ lên $\alpha_0$ $n$ lần. Giá trị $F(\omega)$ là cận trên nhỏ nhất của tất cả chúng. Phép lặp tiếp tục qua $\omega$: $F(\omega + 1) = f(F(\omega))$, và cứ thế. Mục 4.5 dùng $\omega$ bước đầu tiên.
:::

::: example ex:tfr-ordinal-sum (Tổng của các số thứ tự)
Cố định một số thứ tự $\alpha$. Với $a = \alpha$, $G_1(\gamma) = \gamma + 1$ và $G_2$ là cận trên nhỏ nhất của tập giá trị, @prop:tfr-three-cases cho hàm $\beta \mapsto \alpha + \beta$:
$$ \alpha + 0 = \alpha , \qquad \alpha + (\beta + 1) = (\alpha + \beta) + 1 , \qquad \alpha + \lambda = \sup_{\beta < \lambda} (\alpha + \beta) . $$
Quy tắc thứ hai khớp với số thứ tự kế tiếp của @def:wo-successor khi $\beta = 0$, vì $\alpha + 1 = (\alpha + 0) + 1$. Sau đây là hai tổng. Thứ nhất, $1 + n = n + 1$ với mọi số tự nhiên $n$, bằng quy nạp, nên $1 + \omega = \sup_{n < \omega} (n + 1) = \omega$. Thứ hai, $\omega + 1$ là số thứ tự kế tiếp của $\omega$, nên $\omega + 1 > \omega$. Do đó $1 + \omega \ne \omega + 1$, và phép cộng số thứ tự không giao hoán. Chương 5 nghiên cứu phép cộng này và chứng minh rằng nó là kiểu thứ tự của một thứ tự tốt đặt sau một thứ tự tốt khác.
:::

::: example ex:tfr-stages (Các tầng của vũ trụ)
Với $a = \emptyset$, $G_1(x) = \mathcal{P}(x)$ và $G_2(g) = \bigcup \operatorname{ran} g$, mệnh đề cho các tập
$$ V_0 = \emptyset , \qquad V_{\alpha + 1} = \mathcal{P}(V_\alpha) , \qquad V_\lambda = \bigcup_{\beta < \lambda} V_\beta . $$
Với một số tự nhiên $n$, $V_n$ là tập $H_n$ của @sec:zfc-hereditarily-finite, và $V_\omega$ là tập $\mathrm{HF}$ các tập hữu hạn di truyền. Chương 10 chứng minh rằng mỗi tập thuộc một $V_\alpha$ nào đó.
:::

::: pitfall
Phải cho quy tắc giới hạn. Các quy tắc $F(0) = 0$ và $F(\alpha + 1) = F(\alpha) + 1$ chỉ định nghĩa $F$ trên $\omega$, vì không quy tắc nào đi đến $\omega$. Hai cách chọn quy tắc giới hạn cho hai hàm khác nhau: với cận trên nhỏ nhất, $F(\omega) = \omega$; với $F(\lambda) = 0$ tại mỗi giới hạn, $F(\omega) = 0$ và $F(\omega + 1) = 1$.
:::

::: check chk:tfr-three-cases
1. Đặt $F(0) = 0$, $F(\alpha + 1) = F(\alpha) + 1$ và $F(\lambda) = \sup_{\beta < \lambda} F(\beta)$. Chứng minh rằng $F(\alpha) = \alpha$ với mọi $\alpha$.
2. Tính $2 + \omega$ và $\omega + 2$ bằng các quy tắc của @ex:tfr-ordinal-sum. Chúng có bằng nhau không?
3. Trong chứng minh của @prop:tfr-three-cases, $G(g)$ bằng gì với $g = \{(0, 5)\}$, hàm có tập xác định $1$ và giá trị $5$?
:::
