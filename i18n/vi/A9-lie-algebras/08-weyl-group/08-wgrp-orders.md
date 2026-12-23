---
title: "Cấp và số Coxeter"
source: content/A9-lie-algebras/08-weyl-group/08-wgrp-orders.md
source_hash: "2bb00a24"
translator: agent
reviewed_by: ""
---

Ta biết cấp của $W$ cho các kiểu cổ điển. Bây giờ ta tính nó cho mọi hệ nghiệm, cả cho những hệ lớn.

## Cấp từ một dãy nhóm con

Với $0 \leq k \leq \ell$ cho $W_k$ là nhóm con của $W$ được sinh bởi $s_1, \dots, s_k$. Vậy $W_0 = \{e\}$ và $W_\ell = W$. Các nghiệm nằm trong không gian sinh $E_k$ của $\alpha_1, \dots, \alpha_k$ lập thành một hệ nghiệm trong $E_k$ với cơ sở nghiệm này: (B2) cho $\Delta$ nói rằng các hệ số của chúng là các số nguyên cùng một dấu. Theo @thm:wgrp-generated nhóm Weyl của nó được sinh bởi $s_1, \dots, s_k$. Vậy $W_k$ là nhóm Weyl này, được mở rộng bằng ánh xạ đồng nhất trên các vectơ trực giao với $E_k$.

