---
title: "Định lý Weyl"
source: content/A9-lie-algebras/05-semisimple-weyl/05-ssla-weyl.md
source_hash: "cf7e0cba"
translator: agent
reviewed_by: ""
---

Ta muốn có một phần bù cho mọi môđun con. Phần tử Casimir cho một phần bù khi thương là một môđun tầm thường có số chiều $1$. Khi đó một môđun gồm các ánh xạ tuyến tính đưa trường hợp tổng quát về trường hợp này.

## Các môđun con có đối chiều $1$

Một đại số nửa đơn tác động bằng $0$ lên mọi môđun có số chiều $1$. Thật vậy $L = [L, L]$ (@cor:kill-ideals), và các móc tác động bằng $0$, vì $\mathfrak{gl}_1$ abel. Vậy với một môđun con $W$ có đối chiều $1$ thương $V/W$ luôn tầm thường, tức là $LV \subseteq W$.

::: lemma lem:ssla-codim-one (Các môđun con có đối chiều một) {lean="none: a step in the proof of Weyl's theorem that uses the Casimir element; Mathlib has neither"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$. Cho $V$ là một môđun hữu hạn chiều trên $L$, và cho $W$ là một môđun con với $\dim V/W = 1$. Khi đó có một môđun con tầm thường $X$ có số chiều $1$ với $V = W \oplus X$.
:::

::: proof
Như ta đã thấy, $LV \subseteq W$. Ta dùng quy nạp theo $\dim W$, cho mọi đại số nửa đơn cùng một lúc. Nếu $W = 0$, thì $LV = 0$ và ta lấy $X = V$.

*Trường hợp 1: $W$ không bất khả quy.* Cho $U$ là một môđun con của $W$ với $0 \neq U \neq W$. Khi đó $W/U$ có đối chiều $1$ trong $V/U$, và $\dim W/U < \dim W$. Theo quy nạp có một môđun con $\tilde X/U$ của $V/U$ có số chiều $1$ với
$$ V/U = W/U \oplus \tilde X/U . $$
Bây giờ $U$ có đối chiều $1$ trong $\tilde X$, và $\dim U < \dim W$. Lại theo quy nạp, $\tilde X = U \oplus X$ với một môđun con tầm thường $X$ có số chiều $1$. Tổng của $W/U$ và $\tilde X/U$ là trực tiếp, nên $W \cap \tilde X = U$. Vậy $W \cap X \subseteq U \cap X = 0$. Vì $\dim W + \dim X = \dim V$, ta được $V = W \oplus X$.

*Trường hợp 2: $W$ bất khả quy và $L$ tác động bằng $0$ lên $W$.* Với $x, y \in L$ ta có $xyV \subseteq xW = 0$. Vậy $[x, y]V = 0$, và $LV = 0$, vì $L = [L, L]$. Mọi phần bù của không gian $W$ trong $V$ là một môđun con tầm thường.

*Trường hợp 3: $W$ bất khả quy và $L$ không tác động bằng $0$ lên $W$.* Gọi $K$ là hạt nhân của tác động lên $V$. Nó là một iđêan và $K \neq L$, nên $L' = L/K$ nửa đơn (@cor:kill-ideals, phần 3). Nó có cùng các môđun con trong $V$, nên ta có thể giả sử rằng $V$ trung thành. Môđun $W$ không nhất thiết trung thành, nhưng điều này không quan trọng. Đặt $c = c_V$, tồn tại theo @prop:ssla-trace-nondegenerate.

Vì $LV \subseteq W$ và $c$ là một tổng của các tích $x_iy_i$, cũng có $cV \subseteq W$. Trên $W$, $c$ là một số $\lambda$: nó giao hoán với $L$, và $W$ bất khả quy. Trên $V/W$, $c$ bằng $0$. Vậy vết của $c$ trên $V$ là $\lambda \dim W + 0$. Theo @prop:ssla-casimir-scalar nó là $\dim L \neq 0$, nên $\lambda \neq 0$.

Đặt $X = \ker c$. Nó là một môđun con, và $W \cap X = 0$ vì $\lambda \neq 0$. Ảnh của $c$ nằm trong $W$, và nó chứa $cW = W$. Vậy $\dim X = \dim V - \dim W = 1$ và $V = W \oplus X$. Môđun $X$ có số chiều $1$, nên nó tầm thường.
:::

Chỉ trường hợp 3 dùng phần tử Casimir. Nó là số $\lambda \neq 0$ trên $W$ và $0$ trên thương, nên hạt nhân của nó là đường thẳng mà ta tìm (@fig:ssla-codim-one).

::: figure fig:ssla-codim-one {fig=a9-ssla-codim-one width=0.75}
Một môđun $V$ với một môđun con bất khả quy $W$ có đối chiều $1$, được vẽ như một mặt phẳng. Toán tử $c$ nhân $W$ với $\lambda \neq 0$ và đưa mọi vectơ $v$ của $V$ vào $W$. Hạt nhân $X$ của nó là đường thẳng bất biến nằm ngoài $W$.
:::

## Trường hợp tổng quát

Cho $L$ tác động lên hai môđun $V$ và $W$. Khi đó $L$ tác động lên không gian $\operatorname{Hom}(V, W)$ các ánh xạ tuyến tính bởi
$$ (x\varphi)(v) = x\varphi(v) - \varphi(xv) . $$ {#eq:ssla-hom-action}
Như các toán tử, $x\varphi = x_W\varphi - \varphi x_V$. Đây là một môđun, vì
$$ x(y\varphi) = x_Wy_W\varphi - x_W\varphi y_V - y_W\varphi x_V + \varphi y_Vx_V . $$
Hai số hạng giữa gộp lại không đổi khi ta đổi chỗ $x$ và $y$. Vậy $x(y\varphi) - y(x\varphi) = [x, y]_W\varphi - \varphi[x, y]_V = [x, y]\varphi$.

Theo @eq:ssla-hom-action, $x\varphi = 0$ với mọi $x \in L$ khi và chỉ khi $\varphi$ là một đồng cấu môđun trên $L$. Chứng minh tìm một $\varphi$ như vậy bằng bổ đề, trong không gian ở bên trái của @fig:ssla-hom-trick.

::: theorem thm:ssla-weyl (Định lý Weyl) {lean="none: Mathlib has no Weyl theorem on complete reducibility in v4.36.0"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $V$ là một môđun hữu hạn chiều trên $L$. Khi đó mọi môđun con $W$ của $V$ có một phần bù. Vậy $V$ là một tổng trực tiếp của các môđun con bất khả quy.
:::

Định lý này là **định lý Weyl về tính hoàn toàn khả quy**.

::: proof
Nếu $W = 0$, phần bù là $V$. Cho $W \neq 0$. Trong $\operatorname{Hom}(V, W)$ ta lấy các không gian con
$$ \mathcal{V} = \{\varphi \mid \varphi|_W = a \operatorname{id}_W \text{ với một } a \in \mathbb{C}\}, \qquad \mathcal{W} = \{\varphi \mid \varphi|_W = 0\} . $$ {#eq:ssla-hom-spaces}
Cho $\varphi \in \mathcal{V}$ với $\varphi|_W = a \operatorname{id}_W$. Với $x \in L$ và $w \in W$, $(x\varphi)(w) = x(aw) - a(xw) = 0$. Vậy $x\varphi \in \mathcal{W}$. Điều này chỉ ra rằng $\mathcal{V}$ và $\mathcal{W}$ là các môđun con, và rằng $L\mathcal{V} \subseteq \mathcal{W}$. Ánh xạ $\varphi \mapsto a$ từ $\mathcal{V}$ đến $\mathbb{C}$ có hạt nhân $\mathcal{W}$. Nó là toàn ánh, vì $\operatorname{id}_W$ mở rộng được thành một ánh xạ tuyến tính $V \to W$. Vậy $\dim \mathcal{V}/\mathcal{W} = 1$.

Theo @lem:ssla-codim-one, $\mathcal{V} = \mathcal{W} \oplus \mathbb{C}\psi$ với $x\psi = 0$ cho mọi $x \in L$. Vì $\psi \notin \mathcal{W}$, ta có thể nhân $\psi$ với một số sao cho $\psi|_W = \operatorname{id}_W$. Khi đó $\psi : V \to W$ là một đồng cấu môđun trên $L$, và nó là một phép chiếu lên $W$. Vậy $\ker \psi$ là một môđun con, và $V = W \oplus \ker \psi$.

Khẳng định thứ hai suy ra bằng quy nạp theo $\dim V$. Nếu $V$ là $0$ hoặc bất khả quy, không có gì phải làm. Môđun $0$ là tổng rỗng. Nếu $V$ có một môđun con $W$ với $0 \neq W \neq V$, thì $V = W \oplus U$, và theo quy nạp $W$ và $U$ là các tổng trực tiếp của các môđun con bất khả quy.
:::

::: figure fig:ssla-hom-trick {fig=a9-ssla-hom-trick width=0.9}
Bên trái, môđun $\mathcal{V}$ gồm các ánh xạ $\varphi : V \to W$ là một số $a$ trên $W$. Các ánh xạ với $a = 0$ tạo thành $\mathcal{W}$. Bổ đề cho đường thẳng bất biến $\mathbb{C}\psi$, gặp mức $a = 1$ tại điểm $\psi$. Bên phải, $\psi$ này là một phép chiếu của $V$ lên $W$, và hạt nhân của nó là phần bù.
:::

Chứng minh không dùng các kết quả của Mục 5.2.

Định lý này là phát biểu của A6 về các môđun trên một vành. Gọi $R \subseteq \operatorname{End}(V)$ là đại số gồm mọi tổng của các tích các toán tử $x_V$, cùng với $\operatorname{id}$. Các môđun con trên $R$ của $V$ là các môđun con trên $L$. Vậy $V$ là một [[semisimple-module|môđun nửa đơn]] trên $R$ theo nghĩa của A6 (@def:ssm-semisimple-module, @thm:ssm-equivalent), và các kết quả của A6 về những môđun như vậy đúng cho $V$.

::: example ex:ssla-weyl-v1-v1 (Chứng minh cho $V(1) \otimes V(1)$)
Lấy $W = \mathbb{C}w$ trong $V = V(1) \otimes V(1)$, với $w = v_0 \otimes v_1 - v_1 \otimes v_0$ như trong @ex:ssla-v1-v1. Phép chiếu bất biến là
$$ \psi(a \otimes b) = \tfrac12\det(a, b)w, $$
trong đó $\det(a, b)$ là định thức của ma trận có các cột $a, b$. Nó là ánh xạ đồng nhất trên $W$, vì $\psi(w) = \tfrac12(1 + 1)w$. Nó bất biến vì $\det(xa, b) + \det(a, xb) = \operatorname{tr}(x)\det(a, b) = 0$ với $x \in \mathfrak{sl}_2$. Hạt nhân của nó là không gian các tensor đối xứng, tức $U \cong V(2)$.

Phần tử Casimir tìm ra cùng hai môđun con đó. Nó là $0$ trên $W$ và $4$ trên $U$, nên $U$ là không gian riêng của nó ứng với $4$.
:::

## Tìm một phần bù

Một phép chiếu bất biến là một nghiệm của các phương trình tuyến tính. Vậy ta có thể tìm một phần bù bằng máy tính, hoặc biết rằng không có phần bù nào.

::: algorithm alg:ssla-complement (Một phần bù của một môđun con)
Đầu vào: các ma trận $X_1, \dots, X_d$ của một đại số Lie trên $\mathbb{Q}^n$, và một ma trận $n \times r$ $M$ có các cột độc lập sinh ra một môđun con. Đầu ra: một cơ sở của một phần bù, hoặc câu trả lời rằng không có phần bù nào.

1. với mỗi $i$, tìm ma trận $r \times r$ $A_i$ với $X_iM = MA_i$. Nó là ma trận của tác động lên môđun con.
2. viết các phương trình tuyến tính $PM = I$ và $PX_i = A_iP$ cho $rn$ phần tử của một ma trận $r \times n$ $P$.
3. nếu các phương trình không có nghiệm, trả lời rằng không có phần bù. Nếu không, trả về một cơ sở của $\ker P$.
:::

Khi đó ma trận $MP$ là một phép chiếu bất biến lên môđun con. Ngược lại, một phần bù cho một phép chiếu như vậy, nên bước 3 cho câu trả lời đúng. Thuật toán không cần $L$ nửa đơn. Trong các phép thử của chúng tôi nó tìm được phần bù $V(2)$ trong $V(1) \otimes V(1)$, và nó trả lời rằng $\mathbb{C}e_1 \subseteq \mathbb{C}^2$ không có phần bù dưới $\mathfrak{b}_2$. Với các môđun lớn, sẽ đỡ tốn hơn nếu trước hết làm việc trên các không gian riêng của phần tử Casimir, vì mỗi không gian đó là một môđun con.

Các phương trình $PX_i = A_iP$ cho một ma trận $X_i$ được viết bởi vòng lặp sau, trong đó `equation` thêm một hàng mới gồm các số không vào hệ.

```go file=examples/A9/casimir/casimir.go region=complement
for a := range r {
    for j := range n { // entry (a, j) of p x - act p = 0
        row := equation()
        for b := range n {
            row[a*n+b].Add(row[a*n+b], x[b][j])
        }
        for b := range r {
            row[b*n+j].Sub(row[b*n+j], act[a][b])
        }
        rhs = append(rhs, new(big.Rat))
    }
}
```

::: check chk:ssla-weyl
1. Trong trường hợp 3 của bổ đề, chứng minh dùng việc $L$ nửa đơn ở đâu?
2. Cho $V$ là một môđun của $\mathfrak{sl}_2$ có số chiều $4$, với một môđun con đẳng cấu với $V(1)$. $V$ có thể là những môđun nào?
3. Cho $W \subseteq V$ là một môđun con, với $L$ nửa đơn trên $\mathbb{C}$. $V/W$ có nhúng được vào $V$ như một môđun con không?
:::
