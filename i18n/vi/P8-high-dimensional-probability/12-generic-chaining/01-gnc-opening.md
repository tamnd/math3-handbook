---
title: "Mỗi điểm một lưới riêng"
source: content/P8-high-dimensional-probability/12-generic-chaining/01-gnc-opening.md
source_hash: "4724896b"
translator: agent
reviewed_by: ""
---

Ta xét lại các điểm $t_k = e_k/\sqrt{1 + \log k}$ và quá trình $X_k = \langle g, t_k \rangle$. Theo @prop:chn-gap, kỳ vọng của $\sup_k \lvert X_k \rvert$ không vượt quá $2.1$, còn tích phân entropy là vô hạn. Ta tìm xem phương pháp xâu chuỗi mất mát ở bước nào. Đặt $a_k = \lvert t_k \rvert = 1/\sqrt{1 + \log k}$.

## Lưới có cỡ cho trước

Chương 10 cố định bán kính của một lưới và đếm số điểm của lưới. Bây giờ ta cố định số điểm và đo các khoảng cách. Mức $m$ nhận một tập $T_m$ có nhiều nhất $2^{2^m}$ điểm. Cận hợp trên $2^{2^m}$ mắt xích có độ dài $\delta$ tốn khoảng $\delta \, 2^{m/2}$. Vậy một chuỗi đi qua các điểm gần $t$ nhất có chi phí, sai khác một hằng số, là
$$ \sum_{m \ge 0} 2^{m/2} d(t, T_m) , \qquad d(t, T_m) = \min_{s \in T_m} d(s, t) . $$ {#eq:gnc-one-point}
Trong chứng minh của @thm:chn-dudley, tổng chứa mắt xích dài nhất của mỗi mức. Vậy cận đó có cỡ
$$ \sum_{m \ge 0} \sup_{t} 2^{m/2} d(t, T_m) . $$ {#eq:gnc-sup-inside}
Số này có thể lớn hơn nhiều so với cận trên đúng của @eq:gnc-one-point theo $t$ không?

::: example ex:gnc-first-points ($n$ điểm đầu tiên)
Cho $T_0 = \{t_n\}$. Với $m \ge 1$, cho $T_m$ chứa $t_n$ và $2^{2^m} - 1$ điểm đầu tiên, hoặc chứa mọi điểm nếu có ít điểm hơn.

*Một điểm.* Cho $2 \le k < n$. Nếu $t_k \notin T_m$ thì $k \ge 2^{2^m}$, nên $2^m \le \log_2 k$. Khoảng cách từ $t_k$ đến $T_m$ không vượt quá $\lvert t_k - t_n \rvert \le \sqrt2 \, a_k$. Tổng của $2^{m/2}$ trên mọi $m$ có $2^m \le \log_2 k$ không vượt quá $\frac{\sqrt2}{\sqrt2 - 1} \sqrt{\log_2 k}$. Do đó
$$ \sum_{m \ge 0} 2^{m/2} d(t_k, T_m) \le \frac{2}{\sqrt2 - 1} \cdot \sqrt{\frac{\log k}{\log 2 \, (1 + \log k)}} < 5.8 . $$ {#eq:gnc-first-points}
Với $k = 1$, chỉ còn lại số hạng $m = 0$, và số hạng này không vượt quá $\sqrt2$. Với $k = n$, mọi số hạng bằng $0$. Vậy cận $5.8$ đúng với mọi điểm và mọi $n$.

*Mọi điểm cùng một lúc.* Cho $V_0, V_1, \ldots$ là các tập bất kỳ gồm những điểm này, với $\lvert V_m \rvert \le 2^{2^m}$. Nếu $2^{2^m} < n$ thì có một $k \le 2^{2^m} + 1$ với $t_k \notin V_m$, và khoảng cách từ điểm này đến mỗi điểm khác lớn hơn $a_k$. Vậy số hạng của mức $m$ trong @eq:gnc-sup-inside ít nhất là $2^{m/2} (1 + \log(2^{2^m} + 1))^{-1/2} \ge 0.69$. Số các mức này có cỡ $\log \log n$. Vậy tổng @eq:gnc-sup-inside dần đến $\infty$ theo $n$, với mọi cách chọn các tập.
:::

@fig:gnc-opening cho thấy cả hai tổng. Các mức gần $M$ chiếm phần lớn chi phí của một điểm có $k \approx 2^{2^M}$.

Điểm gần $0$ là cần thiết. Nếu $T_m$ chỉ chứa $2^{2^m}$ điểm đầu tiên thì mỗi điểm trong số này có độ dài ít nhất là khoảng $2^{-m/2}$. Vậy mỗi mức trước $t_k$ tốn ít nhất một hằng số, và tổng của $t_k$ tăng như $\log \log k$.

## Thứ tự của hai bước

Cận hợp đúng với mọi mắt xích của mọi mức cùng một lúc, ngoại trừ một biến cố có xác suất nhỏ. Bên ngoài biến cố ngoại trừ, ta cộng các mắt xích của một điểm $t$. Chỉ sau đó ta mới lấy cận trên đúng theo $t$. Thứ tự này là **phương pháp xâu chuỗi tổng quát**.

Với mỗi tập $T$, bây giờ ta có thể tìm các tập $T_m$ cho cận trên đúng nhỏ nhất của @eq:gnc-one-point. Giá trị này chặn trên $\mathbb{E} \sup_t X_t$, sai khác một hằng số. Với một quá trình Gauss, giá trị này có luôn đúng cỡ không? Năm 1987, Talagrand chứng minh rằng câu trả lời là có.

::: check chk:gnc-opening
1. Với $n = 100$ trong @ex:gnc-first-points, những điểm nào thuộc $T_1$ và những điểm nào thuộc $T_2$?
2. Hãy tính tổng @eq:gnc-one-point của $t_1$ và của $t_4$, với $n = 100$.
:::
