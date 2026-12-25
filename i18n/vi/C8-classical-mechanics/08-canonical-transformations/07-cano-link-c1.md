---
title: "Liên hệ: tích phân trong thời gian dài"
source: content/C8-classical-mechanics/08-canonical-transformations/07-cano-link-c1.md
source_hash: "05d6302c"
translator: agent
reviewed_by: ""
---

C1 nghiên cứu các phương pháp một bước qua bậc của chúng. Mục này đặt bậc bên cạnh tính chính tắc, và nói vì sao sai số năng lượng của một phương pháp symplectic vẫn nhỏ trong một thời gian dài. Các chương sau không phụ thuộc vào mục này.

## Bậc và cấu trúc {#sec:cano-link-c1-drift link=C1}

Các phương pháp của @sec:cano-integrators là các phương pháp một bước (@def:osm-one-step). Theo nghĩa của @def:osm-order, Euler hiện và Euler symplectic có bậc $1$, Störmer-Verlet có bậc $2$ và phương pháp Runge-Kutta cổ điển có bậc $4$ (@thm:osm-rk4-order).

@thm:osm-convergence chặn sai số tại một thời điểm cố định $T$ bởi một bội của $h^r$ với một phương pháp có bậc $r$. Cận này chứa thừa số $e^{\Lambda T}$. Với $T = 10^4$, thừa số này lớn đến mức cận không nói gì về con lắc. Nó không cho lý do nào để một phương pháp bậc thấp làm tốt hơn một phương pháp khác.

Với một phương pháp có bậc $r$, năng lượng thay đổi nhiều nhất $Ch^{r + 1}$ trong một bước, chừng nào các trạng thái còn ở trong một tập compact. Vậy sai số tại thời điểm $t$ có cỡ nhiều nhất là $th^r$. Sự tăng tỉ lệ với $t$ là điều ta thấy ở RK4 trong @ex:cano-pendulum-energy. Với các phương pháp symplectic, các thay đổi triệt tiêu nhau.

## Hàm Hamilton cải biên

Ý tưởng của phân tích sai số ngược là hỏi xem phương pháp giải phương trình nào tốt hơn phương trình đã cho. Với một phương pháp tích phân symplectic, phương trình này lại là Hamilton, ít nhất là gần mỗi điểm. Với hai phương pháp của chương này, các hàm $H_j$ xác định ở mọi nơi mà $H$ xác định. Có một chuỗi lũy thừa hình thức
$$ \tilde{H} = H + hH_1 + h^2H_2 + \cdots $$ {#eq:cano-modified}
mà dòng của nó tại thời điểm $h$ khớp với bước này ở mọi lũy thừa của $h$ [@hairer2006, Chapter IX]. Nói chung chuỗi này không hội tụ. Nhưng nếu ta cắt nó, ta được một hàm mà phương pháp giữ tốt hơn $H$ nhiều. Với Euler symplectic cùng $T = \frac12p^2$ và $n = 1$,
$$ \tilde{H} = H - \frac{h}{2}\,p\,U'(q) + O(h^2) . $$ {#eq:cano-modified-euler}
Với dao động tử, hai số hạng đầu là $\frac12(p^2 - hqp + q^2)$, và @chk:cano-integrators cho thấy phương pháp giữ nguyên chính xác hàm này. Với Störmer-Verlet, các số hạng lẻ bằng $0$. Trong @exr:cano-modified-hamiltonian bạn tìm $H_2$ cho con lắc:
$$ \tilde{H}_h = H + h^2\Bigl( \frac1{12}p^2\cos q - \frac1{24}\sin^2q \Bigr) . $$ {#eq:cano-modified-verlet}
Một bước chỉ thay đổi $\tilde{H}_h$ một lượng $O(h^5)$, đều trên các tập compact. Vậy trong một thời gian bị chặn, thay đổi là $O(h^4)$. @fig:cano-backward-error cho thấy trường hợp thứ nhất.

::: figure fig:cano-backward-error {fig=c8-cano-backward-error width=0.9}
Euler symplectic cho con lắc với bước lớn $h = 0.5$: $400$ điểm đầu tiên từ $q = 1$, $p = 0$. Đường cong nét đứt là đường mức của $H$ qua trạng thái đầu. Đường cong nét liền là đường mức của $H - \frac{h}{2}p\sin q$. Các điểm tính được tụ lại thành những cung ngắn (màu nhấn), và các cung này nằm gần đường cong nét liền.
:::

Với sai số năng lượng, điều này có nghĩa là: các điểm ở lại gần một đường mức của $\tilde{H}$, và ở đó $H$ khác một hằng số một lượng $O(h^r)$. Với các thời gian dài, ta cần một cận cho phần còn lại của chuỗi. Một định lý như vậy đúng dưới các giả thiết mạnh. Cho $H$ và bước của một phương pháp symplectic có bậc $r$ là giải tích. Cho các hàm $H_1, H_2, \dots$ xác định trên toàn bộ miền xác định của $H$, như với hai phương pháp của chương này. Cho các điểm tính được ở lại trong một tập compact. Khi đó có $h_0 > 0$ và $C$ sao cho với mọi $h$ đủ nhỏ
$$ \lvert H(z_k) - H(z_0) \rvert \le Ch^r \qquad \text{với } kh \le e^{h_0/(2h)} . $$ {#eq:cano-long-time}
Ta phát biểu điều này mà không chứng minh. Chứng minh có trong [@hairer2006, Chapter IX]. Thời gian này dài theo hàm mũ, nhưng nó không vô hạn. Bước phải không đổi, và “đủ nhỏ” phải được đọc một cách cẩn thận: với một $h$ cố định như $0.2$, định lý không nói các giả thiết có đúng hay không.

::: check chk:cano-link-c1
1. Sai số năng lượng của RK4 trong @ex:cano-pendulum-energy thay đổi thế nào từ $h = 0.2$ sang $h = 0.1$ tại $t = 10^4$? Điều này gợi ý lũy thừa nào của $h$?
2. Trên đường mức qua $(1, 0)$, dùng @eq:cano-modified-euler để biểu diễn sai số năng lượng của Euler symplectic đến bậc nhất theo $h$ qua các tọa độ của điểm. Ở đâu trên quỹ đạo thì nó bằng $0$?
:::
