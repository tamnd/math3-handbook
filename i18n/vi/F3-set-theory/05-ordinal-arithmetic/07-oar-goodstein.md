---
title: Định lý Goodstein
source: content/F3-set-theory/05-ordinal-arithmetic/07-oar-goodstein.md
source_hash: "73dad47e"
translator: agent
reviewed_by: ""
---

Mục này quay lại các số ở phần mở đầu chương. Quy tắc của chúng chỉ dùng số tự nhiên, nhưng chứng minh rằng chúng đạt tới $0$ dùng các số thứ tự dưới $\varepsilon_0$.

## Biểu diễn di truyền

Cố định một số tự nhiên $b \ge 2$. Để viết $n$ trong *biểu diễn di truyền cơ số $b$*, viết nó trong cơ số $b$ thành $n = b^{e_1} \cdot d_1 + \dots + b^{e_k} \cdot d_k$, với $e_1 > \dots > e_k$ và các chữ số $0 < d_i < b$, rồi viết mỗi số mũ $e_i$ trong biểu diễn di truyền cơ số $b$ theo cùng cách. Các số mũ nhỏ hơn $n$, vì $e < b^e \le n$, nên quá trình kết thúc. Ví dụ, trong cơ số 2,

$$
35 = 2^5 + 2 + 1 = 2^{2^2 + 1} + 2 + 1 .
$$

Hai phép toán tác động lên biểu diễn này. Phép *nâng cơ số* $B_b(n)$ thay mỗi $b$ bằng $b + 1$, rồi tính giá trị. *Số thứ tự* $o_b(n)$ thay mỗi $b$ bằng $\omega$:

$$
B_2(35) = 3^{3^3 + 1} + 3 + 1 , \qquad o_2(35) = \omega^{\omega^\omega + 1} + \omega + 1 .
$$

Bằng ký hiệu, $B_b(0) = o_b(0) = 0$, và với $n$ viết như trên,

