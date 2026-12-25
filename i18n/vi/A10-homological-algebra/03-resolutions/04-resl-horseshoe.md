---
title: "Bổ đề móng ngựa"
source: content/A10-homological-algebra/03-resolutions/04-resl-horseshoe.md
source_hash: "b3f3b967"
translator: agent
reviewed_by: ""
---

## Từ hai đầu vào giữa

Lấy dãy khớp $0 \to \mathbb{Z}/2 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, và lấy giải thức của cả hai đầu bằng $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$. Ta có thể dựng một giải thức của số hạng giữa từ hai giải thức đó không? Tổng của hai phức là sai: nó là giải thức của $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. Ma trận cần thêm một phần tử nữa, đi từ bên phải sang bên trái.

::: theorem thm:resl-horseshoe (Bổ đề móng ngựa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $0 \to A' \xrightarrow{i} A \xrightarrow{p} A'' \to 0$ là khớp trong một phạm trù abel.

1. Cho $\varepsilon'\colon P' \to A'$ và $\varepsilon''\colon P'' \to A''$ là các giải thức xạ ảnh. Khi đó $A$ có một giải thức xạ ảnh $\varepsilon\colon P \to A$ với $P_n = P'_n \oplus P''_n$ và
$$ d(a, c) = (d'a + \theta c,\ d''c), \qquad \varepsilon(a, c) = i\varepsilon'a + \lambda c $$ {#eq:resl-horseshoe}
với các cấu xạ $\theta_n\colon P''_n \to P'_{n-1}$ và $\lambda\colon P''_0 \to A$ nào đó. Các phép nhúng và các phép chiếu lập thành một dãy khớp các phức $0 \to P' \to P \to P'' \to 0$ trên dãy đã cho.
2. Cho $\eta'\colon A' \to I'$ và $\eta''\colon A'' \to I''$ là các giải thức nội xạ. Khi đó $A$ có một giải thức nội xạ $\eta\colon A \to I$ với $I^n = I'^n \oplus I''^n$, sao cho các phép nhúng và các phép chiếu lập thành một dãy khớp các phức $0 \to I' \to I \to I'' \to 0$ trên dãy đã cho.
:::

Đây là **bổ đề móng ngựa**. Tên gọi đến từ các dữ liệu đã cho trong @fig:resl-horseshoe: hai cột và hàng dưới cùng, mở ở phía trên. Ta viết các cấu xạ từ một tổng bằng các chữ $a$ và $c$, như với các môđun.

::: figure fig:resl-horseshoe {fig=a10-resl-horseshoe width=0.95}
Móng ngựa. Phần màu đen đã cho: hàng khớp ở dưới cùng và các giải thức của hai đầu của nó. Cột giữa có màu được dựng từ dưới lên. Các mũi tên nét đứt là $\lambda$ và $\theta_n$, đi từ cột phải sang bên trái.
:::

::: proof
Phần 2 là phần 1 trong $\mathcal{A}^{\mathrm{op}}$. Với phần 1, @eq:resl-horseshoe cho $\varepsilon d = 0$ và $d^2 = 0$ đúng khi
$$ i\varepsilon'\theta_1 + \lambda d''_1 = 0, \qquad d'_{n-1}\theta_n + \theta_{n-1}d''_n = 0 \quad (n \geq 2) . $$ {#eq:resl-theta}

*Các mũi tên $\lambda$ và $\theta_1$.* Vì $p$ là toàn cấu, có $\lambda\colon P''_0 \to A$ với $p\lambda = \varepsilon''$. Khi đó $p\lambda d''_1 = \varepsilon''d''_1 = 0$, nên $\lambda d''_1 = i\mu$ với một cấu xạ $\mu\colon P''_1 \to A'$. Vì $\varepsilon'$ là toàn cấu, có $\theta_1$ với $\varepsilon'\theta_1 = -\mu$.

*Mũi tên $\theta_2$.* Ta có $i\mu d''_2 = \lambda d''_1d''_2 = 0$, và $i$ là đơn cấu, nên $\mu d''_2 = 0$. Do đó $\varepsilon'(-\theta_1d''_2) = 0$, và @lem:resl-lift cho $\theta_2$ với $d'_1\theta_2 = -\theta_1d''_2$.

*Các mũi tên $\theta_n$ với $n \geq 3$.* Ta có $d'_{n-2}(-\theta_{n-1}d''_n) = \theta_{n-2}d''_{n-1}d''_n = 0$. Vậy @lem:resl-lift cho $\theta_n$ với $d'_{n-1}\theta_n = -\theta_{n-1}d''_n$.

*Cột giữa là một giải thức.* Dãy $0 \to P' \to P \to P'' \to 0$ là một dãy khớp các phức. Trong dãy khớp dài đối đồng điều của nó (@thm:lexh-long-exact), các số hạng $H^i(P')$ và $H^i(P'')$ bằng $0$ với $i \neq 0$. Vậy $H^i(P) = 0$ với $i \neq 0$, và $0 \to H^0(P') \to H^0(P) \to H^0(P'') \to 0$ là khớp. Các cấu xạ cảm sinh bởi $\varepsilon'$, $\varepsilon$ và $\varepsilon''$ đưa dãy này đến dãy đã cho, vì $\varepsilon(a, 0) = i\varepsilon'a$ và $p\varepsilon(a, c) = \varepsilon''c$. Hai cấu xạ ngoài là đẳng cấu, nên cấu xạ giữa là một đẳng cấu theo bổ đề năm (@thm:chcx-five).
:::

Dãy $0 \to P' \to P \to P'' \to 0$ chẻ ra ở từng bậc. Vậy mỗi hàm tử cộng tính $F$ cho một dãy khớp các phức $0 \to F(P') \to F(P) \to F(P'') \to 0$, cả khi $F$ không khớp. Dãy khớp dài của nó là công cụ chính của Chương 4. Theo @eq:resl-theta, $\theta$ là một cấu xạ giữa các phức từ $P''[-1]$ đến $P'$, và $P$ là nón của nó (@def:lexh-cone) với các hạng tử theo thứ tự ngược lại.

::: example ex:resl-horseshoe-z4 (Số hạng giữa của dãy mở đầu)
Ở đây $P'$ và $P''$ đều là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$, và $i(1) = 2$. Mũi tên $\lambda\colon \mathbb{Z} \to \mathbb{Z}/4$ phải nâng $\varepsilon''(1) = 1$, và ta lấy $\lambda(1) = 1$. Khi đó $\lambda d''(1) = 2 = i(1)$, nên $\mu(1) = 1$ trong $\mathbb{Z}/2$. Ta cần một số nguyên $\theta_1$ với $\varepsilon'\theta_1 = -\mu$, tức là một số lẻ bất kỳ, và ta lấy $-1$. Kết quả là
$$ 0 \to \mathbb{Z}^2 \xrightarrow{\ \left(\begin{smallmatrix} 2 & -1 \\ 0 & 2 \end{smallmatrix}\right)\ } \mathbb{Z}^2 \xrightarrow{\ (2 \ \ 1)\ } \mathbb{Z}/4 \to 0 . $$
Kiểm tra: hợp thành gửi $(a, c)$ đến $2(2a - c) + 2c = 4a = 0$. Định thức của ma trận là $4$, nên đối hạt nhân có bốn phần tử. Cột thứ hai cho $e_1 = 2e_2$, nên đối hạt nhân là cyclic, với phần tử sinh $e_2$.

Với $\theta_1 = 0$, hay một số chẵn bất kỳ, đối hạt nhân là $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. Chương 5 biến điều này thành một phân loại các mở rộng.
:::

::: check chk:resl-horseshoe
1. Viết móng ngựa cho $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, với $P' = \mathbb{Z}$ ở bậc $0$.
2. Cho $A = A' \oplus A''$. Bạn có thể lấy $\lambda$ và $\theta$ nào?
3. Cột giữa có các hạng $2, 2$, nhưng $\mathbb{Z}/4$ có một giải thức với các hạng $1, 1$. Khẳng định nào của @sec:resl-comparison so sánh hai giải thức này?
:::
