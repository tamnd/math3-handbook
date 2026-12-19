---
title: "Động lực học phức: tập Julia và tập Mandelbrot"
source: content/N10-dynamical-systems/13-julia-sets/index.md
source_hash: "a8299b6b"
translator: agent
reviewed_by: ""
---

Lấy một số phức $c$ và lặp ánh xạ $z \mapsto z^2 + c$ bắt đầu từ $z = 0$. Với $c = -1$, quỹ đạo là $0, -1, 0, -1, \ldots$, và với $c = i$ nó là $0, i, -1 + i, -i, -1 + i, \ldots$. Cả hai quỹ đạo đều bị chặn. Với $c = -0.8 + 0.4i$, quỹ đạo rời khỏi đĩa bán kính $2$ ở bước thứ bảy rồi chạy ra vô cực. Tập các $c$ có quỹ đạo bị chặn là tập Mandelbrot $M$, hình màu tối ở bên trái của @fig:jul-opening.

::: figure fig:jul-opening {fig=n10-jul-opening panels=1 width=1.0}
Bên trái: tập Mandelbrot $M$ trong mặt phẳng của $c$, được vẽ như tập các $c$ với $|f_c^{40}(0)| \le 2$, trong đó $f_c(z) = z^2 + c$. Bên phải: các tập Julia đặc $K_c$ của bốn tham số được đánh dấu, ở tỉ lệ nhỏ hơn. 1: $c = -1$, basilica. 2: con thỏ, $c \approx -0.1226 + 0.7449i$. 3: $c = i$, một cây không có phần trong. Tham số của nó nằm trên một sợi mảnh của $M$, quá mảnh để lưới thấy được. 4: $c = -0.8 + 0.4i$, nằm ngoài $M$, ở đó $K_c$ vỡ thành bụi.
:::

Với mỗi $c$ cố định, ta có thể đặt cùng câu hỏi đó cho mọi điểm xuất phát $z$. Các điểm có quỹ đạo bị chặn tạo thành tập Julia đặc $K_c$, và biên của nó là tập Julia $J_c$. Bên phải của @fig:jul-opening là bốn tập như vậy. Ba tập đầu liên thông, và tham số của chúng nằm trong $M$. Tập thứ tư là một đám bụi, và tham số của nó nằm ngoài $M$. Đây không phải là ngẫu nhiên. Với mọi $c$, tập $K_c$ liên thông khi $c \in M$ và là một tập Cantor khi $c \notin M$. Vậy $M$ là một bản đồ của các tập Julia: nó ghi lại tập nào trong số chúng dính liền với nhau.

Chương này bắt đầu với bán kính thoát, công cụ biến “bị chặn” thành một phép thử mà máy tính chạy được. Hai tham số, $c = 0$ và $c = -2$, có tập Julia mà ta tìm được chính xác: một đường tròn và một đoạn thẳng, trên đó ánh xạ là ánh xạ nhân đôi và ánh xạ logistic của các chương trước. Sau đó là các chu trình hút và các tính chất của $J_c$, tập Mandelbrot, và định lý chia các tập Julia thành tập liên thông và tập Cantor. Mục cuối dùng các họ chuẩn tắc của giải tích phức để chứng minh những điều mà các mục trước chỉ phát biểu.

## Mục tiêu

Sau chương này, bạn có thể:

- đưa mọi đa thức bậc hai về dạng $z^2 + c$, và dùng bán kính thoát để quyết định khi nào một quỹ đạo không bị chặn;
- định nghĩa $K_c$ và $J_c$, chứng minh rằng chúng compact, khác rỗng và bất biến hoàn toàn, và vẽ chúng bằng thời gian thoát và bằng phép lặp ngược;
- tìm chính xác $J_c$ với $c = 0$ và $c = -2$, và liên hệ ánh xạ trên nó với ánh xạ nhân đôi và ánh xạ logistic;
- tìm các điểm bất động và các điểm chu kỳ $2$ của $z^2 + c$ cùng với nhân tử của chúng, và chứng minh rằng các điểm tuần hoàn đẩy nằm trong $J_c$;
- định nghĩa tốc độ thoát, và tìm chính xác nó với $c = 0$ và $c = -2$;
- chứng minh rằng $M$ nằm trong đĩa bán kính $2$, tìm đường tim chính và đĩa chu kỳ $2$, và chứng minh rằng $M \cap \mathbb{R} = [-2, \frac14]$;
- chứng minh rằng với $|c| \ge 3$, tập $K_c$ là một tập Cantor trên đó $z^2 + c$ liên hợp với phép dịch.

## Kiến thức cần có

Bạn cần số phức, môđun và dạng cực của chúng, từ A1, Chương 8. Từ N2 và G1, bạn cần tập compact (@thm:heine-borel), tập liên thông (@def:tcon-connected) và biên của một tập (@def:tsp-boundary). Từ N3, bạn cần tập Cantor (@def:cpt-cantor-set), các tập compact lồng nhau (@cor:cpt-nested-compact), bất đẳng thức giá trị trung bình (@thm:bder-mean-value) và các đa thức Chebyshev (@def:sw-chebyshev-polynomial). Từ tập sách này, bạn cần điểm bất động, điểm tuần hoàn và phép liên hợp (@def:orb-attracting-point, @def:orb-periodic-point, @def:orb-conjugacy), ánh xạ nhân đôi (@prop:orb-doubling-periodic), họ logistic (@def:logi-logistic-map, @thm:logi-feigenbaum) và phép dịch (@def:symb-shift, @thm:symb-logistic). Giải tích phức, như trong N5, chỉ được dùng ở mục cuối.
