---
title: "Đi tiếp từ đây"
source: content/G3-curves-and-surfaces/99-back/04-g3-where-next.md
source_hash: "ac88c34b"
translator: agent
reviewed_by: ""
---

Giờ bạn đã tính được độ cong và độ xoắn của một đường cong trong không gian và độ cong của một đường cong phẳng, và bạn biết các định lý toàn cục về đường cong phẳng đóng. Trên một mặt, bạn tính được hai dạng cơ bản, các độ cong chính, $K$ và $H$. Bạn biết rằng $K$ chỉ phụ thuộc vào mêtric, và bạn tìm được các đường trắc địa và tính toán được với phép vận chuyển song song. Bạn đã chứng minh định lý Gauss-Bonnet, $\iint_S K\,dA = 2\pi\chi(S)$, và đã dùng nó để nối độ cong với giống, với trường vectơ và với lưới tam giác. Nhiều tập của cẩm nang này bắt đầu từ đây.

## G8 Hình học Riemann

G8 bỏ không gian $\mathbb{R}^3$ bao quanh mặt và chỉ giữ lại mêtric, như Chương 7 gợi ý. Một mêtric Riemann trên một đa tạp có số chiều bất kỳ thay cho dạng cơ bản thứ nhất, và đạo hàm hiệp biến của Chương 8 trở thành liên thông Levi-Civita. Độ cong Gauss trở thành tensor độ cong và độ cong thiết diện. Đường trắc địa, ánh xạ mũ và định lý Hopf-Rinow của Chương 12 trở lại trong mọi số chiều. @sec:geo-polar-curvature đo $K$ bằng chu vi của một đường tròn trắc địa nhỏ, và trong G8 thể tích của một quả cầu nhỏ đo độ cong vô hướng theo cùng cách đó. Các định lý so sánh của Bonnet và Myers và của Cartan và Hadamard mở rộng các kết quả của Chương 12 về mặt có độ cong không đổi. G8 cần G3, G4 và G5.

## G4 Đa tạp

Các mặt chính quy của Chương 3 là các đa tạp con số chiều $2$ trong $\mathbb{R}^3$. G4 định nghĩa đa tạp chỉ bằng các bản đồ của nó, và xây dựng không gian tiếp xúc, trường vectơ và dạng vi phân trên đó. Định lý Stokes của nó chứa định lý Green mà Chương 9 đã dùng cho định lý Gauss-Bonnet địa phương. G4 cũng chứng minh rằng mọi mặt compact trong $\mathbb{R}^3$ đều định hướng được, điều mà Chương 10 đã lấy từ tôpô, và phát biểu định lý của Cairns và Whitehead rằng mọi đa tạp trơn đều có một phép tam giác phân. G4 cần G1 Tôpô, A2 và N2.

## G5 Tôpô đại số

Chương 10 đã chứng minh rằng $\chi$ không phụ thuộc vào phép tam giác phân, bằng định lý Gauss-Bonnet và do đó bằng một mêtric, và đã phát biểu định lý phân loại mặt compact. G5 chứng minh, không cần mêtric, rằng $\chi$ như nhau với các mặt đồng phôi. Nó cũng chứng minh sự phân loại sai khác một phép đồng phôi, và G9 chứng minh sự phân loại sai khác một vi phôi. Chỉ số quay của Chương 2 là bậc của một ánh xạ từ đường tròn vào đường tròn. G5 định nghĩa bậc của mọi ánh xạ giữa các mặt compact đã định hướng. Khi đó $\iint_S K\,dA$ bằng $4\pi$ nhân với bậc của ánh xạ Gauss, và định lý Poincaré-Hopf của Mục 10.6 trở thành một phát biểu về lớp Euler. G5 cần G1 và A4.

## G11 Các lớp đặc trưng

Định lý Gauss-Bonnet có một dạng cho mọi đa tạp Riemann compact đã định hướng có số chiều chẵn, đó là định lý Chern-Gauss-Bonnet. Tích phân của một đa thức theo độ cong, gọi là Pfaffian, bằng một bội cố định của $\chi$. G11 xây dựng lớp Euler, các lớp Chern và các lớp Pontryagin từ độ cong của một liên thông, và chứng minh rằng tích phân của chúng không phụ thuộc vào mêtric. G11 cần G5 và G8.

## N5 Giải tích phức và G6 Mặt Riemann

Chương 11 đã dùng tọa độ đẳng nhiệt, trong đó mêtric là $\lambda^2(du^2 + dv^2)$, và các công thức Weierstrass-Enneper, vốn tạo ra một mặt cực tiểu từ dữ liệu chỉnh hình. Mọi mặt đã định hướng đều có tọa độ đẳng nhiệt, và các phép đổi tọa độ giữa chúng là chỉnh hình, nên mọi mặt đã định hướng là một mặt Riemann. N5 cung cấp công cụ cho hàm chỉnh hình. G6 chứng minh định lý đơn trị hóa: mọi mặt Riemann compact có giống $g \ge 2$ đều có một mêtric với $K = -1$ trong lớp bảo giác của nó. Định lý Gauss-Bonnet cho thấy dấu của hằng số này phải là dấu của $\chi$. G6 cần N5, G4 và G5.

## G26 Hình học lồi

Chương 2 đã chứng minh bất đẳng thức đẳng chu và định lý bốn đỉnh, và các bài tập của Chương 6 đã tìm diện tích của các mặt song song của một đa diện lồi. G26 nghiên cứu các vật thể lồi trong mọi số chiều. Bất đẳng thức Brunn-Minkowski cho bất đẳng thức đẳng chu trong $\mathbb{R}^n$, và bài toán Minkowski tìm một vật thể lồi khi biết độ cong Gauss của nó như một hàm của pháp tuyến. G26 cần N6 Độ đo.

## Các tập khác

G20 Dòng hình học di chuyển một đường cong hoặc một mêtric theo độ cong của nó. Dòng rút ngắn đường cong làm cho mọi đường cong phẳng đóng đơn trở nên lồi rồi tròn, và dòng Ricci trên một mặt compact làm cho $K$ không đổi. G20 cần G8 và N11. N4 Phương trình vi phân thường chứng minh các định lý về sự tồn tại và về sự phụ thuộc vào dữ kiện ban đầu mà Chương 1 và Chương 8 đã dùng cho các phương trình Frenet và cho đường trắc địa. G1 Tôpô cung cấp tính compact và tính liên thông mà Chương 10 cần, và là bước đầu tiên để đến G4 và G5.

## Bắt đầu từ đâu

Nếu bạn muốn tìm hiểu độ cong trong số chiều cao hơn, hãy đọc G4 rồi G8. Nếu các định lý toàn cục của Chương 10 làm bạn quan tâm nhất, hãy đọc G5 rồi G11. Nếu bạn thích mặt cực tiểu và tọa độ đẳng nhiệt, hãy đọc N5 rồi G6. Nếu bạn thích các đường cong phẳng đóng của Chương 2, hãy đọc N6 rồi G26.
