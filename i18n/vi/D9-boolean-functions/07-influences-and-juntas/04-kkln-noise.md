---
title: "Định lý Benjamini-Kalai-Schramm"
source: content/D9-boolean-functions/07-influences-and-juntas/04-kkln-noise.md
source_hash: "a17bc234"
translator: agent
reviewed_by: ""
---

Theo @def:nstb-sensitive, một dãy $(f_m)$ các hàm Boole là nhạy với nhiễu nếu hiệp phương sai của $f_m(x)$ và $f_m(y)$ dần tới $0$ với mỗi hệ số tương quan $\rho \in (0, 1)$. Theo phần 1 của @prop:nstb-sensitive, điều này đúng khi và chỉ khi $W^{[1, k]}[f_m] \to 0$ với mỗi $k$. Trong mục này, ta liên hệ điều đó với các độ ảnh hưởng. Thoạt nhìn, kết quả có vẻ lạ: khi $\sum_i \operatorname{Inf}_i[f]^2$ nhỏ, thì ngay cả một nhiễu nhỏ cũng làm $f(y)$ gần như độc lập với $f(x)$. Mỗi độ ảnh hưởng nhỏ thì chưa đủ, như hàm đa số cho thấy.

Đại lượng quan trọng là $\sum_i \operatorname{Inf}_i[f]^2$. Với $\mathrm{Maj}_n$, $n$ lẻ, mọi độ ảnh hưởng đều bằng $\mathbf{I}[\mathrm{Maj}_n]/n$. Theo phần 3 của @thm:infl-majority, tổng các bình phương của chúng là $\mathbf{I}[\mathrm{Maj}_n]^2/n \ge \frac{1}{2}$, và tổng này dần tới $2/\pi$. Với hàm bộ lạc có $w = 10$ và $n = 7090$, tổng này là $0.00678$, và theo phần 4 của @prop:infl-tribes nó dần tới $0$ dọc theo dãy các hàm bộ lạc.

## Độ ảnh hưởng nhỏ và các trọng lượng thấp

::: proposition prop:kkln-noise (Dãy có độ ảnh hưởng nhỏ thì nhạy với nhiễu) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$, cho $0 < \rho \le 1$ và cho $k \ge 1$. Khi đó

