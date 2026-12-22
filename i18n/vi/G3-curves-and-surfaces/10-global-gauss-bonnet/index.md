---
title: "Phép tam giác phân, đặc trưng Euler và định lý Gauss-Bonnet toàn cục"
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/index.md
source_hash: "ad44ed7f"
translator: agent
reviewed_by: ""
---

Chương 6 đã tìm độ cong toàn phần $\iint K\,dA$ của hai mặt: $4\pi$ cho một mặt cầu bán kính bất kỳ, và $0$ cho một mặt xuyến tròn xoay kích thước bất kỳ. Không số nào phụ thuộc vào kích thước hay hình dạng, và các lưới ở mục cuối của chương đó cho đúng hai số này tới chữ số cuối cùng. Chương này giải thích vì sao. Định lý Gauss-Bonnet địa phương của Chương 9 đúng cho một miền nhỏ trong một bản đồ. Hãy cắt một mặt compact thành các tam giác nhỏ, áp dụng định lý địa phương cho từng tam giác rồi cộng lại. Độ cong trắc địa của các cạnh triệt tiêu lẫn nhau, các góc tại các đỉnh cộng lại thành bội của $2\pi$, và phần còn lại là một phép đếm số đỉnh, số cạnh và số tam giác. @fig:ggb-opening cho thấy kết quả với ba mặt.

::: figure fig:ggb-opening {fig=g3-ggb-opening width=1.0}
Một mặt cầu, một mặt xuyến và một mặt có hai lỗ. Dưới mỗi mặt: đặc trưng Euler $\chi$ của nó và độ cong toàn phần $\iint K\,dA = 2\pi\chi$ của nó. Mỗi mặt được vẽ bằng một màu ở nơi $K > 0$ và bằng màu thứ hai ở nơi $K < 0$, quanh các lỗ. Một mặt có nhiều lỗ hơn thì có nhiều độ cong âm hơn.
:::

Phép đếm đó là đặc trưng Euler $\chi = V - E + F$. Euler phát hiện rằng nó bằng $2$ với mọi khối đa diện lồi. Định lý của Gauss và Bonnet nói rằng $\iint_S K\,dA = 2\pi\chi(S)$ với mọi mặt compact đã định hướng. Vế trái là hình học: nó thay đổi tại mỗi điểm khi mặt bị uốn. Vế phải là tôpô: nó là một số nguyên hoàn toàn không thay đổi. Vậy khi bạn làm móp một mặt cầu, độ cong mà vết móp lấy đi ở một chỗ sẽ xuất hiện trở lại ở chỗ khác. Cùng định lý đó đếm các không điểm của một trường vectơ trên một mặt, kèm theo chỉ số của chúng, và nó đúng chính xác cho một khối đa diện, nơi nó là định lý Descartes về khuyết góc.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các miền chính quy và các phép tam giác phân của chúng, và tam giác phân mặt cầu, mặt xuyến và các mặt có giống cao hơn;
- tính đặc trưng Euler của một phép tam giác phân, chứng minh rằng một phép chia nhỏ không làm thay đổi nó, và chứng minh công thức Euler cho các khối đa diện lồi;
- phát biểu và chứng minh định lý Gauss-Bonnet cho một miền chính quy và cho một mặt compact đã định hướng, và dùng nó để tìm độ cong toàn phần;
- suy ra rằng đặc trưng Euler không phụ thuộc vào phép tam giác phân, và rút ra các hệ quả về dấu của độ cong và về các đường trắc địa đóng;
- liên hệ giống của một mặt với đặc trưng Euler của nó, và phát biểu định lý phân loại các mặt compact định hướng được;
- tính chỉ số của một không điểm cô lập của một trường vectơ, và chứng minh định lý Poincaré và Hopf cùng định lý quả cầu lông;
- chứng minh định lý Descartes và định lý Gauss-Bonnet rời rạc, và kiểm tra chúng bằng máy tính trên các lưới có giống từ $0$ đến $3$.

## Kiến thức cần có

Bạn cần định lý Gauss-Bonnet địa phương (@thm:lgb-gauss-bonnet) với các miền đơn (@def:lgb-simple-region), các đa giác cong (@def:lgb-curvilinear-polygon) và các góc ngoài của chúng (@def:lgb-exterior-angle) từ Chương 9, và bổ đề hệ khung (@lem:lgb-frame). Từ Chương 8 bạn cần đạo hàm hiệp biến dọc một đường cong, độ cong trắc địa và các đường trắc địa. Từ Chương 6 bạn cần độ cong Gauss (@def:gcv-gauss-curvature), và độ cong toàn phần (@def:gcv-total-curvature) của mặt cầu và mặt xuyến (@prop:gcv-torus-total). Bạn cũng cần điểm eliptic của một mặt compact (@thm:gcv-compact-elliptic) và khuyết góc của một lưới (@def:gcv-angle-defect). Từ Chương 3 bạn cần các mặt định hướng được (@def:rsf-orientable). Từ cuốn N2 bạn cần định lý Green (@thm:green-general) và số vòng quấn của một đường cong phẳng (@def:winding-number).
