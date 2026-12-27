---
title: "Một đồng xu gần cân đối"
source: content/P7-mathematical-statistics/10-contiguity/01-cgla-opening.md
source_hash: "e483d70c"
translator: agent
reviewed_by: ""
---

Tung một đồng xu $n = 100$ lần. Giả thuyết là mặt ngửa có xác suất $p = \frac12$, còn giả thuyết đối là $p > \frac12$. Ta bác bỏ giả thuyết khi có từ $59$ mặt ngửa trở lên. Kích thước của kiểm định này là $0.0443$. Nếu đồng xu có $p = 0.6$, kiểm định phát hiện điều đó với xác suất $0.6225$. Một kiểm định ngẫu nhiên hóa, cũng bác bỏ với xác suất $0.2551$ khi có $58$ mặt ngửa, thì có kích thước $0.05$ và lực $0.6415$.

Bây giờ ta tung nhiều lần hơn, và luôn dùng kiểm định tốt nhất có kích thước $0.05$ (@thm:hyt-neyman-pearson).

| $n$ | bác bỏ từ | lực tại $p = 0.6$ | lực tại $p = \frac12 + \frac{1}{\sqrt n}$ |
| --- | --- | --- | --- |
| $25$ | $18$ | $0.2591$ | $0.6571$ |
| $100$ | $59$ | $0.6415$ | $0.6415$ |
| $400$ | $217$ | $0.9916$ | $0.6400$ |
| $10000$ | $5083$ | $1.0000$ | $0.6388$ |

Cột thứ ba tiến tới $1$. Ở cột cuối, giả thuyết đối dịch về phía giả thuyết, và lực hầu như không thay đổi. Gọi $S$ là số mặt ngửa. Với $p = \frac12 + \frac{h}{\sqrt n}$, số $(S - \frac n2)/(\frac12 \sqrt n)$ có kỳ vọng $2h$ và phương sai gần $1$. Vậy với $n$ lớn, phân phối của nó gần như là $N(2h, 1)$. Kiểm định bác bỏ nếu số này lớn hơn khoảng $z_{0.05} = 1.6449$. Ta viết $z_\alpha$ cho số thỏa mãn $\Phi(-z_\alpha) = \alpha$. Từ đó ta được giới hạn
$$ \Phi(2h - z_\alpha) , \qquad \Phi(2 - 1.6449) = 0.6388 \ \text{ với } h = 1 . $$
Các đường cong của @fig:cgla-coin chập lại gần nhau nếu ta vẽ chúng theo $h$.

Với đồng xu, ta đã dùng một định lý giới hạn trung tâm cho xác suất $p$ thay đổi theo $n$. Với một thống kê hạng hoặc một ước lượng hợp lý cực đại, ta biết phân phối giới hạn dưới giả thuyết. Từ một phân phối giới hạn đồng thời với tỉ số hợp lý, ta tìm được giới hạn dưới giả thuyết đối di động. Để làm việc này, ta cần ba điều:

1. một điều kiện bảo đảm rằng các xác suất nhỏ vẫn nhỏ khi ta chuyển từ một dãy phân phối sang một dãy khác (Mục 10.2 và 10.3);
2. một công thức cho phân phối giới hạn mới (Mục 10.4);
3. một giới hạn chuẩn cho lôgarit của tỉ số hợp lý, trong mọi mô hình trơn (Mục 10.5 và 10.6).

::: check chk:cgla-opening
1. Tìm giới hạn của lực tại $p = \frac12 + \frac{h}{\sqrt n}$ với $h = 0.5$ và $\alpha = 0.05$.
2. Với $h$ nào thì giới hạn của lực là $\frac12$?
3. Giới hạn của lực tại $p = \frac12 + n^{-1/4}$, và tại $p = \frac12 + \frac1n$, là bao nhiêu?
:::
