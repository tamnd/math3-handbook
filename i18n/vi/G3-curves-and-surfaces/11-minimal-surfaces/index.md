---
title: "Mặt cực tiểu"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/index.md
source_hash: "d36fa4fc"
translator: agent
reviewed_by: ""
---

Nhúng một khung dây vào nước xà phòng rồi nhấc ra. Màng còn lại trên khung tự co lại cho tới khi không có thay đổi nhỏ nào làm diện tích của nó nhỏ đi. Chương này nghiên cứu các mặt là tới hạn đối với diện tích theo nghĩa này, các mặt cực tiểu. Mục đầu tiên chứng tỏ rằng chúng chính là các mặt có độ cong trung bình $H = 0$. Một màng trên một khung không phẳng có trong @fig:msf-opening, cạnh các lát cắt của cùng mặt đó được tìm bằng một chương trình máy tính.

::: figure fig:msf-opening {fig=g3-msf-opening width=1.0}
Trái: một khung dây trên biên của một hình vuông, với các độ cao $x^2 - y^2$, và mặt cực tiểu mà một màng xà phòng tạo ra trên nó. Phải: có màu là các lát cắt của cùng mặt đó trên các đường thẳng $y = 0$ và $x = 0$, được tính bằng phép nới lỏng trên một lưới $32 \times 32$ ô vuông. Màu đen là các lát cắt $z = x^2$ và $z = -y^2$ của mặt yên ngựa $z = x^2 - y^2$. Màng phẳng hơn mặt yên ngựa: nó nằm dưới mặt yên ngựa trên $y = 0$ và nằm trên nó trên $x = 0$.
:::

Các ví dụ đầu tiên là cổ điển. Mặt dây xích là mặt tròn xoay cực tiểu duy nhất, mặt đinh ốc là mặt kẻ cực tiểu duy nhất ngoài mặt phẳng, và Scherk cùng Enneper tìm ra thêm hai mặt nữa trong thế kỷ mười chín. Trong tọa độ đẳng nhiệt, một mặt là cực tiểu khi và chỉ khi các hàm tọa độ của nó là điều hòa. Điều này biến việc nghiên cứu mặt cực tiểu thành giải tích phức. Các công thức Weierstrass-Enneper dựng một mặt cực tiểu từ hai hàm $f$ và $g$, và ta dùng chúng với các đa thức. Chúng cho thấy mặt dây xích uốn thành mặt đinh ốc qua một họ các mặt cực tiểu có cùng mêtric, và ánh xạ Gauss của một mặt cực tiểu là bảo giác. Mục cuối phát biểu các định lý của Douglas và Radó và của Bernstein, và tính các đồ thị cực tiểu bằng phép nới lỏng.

## Mục tiêu

Sau chương này bạn có thể:

- tính biến phân thứ nhất của diện tích, và chứng tỏ một mặt là tới hạn đối với diện tích khi và chỉ khi $H = 0$;
- dẫn ra phương trình mặt cực tiểu cho đồ thị, và kiểm tra rằng mặt dây xích, mặt đinh ốc, mặt Scherk và mặt Enneper là cực tiểu;
- chứng minh rằng mặt dây xích là mặt tròn xoay cực tiểu duy nhất, và tìm các mặt dây xích đi qua hai vòng tròn;
- chứng minh rằng một mặt trong tọa độ đẳng nhiệt là cực tiểu khi và chỉ khi các hàm tọa độ của nó là điều hòa, rằng mặt cực tiểu có tọa độ đẳng nhiệt, và rằng không có mặt cực tiểu compact nào;
- dựng các mặt cực tiểu từ dữ liệu Weierstrass bằng các công thức của Weierstrass và Enneper, và tính mêtric, pháp tuyến và độ cong của chúng;
- chứng minh rằng $K \le 0$ trên một mặt cực tiểu và ánh xạ Gauss của nó là bảo giác nơi $K \ne 0$, và tính độ cong toàn phần;
- giải phương trình mặt cực tiểu trên một lưới bằng phép nới lỏng, và ước lượng sai số của phương pháp.

## Kiến thức cần có

Bạn cần mặt chính quy và đồ thị địa phương (@def:rsf-regular-surface, @prop:rsf-local-graph), phép chiếu nổi (@eq:rsf-stereo) và mặt Enneper như một bản đồ (@eq:rsf-enneper). Từ Chương 4 bạn cần dạng cơ bản thứ nhất và diện tích (@def:ffm-area), tọa độ đẳng nhiệt (@def:ffm-isothermal, @thm:ffm-isothermal-existence) và các phép đẳng cự địa phương (@thm:ffm-isometry-criterion). Từ Chương 5 bạn cần ánh xạ Gauss, dạng cơ bản thứ hai (@lem:gmap-second-form-coefficients) và độ cong trung bình, và từ Chương 6 các công thức cho $H$ và $K$ trong một bản đồ (@thm:gcv-formulas). Từ cuốn N2 bạn cần [[harmonic-function|hàm điều hòa]] và nguyên lý cực đại của chúng (@prop:hder-no-interior-max), [[laplacian|toán tử Laplace]], bổ đề Poincaré (@thm:poincare-lemma) và nhân tử Lagrange. Số phức và đa thức với hệ số phức là đủ cho @sec:msf-weierstrass. Hàm chỉnh hình chỉ xuất hiện trong các nhận xét.
