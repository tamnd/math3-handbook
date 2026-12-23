---
title: "Điều mà trung vị che giấu"
source: content/P8-high-dimensional-probability/04-convex-distance/07-tcd-limits.md
source_hash: "d8c1795d"
translator: agent
reviewed_by: ""
---

Các kết quả của chương này nói rằng $f(X)$ ở gần trung vị của nó. Chúng không cho biết trung vị nằm ở đâu, và cửa sổ không nhất thiết là tốt nhất có thể.

## Trung vị nằm ở đâu?

Chứng minh của @cor:tcd-increasing cần một cận riêng cho $M$, và cận $3 \sqrt n$ có được bằng cách đếm các xích. Độ lớn thật sự là $M/\sqrt n \to 2$. Anatoly Vershik và Sergei Kerov chứng minh điều này, còn Benjamin Logan và Larry Shepp chứng minh cận dưới [@vershik1977; @logan1977].

## Cửa sổ rộng bao nhiêu?

Với xích tăng dài nhất của $n$ điểm có phân phối đều, bây giờ ta có ba câu trả lời.

| Phương pháp | Cỡ của cửa sổ | Khoảng với $n = 10^4$ |
| --- | --- | --- |
| hiệu bị chặn | $n^{1/2}$ | kỳ vọng $\pm 135.9$ |
| khoảng cách lồi | $n^{1/4}$ | trung vị $-58.1$, $+67.5$ |
| phân phối chính xác của $L_n$ | $n^{1/6}$ | từ $185$ đến $201$ |

Mỗi khoảng trong hai khoảng đầu có xác suất ít nhất là $0.95$, còn khoảng thứ ba chứa ít nhất $95$ phần trăm số mẫu của @ex:tcd-lis. Ở dòng thứ nhất, khi một điểm $(U_i, V_i)$ thay đổi, $L_n$ thay đổi không quá $1$. Phần 2 của @exr:mart-mcdiarmid dành cho các biến có hữu hạn giá trị. Vì thế ta làm tròn cả hai tọa độ lên đến bội của $1/m$ rồi cho $m \to \infty$. Cận $2e^{-2s^2/n}$ nhỏ hơn $0.05$ khi $s = 135.9$. Ở dòng thứ hai, mỗi cận trong @eq:tcd-increasing với $M = 192$ nhỏ hơn $0.025$.

Cỡ $n^{1/6}$ là nội dung của một định lý, và định lý này cho cả phân phối giới hạn.

::: theorem thm:tcd-bdj (Phân phối của Baik, Deift và Johansson) {lean="none: còn xa Mathlib; phát biểu được trích dẫn"}
Có một hàm phân phối liên tục $F$ trên $\mathbb{R}$ sao cho
$$ \lim_{n \to \infty} \mathbb{P}\Big( \frac{L_n - 2 \sqrt n}{n^{1/6}} \le s \Big) = F(s) \qquad \text{với mỗi } s \in \mathbb{R} . $$ {#eq:tcd-bdj}
:::

Hàm $F$ là hàm phân phối Tracy-Widom. Nó cũng cho phân phối giới hạn của giá trị riêng lớn nhất của một ma trận Hermite ngẫu nhiên có các phần tử Gauss. Chứng minh dùng các công thức chính xác cho $\mathbb{P}(L_n \le k)$ và nằm ngoài phạm vi cuốn này [@baikdeiftjohansson1999].

Chứng minh của @cor:tcd-increasing chỉ dùng hai điều: các trọng số bằng $0$ hoặc $1$, và tổng của chúng là $f(x)$. Tổng của $n$ bit độc lập cũng có các trọng số như vậy, $\alpha_i(x) = x_i$. Nếu mỗi bit bằng $1$ với một xác suất nhỏ $p$ thì độ lệch chuẩn là $\sqrt{np(1 - p)}$, gần bằng căn bậc hai của kỳ vọng. Vậy chỉ từ các trọng số này không thể suy ra một cỡ tốt hơn.

Với chuẩn của ma trận, tình hình cũng tương tự. Nếu một phần tử có phân phối đều trên $[-1, 1]$ và mọi phần tử khác bằng $0$ thì chuẩn có phân phối đều trên $[0, 1]$, với mọi kích thước của ma trận. Vậy đối với các phần tử có phân phối tổng quát, cửa sổ trong @cor:tcd-matrix-norm có cỡ đúng.

::: check chk:tcd-limits
1. Vì sao hiệu bị chặn cho một phát biểu về kỳ vọng, còn khoảng cách lồi cho một phát biểu về trung vị?
2. Với những $n$ nào thì $n^{1/4}$ lớn hơn hai lần $n^{1/6}$?
:::