Cho $k \geq 1$, và cho $v \in E_k$ là vectơ với $\langle v, \alpha_k\rangle = 1$ và $\langle v, \alpha_j\rangle = 0$ với $j < k$. Nó nằm trong buồng cơ bản đóng của $W_k$. Theo @prop:wgrp-stabilizer nhóm con ổn định của nó trong $W_k$ được sinh bởi $s_1, \dots, s_{k-1}$, nên đó là $W_{k-1}$. Theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer)
$$ \lvert W_k\rvert = \lvert W_kv\rvert \cdot \lvert W_{k-1}\rvert . $$ {#eq:wgrp-chain}

::: algorithm alg:wgrp-order (Cấp của nhóm Weyl)
Đầu vào: các số nguyên $a_{ij} = \langle\alpha_i, \alpha_j\rangle$. Đầu ra: $\lvert W\rvert$.

1. Với $k = \ell, \ell - 1, \dots, 1$ lấy điểm có $p_k = 1$ và $p_j = 0$ với $j \neq k$. Tìm quỹ đạo của nó dưới $s_1, \dots, s_k$ bằng @alg:wgrp-orbit.
2. Trả về tích các kích thước của $\ell$ quỹ đạo.
:::

Điểm của thuật toán có $p_j = 0$ cả với $j > k$, nên nó có thể khác $v$ một vectơ trực giao với $E_k$. Nhóm $W_k$ cố định hiệu này, nên các quỹ đạo có cùng kích thước.

```go file=examples/A9/weyl/weyl.go region=chain
for k := len(a); k > 0; k-- {
    p := make([]int, len(a))
    p[k-1] = 1
    orbit, _ := Orbit(a, p, k)
    sizes = append(sizes, len(orbit))
}
```

::: example ex:wgrp-chain-d4 (Dãy nhóm con cho $D_4$)
Các nghiệm đơn là $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_3 - \varepsilon_4$ và $\varepsilon_3 + \varepsilon_4$. Với $k = 4$ điểm này là $v = \tfrac12(1, 1, 1, 1)$. Nó trực giao với ba nghiệm đơn đầu, và $\langle v, \alpha_4\rangle = 1$. Các phần tử của $W(D_4)$ hoán vị các tọa độ và đổi một số chẵn dấu. Vậy quỹ đạo gồm các vectơ $\tfrac12(\pm1, \pm1, \pm1, \pm1)$ với một số chẵn dấu trừ. Có $1 + 6 + 1 = 8$ vectơ như vậy.

Ba phép phản xạ đơn đầu đổi chỗ các tọa độ kề nhau, nên $W_3$, $W_2$ và $W_1$ là $S_4$, $S_3$ và $S_2$. Với $k = 3$ ta có thể lấy điểm $(0, 0, 0, -1)$, và quỹ đạo của nó có $4$ điểm. Với $k = 2$ và $k = 1$ các quỹ đạo có $3$ và $2$ điểm theo cùng cách đó. Vậy $\lvert W(D_4)\rvert = 8 \cdot 4 \cdot 3 \cdot 2 = 192$. Điều này khớp với $2^3 \cdot 4!$ từ @prop:wgrp-classical.
:::

## Các kiểu ngoại lệ

Chương 9 dựng $F_4$, $E_6$, $E_7$ và $E_8$. Trong mục này ta chỉ cần các nghiệm đơn của chúng, như là dữ liệu:

- $F_4$ trong $\mathbb{R}^4$: $\varepsilon_2 - \varepsilon_3$, $\varepsilon_3 - \varepsilon_4$, $\varepsilon_4$, $\tfrac12(\varepsilon_1 - \varepsilon_2 - \varepsilon_3 - \varepsilon_4)$;
- $E_8$ trong $\mathbb{R}^8$: $\alpha_1 = \tfrac12(\varepsilon_1 - \varepsilon_2 - \varepsilon_3 - \dots - \varepsilon_7 + \varepsilon_8)$, $\alpha_2 = \varepsilon_1 + \varepsilon_2$, và $\alpha_i = \varepsilon_{i-1} - \varepsilon_{i-2}$ với $3 \leq i \leq 8$;
- $E_7$ và $E_6$: bảy nghiệm đơn đầu và sáu nghiệm đơn đầu của $E_8$.

Các số $\langle\alpha_i, \alpha_j\rangle$ của những vectơ này là số nguyên. Chương trình của chúng tôi áp dụng các phép phản xạ đơn cho đến khi không có gì mới xuất hiện. Nó tìm thấy $48$, $72$, $126$ và $240$ vectơ, và các hệ số của mỗi vectơ có cùng một dấu.

Như vậy là đủ để biết rằng ta có các hệ nghiệm với những cơ sở nghiệm này. Mọi vectơ $w\alpha_i$ trong tập $\Phi$ là một tổ hợp nguyên của $\Delta$. Phép tính của @eq:wgrp-conjugate chỉ dùng việc $w$ giữ nguyên tích trong. Vậy phép phản xạ theo $w\alpha_i$ là $ws_iw^{-1}$, và nó bảo toàn $\Phi$. Điều này cho (R1) và (R3). Số $\langle w\alpha_i, w'\alpha_j\rangle = \langle w'^{-1}w\alpha_i, \alpha_j\rangle$ là một số nguyên, và đây là (R4). Với (R2) chỉ cần xét một nghiệm đơn, vì mọi phần tử của $\Phi$ là $w\alpha_i$ và ta có thể áp dụng $w^{-1}$. Nếu $\alpha_i$ và $c\alpha_i = w\alpha_j$ đều thuộc $\Phi$, thì $c$ là một số nguyên, và $1/c$ cũng vậy, vì $w^{-1}\alpha_i = \tfrac1c\alpha_j$. Vậy $c = \pm1$, và (R2) suy ra.

Bây giờ @alg:wgrp-order cho các cấp. Với $E_8$ các kích thước của tám quỹ đạo là $240, 56, 27, 16, 10, 3, 2, 2$, và tích của chúng là $696729600$. Với $F_4$ các kích thước là $24, 8, 3, 2$ với tích $1152$. Bảng dưới đây tập hợp các cấp, cùng với số $N$ các nghiệm dương và một số $h_W$ mà ta định nghĩa tiếp theo.

| Kiểu | $N$ | $\lvert W\rvert$ | $h_W$ |
| --- | --- | --- | --- |
| $A_1$, $A_2$, $A_3$, $A_4$ | $1$, $3$, $6$, $10$ | $2$, $6$, $24$, $120$ | $2$, $3$, $4$, $5$ |
| $B_2$, $B_3$, $B_4$ | $4$, $9$, $16$ | $8$, $48$, $384$ | $4$, $6$, $8$ |
| $D_4$, $D_5$ | $12$, $20$ | $192$, $1920$ | $6$, $8$ |
| $G_2$ | $6$ | $12$ | $6$ |
| $F_4$ | $24$ | $1152$ | $12$ |
| $E_6$ | $36$ | $51840$ | $12$ |
| $E_7$ | $63$ | $2903040$ | $18$ |
| $E_8$ | $120$ | $696729600$ | $30$ |

## Tích của mọi phép phản xạ đơn

::: definition def:wgrp-coxeter-number (Số Coxeter)
Cho $\Phi$ là một hệ nghiệm bất khả quy với cơ sở nghiệm $\alpha_1, \dots, \alpha_\ell$. Theo định nghĩa, **số Coxeter của hệ nghiệm** $\Phi$ là cấp $h_W$ của phần tử $c = s_1s_2\cdots s_\ell$ của $W$.
:::

::: lean def:wgrp-coxeter-number
:::

Trong $A_2$ phần tử $c = s_1s_2$ là một phép quay góc $120^\circ$, nên $h_W = 3$ (@fig:wgrp-coxeter-element-a2).

::: figure fig:wgrp-coxeter-element-a2 {fig=a9-wgrp-coxeter-element-a2 width=0.55}
Phần tử $c = s_1s_2$ của $W(A_2)$. Gương của $\alpha_2$ gửi $v$ đến $s_2v$, màu xám, và gương của $\alpha_1$ gửi $s_2v$ đến $cv$. Đây là một phép quay góc $120^\circ$. Sau ba lần quay, qua $cv$ và $c^2v$, ta trở lại $v$.
:::

$h_W$ có phụ thuộc vào các lựa chọn của ta không? Định nghĩa dùng một cơ sở nghiệm và một thứ tự các phần tử của nó.

- *Cơ sở nghiệm.* Theo @thm:wgrp-regular mọi cơ sở nghiệm khác là $u\Delta$ với $u \in W$. Các phép phản xạ của nó là $us_iu^{-1}$, và tích của chúng là $ucu^{-1}$ nếu ta đánh số cơ sở nghiệm đó theo cùng cách. Phần tử này có cùng cấp với $c$.
- *Thứ tự các phép phản xạ đơn.* Chuyển thừa số đầu xuống cuối cho $s_2\cdots s_\ell s_1 = s_1cs_1$, một liên hợp của $c$. Thứ tự ngược lại cho $c^{-1}$. Vậy những thay đổi này không ảnh hưởng gì. Với mọi thứ tự khác ta dùng định lý tiếp theo.

::: theorem thm:wgrp-coxeter-conjugate (Các tích của mọi phép phản xạ đơn, không chứng minh) {lean="none: Mathlib has no Coxeter elements, and the book gives no proof"}
Cho $\Delta$ là một cơ sở nghiệm của một hệ nghiệm $\Phi$. Hai tích bất kỳ của mọi phép phản xạ đơn của $\Delta$, mỗi phép dùng một lần và theo hai thứ tự bất kỳ, liên hợp với nhau trong $W$. Một chứng minh có trong [@humphreys1990, Proposition 3.16]; xem thêm [@armstrong2009, Lemma 2.6.2].
:::

Vậy $h_W$ chỉ phụ thuộc vào $\Phi$. Phép thử của chúng tôi tính cấp này cho hai mươi thứ tự ngẫu nhiên của các thừa số trong mỗi kiểu bất khả quy có hạng nhiều nhất $8$, và nó không tìm thấy giá trị nào khác.

::: proposition prop:wgrp-coxeter-table (Các số Coxeter) {lean="none: a computation of the Coxeter numbers of all types; Mathlib does not construct the root systems of each type"}
Các hệ nghiệm bất khả quy thuộc các kiểu sau đây có các số Coxeter này.

| Kiểu | $A_n$ | $B_n$, $C_n$ | $D_n$, $n \geq 3$ | $G_2$ | $F_4$ | $E_6$ | $E_7$ | $E_8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h_W$ | $n + 1$ | $2n$ | $2n - 2$ | $6$ | $12$ | $12$ | $18$ | $30$ |

Trong mỗi kiểu này $2N = \ell h_W$.
:::

::: proof
Ta dùng các cơ sở nghiệm của @prop:rsys-classical.

*$A_n$.* Ở đây $c$ là tích $(1\ 2)(2\ 3)\cdots(n\ \ n{+}1)$ của các phép chuyển vị, và thừa số cuối tác động trước. Nó gửi $i$ đến $i + 1$ với $i \leq n$, và $n + 1$ đến $1$. Vậy nó là một chu trình của $n + 1$ chữ cái, và cấp của nó là $n + 1$.

*$B_n$ và $C_n$.* Thừa số cuối đổi dấu tọa độ cuối. Vậy $c\varepsilon_i = \varepsilon_{i+1}$ với $i < n$, và $c\varepsilon_n = -\varepsilon_1$. Các lũy thừa của $c$ gửi $\varepsilon_1$ đến $\varepsilon_2, \dots, \varepsilon_n, -\varepsilon_1, \dots, -\varepsilon_n$ rồi trở lại $\varepsilon_1$. Vậy cấp là $2n$.

*$D_n$.* Tích $s_{n-1}s_n$ đổi dấu hai tọa độ cuối. Vậy $c\varepsilon_i = \varepsilon_{i+1}$ với $i < n - 1$, $c\varepsilon_{n-1} = -\varepsilon_1$ và $c\varepsilon_n = -\varepsilon_n$. Như trước, $c$ có cấp $2(n - 1)$ trên $n - 1$ tọa độ đầu. Số này chẵn, nên $c^{2n-2}\varepsilon_n = \varepsilon_n$, và cấp là $2n - 2$.

*Các kiểu khác.* Trong $G_2$ cấp của $s_1s_2$ là $m_{12} = 6$. Với $F_4$, $E_6$, $E_7$ và $E_8$ chương trình của chúng tôi áp dụng $c$ vào các nghiệm đơn cho đến khi tất cả trở lại chỗ cũ.

*Phương trình.* Số nghiệm $2N$ là $n(n + 1)$, $2n^2$ và $2n(n - 1)$ trong các kiểu cổ điển. Với các kiểu khác nó là $12 = 2 \cdot 6$, $48 = 4 \cdot 12$, $72 = 6 \cdot 12$, $126 = 7 \cdot 18$ và $240 = 8 \cdot 30$.
:::

Chương 9 chứng minh rằng danh sách các kiểu này là đầy đủ. Vậy phương trình đúng cho mọi hệ nghiệm bất khả quy. Cũng có một chứng minh bằng các trị riêng của $c$, không cần danh sách.

::: theorem thm:wgrp-coxeter-roots (Các nghiệm và số Coxeter, không chứng minh) {lean="none: Mathlib has no Coxeter numbers, and the book gives no proof"}
Cho $\Phi$ là một hệ nghiệm bất khả quy hạng $\ell$ với $N$ nghiệm dương. Khi đó $2N = \ell h_W$. Steinberg đã cho một chứng minh xử lý mọi kiểu cùng một lúc [@steinberg1959]. Một suy luận ngắn từ định lý của Coxeter về các trị riêng của $c$ có trong [@armstrong2009, Section 2.7], ở đó định lý của Coxeter được phát biểu không chứng minh.
:::

Từ bất khả quy là cần thiết. Trong $A_1 \times A_2$ phần tử $s_1s_2s_3$ có cấp $6$, nhưng $2N = 8$ và $\ell = 3$.

Cấp của $W$ cũng là tích các bậc của $\ell$ đa thức trên $E$, theo định lý Chevalley về các đa thức không đổi dưới $W$. Với $A_2$ các bậc là $2$ và $3$. Ta không dùng điều này. Công thức tích có trong [@humphreys1990, Section 3.9].

::: check chk:wgrp-orders
1. Tính bằng tay kích thước các quỹ đạo trong @alg:wgrp-order với $A_3$, và kiểm tra cấp $24$.
2. Một hệ nghiệm hạng $7$ là bất khả quy và có số Coxeter $18$. Nó có bao nhiêu nghiệm?
3. Trong $B_2$ tính $c = s_1s_2$ và mọi lũy thừa của nó. Lũy thừa nào là $w_0$?
:::
