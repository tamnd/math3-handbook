---
title: "Ngưỡng thô và cấu trúc địa phương"
source: content/D9-boolean-functions/08-sharp-thresholds/06-shth-coarse.md
source_hash: "5cb6f4f8"
translator: agent
reviewed_by: ""
---

@sec:shth-friedgut-kalai còn để ngỏ tam giác và tính liên thông. Mục này giải quyết cả hai, tìm ra điểm chung của các ví dụ có ngưỡng thô, và nêu những gì đã biết về nguyên nhân.

## Tam giác có ngưỡng thô

Với $n \ge 3$, cho $T_n$ là tính chất “đồ thị chứa một tam giác”, một tập trên trên $N = \binom{n}{2}$ bit. Cho $M = \binom{n}{3}$, số các bộ ba đỉnh.

::: proposition prop:shth-triangle (Tam giác có một ngưỡng thô) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Với $0 < t < 1$, cho $c_t = (6 \ln(1/(1 - t)))^{1/3}$.

1. Với mỗi $n \ge 3$ và $0 \le p \le 1$, $\mu_p(T_n) \le 1 - (1 - p^3)^M$, và $n \, p_t(T_n) \ge c_t \, (1 + c_t^3/n^3)^{-1/3}$.
2. $n \, p_t(T_n) \to c_t$ khi $n \to \infty$.
3. Với $0 < \varepsilon < \frac{1}{2}$, $W(\varepsilon)/\lambda_c \to (c_{1 - \varepsilon} - c_\varepsilon)/c_{1/2} > 0$. Vậy $(T_n)$ có một ngưỡng thô.
:::

::: proof
Phần 1. Với một bộ ba đỉnh $U$, cho $D_U$ là tập các đồ thị trong đó $U$ không là một tam giác. Mỗi $D_U$ là một tập dưới, và giao của các tập dưới là một tập dưới. Vậy bất đẳng thức Harris (@thm:corr-harris), dùng $M - 1$ lần, cho
$$ 1 - \mu_p(T_n) = \mu_p\Big(\bigcap_U D_U\Big) \ge \prod_U \mu_p(D_U) = (1 - p^3)^M . $$
Theo tính liên tục, $\mu_{p_t} = t$. Đặt $L = \ln(1/(1 - t)) = c_t^3/6$. Khi đó $(1 - p_t^3)^M \le 1 - t = e^{-L}$, nên $p_t^3 \ge 1 - e^{-L/M} \ge L/(M + L)$, vì $1 - e^{-x} \ge x/(1 + x)$ với $x \ge 0$. Với $M \le n^3/6$, điều này cho $p_t^3 \ge c_t^3/(n^3 + c_t^3)$.

Phần 2. Cho $F(c) = 1 - e^{-c^3/6}$. Theo @prop:gnp-cycles-poisson, $\mu_{c/n}(T_n) \to F(c)$ với mỗi $c > 0$. Hàm $F$ liên tục và tăng, và $F(c_t) = t$. Cố định $0 < \delta < c_t$. Với $n$ lớn, $\mu_{(c_t - \delta)/n} < t < \mu_{(c_t + \delta)/n}$. Vì $\mu_p$ không giảm theo $p$, điều này cho $(c_t - \delta)/n \le p_t \le (c_t + \delta)/n$.

Phần 3. Theo phần 2, $p_c \to 0$, nên $\lambda_c = p_c$ với $n$ lớn, và $W(\varepsilon)/p_c = (n p_{1 - \varepsilon} - n p_\varepsilon)/(n p_{1/2})$. Giới hạn là dương vì $c_t$ tăng theo $t$.
:::

Các số là $c_{0.1} = 0.8582$, $c_{1/2} = 1.6081$ và $c_{0.9} = 2.3995$, nên $W(0.1)/p_c \to 0.9584$. Đây là số $0.958$ của @sec:shth-opening. Cận của phần 1 là chính xác ở giới hạn: tại $p = c/n$, $(1 - p^3)^M \to e^{-c^3/6}$. Bất đẳng thức Harris chỉ cho một phía của cửa sổ tại mỗi $n$. Mômen bậc hai cho phía kia (@exr:shth-triangle-second).

