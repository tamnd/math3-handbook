---
title: "Toán tử Hilbert-Schmidt"
source: content/N7-functional-analysis/10-compact-spectral-theorem/05-cst-hilbert-schmidt.md
source_hash: "4f375cf9"
translator: agent
reviewed_by: ""
---

Chương 3 đã chặn một toán tử tích phân bởi chuẩn của nhân của nó: $\lVert T_k \rVert \le \lVert k \rVert_{L^2}$ (@prop:bop-kernel-bound). Với $K$, nhân có
$$ \lVert k \rVert_{L^2}^2 = \int_0^1 \!\! \int_0^1 \big( \min(x, y) - x y \big)^2 \, dy \, dx = 2 \int_0^1 \frac{x^3}{3} (1 - x)^2 \, dx = \frac{1}{90} , $$
vì nhân bằng $y (1 - x)$ khi $y \le x$. Vậy $\lVert K \rVert \le 1/\sqrt{90} = 0.10541$, trong khi $\lVert K \rVert = 1/\pi^2 = 0.10132$. Mục này chỉ ra rằng chuẩn của nhân đo toàn bộ dãy trị riêng.

## Chuẩn Hilbert-Schmidt

Trong mục này $H_1$ và $H_2$ là các không gian Hilbert khả li, nên chúng có các hệ trực chuẩn đầy đủ đếm được (@thm:hilb-separable).

::: definition def:cst-hilbert-schmidt (Toán tử Hilbert-Schmidt)
Cho $T \in B(H_1, H_2)$, và cho $(u_n)$ là một hệ trực chuẩn đầy đủ đếm được của $H_1$. Khi đó $T$ được gọi là một **toán tử Hilbert-Schmidt** nếu
$$ \lVert T \rVert_{\mathrm{HS}}^2 = \sum_n \lVert T u_n \rVert^2 < \infty . $$
Số $\lVert T \rVert_{\mathrm{HS}} \ge 0$ là chuẩn Hilbert-Schmidt của $T$.
:::

::: lean def:cst-hilbert-schmidt
:::

Tổng này không phụ thuộc vào hệ $(u_n)$. Cho $(v_m)$ là một hệ trực chuẩn đầy đủ đếm được của $H_2$. Theo @thm:hilb-parseval, áp dụng hai lần, và vì một chuỗi kép các số hạng $\ge 0$ có thể lấy tổng theo thứ tự nào cũng được,
$$ \sum_n \lVert T u_n \rVert^2 = \sum_n \sum_m |\langle v_m, T u_n \rangle|^2 = \sum_m \sum_n |\langle T^* v_m, u_n \rangle|^2 = \sum_m \lVert T^* v_m \rVert^2 . $$
Vế phải không phụ thuộc vào $(u_n)$, và $\lVert T^* \rVert_{\mathrm{HS}} = \lVert T \rVert_{\mathrm{HS}}$.

::: proposition prop:cst-hs-compact (Các toán tử Hilbert-Schmidt là compact)
Cho $T \in B(H_1, H_2)$ là một toán tử Hilbert-Schmidt. Khi đó:

1. $\lVert T \rVert \le \lVert T \rVert_{\mathrm{HS}}$;
2. $T$ compact;
3. $\lVert T \rVert_{\mathrm{HS}}^2 = \sum_n s_n(T)^2$, và nếu $H_1 = H_2$ và $T$ tự liên hợp thì $\lVert T \rVert_{\mathrm{HS}}^2 = \sum_n \mu_n^2$.
:::

::: proof
Với phần 1, cho $x = \sum_n c_n u_n$ với $c_n = \langle u_n, x \rangle$. Do tính liên tục, $T x = \sum_n c_n T u_n$, và theo bất đẳng thức Cauchy-Schwarz cho tổng, $\lVert T x \rVert \le \sum_n |c_n| \lVert T u_n \rVert \le \lVert x \rVert \, \lVert T \rVert_{\mathrm{HS}}$.

Với phần 2, cho $P_N$ là phép chiếu trực giao lên bao tuyến tính của $u_1, \dots, u_N$. Khi đó $T P_N$ có hạng hữu hạn. Toán tử $T - T P_N$ biến $u_n$ thành $0$ khi $n \le N$ và thành $T u_n$ khi $n > N$. Theo phần 1, $\lVert T - T P_N \rVert^2 \le \sum_{n > N} \lVert T u_n \rVert^2 \to 0$. Vậy $T$ compact theo @prop:fred-ideal.

Với phần 3, $T$ compact, nên ta lấy các vectơ riêng $e_n$ của $T^* T$ từ @thm:cst-schmidt, cùng với một hệ trực chuẩn đầy đủ đếm được của $\ker T$. Đây là một hệ trực chuẩn đầy đủ của $H_1$. Khi đó $\lVert T e_n \rVert^2 = s_n^2$, và $T$ bằng $0$ trên $\ker T$. Nếu $T$ tự liên hợp thì $s_n(T) = |\mu_n|$.
:::

::: lean prop:cst-hs-compact
:::

Ngược lại, một toán tử compact $T$ với $\sum_n s_n^2 < \infty$ là một toán tử Hilbert-Schmidt, nhờ cùng cơ sở đó.

## Toán tử tích phân với nhân bình phương khả tích

