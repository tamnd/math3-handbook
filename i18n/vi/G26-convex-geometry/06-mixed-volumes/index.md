---
title: "Thể tích hỗn hợp và công thức Steiner"
source: content/G26-convex-geometry/06-mixed-volumes/index.md
source_hash: "4c2d3a5d"
translator: agent
reviewed_by: ""
---

Đặt một hình cầu bán kính $t$ quanh mỗi điểm của hình lập phương đơn vị trong $\mathbb{R}^3$. Hợp của các hình cầu này là vật thể song song $Q + tB$, và thể tích của nó là
$$ \operatorname{vol}(Q + tB) = 1 + 6t + 3\pi t^2 + \frac{4\pi}{3} t^3 . $$
Vật thể này chia thành hình lập phương, sáu tấm trên các mặt, mười hai phần tư hình trụ dọc theo các cạnh và tám phần tám hình cầu tại các đỉnh, như trong @fig:mixv-cube. Vậy các hệ số $1$, $6$ và $3\pi$ đo thể tích, bề mặt và các cạnh của hình lập phương.

::: figure fig:mixv-cube {fig=g26-mixv-cube width=0.9}
(a) Hình vuông $Q = [0, 1]^2$ và $Q + tB$, được cắt thành $Q$, bốn hình chữ nhật diện tích $t$ và bốn phần tư hình tròn. (b) Hình lập phương $Q = [0, 1]^3$ và, gần một đỉnh, các phần của $Q + tB$: ba tấm trên các mặt, ba phần tư hình trụ dọc theo các cạnh và một phần tám hình cầu tại đỉnh.
:::

Chương này chứng minh rằng với mỗi vật thể lồi $K$, thể tích của $K + tB$ là một đa thức theo $t$. Đây là công thức Steiner. Các hệ số của nó là những trường hợp riêng của các thể tích hỗn hợp của Minkowski. Với các vật thể lồi $K_1, \dots, K_m$, thể tích của $\lambda_1 K_1 + \dots + \lambda_m K_m$ là một đa thức thuần nhất bậc $n$ theo các số $\lambda_i \ge 0$, và thể tích hỗn hợp $V(K_1, \dots, K_n)$ là một hệ số của đa thức đó. Ta chứng minh điều này trước hết cho các đa diện lồi, bằng quy nạp theo số chiều và theo các mặt tối đa của một tổng, rồi cho mọi vật thể bằng một phép lấy giới hạn.

Thể tích hỗn hợp tuân theo những quy tắc đơn giản. Nó đối xứng, tuyến tính theo mỗi vật thể, đơn điệu và liên tục, và nó dương khi và chỉ khi các vật thể chứa những đoạn thẳng theo các hướng độc lập. Với các hộp, nó cho vĩnh thức của một ma trận, và với các tổng của đoạn thẳng, nó cho các tổng của định thức. Thể tích hỗn hợp cũng đếm nghiệm: định lý Bernstein, mà ta phát biểu không chứng minh, chặn số không điểm chung của $n$ đa thức $n$ biến bởi một thể tích hỗn hợp của các đa diện Newton của chúng.

Thể tích hỗn hợp $V(K_1, \dots, K_{n-1}, L)$ là tích phân của $h_L$ theo một độ đo trên mặt cầu, gọi là độ đo diện tích hỗn hợp. Từ độ đo này ta có diện tích mặt của mọi vật thể lồi và các thể tích nội tại. Nó cũng cho công thức Cauchy về diện tích trung bình của bóng và công thức Kubota về thể tích trung bình của hình chiếu. Mục cuối tính độ đo diện tích của một vật thể trơn từ các đạo hàm cấp hai của hàm tựa của nó.

## Mục tiêu

Sau chương này bạn có thể:

- tính thể tích của một vật thể từ các mặt tối đa của nó, và chứng minh rằng diện tích của các mặt tối đa cân bằng nhau;
- chứng minh rằng thể tích của một tổng các vật thể là một đa thức, và tìm các thể tích hỗn hợp bằng các tổng đan dấu;
- dùng các quy tắc cho thể tích hỗn hợp, quyết định khi nào một thể tích hỗn hợp dương, và chứng minh bất đẳng thức thứ nhất của Minkowski;
- tính thể tích hỗn hợp của các hộp, của các zonotope và của các đa giác, và so sánh cận Bernstein với số không điểm thật sự của một hệ;
- mô tả các độ đo diện tích hỗn hợp và giá trị của chúng cho các đa diện lồi và cho hình cầu;
- tính các tích phân quermass và các thể tích nội tại của các hộp, của các đa diện lồi và của hình cầu, và chứng minh rằng các thể tích nội tại không phụ thuộc vào không gian chứa vật thể;
- tìm diện tích mặt và các thể tích nội tại dưới dạng trung bình của thể tích các hình chiếu;
- tính thể tích và các thể tích hỗn hợp của các vật thể trơn từ các đạo hàm cấp hai của hàm tựa.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần các bao lồi, các bao afin và phần trong tương đối (@prop:cvxh-combinations, @def:cvxh-affine-hull, @def:cvxh-relative-interior, @prop:cvxh-relative-interior) và điểm gần nhất (@prop:cvxh-nearest). Từ Chương 2 bạn cần các vật thể lồi, tổng và hàm tựa của chúng (@def:cbod-convex-body, @def:cbod-minkowski-sum, @def:cbod-support-function, @def:cbod-width, @thm:cbod-support, @prop:cbod-support-rules). Bạn cũng cần khoảng cách giữa các vật thể và tính liên tục của thể tích (@prop:cbod-metric, @prop:cbod-volume), phép xấp xỉ bằng đa diện lồi và bằng vật thể trơn (@thm:cbod-polytopes, @thm:cbod-smooth-approximation, @prop:cbod-differences), và các mặt của một tổng (@cor:cbod-face-sum, @cor:cbod-gradient). Từ Chương 3 bạn cần các đa diện lồi, các mặt và các mặt tối đa của chúng (@def:pltp-face, @prop:pltp-faces, @thm:pltp-facets) và các zonotope (@def:pltp-zonotope). Từ Chương 5 bạn cần biến phân thứ nhất của thể tích (@thm:brmk-first) và dung lượng Minkowski (@def:brmk-content).

Từ N2 bạn cần thể tích của hình cầu (@thm:volume-ball), quy tắc Euler cho các hàm thuần nhất (@prop:euler-homogeneous) và định lý hàm ngược (@thm:inverse-function). Từ N3 bạn cần định lý Stone-Weierstrass (@thm:sw-stone-weierstrass). Từ N6 bạn cần độ đo Lebesgue cùng các phép co giãn của nó (@prop:omeas-dilation) và các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini). Bạn cũng cần các phép đổi biến (@thm:cvar-linear, @prop:cvar-rotation, @thm:cvar-change-of-variables), độ đo mặt trên mặt cầu và tọa độ cực (@def:cvar-surface-measure, @thm:cvar-polar, @prop:cvar-sphere-area), và định lý Riesz cùng các phần bổ sung của nó (@thm:rmk-riesz, @thm:rmk-regular, @def:rmk-weak-convergence). Mục 6.6 xây dựng độ đo bất biến trên nhóm các phép quay (@lem:mixv-rotation-measure) bằng các định lý Tonelli và Fubini, nên chương này không cần độ đo Haar của N6.
