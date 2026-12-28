---
title: "Một dạng không có tích phân"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/01-adrc-opening.md
source_hash: "f7ab9ec1"
translator: agent
reviewed_by: ""
---

## Thiếu một tích phân

Cho $k$ là một trường có đặc số $0$. Trên đường thẳng thủng $\mathbb{G}_m = \operatorname{Spec} k[z, z^{-1}]$, một hàm là một tổng các đơn thức $cz^m$, và một dạng là một tổng các hạng tử $cz^m\,dz$ với $m \in \mathbb{Z}$. Với $m \neq -1$, ta lấy được tích phân:
$$ z^m\,dz = d\Bigl(\frac{z^{m+1}}{m+1}\Bigr) . $$ {#eq:adrc-integral}
Với $m = -1$, quy tắc này không dùng được. Không có quy tắc nào khác giúp được, vì $d\bigl(\sum c_mz^m\bigr) = \sum mc_mz^{m-1}\,dz$ không có hạng tử $z^{-1}\,dz$. Vậy không gian mọi dạng modulo các vi phân của hàm có số chiều $1$, và lớp của $\frac{dz}{z}$ là một cơ sở.

Với $k = \mathbb{C}$, có một lý do mà ta nhìn thấy được (@fig:adrc-loop). Tích phân của $dg$ trên một đường kín bằng $0$ với mọi hàm $g$. Nhưng tích phân của $\frac{dz}{z}$ trên một vòng quanh $0$ là $2\pi i$. Dạng không có tích phân này nhận ra điểm bị thiếu.

## Nơi quy tắc thất bại thường xuyên hơn

Bây giờ cho $k$ có đặc số $\ell > 0$. (Trong chương này, $\ell$ là một đặc số dương. Ta cần chữ $p$ cho bậc của một dạng.) Mẫu số $m + 1$ trong @eq:adrc-integral bằng $0$ trong $k$ với mọi $m \equiv -1$ modulo $\ell$. Vậy không dạng $z^{m\ell-1}\,dz$ nào có tích phân trên $\mathbb{G}_m$. Với $m \geq 1$, các dạng này xác định trên cả đường thẳng $\mathbb{A}^1$, là đường không có lỗ thủng nào (@fig:adrc-monomials).

::: figure fig:adrc-monomials {fig=g14-adrc-monomials width=0.95}
Các dạng $z^m\,dz$ với $-7 \leq m \leq 8$ trong các đặc số $0$, $3$ và $5$. Một hình tròn tô kín có nghĩa là dạng đó không phải là vi phân của một hàm trên $\mathbb{G}_m$. Các dạng với $m \geq 0$ cũng xác định trên $\mathbb{A}^1$.
:::

## Hai trở ngại

Một dạng $\alpha$ với $d\alpha = 0$ được gọi là *đóng*, và một dạng $d\beta$ được gọi là *khớp*. Trên một đường cong, mọi dạng bậc $1$ đều đóng, vì không có dạng nào bậc $2$. Trên một lược đồ afin có số chiều cao hơn, ta so sánh các dạng đóng ở mỗi bậc với các dạng khớp.

Trên một lược đồ xạ ảnh, như vậy là chưa đủ. Đường thẳng $\mathbb{P}^1$ trên $\mathbb{C}$ là một mặt cầu, và một mặt cầu có một lớp ở bậc $2$, là diện tích của nó. Nhưng $\mathbb{P}^1$ không có dạng nào bậc $2$, và không có dạng toàn cục nào bậc $1$ ngoài $0$. Một đường cong xạ ảnh trơn giống $g$ trên $\mathbb{C}$ là một mặt với $2g$ vòng độc lập. Nó chỉ có $g$ dạng toàn cục độc lập $\alpha$, và mỗi dạng đó đều đóng.

Các bó hằng không giúp gì trong tôpô Zariski. Trên một $X$ bất khả quy, một bó hằng là nhão, nên đối đồng điều của nó bằng $0$ ở mọi bậc dương (@thm:drvf-flasque).

Nhưng trên đường cong giống $g$, không gian $H^1(X, \mathcal{O}_X)$ cũng có số chiều $g$. Điều này gợi ý rằng ta nên dùng các dạng thuộc mọi bậc cùng với đối đồng điều của chúng. Vậy đây là câu hỏi của chương này. Đối đồng điều nào của các dạng đại số cho ta câu trả lời tôpô với mọi $X$ trơn trên $\mathbb{C}$, dù afin hay không, và có nghĩa trên mọi trường?

Grothendieck đưa ra câu trả lời trong một bức thư gửi Atiyah, được in vào năm 1966 [@grothendieck1966a]: hãy lấy đối đồng điều của cả phức $\mathcal{O}_X \to \Omega^1_X \to \Omega^2_X \to \cdots$ cùng một lúc.

::: check chk:adrc-opening

1. Cho $k$ có đặc số $0$. Với những $a, b \in k$ nào thì $(az^{-2} + bz^{-1})\,dz$ là vi phân của một hàm trên $\mathbb{G}_m$?
2. Cho $k$ có đặc số $0$. Tìm một hàm $g$ trên $\mathbb{A}^2$ với $dg = 2xy\,dx + x^2\,dy$. Vì sao không có hàm nào như vậy cho $y\,dx$?
3. Cho $k$ có đặc số $3$. Trong các dạng $z^m\,dz$ với $-4 \leq m \leq 8$, những dạng nào không khớp trên $\mathbb{G}_m$?
:::
