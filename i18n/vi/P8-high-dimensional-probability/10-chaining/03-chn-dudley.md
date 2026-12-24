---
title: "Bất đẳng thức Dudley"
source: content/P8-high-dimensional-probability/10-chaining/03-chn-dudley.md
source_hash: "fd3857bc"
translator: agent
reviewed_by: ""
---

Trong **phương pháp xâu chuỗi**, ta đi từ một điểm cố định đến một điểm bất kỳ bằng một chuỗi các mắt xích qua các lưới ngày càng mịn, và dùng cận hợp một lần ở mỗi tỉ lệ. @fig:chn-chain cho thấy một chuỗi như vậy, ở đây với các điểm gần nhất của các lưới.

::: figure fig:chn-chain {fig=p8-chn-chain width=1.0 panels=4}
Một điểm $t$ (dấu chéo) của một tập trong mặt phẳng, và bốn lưới của tập này, có bán kính giảm một nửa sau mỗi hình từ trái sang phải. Chấm lớn là điểm của lưới gần $t$ nhất, và đường tròn có bán kính của lưới. Đường gấp khúc nối các điểm này của mọi lưới cho đến lưới đang xét.
:::

::: theorem thm:chn-dudley (Bất đẳng thức Dudley) {lean="none: Mathlib không có cận theo entropy cho một quá trình; liên kết đang được dự định"}
Cho $(X_t)_{t \in T}$ là một quá trình quy tâm có gia số dưới Gauss đối với $d$ với hằng số $K$. Khi đó
$$ \mathbb{E} \sup_{t \in T} X_t \le 8 K \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon \le 8 K \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$ {#eq:chn-dudley}
Nếu @eq:chn-exponential đúng thì có thể thay $8K$ bằng $4 \sqrt2$.
:::

Bất đẳng thức này được gọi là **bất đẳng thức Dudley**, và tích phân trên $(0, \infty)$ là **tích phân entropy**, vì $\log N(T, d, \varepsilon)$ được gọi là entropy mêtric của $T$. Với $\varepsilon > \Delta(T)$, một điểm đã là một lưới, nên hàm dưới dấu tích phân bằng $0$. Chỉ các $\varepsilon$ nhỏ mới có thể làm cho tích phân là vô hạn. @fig:chn-integral vẽ tích phân này cho chuyển động Brown.

::: figure fig:chn-integral {fig=p8-chn-integral width=1.0 panels=2}
Hàm $\sqrt{\log N(\varepsilon)}$ của $[0, 1]$ với khoảng cách $\sqrt{\lvert s - t \rvert}$. (a) Tích phân entropy là diện tích ở dưới đường bậc thang. (b) Tổng $\sum_{k \ge 1} 2^{-k} \sqrt{\log N(2^{-k})}$ bằng hai lần diện tích của các hình chữ nhật xám, và các hình chữ nhật này nằm dưới đường bậc thang. Phần gần $\varepsilon = 0$ không được vẽ, và (b) cho thấy bốn hình chữ nhật đầu tiên.
:::

Ý tưởng của chứng minh là một phép đếm. Mỗi điểm của lưới thứ $k$ được gán một điểm cha cố định trong lưới thứ $k - 1$. Vậy số mắt xích chỉ bằng số điểm của lưới thứ $k$, và độ dài của các mắt xích khoảng $2^{-k} \Delta(T)$.

::: proof
Đặt $\Delta = \Delta(T)$. Nếu $\Delta = 0$ thì hai biến $X_t$ bất kỳ bằng nhau hầu chắc chắn. Vậy giá trị lớn nhất trên mỗi tập hữu hạn có kỳ vọng $0$, và cả hai vế bằng $0$. Nếu tích phân thứ nhất là vô hạn thì không cần chứng minh gì. Vậy cho $0 < \Delta < \infty$, hoặc $\Delta = \infty$ với một tích phân hữu hạn. Trường hợp thứ hai không thể xảy ra: nếu tích phân hữu hạn thì $N(T, d, \varepsilon)$ hữu hạn với một $\varepsilon > 0$ nào đó, và khi đó $T$ bị chặn.

*Các lưới.* Đặt $\varepsilon_k = 2^{-k} \Delta$ và $N_k = N(T, d, \varepsilon_k)$ với $k \ge 1$. Các số này hữu hạn, vì tích phân hữu hạn. Cho $T_k \subseteq T$ là một lưới có $N_k$ điểm: mỗi $t \in T$ có khoảng cách nhỏ hơn $\varepsilon_k$ đến một điểm của $T_k$. Cho $T_0 = \{t_0\}$ với một $t_0 \in T$ bất kỳ. Mỗi $t \in T$ có khoảng cách đến $t_0$ không vượt quá $\varepsilon_0 = \Delta$. Với $k \ge 1$, ta chọn cho mỗi $s \in T_k$ một điểm cha $\pi_k(s) \in T_{k-1}$ với $d(s, \pi_k(s)) \le \varepsilon_{k-1}$.

*Chuỗi.* Cho $F \subseteq T$ hữu hạn và $m \ge 1$. Với $t \in F$, chọn $t_m \in T_m$ có $d(t, t_m) < \varepsilon_m$, và đặt $t_{k-1} = \pi_k(t_k)$ với $k = m, \ldots, 1$. Chuỗi kết thúc tại $t_0$, và
$$ X_t - X_{t_0} = ( X_t - X_{t_m} ) + \sum_{k=1}^m ( X_{t_k} - X_{t_{k-1}} ) \le \max_{s \in F} ( X_s - X_{s_m} ) + \sum_{k=1}^m \max_{s \in T_k} ( X_s - X_{\pi_k(s)} ) . $$
Vế phải không phụ thuộc vào $t$. Lấy giá trị lớn nhất theo $t \in F$, rồi lấy kỳ vọng. Vì $\mathbb{E} X_{t_0} = 0$, @eq:chn-links cho
$$ \mathbb{E} \max_{t \in F} X_t \le 2 K \varepsilon_m \sqrt{\log \lvert F \rvert} + \sum_{k=1}^m 2 K \varepsilon_{k-1} \sqrt{\log N_k} . $$ {#eq:chn-chain-sum}
Cho $m \to \infty$ với $F$ cố định. Số hạng thứ nhất tiến tới $0$. Vì $\varepsilon_{k-1} = 2 \varepsilon_k$, lấy cận trên đúng theo $F$, ta được
$$ \mathbb{E} \sup_{t \in T} X_t \le 4 K \sum_{k=1}^\infty 2^{-k} \Delta \sqrt{\log N(T, d, 2^{-k} \Delta)} . $$ {#eq:chn-dudley-sum}

*Từ tổng đến tích phân.* Ta có $\varepsilon_k = 2 (\varepsilon_k - \varepsilon_{k+1})$, và $N(T, d, \varepsilon) \ge N_k$ với $\varepsilon \le \varepsilon_k$. Vậy
$$ \varepsilon_k \sqrt{\log N_k} \le 2 \int_{\varepsilon_{k+1}}^{\varepsilon_k} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$
Các khoảng với $k \ge 1$ lấp đầy $(0, \Delta/2]$, và lấy tổng theo $k$, ta được @eq:chn-dudley. Với giả thiết @eq:chn-exponential, nhân tử $2K$ trong @eq:chn-chain-sum là $\sqrt2$, và nhân tử cuối cùng là $4 \sqrt 2$.
:::

Tổng @eq:chn-dudley-sum có cùng cỡ với tích phân (@exr:chn-sum-integral). Với một tập hữu hạn, ta có thể dừng lại khi $\varepsilon_m$ nhỏ hơn khoảng cách dương nhỏ nhất: khi đó $d(s, s_m) = 0$, và số hạng thứ nhất của @eq:chn-chain-sum bằng $0$. @fig:chn-levels cho thấy mọi mắt xích của một tập hữu hạn.

::: figure fig:chn-levels {fig=p8-chn-levels width=1.0 panels=3}
Mọi mắt xích của $200$ điểm trong mặt phẳng. Mỗi điểm của lưới thứ $k$ (các chấm) được nối với điểm cha trong lưới thứ $k - 1$, với $k = 1, 2, 3$. Số mắt xích tăng và độ dài của chúng giảm.
:::

::: example ex:chn-brownian (Chuyển động Brown trên $[0, 1]$)
Với $d(s, t) = \sqrt{\lvert s - t \rvert}$, một hình cầu mở bán kính $\varepsilon$ là một khoảng có độ dài $2 \varepsilon^2$ quanh tâm, không chứa hai đầu mút. Vậy $N$ hình cầu phủ được $[0, 1]$ khi và chỉ khi $2 N \varepsilon^2 > 1$, và
$$ N([0, 1], d, \varepsilon) = \Big\lfloor \frac{1}{2 \varepsilon^2} \Big\rfloor + 1 . $$ {#eq:chn-line-cover}
Khi $\varepsilon \to 0$, số này có cỡ $\varepsilon^{-2}$, và lôgarit của số này tăng chậm đến mức tích phân hữu hạn: $\int_0^{1/2} \sqrt{\log N} \, d\varepsilon = 0.794$ và $\int_0^\infty \sqrt{\log N} \, d\varepsilon = 0.966$. Với nhân tử $4\sqrt2$, ta được $\mathbb{E} \max_{t \le 1} B_t \le 4.49$. Giá trị thật là $0.798$.
:::

::: example ex:chn-sphere (Mặt cầu)
Mặt cầu đơn vị của $\mathbb{R}^n$ có đường kính $2$, và $N(S^{n-1}, \varepsilon) \le (1 + 2/\varepsilon)^n$ theo @prop:rmn-volume. Với $X_t = \langle g, t \rangle$ hoặc $X_t = \sum_i \varepsilon_i t_i$, định lý cho
$$ \mathbb{E} \sup_{t \in S^{n-1}} X_t \le 4 \sqrt2 \, \sqrt n \int_0^1 \sqrt{\log(1 + 2/\varepsilon)} \, d\varepsilon = 7.65 \sqrt n . $$
Với các dấu ngẫu nhiên, cận trên đúng có giá trị chính xác là $\lvert (\varepsilon_1, \ldots, \varepsilon_n) \rvert = \sqrt n$, còn với vectơ Gauss, kỳ vọng của cận trên đúng nằm giữa $\sqrt{n - 1}$ và $\sqrt n$. Vậy cỡ của cận là đúng với mọi số chiều.

Tập $S^{n-1} \times S^{m-1}$ của quá trình thứ tư trong @ex:chn-processes có đường kính $4$, và có thể phủ tập này bằng nhiều nhất $(1 + 4/\varepsilon)^{m + n}$ hình cầu bán kính $\varepsilon$. Vậy $\mathbb{E} \lVert A \rVert \le C K \sqrt{m + n}$.
:::

Chứng minh dùng cùng một bán kính $\varepsilon_k$ ở mọi phần của tập. Với một số tập, phần mất đi lớn hơn một nhân tử hằng số (@prop:chn-gap).

::: check chk:chn-dudley
1. Cho $T$ là một tập hữu hạn có $M \ge 2$ điểm, và mọi khoảng cách bằng $1$. Hãy tính tích phân entropy.
2. Bước nào của chứng minh dùng giả thiết $\mathbb{E} X_t = 0$?
3. Cho $X_t = g_t/\sqrt2$ với $t \in \mathbb{N}$, trong đó các $g_t$ là các biến Gauss chuẩn tắc độc lập. Hãy tìm mêtric chính tắc, tích phân entropy và $\mathbb{E} \sup_t X_t$.
:::
