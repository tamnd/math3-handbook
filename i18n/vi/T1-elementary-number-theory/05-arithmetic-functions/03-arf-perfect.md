---
title: Số hoàn hảo
source: content/T1-elementary-number-theory/05-arithmetic-functions/03-arf-perfect.md
source_hash: "e1f89b7f"
translator: agent
reviewed_by: ""
---

Người Hy Lạp gọi một số là hoàn hảo nếu nó bằng tổng các ước thực sự của nó, tức là các ước khác chính nó. Vậy $6 = 1 + 2 + 3$ và $28 = 1 + 2 + 4 + 7 + 14$ là số hoàn hảo. Với $\sigma$, điều kiện này được viết thành $\sigma(n) - n = n$.

::: definition def:arf-perfect (Số hoàn hảo)
Một số nguyên dương $n$ là hoàn hảo nếu $\sigma(n) = 2n$. Nó là dồi dào nếu $\sigma(n) > 2n$, và khuyết nếu $\sigma(n) < 2n$.
:::

::: lean def:arf-perfect
:::

Một số $n$ như vậy là một **số hoàn hảo**. Mọi số nguyên tố đều khuyết, vì $\sigma(p) = p + 1$, và mọi lũy thừa của một số nguyên tố cũng vậy. @fig:arf-sigma-ratio cho thấy tỉ số $\sigma(n)/n$ với $n \leq 200$. Chỉ có 6 và 28 nằm trên đường của các số hoàn hảo. Phần lớn các số nằm dưới đường đó, và trong khoảng này, các số dồi dào nằm phía trên đều chẵn.

::: figure fig:arf-sigma-ratio {fig=t1-arf-sigma-ratio width=0.95}
Tỉ số $\sigma(n)/n$ với $n \leq 200$. Các số hoàn hảo 6 và 28 nằm trên đường nét đứt ở độ cao 2. 46 số dồi dào (màu cam) nằm phía trên nó, số nhỏ nhất là 12; tất cả đều chẵn. Các số nguyên tố tạo thành dải thấp nhất, tại $1 + 1/p$.
:::

Số dồi dào lẻ nhỏ nhất là $945 = 3^3 \cdot 5 \cdot 7$, với $\sigma(945) = 40 \cdot 6 \cdot 8 = 1920$. Tỉ số $\sigma(n)/n = \sum_{d \mid n} 1/d$ không bị chặn: với $n = k!$, nó ít nhất bằng $1 + \frac12 + \dots + \frac1k$, và tổng này tăng không bị chặn.

## Euclid và Euler

Mệnh đề cuối cùng của Quyển IX trong bộ Cơ sở của Euclid, viết vào khoảng năm 300 trước Công nguyên, cho một quy tắc tạo số hoàn hảo [@joyce1996ix36]. Theo cách nói của ta: nếu $2^p - 1$ là số nguyên tố, thì $2^{p-1}(2^p - 1)$ là số hoàn hảo. Khoảng hai nghìn năm sau, Euler chứng minh rằng mọi số hoàn hảo chẵn đều có dạng này [@euler1849].

::: theorem thm:arf-euclid-euler (Euclid và Euler)
Một số chẵn $n$ là số hoàn hảo khi và chỉ khi $n = 2^{p-1}(2^p - 1)$ với $2^p - 1$ là số nguyên tố.
:::

::: proof
Cho $q = 2^p - 1$ là số nguyên tố và $n = 2^{p-1} q$. Vì $\sigma$ nhân tính và $q$ lẻ,
$$
\sigma(n) = \sigma(2^{p-1}) \sigma(q) = (2^p - 1)(q + 1) = q \cdot 2^p = 2n .
$$
Ngược lại, cho $n$ chẵn và hoàn hảo. Viết $n = 2^{k-1} m$ với $k \geq 2$ và $m$ lẻ. Khi đó
$$
2^k m = 2n = \sigma(n) = \sigma(2^{k-1}) \sigma(m) = (2^k - 1) \sigma(m) .
$$
Số lẻ $2^k - 1$ chia hết $2^k m$ và nguyên tố cùng nhau với $2^k$, nên nó chia hết $m$. Viết $m = (2^k - 1) c$. Khi đó đẳng thức cho $\sigma(m) = 2^k c = m + c$. Vì $k \geq 2$, ta có $c < m$, nên $m$ và $c$ là hai ước phân biệt của $m$ mà tổng của chúng đã bằng $\sigma(m)$. Do đó $m$ không có ước nào khác. Một số có đúng hai ước là một số nguyên tố, và các ước của nó là 1 và chính nó, nên $c = 1$ và $m = 2^k - 1$ là số nguyên tố. Vậy $n = 2^{k-1}(2^k - 1)$, và $k$ là số nguyên tố theo mệnh đề sau.
:::

