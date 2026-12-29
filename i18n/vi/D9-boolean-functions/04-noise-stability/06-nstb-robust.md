---
title: "Gần như không có vòng quẩn"
source: content/D9-boolean-functions/04-noise-stability/06-nstb-robust.md
source_hash: "4064d0f9"
translator: agent
reviewed_by: ""
---

Định lý Arrow đòi hỏi không có vòng quẩn nào. Một người thiết kế quy tắc bỏ phiếu có thể chấp nhận một xác suất nhỏ xuất hiện vòng quẩn. Một quy tắc có ít vòng quẩn có gần một hàm độc tài không? Công thức Kalai cho một câu trả lời đầu tiên: một quy tắc như vậy có gần như toàn bộ trọng lượng ở mức 1.

::: proposition prop:nstb-robust (Ít vòng quẩn buộc trọng lượng nằm ở mức 1) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ quyết định cả ba cặp. Trong mô hình văn hóa vô tư,

1. $\Pr[\text{hợp lý}] \le \frac{7}{9} + \frac{2}{9} W^1[f]$;
2. vậy nếu kết quả là hợp lý với xác suất ít nhất $1 - \varepsilon$, thì $W^1[f] \ge 1 - \frac{9}{2} \varepsilon$;
3. và khi đó, với $\ell(x) = \sum_{i=1}^n \hat{f}(\{i\}) x_i$, ta có $\Pr[f(x) \ne \operatorname{sgn} \ell(x)] \le \frac{9}{2} \varepsilon$.
:::

::: proof
*Phần 1.* Với $k \ne 1$, $(-\frac{1}{3})^k \ge -\frac{1}{27}$: với $k$ chẵn, số này dương, và với $k \ge 3$ lẻ, giá trị tuyệt đối của nó không vượt quá $\frac{1}{27}$. Vậy theo @eq:nstb-stability và đẳng thức Parseval $\sum_k W^k[f] = 1$,
$$ \operatorname{Stab}_{-1/3}[f] \ge -\frac{1}{3} W^1[f] - \frac{1}{27} \big( 1 - W^1[f] \big) . $$
Thay bất đẳng thức này vào @eq:nstb-kalai: $\Pr[\text{hợp lý}] \le \frac{3}{4} + \frac{1}{4} W^1[f] + \frac{1}{36} (1 - W^1[f]) = \frac{7}{9} + \frac{2}{9} W^1[f]$.

*Phần 2.* Theo phần 1, $1 - \varepsilon \le \frac{7}{9} + \frac{2}{9} W^1[f]$. Nhân với $\frac{9}{2}$ rồi trừ đi $\frac{7}{2}$.

*Phần 3.* Nếu $f(x) \ne \operatorname{sgn} \ell(x)$, thì $f(x)$ và $\ell(x)$ nằm ở hai phía của $0$, hoặc $\ell(x) = 0$. Trong mỗi trường hợp, $|f(x) - \ell(x)| \ge 1$. Vậy $\mathbf{1}[f(x) \ne \operatorname{sgn} \ell(x)] \le (f(x) - \ell(x))^2$. Hàm $f - \ell$ có các hệ số của $f$ bên ngoài mức 1, nên theo đẳng thức Parseval, $\mathbb{E}[(f - \ell)^2] = 1 - W^1[f] \le \frac{9}{2} \varepsilon$ theo phần 2.
:::

Vậy một quy tắc có ít vòng quẩn trùng với một hàm ngưỡng tuyến tính (@def:nstb-halfspace), đó là dấu của phần ở mức 1 của nó, trừ trên một tập có xác suất không vượt quá $\frac{9}{2} \varepsilon$. Một chương trình kiểm tra phần 1 với tất cả $256$ hàm Boole trên $3$ bit. Một hàm $f$ như vậy có gần một hàm độc tài hay một hàm phản độc tài không? Có. Chương 6 chứng minh định lý Friedgut-Kalai-Naor: một hàm Boole $f$ với $W^1[f] \ge 1 - \varepsilon$ trùng với $x_i$ hoặc $-x_i$, với một $i$ nào đó, trừ trên một tập có xác suất $O(\varepsilon)$.

Phần 1 cũng chặn các quy tắc đối xử với tất cả những người bỏ phiếu như nhau. Hệ quả tiếp theo so sánh chúng với @cor:nstb-guilbaud.

::: corollary cor:nstb-alike (Các quy tắc đối xử với những người bỏ phiếu như nhau) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Với mỗi $n \ge 1$, cho $f_n \colon \{-1, 1\}^n \to \{-1, 1\}$ có tất cả các hệ số $\hat{f}_n(\{i\})$ bằng nhau, và cho $f_n$ quyết định cả ba cặp. Trong mô hình văn hóa vô tư,
$$ \limsup_{n \to \infty} \Pr[\text{hợp lý}] \le \frac{7}{9} + \frac{4}{9\pi} = 0.91925 \ldots $$
:::

::: proof
Đặt $s_n = x_1 + \dots + x_n$. Tất cả các hệ số ở mức 1 đều bằng $c = \frac{1}{n} \sum_i \hat{f}_n(\{i\})$, nên $W^1[f_n] = n c^2 = \frac{1}{n} (\sum_i \hat{f}_n(\{i\}))^2$. Theo phần 1 của @thm:infl-majority, $|\sum_i \hat{f}_n(\{i\})| \le \mathbb{E}|s_n|$: hãy áp dụng nó cho $f_n$ và cho $-f_n$. Với $n$ lẻ, hàm đa số cho đẳng thức ở đó, vì $\mathrm{Maj}_n(x) \, s_n = |s_n|$. Ngoài ra $\widehat{\mathrm{Maj}_n}(\{i\}) = \operatorname{Inf}_i[\mathrm{Maj}_n]$ theo @prop:infl-monotone, nên $\mathbb{E}|s_n| = \mathbf{I}[\mathrm{Maj}_n]$. Với $n$ chẵn, $x_{n+1}$ có trung bình $0$ và độc lập với $s_n$, nên $\mathbb{E}|s_n| \le \mathbb{E}|s_{n+1}|$ theo @thm:jensen áp dụng cho hàm lồi $t \mapsto |s_n + t|$. Theo phần 3 của @thm:infl-majority, $(\mathbb{E}|s_n|)^2 / n \to \frac{2}{\pi}$ khi $n$ chạy qua các số lẻ. Với $n$ chẵn, $(\mathbb{E}|s_n|)^2 / n \le \frac{n + 1}{n} (\mathbb{E}|s_{n+1}|)^2 / (n + 1)$, và vế phải có cùng giới hạn. Vậy $\limsup_n W^1[f_n] \le \frac{2}{\pi}$, và phần 1 của @prop:nstb-robust cho cận này.
:::

Vậy ở giới hạn, các quy tắc như vậy có thể vượt giá trị $0.91226$ của hàm đa số nhiều nhất là $0.007$. Chương 10 chứng minh một cận chặt hơn dưới một điều kiện khác. Nếu tất cả những người bỏ phiếu đều có độ ảnh hưởng nhỏ, thì xác suất của một kết quả hợp lý không vượt quá $0.91226$ cộng với một sai số nhỏ.

::: check chk:nstb-robust

1. Với $f = \mathrm{Maj}_3$, hãy so sánh $\frac{7}{9} + \frac{2}{9} W^1[f]$ với $\frac{17}{18}$.
2. Một quy tắc cho một vòng quẩn với xác suất $\frac{1}{100}$. Phần 2 nói gì về $W^1[f]$?
3. Vì sao phần 3 không nói rằng $f$ gần một hàm độc tài?
:::
