---
title: "Không gian các quỹ đạo liên tục"
source: content/P4-stochastic-processes/13-donsker/02-dnsk-space.md
source_hash: "0b630f6b"
translator: agent
reviewed_by: ""
---

Một quỹ đạo ngẫu nhiên là một điểm ngẫu nhiên của một không gian hàm. Ta dùng không gian $C[0, 1]$ gồm các hàm liên tục $x : [0, 1] \to \mathbb{R}$ với chuẩn $\lVert x \rVert_\infty = \max_{t \le 1} \lvert x(t) \rvert$. Hai quỹ đạo gần nhau nếu chúng gần nhau tại mọi thời điểm cùng một lúc.

## Phân phối trên không gian này

Không gian $C[0, 1]$ đầy đủ (@cor:cmpl-continuous-functions) và khả li (@cor:sw-separable). Vậy nó là một không gian Ba Lan, và lý thuyết hội tụ yếu trong P3 áp dụng được cho nó.

σ-đại số Borel của nó được sinh bởi các tọa độ $x \mapsto x(t)$. Chứng minh giống như chứng minh của @prop:bmc-borel-cylinder. Do tính liên tục, $\lVert x - y \rVert_\infty = \sup_{t \in \mathbb{Q} \cap [0, 1]} \lvert x(t) - y(t) \rvert$, nên mỗi hình cầu đóng là một biến cố đối với các tọa độ. Do tính khả li, mỗi tập mở là hợp đếm được của các hình cầu đóng. Điều này có hai hệ quả.

- Một quá trình $(X_t)_{0 \le t \le 1}$ có mọi quỹ đạo liên tục là một phần tử ngẫu nhiên của $C[0, 1]$. Nếu chỉ hầu hết các quỹ đạo liên tục, ta đặt $X = 0$ trên biến cố không đáng kể còn lại. Nói riêng, $\widetilde{W}_n$ và $B$ là các phần tử ngẫu nhiên của $C[0, 1]$. Phân phối của $B$ là [[wiener-measure|độ đo Wiener]] trên $C[0, 1]$.
- Hai phân phối trên $C[0, 1]$ có cùng các phân phối hữu hạn chiều thì bằng nhau, vì các biến cố $\{x(t_1) \in A_1, \ldots, x(t_m) \in A_m\}$ tạo thành một π-hệ sinh ra σ-đại số (@thm:pspace-law-unique).

Vậy các phân phối hữu hạn chiều xác định phân phối của một quỹ đạo. Chúng không kiểm soát được các giới hạn của nó.

::: example ex:dnsk-tent (Một cái lều chạy trốn)
Với $n \ge 2$, cho $x_n$ bằng $0$ ở ngoài $[0, \frac2n]$, và trên khoảng này cho đồ thị của nó là một cái lều có độ cao $1$ tại $\frac1n$. Khi đó $x_n(t) \to 0$ với mọi $t$. Vậy mọi phân phối hữu hạn chiều của quỹ đạo ngẫu nhiên hằng $X_n = x_n$ hội tụ tới các phân phối tương ứng của quỹ đạo $0$. Nhưng $\max_t x_n(t) = 1$ với mọi $n$, còn cực đại của quỹ đạo $0$ là $0$. Vậy các phân phối của $X_n$ không hội tụ yếu tới phân phối của quỹ đạo $0$ trên $C[0, 1]$, theo định lý ánh xạ liên tục ở dưới.
:::

## Phiếm hàm

Ta muốn biết phân phối của những con số như $\max_t \widetilde{W}_n(t)$. Cho $h : C[0, 1] \to \mathbb{R}$ là một hàm Borel, và gọi $D_h$ là tập các quỹ đạo mà tại đó $h$ không liên tục. Theo [[continuous-mapping-theorem|định lý ánh xạ liên tục]] (@thm:wconv-mapping), $X_n \Rightarrow X$ trên $C[0, 1]$ và $\mathbb{P}(X \in D_h) = 0$ cho $h(X_n) \Rightarrow h(X)$.

::: example ex:dnsk-functionals (Liên tục và không liên tục)
1. Cực đại là liên tục: $\lvert \max x - \max y \rvert \le \lVert x - y \rVert_\infty$. Điều tương tự đúng với $\min x$, với $\max \lvert x \rvert$ và với $x(1)$. Tích phân $\int_0^1 f(x(t)) \, dt$ liên tục với mỗi hàm liên tục $f$, vì $f$ liên tục đều trên các khoảng bị chặn.
2. Thời gian ở trên số không $A(x) = \lambda\{t \in [0, 1] : x(t) > 0\}$, với độ đo Lebesgue $\lambda$, không liên tục. Các quỹ đạo hằng $\frac1n$ hội tụ tới quỹ đạo $0$, nhưng $A(\frac1n) = 1$ và $A(0) = 0$.
3. Không điểm cuối cùng $g(x) = \sup\{t \in [0, 1] : x(t) = 0\}$, với $\sup \emptyset = 0$, không liên tục. Cho $x(t) = \lvert t - \frac12 \rvert$. Các quỹ đạo $x + \frac1n$ không triệt tiêu tại điểm nào, còn $g(x) = \frac12$.
:::

Với hai phiếm hàm cuối, ta phải chỉ ra rằng $B$ hầu chắc chắn tránh được các quỹ đạo xấu. Việc này được làm trong @sec:dnsk-uses.

Ta còn cần một quy tắc cho hai quỹ đạo ngẫu nhiên gần nhau. P3 có quy tắc này cho các biến thực và một giới hạn hằng (@thm:wconv-slutsky).

::: lemma lem:dnsk-close (Các phần tử ngẫu nhiên gần nhau có cùng giới hạn)
Với mỗi $n$, cho $X_n$ và $Y_n$ là các phần tử ngẫu nhiên của một không gian mêtric khả li $(M, d)$ trên cùng một không gian xác suất. Nếu $X_n \Rightarrow X$ và $d(X_n, Y_n) \to 0$ theo xác suất, thì $Y_n \Rightarrow X$.
:::

::: proof
Không gian này khả li, nên $d(X_n, Y_n)$ là một biến ngẫu nhiên. Cho $f$ bị chặn bởi $c$ và Lipschitz với hằng số $L$. Với mỗi $\varepsilon > 0$,
$$ \lvert \mathbb{E} f(X_n) - \mathbb{E} f(Y_n) \rvert \le L \varepsilon + 2c \, \mathbb{P}\big(d(X_n, Y_n) > \varepsilon\big) . $$
Vậy giới hạn trên của vế trái nhiều nhất là $L \varepsilon$ với mỗi $\varepsilon$, nên nó bằng $0$. Do đó $\mathbb{E} f(Y_n) \to \mathbb{E} f(X)$ với mỗi hàm Lipschitz bị chặn $f$. Đây là phần 2 của @thm:wconv-portmanteau.
:::

::: lean lem:dnsk-close
:::

::: check chk:dnsk-space
1. Tập $\{x \in C[0, 1] : x(t) \le 1 \text{ với mọi } t\}$ có đóng không? Sự hội tụ yếu cho bất đẳng thức nào đối với các xác suất của nó?
2. Phiếm hàm $x \mapsto \int_0^1 x(t)^2 \, dt$ có liên tục trên $C[0, 1]$ không?
3. Hãy tìm một quỹ đạo $x$ với $x(0) = 0$ và $A(x) = \frac12$ mà tại đó $A$ liên tục.
:::
