---
title: "Vành địa phương chính quy"
label: sec:rlr-regular
source: content/A7-commutative-algebra/11-regular-local-rings/03-rlr-regular.md
source_hash: "f6a2bdcf"
translator: agent
reviewed_by: ""
---

## Định nghĩa và các ví dụ đầu tiên

::: definition def:rlr-regular-local (Vành địa phương chính quy)
Một vành địa phương Noether $(A, \mathfrak{m}, k)$ là một **vành địa phương chính quy** nếu $\operatorname{edim} A = \dim A$.
:::

::: lean def:rlr-regular-local
:::

Theo @prop:rlr-dim-edim, điều này nói rằng $\mathfrak{m}$ có một tập gồm $\dim A$ phần tử sinh. Cận $\dim A \le \operatorname{edim} A$ cho một phép thử tiện lợi: nếu $\mathfrak{m}$ có $r$ phần tử sinh và $\dim A \ge r$, thì $A$ chính quy với chiều $r$. Trong chiều $0$, định nghĩa đòi hỏi $\mathfrak{m} = 0$. Vậy các vành địa phương chính quy có chiều $0$ là các trường, và $k[x]/(x^2)$ không chính quy.

::: example ex:rlr-first (Các vành địa phương chính quy)
- Vành $\mathbb{Z}_{(p)}$ có iđêan tối đại $(p)$ và có chiều $1$.
- Vành $k[[x_1, \dots, x_n]]$ là đầy đủ hóa của $k[x_1, \dots, x_n]_{(x_1, \dots, x_n)}$ (@prop:acmp-power-series). Nó là vành Noether và địa phương, iđêan tối đại của nó là $(x_1, \dots, x_n)$, và chiều của nó là $n$ theo @cor:hsam-completion. Vậy nó chính quy.
- Vành $\mathbb{Z}[x]_{(p, x)}$ có iđêan tối đại $(p, x)$, và $0 \subset (p) \subset (p, x)$ cho $\dim \ge 2$. Vậy nó chính quy với chiều $2$, và nó không chứa trường nào.
:::

Tại gốc tọa độ, đường cong nút, đường cong lùi và nón không chính quy, theo @ex:rlr-edim. @fig:rlr-edim so sánh hai đường cong đầu với một đường thẳng.

::: figure fig:rlr-edim {fig=a7-rlr-edim width=0.95}
Một đường thẳng, một đường cong nút và một đường cong lùi tại gốc tọa độ, cùng với chiều và chiều nhúng của vành địa phương. Vành là chính quy với đường thẳng, ở đó hai số bằng nhau. Hai đường cong kỳ dị có các số $1$ và $2$.
:::

## Các điểm của không gian afin

Trên một trường đóng đại số, các iđêan tối đại của $k[x_1, \dots, x_n]$ là các iđêan $(x_1 - a_1, \dots, x_n - a_n)$, với $n$ phần tử sinh. Trên các trường khác còn có thêm những iđêan tối đại nữa, chẳng hạn $(x^2 + 1)$ trong $\mathbb{R}[x]$. Chúng không cần nhiều phần tử sinh hơn.

::: proposition prop:rlr-polynomial-local (Vành địa phương của không gian afin)
Cho $k$ là một trường bất kỳ, $P = k[x_1, \dots, x_n]$ và $\mathfrak{n}$ là một iđêan tối đại của $P$. Khi đó $\mathfrak{n}$ sinh bởi $n$ phần tử, và $P_{\mathfrak{n}}$ là một vành địa phương chính quy có chiều $n$.
:::

::: proof
Ta tìm một phần tử sinh cho mỗi biến. Với $0 \le i \le n$, đặt $P_i = k[x_1, \dots, x_i]$ và $\mathfrak{n}_i = \mathfrak{n} \cap P_i$. Theo @prop:nlst-residue-fields, áp dụng cho phép nhúng $P_i \subseteq P$, $\mathfrak{n}_i$ là một iđêan tối đại của $P_i$. Vậy $K_i = P_i/\mathfrak{n}_i$ là một trường.

