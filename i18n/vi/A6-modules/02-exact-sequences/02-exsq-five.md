---
title: Bổ đề năm
source: content/A6-modules/02-exact-sequences/02-exsq-five.md
source_hash: "faa619e8"
translator: agent
reviewed_by: ""
---

## Lần theo một phần tử

Một phép săn biểu đồ chứng minh một khẳng định về các ánh xạ của một biểu đồ bằng cách lần theo một phần tử. Mỗi bước dùng một sự kiện: một hình vuông giao hoán, một hàng khớp tại một chỗ, hoặc một ánh xạ là đơn ánh hay toàn ánh. Kết quả đầu tiên thuộc loại này so sánh các số hạng giữa của hai dãy khớp ngắn.

::: proposition prop:exsq-short-five (Bổ đề năm ngắn)
Trong một ánh xạ giữa các dãy khớp ngắn @eq:exsq-ses-map, nếu $a$ và $c$ là các đẳng cấu thì $b$ cũng vậy.
:::

::: proof
Đơn ánh: cho $b(y) = 0$. Khi đó $c(g(y)) = g'(b(y)) = 0$, nên $g(y) = 0$, vì $c$ là đơn ánh. Theo tính khớp, $y = f(x)$ với một $x \in A$ nào đó. Khi đó $f'(a(x)) = b(f(x)) = 0$, mà $f'$ và $a$ đều là đơn ánh, nên $x = 0$ và $y = 0$.

Toàn ánh: cho $y' \in B'$. Vì $c$ và $g$ là toàn ánh, $g'(y') = c(g(y))$ với một $y \in B$ nào đó. Khi đó $g'(y' - b(y)) = g'(y') - c(g(y)) = 0$, nên $y' - b(y) = f'(x')$ với một $x' \in A'$ nào đó, và $x' = a(x)$ vì $a$ là toàn ánh. Vậy $y' = b(y) + f'(a(x)) = b(y + f(x))$.
:::

::: lean prop:exsq-short-five
:::

Bổ đề cần đến ánh xạ $b$. Hai dãy khớp ngắn có cùng hai đầu có thể có các số hạng giữa không đẳng cấu: $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ và $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ (A4, @ex:modh-split). Không có $b$ nào tạo thành một biểu đồ giao hoán với các ánh xạ đồng nhất ở hai đầu.

## Bổ đề năm

Dạng tổng quát, **bổ đề năm**, có hai hàng, mỗi hàng gồm năm môđun.

::: theorem thm:exsq-five (Bổ đề năm)
Cho
$$ \begin{array}{ccccccccc} A_1 & \xrightarrow{f_1} & A_2 & \xrightarrow{f_2} & A_3 & \xrightarrow{f_3} & A_4 & \xrightarrow{f_4} & A_5 \\ \downarrow \alpha & & \downarrow \beta & & \downarrow \gamma & & \downarrow \delta & & \downarrow \varepsilon \\ B_1 & \xrightarrow{g_1} & B_2 & \xrightarrow{g_2} & B_3 & \xrightarrow{g_3} & B_4 & \xrightarrow{g_4} & B_5 \end{array} $$
là một biểu đồ giao hoán các $R$-môđun trái với các hàng khớp.

1. Nếu $\beta$ và $\delta$ là đơn ánh và $\alpha$ là toàn ánh, thì $\gamma$ là đơn ánh.
2. Nếu $\beta$ và $\delta$ là toàn ánh và $\varepsilon$ là đơn ánh, thì $\gamma$ là toàn ánh.

Vậy nếu $\alpha$, $\beta$, $\delta$ và $\varepsilon$ là các đẳng cấu, thì $\gamma$ là một đẳng cấu.
:::

::: proof
Phần 1 là phép săn của @fig:exsq-five-chase. Cho $x \in A_3$ với $\gamma(x) = 0$.

1. $\delta(f_3(x)) = g_3(\gamma(x)) = 0$, và $\delta$ là đơn ánh, nên $f_3(x) = 0$.
2. Hàng trên khớp tại $A_3$, nên $x = f_2(y)$ với một $y \in A_2$ nào đó.
3. $g_2(\beta(y)) = \gamma(f_2(y)) = 0$, và hàng dưới khớp tại $B_2$, nên $\beta(y) = g_1(z)$ với một $z \in B_1$ nào đó. Vì $\alpha$ là toàn ánh, $z = \alpha(w)$ với một $w \in A_1$ nào đó.
4. $\beta(f_1(w)) = g_1(\alpha(w)) = \beta(y)$, và $\beta$ là đơn ánh, nên $y = f_1(w)$. Khi đó $x = f_2(f_1(w)) = 0$, vì hàng trên khớp tại $A_2$.

Phần 2 là một phép săn dài như vậy theo chiều ngược lại (@exr:exsq-five-onto).
:::

::: lean thm:exsq-five
:::

::: figure fig:exsq-five-chase {fig=a6-exsq-five-chase width=0.95}
Phép săn chứng tỏ $\gamma$ là đơn ánh trong bổ đề năm. Lấy $x$ trong $A_3$ với $\gamma x = 0$. Bước 1: $\delta(f_3 x) = 0$, nên $f_3 x = 0$. Bước 2: $x = f_2 y$. Bước 3: $\beta y = g_1 z$ với $z = \alpha w$. Bước 4: $\beta(f_1 w) = \beta y$, nên $y = f_1 w$ và $x = f_2 f_1 w = 0$.
:::

Bổ đề năm ngắn là trường hợp $A_1 = A_5 = B_1 = B_5 = 0$, với $\beta = a$, $\gamma = b$ và $\delta = c$. Mỗi phần chỉ dùng một nửa các điều kiện, và hai nửa đó là hai phần của bổ đề bốn (@exr:exsq-four-lemma).

::: pitfall pit:exsq-five-hypotheses (Các ánh xạ ngoài không phải đẳng cấu)
Không thể bỏ các điều kiện về các ánh xạ ngoài. Lấy các hàng $0 \to \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0 \to 0$ và $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ với $a = 1$, $b = 2$ và $c = 0$. Cả hai hình vuông đều giao hoán: $b \cdot 1 = 2 = 2 \cdot a$, và cả hai đường đi đến $\mathbb{Z}/2$ đều bằng không. Ở đây $a$ là một đẳng cấu, $c$ là đơn ánh nhưng không toàn ánh, và $b$ không là toàn ánh.
:::

::: check chk:exsq-five
1. Trong bổ đề năm ngắn, chứng minh rằng $b$ là toàn ánh dùng những điều kiện nào về $a$ và $c$?
2. Một ánh xạ giữa các dãy khớp ngắn có $a$ và $b$ là các đẳng cấu. Khi đó $c$ có nhất thiết là một đẳng cấu không?
3. Trong lỗi hay gặp ở trên, tìm hạt nhân và đối hạt nhân của mỗi ánh xạ $a$, $b$ và $c$.
:::
