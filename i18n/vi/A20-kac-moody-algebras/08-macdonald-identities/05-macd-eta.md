---
title: "Các lũy thừa của tích Euler"
source: content/A20-kac-moody-algebras/08-macdonald-identities/05-macd-eta.md
source_hash: "01f1bccb"
translator: agent
reviewed_by: ""
---

Đặt $e^\alpha = 1$ trong đồng nhất thức Macdonald. Vế trái trở thành một lũy thừa của $\varphi(q)$, và mỗi đặc trưng ở vế phải trở thành một số chiều có dấu, cho bởi công thức số chiều Weyl với mọi trọng.

## Phép chuyên biệt hóa

Giữ ký hiệu của @sec:macd-affine. Cho $\operatorname{ev} : \mathbb{Z}[\dot\Lambda] \to \mathbb{Z}$ là đồng cấu vành sao cho $\operatorname{ev}(e^\mu) = 1$ với mọi $\mu$. Áp dụng cho từng hệ số, nó cho một đồng cấu vành $\mathbb{Z}[\dot Q][\![q]\!] \to \mathbb{Z}[\![q]\!]$. Đồng cấu này gửi một tích vô hạn các nhân tử $1 + O(q^n)$ đến tích của các ảnh, vì modulo $q^{N+1}$ chỉ có hữu hạn nhân tử là đáng kể. Với $\lambda \in \dot\Lambda$, đặt
$$ d(\lambda) = \prod_{\alpha \in \dot\Delta_+} \frac{(\lambda + \dot\rho \mid \alpha)}{(\dot\rho \mid \alpha)} . $$ {#eq:macd-d}
Với $\lambda$ trội, số này là $\dim L(\lambda)$, theo @thm:wchf-dimension. Với các $\lambda$ khác, nó có thể bằng $0$ hoặc âm.

::: theorem thm:macd-eta (Các lũy thừa của $\varphi$) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}

