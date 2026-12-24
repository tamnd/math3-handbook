---
title: "Tập có chu vi hữu hạn"
source: content/N20-geometric-measure-theory/06-finite-perimeter/index.md
source_hash: "f3daf844"
translator: agent
reviewed_by: ""
---

Tập các điểm ảnh đen của một bức ảnh, miền mà một chất lỏng lấp đầy, và phần bên trong của một tinh thể đều có thể tích và có mặt ngoài. Thể tích có nghĩa với mọi tập đo được. Chương này gán cho mọi tập đo được cả một diện tích mặt ngoài. @fig:fper-opening cho thấy việc này cần cẩn thận: một hình tròn và các ảnh của nó trên màn hình gần như là cùng một tập, nhưng biên của chúng có độ dài khác nhau.

::: figure fig:fper-opening {fig=n20-fper-opening width=0.95}
Một hình tròn bán kính $1$, và các điểm ảnh có tâm nằm trong hình tròn, với các cạnh $h = \frac14$ và $h = \frac18$. Hình tròn có biên dài $2\pi = 6.283$. Cả hai tập điểm ảnh đều có biên dài $8$.
:::

Chu vi được định nghĩa bằng một cận trên đúng trên các trường vectơ. Định nghĩa này cư xử tốt khi qua giới hạn, nên ta tìm được các tập có chu vi nhỏ nhất. Sau đó định lý cấu trúc De Giorgi cho biết rằng rốt cuộc chu vi vẫn là một diện tích.

## Mục tiêu

Sau chương này bạn có thể:

- tính chu vi của một tập từ định nghĩa, và bằng diện tích của biên của nó;
- chứng minh rằng chu vi của một giới hạn không quá giới hạn dưới của các chu vi;
- xấp xỉ một tập có chu vi hữu hạn bằng các tập trơn, và tìm giới hạn của các tập có chu vi bị chặn;
- dùng công thức đối diện tích cho một hàm có biến phân bị chặn;
- chặn thể tích của một phần của một hình cầu bằng chu vi ở bên trong hình cầu;
- tìm biên rút gọn, các điểm mật độ $\frac12$ và biên cốt yếu (essential boundary) của một tập;
- chứng minh rằng một tập trông giống một nửa không gian ở gần một điểm của biên rút gọn của nó;
- dùng công thức Gauss-Green cho các tập không có biên trơn;
- chứng minh rằng các tập có chu vi nhỏ nhất tồn tại, và tính một tập như vậy trên một lưới.

## Kiến thức cần có

Từ N6: định lý Tonelli (@thm:fub-tonelli), các định lý hội tụ (@thm:mct-fatou, @thm:mct-dominated), điểm mật độ (@thm:ldiff-density, @thm:ldiff-lebesgue-differentiation), và độ đo Cantor (@prop:omeas-cantor-measure). Từ N11: các hàm được làm trơn và đạo hàm yếu (@prop:esb-constant), miền Lipschitz (@def:esb-lipschitz-domain, @lem:esb-one-chart), định lý Rellich-Kondrachov (@thm:esm-rellich-kondrachov), và các bất đẳng thức Sobolev và Poincaré với $p = 1$ (@cor:esm-sobolev-poincare, @prop:esm-isoperimetric). Từ N3: hàm Cantor (@prop:bv-cantor-function), định lý hàm ẩn (@thm:bder-implicit-function), và định lý Stone-Weierstrass (@thm:sw-stone-weierstrass). Từ G4: định lý Sard (@thm:pou-sard).

Từ Chương 1: các độ đo vectơ, biến phân toàn phần và giới hạn yếu-sao của chúng (@sec:hcov-vector-measures), điểm Lebesgue đối với một độ đo Radon (@cor:hcov-lebesgue-points), và mật độ (@thm:hcov-density-comparison, @cor:hcov-density-bounds). Từ Chương 3: diện tích của một đồ thị (@prop:arco-surfaces), các tập mức của một hàm Lipschitz (@prop:arco-level-sets), và tọa độ cực (@eq:arco-polar). Từ Chương 4: tập khả trường (@def:rcfb-rectifiable), mặt phẳng tiếp xúc xấp xỉ (@def:rcfb-tangent-plane), và định lý nói rằng các ảnh phóng to phẳng kéo theo tính khả trường (@thm:rcfb-measure).

Độ đo $\mathcal{H}^{n-1}$ được chuẩn hóa như trong @def:hcov-hausdorff, và với $n = 1$ nó đếm số điểm. Ta viết $|A|$ cho độ đo Lebesgue, $A \Delta B$ cho hiệu đối xứng, và $1_A$ cho hàm bằng $1$ trên $A$ và bằng $0$ ở những nơi khác. Hình cầu mở là $B(x, r)$ và hình cầu đóng là $\overline{B}(x, r)$. Thể tích của hình cầu đơn vị là $\omega_n$, và $\mu \llcorner A$ là thu hẹp của một độ đo $\mu$ lên $A$. Một hàm làm trơn $\rho_\varepsilon$ là một hàm trơn, chẵn, $\rho_\varepsilon \ge 0$, có tích phân $1$ và giá trong $\overline{B}(0, \varepsilon)$. Ta gọi một tập là *tập có chu vi nhỏ nhất* nếu chu vi của nó là giá trị nhỏ nhất trong một lớp.
