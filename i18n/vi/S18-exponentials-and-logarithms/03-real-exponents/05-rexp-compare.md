---
title: "So sánh các lũy thừa"
source: content/S18-exponentials-and-logarithms/03-real-exponents/05-rexp-compare.md
source_hash: "8ae26ae8"
translator: agent
reviewed_by: ""
---

Số nào lớn hơn, $2^{100}$ hay $3^{60}$? Số nào lớn hơn, $2^{\sqrt{3}}$ hay $3^{\sqrt{2}}$? Máy tính trả lời được câu hỏi thứ hai, nhưng nó bị tràn số với những số lớn hơn. Các quy tắc của chương này trả lời cả hai câu hỏi mà không cần máy tính. Có hai công cụ: so sánh các lũy thừa cùng cơ số bằng số mũ của chúng, và so sánh các lũy thừa cùng số mũ bằng cơ số của chúng.

## Cùng cơ số

Với cùng một cơ số, @prop:rexp-order-real quyết định. Với một cơ số lớn hơn 1, số mũ lớn hơn thắng, và với một cơ số nhỏ hơn 1, số mũ nhỏ hơn thắng.

::: example ex:rexp-same-base
(a) $2^{\sqrt{3}}$ hay $2^{1.8}$? Vì $1.8^2 = 3.24 > 3$, ta có $\sqrt{3} < 1.8$. Cơ số 2 lớn hơn 1, nên $2^{\sqrt{3}} < 2^{1.8}$.

(b) $0.9^{\pi}$ hay $0.9^{3}$? Vì $\pi > 3$ và cơ số nhỏ hơn 1, $0.9^{\pi} < 0.9^{3}$.
:::

## Cùng số mũ

::: proposition prop:rexp-base-order (Cơ số lớn hơn, lũy thừa lớn hơn)
Cho $0 < a < c$, và cho $x$ là một số thực. Nếu $x > 0$, thì $a^x < c^x$. Nếu $x < 0$, thì $a^x > c^x$.
:::

::: proof
Số $\frac{c}{a}$ lớn hơn 1. Theo quy tắc của tích các cơ số, $c^x = \left(\frac{c}{a}\right)^x a^x$. Nếu $x > 0$, thì $\left(\frac{c}{a}\right)^x > \left(\frac{c}{a}\right)^0 = 1$ theo quy tắc thứ tự, nên $c^x > a^x$, vì $a^x > 0$. Nếu $x < 0$, thì cũng như vậy $\left(\frac{c}{a}\right)^x < 1$, nên $c^x < a^x$.
:::

@fig:rexp-cross cho thấy mệnh đề trên các đồ thị của $y = 2^x$ và $y = 3^x$. Chúng cắt nhau tại $(0, 1)$. Ở bên phải, cơ số lớn hơn cho đồ thị cao hơn, và ở bên trái, nó cho đồ thị thấp hơn.

::: figure fig:rexp-cross {fig=s18-rexp-cross width=0.75}
Các đồ thị của $y = 2^x$ và $y = 3^x$ cắt nhau tại $(0, 1)$. Tại $x = 1.5$, đồ thị của $3^x$ nằm trên đồ thị của $2^x$. Tại $x = -1.5$, nó nằm dưới.
:::

::: pitfall pit:rexp-larger-base (Cơ số lớn hơn luôn cho lũy thừa lớn hơn)
Ben nói: “$3^{-2}$ lớn hơn $2^{-2}$, vì 3 lớn hơn 2.” Nhưng $3^{-2} = \frac{1}{9}$ và $2^{-2} = \frac{1}{4}$. Với một số mũ âm, cơ số lớn hơn cho lũy thừa nhỏ hơn. Hãy xem dấu của số mũ trước khi so sánh.
:::

## Làm cho các cơ số hay các số mũ bằng nhau

Khi cả cơ số lẫn số mũ đều không bằng nhau, các quy tắc về số mũ thường có thể làm cho một trong hai bằng nhau.

::: example ex:rexp-race
So sánh $2^{100}$ và $3^{60}$. Cả hai số mũ đều là bội của 20:
$$2^{100} = \left(2^5\right)^{20} = 32^{20}, \qquad 3^{60} = \left(3^3\right)^{20} = 27^{20}.$$
Vì $32 > 27$ và số mũ 20 dương, $2^{100} > 3^{60}$. @fig:rexp-race cho thấy hai tích này.
:::

::: figure fig:rexp-race {fig=s18-rexp-race width=1}
Cuộc đua của @ex:rexp-race. Số $2^{100}$ là tích của 20 thừa số 32, và $3^{60}$ là tích của 20 thừa số 27. So từng thừa số một, hàng trên thắng.
:::

::: example ex:rexp-roots-race
So sánh $2^{\sqrt{3}}$ và $3^{\sqrt{2}}$. Nâng cả hai lên lũy thừa dương $\sqrt{3}$. Theo @prop:rexp-base-order, việc này giữ nguyên thứ tự. Theo quy tắc của lũy thừa,
$$\left(2^{\sqrt{3}}\right)^{\sqrt{3}} = 2^3 = 8, \qquad \left(3^{\sqrt{2}}\right)^{\sqrt{3}} = 3^{\sqrt{6}}.$$
Vì $6 > 4$, ta có $\sqrt{6} > 2$, nên $3^{\sqrt{6}} > 3^2 = 9 > 8$. Vậy $3^{\sqrt{2}} > 2^{\sqrt{3}}$. Máy tính cũng cho cùng kết quả: $3^{\sqrt{2}} \approx 4.73$ và $2^{\sqrt{3}} \approx 3.32$.
:::

Bước cuối cùng đã dùng một sự kiện hữu ích: với $x > 0$, nếu $u^x < v^x$ với $u, v > 0$, thì $u < v$. Thật vậy, $u = v$ sẽ cho hai lũy thừa bằng nhau, và $u > v$ sẽ cho $u^x > v^x$ theo @prop:rexp-base-order.

## Ước lượng một lũy thừa

Một lũy thừa có số mũ khó tính nằm giữa hai lũy thừa có số mũ đơn giản. Hãy dùng những số mũ mà bạn biết lũy thừa của chúng, chẳng hạn các số mũ là một nửa và các số nguyên.

::: example ex:rexp-estimate
Ước lượng $5^{1.3}$. Vì $1 < 1.3 < 1.5$, ta được $5 < 5^{1.3} < 5^{1.5} = 5\sqrt{5} \approx 11.2$. Để có một cận sát hơn, $1.3 > \frac{5}{4}$ và $5^{5/4} = 5 \cdot \sqrt[4]{5} \approx 5 \cdot 1.495 \approx 7.48$. Vậy $7.4 < 5^{1.3} < 11.2$. Máy tính cho $5^{1.3} \approx 8.10$.
:::

::: check chk:rexp-compare
1. So sánh $5^{30}$ và $2^{70}$ bằng cách viết cả hai với số mũ 10.
2. Số nào lớn hơn, $0.5^{-\sqrt{2}}$ hay $0.5^{-1.5}$?
3. So sánh $2^{\sqrt{2}}$ và $\sqrt{2}^{\,2}$.
4. Chứng tỏ rằng $3^{\sqrt{5}}$ nằm giữa 9 và 27.
:::
