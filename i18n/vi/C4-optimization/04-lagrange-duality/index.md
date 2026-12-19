---
title: "Đối ngẫu Lagrange"
source: content/C4-optimization/04-lagrange-duality/index.md
source_hash: "caa3078f"
translator: agent
reviewed_by: ""
---

Chương 3 kết thúc với bài toán
$$ \text{cực tiểu hóa } x^2 + 1 \quad \text{với ràng buộc} \quad (x - 2)(x - 4) \le 0 , $$ {#eq:ldual-running}
có tập chấp nhận được là khoảng $[2, 4]$. Giá trị nhỏ nhất là $p^* = 5$ tại $x^* = 2$. Sau đây là cách thứ hai để tìm số $5$, không cần tìm kiếm trên tập chấp nhận được. Cố định một giá $\lambda \ge 0$ cho ràng buộc, và cực tiểu hóa $x^2 + 1 + \lambda (x - 2)(x - 4)$ trên mọi $x$ thực. Với mỗi $x$ chấp nhận được, số hạng thêm vào không vượt quá $0$, nên giá trị nhỏ nhất là một cận dưới của $p^*$. Với $\lambda = 1$ hàm là $2x^2 - 6x + 9$, với giá trị nhỏ nhất $\frac92$ tại $x = \frac32$. Vậy $p^* \ge 4.5$, mặc dù điểm $\frac32$ không chấp nhận được.

Mỗi giá cho một cận, và cận tốt nhất đến từ giá tốt nhất. Giá trị nhỏ nhất theo $x$ là
$$ q(\lambda) = \frac{1 + 9\lambda - \lambda^2}{1 + \lambda} , $$
và giá trị lớn nhất của nó trên $\lambda \ge 0$ là $q(2) = 5$. Cận dưới tốt nhất bằng $p^*$, và giá tốt nhất là nhân tử $\lambda^* = 2$ của Chương 3. @fig:ldual-opening vẽ cận này như một đường thẳng nằm dưới tập các cặp $(g(x), f(x))$.

::: figure fig:ldual-opening {fig=c4-ldual-opening width=0.75}
Đường cong của các cặp $(u, t) = ((x - 2)(x - 4), \ x^2 + 1)$ với $-0.5 \le x \le 4$. Các điểm chấp nhận được có $u \le 0$, và điểm thấp nhất trong số đó là $(0, 5)$. Đường thẳng $t + u = 4.5$ có hệ số góc $-1$ tiếp xúc với đường cong tại $x = \frac32$ và cắt trục $u = 0$ ở độ cao $q(1) = 4.5$. Đường thẳng nét đứt có hệ số góc $-2$ tiếp xúc với đường cong tại $(0, 5)$.
:::

Đây là đối ngẫu Lagrange. Mỗi bài toán cực tiểu hóa có một bài toán đi kèm, bài toán đối ngẫu, bài toán này cực đại hóa cận dưới $q$ theo các giá. Bài toán đối ngẫu cực đại hóa một hàm lõm, nên nó là một bài toán lồi theo nghĩa của Chương 3, ngay cả khi bài toán ban đầu không lồi. Giá trị của nó không bao giờ lớn hơn $p^*$, và với các bài toán lồi có một điểm Slater thì hai giá trị bằng nhau. Các biến đối ngẫu là các nhân tử của Chương 3, và chúng đo giá trị tối ưu thay đổi thế nào khi các ràng buộc dịch chuyển.

@sec:ldual-function định nghĩa hàm đối ngẫu và tính nó cho bốn bài toán. @sec:ldual-weak phát biểu đối ngẫu yếu và xem các điểm đối ngẫu như các chứng nhận. @sec:ldual-saddle viết cả hai bài toán bằng một hàm và liên hệ đối ngẫu với điểm yên ngựa và trò chơi. @sec:ldual-strong chứng minh đối ngẫu mạnh dưới điều kiện Slater, nửa thứ hai của cột mốc của cuốn sách này. @sec:ldual-sensitivity xem các nhân tử như các giá. @sec:ldual-fenchel trình bày đối ngẫu của W. Fenchel cho tổng của hai hàm lồi. @sec:ldual-applications giải máy vectơ hỗ trợ và bài toán entropy cực đại qua các bài toán đối ngẫu của chúng. @sec:ldual-link-p2 liên hệ entropy cực đại với hợp lý cực đại của P2.

Các chương trình nằm trong `examples/C4/dual/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- viết hàm đối ngẫu và bài toán đối ngẫu của một bài toán có ràng buộc, và tính chúng cho các quy hoạch tuyến tính và quy hoạch toàn phương;
- lấy một cận dưới cho một bài toán khó từ một điểm chấp nhận được đối ngẫu, và dùng khe hở làm chứng nhận;
- viết một bài toán dưới dạng minimax của hàm Lagrange, và kiểm tra một cặp điểm có là điểm yên ngựa hay không;
- chứng minh đối ngẫu mạnh cho các bài toán lồi dưới điều kiện Slater, và đưa ra các ví dụ có khe hở dương;
- xem các nhân tử như tốc độ thay đổi của giá trị tối ưu, và như các giá;
- viết bài toán đối ngẫu Fenchel của một tổng $f(x) + g(Ax)$ bằng các liên hợp;
- giải máy vectơ hỗ trợ và bài toán entropy cực đại qua các bài toán đối ngẫu của chúng.

## Kiến thức cần có

Bạn cần Chương 3: bài toán @eq:kkt-problem, hàm Lagrange $\mathcal{L}$, các điều kiện KKT và điều kiện Slater, cùng chứng minh của @thm:kkt-convex-slater. Bạn cũng cần liên hợp lồi và bất đẳng thức Fenchel-Young của Chương 2, sự tách các tập lồi của Chương 1, và định lý Rayleigh của A1, Chương 12.
