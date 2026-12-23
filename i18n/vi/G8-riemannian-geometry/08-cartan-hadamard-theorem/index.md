---
title: "Định lý Cartan-Hadamard"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/index.md
source_hash: "539d8cc8"
translator: agent
reviewed_by: ""
---

Xuất phát từ điểm giữa của một mặt yên ngựa và đi thẳng một đoạn dài $2$ theo mỗi hướng. Điểm cuối của các đoạn đường này tạo thành một đường cong đóng có độ dài $15.76$. Trong mặt phẳng, cũng các đoạn đường đó kết thúc trên một đường tròn có độ dài $4\pi \approx 12.57$. Trong @fig:chad-opening, ta thấy cả hai. Tensor độ cong có dấu $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên mặt cầu có $K > 0$ và mặt yên ngựa có $K < 0$.

::: figure fig:chad-opening {fig=g8-chad-opening width=1.0}
(a) Mặt $z = \frac{1}{2}(x^2 - y^2)$ với $16$ đường trắc địa có độ dài $2$ từ gốc tọa độ, và đường cong đóng gồm mọi điểm cuối như vậy. (b) Các hướng đó trong mặt phẳng. Đường cong trong (a) dài hơn đường tròn trong (b), vì $K < 0$ đẩy các đường trắc địa ra xa nhau.
:::

Trên một mặt cầu, các đường trắc địa từ một điểm gặp lại nhau, và điều này giới hạn kích thước và hình dạng của đa tạp. Nếu $K \le 0$ ở mọi nơi, độ cong không bao giờ làm cho các đường trắc địa từ một điểm gặp lại nhau. Nếu hai đường trong số đó gặp nhau, thì nguyên nhân chỉ có thể là tôpô. Định lý của Cartan và Hadamard phát biểu điều này một cách chính xác: ánh xạ mũ $\exp_p \colon T_pM \to M$ là một ánh xạ phủ. Vậy phủ phổ dụng là $\mathbb{R}^n$ xét như một đa tạp, và toàn bộ tôpô nằm trong nhóm cơ bản.

Các Mục 8.1 và 8.2 chứng minh định lý. Các Mục 8.3 và 8.4 nghiên cứu các đa tạp đơn liên có $K \le 0$: khoảng cách của chúng là lồi, và các tam giác của chúng mảnh hơn các tam giác trong mặt phẳng. Từ đó ta được các điểm bất động của các nhóm compact (8.5) và trục của các phép đẳng cự (8.6). Mục 8.7 rút ra một kết luận về nhóm: nếu $M$ compact và $K < 0$, thì các phần tử của $\pi_1(M)$ chỉ giao hoán với nhau nếu chúng nằm trong cùng một nhóm cyclic. Mục 8.8 thêm vào các điểm ở vô cực, và Mục 8.9 tính các tam giác và các tâm.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng $\exp_p$ là một ánh xạ phủ nếu $K \le 0$;
- chỉ ra rằng một đa tạp cho trước không có mêtric nào với $K \le 0$, hoặc không có mêtric nào với $K < 0$;
- chứng minh rằng khoảng cách giữa hai đường trắc địa là một hàm lồi theo thời gian;
- so sánh một tam giác với một tam giác trong mặt phẳng, và nói khi nào hai tam giác bằng nhau;
- tìm một điểm bất động của một nhóm compact các phép đẳng cự;
- tìm trục của một phép đẳng cự, và các dải phẳng giữa hai trục;
- mô tả các điểm ở vô cực của một đa tạp bằng các tia;
- giải tam giác trong $\mathbb{H}^2$, và tính tâm của một tập hữu hạn cùng với một cận cho sai số.

## Kiến thức cần có

Chương 5 của cuốn này: các trường Jacobi khi $K \le 0$, đạo hàm của $\exp_p$ và mật độ thể tích. Chương 6: định lý của Hopf và Rinow, các phép đẳng cự địa phương là ánh xạ phủ, các [[geodesic-ray|tia]], và các đường trắc địa đóng ngắn nhất. Các Chương 2 và 4: liên thông và độ cong của một tích. Chương 3: biến phân bậc nhất. Chương 1: các mô hình của $\mathbb{H}^n$. Từ G3: diện tích của một tam giác hyperbolic. Từ G5: các phủ, các phép biến đổi phủ, và đồng điều của các mặt cầu và của các đa tạp đóng.
