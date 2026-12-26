---
title: "Hai ước lượng của một tỉ lệ"
source: content/P7-mathematical-statistics/02-decision-theory/01-dcsn-opening.md
source_hash: "59661fb6"
translator: agent
reviewed_by: ""
---

Gọi $X$ là số mặt ngửa trong $n = 10$ lần tung một đồng xu có xác suất ngửa $p$. Trung bình của $X/10$ là $p$, và sai số bình phương trung bình của nó là phương sai $\frac{p(1 - p)}{10}$. Giá trị này là $0$ tại $p = 0$ và $p = 1$, và là $0.025$ tại $p = \frac12$.

Với ước lượng thứ hai, ta thêm vào dữ liệu $\frac12 \sqrt{10} = 1.58$ mặt ngửa và cũng từng ấy mặt sấp, và được $(X + \frac12 \sqrt{10})/(10 + \sqrt{10})$. Sau bảy mặt ngửa, ước lượng thứ nhất là $0.7$ và ước lượng thứ hai là $0.652$. Ước lượng thứ hai có độ chệch. Tổng của bình phương độ chệch và phương sai là
$$ \frac{10 \, p(1 - p) + 10 \, (\frac12 - p)^2}{(10 + \sqrt{10})^2} = \frac{10 \cdot \frac14}{(10 + \sqrt{10})^2} = 0.01443 , $$ {#eq:dcsn-ten-tosses}
vì $p(1 - p) + (\frac12 - p)^2 = \frac14$. Sai số này không phụ thuộc vào $p$. Số $\frac12 \sqrt{10}$ được chọn chính vì điều đó.

Ước lượng thứ nhất có sai số nhỏ hơn khi $p < 0.1749$ và khi $p > 0.8251$, còn ước lượng thứ hai có sai số nhỏ hơn ở giữa hai giá trị này. Việc chọn phụ thuộc vào điều ta biết về $p$ trước thí nghiệm, và vào điều ta lo ngại.

## Ba cách chọn

1. Bỏ các ước lượng mà tại mọi $p$ đều thua cùng một ước lượng khác. Ước lượng $\frac{X + 1}{10}$ là một trong số đó: sai số của nó là sai số của $\frac{X}{10}$ cộng với $0.01$.
2. Lấy trung bình của sai số với các trọng số. Với trọng số đều trên $[0, 1]$, trung bình của $p(1 - p)/10$ là $\frac{1}{60} = 0.0167$, và ước lượng thứ hai có trung bình nhỏ hơn.
3. Xem sai số lớn nhất. Các sai số lớn nhất là $0.025$ và $0.01443$. Trong @sec:dcsn-minimax ta chứng minh rằng không ước lượng nào có sai số lớn nhất dưới $0.01443$, và không ước lượng nào khác đạt giá trị này.

## Một điều bất ngờ với mười trung bình

Mười phòng thí nghiệm đo mười đại lượng $\theta_1, \ldots, \theta_{10}$ không liên quan gì với nhau. Mỗi phòng nhận được một giá trị $X_i$ có phân phối $N(\theta_i, 1)$, và các giá trị độc lập. Lấy $X_i$ làm ước lượng của $\theta_i$. Tổng sai số bình phương $\sum_i (X_i - \theta_i)^2$ có trung bình $10$.

Bây giờ ta nhân cả mười giá trị với thừa số $1 - \frac{8}{X_1^2 + \cdots + X_{10}^2}$, được tạo từ tất cả các giá trị đó. Trung bình của tổng sai số bình phương của mười số này nhỏ hơn $10$, với mọi giá trị của $\theta_1, \ldots, \theta_{10}$. Nếu mọi $\theta_i$ là $0$ thì nó là $2$. Nếu $\sum_i \theta_i^2 = 20$ thì nó là $7.59$. Ta chứng minh điều này trong @sec:dcsn-stein. Với riêng một phòng thí nghiệm, ước lượng mới có thể kém hơn $X_i$.

::: check chk:dcsn-opening
1. Tính sai số bình phương trung bình của ước lượng $(X + 1)/12$ với mười lần tung tại $p = \frac12$ và tại $p = 0$.
2. Trong cách 1, vì sao ta không thể bỏ ước lượng hằng $\frac12$?
3. Với $n = 100$ lần tung, ước lượng thứ hai là $(X + 5)/110$. Sai số bình phương trung bình của nó là bao nhiêu?
:::
