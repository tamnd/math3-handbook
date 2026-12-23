---
title: "Trung bình có ổn định không?"
source: content/N16-ergodic-theory/03-ergodic-theorems/01-bkh-opening.md
source_hash: "ed2ac85c"
translator: agent
reviewed_by: ""
---

Cho $Tx = 2x \bmod 1$ trên $[0, 1)$, và cho $f$ là hàm chỉ thị của $[\frac12, 1)$. Chữ số nhị phân thứ $n + 1$ của $x$ là $f(T^n x)$. Vậy tỉ lệ của chữ số $1$ trong $N$ chữ số đầu tiên là trung bình của $f$ trên $N$ điểm đầu tiên của quỹ đạo.

::: definition def:bkh-averages (Tổng và trung bình dọc theo quỹ đạo)
Cho $f : X \to \mathbb{C}$ là một hàm đo được trên một hệ. Với $N \ge 1$ đặt
$$ S_N f(x) = \sum_{n=0}^{N-1} f(T^n x) , \qquad A_N f(x) = \frac1N S_N f(x) , $$ {#eq:bkh-average}
và $S_0 f = 0$. Số $A_N f(x)$ là [[birkhoff-average|trung bình theo thời gian]] của $f$ trên $N$ điểm đầu tiên của quỹ đạo của $x$.
:::

Trong $M + N$ điểm đầu tiên có $M$ điểm rồi đến $N$ điểm nữa, nên
$$ S_{M+N} f = S_M f + (S_N f) \circ T^M . $$ {#eq:bkh-cocycle}

Chữ số thứ $n$ của số thứ tư trong @fig:bkh-opening là $1$ nếu $4^j \le n < 2 \cdot 4^j$ với một $j \ge 0$ nào đó, và là $0$ nếu không. Bảng sau ghi các tỉ lệ $A_N f(x)$ của bốn số.

| Số | $N = 10$ | $N = 100$ | $N = 1000$ | $N = 10^4$ |
| --- | --- | --- | --- | --- |
| $\frac13$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ |
| $\frac17$ | $0.3$ | $0.33$ | $0.333$ | $0.3333$ |
| $\sqrt2 - 1$ | $0.4$ | $0.53$ | $0.493$ | $0.5031$ |
| số có các khối | $0.5$ | $0.58$ | $0.341$ | $0.5461$ |

Bảng này không thể cho biết hàng thứ ba có giới hạn hay không, vì một giới hạn không phụ thuộc vào $10^4$ chữ số đầu tiên. Với hàng cuối ta có thể quyết định bằng tay.

::: example ex:bkh-blocks (Một số không có giới hạn)
Trong $4^{j+1} - 1$ chữ số đầu tiên của số thứ tư có $1 + 4 + \dots + 4^j = \frac{4^{j+1} - 1}{3}$ số một, nên tỉ lệ là $\frac13$. Các số một trong $2 \cdot 4^j - 1$ chữ số đầu tiên cũng chính là các số một ấy, và tỉ lệ là $\frac{4^{j+1} - 1}{3 (2 \cdot 4^j - 1)}$. Tỉ lệ này dần tới $\frac23$. Vậy các trung bình của $f$ không có giới hạn tại điểm này.
:::

Các trung bình vẫn không có giới hạn nếu ta chỉ đổi các chữ số ở các vị trí $10, 10^2, 10^3, \dots$. Vậy các số như số này nhiều không đếm được. Không thể có một định lý đúng tại mỗi điểm, ngay cả với ánh xạ nhân đôi. Ta hỏi về giới hạn tại hầu mọi điểm, hoặc về giới hạn trong $L^2$.

Giới hạn có thể là gì? Giả sử $f$ bị chặn và $A_N f(x) \to f^*(x)$ với hầu mọi $x$. Theo @eq:bkh-average,
$$ A_N f(Tx) - A_N f(x) = \frac{f(T^N x) - f(x)}{N} \to 0 , $$
nên $f^*(Tx) = f^*(x)$: giới hạn là bất biến. Cho $A$ là một tập có $T^{-1}A = A$. Khi đó $1_A \cdot (f \circ T^n) = (1_A f) \circ T^n$, và theo @prop:mps-integral mỗi $A_N f$ có cùng tích phân trên $A$ như $f$. Theo định lý hội tụ bị trội, $\int_A f^* \, d\mu = \int_A f \, d\mu$. Hai tính chất này chỉ để lại một ứng viên.

::: definition def:bkh-invariant-algebra (Các tập bất biến)
**σ-đại số bất biến** của một hệ là $\mathcal{I} = \{ A \in \mathcal{B} : T^{-1}A = A \}$.
:::

Họ này chứa $X$, các phần bù và các hợp đếm được, nên nó là một σ-đại số. Ứng viên cho giới hạn là [[conditional-expectation-sigma-algebra|kỳ vọng có điều kiện]] $\mathbb{E}[f \mid \mathcal{I}]$ trên không gian xác suất $(X, \mathcal{B}, \mu)$. Nhiều hàm chỉ thỏa mãn $f \circ T = f$ hầu khắp nơi. Bổ đề sau nói rằng điều này không tạo ra khác biệt nào.

::: lemma lem:bkh-invariant (Tính bất biến và các tập không)
1. Một hàm đo được $g : X \to \mathbb{C}$ thỏa mãn $g \circ T = g$ tại mỗi điểm khi và chỉ khi nó đo được theo $\mathcal{I}$.
2. Nếu $g \circ T = g$ hầu khắp nơi, thì $g = g^*$ hầu khắp nơi với một hàm đo được theo $\mathcal{I}$ nào đó, ký hiệu $g^*$.
3. Nếu $f$ khả tích, thì $\mathbb{E}[f \circ T \mid \mathcal{I}] = \mathbb{E}[f \mid \mathcal{I}]$ hầu khắp nơi.
4. Hệ là ergodic khi và chỉ khi $\mathbb{E}[f \mid \mathcal{I}] = \int f \, d\mu$ hầu khắp nơi với mỗi $f$ khả tích.
:::

::: proof
1. Nếu $g \circ T = g$, thì $T^{-1}\{ g \in E \} = \{ g \in E \}$ với mỗi tập Borel $E$. Ngược lại, cho $g$ đo được theo $\mathcal{I}$ và $x \in X$. Tập $A = \{ y : g(y) = g(x) \}$ thuộc $\mathcal{I}$ và chứa $x$. Vậy $x \in T^{-1}A$, và $g(Tx) = g(x)$.
2. Lấy phần thực và phần ảo, ta có thể coi $g$ là thực. Đặt $g^*(x) = \limsup_n g(T^n x)$ ở những chỗ giá trị này hữu hạn, và $g^*(x) = 0$ ở những chỗ khác. Khi đó $g^* \circ T = g^*$ tại mỗi điểm. Tập mà trên đó $g \circ T^{n+1} = g \circ T^n$ cho mọi $n \ge 0$ có độ đo $1$, vì $T$ bảo toàn $\mu$. Trên tập này $g^* = g$.
3. Cả hai vế đều đo được theo $\mathcal{I}$. Với $A \in \mathcal{I}$ ta có $\int_A f \circ T \, d\mu = \int (1_A f) \circ T \, d\mu = \int_A f \, d\mu$.
4. Trong một hệ ergodic, $\mathbb{E}[f \mid \mathcal{I}]$ là bất biến, nên nó là hằng hầu khắp nơi theo @thm:mps-ergodic-forms, và tích phân của nó là $\int f \, d\mu$. Ngược lại, nếu $A \in \mathcal{I}$, thì $1_A = \mathbb{E}[1_A \mid \mathcal{I}] = \mu(A)$ hầu khắp nơi. Vậy $\mu(A)$ là $0$ hoặc $1$.
:::

Ánh xạ nhân đôi là ergodic (@prop:mps-doubling). Vậy ứng viên cho tỉ lệ của chữ số $1$ là hằng số $\int f \, dm = \frac12$, còn các số $\frac17$ và @ex:bkh-blocks là các ngoại lệ. Chương này chứng minh điều đó trong ba bước. @sec:bkh-mean chứng minh sự hội tụ trong $L^2$. @sec:bkh-maximal chặn trung bình lớn nhất, và @sec:bkh-pointwise rút ra từ cận này giới hạn tại hầu mọi điểm.

::: check chk:bkh-opening
1. Với $\frac15$, giới hạn của tỉ lệ các chữ số $1$ là gì?
2. Tìm $\mathcal{I}$ cho ánh xạ đồng nhất, và $\mathbb{E}[f \mid \mathcal{I}]$.
3. Cho $T$ là ánh xạ $x \mapsto 1 - x$ trên $[0, 1]$ với $m$. Tìm $\mathbb{E}[f \mid \mathcal{I}]$ cho $f(x) = x^2$.
:::
