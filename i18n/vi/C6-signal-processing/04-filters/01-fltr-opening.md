---
title: "Một bộ lọc phải làm gì"
source: content/C6-signal-processing/04-filters/01-fltr-opening.md
source_hash: "beec688e"
translator: agent
reviewed_by: ""
---

Bản ghi của cuộc gọi có 8000 mẫu mỗi giây. Một âm $f$ Hz có tần số $\omega = \frac{2\pi f}{8000}$, nên giọng nói lấp đầy khoảng từ $0.075\pi$ đến $0.85\pi$. Tiếng ù nằm tại $0.0125\pi$ và $0.025\pi$.

Bộ lọc hiệu $h = (1, -1)$ có độ lợi $\lvert 1 - e^{-i\omega} \rvert = 2 \sin \frac{\omega}{2}$ với $0 \le \omega \le \pi$. Giá trị này là $0.039$ tại 50 Hz, $0.235$ tại 300 Hz và $1.945$ tại 3400 Hz. Tiếng ù đã yếu đi, nhưng các âm thấp của giọng nói cũng trở nên yếu.

Không có bộ lọc nào với hữu hạn hệ số có độ lợi $1$ trên một khoảng và $0$ trên khoảng tiếp theo: độ lợi của nó liên tục. Vì vậy ta đòi hỏi ít hơn.

::: definition def:fltr-specification (Yêu cầu cho một bộ lọc thông thấp)
Cho $0 < \omega_p < \omega_s < \pi$ và $\delta_p, \delta_s > 0$. Một bộ lọc với đáp ứng xung thực $h \in \ell^1$ đáp ứng yêu cầu này nếu
$$ \big\lvert \lvert \hat h(\omega) \rvert - 1 \big\rvert \le \delta_p \ \text{ với } 0 \le \omega \le \omega_p , \qquad \lvert \hat h(\omega) \rvert \le \delta_s \ \text{ với } \omega_s \le \omega \le \pi . $$ {#eq:fltr-specification}
Khoảng $[0, \omega_p]$ là **dải thông**, $[\omega_s, \pi]$ là [dải chắn]{.idx}, và $(\omega_p, \omega_s)$ là [dải chuyển tiếp]{.idx}. Một bộ lọc cho các tần số thấp đi qua và chặn các tần số cao là một **bộ lọc thông thấp**.
:::

Với $h$ thực, độ lợi là hàm chẵn, nên khoảng $[0, \pi]$ nói lên tất cả. Trong dải chuyển tiếp ta không đòi hỏi gì.

Một [bộ lọc thông cao]{.idx} có dải thông ở đầu $\pi$ và dải chắn ở $0$. Một [bộ lọc thông dải]{.idx} có một dải thông nằm giữa hai dải chắn. Bộ lọc cho cuộc điện thoại là một bộ lọc thông cao với dải chắn $[0, 0.025\pi]$ và dải thông $[0.075\pi, \pi]$. Dải chuyển tiếp của nó rộng $0.05\pi$.

::: figure fig:fltr-specification {fig=c6-fltr-specification width=1}
(a) Độ lợi của một bộ lọc thông thấp với 11 hệ số. Nó nằm trong hai miền tô màu: cách $1$ không quá $\delta_p$ trên dải thông, và không quá $\delta_s$ trên dải chắn. (b) Độ lợi của một bộ lọc khác với 11 hệ số. Trong @exr:fltr-read, bạn đọc các dải và các sai số của nó.
:::

Sai số trong dải chắn thường được cho bằng đêxiben. [Độ suy giảm]{.idx} của một bộ lọc là $-20 \log_{10} \delta_s$ với $\delta_s$ nhỏ nhất có thể. Độ suy giảm 40 dB là một thừa số $100$.

Khi một thiết kế xử lý hai dải như nhau, ta gọi $-20 \log_{10} \delta$ là độ suy giảm, trong đó $\delta$ là số lớn hơn trong hai sai số.

::: example ex:fltr-average (Ba phép lấy trung bình và một yêu cầu)
Cho dải thông kết thúc tại $\omega_p = 0.1\pi$ và dải chắn bắt đầu tại $\omega_s = 0.6\pi$. Trung bình của ba mẫu kề nhau có độ lợi $\frac13 \lvert 1 + 2 \cos \omega \rvert$. Trên dải thông, sai số lớn nhất của nó là $\frac23 (1 - \cos 0.1\pi) = 0.033$. Trên dải chắn, độ lợi là $0.127$ tại $0.6\pi$, $0$ tại $\frac{2\pi}{3}$ và $\frac13$ tại $\pi$. Vậy $\delta_s = \frac13$, độ suy giảm chỉ là $9.5$ dB.

Các trọng số $\frac14, \frac12, \frac14$ có độ lợi $\cos^2 \frac{\omega}{2}$. Sai số là $0.024$ trên dải thông và $0.345$ trên dải chắn, tại điểm đầu $0.6\pi$ của nó. Bây giờ, hãy áp dụng trung bình của ba mẫu rồi áp dụng các trọng số này. Các độ lợi nhân với nhau, và năm hệ số $\frac{1}{12} (1, 3, 4, 3, 1)$ cho $\delta_p = 0.056$ và $\delta_s = 0.044$, tức là $27$ dB.
:::

Với một số hệ số cho trước, các sai số có thể nhỏ đến đâu? Ta bắt đầu với bộ lọc không có sai số nào.

::: check chk:fltr-opening
1. Một bản ghi có 44100 mẫu mỗi giây. Âm 1000 Hz ứng với tần số $\omega$ nào?
2. Âm 200 Hz nằm trong dải chuyển tiếp của bộ lọc cho cuộc điện thoại. Yêu cầu nói gì về âm này?
3. Một bộ lọc đáp ứng một yêu cầu với $\delta_s = 0.01$. Bạn áp dụng nó hai lần. Bạn được độ suy giảm nào, và điều gì xảy ra với $\delta_p$?
:::
