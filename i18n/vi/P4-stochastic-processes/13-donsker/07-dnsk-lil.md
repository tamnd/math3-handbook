---
title: "Luật lôgarit lặp"
source: content/P4-stochastic-processes/13-donsker/07-dnsk-lil.md
source_hash: "a60e40f0"
translator: agent
reviewed_by: ""
---

Nếu ta theo dõi một bước ngẫu nhiên mãi mãi, nó đi xa $0$ đến đâu? Định lý giới hạn trung tâm nói rằng $S_n / \sqrt n$ có cỡ $\sigma$ tại một $n$ lớn cố định. Nhưng xét trên mọi $n$, hầu chắc chắn tỉ số này không bị chặn, vì ngày càng có nhiều cơ hội gần như độc lập để nó lớn. Đặt
$$ \psi(t) = \sqrt{2 t \log \log t} , \qquad t > e . $$ {#eq:dnsk-psi}
Theo @thm:bpth-lil, đây là cỡ đúng cho một chuyển động Brown. Phép nhúng chuyển kết quả này sang các bước ngẫu nhiên. Đó là khẳng định @prop:slaw-lil, đã được phát biểu ở đó mà không có chứng minh.

::: theorem thm:dnsk-hartman-wintner (Luật lôgarit lặp, Hartman và Wintner) {lean="none: chứng minh dựa vào phép nhúng Skorokhod và luật lôgarit lặp cho chuyển động Brown, mà Lean chưa có"}
Cho $\xi_1, \xi_2, \ldots$ là các biến độc lập cùng phân phối với trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$, và đặt $S_n = \xi_1 + \cdots + \xi_n$. Khi đó hầu chắc chắn
$$ \limsup_{n \to \infty} \frac{S_n}{\sigma \, \psi(n)} = 1 \qquad \text{và} \qquad \liminf_{n \to \infty} \frac{S_n}{\sigma \, \psi(n)} = -1 . $$
:::

::: proof
Cho $\sigma = 1$. Giới hạn trên và giới hạn dưới là các hàm Borel của dãy $(S_n)$. Vậy xác suất của khẳng định chỉ phụ thuộc vào phân phối của bước ngẫu nhiên, và ta có thể lấy bước ngẫu nhiên $S_n = B_{\tau_n}$ của @thm:dnsk-skorokhod-embedding.

*Quỹ đạo di chuyển ít giữa $t / q$ và $tq$.* Cho $0 < \varepsilon \le 1$ và $q = 1 + \varepsilon$. Ta chứng minh rằng hầu chắc chắn
$$ \limsup_{t \to \infty} \ \sup_{t/q \le s \le tq} \frac{\lvert B_s - B_t \rvert}{\psi(t)} \le 8 \sqrt\varepsilon . $$ {#eq:dnsk-short-moves}
Nếu $q^j \le t \le q^{j+1}$, thì tất cả các $s$ này đều nằm trong $I_j = [q^{j-1}, q^{j+2}]$. Khoảng này có độ dài $\ell = q^{j-1} (q^3 - 1) \le 7 \varepsilon q^{j-1}$. Ta dùng @cor:ctm-maximum cho $B$ và $-B$, cùng với $\mathbb{P}(Z \ge x) \le \frac12 e^{-x^2/2}$ khi $x \ge 0$ và $Z \sim N(0, 1)$. Điều này cho
$$ \mathbb{P}\big(\max_{u \in I_j} \lvert B_u - B_{q^{j-1}} \rvert \ge \lambda\big) \le 4 \, \mathbb{P}(B_\ell \ge \lambda) \le 2 e^{-\lambda^2 / (2 \ell)} . $$
Với $\lambda = 2 \sqrt{\ell \log j}$, cận này là $2 j^{-2}$. Theo bổ đề Borel-Cantelli (@thm:borel-cantelli-first), hầu chắc chắn cực đại nhỏ hơn $\lambda$ với mọi $j$ đủ lớn. Khi đó $\lvert B_s - B_t \rvert \le 2 \lambda \le 4 \sqrt{7 \varepsilon q^{j-1} \log j}$ với các $s$ và $t$ này. Mặt khác, $\psi(t)^2 \ge 2 q^j \log \log q^j$, và $\log \log q^j = \log j + \log \log q$. Vậy giới hạn trên của tỉ số không vượt quá $4 \sqrt{7 \varepsilon / (2q)} \le \sqrt{56 \varepsilon} \le 8 \sqrt\varepsilon$.

*Bước ngẫu nhiên và quỹ đạo có cùng cỡ.* Theo luật mạnh, $\frac{\tau_n}{n} \to 1$ hầu chắc chắn. Vậy với mỗi $\varepsilon$ và mọi $n$ đủ lớn, ta có $n/q \le \tau_n \le nq$. Theo @eq:dnsk-short-moves, giới hạn trên của $\lvert B_{\tau_n} - B_n \rvert / \psi(n)$ không vượt quá $8 \sqrt\varepsilon$. Cho $\varepsilon$ chạy qua $1, \frac12, \frac13, \ldots$. Khi đó hầu chắc chắn
$$ \frac{S_n - B_n}{\psi(n)} \to 0 . $$ {#eq:dnsk-strong-approximation}

*Từ mọi thời điểm sang các số nguyên.* Còn phải chứng minh khẳng định cho $B_n$. Theo @thm:bpth-lil, giới hạn trên của $B_n / \psi(n)$ không vượt quá $1$. Cũng theo định lý đó, có các thời điểm $t_i \to \infty$ với $B_{t_i} / \psi(t_i) \to 1$. Đặt $n_i = \lfloor t_i \rfloor$. Theo @eq:dnsk-short-moves, áp dụng với mỗi $\varepsilon$, ta có $\lvert B_{n_i} - B_{t_i} \rvert / \psi(t_i) \to 0$. Ngoài ra $\psi(n_i) / \psi(t_i) \to 1$. Vậy $B_{n_i} / \psi(n_i) \to 1$, và giới hạn trên bằng $1$. Giới hạn dưới được suy ra theo cùng cách.
:::

Định lý này là chặt theo nghĩa sau. Hầu chắc chắn, trung bình của $n$ bước đầu tiên thỏa mãn
$$ \Big\lvert \frac{S_n}{n} \Big\rvert \le (1 + \varepsilon) \, \sigma \sqrt{\frac{2 \log \log n}{n}} \qquad \text{với mọi giá trị đủ lớn của } n , $$
và khi thay $1 + \varepsilon$ bằng $1 - \varepsilon$, điều này sai với vô hạn giá trị $n$, với mỗi $\varepsilon \in (0, 1)$.

::: pitfall pit:dnsk-lil (Hai giới hạn khác nhau)
Tại một $n$ lớn cố định, tỉ số $S_n / (\sigma \psi(n))$ gần $0$ với xác suất cao. Nó tiến tới $0$ theo xác suất, vì $S_n / (\sigma \sqrt n)$ có một phân phối giới hạn và $\log \log n \to \infty$. Hầu chắc chắn nó không tiến tới $0$. Cả hai điều đều đúng. Những thời điểm mà tỉ số gần $1$ tồn tại hầu chắc chắn, nhưng chúng hiếm.
:::

## Tại sao mô phỏng không cho thấy điều này

Hàm $\log \log n$ tăng cực kỳ chậm. Tại $n = 10^6$ cận $\psi(n) / \sqrt n$ là $2.29$, và tại $n = 10^{100}$ nó là $3.30$. Với một biến chuẩn tắc $Z$, các xác suất $\mathbb{P}(\lvert Z \rvert > 2.29)$ và $\mathbb{P}(\lvert Z \rvert > 3.30)$ là $0.022$ và $0.00097$. Vậy tại thời điểm cố định $n = 10^6$, bước ngẫu nhiên nằm ngoài các cận với xác suất khoảng $2$ phần trăm. Một bước ngẫu nhiên gồm $10^7$ bước chỉ đi qua $16$ khoảng dạng $[e^j, e^{j+1}]$. Vì thế chỉ có một vài cơ hội gần như độc lập để $S_n / \sqrt n$ lớn.

@fig:dnsk-lil cho thấy điều này với các bước ngẫu nhiên mô phỏng. Nó minh họa cỡ của $S_n$. Nó không phải là bằng chứng cho giới hạn $1$: một hằng số khác trong cận trông cũng sẽ phù hợp như vậy.

::: figure fig:dnsk-lil {fig=p4-dnsk-lil width=1.0 panels=2}
Các bước ngẫu nhiên mô phỏng gồm $10^7$ bước $\pm 1$ từ hạt giống numpy $21$, trên thang lôgarit với $n \ge 10$. (a) Tỉ số $S_n / \sqrt n$ của bốn bước ngẫu nhiên, với $\pm \psi(n) / \sqrt n$ vẽ bằng nét đứt. (b) Giá trị lớn nhất của $S_m / \psi(m)$ trên $n \le m \le 10^7$ của cùng các bước ngẫu nhiên đó. Nó nói rất ít về giới hạn $1$ khi $n \to \infty$, vì nó dừng ở $10^7$. Trong (a), mỗi cột hẹp của hình chỉ cho thấy giá trị nhỏ nhất và giá trị lớn nhất trong cột đó.
:::

::: check chk:dnsk-lil
1. Hầu chắc chắn, các giới hạn trên của $\lvert S_n \rvert / (\sigma \psi(n))$ và của $S_n / \sqrt n$ là gì?
2. Tại sao sự hội tụ $\frac{\tau_n}{n} \to 1$ theo xác suất là chưa đủ cho chứng minh?
3. Từ @thm:dnsk-donsker có suy ra được định lý này không?
:::
