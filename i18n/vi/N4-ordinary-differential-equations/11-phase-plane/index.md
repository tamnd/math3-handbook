---
title: "Mặt phẳng pha"
source: content/N4-ordinary-differential-equations/11-phase-plane/index.md
source_hash: "99253e6e"
translator: agent
reviewed_by: ""
---

Một con lắc không có ma sát tuân theo $x'' = -\sin x$, và không có công thức nào bằng các hàm sơ cấp cho các nghiệm của nó. Dù vậy, @fig:phpl-opening cho thấy tất cả các nghiệm cùng một lúc. Mỗi đường cong là một quỹ đạo trong mặt phẳng của góc $x$ và vận tốc $y = x'$. Các đường cong đóng là những lần đung đưa qua lại, các đường cong lượn sóng ở phía trên và phía dưới là những vòng quay qua đỉnh, và các đường cong màu nhấn đi qua các điểm yên ngựa tại $(\pm\pi, 0)$ ngăn cách hai kiểu chuyển động. Chương này dạy cách vẽ một bức tranh như vậy cho một hệ $x' = f(x, y)$, $y' = g(x, y)$ từ các phương trình, và cách chứng minh điều mà bức tranh cho thấy.

::: figure fig:phpl-opening {fig=n4-phpl-opening width=1.0}
Các quỹ đạo của con lắc $x' = y$, $y' = -\sin x$ trên $[-3\pi, 3\pi] \times [-3, 3]$. Các quỹ đạo đóng bao quanh các điểm nghỉ $(2k\pi, 0)$ (chấm). Các đường phân lưu (màu nhấn) nối các điểm yên ngựa $((2k + 1)\pi, 0)$ (vòng tròn rỗng) trên mức $\tfrac12 y^2 - \cos x = 1$. Bên ngoài chúng, con lắc quay qua đỉnh: sang phải ở phía trên trục, sang trái ở phía dưới trục.
:::

Chương 2 đã vẽ chân dung pha của các hệ tuyến tính, và Chương 3 đã chứng minh rằng các quỹ đạo không cắt nhau. Chương 9 và Chương 10 nghiên cứu từng điểm cân bằng một, bằng tuyến tính hóa của nó và bằng các hàm Lyapunov. Ở đây ta nhìn toàn bộ mặt phẳng. Các đường đẳng khuynh không cắt mặt phẳng thành những miền mà trên đó trường hướng vào một góc phần tư cố định. Với một hạt trong một giếng thế và với vật săn mồi và con mồi của Lotka và Volterra, một tích phân đầu cho thấy các quỹ đạo là những đường cong đóng, và một tích phân cho chu kỳ của chúng. Chỉ số của một đường cong đếm số vòng quay của trường dọc theo đường cong đó. Nó là một số nguyên không thay đổi khi ta biến dạng đường cong, nên nó cho những sự kiện toàn cục từ những sự kiện địa phương: mỗi quỹ đạo tuần hoàn bao quanh các điểm cân bằng có tổng chỉ số bằng $1$. Cuối cùng, tiêu chuẩn của Bendixson và Dulac loại trừ các quỹ đạo tuần hoàn bằng định lý Green. Chương 12 sau đó chứng minh định lý Poincaré-Bendixson, định lý tìm ra các quỹ đạo tuần hoàn.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ tay chân dung pha của một hệ phẳng từ các điểm cân bằng, loại của chúng, các đường đẳng khuynh không và hướng của trường trong mỗi miền, rồi kiểm tra nó bằng một chương trình;
- dùng năng lượng của $x'' = -V'(x)$ để đọc chân dung pha từ đồ thị của $V$, và tính chu kỳ của một quỹ đạo đóng dưới dạng một tích phân;
- chứng minh rằng mọi quỹ đạo của hệ Lotka-Volterra trong góc phần tư mở đều đóng, và tính giá trị trung bình của các quần thể trên một chu kỳ;
- tính chỉ số của một đường cong đóng, chứng minh rằng nó không đổi dưới một phép đồng luân tránh các điểm cân bằng, và tính nó dưới dạng một tổng các góc quay;
- tìm chỉ số của mỗi loại điểm cân bằng, và dùng định lý về tổng để chứng tỏ rằng một quỹ đạo tuần hoàn phải bao quanh các điểm cân bằng có tổng chỉ số bằng $1$;
- loại trừ các quỹ đạo tuần hoàn của các hệ gradient và bằng một hàm Dulac.

## Kiến thức cần có

Từ Chương 2 bạn cần các loại hệ tuyến tính phẳng (@thm:lsys-classification), từ Chương 3 các quỹ đạo (@def:exu-orbit, @prop:exu-orbits-disjoint) và các tích phân đầu (@def:exu-first-integral, @ex:exu-pendulum-energy), và từ Chương 1 phương pháp Runge-Kutta (@alg:foe-rk4). Tuyến tính hóa của Chương 9 quyết định loại của một điểm cân bằng, và ta dùng nó ở dạng đó. Từ N2 bạn cần số vòng quấn (@def:winding-number, @thm:winding-integer), định lý đường cong Jordan (@thm:jordan-curve) và định lý Green ở dạng thông lượng (@prop:green-flux-form).
