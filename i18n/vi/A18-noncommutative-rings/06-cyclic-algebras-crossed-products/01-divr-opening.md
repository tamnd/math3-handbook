---
title: "Vượt ra ngoài các quaternion"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/01-divr-opening.md
source_hash: "64b5e7b0"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$, các quaternion là đại số chia hữu hạn chiều duy nhất không giao hoán. Trên $\mathbb{Q}$, ta dựng một đại số chia không giao hoán có số chiều $9$, và ta hỏi làm thế nào để thấy rằng nó không có ước của không.

## Các quaternion làm mẫu

Theo định lý Frobenius (A6, @thm:csa-frobenius), một đại số chia hữu hạn chiều trên $\mathbb{R}$ là $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{H}$. Ta có thể viết $\mathbb{H}$ với $\mathbb{C}$ nằm bên trong nó. Mỗi quaternion có dạng $x = \alpha + \beta j$ với $\alpha, \beta \in \mathbb{C}$, và
$$ j z = \bar z j \quad (z \in \mathbb{C}), \qquad j^2 = -1 . $$
Vậy $\mathbb{H}$ là một không gian có số chiều $2$ trên $\mathbb{C}$ với cơ sở $1, j$, và khi $j$ đổi chỗ với một số phức, số phức đó chịu tác động của tự đẳng cấu $z \mapsto \bar z$. Vì sao $\mathbb{H}$ là một vành chia? Tích $(\alpha + \beta j)(\bar\alpha - \beta j)$ bằng $\lvert \alpha \rvert^2 + \lvert \beta \rvert^2$, một số thực khác $0$ khi $x \neq 0$. Vậy $x$ có nghịch đảo.

## Một đại số có số chiều chín

Ta làm theo mẫu này với một trường bậc $3$. Cho $\theta = 2 \cos(2\pi/7)$. Trong @exr:divr-seventh-roots, bạn chỉ ra rằng $\theta$ là một nghiệm của
$$ f(X) = X^3 + X^2 - 2X - 1 , $$ {#eq:divr-cubic}
và trong @sec:divr-degree-three, ta chỉ ra rằng $f$ bất khả quy trên $\mathbb{Q}$, và rằng $\sigma(\theta) = \theta^2 - 2$ xác định một tự đẳng cấu $\sigma$ cấp $3$ của trường $K = \mathbb{Q}(\theta)$. Trường $K$ có cơ sở $1, \theta, \theta^2$ trên $\mathbb{Q}$, và $\theta^3 = 1 + 2\theta - \theta^2$.

Cho $A$ là không gian trên $\mathbb{Q}$ với chín phần tử cơ sở $\theta^i u^j$, $0 \leq i, j \leq 2$, của @fig:divr-opening. Ta nhân theo các quy tắc
$$ u a = \sigma(a) u \quad (a \in K), \qquad u^3 = 2 . $$ {#eq:divr-opening-rules}
Trong @sec:divr-crossed-product, ta chứng minh rằng các quy tắc này cho một đại số kết hợp có tâm $\mathbb{Q}$. Ở đây ta tính toán với chúng.

::: example ex:divr-opening-powers (Các lũy thừa của $c u$)
Trước hết, $\sigma^2(\theta) = (\theta^2 - 2)^2 - 2 = \theta^4 - 4\theta^2 + 2$. Với $\theta^4 = \theta \cdot \theta^3 = 3\theta^2 - \theta - 1$, ta được $\sigma^2(\theta) = 1 - \theta - \theta^2$. Để thử lại, $\theta + \sigma(\theta) + \sigma^2(\theta) = -1$, đây là tổng các nghiệm của $f$.

Cho $c \in K$. Các quy tắc @eq:divr-opening-rules đưa mỗi $u$ sang bên phải:
$$ (c u)^2 = c \, u c \, u = c \, \sigma(c) \, u^2 , \qquad (c u)^3 = c \, \sigma(c) \, u^2 c \, u = c \, \sigma(c) \, \sigma^2(c) \, u^3 . $$
Vậy $(c u)^3 = 2 N(c)$, với $N(c) = c \, \sigma(c) \, \sigma^2(c)$. Với $c = \theta$, tích $N(\theta)$ là tích các nghiệm của $f$, và tích này bằng $1$. Vậy $(\theta u)^3 = 2$.
:::

## Ước của không đến từ đâu

Giả sử $N(c) = \tfrac12$ với một $c \in K$ nào đó. Khi đó $(c u)^3 = 1$, và
$$ (c u - 1) \bigl( (c u)^2 + c u + 1 \bigr) = (c u)^3 - 1 = 0 . $$
Cả hai nhân tử đều khác không, vì $1, u, u^2$ độc lập trên $K$. Như vậy $A$ sẽ có ước của không. Vì $N(2) = 8$, ta có $N(c) = \tfrac12$ khi và chỉ khi $N(2c) = 4$. Vậy ước của không xuất hiện nếu $4$ là một giá trị của $N$. Chúng cũng xuất hiện nếu $2$ là một giá trị của $N$, vì $N(c) = 2$ cho $N(c^{-1}) = \tfrac12$.

Chương này chứng minh điều ngược lại. Nếu cả $2$ lẫn $4$ đều không phải là một chuẩn $N(c)$, thì $A$ là một đại số chia (@thm:divr-norm-criterion), và một phép đếm các lũy thừa của $2$ chỉ ra rằng $2$ và $4$ không phải là chuẩn (@prop:divr-degree-three). Cùng kế hoạch đó dùng được cho mọi trường $K$ có một nhóm hữu hạn $G$ các tự đẳng cấu. Kế hoạch này cho các tích chéo của @sec:divr-crossed-product.

::: check chk:divr-opening

1. Tính $u \theta^2$ trong $A$ như một phần tử của $K u$.
2. Chỉ ra rằng $(\theta^2 u)^3 = 2$.
3. Trong $\mathbb{H}$, tính $(z j)^2$ với $z \in \mathbb{C}$. Nó có thể bằng $1$ không?
:::