::: theorem thm:cst-hilbert-schmidt-kernel (Toán tử Hilbert-Schmidt và nhân) {lean="none: Mathlib has no integral operators with a kernel in L2 and no complete system of products in L2 of the square"}
1. Cho $k \in L^2([0, 1]^2)$. Khi đó toán tử tích phân $T_k$ trên $L^2[0, 1]$ là một toán tử Hilbert-Schmidt, và $\lVert T_k \rVert_{\mathrm{HS}} = \lVert k \rVert_{L^2}$.
2. Mỗi toán tử Hilbert-Schmidt $T$ trên $L^2[0, 1]$ là $T_k$ với đúng một $k \in L^2([0, 1]^2)$.
:::

::: proof
Cho $(u_n)$ là một dãy trực chuẩn đầy đủ của $L^2[0, 1]$, chẳng hạn $\sqrt2 \sin(n \pi x)$. Đặt $w_{mn}(x, y) = u_m(x) \overline{u_n(y)}$. Theo định lý Fubini (@thm:fub-fubini), $\langle w_{mn}, w_{m'n'} \rangle = \langle u_m, u_{m'} \rangle \overline{\langle u_n, u_{n'} \rangle}$, nên các $w_{mn}$ trực chuẩn trong $L^2([0, 1]^2)$.

Chúng đầy đủ. Với $f, g \in L^2[0, 1]$, tích $f(x) \overline{g(y)}$ có chuẩn $\lVert f \rVert \lVert g \rVert$, nên khai triển $f$ và $g$ theo các $u_n$ cho thấy tích đó nằm trong bao tuyến tính đóng của các $w_{mn}$. Vậy bao tuyến tính đóng chứa các hàm chỉ thị của hình chữ nhật, do đó chứa các hàm bậc thang, là các hàm trù mật trong $L^2([0, 1]^2)$, như trong @ex:fred-l2-kernels.

Với phần 1, định lý Fubini cho
$$ \langle u_m, T_k u_n \rangle = \int_0^1 \!\! \int_0^1 \overline{u_m(x)} \, k(x, y) \, u_n(y) \, dy \, dx = \langle w_{mn}, k \rangle . $$
Vậy theo @thm:hilb-parseval trong $L^2[0, 1]$ rồi trong $L^2([0, 1]^2)$,
$$ \sum_n \lVert T_k u_n \rVert^2 = \sum_n \sum_m |\langle u_m, T_k u_n \rangle|^2 = \sum_{m, n} |\langle w_{mn}, k \rangle|^2 = \lVert k \rVert_{L^2}^2 . $$

Với phần 2, đặt $c_{mn} = \langle u_m, T u_n \rangle$. Khi đó $\sum_{m, n} |c_{mn}|^2 = \lVert T \rVert_{\mathrm{HS}}^2 < \infty$, nên $k = \sum_{m, n} c_{mn} w_{mn}$ hội tụ trong $L^2([0, 1]^2)$ (@lem:hilb-series). Theo đẳng thức ở trên, $\langle u_m, T_k u_n \rangle = c_{mn} = \langle u_m, T u_n \rangle$ với mọi $m$ và $n$. Vậy $T_k u_n = T u_n$ với mỗi $n$, và $T_k = T$ do tính liên tục. Nếu ngoài ra $T = T_{k'}$ thì $\lVert k - k' \rVert_{L^2} = \lVert T_{k - k'} \rVert_{\mathrm{HS}} = 0$.
:::

Vậy các hệ số của $k$ trong cơ sở $w_{mn}$ là các phần tử ma trận của $T_k$ trong cơ sở $u_n$. Nếu $T_k$ tự liên hợp thì trong cơ sở $e_n$ gồm các vectơ riêng của nó, bổ sung thêm trong $\ker T_k$, ma trận là ma trận chéo, và
$$ k(x, y) = \sum_n \mu_n \, e_n(x) \, \overline{e_n(y)} \quad \text{trong } L^2([0, 1]^2) . $$ {#eq:cst-kernel-expansion}
Mục 10.6 chỉ ra khi nào chuỗi này hội tụ đều.

## Tổng của $1/n^4$

Với $K$, @prop:cst-hs-compact và @thm:cst-hilbert-schmidt-kernel cho
$$ \sum_{n=1}^{\infty} \frac{1}{n^4 \pi^4} = \lVert K \rVert_{\mathrm{HS}}^2 = \frac{1}{90} , \qquad \text{nên} \qquad \sum_{n=1}^{\infty} \frac{1}{n^4} = \frac{\pi^4}{90} . $$

::: check chk:cst-hilbert-schmidt
1. Toán tử đồng nhất trên $\ell^2$ có phải là một toán tử Hilbert-Schmidt không? Nó có compact không?
2. Tìm $\lVert T \rVert_{\mathrm{HS}}$ của toán tử tích phân trên $L^2[0, 1]$ với nhân $x y$, và so sánh nó với $\lVert T \rVert$.
3. Cho $T$ là một toán tử Hilbert-Schmidt trên $H_1$, và cho $S \in B(H_1)$. Chứng minh rằng $S T$ là một toán tử Hilbert-Schmidt với $\lVert S T \rVert_{\mathrm{HS}} \le \lVert S \rVert \, \lVert T \rVert_{\mathrm{HS}}$.
:::
