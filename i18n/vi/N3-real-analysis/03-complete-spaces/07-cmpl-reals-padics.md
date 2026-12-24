---
title: Các số thực và các số p-adic
source: content/N3-real-analysis/03-complete-spaces/07-cmpl-reals-padics.md
source_hash: "ba00e565"
translator: agent
reviewed_by: ""
---

Các số hữu tỉ mang hai loại mêtric: khoảng cách thông thường $|x - y|$ và, với mỗi số nguyên tố $p$, khoảng cách $p$-adic $|x - y|_p$ của Chương 1. Mỗi mêtric cho một bổ sung đầy đủ của $\mathbb{Q}$. Khoảng cách thông thường cho $\mathbb{R}$, và khoảng cách $p$-adic cho một trường thuộc loại mới.

## Các số thực như một bổ sung đầy đủ

Vì $\mathbb{Q}$ trù mật trong không gian đầy đủ $\mathbb{R}$ (@thm:reals-rationals-dense), đường thẳng $\mathbb{R}$ là một bổ sung đầy đủ của $\mathbb{Q}$. Theo @thm:cmpl-completion-exists, nó là bổ sung đầy đủ duy nhất sai khác một phép đẳng cự giữ nguyên các số hữu tỉ. Điều này dùng các số thực, mà N1 lấy từ một tiên đề và dựng bằng các lát cắt Dedekind (@def:reals-dedekind-cut).

Phép dựng bổ sung đầy đủ cho một cách thứ hai để dựng $\mathbb{R}$ từ $\mathbb{Q}$, và Cantor và Méray đã dùng nó. Có một khó khăn. Một mêtric lấy giá trị thực, nên ta không thể dùng mêtric $\widehat{d}$ của @eq:cmpl-completion-metric trước khi có các số thực. Phép dựng tránh khó khăn này bằng cách chỉ làm việc với các số hữu tỉ. Một dãy số hữu tỉ là một dãy Cauchy khi với mỗi số hữu tỉ $\varepsilon > 0$ có một $N$ với $|x_m - x_n| < \varepsilon$ với $m, n \ge N$. Hai dãy như vậy tương đương khi $|x_n - y_n|$ dần tới $0$ theo cùng nghĩa đó. Một số thực là một lớp các dãy Cauchy tương đương các số hữu tỉ. Tổng và tích của hai lớp là các lớp của các tổng $x_n + y_n$ và các tích $x_n y_n$. Một lớp là dương khi các dãy của nó thỏa mãn $x_n > c$ với một số hữu tỉ $c > 0$ nào đó và mọi $n$ lớn.

Ta kiểm tra rằng các phép toán này được định nghĩa tốt, rằng chúng làm cho các lớp thành một trường sắp thứ tự, và rằng mỗi dãy Cauchy các lớp đều hội tụ. Một trường sắp thứ tự đầy đủ là duy nhất sai khác một đẳng cấu (@prop:reals-unique-field), nên các lớp và các lát cắt Dedekind cho cùng các số thực. Các lát cắt giúp dễ tìm cận trên đúng, và các dãy Cauchy giúp dễ làm số học. Các dãy cũng cho thấy cùng phương pháp đó dựng được các trường khác từ $\mathbb{Q}$, với một khoảng cách khác thay cho khoảng cách thông thường.

## Các số p-adic

Cố định một số nguyên tố $p$. Theo Chương 1, khoảng cách $p$-adic $|x - y|_p$ là một mêtric trên $\mathbb{Q}$, và thực ra là một siêu mêtric.

::: definition def:cmpl-p-adic-numbers (Số p-adic)
Bổ sung đầy đủ của $\mathbb{Q}$ đối với khoảng cách $p$-adic là không gian $\mathbb{Q}_p$ của **các số p-adic**. Hình cầu đóng đơn vị $\mathbb{Z}_p = \{ \xi \in \mathbb{Q}_p : |\xi|_p \le 1 \}$ là tập các **số nguyên p-adic**. Ở đây $|\xi|_p$ là khoảng cách từ $\xi$ đến $0$ trong $\mathbb{Q}_p$.
:::

::: lean def:cmpl-p-adic-numbers
:::

Tổng và tích của các số hữu tỉ thác triển lên $\mathbb{Q}_p$ như với các số thực. Tổng của các lớp của $(x_n)$ và $(y_n)$ là lớp của $(x_n + y_n)$, và tích là lớp của $(x_n y_n)$. Với các phép toán này, $\mathbb{Q}_p$ là một trường, và các quy tắc $|\xi \eta|_p = |\xi|_p |\eta|_p$ và $|\xi + \eta|_p \le \max(|\xi|_p, |\eta|_p)$ đúng ở đó (@exr:cmpl-qp-field). Nói riêng, $\mathbb{Q}_p$ là một không gian siêu mêtric. Trường $\mathbb{Q}_p$ khác $\mathbb{R}$ theo nhiều cách. Phần cuối của mục này cho thấy một cách: trong $\mathbb{Q}_5$ số $-1$ có một căn bậc hai, nên $\mathbb{Q}_5$ không phải là một trường sắp thứ tự.

