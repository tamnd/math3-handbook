---
title: "Định lý Gauss-Bonnet địa phương"
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/index.md
source_hash: "4e3c9410"
translator: agent
reviewed_by: ""
---

Một tam giác vẽ trên một quả bóng bằng ba cung của các đường tròn lớn có các góc cộng lại lớn hơn $\pi$. Gauss tìm ra chính xác phần dư: đó là tích phân của độ cong Gauss trên tam giác. Bonnet mở rộng kết quả cho các miền được bao bởi những đường cong bất kỳ, với độ cong trắc địa của biên là số hạng thứ ba. @fig:lgb-opening cho thấy một tam giác trắc địa trên mặt cầu đơn vị, cùng ba góc của nó.

::: figure fig:lgb-opening {fig=g3-lgb-opening width=0.6}
Một tam giác trắc địa trên mặt cầu đơn vị, được cắt ra bởi ba đường tròn lớn. Các góc của nó tại $A$, $B$ và $C$ vào khoảng $92^\circ$, $66^\circ$ và $72^\circ$. Tổng của chúng vượt $180^\circ$ khoảng $50^\circ$, tức $0.87$ tính theo radian, và $0.87$ là diện tích của tam giác được tô.
:::

Chương này chứng minh định lý Gauss-Bonnet địa phương: với một miền đơn $R$ của một mặt, được bao bởi một đường cong có góc,
$$ \oint \kappa_g\,ds + \iint_R K\,dA + \sum \theta_i = 2\pi , $$
trong đó các $\theta_i$ là các góc ngoài tại các đỉnh góc. Chứng minh lấy một hệ khung trên một bản đồ, đo sự quay của biên so với hệ khung đó, và dùng định lý Green để biến sự xoắn của hệ khung thành tích phân của $K$. Sau đó định lý cho tổng các góc của tam giác trắc địa, công thức Girard cho diện tích của một tam giác cầu, và góc quay của một vectơ được mang quanh một vòng kín. Nó cũng cho sự quay chậm của con lắc Foucault, và những giới hạn cho các đường trắc địa ở nơi $K \le 0$.

## Mục tiêu

Sau chương này bạn có thể:

- tính hệ khung của một bản đồ, các hàm liên thông $a$ và $b$ của nó, và độ cong trắc địa của một đường cong từ góc của tiếp tuyến so với hệ khung;
- nhận ra các miền đơn và các đa giác cong, và tìm các góc ngoài của chúng;
- phát biểu và chứng minh định lý Gauss-Bonnet địa phương, và kiểm tra nó trên các chỏm cầu và trên các đĩa của mặt phẳng;
- tìm tổng các góc của một đa giác trắc địa từ độ cong bên trong nó, và diện tích của một tam giác cầu từ các góc của nó;
- tính góc holonomy của một vòng kín như độ cong toàn phần bên trong nó, và giải thích tốc độ quay của con lắc Foucault;
- dùng định lý để loại trừ các đa giác trắc địa hai đỉnh và các đường trắc địa đóng bao các miền nơi $K \le 0$, và tìm $K$ tại một điểm từ holonomy của các vòng kín nhỏ.

## Kiến thức cần có

Từ Chương 2 bạn cần các hàm góc (@def:gpc-angle-function, @thm:gpc-lifting) và định lý quay tiếp tuyến cho đường cong có góc (@thm:gpc-hopf-piecewise). Từ Chương 3 đến Chương 6 bạn cần các bản đồ dương với pháp tuyến bản đồ (@eq:rsf-chart-normal), bản đồ chiếu nổi (@prop:rsf-stereographic), dạng cơ bản thứ nhất với diện tích của một miền (@def:ffm-area) và độ cong Gauss (@def:gcv-gauss-curvature). Từ Chương 8 bạn cần đạo hàm hiệp biến, các trường song song với phép chuyển song song, độ cong trắc địa và các đường trắc địa (@def:geo-covariant-derivative, @def:geo-parallel-transport, @def:geo-geodesic-curvature, @def:geo-geodesic). Từ cuốn N2 bạn cần định lý Green (@thm:green-general) và định lý đường cong Jordan (@thm:jordan-curve).
