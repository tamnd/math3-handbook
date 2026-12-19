---
title: Chuỗi Laurent và điểm bất thường cô lập
source: content/N5-complex-analysis/05-laurent/index.md
source_hash: "db707a40"
translator: agent
reviewed_by: ""
---

Hàm $f(z) = 1/(z(z - 1))$ chỉnh hình trên mặt phẳng bỏ đi hai điểm $0$ và $1$. Không chuỗi lũy thừa nào quanh $0$ biểu diễn được nó, vì nó không bị chặn gần $0$. Nhưng một chuỗi có các lũy thừa âm thì có thể. Với $0 < |z| < 1$ ta có $f(z) = -z^{-1} - 1 - z - z^2 - \cdots$, và với $|z| > 1$ ta có $f(z) = z^{-2} + z^{-3} + \cdots$. Mỗi chuỗi hội tụ trên một hình vành khăn quanh tâm, và hình vành khăn dừng lại tại một điểm nơi $f$ không xác định. @fig:laur-opening cho thấy các hình vành khăn.

::: figure fig:laur-opening {fig=n5-laur-opening width=0.9}
Ba hình vành khăn trên đó $f(z) = 1/(z(z - 1))$ là một tổng các lũy thừa của $z - c$. (a) Quanh $c = 0$: đĩa thủng $0 < |z| < 1$ và phần bên ngoài $|z| > 1$ của đường tròn đơn vị, đường tròn này đi qua điểm $1$. (b) Quanh $c = 1$: đĩa thủng $0 < |z - 1| < 1$. Mỗi hình vành khăn dừng lại tại các điểm $0$ và $1$, nơi $f$ không xác định.
:::

Một chuỗi như vậy là một chuỗi Laurent. Mục đầu tiên chứng tỏ rằng mỗi hàm chỉnh hình trên một hình vành khăn là tổng của một chuỗi Laurent, với các hệ số cho bởi các tích phân trên đường tròn. Mục thứ hai tính chuỗi Laurent từ các chuỗi lũy thừa đã biết. Nó tìm ra các số Bernoulli như là các hệ số của $z/(e^z - 1)$.

Một điểm nơi một hàm không xác định, nhưng hàm chỉnh hình trên một đĩa thủng nhỏ quanh nó, là một điểm bất thường cô lập. Chuỗi Laurent trên đĩa thủng chia các điểm này thành ba loại. Tại một điểm bất thường bỏ được, hàm mở rộng thành một hàm chỉnh hình. Tại một cực điểm, nó dần tới $\infty$ như một lũy thừa của $1/(z - a)$. Tại một điểm bất thường cốt yếu, các giá trị của nó đến gần mọi số phức. Điểm $\infty$ cũng nằm trong cùng sơ đồ đó. Hệ quả là một hàm phân hình trên toàn bộ mặt cầu Riemann là một hàm hữu tỉ, và chứng minh cho ta phân thức đơn giản của nó.

## Mục tiêu

Sau chương này bạn có thể:

- tìm chuỗi Laurent của một hàm trên mỗi hình vành khăn nơi nó chỉnh hình, và tìm các hệ số của nó dưới dạng tích phân;
- quyết định một điểm bất thường cô lập là bỏ được, là cực điểm hay là cốt yếu, và tìm cấp của một cực điểm;
- dùng các định lý của Riemann và của Casorati và Weierstrass để tìm hành vi của một hàm gần một điểm bất thường;
- tìm điểm bất thường của một hàm tại $\infty$, và viết một hàm hữu tỉ dưới dạng một đa thức cộng các phần chính của nó;
- tính các hệ số Laurent từ các giá trị trên một đường tròn bằng công thức hình thang.

## Kiến thức cần có

Từ N1 bạn cần chuỗi hình học và phân thức đơn giản (@thm:partial-fractions). Từ Chương 2 bạn cần chuỗi lũy thừa và đĩa hội tụ của chúng (@thm:cps-cauchy-hadamard, @thm:cps-holomorphic), cùng hàm mũ và hàm sin (@thm:cps-exp-periodic). Từ Chương 3 bạn cần tích phân trên đường tròn (@prop:cint-circle-powers), ước lượng theo độ dài (@thm:cint-estimate) và giới hạn của các tích phân của một giới hạn đều (@prop:cint-uniform-limit). Từ Chương 4 bạn cần [[cauchy-integral-formula|công thức tích phân Cauchy]] trên một hình vành khăn (@eq:cif-annulus), chuỗi Taylor của một hàm chỉnh hình (@thm:cif-analytic), [[order-of-zero|cấp của không điểm]] (@def:cif-order-of-zero, @prop:cif-factor) và [[liouville-theorem|định lý Liouville]] (@thm:cif-liouville).