Một số nguyên $p$-adic có các chữ số trong cơ số $p$, giống như một số thực có các chữ số thập phân, với một thay đổi: các chữ số chạy về bên trái. Với các chữ số $c_k \in \{0, 1, \dots, p - 1\}$, các tổng riêng $s_n = c_0 + c_1 p + \dots + c_{n-1} p^{n-1}$ là các số nguyên với $|s_{n+1} - s_n|_p = |c_n p^n|_p \le p^{-n}$. Theo @prop:cmpl-geometric-steps, chúng tạo thành một dãy Cauchy, nên chuỗi
$$ c_0 + c_1 p + c_2 p^2 + \cdots $$
hội tụ trong $\mathbb{Q}_p$, và giới hạn của nó nằm trong $\mathbb{Z}_p$. Chẳng hạn, các chữ số $p - 1, p - 1, \dots$ cho $s_n = p^n - 1$, và giới hạn là $-1$, như trong @ex:ms-2-adic-series với $p = 2$. Mỗi phần tử của $\mathbb{Z}_p$ là tổng của một chuỗi như vậy với các chữ số duy nhất (@exr:cmpl-completion-examples với $p = 2$). Hai số nguyên $p$-adic gần nhau khi chúng trùng nhau ở nhiều chữ số tính từ bên phải: $|\xi - \eta|_p \le p^{-k}$ khi và chỉ khi $k$ chữ số đầu tiên của chúng trùng nhau.

## Một căn bậc hai của $-1$ trong các số 5-adic

Không số thực nào có bình phương bằng $-1$. Trong $\mathbb{Q}_5$ có một số như vậy, và ta tìm nó theo từng chữ số. Chữ số đầu tiên phải là nghiệm của $x^2 + 1 \equiv 0 \pmod 5$, và $x = 2$ thỏa mãn, vì $2^2 + 1 = 5$. Bước tiếp theo tìm một nghiệm modulo $25$ trùng với $2$ modulo $5$, và cứ thế tiếp tục. Phương pháp nâng một nghiệm từ $p^k$ lên $p^{k+1}$ này là bổ đề Hensel.

::: proposition prop:cmpl-hensel-five (Một căn bậc hai của $-1$ trong $\mathbb{Q}_5$)
Có các số nguyên $x_1 = 2$, $x_2 = 7$, $x_3 = 57$, $x_4 = 182$, $\dots$ với
$$ x_k^2 + 1 \equiv 0 \pmod{5^k} \quad \text{và} \quad x_{k+1} \equiv x_k \pmod{5^k} $$
với mỗi $k$. Chúng tạo thành một dãy Cauchy đối với khoảng cách 5-adic, và giới hạn $\xi \in \mathbb{Z}_5$ của nó thỏa mãn $\xi^2 = -1$.
:::

::: proof
Ta dựng các $x_k$ bằng quy nạp. Cho $x_k^2 + 1 = 5^k c$ với một số nguyên $c$, và cho $x_k \equiv 2 \pmod 5$. Tìm $x_{k+1} = x_k + t\, 5^k$ với $t \in \{0, 1, 2, 3, 4\}$. Khi đó
$$ x_{k+1}^2 + 1 = 5^k (c + 2 x_k t) + t^2 5^{2k} . $$
Số hạng cuối chia hết cho $5^{k+1}$, nên ta cần $c + 2 x_k t \equiv 0 \pmod 5$. Vì $2 x_k \equiv 4 \equiv -1 \pmod 5$, điều kiện là $c - t \equiv 0$, và $t$ là số dư của $c$ modulo $5$. Điều này cho $x_{k+1}$, và $x_{k+1} \equiv x_k \equiv 2 \pmod 5$. Với $x_1 = 2$ ta có $c = 1$, nên $t = 1$ và $x_2 = 7$. Tiếp theo $50 = 25 \cdot 2$ cho $t = 2$ và $x_3 = 57$, và $3250 = 125 \cdot 26$ cho $t = 1$ và $x_4 = 182$.

Theo cách dựng, $|x_{k+1} - x_k|_5 \le 5^{-k}$, nên $(x_k)$ là một dãy Cauchy theo @prop:cmpl-geometric-steps, với một giới hạn $\xi$ trong $\mathbb{Q}_5$. Mỗi $x_k$ là một số nguyên, nên $|x_k|_5 \le 1$ và $|\xi|_5 \le 1$. Tích trong $\mathbb{Q}_5$ là lớp của các tích, nên $\xi^2 + 1$ là giới hạn của $x_k^2 + 1$. Vì $|x_k^2 + 1|_5 \le 5^{-k} \to 0$, giới hạn này bằng $0$, và $\xi^2 = -1$.
:::