$$
B_b(n) = \sum_i (b + 1)^{B_b(e_i)} \cdot d_i , \qquad o_b(n) = \sum_i \omega^{o_b(e_i)} \cdot d_i .
$$ {#eq:oar-bump}

@fig:oar-hereditary-base cho thấy phép nâng cơ số của 35 như một sự đổi nhãn trên một cây.

::: figure fig:oar-hereditary-base {fig=f3-oar-hereditary-base width=0.95}
Phép nâng từ cơ số 2 lên cơ số 3. Cây của biểu diễn di truyền cơ số 2 của $35 = 2^{2^2 + 1} + 2 + 1$ giữ nguyên; chỉ cơ số tại mỗi nút thay đổi. Đọc với cơ số 2, cây là 35. Đọc với cơ số 3, nó là $3^{28} + 4$, khoảng $2.3 \cdot 10^{13}$. Đọc với $\omega$, nó là số thứ tự $\omega^{\omega^\omega + 1} + \omega + 1$.
:::

::: lemma lem:oar-hereditary (Số thứ tự của một biểu diễn)
Cho $b \ge 2$.

1. Nếu $m < n$, thì $o_b(m) < o_b(n)$, và $B_b(m) < B_b(n)$.
2. Biểu diễn di truyền cơ số $(b + 1)$ của $B_b(n)$ là biểu diễn của $n$ với $b + 1$ thay cho $b$. Vậy $o_{b + 1}(B_b(n)) = o_b(n)$.
:::

::: proof
1. Ta dùng quy nạp mạnh trên $n$. Biểu diễn cơ số $b$ của $n$ là dạng chuẩn cơ số $b$ của nó theo nghĩa của @def:oar-normal-form, và chứng minh của @prop:oar-normal-compare đúng với mỗi cơ số $b \ge 2$. Vậy $m < n$ đúng khi các biểu diễn của $m$ và $n$ thỏa một trong hai trường hợp của mệnh đề đó. Theo giả thiết quy nạp, $o_b$ và $B_b$ giữ thứ tự của các số mũ, vốn nhỏ hơn $n$. Vậy các dạng @eq:oar-bump của $m$ và $n$ thỏa cùng trường hợp, trong cơ số $\omega$ và trong cơ số $b + 1$. Vì các chữ số của chúng nằm dưới $b < b + 1 < \omega$, các dạng này là dạng chuẩn, và @prop:oar-normal-compare cho khẳng định.
2. Theo phần 1, các số mũ $B_b(e_i)$ trong @eq:oar-bump giảm ngặt, và các chữ số $d_i$ nằm dưới $b + 1$. Vậy tổng là dạng chuẩn cơ số $(b + 1)$ của $B_b(n)$. Bằng quy nạp trên $n$, biểu diễn của mỗi số mũ $B_b(e_i)$ là biểu diễn của $e_i$ với $b + 1$ thay cho $b$. Đọc các cơ số thành $\omega$ cho $o_{b + 1}(B_b(n)) = o_b(n)$.
:::

## Dãy Goodstein

::: definition def:oar-goodstein (Dãy Goodstein)
*Dãy Goodstein* của một số tự nhiên $n$ là $g_0, g_1, g_2, \dots$, trong đó $g_0 = n$ và

$$
g_{k + 1} = \begin{cases} B_{k + 2}(g_k) - 1 & \text{nếu } g_k > 0, \\ 0 & \text{nếu } g_k = 0. \end{cases}
$$

Vậy số hạng thứ $k$ được viết trong cơ số $k + 2$, nâng lên cơ số $k + 3$, và giảm đi một.
:::

::: example ex:oar-goodstein (Hai dãy)
1. Với $n = 3$: $3 = 2 + 1$ trong cơ số 2. Phép nâng cho $3 + 1 = 4$, nên $g_1 = 3$. Trong cơ số 3, $3 = 3^1$, được nâng thành $4$, nên $g_2 = 3$. Trong cơ số 4, $3$ là một chữ số, và dãy tiếp tục là $3, 2, 1, 0$. Vậy dãy là $3, 3, 3, 2, 1, 0$, và nó đạt tới $0$ sau 5 bước. Các số thứ tự là $\omega + 1$, $\omega$, $3$, $2$, $1$, $0$.
2. Với $n = 4$: $4 = 2^2$, với số thứ tự $\omega^\omega$. Khi đó $g_1 = 3^3 - 1 = 26 = 3^2 \cdot 2 + 3 \cdot 2 + 2$, với số thứ tự $\omega^2 \cdot 2 + \omega \cdot 2 + 2$. Các số hạng tiếp theo là $41 = 4^2 \cdot 2 + 4 \cdot 2 + 1$, $60 = 5^2 \cdot 2 + 5 \cdot 2$, $83 = 6^2 \cdot 2 + 6 + 5$ và $109 = 7^2 \cdot 2 + 7 + 4$. Các số thứ tự của chúng $\omega^2 \cdot 2 + \omega \cdot 2 + 1$, $\omega^2 \cdot 2 + \omega \cdot 2$, $\omega^2 \cdot 2 + \omega + 5$ và $\omega^2 \cdot 2 + \omega + 4$ giảm ở mỗi bước.
:::

::: theorem thm:oar-goodstein (Định lý Goodstein)
Mỗi dãy Goodstein đều đạt tới $0$.
:::

::: proof
Đặt $o_k = o_{k + 2}(g_k)$, số thứ tự của số hạng thứ $k$ đọc trong cơ số của chính nó. Mỗi $o_k$ là một cây hữu hạn, nên $o_k < \varepsilon_0$ theo @prop:oar-epsilon-zero. Giả sử $g_k > 0$, và đặt $b = k + 2$. Khi đó $g_{k + 1} = B_b(g_k) - 1 < B_b(g_k)$, nên theo @lem:oar-hereditary,

$$
o_{k + 1} = o_{b + 1}(g_{k + 1}) < o_{b + 1}(B_b(g_k)) = o_b(g_k) = o_k .
$$

Vậy các số thứ tự giảm ngặt chừng nào các số hạng còn dương. Một dãy giảm ngặt các số thứ tự là hữu hạn, theo @prop:wo-basic-facts. Vậy có một số hạng $g_k$ bằng $0$.
:::

Phép nâng làm các số lớn lên, nhưng nó không thay đổi cây. Phép trừ sau đó hạ cây xuống một chút, và các cây được sắp thứ tự tốt. Với $n = 4$ các số lớn lên trong một thời gian dài: số hạng đầu tiên bằng $0$ là $g_k$ với $k = 3 \cdot 2^{402653211} - 3$ [@oeisa056193]. @fig:oar-goodstein-growth cho thấy phần đầu.

::: figure fig:oar-goodstein-growth {fig=f3-oar-goodstein-growth width=0.9}
40 số hạng đầu tiên của dãy Goodstein của 4, trên thang lôgarit. Các số hạng tăng ở mỗi bước trong số này. Dãy đạt đỉnh ở rất xa bên ngoài hình, và chỉ sau đó mới giảm về $0$.
:::

::: algorithm alg:oar-goodstein (Một bước Goodstein)
1. đầu vào: một số hạng $g > 0$ và cơ số $b$ của nó
2. viết $g$ trong cơ số di truyền $b$, thành một cây $T$
3. tính giá trị $T$ với $b + 1$ thay cho $b$; gọi giá trị là $h$
4. trả về $h - 1$, số hạng tiếp theo, trong cơ số $b + 1$
:::

Hàm Go `GoodsteinStep` dựng cây bằng `Hereditary`, hàm trả về số thứ tự $o_b(g)$ dưới dạng của gói, và tính giá trị nó bằng `Eval` trong cơ số $b + 1$. Các giá trị lớn lên nhanh, nên chúng có kiểu `*big.Int` của gói `math/big`:

```go file=examples/F3/cnf/cnf.go region=goodstein
if n.Sign() == 0 {
    return new(big.Int)
}
bumped := Eval(Hereditary(n, b), big.NewInt(b+1))
return bumped.Sub(bumped, big.NewInt(1))
```

Các phép kiểm thử kiểm tra rằng dãy của 3 là $3, 3, 3, 2, 1, 0$, rằng dãy của 4 bắt đầu bằng $4, 26, 41, 60, 83, 109$, và rằng các số thứ tự `Hereditary(g, b)` giảm ngặt dọc theo các dãy của 3, 4 và 5.

## Điều số học Peano không chứng minh được

Phát biểu của định lý Goodstein chỉ nói về số tự nhiên: với mỗi $n$ có một $k$ với $g_k = 0$. Kirby và Paris chứng minh năm 1982 rằng phát biểu này không chứng minh được trong số học Peano, lý thuyết bậc nhất của các số tự nhiên với quy nạp [@kirby1982]. Ta phát biểu kết quả này mà không chứng minh; F2 bàn về các lý thuyết bậc nhất và mô hình của chúng. Do đó mỗi chứng minh của định lý phải dùng một điều gì đó vượt ra ngoài quy nạp trên $\mathbb{N}$. Chứng minh ở trên dùng thứ tự tốt của các số thứ tự dưới $\varepsilon_0$.

::: check chk:oar-goodstein
1. Viết $100$ trong biểu diễn di truyền cơ số $3$, và cho $o_3(100)$ và $B_3(100)$.
2. Tính dãy Goodstein của $2$, cùng số thứ tự của mỗi số hạng.
3. Trong dãy của 4, số hạng $g_3 = 60$ có số thứ tự $\omega^2 \cdot 2 + \omega \cdot 2$, một giới hạn. $g_4$ trong cơ số 6 là gì, và chữ số nào của biểu diễn đã thế chỗ cho số hạng $\omega$?
:::