Các độ ảnh hưởng cho thấy vì sao cửa sổ rộng. Một cạnh $\{u, v\}$ là tọa độ then chốt chỉ khi có một đỉnh thứ ba nào đó nối với cả $u$ và $v$. Vậy $\operatorname{Inf}_e^{(p)}[T_n] \le (n - 2) p^2$ với mỗi cạnh $e$, và
$$ p \, \mathbf{I}^{(p)}[T_n] \le N (n - 2) p^3 = 3 M p^3 \le \tfrac{1}{2} (np)^3 . $$
Tại $p = c_{1/2}/n$, vế phải bằng $3 \ln 2 = 2.08$, với mọi $n$. Bổ đề tiếp theo chỉ ra rằng một cửa sổ thô luôn chứa một điểm như vậy.

::: lemma lem:shth-coarse-point (Một cửa sổ rộng có một điểm với độ ảnh hưởng nhỏ) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A$ là một tập trên không tầm thường, $0 < \varepsilon < \frac{1}{2}$ và $\gamma > 0$, với $W_A(\varepsilon) \ge \gamma p_c$. Khi đó có một $p \in (p_\varepsilon, p_{1 - \varepsilon})$ với $p \, \mathbf{I}^{(p)}[A] < 1 + 1/\gamma$.
:::

::: proof
Theo tính liên tục, $\mu_{p_\varepsilon} = \varepsilon$ và $\mu_{p_{1 - \varepsilon}} = 1 - \varepsilon$, nên $p_\varepsilon < p_{1 - \varepsilon}$. Theo định lý giá trị trung bình và @thm:shth-margulis-russo, có một $p$ ở giữa hai điểm này với $\mathbf{I}^{(p)}[A] = (1 - 2\varepsilon)/W(\varepsilon)$. Vì $p_\varepsilon \le p_c$, $p < p_{1 - \varepsilon} \le p_c + W(\varepsilon) \le (1/\gamma + 1) W(\varepsilon)$. Vậy $p \, \mathbf{I}^{(p)}[A] < 1 + 1/\gamma$.
:::

Cho một dãy với $p_c \le \frac{1}{2}$ có một ngưỡng thô. Khi đó có một $\varepsilon$ và một $\gamma > 0$ sao cho $W(\varepsilon) \ge \gamma p_c$ với vô hạn giá trị $m$. Bổ đề cho các điểm $p_m$ trong các cửa sổ, tại đó $p_m \mathbf{I}^{(p_m)}[A_m]$ vẫn bị chặn.

## Tính liên thông có ngưỡng sắc

Cho $C_n$ là tính chất “đồ thị liên thông”. Với $0 < t < 1$, cho $d_t = -\ln \ln(1/t)$, để $e^{-e^{-d_t}} = t$. Theo @thm:gnp-connectivity, $\mu_p(C_n) \to e^{-e^{-d}}$ tại $p = (\ln n + d)/n$. Lập luận của phần 2 ở trên, với $(\ln n + d)/n$ thay cho $c/n$, cho $n p_t - \ln n \to d_t$. Vậy $n W(\varepsilon) \to d_{1 - \varepsilon} - d_\varepsilon$ và $n p_c/\ln n \to 1$. Do đó
$$ \frac{W(\varepsilon)}{p_c} \cdot \ln n \to d_{1 - \varepsilon} - d_\varepsilon , $$
và ngưỡng là sắc. Đây là @cor:gnp-connectivity-sharp viết bằng ngôn ngữ của chương này. Với $\varepsilon = 0.1$, giới hạn là $2.2504 + 0.8340 = 3.0844$, số $3.08/\ln n$ của @sec:shth-opening.

Theo định lý giá trị trung bình và @thm:shth-margulis-russo, có một $p$ trong cửa sổ với $p \, \mathbf{I}^{(p)}[C_n] = p(1 - 2\varepsilon)/W(\varepsilon) \ge p_\varepsilon (1 - 2\varepsilon)/W(\varepsilon)$. Vì $p_\varepsilon/W(\varepsilon) \to \infty$, số này dần tới $\infty$. Vậy với tính liên thông, $p \, \mathbf{I}^{(p)}$ tăng tại những điểm như vậy, còn với tam giác nó vẫn bị chặn.

