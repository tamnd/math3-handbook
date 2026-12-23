---
title: "Định lý ergodic trung bình"
source: content/N16-ergodic-theory/12-amenable-groups/06-flr-mean-ergodic.md
source_hash: "567130c3"
translator: agent
reviewed_by: ""
---

Định lý von Neumann (@thm:bkh-von-neumann) cần một tính chất của các trung bình: một bước thời gian chỉ làm chúng thay đổi ít. Một dãy Følner có tính chất này theo định nghĩa.

::: theorem thm:flr-mean-ergodic (Định lý ergodic trung bình cho nhóm amenable)
Cho $\Gamma$ tác động lên không gian xác suất $(X, \mathcal{B}, \mu)$ và bảo toàn $\mu$. Cho $(F_n)$ là một dãy Følner của $\Gamma$.

1. Nếu $f \in L^2(\mu)$, thì $\lVert A_{F_n}f - \mathbb{E}[f \mid \mathcal{I}_\Gamma] \rVert_2 \to 0$.
2. Nếu $f \in L^1(\mu)$, thì $\lVert A_{F_n}f - \mathbb{E}[f \mid \mathcal{I}_\Gamma] \rVert_1 \to 0$.
:::

::: proof
*Phần 1.* Các ánh xạ $V_hf = f \circ T_h$ là những song ánh tuyến tính của $L^2$ bảo toàn tích vô hướng. Gọi $M$ là bao tuyến tính của các hàm $V_hu - u$ với $u \in L^2$ và $h \in \Gamma$. Ta có $\langle f, V_hu - u \rangle = \langle V_h^{-1}f - f, u \rangle$. Vậy $f$ trực giao với $M$ khi và chỉ khi $f \circ T_{h^{-1}} = f$ với mọi $h$. Theo @lem:flr-invariant các hàm $f$ này tạo thành $L^2(\mathcal{I}_\Gamma)$, sai khác các tập có độ đo không. Theo @thm:hilb-decomposition và @prop:hilb-perp-perp mỗi $f \in L^2$ có dạng $f = f_1 + f_2$ với $f_1 \in L^2(\mathcal{I}_\Gamma)$ và $f_2 \in \overline{M}$. Theo @thm:cexp-l2-projection ta có $f_1 = \mathbb{E}[f \mid \mathcal{I}_\Gamma]$.

Ta có $A_{F_n}f_1 = f_1$ hầu khắp nơi. Với phần kia, @eq:flr-average cho $\lVert A_{F_n}(V_hu - u) \rVert_2 \le \lVert u \rVert_2 \cdot \lvert hF_n \triangle F_n \rvert / \lvert F_n \rvert \to 0$. Vậy $A_{F_n}v \to 0$ với mỗi $v \in M$. Vì $\lVert A_{F_n}v \rVert_2 \le \lVert v \rVert_2$, điều này vẫn đúng trên bao đóng của $M$, và $A_{F_n}f_2 \to 0$.

*Phần 2.* Cho $\varepsilon > 0$, và chọn $g \in L^2$ với $\lVert f - g \rVert_1 < \varepsilon$. Cả $A_{F_n}$ lẫn kỳ vọng có điều kiện đều không làm tăng chuẩn của $L^1$ (@prop:cexp-contraction). Vậy $\lVert A_{F_n}f - \mathbb{E}[f \mid \mathcal{I}_\Gamma] \rVert_1 \le 2\varepsilon + \lVert A_{F_n}g - \mathbb{E}[g \mid \mathcal{I}_\Gamma] \rVert_1$. Chuẩn cuối cùng không quá chuẩn trong $L^2$, và chuẩn này dần tới $0$.
:::

Giới hạn không phụ thuộc vào dãy Følner. Với $\mathbb{Z}$, định lý đúng cho các khoảng $[c_n, c_n + l_n)$ với các điểm đầu $c_n$ bất kỳ, miễn là $l_n \to \infty$. Với hai ánh xạ giao hoán, nó cho giới hạn của các trung bình @eq:flr-square-average.

::: example ex:flr-coloring (Một cách tô màu mặt phẳng)
Tô mỗi điểm của $\mathbb{Z}^2$ màu đen hoặc trắng bằng cách tung một đồng xu cân đối. Đặt $f(x) = 1$ nếu điểm $0$ có màu đen, và $f(x) = 0$ nếu không. Phép dịch là ergodic (@prop:flr-bernoulli). Vậy tỉ lệ các điểm đen trong hình vuông $[0, n)^2$ dần tới $\frac12$ trong $L^2$. Độ lệch chuẩn của nó là $\frac{1}{2n}$, vì các điểm độc lập. Trong một cách tô màu đã tính, các tỉ lệ với $n = 8$, $64$ và $1024$ là $0.4531$, $0.5078$ và $0.4998$ (@fig:flr-average).
:::

::: figure fig:flr-average {fig=n16-flr-average width=0.95 panels=2}
Trái: một cách tô màu ngẫu nhiên của $[0, 32)^2$, với các hình vuông cạnh $4$, $8$ và $16$. Phải: tỉ lệ các điểm đen trong $[0, n)^2$ với $n = 4, 8, \dots, 1024$ trong cùng cách tô màu ấy. Dải xám là $\frac12 \pm \frac1n$, tức là hai độ lệch chuẩn.
:::

Định lý không nói rằng các trung bình của một cách tô màu hội tụ.

::: check chk:flr-mean-ergodic
1. Cho $\Gamma$ hữu hạn và $F_n = \Gamma$. Khi đó định lý nói gì?
2. Chứng minh sẽ hỏng ở đâu với các trung bình của $f \circ T_g^{-1}$ trên $F_n$? Với những nhóm nào thì không có gì khác nhau?
:::
