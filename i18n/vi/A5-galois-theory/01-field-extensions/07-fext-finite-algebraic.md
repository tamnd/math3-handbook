---
title: Đại số trên đại số
source: content/A5-galois-theory/01-field-extensions/07-fext-finite-algebraic.md
source_hash: "240fc032"
translator: agent
reviewed_by: ""
---

$\sqrt 2 + \sqrt[3]{3}$ có đại số trên $\mathbb{Q}$ không? @ex:fext-sqrt2-cbrt3 đã tìm ra bậc của nó, nên câu trả lời là có. Nhưng tổng của hai số đại số bậc 5 và bậc 7 thì khó xử lý bằng tay hơn. Mục này chỉ ra rằng tổng, tích và thương của các phần tử đại số luôn là đại số, và nó làm điều đó mà không cần tính một đa thức nào. Công cụ là đại số tuyến tính: trong một không gian hữu hạn chiều, các lũy thừa của một phần tử không thể luôn độc lập.

## Mở rộng hữu hạn là đại số

::: theorem thm:fext-finite-algebraic (Một mở rộng hữu hạn là đại số)
Cho $L/K$ là một mở rộng hữu hạn bậc $n$. Khi đó mọi $\alpha \in L$ đều đại số trên $K$, và bậc của nó chia hết $n$.
:::

::: proof
$n + 1$ phần tử $1, \alpha, \dots, \alpha^n$ của không gian $L$ có số chiều $n$ là phụ thuộc tuyến tính trên $K$. Một quan hệ phụ thuộc $c_0 + c_1\alpha + \dots + c_n\alpha^n = 0$ với một $c_i \neq 0$ nào đó cho một đa thức khác không có nghiệm $\alpha$. Bậc chia hết $n$ theo @cor:fext-degree-divides.
:::

::: lean thm:fext-finite-algebraic
:::

Chứng minh này cũng là một phương pháp. Hãy viết các lũy thừa của $\alpha$ trong một cơ sở của $L$ và dừng lại ở lũy thừa đầu tiên phụ thuộc vào các lũy thừa trước nó. Các hệ số của quan hệ phụ thuộc đó là đa thức tối tiểu, vì không có đa thức nào có bậc nhỏ hơn nhận $\alpha$ làm nghiệm.

::: algorithm alg:fext-minpoly (Đa thức tối tiểu qua quan hệ phụ thuộc tuyến tính đầu tiên)
1. đặt $v_0 = 1$, viết trong một cơ sở của $L$ trên $K$
2. với $k = 1, 2, \dots$
3. | tính $v_k = \alpha v_{k-1}$, các tọa độ của $\alpha^k$
4. | nếu $v_k = \sum_{i < k} c_iv_i$ với các $c_i \in K$ nào đó
5. | | trả về $x^k - c_{k-1}x^{k-1} - \dots - c_0$
:::

::: example ex:fext-minpoly-sqrt23 (Đa thức tối tiểu của √2 + √3)
Cho $\theta = \sqrt 2 + \sqrt 3$. Trong cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$ của $\mathbb{Q}(\sqrt 2, \sqrt 3)$, các lũy thừa của $\theta$ là

| lũy thừa | $1$ | $\sqrt 2$ | $\sqrt 3$ | $\sqrt 6$ |
|---|---|---|---|---|
| $\theta^0$ | 1 | 0 | 0 | 0 |
| $\theta^1$ | 0 | 1 | 1 | 0 |
| $\theta^2$ | 5 | 0 | 0 | 2 |
| $\theta^3$ | 0 | 11 | 9 | 0 |
| $\theta^4$ | 49 | 0 | 0 | 20 |

Bốn hàng đầu độc lập: các hàng $\theta^1$ và $\theta^3$ chỉ dùng $\sqrt 2$ và $\sqrt 3$, với định thức $1 \cdot 9 - 1 \cdot 11 = -2$, và các hàng $\theta^0$ và $\theta^2$ chỉ dùng $1$ và $\sqrt 6$. Hàng cuối là $10\,\theta^2 - \theta^0$, vì $10 \cdot 5 - 1 = 49$ và $10 \cdot 2 = 20$. Vậy $\theta^4 = 10\theta^2 - 1$, và
$$ m_\theta = x^4 - 10x^2 + 1 . $$
:::

Hàm `MinPoly` của gói chạy phương pháp này với các số hữu tỉ chính xác. Nó giữ mỗi vectơ đã rút gọn cùng với tổ hợp các lũy thừa đã tạo ra vectơ đó, nên quan hệ phụ thuộc xuất hiện từ phép khử mà không tốn thêm gì.

