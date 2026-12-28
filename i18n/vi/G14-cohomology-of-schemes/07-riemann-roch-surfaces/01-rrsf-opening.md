---
title: "Một đường cong không thể di chuyển"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/01-rrsf-opening.md
source_hash: "24a5e385"
translator: agent
reviewed_by: ""
---

## Đường thẳng trong mặt phẳng và trên một mặt bậc ba

Hai đường thẳng khác nhau trong mặt phẳng gặp nhau tại một điểm. Ta có thể quay một đường thẳng $L$ thành một đường thẳng khác $L'$, và số điểm trong $L \cap L'$ luôn là $1$. Vì vậy thật tự nhiên khi nói rằng $L$ gặp chính nó một lần, và viết $L \cdot L = 1$.

Cho $S$ là một mặt bậc ba trơn trong $\mathbb{P}^3$ trên một trường đóng đại số. Mặt này chứa đúng $27$ đường thẳng (@thm:cubs-27). Một họ đường thẳng trên $S$ sẽ chứa vô hạn đường thẳng, nên không đường thẳng nào trên $S$ di chuyển được. Ta vẫn có thể gán một giá trị cho $L \cdot L$ hay không?

Giả sử với hai đường cong bất kỳ trên $S$ ta có một số $C \cdot D$, và số này có ba tính chất. Số này đếm các điểm chung khi $C$ và $D$ cắt nhau mà không tiếp xúc. Số này cộng tính theo $C$ và theo $D$. Và số này không đổi khi ta thay một thiết diện phẳng bằng một thiết diện phẳng khác.

Gọi $H$ là thiết diện của $S$ với một mặt phẳng không chứa $L$. Mặt phẳng đó gặp $L$ tại một điểm, nên $H \cdot L = 1$. Có một mặt phẳng đi qua $L$ cắt $S$ theo ba đường thẳng khác nhau $L$, $L'$ và $L''$ (@thm:cubs-five-planes). Mỗi đường thẳng $L'$ và $L''$ gặp $L$ tại một điểm (@fig:rrsf-triangle). Vậy
$$ 1 = H \cdot L = L \cdot L + L' \cdot L + L'' \cdot L = L \cdot L + 1 + 1 , $$
và $L \cdot L = -1$.

::: figure fig:rrsf-triangle {fig=g14-rrsf-triangle width=0.95}
Một mặt phẳng cắt một mặt bậc ba trơn theo ba đường thẳng. Một mặt phẳng thứ hai gặp mặt phẳng thứ nhất theo đường thẳng nét đứt, và thiết diện $H$ của nó gặp mỗi đường trong ba đường thẳng tại một điểm. Ba số trong hàng của $L$ có tổng là $H \cdot L = 1$.
:::

Làm sao một đường cong có thể gặp chính nó tại $-1$ điểm? Không có tập điểm nào có $-1$ phần tử. Nhưng một đặc trưng Euler có thể âm, và đây là lối ra. Với hai đường cong không có thành phần chung, số điểm chung là một đặc trưng Euler. Công thức của đặc trưng này có nghĩa đối với hai phân thớ đường bất kỳ, kể cả khi hai phân thớ đường đó trùng nhau.

Dấu của số này cũng có ý nghĩa. Nếu $L$ có thể di chuyển trên $S$ thành một đường cong khác $L_1$ thì $L \cdot L = L \cdot L_1$ sẽ đếm các điểm và sẽ không âm. Vậy đẳng thức $L \cdot L = -1$ chứng minh rằng $L$ là cứng, và @cor:blw-negative nói điều tương tự đối với mặt phẳng được nổ tại một số điểm.

::: check chk:rrsf-opening

1. Một mặt phẳng đi qua một đường thẳng $L \subset S$ cắt $S$ theo $L$ và một đường conic trơn $Q$. Dùng ba tính chất trên, hãy tìm $L \cdot Q$ và $Q \cdot Q$. Đường conic $Q$ có di chuyển được không?
2. Mặt phẳng tiếp xúc tại một điểm của một mặt bậc hai trơn cắt mặt đó theo hai đường thẳng $L$ và $M$. Tìm $L \cdot L$.
3. Giả sử một thiết diện phẳng của một mặt trơn bậc $d$ trong $\mathbb{P}^3$ gồm $d$ đường thẳng khác nhau, và không có ba đường nào trong số đó có một điểm chung. Với một đường thẳng $L$ như vậy, $L \cdot L$ bằng bao nhiêu?
:::