::: lean prop:cmpl-hensel-five
:::

Các chữ số của $\xi$ trong cơ số 5 là các số $t$ của chứng minh, như trong @fig:cmpl-five-adic-digits:
$$ \xi = 2 + 1 \cdot 5 + 2 \cdot 5^2 + 1 \cdot 5^3 + 3 \cdot 5^4 + 4 \cdot 5^5 + 2 \cdot 5^6 + 3 \cdot 5^7 + \cdots . $$
Căn bậc hai còn lại là $-\xi$, với chữ số đầu tiên $3$. Trong $\mathbb{Q}_3$ không có căn bậc hai của $-1$, vì ngay cả $x^2 + 1 \equiv 0 \pmod 3$ cũng vô nghiệm (@exr:cmpl-squares-qp). Vậy các trường $\mathbb{Q}_3$, $\mathbb{Q}_5$ và $\mathbb{R}$ là các bổ sung đầy đủ khác nhau của cùng một trường $\mathbb{Q}$.

::: figure fig:cmpl-five-adic-digits {fig=n3-cmpl-five-adic-digits width=0.75}
Căn bậc hai 5-adic của $-1$ bắt đầu bằng chữ số $2$. Hàng $k$ cho thấy $x_k$, nghiệm của $x^2 + 1$ modulo $5^k$, trong cơ số 5 với chữ số thấp nhất ở bên phải. Mỗi hàng giữ các chữ số của hàng trên và thêm một chữ số mới ở bên trái, được tô màu.
:::

## Tính các chữ số

Chứng minh là một thuật toán. Với một số nguyên tố lẻ $p$ và một số nguyên $a$, nó nâng một nghiệm của $x^2 \equiv a$ modulo $p$ thành các nghiệm modulo mỗi lũy thừa của $p$, miễn là $p$ không chia hết nghiệm đầu tiên.

::: algorithm alg:cmpl-hensel (Nâng Hensel một căn bậc hai)
1. cho một số nguyên tố lẻ $p$, một số nguyên $a$, một số nguyên $x$ với $x^2 \equiv a \pmod p$ và $p \nmid x$, và một số $k \ge 1$
2. với $j = 1, 2, \dots, k - 1$
3. | đặt $c = (x^2 - a)/p^j$, một số nguyên
4. | đặt $t = -c\,(2x)^{-1}$ modulo $p$, với nghịch đảo của $2x$ modulo $p$
5. | đặt $x = x + t\, p^j$
6. trả về $x$, một nghiệm của $x^2 \equiv a \pmod{p^k}$
:::

Bước 4 cần $2x$ có nghịch đảo modulo $p$, và điều này đúng vì $p$ lẻ và không chia hết $x$. Mỗi bước tốn một vài phép toán trên các số có khoảng $k$ chữ số trong cơ số $p$. Gói Go dùng các số nguyên có kích thước bất kỳ của `math/big`, để các nghiệm là chính xác. Thân vòng lặp là:

```go file=examples/N3/padic/hensel.go region=lift
// x^2 - a = p^j c; find t with x + t p^j a root modulo p^(j+1).
c.Mul(x, x).Sub(c, a).Quo(c, pj)
inv.ModInverse(t.Lsh(x, 1), P) // the inverse of 2x modulo p
t.Mul(c, inv).Neg(t).Mod(t, P) // t = -c / (2x) modulo p
x.Add(x, t.Mul(t, pj))
pj.Mul(pj, P)
```

Các phép kiểm thử tính hai mươi chữ số đầu tiên của cả hai căn bậc hai 5-adic của $-1$. Căn bắt đầu bằng $2$ có các chữ số $2, 1, 2, 1, 3, 4, 2, 3, 0, 3, 2, 2, 0, 4, 1, 3, 2, 4, 0, 4$, chữ số thấp nhất trước. Các phép kiểm thử cũng kiểm tra rằng $x_k$ và số lập từ $k$ chữ số đầu tiên của căn bắt đầu bằng $3$ có tổng bằng $5^k$, và chúng nâng các căn bậc hai của $2$ modulo các lũy thừa của $7$ và của $-1$ modulo các lũy thừa của $13$.

::: check chk:cmpl-reals-padics
1. Tìm khoảng cách 5-adic giữa $x_3 = 57$ và $x_4 = 182$, và giữa $57$ và căn $\xi$.
2. Số hữu tỉ nào có các chữ số 3-adic $2, 2, 2, \dots$? Số nào có các chữ số $1, 0, 1, 0, \dots$?
3. Bắt đầu phép nâng với $x_1 = 3$ cho $p = 5$ và $a = -1$, và tính $x_2$ và $x_3$.
:::