```go file=examples/A5/numfield/numfield.go region=minpoly
v, comb := pw, poly.FromRats(xk)
for _, r := range rows {
    if c := v[r.pivot]; c.Sign() != 0 {
        f := new(big.Rat).Set(c)
        v = a.Sub(v, a.Scale(f, r.v))
        comb = poly.Sub(comb, poly.Scale(f, r.comb))
    }
}
p := 0
for p < len(v) && v[p].Sign() == 0 {
    p++
}
if p == len(v) {
    return poly.Monic(comb)
}
f := new(big.Rat).Inv(v[p])
rows = append(rows, row{a.Scale(f, v), poly.Scale(f, comb), p})
```

## Hữu hạn phần tử sinh đại số

::: proposition prop:fext-finite-generated (Hữu hạn nghĩa là được sinh bởi hữu hạn phần tử đại số)
Một mở rộng $L/K$ là hữu hạn khi và chỉ khi $L = K(\alpha_1, \dots, \alpha_r)$ với hữu hạn phần tử $\alpha_i$ đại số trên $K$. Khi đó
$$ [L : K] \le \prod_{i=1}^r \deg m_{\alpha_i, K} . $$
:::

::: proof
Nếu $L/K$ hữu hạn, một cơ sở $\alpha_1, \dots, \alpha_r$ sinh ra $L$, và các phần tử của nó là đại số theo @thm:fext-finite-algebraic. Ngược lại, đặt $K_0 = K$ và $K_i = K_{i-1}(\alpha_i)$, sao cho $K_r = L$ theo @prop:fext-adjoin-quotients. Phần tử $\alpha_i$ là một nghiệm của $m_{\alpha_i, K}$, một đa thức có hệ số trong $K \subseteq K_{i-1}$. Vậy đa thức tối tiểu của nó trên $K_{i-1}$ chia hết $m_{\alpha_i, K}$, và $[K_i : K_{i-1}] \le \deg m_{\alpha_i, K}$ theo @thm:fext-degree-minpoly. Công thức tháp nhân các cận này với nhau.
:::

::: lean prop:fext-finite-generated
:::

## Các phần tử đại số tạo thành một trường

::: theorem thm:fext-algebraic-subfield (Các phần tử đại số tạo thành một trường con)
Cho $L/K$ là một mở rộng. Các phần tử của $L$ đại số trên $K$ tạo thành một trường trung gian của $L/K$. Nếu $\alpha$ và $\beta$ đại số với bậc $d$ và $e$, thì $\alpha + \beta$, $\alpha - \beta$, $\alpha\beta$ và, khi $\beta \neq 0$, $\alpha/\beta$ là đại số với bậc không quá $de$.
:::

::: proof
Trường $K(\alpha, \beta)$ hữu hạn trên $K$ với bậc không quá $de$, theo @prop:fext-finite-generated. Nó chứa bốn phần tử trên, và chúng là đại số với bậc không quá $de$ theo @thm:fext-finite-algebraic. Các phần tử của $K$ là đại số, nên tập này chứa $K$, và nó đóng với các phép toán trường.
:::

::: lean thm:fext-algebraic-subfield
:::

Định lý không nói đa thức của $\alpha + \beta$ là gì. Nó chỉ nói rằng có một đa thức như vậy, với bậc không quá $de$. Để tìm nó, hãy chạy @alg:fext-minpoly trong $K(\alpha, \beta)$, với cơ sở gồm các tích $\alpha^i\beta^j$; đó là cách `numfield` tìm ra đa thức bậc sáu của $\sqrt 2 + \sqrt[3]{3}$ (@exr:fext-sqrt2-cbrt3-minpoly). Cận $de$ có thể là ngặt: $\sqrt 2 + (-\sqrt 2) = 0$ có bậc 1.

::: example ex:fext-algebraic-numbers (Trường các số đại số)
Lấy $L = \mathbb{C}$ và $K = \mathbb{Q}$. Theo @thm:fext-algebraic-subfield, các [[algebraic-number|số đại số]] tạo thành một trường con của $\mathbb{C}$, ký hiệu là $\overline{\mathbb{Q}}$. Nó chứa $\sqrt 2$, $i$, $\omega$ và $\sqrt[3]{2}$, nên nó chứa mọi số dựng từ các số này bằng bốn phép toán, chẳng hạn $(1 + \sqrt[3]{2})/(i - \sqrt 2)$. @fig:fext-algebraic-numbers cho thấy các nghiệm của một số đa thức hệ số nguyên có bậc nhỏ, một phần nhỏ của $\overline{\mathbb{Q}}$. Chương 11 chứng minh rằng $\overline{\mathbb{Q}}$ đóng đại số.
:::