Ta chứng minh bằng quy nạp theo $i$ rằng $\mathfrak{n}_i$ sinh bởi $i$ phần tử. Với $i = 0$ ta có $\mathfrak{n}_0 = 0$. Với $i \ge 1$, thương của $P_i = P_{i-1}[x_i]$ theo $\mathfrak{n}_{i-1}P_i$ là $K_{i-1}[x_i]$. Ảnh của $\mathfrak{n}_i$ là một iđêan tối đại của miền iđêan chính này, nên nó sinh bởi một đa thức. Nâng đa thức ấy lên thành $h_i \in \mathfrak{n}_i$. Khi đó $\mathfrak{n}_i = \mathfrak{n}_{i-1}P_i + (h_i)$, và iđêan này có $i$ phần tử sinh.

Vậy $\mathfrak{n} = \mathfrak{n}_n$ có $n$ phần tử sinh, và chúng sinh ra iđêan tối đại của $P_{\mathfrak{n}}$. Theo @cor:nlst-polynomial-dimension, độ cao của $\mathfrak{n}$ là $n$, và $\dim P_{\mathfrak{n}} = n$. Vậy $\operatorname{edim} P_{\mathfrak{n}} \le n = \dim P_{\mathfrak{n}}$, và $P_{\mathfrak{n}}$ chính quy.
:::

::: lean prop:rlr-polynomial-local
:::

Với $\mathfrak{n} = (x^2 + 1, y - x)$ trong $\mathbb{R}[x, y]$, trường thặng dư là $\mathbb{C}$. Chứng minh trên tìm ra $h_1 = x^2 + 1$ và $h_2 = y - x$. Không gian đối tiếp xúc có số chiều $2$ trên $\mathbb{C}$, và số chiều $4$ trên $\mathbb{R}$.

## Chiều một

::: proposition prop:rlr-dimension-one (Chính quy với chiều một)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có chiều $1$. Khi đó $A$ chính quy đúng khi $A$ là một vành định giá rời rạc.
:::

::: proof
Iđêan tối đại của một vành định giá rời rạc là iđêan chính theo @thm:dede-dvr, nên $\operatorname{edim} A \le 1 = \dim A$, và $A$ chính quy.

Ngược lại, cho $\mathfrak{m} = (\pi)$. Trước hết ta chứng minh rằng $A$ là một miền nguyên. Nếu $\pi$ lũy linh, thì $\mathfrak{m}$ sẽ là iđêan nguyên tố duy nhất, và $\dim A = 0$. Vậy $\pi^n \ne 0$ với mọi $n$. Cho $a, b \in A$ khác không. Theo định lý giao Krull (@thm:acmp-krull-intersection), $\bigcap_n \mathfrak{m}^n = 0$. Vậy có một $r$ lớn nhất sao cho $a \in (\pi^r)$, và $a = u\pi^r$ với $u \notin \mathfrak{m}$, một phần tử khả nghịch. Tương tự $b = v\pi^s$ với một phần tử khả nghịch $v$. Khi đó $ab = uv\pi^{r+s} \ne 0$. Vậy $A$ là một miền nguyên có iđêan tối đại là iđêan chính, và @thm:dede-dvr áp dụng được.
:::

::: lean prop:rlr-dimension-one
:::

Vậy các vành địa phương chính quy tổng quát hóa các vành định giá rời rạc lên mọi chiều. Ở đây không cần giả thiết $A$ là một miền nguyên. Mục tiếp theo chứng minh điều đó trong mọi chiều.

::: check chk:rlr-regular
1. Vành $\mathbb{Z}/p^2$ có phải là một vành địa phương chính quy không? Còn $\mathbb{Z}/p$ thì sao?
2. Tìm hai phần tử sinh cho iđêan tối đại của $\mathbb{Q}[x, y]$ tại điểm $(\sqrt 2, \sqrt 2)$, tức hạt nhân của $x, y \mapsto \sqrt 2$.
3. Với những $n$ nào thì vành địa phương của $k[x, y]/(y - x^n)$ tại gốc tọa độ là một vành định giá rời rạc, trong đó $n \ge 1$?
:::
