---
title: "Một cuộc bỏ phiếu có lỗi"
source: content/D9-boolean-functions/04-noise-stability/01-nstb-opening.md
source_hash: "929127ce"
translator: agent
reviewed_by: ""
---

Chín người bỏ phiếu chọn một trong hai ứng viên, và mỗi phiếu là một dấu, $1$ hoặc $-1$. Một chiếc máy đọc các phiếu, và nó đọc sai mỗi phiếu với xác suất $\frac{1}{10}$, độc lập với các phiếu khác. Sau đó một quy tắc $f$ tính người thắng từ chín dấu mà máy đọc được. Người thắng theo các phiếu đọc được khác người thắng theo các phiếu thật thường xuyên đến mức nào?

Câu trả lời phụ thuộc vào quy tắc. Giả sử các phiếu có phân phối đều và độc lập, như trong Chương 2. Chương trình trong `examples/D9/noise` tính xác suất này cho ba quy tắc, bằng các phương pháp của @sec:nstb-operator.

| Quy tắc | Xác suất để người thắng thay đổi | Số thập phân |
| --- | --- | --- |
| hàm độc tài $x_1$ | $\frac{1}{10}$ | $0.1$ |
| hàm đa số $\mathrm{Maj}_9$ | $\frac{112579111}{640000000}$ | $0.17590$ |
| hàm chẵn lẻ $\chi_{[9]}$ | $\frac{1690981}{3906250}$ | $0.43289$ |

Với hàm độc tài, người thắng thay đổi khi và chỉ khi máy đọc sai phiếu thứ nhất. Với hàm chẵn lẻ, người thắng thay đổi khi máy đọc sai một số lẻ trong chín phiếu. Theo định lý nhị thức, xác suất này là $\frac{1}{2}(1 - 0.8^9)$, gần bằng $\frac{1}{2}$, nên các phiếu đọc được hầu như không cho bạn biết gì về người thắng thật. Hàm đa số nằm ở giữa. Nó công bằng với hai ứng viên và với chín người bỏ phiếu, và nó làm thay đổi người thắng trong ít hơn $18$ phần trăm số cuộc bầu cử. @fig:nstb-flip cho thấy một cuộc bầu cử trong đó chỉ một phiếu bị đọc sai đã làm thay đổi người thắng.

::: figure fig:nstb-flip {fig=d9-nstb-flip width=0.8}
Chín phiếu và các phiếu mà máy đọc được. Một chấm tô kín là phiếu $-1$ (“đúng”) và một chấm rỗng là phiếu $1$ (“sai”). Máy đọc sai phiếu thứ tư. Có năm phiếu thật là $-1$, nhưng chỉ có bốn phiếu đọc được là $-1$, nên theo đa số của các phiếu đọc được, người thắng là ứng viên kia.
:::

Hàng thứ hai của @fig:nstb-flip là một bản sao có nhiễu của hàng thứ nhất. Chương này nghiên cứu những cặp đầu vào như vậy. Trung bình của $f(x) f(y)$ theo một đầu vào thật $x$ và bản sao có nhiễu $y$ của nó là độ ổn định với nhiễu của $f$. Công thức Fourier của nó là $\sum_S \rho^{|S|} \hat{f}(S)^2$, trong đó $\rho = 1 - 2 \cdot \frac{1}{10} = 0.8$ là hệ số tương quan giữa một bit thật và bản sao của nó. Vậy dưới nhiễu, trọng lượng ở một mức cao mất đi trước tiên: trọng lượng của một hàm chẵn lẻ của $9$ bit đi vào tổng này với thừa số $0.8^9 \approx 0.13$.

Cũng công thức đó giúp hiểu một vòng quẩn mà Condorcet đã mô tả năm 1785. Ba ứng viên gặp nhau theo từng cặp, và đa số quyết định mỗi cặp. Khi đó ba kết quả có thể tạo thành một vòng quẩn, với $a$ trên $b$, $b$ trên $c$ và $c$ trên $a$. Xác suất của một vòng quẩn suy ra từ độ ổn định với nhiễu tại hệ số tương quan $-\frac{1}{3}$. Từ công thức này, định lý Arrow được suy ra trong vài dòng: trong các quy tắc tôn trọng các phiếu nhất trí, chỉ có hàm độc tài là không bao giờ cho một vòng quẩn.

Chương này đi như sau. @sec:nstb-operator định nghĩa toán tử nhiễu $T_\rho$ và cho công thức Fourier của nó. @sec:nstb-majority chứng minh rằng độ ổn định với nhiễu của hàm đa số dần tới $\frac{2}{\pi} \arcsin \rho$. Từ @sec:nstb-condorcet đến @sec:nstb-robust, chương bàn về các cuộc bầu cử có ba ứng viên và định lý Arrow. @sec:nstb-peres và @sec:nstb-sequences hỏi hàm nào vẫn ổn định dưới nhiễu, và hàm nào mất hết thông tin của nó.

::: check chk:nstb-opening

1. Với hàm độc tài, máy đọc sai mỗi phiếu với xác suất $\frac{1}{4}$. Người thắng thay đổi thường xuyên đến mức nào?
2. Chỉ ra rằng hàm chẵn lẻ của $3$ phiếu đổi người thắng với xác suất $\frac{1}{2}(1 - 0.8^3)$ khi mỗi lỗi có xác suất $\frac{1}{10}$.
3. Vì sao một quy tắc là hằng số không bao giờ đổi người thắng?
:::
