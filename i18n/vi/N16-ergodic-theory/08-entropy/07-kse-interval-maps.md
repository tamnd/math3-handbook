---
title: "Ánh xạ của khoảng"
source: content/N16-ergodic-theory/08-entropy/07-kse-interval-maps.md
source_hash: "12dbb66b"
translator: agent
reviewed_by: ""
---

Ánh xạ nhân đôi có hệ số góc $2$ và entropy $\log 2$. Nói chung, entropy là trung bình của lôgarit của hệ số góc. Lý do như sau: một ô của $\xi_0^{n-1}$ được $T^n$ kéo giãn thành cả khoảng, nên độ dài của nó vào khoảng $1/\lvert (T^n)' \rvert$. Định lý của Shannon, McMillan và Breiman làm phần còn lại.

::: proposition prop:kse-rokhlin (Công thức Rokhlin)
Cho $T$ là một ánh xạ của $[0, 1)$, và cho $\xi$ là một phân hoạch đếm được của $[0, 1)$ thành các khoảng, sai khác một tập có độ đo không, với các tính chất sau.

1. Trên phần trong của mỗi ô, $T$ khả vi liên tục và đơn điệu ngặt, và $T$ đưa phần trong đó lên $(0, 1)$.
2. Độ dài lớn nhất của một ô của $\xi_0^{n-1}$ dần tới $0$ khi $n \to \infty$.
3. Có một hằng số $D$ sao cho $\lvert (T^n)'(x) \rvert \le D \, \lvert (T^n)'(y) \rvert$ với mọi $n$ và mọi $x, y$ trong phần trong của cùng một ô của $\xi_0^{n-1}$. Đây là [[bounded-distortion|độ méo bị chặn]] (@def:gkm-distortion).
4. Ánh xạ $T$ bảo toàn một độ đo xác suất ergodic $\mu$ có mật độ $\rho$, và $\frac1c \le \rho \le c$ với một hằng số $c$.
5. Ta có $H(\xi) < \infty$, và $\log \lvert T' \rvert$ khả tích.

Khi đó
$$ h_\mu(T) = h_\mu(T, \xi) = \int \log \lvert T' \rvert \, d\mu . $$ {#eq:kse-rokhlin}
:::

::: proof
Theo tính chất 2, một khoảng mở là hợp của các ô của $\xi, \xi_0^1, \xi_0^2, \dots$ mà nó chứa, sai khác một tập có độ đo không. Vậy $\xi$ là một phân hoạch sinh, và @thm:kse-kolmogorov-sinai cho đẳng thức thứ nhất.

Gọi $C$ là phần trong của một ô của $\xi_0^{n-1}$. Theo tính chất 1, $T^n$ là một song ánh từ $C$ lên $(0, 1)$, sai khác hữu hạn hoặc đếm được điểm. Vậy $\int_C \lvert (T^n)' \rvert \, dm = 1$. Theo tính chất 3, với mỗi $x \in C$ ta có
$$ \frac1D \le m(C) \, \lvert (T^n)'(x) \rvert \le D . $$ {#eq:kse-cell-length}
Các độ đo $\mu(C)$ và $m(C)$ khác nhau một thừa số nằm giữa $\frac1c$ và $c$. Theo quy tắc dây chuyền, $\log \lvert (T^n)' \rvert$ là tổng của $\log \lvert T' \rvert$ dọc theo quỹ đạo. Vậy với hầu mọi $x$ ta có
$$ \Big\lvert -\log \mu\big( \xi_0^{n-1}(x) \big) - \sum_{j=0}^{n-1} \log \lvert T'(T^j x) \rvert \Big\rvert \le \log(cD) . $$ {#eq:kse-rokhlin-orbit}
Hãy chia cho $n$. Số hạng thứ nhất dần tới $h_\mu(T, \xi)$ theo @thm:kse-smb, và số hạng thứ hai dần tới tích phân theo @thm:bkh-birkhoff.
:::

