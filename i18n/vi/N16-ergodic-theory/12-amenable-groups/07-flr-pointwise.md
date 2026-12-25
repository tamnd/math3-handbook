---
title: "Định lý từng điểm"
source: content/N16-ergodic-theory/12-amenable-groups/07-flr-pointwise.md
source_hash: "0539e9ed"
translator: agent
reviewed_by: ""
---

Ta chứng minh định lý từng điểm cho các hình lập phương $Q_n = [0, n)^d$. Sau đó ta thấy một dãy Følner của $\mathbb{Z}$ mà với nó định lý này sai.

## Trung bình lớn nhất trên các hình lập phương

Chứng minh trong Chương 3 dùng thứ tự của các số nguyên. Trong $\mathbb{Z}^d$ ta dùng ý tưởng phủ của Vitali (@thm:ldiff-vitali-lemma): trong nhiều hình lập phương ta chọn ra các hình rời nhau, từ hình lớn nhất trở xuống (@fig:flr-vitali).

::: lemma lem:flr-corners (Góc của các hình lập phương nặng)
Cho $a : \mathbb{Z}^d \to [0, \infty)$ bằng $0$ bên ngoài một tập hữu hạn, và cho $\lambda > 0$. Gọi $E$ là tập các $v \in \mathbb{Z}^d$ mà có một $n \ge 1$ nào đó thỏa mãn $\sum_{u \in v + Q_n} a(u) > \lambda n^d$. Khi đó
$$ \lvert E \rvert \le \frac{2^d}{\lambda} \sum_{u \in \mathbb{Z}^d} a(u) . $$ {#eq:flr-corners}
:::

::: proof
Với $v \in E$ hãy chọn một $n$ như vậy và gọi nó là $n(v)$. Hình lập phương $v + Q_{n(v)}$ được gọi là *nặng*. Ta có $n(v)^d < \frac1\lambda \sum_u a(u)$, và một hình lập phương nặng gặp tập hữu hạn những điểm có $a \ne 0$. Vậy $E$ hữu hạn.

Chọn một hình lập phương nặng có cạnh lớn nhất. Bỏ đi mọi hình lập phương nặng gặp nó. Trong những hình còn lại, lại chọn một hình có cạnh lớn nhất, và tiếp tục cho tới khi không còn hình nào. Các hình lập phương được chọn $v_1 + Q_{n_1}, \dots, v_k + Q_{n_k}$ là rời nhau.

Cho $v \in E$. Hình lập phương của nó gặp một hình được chọn $v_i + Q_{n_i}$ với $n_i \ge n(v)$. Một điểm chung là $v + u = v_i + u'$ với $u \in Q_{n(v)}$ và $u' \in Q_{n_i}$. Vậy $v - v_i = u' - u$ có mọi tọa độ thuộc $(-n_i, n_i)$. Có $(2n_i - 1)^d \le 2^dn_i^d$ điểm như vậy. Do đó $\lvert E \rvert \le 2^d \sum_i n_i^d$. Mặt khác, $\lambda n_i^d$ nhỏ hơn tổng của $a$ trên $v_i + Q_{n_i}$. Các hình lập phương được chọn là rời nhau, nên các tổng này cộng lại không quá $\sum_u a(u)$.
:::

::: figure fig:flr-vitali {fig=n16-flr-vitali width=0.95 panels=2}
Cách chọn của Vitali với $30$ hình vuông. Trái: các hình vuông được chọn có màu đậm. Chúng rời nhau, và mỗi hình vuông khác gặp một hình được chọn có cạnh ít nhất bằng cạnh của nó. Phải: các hình phóng to ba lần của những hình vuông được chọn phủ mọi hình vuông.
:::

Các hình lập phương nặng nằm trong các hình phóng to ba lần của những hình được chọn. Điều này cho thừa số $3^d$ đối với hợp của các hình lập phương. Đối với các góc của chúng thì $2^d$ là đủ.

::: proposition prop:flr-maximal (Cận yếu cho trung bình lớn nhất)
Cho $\mathbb{Z}^d$ tác động lên $(X, \mathcal{B}, \mu)$ và bảo toàn $\mu$. Với $f \in L^1(\mu)$ và $\lambda > 0$ ta có
$$ \mu \Big\{ \sup_{n \ge 1} A_{Q_n}\lvert f \rvert > \lambda \Big\} \le \frac{2^d}{\lambda} \lVert f \rVert_1 . $$ {#eq:flr-maximal}
:::

::: proof
Ta có thể coi $f \ge 0$. Với $R \ge 1$ gọi $E_R$ là tập các $x$ có $A_{Q_n}f(x) > \lambda$ với một $n \le R$ nào đó. Cố định $x$ và $N$, và đặt $a(u) = f(T_ux)$ với $u \in Q_{N+R}$ và $a(u) = 0$ với mọi $u$ khác. Cho $v \in Q_N$ với $T_vx \in E_R$. Khi đó, với một $n \le R$ nào đó, tổng của $f(T_{v+u}x)$ theo $u \in Q_n$ lớn hơn $\lambda n^d$. Các điểm $v + u$ thuộc $Q_{N+R}$, nên $v$ thuộc tập $E$ của @lem:flr-corners. Vậy số các $v$ này không quá $\frac{2^d}{\lambda}$ lần tổng của $f(T_ux)$ theo $u \in Q_{N+R}$. Ta lấy tích phân theo $x$. Mỗi $T_u$ bảo toàn $\mu$, nên $N^d \mu(E_R) \le \frac{2^d}{\lambda} (N + R)^d \lVert f \rVert_1$. Chia cho $N^d$, rồi cho $N \to \infty$ và sau đó $R \to \infty$.
:::

::: theorem thm:flr-pointwise (Định lý ergodic từng điểm cho $\mathbb{Z}^d$)
Cho $\mathbb{Z}^d$ tác động lên không gian xác suất $(X, \mathcal{B}, \mu)$ và bảo toàn $\mu$, và cho $f \in L^1(\mu)$. Khi đó $A_{Q_n}f \to \mathbb{E}[f \mid \mathcal{I}_{\mathbb{Z}^d}]$ hầu khắp nơi và trong $L^1(\mu)$.
:::

::: proof
Các hình lập phương là một dãy Følner (@ex:flr-cubes), nên sự hội tụ trong $L^1$ là @thm:flr-mean-ergodic. Gọi $P$ là kỳ vọng có điều kiện theo $\mathcal{I}_{\mathbb{Z}^d}$.

*Một tập trù mật.* Với một $f$ bất biến thì không có gì phải chứng minh. Với $f = V_hu - u$, trong đó $u$ là một hàm bị chặn, ta có $\lvert A_{Q_n}f \rvert \le \sup \lvert u \rvert \cdot \lvert (h + Q_n) \triangle Q_n \rvert / n^d \to 0$ tại mỗi điểm, và $Pf = 0$ theo @lem:flr-invariant. Gọi $D$ là bao tuyến tính của tất cả các hàm này. Theo chứng minh của @thm:flr-mean-ergodic, các hàm bất biến của $L^2$ và các hàm $V_hu - u$ với $u \in L^2$ sinh ra một không gian con trù mật của $L^2$. Một hàm $u \in L^2$ là giới hạn trong $L^2$ của các hàm bị chặn. Vậy $D$ trù mật trong $L^2$, và cũng trù mật trong $L^1$.

*Mọi hàm.* Cho $f \in L^1$ và $\varepsilon > 0$, và chọn $g \in D$ với $\lVert f - g \rVert_1 < \varepsilon$. Hầu khắp nơi ta có
$$ \limsup_{n \to \infty} \lvert A_{Q_n}f - Pf \rvert \le \sup_{n \ge 1} A_{Q_n}\lvert f - g \rvert + \lvert P(f - g) \rvert . $$ {#eq:flr-limsup}
Cho $\lambda > 0$. Theo @prop:flr-maximal số hạng thứ nhất ở vế phải chỉ lớn hơn $\lambda$ trên một tập có độ đo không quá $2^d\varepsilon / \lambda$. Với số hạng thứ hai, $\varepsilon / \lambda$ là một cận như vậy, vì $\lVert P(f - g) \rVert_1 \le \varepsilon$. Vậy vế trái lớn hơn $2\lambda$ trên một tập có độ đo không quá $(2^d + 1)\varepsilon / \lambda$. Điều này đúng với mỗi $\varepsilon$, nên độ đo ấy bằng $0$ với mỗi $\lambda = 1, \frac12, \frac13, \dots$
:::

## Một dãy đi quá nhanh

::: proposition prop:flr-bad-sequence (Các khoảng không cho giới hạn)
Đặt $l_n = \lfloor \log_2 n \rfloor + 1$ với $n \ge 1$. Xếp các khoảng có những độ dài này nối tiếp nhau: $c_1 = 0$, $c_{n+1} = c_n + l_n$, và $F_n = [c_n, c_n + l_n)$. Khi đó $(F_n)$ là một dãy Følner của $\mathbb{Z}$. Với phép dịch trên $\{0, 1\}^{\mathbb{Z}}$, với độ đo của các đồng xu cân đối và $f(x) = x_0$, hầu mọi $x$ thỏa mãn
$$ \limsup_{n \to \infty} A_{F_n}f(x) = 1 , \qquad \liminf_{n \to \infty} A_{F_n}f(x) = 0 . $$ {#eq:flr-bad}
:::

::: proof
Bước $1$ làm thay đổi hai điểm của $F_n$, và $\frac{2}{l_n} \to 0$. Vậy $(F_n)$ là một dãy Følner theo @lem:flr-generators.

Trung bình $A_{F_n}f(x)$ là trung bình của các ký hiệu $x_u$ với $u \in F_n$. Nó bằng $1$ nếu tất cả các ký hiệu này là $1$. Biến cố $E_n$ này có độ đo $2^{-l_n}$. Vì $l_n \le \log_2 n + 1$, ta có $2^{-l_n} \ge \frac{1}{2n}$, và tổng của các số này là vô hạn. Các khoảng là rời nhau, nên các biến cố $E_n$ độc lập. Theo bổ đề Borel-Cantelli thứ hai (@thm:borel-cantelli-second) hầu mọi $x$ thuộc vô hạn $E_n$. Điều tương tự đúng cho các biến cố mà mọi ký hiệu là $0$. Mọi trung bình đều thuộc $[0, 1]$, nên ta được @eq:flr-bad.
:::

Với $n$ lớn, trung bình gần $\frac12$ với phần lớn các $x$, theo @thm:flr-mean-ergodic. Nhưng hầu mọi $x$ là ngoại lệ vô hạn lần (@fig:flr-bad).

::: figure fig:flr-bad {fig=n16-flr-bad width=0.95 panels=2}
Trái: các khoảng $F_n$ đầu tiên của @prop:flr-bad-sequence, mỗi $n$ một hàng. Phải: các trung bình $A_{F_n}f(x)$ của một dãy $x$ đã tính gồm $200\,000$ lần tung đồng xu cân đối, với $n \le 15\,454$. Các điểm lớn cho thấy các giá trị $1$ và $0$, lần cuối cùng tại $n = 4053$ và $n = 14\,717$.
:::

## Các dãy ôn hòa

Các hình lập phương $Q_n$ loại trừ điều này. Các hiệu $u - v$ của các điểm $u \in Q_n$ và $v \in Q_k$ với $k < n$ đều nằm trong $(-n, n)^d$, và tập này có ít hơn $2^d\lvert Q_n \rvert$ điểm.

::: definition def:flr-tempered (Dãy ôn hòa)
Một **dãy Følner ôn hòa** là một dãy Følner $(F_n)_{n \ge 1}$ mà có một $C$ thỏa mãn
$$ \Big\lvert \bigcup_{k<n} F_k^{-1}F_n \Big\rvert \le C \lvert F_n \rvert \qquad \text{với mọi } n \ge 2 . $$ {#eq:flr-tempered}
:::

Với các khoảng của @prop:flr-bad-sequence, hợp này chứa mọi số nguyên từ $1$ tới $c_n$, vì giữa các khoảng không có chỗ trống. Ở đây $c_n \ge n - 1$, nhưng $\lvert F_n \rvert \le \log_2 n + 1$. Vậy dãy này không ôn hòa.

::: theorem thm:flr-lindenstrauss (Lindenstrauss, phát biểu không chứng minh)
Cho $(F_n)$ là một dãy Følner ôn hòa của nhóm đếm được $\Gamma$, và cho $\Gamma$ tác động lên không gian xác suất $(X, \mathcal{B}, \mu)$ và bảo toàn $\mu$. Khi đó với mỗi $f \in L^1(\mu)$ ta có $A_{F_n}f \to \mathbb{E}[f \mid \mathcal{I}_\Gamma]$ hầu khắp nơi [@lindenstrauss2001].
:::

Mỗi dãy Følner có một dãy con ôn hòa (@exr:flr-tempered-subsequence). Vậy mỗi nhóm amenable đếm được có một dãy mà với nó định lý từng điểm đúng trong mọi tác động của nhóm. Không chứng minh nào ở đây dựa vào @thm:flr-lindenstrauss (xem @exr:flr-lindenstrauss).

::: check chk:flr-pointwise
1. Trong @lem:flr-corners cho $d = 1$, $a(0) = 1$ và $a(u) = 0$ với $u \ne 0$. Tìm $E$ với $\lambda = \frac1k - \varepsilon$, trong đó $\varepsilon > 0$ nhỏ. So sánh hai vế của @eq:flr-corners.
2. Cho $l_n = n$ thay cho $\lfloor \log_2 n \rfloor + 1$ trong @prop:flr-bad-sequence. Chứng minh rằng các trung bình của $f$ hội tụ tới $\frac12$ hầu khắp nơi. Dãy này có ôn hòa không?
:::