1. Với mọi $\lambda \in \dot\Lambda$, $\operatorname{ev}(\dot\chi(\lambda)) = d(\lambda)$.
2. Cho $\dot{\mathfrak{g}}$ đơn, với dạng chuẩn hóa. Khi đó
$$ \varphi(q)^{\dim \dot{\mathfrak{g}}} = \sum_{\beta \in M} d(h^\vee\beta)\, q^{n(\beta)} . $$ {#eq:macd-eta}
:::

::: proof
*Phần 1.* Với $\nu \in \dot\Lambda$ và $t$ thực, cho $\psi_{\nu, t}$ là đồng cấu vành trong chứng minh của @thm:wchf-dimension, với $\psi_{\nu, t}(e^\mu) = e^{t(\mu \mid \nu)}$. Chứng minh đó chỉ dùng đồng nhất thức mẫu thức và tính bất biến của dạng, nên nó cũng dùng được cho dạng chuẩn hóa, và @eq:wchf-specialized cho
$$ \psi_{\dot\rho, t}(J(\nu)) = \prod_{\alpha \in \dot\Delta_+} 2\sinh\frac{t(\nu \mid \alpha)}{2} . $$
Áp dụng $\psi_{\dot\rho, t}$ cho $J(\dot\rho)\,\dot\chi(\lambda) = J(\lambda + \dot\rho)$. Với $t \ne 0$, các nhân tử của $\psi_{\dot\rho, t}(J(\dot\rho))$ khác $0$, vì $(\dot\rho \mid \alpha) > 0$. Vậy
$$ \psi_{\dot\rho, t}(\dot\chi(\lambda)) = \prod_{\alpha \in \dot\Delta_+} \frac{\sinh\big(t(\lambda + \dot\rho \mid \alpha)/2\big)}{\sinh\big(t(\dot\rho \mid \alpha)/2\big)} . $$
Vế trái là một tổng hữu hạn các số hạng $c_\mu e^{t(\mu \mid \dot\rho)}$. Khi $t \to 0$, nó dần tới $\sum_\mu c_\mu = \operatorname{ev}(\dot\chi(\lambda))$. Mỗi nhân tử ở vế phải dần tới $(\lambda + \dot\rho \mid \alpha)/(\dot\rho \mid \alpha)$. Lập luận không dùng dấu của $\lambda + \dot\rho$, nên nó đúng với mọi $\lambda$, kể cả trong trường hợp 1 của @lem:macd-chi, khi cả hai vế bằng $0$.

*Phần 2.* Áp dụng $\operatorname{ev}$ cho @eq:macd-identity. Ở vế trái, mỗi nhân tử $1 - q^ne^\alpha$ trở thành $1 - q^n$, nên vế trái trở thành $\varphi(q)^{\ell + |\dot\Delta|}$, và $\ell + |\dot\Delta| = \dim \dot{\mathfrak{g}}$. Ở vế phải, phần 1 cho $\operatorname{ev}(\dot\chi(h^\vee\beta)) = d(h^\vee\beta)$.
:::

Chứng minh không dùng chính @thm:wchf-dimension, mà chỉ dùng một đồng cấu từ chứng minh của định lý đó, $\psi_{\nu, t}$ với $\nu = \dot\rho$, và công thức cho $\psi(J(\nu))$. Trong trường hợp 2 của @lem:macd-chi, phần 1 trở thành $d(\lambda) = \varepsilon(\dot w) \dim L(\mu)$. Vậy các số hạng của @eq:macd-eta là các số chiều có dấu của các môđun bất khả quy. Với $\mathfrak{sl}_2$, ta được $d(2k\alpha) = 4k + 1$ và $n(k\alpha) = 2k^2 + k$. Điều này cho $\varphi^3 = \sum_k (4k + 1) q^{2k^2 + k}$, tức là @eq:macd-cube với $j = 2k$ khi $k \ge 0$ và $j = -2k - 1$ khi $k < 0$.

## Lũy thừa bậc tám

Lấy $\dot{\mathfrak{g}} = \mathfrak{sl}_3$, nên $\ell = 2$, $h^\vee = 3$, $\dim \dot{\mathfrak{g}} = 8$ và $M = \dot Q$ (@lem:macd-lattice). Mọi nghiệm có $|\alpha|^2 = 2$, nên $(\dot\rho \mid \alpha_i) = 1$. Với $\beta = a\alpha_1 + b\alpha_2$, đặt
$$ x = (\dot\rho + 3\beta \mid \alpha_1) = 1 + 3(2a - b), \qquad y = (\dot\rho + 3\beta \mid \alpha_2) = 1 + 3(2b - a) . $$
Các nghiệm dương là $\alpha_1$, $\alpha_2$ và $\alpha_1 + \alpha_2$, và $(\dot\rho \mid \alpha_1 + \alpha_2) = 2$. Vậy
$$ d(3\beta) = \frac{xy(x + y)}{2}, \qquad n(\beta) = \frac{x^2 + xy + y^2 - 3}{9} , $$
trong đó $n(\beta)$ đến từ @eq:macd-exponent và $|\mu|^2 = \frac23(x^2 + xy + y^2)$ với $(\mu \mid \alpha_1) = x$, $(\mu \mid \alpha_2) = y$. Các cặp xuất hiện là các cặp số nguyên với $x \equiv y \equiv 1 \pmod 3$ và $x \equiv y \pmod 9$, vì $a = (2s + t)/3$ và $b = (s + 2t)/3$ với $x = 1 + 3s$, $y = 1 + 3t$. Bảng liệt kê mọi $\beta$ có $n(\beta) \le 9$.

| $n(\beta)$ | $(a, b)$ | $(x, y)$ | $d(3\beta)$ |
| --- | --- | --- | --- |
| $0$ | $(0, 0)$ | $(1, 1)$ | $1$ |
| $1$ | $(-1, -1)$ | $(-2, -2)$ | $-8$ |
| $2$ | $(-1, 0)$, $(0, -1)$ | $(-5, 4)$, $(4, -5)$ | đều là $10$ |
| $4$ | $(0, 1)$, $(1, 0)$ | $(-2, 7)$, $(7, -2)$ | đều là $-35$ |
| $5$ | $(1, 1)$ | $(4, 4)$ | $64$ |
| $6$ | $(-2, -1)$, $(-1, -2)$ | $(-8, 1)$, $(1, -8)$ | đều là $28$ |
| $8$ | $(-2, -2)$ | $(-5, -5)$ | $-125$ |
| $9$ | $(-1, 1)$, $(1, -1)$ | $(-8, 10)$, $(10, -8)$ | đều là $-80$ |

Cộng các số hạng, ta được
$$ \varphi(q)^8 = 1 - 8q + 20q^2 - 70q^4 + 64q^5 + 56q^6 - 125q^8 - 160q^9 + \cdots . $$ {#eq:macd-phi8}
Không có $\beta$ nào có $n(\beta) \equiv 3 \pmod 4$. Thật vậy, $x^2 + xy + y^2 = 9n(\beta) + 3$. Nếu một trong hai số $x, y$ lẻ thì $x^2 + xy + y^2$ lẻ. Vậy nếu số này chẵn thì $x$ và $y$ đều chẵn, và số này chia hết cho $4$. Với $n \equiv 3 \pmod 4$, số $9n + 3$ là một số $\equiv 2 \pmod 4$, nên nó không có dạng này. Vậy hệ số của $q^{4k+3}$ trong $\varphi^8$ bằng $0$ với mọi $k \ge 0$, mà không cần một sự triệt tiêu nào. @fig:macd-a2 vẽ các điểm $\dot\rho + 3\beta$.

::: figure fig:macd-a2 {fig=a20-macd-a2 width=0.75}
Các điểm $\dot\rho + 3\beta$ ứng với mười hai $\beta$ có $n(\beta) \le 9$ trong mặt phẳng của $\mathfrak{sl}_3$, mỗi điểm được ghi số $d(3\beta)$. Ba đường thẳng là các tường của $\dot W$. Các điểm tô đặc có $d > 0$ và nằm trong các buồng của các phép quay; các điểm rỗng có $d < 0$ và nằm trong các buồng của các phép phản xạ. Không có điểm nào nằm trên một tường.
:::

Số hạng ứng với $n(\beta) = 1$ là $\beta = -\theta$. Ở đây $\lambda + \dot\rho$ có $(x, y) = (-2, -2)$, phần tử dài nhất $\dot w_0$, có dấu $-1$, gửi nó đến $(2, 2)$, và $\mu = \theta$. Vậy $\dot\chi(-3\theta) = -\operatorname{ch} L(\theta)$, tức là số đối của đặc trưng của môđun phụ hợp. Ở vế trái của @eq:macd-identity, hệ số của $q$ là $-\ell - \sum_{\alpha \in \dot\Delta} e^\alpha$, và đây là cùng một biểu thức. Phép kiểm thử `TestMacdonald` kiểm tra điều này với $\mathfrak{sl}_3$. Nó cũng kiểm tra rằng hệ số của $q^3$ bằng $0$ như một đa thức Laurent, và rằng hệ số của $q^2$ có $\operatorname{ev} = 20$. Hàm `Terms` liệt kê các $\beta$ có $n(\beta) \le N$ cùng với các $d(h^\vee\beta)$ của chúng, và hàm `EtaSum` cộng chúng lại. Phép kiểm thử `TestSL3Terms` đối chiếu bảng với các số hạng có $n(\beta) \le 9$. Phép kiểm thử `TestEta` kiểm tra @eq:macd-eta đến $q^{20}$ với mọi kiểu đơn có hạng không quá $4$.

::: check chk:macd-eta

1. Tìm hai $\beta$ có $n(\beta) = 10$, và kiểm tra rằng hệ số của $q^{10}$ trong $\varphi^8$ là $308$.
2. $\dot w$ nào và $\mu$ nào ứng với $\beta = (-1, 0)$?
:::
