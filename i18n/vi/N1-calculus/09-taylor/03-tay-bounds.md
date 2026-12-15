---
title: Chặn sai số trong thực hành
source: content/N1-calculus/09-taylor/03-tay-bounds.md
source_hash: "ec852bf4"
translator: agent
reviewed_by: ""
---

@cor:tay-bound biến một đa thức Taylor thành một phép tính với sai số được bảo đảm. Ta cần hai thứ: một chặn $M$ của $f^{(n+1)}$ giữa $a$ và $x$, và phép tính số học cho $T_n(x)$. Mục này đưa ra ba ví dụ.

::: example ex:tay-e-digits (Các chữ số của $e$)
Đặt $s_n = \sum_{k=0}^{n} 1/k!$. Theo @ex:tay-exp-remainder với $x = 1$, tồn tại $\xi \in (0, 1)$ sao cho
$$ e - s_n = \frac{\exp(\xi)}{(n+1)!} . $$
Vì $1 < \exp(\xi) < e < 3$ theo tính đơn điệu của $\exp$ và @eq:cpl-e-bounds, ta được
$$ \frac{1}{(n+1)!} < e - s_n < \frac{3}{(n+1)!} . $$ {#eq:tay-e-error}
Bảng cho thấy $s_n$ và chặn trên. Chặn với $n = 10$ nhỏ hơn $10^{-7}$, nên $e = 2.7182818\ldots$ với bảy chữ số thập phân đúng.

| $n$ | $s_n$ | $3/(n+1)!$ |
|---|---|---|
| 5 | 2.716666666666667 | $4.2 \times 10^{-3}$ |
| 10 | 2.718281801146385 | $7.5 \times 10^{-8}$ |
| 15 | 2.718281828458994 | $1.4 \times 10^{-13}$ |
| 20 | 2.718281828459045 | $5.9 \times 10^{-20}$ |

Chặn dưới trong @eq:tay-e-error cho thấy $e \ne s_n$ với mọi $n$. @exr:tay-e-irrational biến điều này thành một chứng minh rằng $e$ là số vô tỉ.
:::

::: example ex:tay-sqrt (Một căn bậc hai tính bằng tay)
Để tính $\sqrt{1.1}$, lấy $f(x) = \sqrt{1 + x}$ và $T_2(x) = 1 + x/2 - x^2/8$ từ @ex:tay-polynomials. Khi đó $T_2(0.1) = 1 + 0.05 - 0.00125 = 1.04875$. Đạo hàm cấp ba là $f'''(t) = \tfrac38 (1 + t)^{-5/2}$, không quá $\tfrac38$ với $t \ge 0$. Theo @cor:tay-bound với $n = 2$,
$$ 0 < \sqrt{1.1} - 1.04875 \le \frac{3/8}{3!} (0.1)^3 = \frac{0.001}{16} = 6.25 \times 10^{-5} . $$
Phần dư dương vì $f''' > 0$. Giá trị đúng là $\sqrt{1.1} = 1.0488088\ldots$, và sai số thực là $5.88 \times 10^{-5}$, gần với chặn. @fig:tay-sqrt cho thấy $T_1$, $T_2$ và $T_3$ trên một khoảng lớn hơn. Chúng tốt ở gần 0 và tồi ở gần $-1$, nơi các đạo hàm của $f$ không bị chặn.
:::

::: figure fig:tay-sqrt {fig=n1-taylor-sqrt width=0.8}
Đồ thị của $\sqrt{1 + x}$ trên $(-1, 3]$, màu đen, và các đa thức Taylor $T_1$, $T_2$ và $T_3$ của nó tại 0, vẽ bằng màu. Các đa thức gần trùng với hàm số ở gần 0. Tại $x = -1$, hàm số có tiếp tuyến thẳng đứng, và không đa thức nào bám theo nó ở đó.
:::

Dấu của phần dư thường hữu ích không kém độ lớn của nó. Với $\sqrt{1 + x}$, phần dư $R_1$ âm, vì $f'' < 0$. Điều này cho bất đẳng thức $\sqrt{1 + x} \le 1 + x/2$ với $x > -1$: đồ thị nằm dưới tiếp tuyến của nó, như với mọi hàm lõm.

::: example ex:tay-sin-band (Một dải bao quanh hàm sin)
Với $\sin$ tại 0, ta có $T_3 = T_4$, nên ta có thể dùng phần dư cấp 4. Đạo hàm cấp năm là $\cos$, với $|\cos| \le 1$, nên @cor:tay-bound với $n = 4$ cho
$$ \Big| \sin x - \Big(x - \frac{x^3}{6}\Big) \Big| \le \frac{|x|^5}{120} \quad \text{với mọi số thực } x . $$ {#eq:tay-sin-band}
Vậy đồ thị của $\sin$ nằm trong dải giữa $T_3(x) - |x|^5/120$ và $T_3(x) + |x|^5/120$, như trong @fig:tay-remainder-band. Dải hẹp ở gần 0 và rộng ở xa 0. Tại $x = 1$, nó cho $\sin 1 = 0.8333\ldots$ với sai số không quá $1/120 < 0.0084$. Giá trị đúng là $\sin 1 = 0.84147\ldots$.
:::

::: figure fig:tay-remainder-band {fig=n1-remainder-band width=0.8}
Đồ thị của $\sin$, màu đen, nằm trong dải được tô bóng giữa $T_3(x) - |x|^5/120$ và $T_3(x) + |x|^5/120$. Đường nét đứt là $T_3$. Dải hẹp ở gần 0, nơi chặn sai số nhỏ.
:::

Chặn của @cor:tay-bound chỉ sát khi $|f^{(n+1)}|$ luôn gần $M$. Khi $f^{(n+1)}$ nhỏ hơn $M$ nhiều trên phần lớn khoảng, sai số thực nhỏ hơn chặn.

::: check chk:tay-bounds
1. $n$ phải lớn đến mức nào trong @eq:tay-e-error để sai số nhỏ hơn $10^{-12}$?
2. Dùng $T_1$ của $\sqrt{1 + x}$ tại 0 để ước lượng $\sqrt{1.02}$, và chặn sai số.
3. @eq:tay-sin-band cho gì tại $x = 10$? Vì sao điều này vô ích?
:::