$$ \begin{aligned} W^{[1, k]}[f] &\le \rho^{2 - 2k} \sum_{i=1}^n \operatorname{Inf}_i[f]^{2/(1 + \rho^2)} \\ &\le \rho^{2 - 2k} \, n^{\rho^2/(1 + \rho^2)} \Big( \sum_{i=1}^n \operatorname{Inf}_i[f]^2 \Big)^{1/(1 + \rho^2)} . \end{aligned} $$ {#eq:kkln-noise}

1. Cho $(f_m)$ là một dãy các hàm Boole trên $n_m$ bit với $n_m \to \infty$. Nếu có một $a > 0$ sao cho $\sum_i \operatorname{Inf}_i[f_m]^2 \le n_m^{-a}$ với mọi $m$, thì dãy này nhạy với nhiễu.
2. Nếu mỗi $f_m$ là hàm tăng và $\sum_i \operatorname{Inf}_i[f_m]^2$ không dần tới $0$, thì dãy này không nhạy với nhiễu.
:::

::: proof
Cố định $i$ và đặt $g = D_i f$. Theo @eq:infl-derivative, @eq:nstb-noise-operator và đẳng thức Parseval, $\lVert T_\rho g \rVert_2^2 = \sum_{S \ni i} \rho^{2|S| - 2} \hat{f}(S)^2$, như trong chứng minh của @lem:kkln-derivative. Một tập $S$ với $1 \le |S| \le k$ có $\rho^{2|S| - 2} \ge \rho^{2k - 2}$, vì $\rho \le 1$. Mỗi $S$ nằm trong $|S| \ge 1$ tổng theo $S \ni i$, nên

$$ \sum_{i=1}^n \lVert T_\rho D_i f \rVert_2^2 = \sum_{S \ne \emptyset} |S| \, \rho^{2|S| - 2} \hat{f}(S)^2 \ge \rho^{2k - 2} \, W^{[1, k]}[f] . $$

Đặt $p = 1 + \rho^2$, nên $1 < p \le 2$. Phần 1 của @thm:hypc-main với $q = 2$ cho $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_p$, vì $\sqrt{(p - 1)/(q - 1)} = \rho$. Ở đây $f$ là hàm Boole, nên $|g|$ có các giá trị $0$ và $1$, và $\mathbb{E}|g|^p = \Pr[g \ne 0] = \operatorname{Inf}_i[f]$. Vậy $\lVert g \rVert_p^2 = \operatorname{Inf}_i[f]^{2/p}$. Điều này cho dòng thứ nhất của @eq:kkln-noise.

Với dòng thứ hai, đặt $a_i = \operatorname{Inf}_i[f]^{2/p}$, nên $a_i^p = \operatorname{Inf}_i[f]^2$. Áp dụng phần 1 của @prop:lsp-inclusions cho độ đo đếm trên $\{1, \dots, n\}$, với các số mũ $1$ và $p$, ta được $\sum_i a_i \le n^{1 - 1/p} (\sum_i a_i^p)^{1/p}$. Ở đây $1 - 1/p = \rho^2/(1 + \rho^2)$. Với $p = 2$, đây là bất đẳng thức Cauchy-Schwarz.

Phần 1. Cố định $k \ge 1$ và đặt $u = \rho^2 = \min(a, 1)/2$. Khi đó $u < a$, và @eq:kkln-noise cho $W^{[1, k]}[f_m] \le u^{1 - k} n_m^{(u - a)/(1 + u)}$. Số mũ của $n_m$ âm, và $u$ không phụ thuộc vào $m$, nên cận dần tới $0$. Theo phần 1 của @prop:nstb-sensitive, dãy này nhạy với nhiễu.

Phần 2. Theo @prop:infl-monotone, $\hat{f}_m(\{i\}) = \operatorname{Inf}_i[f_m]$, nên $W^1[f_m] = \sum_i \operatorname{Inf}_i[f_m]^2$. Đại lượng này không dần tới $0$, nên theo phần 1 của @prop:nstb-sensitive với $k = 1$, dãy này không nhạy với nhiễu.
:::

Với $a \le 1$, số mũ trong phần 1 là $-a/(2 + a)$. Vậy với mỗi $k$ cố định, $W^{[1, k]}[f_m]$ không vượt quá một hằng số nhân với $n_m^{-a/(2 + a)}$.

Các giá trị Boole cần cho bước $\lVert g \rVert_p^2 = \operatorname{Inf}_i[f]^{2/p}$. Với một hàm thực $f$, chứng minh cho $W^{[1, k]}[f] \le \rho^{2 - 2k} \sum_i \lVert D_i f \rVert_p^2$, và chuẩn này không phải là một lũy thừa của $\operatorname{Inf}_i[f]$. Cái lợi nằm ở số mũ: $2/(1 + \rho^2) > 1$, nên $\operatorname{Inf}_i^{2/(1 + \rho^2)}$ nhỏ hơn nhiều so với $\operatorname{Inf}_i$ khi $\operatorname{Inf}_i$ nhỏ. Nếu thay nó bằng $\operatorname{Inf}_i$, như bất đẳng thức Poincaré cho, thì tổng là $\mathbf{I}[f]$, và không có gì dần tới $0$.

Với $k = 1$, cho $\rho \to 0$. Khi đó dòng thứ nhất của @eq:kkln-noise trở thành $W^1[f] \le \sum_i \operatorname{Inf}_i[f]^2$, điều cũng suy ra từ @prop:infl-monotone. Với $k$ lớn hơn, cận cần $n$ lớn. Một chương trình tìm được các số sau cho hàm bộ lạc với $w = 10$ và $n = 7090$, trong đó mọi độ ảnh hưởng đều bằng $0.000978$. Với $u = \rho^2$, cận tốt nhất là giá trị nhỏ nhất của $u^{1 - k} \, n \operatorname{Inf}_1^{2/(1 + u)}$ trên $0 < u \le 1$.

| $k$ | $W^{[1, k]}[f]$ | cận tốt nhất từ @eq:kkln-noise | $u$ tốt nhất |
| --- | --- | --- | --- |
| $1$ | $0.00678$ | $0.00678$ | $u \to 0$ |
| $2$ | $0.0373$ | $0.236$ | $0.085$ |
| $3$ | $0.119$ | $1.70$ | $0.21$ |

Với $k = 3$, cận lớn hơn $1$, nên nó không cho thông tin gì với giá trị $n$ này.

## Định lý trong trường hợp tổng quát

Giả thiết $\sum_i \operatorname{Inf}_i^2 \le n^{-a}$ đòi hỏi một tốc độ dần tới $0$. Benjamini, Kalai và Schramm đã chứng minh rằng giới hạn $0$ là đủ. Ta phát biểu định lý của họ và không chứng minh nó ở đây.

::: theorem thm:kkln-bks (Benjamini, Kalai và Schramm) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $(f_m)$ là một dãy các hàm Boole với $\sum_i \operatorname{Inf}_i[f_m]^2 \to 0$ khi $m \to \infty$. Khi đó dãy này nhạy với nhiễu.
:::

Đây là **định lý Benjamini-Kalai-Schramm**, Định lý 1.3 của [@benjaminikalaischramm1999]. Bài báo của họ dùng các biến cố $A \subseteq \{0, 1\}^n$, và độ ảnh hưởng $I_k(A)$ của họ là $\operatorname{Inf}_k$ của ta cho hàm bằng $-1$ trên $A$. Định nghĩa của họ về một dãy nhạy với nhiễu không phải là định nghĩa của @def:nstb-sensitive. Nhận xét 1.1 của họ cho một điều kiện tương đương. Cho $y$ là điểm nhận được từ $x$ khi đổi mỗi bit một cách độc lập với xác suất $\delta$. Điều kiện là phương sai của $\Pr[y \in A \mid x]$ dần tới $0$ với mỗi $\delta \in (0, \frac{1}{2})$. Với $\rho = 1 - 2\delta$ và $f = 1 - 2 \cdot 1_A$, phương sai đó là $\frac{1}{4} \sum_{S \ne \emptyset} \rho^{2|S|} \hat{f}(S)^2$, theo @eq:nstb-noise-operator. Theo @eq:nstb-covariance, đại lượng này là $\frac{1}{4} \operatorname{Cov}(f(x), f(y'))$ với một cặp $(x, y')$ tương quan với hệ số $\rho^2$. Vậy hai định nghĩa tương đương.

Định lý 1.5 của [@benjaminikalaischramm1999] cho một tốc độ dưới giả thiết của phần 1, với $a \le \frac{1}{2}$. Keller và Kindler đã tìm được một cận không cần giả thiết như vậy. Định lý 4 trong bản arXiv của [@kellerkindler2013] được phát biểu cho các hàm có các giá trị $0$ và $1$. Theo dạng của ta, nó nói rằng: có một hằng số $C > 0.234$ sao cho với mỗi hàm Boole $f$ và $0 < \rho < 1$,

$$ \operatorname{Cov}(f(x), f(y)) \le 80 \, \Big( \frac{1}{4} \sum_{i=1}^n \operatorname{Inf}_i[f]^2 \Big)^{C (1 - \rho)} , $$

trong đó $(x, y)$ là một cặp tương quan với hệ số $\rho$. Thừa số $80$ là $4 \cdot 20$, vì hiệp phương sai của $f$ bằng $4$ lần hiệp phương sai của $(1 - f)/2$. Ta không chứng minh cận này.

Với các hàm tăng, phần 2 của @prop:kkln-noise là mệnh đề đảo của định lý, và Định lý 1.4 của [@benjaminikalaischramm1999] có cùng phát biểu. Vậy một dãy hàm tăng nhạy với nhiễu khi và chỉ khi $\sum_i \operatorname{Inf}_i^2 \to 0$. Cùng bài báo đó cũng tìm được một tiêu chuẩn dùng các hàm đa số có trọng số. Theo Định lý 1.7 của bài báo, một dãy hàm tăng nhạy với nhiễu khi và chỉ khi hệ số tương quan lớn nhất của nó với một hàm đa số có trọng số dần tới $0$. Xem bài báo để biết dạng chính xác của hệ số tương quan. Bài báo áp dụng các định lý của nó cho các biến cố băng qua của mô hình thấm (Định lý 1.2 của bài báo), và [@garbansteif2014] là một cuốn sách về chủ đề này.

Ví dụ hàm chẵn lẻ cho thấy phần 2 cần giả thiết “tăng”. Hàm chẵn lẻ $\chi_{[n]}$ có mọi độ ảnh hưởng bằng $1$, và nó nhạy với nhiễu, vì $W^{[1, k]}[\chi_{[n]}] = 0$ với $n > k$.

::: check chk:kkln-noise

1. Tính hai vế của dòng thứ nhất của @eq:kkln-noise với $f = x_1$ và $k = 1$. Đó có phải là một đẳng thức không?
2. Tại sao phần 1 của @prop:kkln-noise cần $n_m \to \infty$?
3. Dãy $\mathrm{Maj}_n$, với $n$ lẻ, có nhạy với nhiễu không? Hãy dùng phần 2.
:::
