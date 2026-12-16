---
title: "Đường đi trên lưới"
source: content/S21-counting-and-probability/04-pascals-triangle/03-pas-paths.md
source_hash: "f594664b"
translator: agent
reviewed_by: ""
---

Các con phố của một thị trấn tạo thành một lưới ô vuông. Mia đi bộ từ góc $(0, 0)$ đến góc $(4, 3)$, 4 dãy nhà về phía đông và 3 dãy nhà về phía bắc. Để quãng đường ngắn nhất, mỗi dãy nhà đi về phía đông hoặc phía bắc. Có bao nhiêu cách đi khác nhau?

Ta vẽ lưới trong mặt phẳng với các điểm $(x, y)$ có tọa độ nguyên. Một bước sang phải cộng 1 vào $x$, và một bước lên trên cộng 1 vào $y$.

::: definition def:pas-path (Đường đi trên lưới)
Một **đường đi trên lưới** là một đường đi trên lưới từ một điểm đến một điểm khác, trong đó mỗi bước đi một đơn vị sang phải hoặc một đơn vị lên trên. Ta viết một bước sang phải là R và một bước lên trên là U.
:::

Vậy một đường đi trên lưới là một xâu gồm các chữ cái R và U. Cách đi RRURUUR đi 2 dãy nhà sang phải, 1 dãy nhà lên trên, 1 dãy nhà sang phải, 2 dãy nhà lên trên và 1 dãy nhà sang phải. Nó kết thúc ở $(4, 3)$.

::: theorem thm:pas-paths (Số các đường đi trên lưới)
Cho $a$ và $b$ là các số tự nhiên với $a, b \ge 0$. Số các đường đi trên lưới từ $(0, 0)$ đến $(a, b)$ là
$$ \binom{a + b}{a} = \frac{(a + b)!}{a! \, b!}. $$
:::

::: proof
Một đường đi trên lưới từ $(0, 0)$ đến $(a, b)$ có đúng $a$ bước R và đúng $b$ bước U, nên nó có $a + b$ bước. Xâu của nó có $a + b$ chữ cái, trong đó có $a$ chữ cái R. Các đường đi khác nhau có các xâu khác nhau, và mỗi xâu như vậy cho một đường đi kết thúc ở $(a, b)$. Vậy các đường đi ghép với các xâu.

Một xâu gồm $a + b$ chữ cái có $a$ chữ cái R được xác định bởi các vị trí của chữ cái R. Các vị trí này tạo thành một tập con có $a$ phần tử của $a + b$ vị trí, nên có $\binom{a + b}{a}$ xâu. Công thức suy ra từ @thm:cmb-formula, và cũng suy ra từ @thm:pmn-repeats.
:::

Với Mia, $a = 4$ và $b = 3$, nên có $\binom{7}{4} = 35$ cách đi.

## Lưới và tam giác

Có một cách thứ hai để đếm các đường đi, với một số ở mỗi điểm. Một đường đi đến điểm $(x, y)$ với $x, y \ge 1$ đến nơi bằng bước cuối cùng của nó. Nếu bước cuối là R, đường đi đến từ $(x - 1, y)$. Nếu bước cuối là U, đường đi đến từ $(x, y - 1)$. Vậy, theo quy tắc cộng,
$$ \text{(số đường đi đến } (x, y)) = \text{(số đường đi đến } (x - 1, y)) + \text{(số đường đi đến } (x, y - 1)). $$
Trên hai cạnh $x = 0$ và $y = 0$, có một đường đi đến mỗi điểm. @fig:pas-paths cho thấy các số với lưới của Mia.

::: figure fig:pas-paths {fig=s21-pas-paths width=0.6}
Số các đường đi trên lưới từ $(0, 0)$ đến mỗi điểm của lưới. Mỗi số là tổng của số ở bên trái nó và số ở bên dưới nó. Đường đi RRURUUR được tô màu.
:::

Với $n = x + y$ và $k = x$, tổng này chính là quy tắc Pascal: $\binom{x + y}{x} = \binom{x + y - 1}{x - 1} + \binom{x + y - 1}{x}$. Các số trên mỗi đường chéo $x + y = n$ của lưới là hàng $n$ của tam giác Pascal. Vậy lưới là tam giác được xoay đi $45^\circ$.

::: example ex:pas-through (Qua một góc phố)
Có bao nhiêu cách đi của Mia qua góc $(2, 2)$? Một cách đi qua $(2, 2)$ có hai phần. Từ $(0, 0)$ đến $(2, 2)$ có $\binom{4}{2} = 6$ đường đi. Từ $(2, 2)$ đến $(4, 3)$, cách đi cần 2 bước R và 1 bước U, nên có $\binom{3}{2} = 3$ đường đi. Theo quy tắc nhân, có $6 \cdot 3 = 18$ cách đi qua $(2, 2)$. $35 - 18 = 17$ cách đi còn lại không đi qua $(2, 2)$.
:::

Số các đường đi trên lưới từ một điểm $(p, q)$ đến một điểm $(p + a, q + b)$ cũng là $\binom{a + b}{a}$, vì chỉ số bước R và số bước U là quan trọng.

::: example ex:pas-blocked (Một con phố bị chặn)
Đoạn phố từ $(1, 1)$ đến $(2, 1)$ bị chặn. Có bao nhiêu đường đi từ $(0, 0)$ đến $(3, 2)$ không dùng đoạn phố đó? Tất cả các đường đi: $\binom{5}{3} = 10$. Một đường đi dùng đoạn phố đó đi từ $(0, 0)$ đến $(1, 1)$ theo 2 cách, và từ $(2, 1)$ đến $(3, 2)$ theo 2 cách. Vậy có $2 \cdot 2 = 4$ đường đi dùng đoạn phố bị chặn, và $10 - 4 = 6$ đường đi không dùng nó.
:::

::: pitfall pit:pas-not-power (Không phải $2^{a + b}$)
Mỗi bước là R hoặc U, và một đường đi đến $(a, b)$ có $a + b$ bước. Nhưng số đường đi không phải là $2^{a + b}$. Số các xâu gồm $a + b$ chữ cái R và U là $2^{a + b}$, và phần lớn các xâu đó không có đúng $a$ chữ cái R. Với $(2, 2)$, có $2^4 = 16$ xâu nhưng chỉ có $\binom{4}{2} = 6$ đường đi.
:::

::: check chk:pas-paths
1. Có bao nhiêu đường đi trên lưới từ $(0, 0)$ đến $(3, 3)$?
2. Vẽ đường đi URRURRU. Nó kết thúc ở đâu?
3. Có bao nhiêu đường đi trên lưới từ $(0, 0)$ đến $(5, 2)$? Tìm số đó theo hai cách: bằng @thm:pas-paths, và bằng các số tại các điểm của lưới.
4. Có bao nhiêu đường đi trên lưới từ $(0, 0)$ đến $(4, 4)$ đi qua $(1, 3)$?
:::