Các số $2^p - 1$ mang tên Marin Mersenne, một tu sĩ người Pháp thế kỷ 17 đã nghiên cứu chúng. Một **số Mersenne** là một số $M_k = 2^k - 1$, và một **số nguyên tố Mersenne** là một số Mersenne nguyên tố.

::: proposition prop:arf-mersenne-prime-exponent (Số mũ của một số nguyên tố Mersenne)
Nếu $2^k - 1$ là số nguyên tố, thì $k$ là số nguyên tố.
:::

::: proof
Cho $k = ab$ với $1 < a < k$. Vì $x - 1$ chia hết $x^b - 1$, số $2^a - 1$ chia hết $(2^a)^b - 1 = 2^k - 1$. Hơn nữa, $1 < 2^a - 1 < 2^k - 1$, nên $2^k - 1$ là hợp số.
:::

::: lean prop:arf-mersenne-prime-exponent
:::

Chiều ngược lại sai: $2^{11} - 1 = 2047 = 23 \cdot 89$. Vậy các số hoàn hảo chẵn tương ứng một đối một với các số nguyên tố Mersenne. @fig:arf-perfect-history liệt kê tám số đầu tiên.

::: figure fig:arf-perfect-history {fig=t1-arf-perfect-history width=0.95}
Tám số nguyên tố Mersenne đầu tiên $2^p - 1$ và các số hoàn hảo $2^{p-1}(2^p - 1)$ của chúng. Bốn số hoàn hảo đầu tiên đã được biết từ thời cổ đại. Cột cuối cho năm tìm ra mỗi số nguyên tố Mersenne, theo danh sách của GIMPS [@gimps].
:::

Các số Mersenne lớn có một phép thử nguyên tố nhanh, do Lucas và Lehmer đưa ra, mà Chương 11 chứng minh. Từ năm 1996, dự án Great Internet Mersenne Prime Search (GIMPS) đã chạy phép thử này trên nhiều máy tính. Năm 2024, dự án tìm ra số nguyên tố Mersenne thứ 52 được biết, $2^{136279841} - 1$, có 41.024.320 chữ số [@gimps]. Khi đó nó là số nguyên tố lớn nhất được biết. Chưa ai biết có vô hạn số nguyên tố Mersenne hay không.

## Số hoàn hảo lẻ và cặp số thân thiết

Chưa ai biết một số hoàn hảo lẻ nào, và cũng chưa ai chứng minh được rằng không có số nào như vậy. @exr:arf-odd-perfect cho thấy một số hoàn hảo lẻ có ít nhất ba ước nguyên tố phân biệt, và người ta còn biết nhiều hơn thế. Câu hỏi này là một trong những bài toán mở lâu đời nhất của toán học.

Một câu hỏi liên quan có từ thời những người theo trường phái Pythagore. Hai số phân biệt $m$ và $n$ tạo thành một cặp số thân thiết nếu mỗi số bằng tổng các ước thực sự của số kia, tức là nếu $\sigma(m) - m = n$ và $\sigma(n) - n = m$. Cặp nhỏ nhất là $(220, 284)$:
$$
220 = 2^2 \cdot 5 \cdot 11, \quad \sigma(220) = 7 \cdot 6 \cdot 12 = 504 = 220 + 284; \qquad 284 = 2^2 \cdot 71, \quad \sigma(284) = 7 \cdot 72 = 504 .
$$
@exr:arf-amicable đưa ra một quy tắc của Thābit ibn Qurra tạo ra cặp này và các cặp khác. Bài báo của Euler [@euler1849] tìm ra nhiều cặp hơn nữa.

::: check chk:arf-perfect
1. Hãy kiểm tra rằng $496$ và $8128$ là số hoàn hảo bằng @prop:arf-tau-sigma-formulas.
2. Hãy tìm một ước của $2^{15} - 1$ và của $2^{21} - 1$ mà không dùng máy tính.
3. $n = 2^{k-1} m$ với $m$ lẻ có là số hoàn hảo không khi $m$ là một lũy thừa của 3? Hãy dùng chứng minh của @thm:arf-euclid-euler.
:::
