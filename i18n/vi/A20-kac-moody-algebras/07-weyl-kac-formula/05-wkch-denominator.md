---
title: "Đồng nhất thức mẫu thức"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/05-wkch-denominator.md
source_hash: "54e500fb"
translator: agent
reviewed_by: ""
---

Với $\Lambda = 0$, môđun là môđun tầm thường, và công thức trở thành một đồng nhất thức giữa tích $R$ và một tổng trên $W$, gọi là **đồng nhất thức mẫu thức của đại số Kac-Moody**. Đồng nhất thức này xác định mọi bội của nghiệm từ nhóm Weyl và tác động của nó lên $\mathfrak{h}^*$.

## Đồng nhất thức

::: theorem thm:wkch-denominator (Đồng nhất thức mẫu thức) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ đối xứng hóa được. Khi đó
$$ \prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{\operatorname{mult}\alpha} = \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} . $$ {#eq:wkch-denominator}
:::

::: proof
Cho $\mathfrak{g}(A)$ tác động lên $\mathbb{C}$ bằng $0$. Môđun này được sinh bởi $1$, một phần tử có trọng $0$ và bị mọi $e_i$ triệt tiêu. Vậy nó là một môđun trọng cao nhất với trọng cao nhất $0$, do đó là một thương của $M(0)$ (@prop:ihwm-verma). Nó khả tích, vì mọi $e_i$ và $f_i$ tác động bằng $0$, và $0 \in P_+$. Đặc trưng của nó là $e^0 = 1$. Vậy @thm:wkch-character-formula cho $e^\rho R = \sum_w \varepsilon(w) e^{w\rho}$. Nhân với $e^{-\rho}$.
:::

Các số mũ là $w\rho - \rho = -\sum_{\alpha \in N(w^{-1})} \alpha$, một tổng của $\ell(w)$ nghiệm dương (@exr:wkch-rho-shift). Với $\widehat{\mathfrak{sl}}_2$, đồng nhất thức này là @eq:wkch-opening, nay đã được chứng minh; Chương 8 đọc nó thành tích ba Jacobi. Trong kiểu hữu hạn, nó là @eq:wchf-identity, theo @sec:wkch-formula.

## Tính bội của nghiệm bằng công thức truy hồi

Với $\beta \in Q_+$, đặt $m(\beta) = \operatorname{mult}\beta$, với $m(\beta) = 0$ nếu $\beta$ không phải là một nghiệm dương. Khai triển tích trong @eq:wkch-denominator. Một số hạng chứa $e^{-\beta}$ hoặc dùng một nhân tử ứng với nghiệm $\beta$, hoặc chỉ dùng các nghiệm $\alpha < \beta$. Loại thứ nhất cho $-m(\beta)$. Vậy
$$ m(\beta) = \Big[ \prod_{\alpha < \beta} (1 - e^{-\alpha})^{m(\alpha)} \Big]_{-\beta} - \Big[ \sum_{w \in W} \varepsilon(w) e^{w\rho - \rho} \Big]_{-\beta} , $$ {#eq:wkch-recursion}
trong đó $[f]_{-\beta}$ là hệ số của $e^{-\beta}$. Tích này hữu hạn, nên công thức tìm ra $m(\beta)$ bằng quy nạp theo chiều cao của $\beta$.

Lấy $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$ và viết $(a, b)$ thay cho $a\alpha_1 + b\alpha_2$. Bằng các từ theo $r_1, r_2$, các số hạng của tổng đến chiều cao $14$ là
$$ 1 - e^{-(1, 0)} - e^{-(0, 1)} + e^{-(4, 1)} + e^{-(1, 4)} ; $$
các số hạng tiếp theo là $-e^{-(12, 4)}$ và $-e^{-(4, 12)}$, có chiều cao $16$. Đặt $x = e^{-\alpha_1}$ và $y = e^{-\alpha_2}$.

- $(1, 1)$: $(1 - x)(1 - y)$ có hệ số $1$ tại $xy$, nên $m(1, 1) = 1$.
- $(2, 2)$: các nghiệm bên dưới là $(1, 0)$, $(0, 1)$, $(1, 1)$, $(1, 2)$, $(2, 1)$, tất cả đều có bội $1$. Các tập gồm các nghiệm đó có tổng bằng $(2, 2)$ là $\{(1, 0), (1, 2)\}$, $\{(0, 1), (2, 1)\}$ và $\{(1, 0), (0, 1), (1, 1)\}$. Vậy hệ số là $1 + 1 - 1 = 1$, và $m(2, 2) = 1$.
- $(1, 4)$: chỉ có $\{(0, 1), (1, 3)\}$ cho $xy^4$ trong tích, với hệ số $1$. Tổng cũng có $+1$ tại đó, nên $m(1, 4) = 0$.

Chương trình `examples/A20/character` chạy công thức truy hồi, và @fig:wkch-table vẽ kết quả. Phép kiểm thử `TestAgainstKacmoody` so sánh các giá trị đến chiều cao $8$ với `examples/A20/kacmoody`, một chương trình tính chính các không gian $\mathfrak{g}_{-\beta}$; các giá trị trùng nhau.

Bảng cho $m(a, b)$ theo các hàng $a$ và các cột $b - a$, với $a + b \le 14$. Ngoài ra $m(b, a) = m(a, b)$, và một ô trống ứng với chiều cao lớn hơn $14$.

| $a$ | $b - a = 0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| $1$ | $1$ | $1$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $2$ | $1$ | $2$ | $1$ | $1$ | $0$ | $0$ | $0$ |
| $3$ | $3$ | $4$ | $4$ | $3$ | $2$ | $1$ | $0$ |
| $4$ | $6$ | $9$ | $9$ | $9$ | $6$ | $4$ | $1$ |
| $5$ | $16$ | $23$ | $27$ | $27$ | $23$ | | |
| $6$ | $39$ | $60$ | $73$ | | | | |
| $7$ | $107$ | | | | | | |

::: figure fig:wkch-table {fig=a20-wkch-table width=0.65}
Các bội $m(a, b)$ với $a_{12} = a_{21} = -3$ và $a + b \le 14$, tại các điểm $(a, b)$ của lưới. Tô màu: các nghiệm thực $(1, 0)$, $(1, 3)$, $(8, 3)$ và các ảnh đối xứng của chúng.
:::

Bình phương độ dài là $|(a, b)|^2 = 2(a^2 + b^2 - 3ab)$. Các nghiệm thực trong hình có $|\beta|^2 = 2$. Các nghiệm còn lại nằm trong hình nêm nơi $a^2 + b^2 - 3ab \le 0$, giữa các hệ số góc $(3 \mp \sqrt{5})/2$. Số $0$ tại $(1, 4)$ đến từ số hạng $e^{-(1, 4)}$ của tổng. Trong @sec:wkch-serre, bậc này mang phần tử Serre $(\operatorname{ad} f_2)^4 f_1$.

## Bội của trọng

Đồng nhất thức $e^\rho R \operatorname{ch} M(0) = e^\rho$ của @eq:wkch-verma và @eq:ihwm-verma-character nói rằng $R^{-1} = \sum_{\beta \in Q_+} K(\beta) e^{-\beta}$. Đặt $K(\gamma) = 0$ với $\gamma \notin Q_+$. Nhân @eq:wkch-character-formula, viết cho $V = L(\Lambda)$, với $e^{-\rho}R^{-1}$. Họ các tích $\varepsilon(w) e^{w(\Lambda + \rho) - \rho} R^{-1}$ là hữu hạn địa phương, vì chỉ có hữu hạn $w(\Lambda + \rho)$ nằm trên một trọng cho trước. Vậy với $A$ đối xứng hóa được và $\Lambda \in P_+$,
$$ \dim L(\Lambda)_\lambda = \sum_{w \in W} \varepsilon(w)\, K\big(w(\Lambda + \rho) - (\lambda + \rho)\big) , $$ {#eq:wkch-kostant}
một tổng hữu hạn. Trong kiểu hữu hạn, đây là @prop:wchf-kostant.

Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = \Lambda_0$, các điểm của @fig:wkch-orbit cho, với $\lambda = \Lambda_0 - (a, b)$,
$$ \dim L(\Lambda_0)_\lambda = K(a, b) - K(a - 2, b) - K(a, b - 1) + K(a - 4, b - 1) + K(a - 2, b - 5) - \cdots . $$
Các nghiệm $(n, n - 1)$, $(n - 1, n)$, $(n, n)$ có bội $1$. Trên dây $\Lambda_0 - n\delta$, $\delta = \alpha_0 + \alpha_1$:

- $n = 1$: $K(1, 1) - K(1, 0) = 2 - 1 = 1$;
- $n = 2$: $K(2, 2) - K(0, 2) - K(2, 1) = 6 - 1 - 3 = 2$;
- $n = 3$: $K(3, 3) - K(1, 3) - K(3, 2) = 14 - 3 - 8 = 3$.

Chẳng hạn $K(1, 3) = 3$ đếm $(1, 2) + (0, 1)$, $(1, 1) + 2(0, 1)$ và $(1, 0) + 3(0, 1)$. Chương trình tính tiếp dãy các số chiều $\dim L(\Lambda_0)_{\Lambda_0 - n\delta}$:

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|---|---|
| số chiều | $1$ | $1$ | $2$ | $3$ | $5$ | $7$ | $11$ | $15$ |

Đây là các số phân hoạch $p(n)$ với $n \le 7$, các số của @sec:ihwm-examples. Vậy công thức cho ra chúng, mỗi lần một $n$, bằng một phép tính hữu hạn. Để biết rằng dây cho $p(n)$ với mọi $n$ thì cần nhiều hơn: Chương 10 có được điều đó từ các hàm dây.

::: check chk:wkch-denominator

1. Từ @eq:wkch-recursion, hãy tìm $m(1, 2)$ với $a_{12} = a_{21} = -3$.
2. Vì sao tổng trong @eq:wkch-kostant chỉ có hữu hạn số hạng khác $0$?
:::
