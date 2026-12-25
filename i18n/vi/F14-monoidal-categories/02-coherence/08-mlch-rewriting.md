---
title: Hai chứng minh khác
source: content/F14-monoidal-categories/02-coherence/08-mlch-rewriting.md
source_hash: "5d17be43"
translator: agent
reviewed_by: ""
---

Ta có thể chứng minh định lý nhất quán từ đồ thị của @sec:mlch-opening, từng mặt một, không? Và một trợ lý chứng minh quyết định như thế nào rằng hai cấu xạ hình thức bằng nhau?

## Đồ thị của các cách đặt dấu ngoặc

Cố định $n$ chữ khác nhau. Ta xét các từ chứa mỗi chữ đúng một lần, theo thứ tự đã cho, và không chứa $I$. Một *bước* thay một phần $(x \otimes y) \otimes z$ của một từ bằng $x \otimes (y \otimes z)$, trong đó $x$, $y$ và $z$ là các từ. Trong gói `coherence` của chương này, một từ có các trường `Left` và `Right`, bằng `nil` với một chữ, và `Prod` lập một tích. Hàm `Steps` tìm mọi bước đi từ một từ. Nó xét các dấu ngoặc ngoài cùng trước, rồi nhân tử trái, rồi nhân tử phải:

```go file=examples/F14/coherence/coherence.go region=steps
if w.Left == nil {
    return nil
}
var out []*Word
if v := w.Left; v.Left != nil {
    out = append(out, Prod(v.Left, Prod(v.Right, w.Right)))
}
for _, v := range Steps(w.Left) {
    out = append(out, Prod(v, w.Right))
}
for _, v := range Steps(w.Right) {
    out = append(out, Prod(w.Left, v))
}
return out
```

Xuất phát ở từ có mọi dấu ngoặc ở bên trái, các bước như thế đi tới 14 đỉnh và 21 cạnh của @fig:mlch-associahedron. Hai bước khác nhau từ cùng một từ là chỗ bắt đầu của một mặt, và chương trình đếm được 3 hình vuông và 6 ngũ giác. Khối đa diện có các mặt này là **đa diện kết hợp** (associahedron) có số chiều $3$. Các con số phù hợp với công thức Euler: $14 - 21 + 9 = 2$. Stasheff tìm ra các đa diện này, mỗi số nhân tử cho một đa diện, khi ông nghiên cứu các vòng lặp trong tôpô [@stasheff1963]. Với bốn nhân tử, ta được ngũ giác.

Một đường đi dài bao nhiêu? Trong @sec:mlch-opening ta đã thấy một đường đi có ba bước và một đường đi có sáu bước.

::: proposition prop:mlch-routes (Đường đi ngắn nhất và dài nhất)
Cho $n \ge 2$. Xét các đường đi bắt đầu ở từ có mọi dấu ngoặc ở bên trái và kết thúc ở từ có mọi dấu ngoặc ở bên phải. Mỗi đường đi như thế có ít nhất $n - 2$ và nhiều nhất $\frac{(n - 1)(n - 2)}{2}$ bước. Cả hai số này đều đạt được.
:::

::: proof
Cho $L_n = L_{n - 1} \otimes x_n$ với $L_1 = x_1$ là từ đầu, và cho $R_n = x_1 \otimes R'$ là từ cuối, trong đó $R'$ là tích của $x_2, \dots, x_n$ với mọi dấu ngoặc ở bên phải.

*Cận dưới.* Độ sâu của một chữ trong một từ là số các tích chứa nó. Một bước $(x \otimes y) \otimes z \to x \otimes (y \otimes z)$ làm độ sâu của các chữ của $z$ tăng $1$, làm độ sâu của các chữ của $x$ giảm $1$, và giữ nguyên các độ sâu khác. Chữ cuối $x_n$ có độ sâu $1$ trong $L_n$ và độ sâu $n - 1$ trong $R_n$. Vậy ta cần ít nhất $n - 2$ bước.

*Một đường đi ngắn nhất.* Bắt đầu với $L_{n - 1} \otimes x_n$ và luôn làm bước ở các dấu ngoặc ngoài cùng:
$$ (L_{k - 1} \otimes x_k) \otimes u \to L_{k - 1} \otimes (x_k \otimes u) \quad \text{với } k = n - 1, n - 2, \dots, 2 . $$
Đó là $n - 2$ bước, và từ cuối là $x_1 \otimes (x_2 \otimes \cdots)$ với mọi dấu ngoặc ở bên phải.

*Cận trên.* Với một từ $w$, cho $m(w)$ là tổng sau: với mỗi tích $u \otimes v$ trong $w$, ta cộng số chữ của nhân tử trái $u$. Một bước thay đổi hai trong số các tích. Trước bước đó, nhân tử trái của chúng là $x \otimes y$ và $x$. Sau bước đó, chúng là $x$ và $y$. Vậy bước này làm $m$ giảm đi số chữ của $x$, ít nhất là $1$. Trong $L_n$, các nhân tử trái có $1, 2, \dots, n - 1$ chữ. Trong $R_n$, mỗi nhân tử trong số $n - 1$ nhân tử trái là một chữ. Vậy một đường đi có nhiều nhất
$$ m(L_n) - m(R_n) = \frac{n(n - 1)}{2} - (n - 1) = \frac{(n - 1)(n - 2)}{2} $$
bước.

