---
title: "Các không điểm trên đường tới hạn"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/03-anrh-hardy.md
source_hash: "336c4868"
translator: agent
reviewed_by: ""
---

Hàm thực $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ trong @eq:gz-hardy-z có cùng môđun với $\zeta$ trên đường tới hạn. Làm thế nào để chứng minh rằng $Z$ đổi dấu vô hạn lần? Ta so sánh hai tích phân.

| $T$ | $\int_T^{2T} Z(t) \, dt$ | $\int_T^{2T} \lvert Z(t) \rvert \, dt$ |
| --- | --- | --- |
| 100 | $-10.43$ | 159.89 |
| 200 | 17.01 | 329.65 |
| 400 | $-22.06$ | 683.31 |

Nếu $Z$ chỉ có một dấu trên $[T, 2T]$, thì hai số trong một hàng có cùng giá trị tuyệt đối. @fig:anrh-hardy cho thấy vì sao chúng khác nhau: phần diện tích phía trên trục và phần phía dưới trục gần như triệt tiêu nhau.

::: figure fig:anrh-hardy {fig=t3-anrh-hardy width=0.95}
Hàm $Z(t)$ với $100 \le t \le 120$. Các diện tích phía trên trục có tổng bằng 22.615, và các diện tích phía dưới trục có tổng bằng 8.924.
:::

::: theorem thm:anrh-hardy (Hardy)
Hàm $\zeta(s)$ có vô hạn không điểm với phần thực $\frac12$. Với mọi $T$ lớn, khoảng $[T, 2T]$ chứa một $t$ mà tại đó $Z(t)$ đổi dấu.
:::

Chứng minh cần một kết quả cho tích phân, tương ứng với @thm:anex-second-derivative.