::: figure fig:fext-algebraic-numbers {fig=a5-fext-algebraic-numbers width=0.9}
Các nghiệm phức của các đa thức $a_3x^3 + a_2x^2 + a_1x + a_0$ với các hệ số nguyên $|a_i| \le 3$, trong đó $a_1, a_2, a_3$ không đồng thời bằng không, được tô màu theo bậc của chúng trên $\mathbb{Q}$: bậc 1 trên đường thẳng thực, bậc 2 và bậc 3. Hình đối xứng qua trục thực, vì liên hợp phức của một nghiệm là một nghiệm.
:::

::: pitfall pit:fext-algebraic-not-finite (Đại số không có nghĩa là hữu hạn)
Mọi phần tử của $\overline{\mathbb{Q}}$ đều đại số trên $\mathbb{Q}$, nhưng $[\overline{\mathbb{Q}} : \mathbb{Q}]$ là vô hạn. Với mỗi $n \ge 1$, đa thức $x^n - 2$ bất khả quy theo tiêu chuẩn Eisenstein tại 2 (A4, @thm:irrt-eisenstein), nên $\sqrt[n]{2}$ có bậc $n$, và $[\overline{\mathbb{Q}} : \mathbb{Q}] \ge n$ theo @cor:fext-degree-divides. @thm:fext-finite-algebraic chỉ đi theo một chiều.
:::

## Tháp các mở rộng đại số

::: theorem thm:fext-algebraic-tower (Đại số trên đại số thì đại số)
Cho $K \subseteq E \subseteq L$ là các trường. Giả sử mọi phần tử của $E$ đều đại số trên $K$, và $\alpha \in L$ đại số trên $E$. Khi đó $\alpha$ đại số trên $K$.
:::

::: proof
Cho $m_{\alpha, E} = x^n + c_{n-1}x^{n-1} + \dots + c_0$, với các $c_i$ trong $E$. Chúng đại số trên $K$, nên $E' = K(c_0, \dots, c_{n-1})$ hữu hạn trên $K$ theo @prop:fext-finite-generated. Phần tử $\alpha$ là một nghiệm của một đa thức có hệ số trong $E'$, nên $E'(\alpha)$ hữu hạn trên $E'$. Theo công thức tháp, $E'(\alpha)$ hữu hạn trên $K$, và $\alpha$ đại số trên $K$ theo @thm:fext-finite-algebraic.
:::

::: lean thm:fext-algebraic-tower
:::

::: example ex:fext-nested-root (Một căn bậc hai lồng nhau)
Cho $\alpha = \sqrt{1 + \sqrt 2}$. Nó là một nghiệm của $x^2 - (1 + \sqrt 2)$ trên $E = \mathbb{Q}(\sqrt 2)$, và $E$ đại số trên $\mathbb{Q}$. Vậy $\alpha$ đại số trên $\mathbb{Q}$, và chứng minh chặn bậc của nó bởi $2 \cdot 2 = 4$. Ở đây đa thức dễ tìm: $\alpha^2 - 1 = \sqrt 2$ cho $(\alpha^2 - 1)^2 = 2$, nên $\alpha$ là một nghiệm của $x^4 - 2x^2 - 1$.
:::

Vậy các số mà ta có thể viết bằng các số nguyên, bốn phép toán và căn với bậc bất kỳ đều là đại số. Chương 9 chỉ ra rằng chiều ngược lại sai: các nghiệm của $x^5 - 4x + 2$ là đại số, nhưng không nghiệm nào trong số đó viết được theo cách này.

::: check chk:fext-finite-algebraic
1. Chặn bậc của $\sqrt 3 + \sqrt[4]{5}$ trên $\mathbb{Q}$ mà không tính một đa thức nào.
2. $\sqrt[3]{2 + \sqrt 5}$ có đại số trên $\mathbb{Q}$ không? Hãy cho một đa thức khác không nhận số này làm nghiệm.
3. Tập các số thực đại số trên $\mathbb{Q}$ có là một trường không? Nó có hữu hạn trên $\mathbb{Q}$ không?
:::