## Cấu trúc địa phương

Các ví dụ có ngưỡng thô có một đặc điểm chung: một phần nhỏ của đầu vào quyết định chúng. Hàm OR cần một bit, và tam giác cần ba cạnh. @fig:shth-local cho thấy một mẫu của đồ thị ngẫu nhiên gần $p_c$ của tam giác.

::: figure fig:shth-local {fig=d9-shth-local width=0.55}
Một mẫu của $G(30, p)$ với $p = 1.6/30$, gần xác suất tới hạn của tam giác. Mẫu có $23$ cạnh. Tam giác duy nhất của nó, được tô đậm, quyết định tính chất; $20$ cạnh còn lại không đóng vai trò gì.
:::

Các hàm bộ lạc có độ rộng cố định $w$ là một ví dụ thứ ba. Với $s$ khối và $s \to \infty$, $W(0.1)/p_c$ dần tới $(\log_2 10)^{1/w} - (\log_2 (10/9))^{1/w}$, số này bằng $3.1699$, $1.4327$ và $0.9584$ với $w = 1$, $2$ và $3$ (@exr:shth-tribes). Với $w = 3$, đây cũng là giá trị của tam giác. Tương tự, tính chất “vòng tròn gồm $n$ bit có ba số một liên tiếp” có $p_c$ cỡ $n^{-1/3}$ và một ngưỡng thô [@odonnell2014, Example 10.45].

Khi dãy số một liên tiếp phải dài, ngưỡng là sắc. Cho $r = \lceil \log_2 n \rceil$, và cho $A$ là tập các điểm của vòng tròn có $r$ số một liên tiếp. Các phép quay giữ nguyên $A$, nên $A$ là bắc cầu, và @exr:shth-runs chỉ ra $\frac{1}{4} < p_c < \frac{3}{4}$ với $n$ lớn. Vậy @cor:shth-sharp áp dụng được. Một phép đếm chính xác cho $W(0.1) = 0.2916$, $0.1716$ và $0.1189$ với $n = 2^6$, $2^{10}$ và $2^{14}$. Khi đó $W(0.1) \ln n$ bằng $1.21$, $1.19$ và $1.15$. Các số này gợi ý một cửa sổ cỡ $1/\ln n$, đúng cỡ của cận @eq:shth-fk.

## Các định lý của Friedgut và Bourgain

Một công thức DNF (@def:tlrn-dnf) là *đơn điệu* nếu không literal nào trong nó bị phủ định. Khi đó trên $\{0, 1\}^n$, mỗi số hạng đòi hỏi một số tọa độ đều bằng $1$, nên công thức xác định một tập trên. Với một tính chất đồ thị, một số hạng có độ rộng $w$ là một đồ thị có nhiều nhất $w$ cạnh, và công thức nói rằng “đồ thị chứa một trong các đồ thị này”. Tam giác là một DNF đơn điệu có độ rộng $3$.

::: theorem thm:shth-friedgut (Định lý ngưỡng sắc của Friedgut) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Có một hàm $w \colon (0, \infty) \times (0, 1) \to (0, \infty)$ với tính chất sau. Cho $A$ là một tính chất đồ thị tăng, $0 < p \le \frac{1}{2}$, $K > 0$, và $4p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$. Khi đó với mỗi $\varepsilon \in (0, 1)$, có một công thức DNF đơn điệu $g$ có độ rộng nhiều nhất là $w(K, \varepsilon)$ với $\mu_p(A \mathbin{\triangle} \{g = 1\}) \le \varepsilon$.
:::