*Một đường đi dài nhất.* Ta dùng quy nạp theo $n$. Với $n = 2$ không có bước nào phải làm. Với $n \ge 3$, trước hết đi từ $L_{n - 1}$ tới $R_{n - 1}$ bên trong nhân tử trái của $L_{n - 1} \otimes x_n$, bằng $\frac{(n - 2)(n - 3)}{2}$ bước. Sau đó đẩy $x_n$ tới tận cùng bên phải:
$$ (x_1 \otimes (x_2 \otimes \cdots)) \otimes x_n \to x_1 \otimes ((x_2 \otimes \cdots) \otimes x_n) \to \cdots $$
Làm một bước cho mỗi chữ $x_1, \dots, x_{n - 2}$, ta được $R_n$. Tổng là $\frac{(n - 2)(n - 3)}{2} + (n - 2) = \frac{(n - 1)(n - 2)}{2}$.
:::

Với năm nhân tử, các số là $3$ và $6$, tức hai đường đi của @sec:mlch-opening. @fig:mlch-routes vẽ chúng với độ đo $m$ làm độ cao.

::: figure fig:mlch-routes {fig=f14-mlch-routes width=0.95}
Đường đi ngắn nhất và đường đi dài nhất cho năm nhân tử. Độ cao của một từ là độ đo $m$ của nó, đi từ $10$ tới $4$. Đường ngắn giảm $3$, $2$ và $1$, là kích thước của các khối $x$ mà nó dời. Mỗi bước của đường dài có khối $x$ là một chữ, nên nó giảm $1$ và có sáu bước.
:::

## Một chứng minh bằng cách viết lại

Ta dùng đồ thị để chứng minh định lý nhất quán cho các từ không có vật đơn vị. Mỗi bước làm $m$ giảm, nên không có đường đi vô hạn. Nếu không có bước nào bắt đầu ở $w$, thì mọi nhân tử trái trong $w$ là một chữ, và $w$ là dạng chuẩn. Vậy mỗi đường đi mà ta kéo dài đến khi không thể tiếp tục sẽ kết thúc ở dạng chuẩn $r(\bar w)$. Ta khẳng định rằng mọi đường đi từ $w$ tới $r(\bar w)$ cho cùng một cấu xạ hình thức $n_w$. Ta dùng quy nạp theo $m(w)$. Cho hai đường đi bắt đầu bằng các bước $s \colon w \to w_1$ và $t \colon w \to w_2$. Nếu $s = t$, thì khẳng định cho $w_1$ kết thúc chứng minh. Nếu $s \neq t$, có hai trường hợp cho các tích mà $s$ và $t$ tác động:

- Tích này là nhân tử trái của tích kia. Khi đó một phần của $w$ là $((x \otimes y) \otimes z) \otimes u$, và $s$ và $t$ là các bước đầu của hai phía của ngũ giác.
- Trong mọi trường hợp khác, hai bước thay đổi các phần tách rời, hoặc một bước xảy ra bên trong một trong các khối $x$, $y$, $z$ của bước kia. Khi đó ta có thể làm chúng theo thứ tự nào cũng được. Hình vuông giao hoán, vì $\otimes$ là một hàm tử hoặc vì $\alpha$ tự nhiên.

Trong cả hai trường hợp, ta được một từ $w_3$ và các đường đi $w_1 \to w_3$ và $w_2 \to w_3$ khép lại một mặt giao hoán. Đi tiếp từ $w_3$ tới dạng chuẩn. Theo khẳng định cho $w_1$ và cho $w_2$, cả hai đường đi có thể đi qua $w_3$. Vì mặt này giao hoán, chúng cho cùng một cấu xạ.

Còn phải đi từ các đường đi tới mọi cấu xạ hình thức. Với mỗi bước $s \colon v \to w$, ta có $n_w \circ s = n_v$, theo khẳng định trên. Đây là một đẳng thức như trong @eq:mlch-claim, và nó chuyển sang các nghịch đảo và các hợp thành. Vậy mỗi cấu xạ hình thức $v \to w$ lập từ các phép kết hợp là $n_w^{-1} \circ n_v$.

Ngũ giác là mặt duy nhất không suy ra được từ các quy tắc cho các hàm tử và các ánh xạ tự nhiên. Với các vật đơn vị thì có nhiều trường hợp hơn, và ta cần tam giác cùng với hai tam giác khác của @thm:mnct-kelly. Chứng minh của Mac Lane có dạng này [@maclane1963natural].

## Một chứng minh bằng chuẩn hóa