::: example ex:kse-doubling (Ánh xạ nhân đôi, ánh xạ lều và ánh xạ logistic)
Với ánh xạ nhân đôi và ánh xạ lều, hệ số góc là $\pm 2$, và các ô là các khoảng nhị phân. Vậy cả hai entropy là $\log 2 = 0.6931$. Ánh xạ logistic $L(x) = 4x(1 - x)$ có điểm tới hạn $\frac12$, ở đó $L' = 0$. Vậy độ méo không bị chặn. Nhưng $L$ với độ đo của nó đẳng cấu với ánh xạ lều với $m$. Vậy entropy của nó cũng là $\log 2$, theo @prop:kse-invariant. Tích phân của $\log \lvert L' \rvert$ cũng là $\log 2$, theo @ex:bkh-logistic.
:::

::: example ex:kse-gauss (Ánh xạ Gauss)
Cho $G$ là [[gauss-map-continued-fractions|ánh xạ Gauss]] với [[gauss-measure|độ đo Gauss]] $\mu$, và cho $\xi$ là phân hoạch theo chữ số đầu tiên $a_1$. Các ô của $\xi_0^{n-1}$ là các khoảng $I(a_1, \dots, a_n)$. Tính chất 1 là @prop:gkm-cylinder, và tính chất 3 với $D = 4$ là @lem:gkm-distortion. Độ đo $\mu$ ergodic (@thm:gkm-ergodic) và có mật độ nằm giữa $\frac{1}{2 \log 2}$ và $\frac{1}{\log 2}$. Các độ dài không quá $\frac{1}{q_n^2}$, và số này dần tới $0$ đều. Chữ số $k$ có độ đo $c_k \le \frac{1}{k^2 \log 2}$, và $-t \log t \le 2 \, t^{3/4}$ trên $[0, 1]$. Vậy $H(\xi) = \sum_k \phi(c_k)$ hữu hạn. Hàm $\log \lvert G'(x) \rvert = -2 \log x$ khả tích, và
$$ h_\mu(G) = -2 \int_0^1 \frac{\log x}{(1 + x) \log 2} \, dx = \frac{\pi^2}{6 \log 2} = 2.3731 , $$ {#eq:kse-gauss}
tức $3.4237$ bit trên mỗi chữ số. Tích phân này là tích phân trong @thm:gkm-levy.
:::

Một chữ số có entropy $H(\xi) = 3.4325$ bit. Vậy các chữ số trong quá khứ chỉ tiết kiệm được $0.0088$ bit trên mỗi chữ số: các chữ số của một số ngẫu nhiên gần như độc lập.

Entropy giải thích [[levy-constant|hằng số Lévy]] và định lý Lochs. Theo @eq:kse-smb, khoảng gồm các số có cùng $k$ chữ số đầu tiên với $x$ có độ dài khoảng $e^{-k h}$ với $h = h_\mu(G)$. Khoảng của $n$ chữ số thập phân có độ dài $10^{-n} = e^{-n \log 10}$. Hai độ dài này gần bằng nhau khi $\frac kn$ là
$$ \frac{\log 10}{h_\mu(G)} = \frac{6 \log 2 \log 10}{\pi^2} = 0.9703 . $$
Đây là con số của @thm:gkm-lochs, một thương của hai entropy: một chữ số thập phân có $3.3219$ bit, và một chữ số của liên phân số có $3.4237$ bit.

::: check chk:kse-interval-maps
1. Cho $T$ đưa $[0, \frac14)$ và $[\frac14, 1)$ một cách tuyến tính lên $[0, 1)$. Tính entropy đối với $m$ theo hai cách.
2. Ánh xạ $\beta$ với $\beta = \frac{1 + \sqrt 5}{2}$ không thỏa mãn tính chất 1. Ô nào không được đưa lên $(0, 1)$?
:::
