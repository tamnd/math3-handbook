---
title: "Hệ số tỉ lệ"
source: content/S9-ratio-and-rate/09-proportional/02-constant-of-proportionality.md
source_hash: "64f0a400"
translator: agent
reviewed_by: ""
---

Trong một quan hệ tỉ lệ thuận, giá trị $y \div x$ như nhau ở mọi cặp. Với táo nó là 4, và với nước chanh của Mai nó là 2.5. Một số này cho bạn biết cả quan hệ.

## Số $k$

::: definition def:prp-constant (Hệ số tỉ lệ) {lean="none: school name for the factor k in y = k x; the proposition below gives the content"}
Cho $y$ tỉ lệ thuận với $x$. **Hệ số tỉ lệ** là giá trị $y \div x$ của các cặp có $x$ khác 0. Nó là cùng một số ở mọi cặp như thế, và ta viết nó là $k$.
:::

Hệ số tỉ lệ là lượng $y$ cho 1 đơn vị $x$. Vậy nó là tỉ suất đơn vị của Chương 3 (@def:urt-unit-rate) và giá trị của tỉ số $y : x$ (@def:eqr-value). Với táo, $k = 4$: giá của 1 kg. Với một vòi nước chảy vào một bể với tỉ suất đều, $k$ là số lít cho mỗi phút.

::: proposition prop:prp-equation (Phương trình $y = k \times x$)
Cho $k$ là một số. Khi đó $y$ tỉ lệ thuận với $x$ với hệ số $k$ khi và chỉ khi mọi cặp giá trị đi cùng nhau đều có
$$y = k \times x.$$
:::

::: proof
Cho $y$ tỉ lệ thuận với $x$ với hệ số $k$. Với một cặp có $x$ khác 0, $y \div x = k$. Nhân cả hai vế với $x$: $y = k \times x$. Với một cặp có $x = 0$, tỉ số $y : 0$ chỉ bằng các tỉ số khác khi $y = 0$, và khi đó $y = k \times 0$ cũng đúng.

Bây giờ cho mọi cặp đều có $y = k \times x$. Với một cặp có $x$ khác 0, chia cả hai vế cho $x$: $y \div x = k$. Vậy mọi cặp có cùng giá trị $k$, và theo @prop:eqr-values các tỉ số $y : x$ của chúng bằng nhau.
:::

Phương trình là một cách viết ngắn gọn cả bảng. Với táo, “giá $= 4 \times$ khối lượng” cho giá của mọi khối lượng: 7 kg giá $4 \times 7 = 28$, và 2.5 kg giá $4 \times 2.5 = 10$.

@fig:prp-k cho thấy hệ số tỉ lệ trên một trục số kép. Mọi số trên trục dưới đều gấp $k$ lần số ở trên nó.

::: figure fig:prp-k {fig=s9-prp-k width=1}
Một vòi nước chảy vào một bể 3 L nước mỗi phút. Trên trục số kép, mỗi số lít gấp 3 lần số phút ở trên nó. Các mũi tên xuống là $\times 3$ và các mũi tên lên là $\div 3$.
:::

::: example ex:prp-tap (Nước từ một vòi)
Một vòi nước chảy ra 3 L nước mỗi phút. Hãy viết phương trình, và tìm lượng nước trong 12 phút. Cần bao lâu để vòi chảy ra 45 L?

Lượng nước $w$ tính bằng lít tỉ lệ thuận với thời gian $t$ tính bằng phút, với $k = 3$. Vậy $w = 3 \times t$. Trong 12 phút, $w = 3 \times 12 = 36$ L. Với 45 L, $45 = 3 \times t$, nên $t = 45 \div 3 = 15$ phút.
:::

::: example ex:prp-from-one-pair (Hệ số tỉ lệ từ một cặp)
$y$ tỉ lệ thuận với $x$, và $y = 14$ khi $x = 4$. Hãy tìm $k$, và tìm $y$ khi $x = 10$.

$k = 14 \div 4 = 3.5$. Vậy $y = 3.5 \times x$, và với $x = 10$, $y = 35$.
:::

Một cặp là đủ để tìm $k$, nếu bạn biết rằng quan hệ là tỉ lệ thuận. Nhưng một cặp không thể cho bạn biết quan hệ có tỉ lệ thuận hay không. Điều đó cần câu chuyện, hoặc thêm các cặp.

## Theo chiều ngược lại

Nếu giá tiền gấp 4 lần khối lượng, thì khối lượng là giá tiền chia cho 4. Vậy khối lượng cũng tỉ lệ thuận với giá tiền.

::: proposition prop:prp-swap (Đổi chỗ hai đại lượng)
Cho $y$ tỉ lệ thuận với $x$ với hệ số $k$, và $k$ khác 0. Khi đó $x$ tỉ lệ thuận với $y$ với hệ số $\tfrac{1}{k}$.
:::

::: proof
Với mọi cặp, $y = k \times x$. Chia cả hai vế cho $k$: $x = \tfrac{1}{k} \times y$. Theo @prop:prp-equation, $x$ tỉ lệ thuận với $y$ với hệ số $\tfrac{1}{k}$.
:::

Với táo, khối lượng là $\tfrac{1}{4} \times$ giá $= 0.25 \times$ giá. Cứ 1 đồng tiền bạn được 0.25 kg.

::: pitfall pit:prp-which-k (Đại lượng nào là $x$?)
Một công thức dùng 200 g bột mì cho 4 cái bánh. Leo viết $k = 4 \div 200 = 0.02$, và Mai viết $k = 200 \div 4 = 50$. Cả hai đều đúng, nhưng họ trả lời những câu hỏi khác nhau. $k$ của Mai là lượng bột cho 1 cái bánh, 50 g: bột $= 50 \times$ số bánh. $k$ của Leo là số bánh cho 1 g bột: số bánh $= 0.02 \times$ bột. Hãy nói đại lượng nào là $y$ và đại lượng nào là $x$ trước khi bạn tìm $k$.
:::

::: check chk:prp-constant
1. $y$ tỉ lệ thuận với $x$, và $y = 21$ khi $x = 6$. Hãy tìm $k$, viết phương trình, và tìm $y$ khi $x = 10$.
2. Một máy in in 24 trang trong 3 phút với một tỉ suất đều. Hãy viết phương trình cho số trang $p$ trong $t$ phút. Cần bao lâu để in 120 trang?
3. Giá của dây thừng tỉ lệ thuận với độ dài của nó, với $k = 6$ cho mỗi mét. Hãy viết độ dài dưới dạng một bội của giá tiền.
:::