Chứng minh thứ hai là một phép tính. Đặt mọi dấu ngoặc ở bên *trái* và giữ một vật đơn vị ở đầu: với một dãy $p$ các chữ, cho
$$ \hat{p} = ((I \otimes s_1) \otimes s_2) \otimes \cdots \otimes s_n , \qquad \widehat{()} = I . $$
Khi đó $\widehat{p \, s} = \hat p \otimes s$ với mỗi chữ $s$. Bây giờ một từ $v$ tác động lên các vật như thế từ bên phải. Với mỗi $p$ và $v$, định nghĩa một cấu xạ hình thức $c_{p, v} \colon \hat p \otimes v \to \widehat{p \, \bar v}$ bằng đệ quy theo $v$:
$$ c_{p, s} = 1 , \qquad c_{p, I} = \rho_{\hat p} , \qquad c_{p, v \otimes w} = c_{p \bar v, w} \circ (c_{p, v} \otimes 1_w) \circ \alpha^{-1}_{\hat p, v, w} . $$ {#eq:mlch-normalize}
Ta khẳng định rằng với mỗi cấu xạ hình thức $f \colon v \to w$ và mọi $p$
$$ c_{p, w} \circ (1_{\hat p} \otimes f) = c_{p, v} . $$ {#eq:mlch-normalize-claim}

- Với $f = \alpha_{u, v, w}$, viết cả hai vế ra bằng @eq:mlch-normalize. Theo tính tự nhiên của $\alpha$, chúng khác nhau ở hai phía của ngũ giác cho $\hat p$, $u$, $v$ và $w$.
- Với $f = \lambda_v$, ta có $c_{p, I \otimes v} = c_{p, v} \circ (\rho_{\hat p} \otimes 1_v) \circ \alpha^{-1}$. Đó là $c_{p, v} \circ (1 \otimes \lambda_v)$ theo tam giác.
- Với $f = \rho_v$, ta có $c_{p, v \otimes I} = \rho \circ (c_{p, v} \otimes 1_I) \circ \alpha^{-1} = c_{p, v} \circ \rho_{\hat p \otimes v} \circ \alpha^{-1}$. Đó là $c_{p, v} \circ (1 \otimes \rho_v)$ theo đẳng thức thứ hai của @thm:mnct-kelly.
- Khẳng định chuyển sang các nghịch đảo và các hợp thành. Với $f \otimes f'$, ta dùng khẳng định cho $f$ với $p$ và khẳng định cho $f'$ với $p \, \bar v = p \, \bar w$.

Với $p = ()$, khẳng định nói rằng $1_I \otimes f = c_{(), w}^{-1} \circ c_{(), v}$ chỉ phụ thuộc vào $v$ và $w$. Theo tính tự nhiên của $\lambda$, ta có $f = \lambda_w \circ (1_I \otimes f) \circ \lambda_v^{-1}$. Vậy có nhiều nhất một $f \colon v \to w$. Ta lại được định lý nhất quán, cho mọi từ.

Họ $c_{p, v}$ nói rằng từ $v$ cũng chính là phép toán "thêm các chữ của $v$ vào cuối". Đó lại là ý tưởng của Cayley. Chứng minh trong Mathlib là chứng minh này.

## Một trợ lý chứng minh làm gì

Trong Lean, các phép kết hợp được viết ra, và một đẳng thức có thể chứa nhiều phép kết hợp. Chiến thuật `monoidal_coherence` chứng minh một đẳng thức giữa hai cấu xạ hình thức, theo cách chứng minh bằng chuẩn hóa. Chiến thuật `monoidal` xử lý một đẳng thức $f = g$ trong đó $f$ và $g$ còn chứa các cấu xạ khác $h_1, \dots, h_k$. Nó đưa cả hai vế về dạng
$$ a_0 , \; h_1 , \; a_1 , \; h_2 , \; \dots , \; h_k , \; a_k , $$
trong đó mỗi $a_i$ là hình thức và mỗi $h_i$ được nhân với các ánh xạ đồng nhất ở cả hai phía. Sau đó nó so sánh hai danh sách. Các phần hình thức bằng nhau theo tính nhất quán, và các cấu xạ $h_i$ phải như nhau ở cả hai vế. Một chiến thuật cũ hơn, `coherence`, làm gần như thế. Không chiến thuật nào như vậy tìm được một đẳng thức cần một tính chất của $h_i$, chẳng hạn $h_1 \circ h_2 = 1$. Đó là một bước mà bạn phải tự làm.

::: check chk:mlch-rewriting
1. Một đường đi từ $(ab)((cd)e)$ tới $a(b(c(de)))$ có bao nhiêu bước? Trước hết hãy dùng độ đo $m$.
2. Từ $(((ab)c)d)e$ có ba bước bắt đầu. Với mỗi cặp trong số đó, hãy nói mặt tương ứng là ngũ giác hay hình vuông.
3. Chiến thuật `monoidal` có thể chứng minh rằng $\alpha_{X, X, X} = 1$ nếu $X \otimes X = X$ không?
:::
