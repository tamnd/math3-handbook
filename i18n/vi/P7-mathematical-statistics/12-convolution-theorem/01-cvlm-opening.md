---
title: "Một ước lượng có vẻ quá tốt"
source: content/P7-mathematical-statistics/12-convolution-theorem/01-cvlm-opening.md
source_hash: "cc19596f"
translator: agent
reviewed_by: ""
---

Với $n$ lớn, trung bình của một mẫu chuẩn có phải là ước lượng tốt nhất của $\theta$ không? Câu hỏi này cần được đặt ra một cách cẩn thận.

## Ước lượng Hodges

Cho $X_1, \ldots, X_n$ độc lập và có phân phối $N(\theta, 1)$. **Ước lượng Hodges** đổi trung bình mẫu $\bar X$ thành $0$ nếu trung bình này nhỏ:
$$ T_n = \begin{cases} \bar X & \text{nếu } \lvert \bar X \rvert \ge n^{-1/4} , \\ 0 & \text{nếu } \lvert \bar X \rvert < n^{-1/4} . \end{cases} $$ {#eq:cvlm-hodges}

Biến $\sqrt n \, (\bar X - \theta)$ có phân phối $N(0, 1)$. Vậy ngưỡng $n^{-1/4}$ lớn hơn nhiều so với sai số thông thường.

- Nếu $\theta = 0$, thì $\lvert \bar X \rvert < n^{-1/4}$ có nghĩa là $\lvert \sqrt n \bar X \rvert < n^{1/4}$. Xác suất của biến cố này tiến tới $1$, nên $\sqrt n \, T_n \to 0$ theo xác suất.
- Nếu $\theta \ne 0$, thì xác suất của $\lvert \bar X \rvert < n^{-1/4}$ tiến tới $0$. Vậy $\sqrt n \, (T_n - \theta) \Rightarrow N(0, 1)$, như đối với trung bình mẫu.

Tại $\theta = 0$, phân phối giới hạn là khối lượng $1$ tại điểm $0$. Cho $\theta$ là một tham số với thông tin $I(\theta)$. Một **ước lượng siêu hiệu quả** (superefficient estimator) tại $\theta_0$ là một ước lượng sao cho dưới $\theta_0$, biến $\sqrt n \, (T_n - \theta_0)$ có một phân phối giới hạn với kỳ vọng của bình phương nhỏ hơn $I(\theta_0)^{-1}$. Số $I(\theta_0)^{-1}$ là phương sai trong phân phối giới hạn của [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] dưới các điều kiện của Chương 5. Ở đây $I(\theta) = 1$, và $T_n$ siêu hiệu quả tại $0$.

Vậy khẳng định sau là sai: “nếu $\sqrt n \, (T_n - \theta)$ có một phân phối giới hạn chuẩn với mỗi $\theta$, thì phương sai của phân phối đó ít nhất bằng $I(\theta)^{-1}$ với mỗi $\theta$”.

## Cái giá

Bây giờ ta cố định $n$ và xét mọi $\theta$. Trung bình mẫu có $n E_\theta (\bar X - \theta)^2 = 1$ ở mọi nơi. Với $T_n$, số này có một công thức chính xác (@prop:cvlm-hodges), và @fig:cvlm-hodges minh họa nó. Số này nhỏ tại $0$ và lớn ở gần ngưỡng:

| $n$ | ngưỡng $n^{-1/4}$ | $n E T_n^2$ tại $\theta = 0$ | giá trị lớn nhất của $n E_\theta (T_n - \theta)^2$ | tại $\theta =$ |
| --- | --- | --- | --- | --- |
| $100$ | $0.316$ | $0.0186$ | $5.58$ | $0.297$ |
| $400$ | $0.224$ | $0.0002$ | $11.4$ | $0.199$ |
| $10000$ | $0.100$ | $0.0000$ | $68.9$ | $0.088$ |
| $1000000$ | $0.032$ | $0.0000$ | $858$ | $0.030$ |

Nếu $\theta$ nhỏ hơn ngưỡng một chút, thì ước lượng này thường bằng $0$, và khi đó nó lệch khỏi $\theta$ gần $n^{-1/4}$. Chỗ xấu này dời về $0$ khi $n$ tăng. Một giới hạn với $\theta$ cố định không cho thấy điều đó.

## Hai cách đặt câu hỏi

Một định lý nói rằng “không gì tốt hơn trung bình mẫu” phải so sánh các ước lượng đồng thời tại mọi tham số $\theta_0 + h/\sqrt n$. Có hai cách:

- *Cấm hiện tượng này.* Ta chỉ chấp nhận những ước lượng mà sai số đã nhân với $\sqrt n$ có cùng một phân phối giới hạn với mọi $h$. Ước lượng Hodges không thuộc loại này. Định lý tích chập cho biết dạng của mọi phân phối giới hạn.
- *Xét trường hợp xấu nhất.* Ta chấp nhận mọi ước lượng và xét rủi ro lớn nhất trên nhiều giá trị $h$. Định lý minimax tiệm cận địa phương chặn dưới rủi ro này.

@fig:cvlm-chain cho thấy con đường dẫn đến hai định lý.

::: figure fig:cvlm-chain {fig=p7-cvlm-chain width=0.95}
Các chứng minh của hai định lý chính, tức là hai ô có khung đậm. Một mũi tên có nghĩa là chứng minh của kết quả thứ hai dùng kết quả thứ nhất. Các số là số của các mục. Các kết quả của Chương 10 được tô màu.
:::

::: check chk:cvlm-opening
1. Với $n = 100$, trung bình mẫu là $0.31$. Khi đó $T_n$ bằng bao nhiêu? Còn khi $\bar X = 0.32$ thì sao?
2. Đổi ngưỡng thành $n^{-1/2}$. Khi đó có phải $\sqrt n \, T_n \to 0$ theo xác suất tại $\theta = 0$ không?
3. Một ước lượng luôn cho giá trị $5$ có siêu hiệu quả tại một $\theta$ nào đó không?
:::
