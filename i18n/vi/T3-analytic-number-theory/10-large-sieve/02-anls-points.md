---
title: "Các điểm tách nhau"
source: content/T3-analytic-number-theory/10-large-sieve/02-anls-points.md
source_hash: "a1b842bd"
translator: agent
reviewed_by: ""
---

Cho $\delta > 0$. Các số thực $\alpha_1, \dots, \alpha_R$ là **các điểm tách nhau** với khoảng cách $\delta$ nếu
$$ \lVert \alpha_r - \alpha_s \rVert \ge \delta \quad\text{với } r \ne s . $$ {#eq:anls-spaced}
Đây là một khoảng cách trên đường tròn. Các điểm $0.05$ và $0.95$ có khoảng cách $0.1$ chứ không phải $0.9$. Nếu $R \ge 2$, thì $R$ cung giữa các điểm kề nhau có tổng độ dài bằng 1, nên $R\delta \le 1$ và $\delta \le \frac12$. Với $R = 1$ thì không có điều kiện nào, và khi đó ta cho phép mọi $\delta$ với $0 < \delta \le 1$.

Ví dụ chính là tập tất cả các phân số $\frac aq$ với $1 \le a \le q \le Q$ và $\gcd(a, q) = 1$ (@fig:anls-farey). Có những khe rộng ở gần 0 và $\frac12$, vì một phân số có mẫu số nhỏ giữ các phân số khác ở xa.

::: figure fig:anls-farey {fig=t3-anls-farey width=0.62}
Đây là 32 phân số có mẫu số không vượt quá 10 trên một đường tròn có độ dài 1. Chấm lớn hơn ứng với mẫu số nhỏ hơn. Khoảng cách nhỏ nhất là $\frac19 - \frac1{10} = \frac1{90}$.
:::

## Một giá trị và một trung bình

Làm sao có thể chặn một giá trị tại một điểm bằng một trung bình trên một khoảng? Cái giá phải trả là một trung bình của đạo hàm, như @fig:anls-gallagher cho thấy.

::: lemma lem:anls-gallagher (Bất đẳng thức Gallagher)
Cho $\delta > 0$ và cho $I = [u - \frac\delta2, u + \frac\delta2]$. Nếu $f \colon I \to \mathbb C$ có đạo hàm liên tục, thì
$$ |f(u)| \le \frac1\delta \int_I |f(x)| \, dx + \frac12 \int_I |f'(x)| \, dx . $$ {#eq:anls-gallagher}
:::

::: proof
Với $x \in I$ ta có $f(u) = f(x) + \int_x^u f'(t) \, dt$. Lấy trung bình trên $x \in I$. Số hạng thứ nhất cho nhiều nhất $\frac1\delta \int_I |f|$. Trong số hạng thứ hai, một điểm $t < u$ chỉ được tính với $x \in [u - \frac\delta2, t]$, và một điểm $t > u$ chỉ được tính với $x \in [t, u + \frac\delta2]$. Các $x$ này có tổng độ dài không vượt quá $\frac\delta2$. Sau khi chia cho $\delta$, trọng số của $|f'(t)|$ không vượt quá $\frac12$.
:::

::: figure fig:anls-gallagher {fig=t3-anls-gallagher width=0.9}
Bất đẳng thức Gallagher cho $f(x) = |S(x)|^2$ ở gần một đỉnh. Chấm là giá trị $f(u)$. Đường nét đứt là trung bình của $f$ trên khoảng $I$ có độ dài $\delta$, và mũi tên là phần mà đạo hàm phải trả.
:::

Một khoảng dài làm cho số hạng thứ nhất nhỏ và số hạng thứ hai lớn. Với bổ đề này, bất đẳng thức sàng lớn chỉ cần vài dòng [@gallagher1967].

::: proposition prop:anls-weak (Một bất đẳng thức sàng lớn đầu tiên)
Cho $\alpha_1, \dots, \alpha_R$ là các điểm tách nhau với khoảng cách $\delta$. Khi đó
$$ \sum_{r = 1}^R |S(\alpha_r)|^2 \le \Big(\pi N + \frac1\delta\Big) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$
:::

::: proof
Trước hết ta dời các tần số về quanh gốc. Đặt $k = M + \lceil \frac N2 \rceil$ và $T(\alpha) = e(-k\alpha) S(\alpha)$. Khi đó $|T(\alpha)| = |S(\alpha)|$, và $T$ là một tổng các số hạng $a_n e((n - k)\alpha)$ với $|n - k| \le \frac N2$.

Áp dụng @lem:anls-gallagher cho $f = T^2$ tại mỗi điểm $\alpha_r$, với khoảng $I_r$ có độ dài $\delta$ quanh $\alpha_r$:
$$ |S(\alpha_r)|^2 \le \frac1\delta \int_{I_r} |T|^2 \, d\alpha + \int_{I_r} |T \, T'| \, d\alpha . $$
Theo @eq:anls-spaced, hai khoảng bất kỳ trong số này, xét modulo 1, chỉ có thể chung nhau ở các đầu mút. Với $R = 1$, khoảng duy nhất có độ dài không vượt quá 1. Vì $T$ có chu kỳ 1, tổng theo $r$ không vượt quá
$$ \frac1\delta \int_0^1 |T|^2 \, d\alpha + \int_0^1 |T \, T'| \, d\alpha . $$
Theo @eq:anls-parseval, tích phân thứ nhất là $\sum |a_n|^2$. Đạo hàm $T'$ có các hệ số $2\pi i (n - k) a_n$, nên $\int_0^1 |T'|^2 \, d\alpha \le (\pi N)^2 \sum |a_n|^2$. Bất đẳng thức Cauchy-Schwarz đúng cho tích phân của các hàm liên tục, vì tích phân là giới hạn của các tổng. Nó cho cận $\pi N \sum |a_n|^2$ của tích phân thứ hai.
:::

Nếu không dời đi $k$ thì cận sẽ phụ thuộc vào $M$. Với 32 phân số và $N = 100$, ta được $100\pi + 90 = 404.2$ thay cho 3200. Mục tiếp theo bỏ được thừa số $\pi$.

## Một ma trận và ma trận chuyển vị của nó

Ta viết $c_{rn} = e(n\alpha_r)$. Vế trái của @eq:anls-ls là một tổng trên các hàng của ma trận $(c_{rn})$. Ta có thể đổi vai trò của hàng và cột.

::: lemma lem:anls-duality (Đối ngẫu)
Cho $(c_{rn})$ là một ma trận phức với $R$ hàng và $N$ cột, và cho $\Delta \ge 0$. Hai khẳng định sau đây tương đương.

1. Với mọi số phức $a_1, \dots, a_N$ ta có $\sum_r \big| \sum_n c_{rn} a_n \big|^2 \le \Delta \sum_n |a_n|^2$.
2. Với mọi số phức $b_1, \dots, b_R$ ta có $\sum_n \big| \sum_r c_{rn} b_r \big|^2 \le \Delta \sum_r |b_r|^2$.
:::

::: proof
Giả sử có 1, và cho trước $b_1, \dots, b_R$. Đặt $a_n = \overline{\sum_r c_{rn} b_r}$, và gọi $E = \sum_n |a_n|^2$ là vế trái của 2. Khi đó
$$ E = \sum_n a_n \sum_r c_{rn} b_r = \sum_r b_r \sum_n c_{rn} a_n \le \Big(\sum_r |b_r|^2\Big)^{1/2} \Big(\sum_r \Big|\sum_n c_{rn} a_n\Big|^2\Big)^{1/2} $$
theo bất đẳng thức Cauchy-Schwarz. Theo 1, thừa số cuối không vượt quá $(\Delta E)^{1/2}$. Vậy $E^2 \le \Delta E \sum_r |b_r|^2$, và 2 suy ra sau khi chia cho $E$ nếu $E > 0$. Với $E = 0$ thì khẳng định 2 đúng. Chiều kia là cùng một khẳng định cho ma trận chuyển vị.
:::

Trong dạng đối ngẫu, các số tùy ý thuộc về các điểm $\alpha_r$, và tổng theo $n$ không có hệ số. Đó là tổng của một cấp số nhân, và ta tính được nó.

::: check chk:anls-points
1. Với các điểm $0.1, 0.35, 0.9$ thì $\delta$ nào là tốt nhất?
2. Trong chứng minh của @prop:anls-weak, ta dùng việc $T$ có chu kỳ 1 ở đâu?
:::