Ta không chứng minh định lý này. Sách của O'Donnell phát biểu nó ở dạng này, với tổng độ ảnh hưởng $4p(1 - p) \mathbf{I}^{(p)}$ của sách (@pit:shth-normalization), và ghi công nó cho Friedgut [@odonnell2014, Section 10.5] [@friedgut1999]. Độ rộng không phụ thuộc vào $n$ hay vào $p$. Cùng với @lem:shth-coarse-point, định lý cho biết nguyên nhân của một ngưỡng thô. Cho các tính chất đồ thị tăng $A_m$ với $p_c \le \frac{1}{2}$ có một ngưỡng thô. Khi đó với vô hạn giá trị $m$, $W(\varepsilon) \ge \gamma p_c$, nên @eq:shth-fk cho $p_c \le N^{-a}$ với $a = \gamma/(320 \ln(1/\varepsilon))$. Vậy $p_c \to 0$ theo các giá trị $m$ này, và theo @cor:shth-window, cả cửa sổ nằm dưới $\frac{1}{2}$ khi $m$ lớn. Khi đó tại các điểm $p_m$ của vô hạn cửa sổ, $A_m$ gần một tính chất “chứa một trong các đồ thị nhỏ này”. Vậy để chứng minh một ngưỡng sắc, chỉ cần chỉ ra rằng không có công thức nào như vậy gần tính chất đó. O'Donnell ghi chú rằng bước này cần một số công sức trong lý thuyết đồ thị ngẫu nhiên.

Friedgut cũng chứng minh một dạng cho các tính chất siêu đồ thị. Với dạng đó, ông chỉ ra các ngưỡng sắc cho “một siêu đồ thị $3$-đều ngẫu nhiên có một cặp ghép hoàn hảo” và cho “một công thức DNF ngẫu nhiên có độ rộng $3$ luôn đúng”. Theo O'Donnell, với cả hai tính chất, $p_c$ khi đó đều chưa được biết chính xác; chúng tôi không kiểm tra các công trình về sau. D18 đi xa hơn với các công thức ngẫu nhiên.

Bourgain chứng minh một kết luận yếu hơn, không cần điều kiện đơn điệu [@odonnell2014, Section 10.5]. Trên hình lập phương với các bit lệch, kết luận đó như sau. Cho $4p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$ và $\mu_p(A)(1 - \mu_p(A)) \ge \frac{1}{400}$. Khi đó với một $\tau \ge \exp(-O(K^2))$ nào đó, với xác suất ít nhất là $\tau$, một điểm $x \sim \mu_p$ có một tập $T$ gồm $O(K)$ tọa độ với tính chất sau. Việc cố định các tọa độ này tại các giá trị của chúng trong $x$ làm xác suất của $A$ thay đổi ít nhất $\tau/2$, theo cùng một hướng với mọi $x$ như vậy. Các hằng số trong $O(\cdot)$ là tuyệt đối. O'Donnell chứng minh điều này; ta thì không. Keevash, Lifshitz, Long và Minzer giả thiết rằng $A$ đơn điệu, $0 < p \le \frac{1}{2}$, $\mu_p(A)$ cách $0$ và $1$ ít nhất một hằng số dương, và $\mathbf{I}^{(p)}[A] \le K/p$. Họ tìm được một tập $J$ gồm $O(K)$ tọa độ với $\Pr[A \mid x_J = 1] \ge \mu_p(A) + e^{-O(K)}$ [@keevashlifshitzlongminzer2023, Theorem 1.4]. Theo các tác giả, một ví dụ của Ben-Or và Linial cho thấy không thể cải thiện $e^{-O(K)}$.

Hatami đi xa hơn: với mỗi $\varepsilon > 0$, một hàm có giá trị $\pm 1$ và tổng độ ảnh hưởng nhiều nhất là $K$ là $\varepsilon$-gần một $\exp(O(K^3/\varepsilon^3))$-“giả junta” (pseudo-junta) [@hatami2012] [@odonnell2014, Section 10.5]. Một giả junta phụ thuộc vào độ đo, nên đây không phải là một khẳng định về các công thức.

::: check chk:shth-coarse

1. Dùng phần 1 của @prop:shth-triangle để nêu một cận dưới cho $p_c(T_{100})$.
2. Vì sao @lem:shth-coarse-point cần $W(\varepsilon) \ge \gamma p_c$ mà không phải $W(\varepsilon) \ge \gamma \lambda_c$, khi $p_c > \frac{1}{2}$?
3. Nêu một DNF đơn điệu có độ rộng $2$ cho tính chất “đồ thị có một đỉnh bậc ít nhất là $2$”.
:::
