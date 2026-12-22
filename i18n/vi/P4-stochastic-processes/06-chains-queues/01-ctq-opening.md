---
title: Một trung tâm cuộc gọi
source: content/P4-stochastic-processes/06-chains-queues/01-ctq-opening.md
source_hash: "f43094da"
translator: agent
reviewed_by: ""
---

Các cuộc gọi đến một tổng đài hỗ trợ theo một [[poisson-process|quá trình Poisson]] với cường độ $\lambda = 40$ mỗi giờ. Ba nhân viên trả lời chúng theo thứ tự đến, và một người gọi phải chờ khi mọi nhân viên đều bận. Các thời gian phục vụ độc lập và có phân phối mũ với trung bình $3$ phút, nên một nhân viên phục vụ với tốc độ $\mu = 20$ mỗi giờ. Ta hỏi một người gọi phải chờ thường xuyên đến mức nào.

Các cuộc gọi mang đến $40 \cdot 3 = 120$ phút công việc trong một giờ, và các nhân viên có $180$ phút. Vậy mỗi nhân viên bận trong một tỉ lệ $\frac23$ của thời gian. Một phỏng đoán nhanh coi ba nhân viên như ba đồng xu độc lập, và cho $(\frac23)^3 = \frac{8}{27} \approx 0.30$ là xác suất để cả ba cùng bận.

Một phép mô phỏng cho kết quả khác. Hàm Go `CallCentre` chạy một ngày dài mười giờ, bắt đầu khi chưa có người gọi nào, với hạt giống $1$. Trong ngày này có $415$ cuộc gọi, và $170$ người gọi đã phải chờ, tức là một tỉ lệ $0.410$. Lần chờ lâu nhất kéo dài $6.3$ phút.

Trong $2000$ ngày mô phỏng với hạt giống $2$, tỉ lệ này nằm giữa $0.319$ và $0.556$ ở $90$ phần trăm số ngày ở giữa. Một lần chạy dài $1.5$ triệu phút, với khoảng một triệu cuộc gọi, cho $0.4441$ với hạt giống $3$. Vậy phỏng đoán $0.30$ là sai. Các nhân viên không độc lập: khi một người đang bận, nhiều khả năng là gần đây đã có nhiều cuộc gọi đến.

Gọi $X_t$ là số người gọi tại thời điểm $t$. Khi $X_t = k$, cuộc gọi tiếp theo đến sau một thời gian có phân phối $\operatorname{Exp}(\lambda)$. Trong số $\min(k, 3)$ lần phục vụ đang diễn ra, lần kết thúc sớm nhất đến sau một thời gian có phân phối $\operatorname{Exp}(\mu \min(k, 3))$. Theo [[memoryless|tính không nhớ]], mọi điều khác về quá khứ đều không quan trọng. Vậy $X$ là một xích Markov thời gian liên tục trên tập vô hạn $\{0, 1, 2, \ldots\}$, với các tốc độ chỉ phụ thuộc vào trạng thái. Để tìm ra tỉ lệ $0.444$, ta cần ba điều: xích như vậy được xác định tốt, nó có một phân phối dừng, và các tỉ lệ dài hạn khớp với phân phối này.

A. K. Erlang, người làm việc cho công ty điện thoại Copenhagen, đã hỏi vào năm 1909 các cuộc gọi đến một tổng đài điện thoại theo quy luật nào [@erlang1909]. Công thức cho xác suất phải chờ mang tên ông là @prop:ctq-erlang-c.

::: check chk:ctq-opening
1. Trung bình có bao nhiêu nhân viên đang bận, và vì sao câu trả lời không phụ thuộc vào số nhân viên, miễn là hàng chờ không dài ra mãi?
2. Các cuộc gọi tạm ngừng trong chốc lát, và có hai người gọi đang được phục vụ. Thời gian cho đến khi một trong hai người xong có phân phối gì?
3. Các tốc độ của $X$ thay đổi thế nào khi có thêm một nhân viên thứ tư?
:::
