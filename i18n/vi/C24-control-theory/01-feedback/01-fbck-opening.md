---
title: Một cây chổi dựng trên bàn tay
source: content/C24-control-theory/01-feedback/01-fbck-opening.md
source_hash: "abdb59de"
translator: agent
reviewed_by: ""
---

Hãy dựng một cây chổi dài $\ell = 1$ m trên bàn tay. Coi khối lượng của nó là một điểm ở đầu trên, và gọi $\theta$ là góc của nó so với phương thẳng đứng. Khi bàn tay đứng yên và $\theta$ nhỏ, góc này tuân theo
$$ \theta'' = \lambda^2 \theta , \qquad \lambda = \sqrt{g / \ell} , \quad g = 9.81 \text{ m/s}^2 . $$ {#eq:fbck-broom}
Ở đây $\lambda = 3.132$ trên giây. Từ $\theta(0) = \theta_0$ và $\theta'(0) = 0$, nghiệm là $\theta(t) = \theta_0 \cosh \lambda t$. Khi cây chổi đã bắt đầu đổ, $\cosh \lambda t$ gần bằng $\frac12 e^{\lambda t}$, nên cứ sau mỗi $1 / \lambda = 0.319$ s góc lại được nhân với $e$.

## Một sai số lớn nhanh đến đâu

Một sai số $\theta_0 = 0.001$ rad, tức là một milimét ở đầu trên, đạt tới $1$ rad khi $\cosh \lambda t = 1000$, tức là tại
$$ t = \frac{\operatorname{arccosh} 1000}{\lambda} = \frac{7.601}{3.132} \text{ s} = 2.43 \text{ s} . $$
Với một cây bút chì dài $\ell = 0.15$ m ta được $\lambda = 8.087$ trên giây và $t = 0.94$ s. Một cây que ngắn đổ nhanh hơn, nên giữ nó khó hơn. @fig:fbck-broom vẽ cả hai góc theo thang lôgarit. Trên đó $\ln \theta$ sớm đi theo một đường thẳng có hệ số góc $\lambda$.

::: figure fig:fbck-broom {fig=c24-fbck-broom}
Góc $\theta(t) = 0.001 \cosh \lambda t$ của một cây chổi dài $1$ m và của một cây bút chì dài $0.15$ m, khi bàn tay đứng yên, theo thang lôgarit. Bút chì đạt tới $1$ rad tại $0.94$ s và cây chổi tại $2.43$ s.
:::

Góc $1$ rad nằm ngoài phạm vi áp dụng của @eq:fbck-broom. Con lắc đầy đủ $\theta'' = \lambda^2 \sin \theta$ đổ chậm hơn một chút, nhưng một nghiệm số cho $2.434$ s và $0.943$ s, cùng các thời gian đó đến hai chữ số thập phân.

## Vì sao một kế hoạch lập sẵn thất bại

Cho bàn tay chuyển động sang ngang với gia tốc $a(t)$. Với các góc nhỏ, cây chổi khi đó tuân theo $\theta'' = \lambda^2 \theta - a / \ell$. Giả sử ta tính sẵn một chuyển động $a(t)$ cho điểm xuất phát $\theta_0$ mà ta tin là đúng. Nếu điểm xuất phát thật là $\theta_0 + \delta$, thì hiệu $e$ của hai góc thỏa $e'' = \lambda^2 e$, bất kể $a$ là gì. Vậy $e(t) = \delta \cosh \lambda t$, và sau $2.43$ s một sai số $\delta = 0.001$ rad trong điều ta tin đã lớn tới $1$ rad. Không kế hoạch nào bỏ qua cây chổi trong lúc chuyển động có thể giữ được nó.

Một đứa trẻ giữ được cây chổi vì nó nhìn vào cây chổi. Cho bàn tay dùng góc và tốc độ thay đổi của góc, với $a = \ell ((\lambda^2 + 4) \theta + 4 \theta')$. Khi đó
$$ \theta'' + 4 \theta' + 4 \theta = 0 , $$
với nghiệm kép $-2$ của đa thức đặc trưng, và $\theta(t) = \theta_0 (1 + 2 t) e^{-2 t}$ khi $\theta'(0) = 0$. Bây giờ cùng sai số $\delta$ đó giảm như $(1 + 2t) e^{-2t}$, với mọi điểm xuất phát. Đây là phản hồi: điều khiển là một hàm của trạng thái mà ta đo.

Tốc độ thay đổi của góc là cần thiết. Chỉ với số hạng $a = \ell (\lambda^2 + 4) \theta$, ta được $\theta'' = -4 \theta$ và $\theta(t) = \theta_0 \cos 2 t$. Cây chổi dao động mãi và không bao giờ dừng lại, và mỗi nhiễu tác động lại cộng thêm vào dao động. Với $a = \ell k \theta$ và $k < \lambda^2$, đa thức đặc trưng có nghiệm dương $\sqrt{\lambda^2 - k}$, và cây chổi đổ.

Chương này hỏi việc nhìn đem lại điều gì, và nhìn bao nhiêu thì đủ. Mục 1.2 làm cho các từ “hệ”, “điều khiển” và “nghiệm” chính xác, và Mục 1.3 chỉ ra điểm cuối của một chuyển động phụ thuộc vào điều khiển thế nào. Mục 1.4 và 1.5 đưa vào các mô hình tuyến tính và các luật điều khiển phản hồi, và Mục 1.6 quyết định khi nào mọi nghiệm của một đa thức nằm trong nửa mặt phẳng trái. Mục 1.7 chỉ ra hai điều mà không bộ điều khiển nào làm được, và Mục 1.8 liệt kê các câu hỏi của cuốn sách.

::: check chk:fbck-opening
1. Tìm $1 / \lambda$ và thời gian từ $0.001$ rad đến $1$ rad cho một cây que dài $\ell = 2$ m.
2. Với $a = \ell ((\lambda^2 + 1) \theta + 2 \theta')$, hãy giải hệ vòng kín với $\theta(0) = \theta_0$ và $\theta'(0) = 0$.
3. Vì sao sai số $e$ của một kế hoạch lập sẵn không phụ thuộc vào $a$?
:::
