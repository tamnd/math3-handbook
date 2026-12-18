---
title: Bổ đề Fatou
source: content/N6-measure/06-convergence-theorems/03-mct-fatou.md
source_hash: "d8abd9f4"
translator: agent
reviewed_by: ""
---

Khi một dãy không hội tụ, ta vẫn có thể hỏi tích phân của giới hạn dưới của nó so sánh thế nào với các tích phân của nó. @fig:mct-fatou cho thấy một dãy nhảy qua lại giữa hai hình vuông: $f_n = \mathbf{1}_{[0, 1]}$ khi $n$ lẻ và $f_n = \mathbf{1}_{[1, 2]}$ khi $n$ chẵn.

::: figure fig:mct-fatou {fig=n6-mct-fatou width=0.85}
Các hàm $f_n$ lần lượt là $\mathbf{1}_{[0, 1]}$ (hình vuông trái) và $\mathbf{1}_{[1, 2]}$ (hình vuông phải). Mỗi hàm có tích phân $1$. Giới hạn dưới $\liminf_n f_n$ của chúng bằng $1$ chỉ tại điểm $1$ (dấu chấm), nơi hai hình vuông gặp nhau, và bằng $0$ ở mọi chỗ khác, nên tích phân của nó bằng $0$.
:::

Mỗi $\int f_n = 1$. Tại một điểm $x \ne 1$ dãy $f_n(x)$ nhận giá trị $0$ vô hạn lần, nên $\liminf_n f_n(x) = 0$, và $\int \liminf_n f_n = 0 < 1 = \liminf_n \int f_n$.

## Bổ đề

::: theorem thm:mct-fatou (Bổ đề Fatou)
Cho $f_1, f_2, \dots$ là các hàm đo được $X \to [0, \infty]$. Khi đó
$$ \int \liminf_{n \to \infty} f_n \, d\mu \le \liminf_{n \to \infty} \int f_n \, d\mu . $$ {#eq:mct-fatou}
:::

Bất đẳng thức này là **bổ đề Fatou**. Nó không cần hội tụ: lim inf tồn tại với mọi dãy.

::: proof
Đặt $g_k = \inf_{n \ge k} f_n$. Các hàm này đo được theo @thm:mfn-limits, và chúng tăng tới $\liminf_n f_n$. Với mọi $n \ge k$ ta có $g_k \le f_n$, nên $\int g_k \le \int f_n$, và do đó $\int g_k \le \inf_{n \ge k} \int f_n$. Theo @thm:mct-monotone,
$$ \int \liminf_n f_n = \lim_k \int g_k \le \lim_k \inf_{n \ge k} \int f_n = \liminf_n \int f_n . $$
:::

Nói bằng lời: trong giới hạn, khối lượng có thể bị mất nhưng không được thêm. Ba dãy của @sec:mct-escape cho bất đẳng thức chặt, $0 < 1$, và dãy của @fig:mct-fatou cũng vậy, dù nó thậm chí không hội tụ.

## Hai cách dùng

Bổ đề thường được dùng ở dạng sau.

::: corollary cor:mct-fatou-bound
Cho $f_n \ge 0$ và $f$ đo được, với $f_n \to f$ hầu khắp nơi và $\int f_n \le C$ với mọi $n$. Khi đó $\int f \le C$.
:::

::: proof
Hầu khắp nơi $f = \liminf_n f_n$, nên $\int f = \int \liminf_n f_n \le \liminf_n \int f_n \le C$ theo @prop:lint-zero-ae và @thm:mct-fatou.
:::

Chẳng hạn, một giới hạn hầu khắp nơi của các mật độ xác suất $f_n$ trên $\mathbb{R}$ có $\int f \le 1$. Nó có thể nhỏ hơn: các mật độ $\frac1n \mathbf{1}_{[0, n]}$ dần tới $0$.

Không thể đảo chiều bất đẳng thức, và không thể bỏ điều kiện $f_n \ge 0$. Với $f_n = -t_n = -n \mathbf{1}_{(0, 1/n)}$ ta có $\liminf_n f_n = 0$ nhưng $\int f_n = -1$, nên $\int \liminf_n f_n = 0 > -1$. Và với chính các gai $t_n$, $\int \limsup_n t_n = 0 < 1 = \limsup_n \int t_n$. Khối lượng đã mất không thể lấy lại bằng $\limsup$.

::: check chk:mct-fatou
1. Cho $f_n = \mathbf{1}_{[0, 1]}$ khi $n$ chẵn và $f_n = 2 \cdot \mathbf{1}_{[0, 1/2]}$ khi $n$ lẻ. Tính cả hai vế của @eq:mct-fatou.
2. Trong chứng minh, vì sao $g_k$ đo được ngay cả khi $f_n$ không hội tụ?
3. Cho một dãy $f_n \ge 0$ dần tới $0$ tại mọi điểm và có $\int f_n = n$.
:::