::: lemma lem:anrh-oscillation (Tích phân của một sóng)
Cho $F$ là một hàm thực thuộc lớp $C^2$ trên $[a, b]$ với $F'' \ge \lambda > 0$, hoặc với $F'' \le -\lambda < 0$. Cho $G \ge 0$ thuộc lớp $C^1$ và không giảm trên $[a, b]$. Khi đó ta có
$$ \Big| \int_a^b G(t) \, e^{iF(t)} \, dt \Big| \le \frac{12 \, G(b)}{\sqrt\lambda} . $$ {#eq:anrh-oscillation}
:::

::: proof
Phép lấy liên hợp đổi dấu của $F$, nên ta giả sử $F'' \ge \lambda$. Khi đó $F'$ tăng. Tập các điểm có $|F'| < \sqrt\lambda$ là một khoảng có độ dài không quá $\frac{2}{\sqrt\lambda}$, và phần đóng góp của nó vào $\int e^{iF}$ không vượt quá số này. Còn lại nhiều nhất hai khoảng, mỗi phía một khoảng, trên đó $|F'| \ge \sqrt\lambda$. Trên một khoảng $[c, d]$ như vậy, ta có
$$ \int_c^d e^{iF} \, dt = \Big[ \frac{e^{iF}}{iF'} \Big]_c^d + \int_c^d \frac{F''}{i(F')^2} \, e^{iF} \, dt , $$
và môđun không vượt quá $\frac{1}{|F'(c)|} + \frac{1}{|F'(d)|} + \big| \frac{1}{F'(c)} - \frac{1}{F'(d)} \big| \le \frac{2}{\sqrt\lambda}$. Tổng cộng, $I(x) = \int_a^x e^{iF} dt$ thỏa mãn $|I(x)| \le \frac{6}{\sqrt\lambda}$ với mọi $x$ trong $[a, b]$. Bây giờ ta có $\int_a^b G e^{iF} dt = G(b) I(b) - \int_a^b G'(x) I(x) \, dx$, và $\int_a^b G' = G(b) - G(a) \le G(b)$.
:::

::: proof (Chứng minh định lý Hardy)
Cho $T \ge 2$. Mọi hằng số đều là hằng số tuyệt đối.

*Bước 1: tích phân của $|Z|$ lớn.* Ta có $\int_T^{2T} |Z| \, dt \ge \big| \int_T^{2T} \zeta(\frac12 + it) \, dt \big|$. Ta dời đường lấy tích phân từ $\sigma = \frac12$ tới $\sigma = 2$. Trên các cạnh nằm ngang, $\zeta(s) = O(T^{1/2})$ theo @thm:anzf-convexity và @prop:anzf-near-one. Trên $\sigma = 2$, mọi số hạng của $\zeta(2 + it) = 1 + \sum_{n \ge 2} n^{-2 - it}$ trừ số hạng đầu đều có tích phân bị chặn, với tổng $O(1)$. Vậy $\int_T^{2T} |Z(t)| \, dt \ge T - O(T^{1/2})$.

*Bước 2: Z là một hàm chỉnh hình.* Với $t > 0$, đặt
$$ \Phi(s) = \exp\Big( -\tfrac12 \big( s - \tfrac12 \big) \log \pi - \tfrac12 \log \Gamma\big( \tfrac{1 - s}{2} \big) + \tfrac12 \log \Gamma\big( \tfrac s2 \big) \Big) $$
với nhánh của $\log \Gamma$ trong @thm:anzf-stirling. Theo @eq:anzf-factor-symmetric, ta có $\Phi(s)^{-2} = X(s)$, thừa số trong $\zeta(s) = X(s) \zeta(1 - s)$. Trên đường tới hạn, hai giá trị của $\log\Gamma$ liên hợp với nhau, và $\Phi(\frac12 + it) = e^{i\vartheta(t)}$. Vậy $\int_T^{2T} Z(t) \, dt$ là tích phân của $\frac1i \Phi(s) \zeta(s)$ từ $\frac12 + iT$ tới $\frac12 + 2iT$.

*Bước 3: dời đường lấy tích phân tới $\sigma = \frac54$.* Theo @prop:anzf-factor-size, ta có $|\Phi(s)| = O(t^{\frac12(\sigma - \frac12)})$ với $\frac12 \le \sigma \le \frac54$. Cùng với $\zeta(s) = O_\varepsilon(t^{\frac12(1 - \sigma) + \varepsilon})$ khi $\sigma \le 1$ và $O(\log t)$ khi $\sigma \ge 1$, các cạnh nằm ngang cho $O_\varepsilon(T^{\frac38 + \varepsilon})$. Trên đường mới, công thức Stirling cho
$$ \Phi\big( \tfrac54 + it \big) = e^{-\pi i/8} \Big( \frac{t}{2\pi} \Big)^{3/8} e^{\frac{it}{2} \log \frac{t}{2\pi e}} \Big( 1 + O\Big( \frac1t \Big) \Big) . $$ {#eq:anrh-phi}
Môđun có được từ @prop:anzf-factor-size, và acgumen từ @thm:anzf-stirling cho $\frac{\sigma + it}{2}$ với $\sigma = \frac54$ và $\sigma = -\frac14$.

*Bước 4: một sóng cho mỗi n.* Sai số trong @eq:anrh-phi đóng góp $O(T^{3/8})$, vì $\zeta(\frac54 + it)$ bị chặn. Ta thay vào $\zeta(\frac54 + it) = \sum n^{-5/4 - it}$, một chuỗi hội tụ đều theo $t$. Số hạng của $n$ bằng $n^{-5/4}$ nhân với một tích phân như trong @lem:anrh-oscillation, với
$$ G(t) = \Big( \frac{t}{2\pi} \Big)^{3/8} , \qquad F(t) = \frac t2 \log \frac{t}{2\pi e} - t \log n , \qquad F''(t) = \frac{1}{2t} \ge \frac{1}{4T} . $$
Vậy nó không vượt quá $12 \, n^{-5/4} (\frac T\pi)^{3/8} \cdot 2 T^{1/2}$. Tổng theo $n$ hội tụ, và ta có
$$ \int_T^{2T} Z(t) \, dt = O(T^{7/8}) . $$ {#eq:anrh-hardy-upper}

*Bước 5: kết luận.* Nếu $Z$ không đổi dấu trong $[T, 2T]$, thì $T - O(T^{1/2}) \le O(T^{7/8})$. Điều này sai với mọi $T$ lớn. Mỗi lần đổi dấu cho một không điểm, và các khoảng $[T, 2T]$, $[4T, 8T]$, $\dots$ cho vô hạn không điểm.
:::

Cùng phương pháp này dùng được cho những khoảng ngắn hơn nhiều (@exr:anrh-hardy-interval).

## Tỉ lệ các không điểm là bao nhiêu?

Gọi $N_0(T)$ là số các không điểm với $\beta_\rho = \frac12$ và $0 < \gamma_\rho \le T$. Ta phát biểu các kết quả sau mà không chứng minh.

| Năm | Kết quả với $T$ lớn | Nguồn |
| --- | --- | --- |
| 1921 | $N_0(T) > KT$ với một $K > 0$ nào đó | Hardy và Littlewood [@hardylittlewood1921] |
| 1942 | $N_0(T) > c \, N(T)$ với một $c > 0$ nào đó | Selberg [@selberg1942] |
| 1974 | $N_0(T) > \frac13 N(T)$ | Levinson [@levinson1974] |
| 1989 | $N_0(T) \ge \frac25 N(T)$ | Conrey [@conrey1989] |
| 2020 | $N_0(T) > \frac{5}{12} N(T)$ | Pratt, Robles, Zaharescu, Zeindler [@prattetal2020] |

Từ Levinson trở đi, các chứng minh nhân $\zeta$ với một đa thức Dirichlet ngắn gần bằng $\frac1\zeta$. Mục sau dùng ý tưởng này cho các không điểm không nằm trên đường tới hạn. Ngay cả tỉ lệ 100 phần trăm cũng không chứng minh được giả thuyết, vì một giới hạn không thấy được từng không điểm riêng lẻ.

::: check chk:anrh-hardy
1. Hãy tính $\int_{100}^{120} |Z(t)| \, dt$ từ @fig:anrh-hardy. Vì sao từ đó suy ra $Z$ có một lần đổi dấu ở đó?
2. Chứng minh dùng việc $Z$ là hàm thực ở chỗ nào?
3. Với những số hạng $n^{-5/4 - it}$ nào, pha $F$ có một điểm với $F'(t) = 0$ trong $[T, 2T]$?
:::
