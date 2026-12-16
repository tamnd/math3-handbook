---
title: "Một khoảng cho một tỉ lệ"
source: content/S22-statistics/09-confidence-intervals/02-cfi-proportion.md
source_hash: "13402c29"
translator: agent
reviewed_by: ""
---

Chương 8 đã trả lời câu hỏi: nếu ta biết $p$, thì $\hat{p}$ rơi vào đâu? Trong thực tế, ta biết $\hat{p}$ và muốn tìm $p$. Một sự kiện đơn giản về khoảng cách biến câu hỏi thứ nhất thành câu hỏi thứ hai.

## Đảo ngược quy tắc

::: proposition prop:cfi-turn (Khoảng cách theo cả hai chiều)
Cho $x$, $p$ và $m \ge 0$ là các số. Khi đó $|x - p| \le m$ khi và chỉ khi $x - m \le p \le x + m$.
:::

::: proof
$|x - p| \le m$ có nghĩa là $-m \le x - p \le m$. Cộng $p$ và trừ $m$ vào bất đẳng thức bên trái: $-m \le x - p$ tương đương với $p \le x + m$. Tương tự, $x - p \le m$ tương đương với $x - m \le p$.
:::

Nói bằng lời: $x$ cách $p$ không quá $m$ khi và chỉ khi $p$ cách $x$ không quá $m$. Khoảng cách theo hai chiều là như nhau.

::: theorem thm:cfi-cover (Khoảng chứa tham số)
Giả sử $\hat{p}$ có phân phối mẫu chuẩn với tâm $p$ và sai số chuẩn $\operatorname{SE}$. Khi đó xác suất để khoảng từ $\hat{p} - 1.96\operatorname{SE}$ đến $\hat{p} + 1.96\operatorname{SE}$ chứa $p$ là 0.95.
:::

::: proof
Theo @prop:cfi-turn với $x = \hat{p}$ và $m = 1.96\operatorname{SE}$, khoảng chứa $p$ khi và chỉ khi $|\hat{p} - p| \le 1.96\operatorname{SE}$. Vậy hai biến cố là cùng một biến cố, và chúng có cùng xác suất. Theo @prop:sdi-95, xác suất này là 0.95.
:::

@fig:cfi-turn minh họa phép chứng minh với $p = 0.4$ và $n = 100$. Một mẫu có $\hat{p}$ nằm trong dải tô màu cho một khoảng với tới $p$. Một mẫu có $\hat{p}$ nằm ngoài dải cho một khoảng trượt khỏi $p$.

::: figure fig:cfi-turn {fig=s22-cfi-turn width=1}
Phân phối mẫu của $\hat{p}$ với $p = 0.4$ và $n = 100$, với 95% ở giữa được tô màu, từ 0.304 đến 0.496. Ba mẫu cho $\hat{p} = 0.35$, 0.45 và 0.53, mỗi mẫu với khoảng $\hat{p} \pm 1.96\operatorname{SE}$. Hai khoảng đầu chứa $p$, còn khoảng thứ ba trượt khỏi nó.
:::

## Khoảng tin cậy

::: definition def:cfi-interval (Khoảng tin cậy)
Một **khoảng tin cậy** cho một tham số là một khoảng được tính từ một mẫu bằng một phương pháp cho ra một khoảng chứa tham số trong một tỉ lệ $C$ đã biết của tất cả các mẫu. Tỉ lệ $C$ là **độ tin cậy** của phương pháp.
:::

Sai số chuẩn trong @thm:cfi-cover chứa $p$ chưa biết. Như ở Mục 1, ta dùng $\hat{p}$ thay cho nó. Điều này cho khoảng mà các cuộc thăm dò dùng.

::: definition def:cfi-proportion-interval (Khoảng cho một tỉ lệ)
Với một mẫu ngẫu nhiên cỡ $n$ có tỉ lệ mẫu $\hat{p}$, khoảng tin cậy 95% cho $p$ là
$$ \hat{p} - 1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}} \quad \text{đến} \quad \hat{p} + 1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}} . $$
:::

Sau thay đổi này, mức tin cậy có còn là 95% không? Bây giờ khoảng có độ dài ngẫu nhiên, nên không áp dụng trực tiếp @thm:cfi-cover được. Ta có thể kiểm tra chính xác bằng phân phối nhị thức. Với $p = 0.4$ và $n = 100$, cộng xác suất của mọi $k$ từ 0 đến 100 mà khoảng của $\hat{p} = \frac{k}{100}$ chứa 0.4. Tổng là khoảng 0.948. Với $p = 0.5$ và $n = 1000$, nó là khoảng 0.946. Vậy mức tin cậy gần 95% khi mẫu có ít nhất 10 lần thành công và 10 lần thất bại, quy tắc của Chương 8.

::: example ex:cfi-park (Công viên)
Trong cuộc thăm dò 1000 cử tri với $\hat{p} = 0.52$, biên sai số vào khoảng 0.031. Khoảng tin cậy 95% cho $p$ là từ $0.52 - 0.031 = 0.489$ đến $0.52 + 0.031 = 0.551$. Vậy sự ủng hộ dành cho công viên có thể dưới một nửa. Cuộc thăm dò không chứng tỏ rằng đa số ủng hộ công viên.
:::

::: example ex:cfi-small-poll (Hai cuộc thăm dò)
Trong @fig:cfi-opening, cuộc thăm dò 400 cử tri có $\hat{p} = 0.55$ và biên $1.96\sqrt{\frac{0.55 \cdot 0.45}{400}} \approx 0.049$. Khoảng của nó là từ 0.501 đến 0.599. Cuộc thăm dò 1500 cử tri có $\hat{p} = 0.51$ và biên 0.025, nên khoảng của nó là từ 0.485 đến 0.535. Cả hai khoảng đều chứa các giá trị từ 0.501 đến 0.535.
:::

::: pitfall
Quy tắc 10 lần thành công và 10 lần thất bại là quan trọng. Với $p = 0.05$ và $n = 20$, khoảng của @def:cfi-proportion-interval chỉ chứa $p$ ở xấp xỉ 64% tất cả các mẫu. Một lý do: một mẫu không có lần thành công nào cho $\hat{p} = 0$ và khoảng từ 0 đến 0, trượt khỏi mọi $p > 0$.
:::

::: check chk:cfi-proportion
1. Một mẫu ngẫu nhiên 500 học sinh cho thấy 60% trong số họ chơi một nhạc cụ. Tìm khoảng tin cậy 95% cho tỉ lệ của tất cả học sinh.
2. Một cuộc thăm dò cho khoảng từ 0.42 đến 0.48. $\hat{p}$ là bao nhiêu, và biên sai số là bao nhiêu?
3. Theo quy tắc 10 lần thành công và 10 lần thất bại, khoảng ở câu 1 có đáng tin không?
:::
