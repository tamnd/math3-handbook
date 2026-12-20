---
title: Đối đồng điều de Rham
source: content/G4-manifolds/10-de-rham/index.md
source_hash: "4af1fa8d"
translator: agent
reviewed_by: ""
---

Một dạng đóng nhưng không khớp phát hiện một lỗ thủng. Dạng góc trên đường tròn, các dạng $d\theta$ và $d\varphi$ trên mặt xuyến và dạng diện tích trên mặt cầu đều đóng. Định lý Stokes chỉ ra rằng không dạng nào trong số đó là khớp, vì mỗi dạng có tích phân khác không trên một đường cong đóng hoặc một mặt đóng. Đối đồng điều de Rham là không gian vectơ các dạng đóng modulo các dạng khớp. Số chiều của nó, tức là các số Betti, đếm các lỗ thủng theo từng số chiều. @fig:drc-opening cho thấy ba ví dụ này.

::: figure fig:drc-opening {fig=g4-drc-opening width=1.0}
Các dạng đóng nhưng không khớp. (a) Đường tròn với dạng góc $d\theta$, được vẽ bằng các vạch cách đều nhau theo góc, và tích phân $2\pi$ của nó. (b) Mặt xuyến với hai vòng $a$ và $b$ của nó. Các dạng $d\theta$ và $d\varphi$ có tích phân $2\pi$ và $0$ trên $a$, và $0$ và $2\pi$ trên $b$. (c) Mặt cầu với thông lượng hướng ra ngoài của trường nghịch đảo bình phương, có $2$-dạng với tích phân $4\pi$ trên mỗi mặt cầu tâm tại gốc tọa độ.
:::

Mục 10.1 định nghĩa các nhóm de Rham, các ánh xạ cảm sinh và tích của các lớp, và tính cho đường tròn. Mục 10.2 chứng minh rằng các ánh xạ đồng luân cảm sinh cùng các ánh xạ, bằng một toán tử đồng luân, và suy ra bổ đề Poincaré. Mục 10.3 dựng dãy Mayer-Vietoris của một hợp của hai tập mở, và tính đồng cấu nối của nó cho đường tròn. Mục 10.4 tính cho các mặt cầu và mặt xuyến, và định nghĩa các số Betti và đặc trưng Euler.

Mục 10.5 tính cho các không gian xạ ảnh từ mặt cầu và chỉ ra rằng bậc cao nhất phát hiện tính định hướng được. Mục 10.6 định nghĩa bậc của một ánh xạ bằng tích phân, chứng minh rằng nó đếm các nghịch ảnh có tính dấu, và suy ra định lý quả cầu lông và định lý cơ bản của đại số. Mục 10.7 phát biểu định lý de Rham, định lý này đồng nhất các nhóm de Rham với đối đồng điều kỳ dị trên $\mathbb{R}$, và đối ngẫu Poincaré. Mục 10.8 chứng minh rằng đặc trưng Euler $V - E + F$ của G3 là tổng đan dấu của các số Betti, và đọc định lý Gauss-Bonnet như một đẳng thức giữa các lớp.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các nhóm de Rham bằng bổ đề Poincaré, tính bất biến đồng luân và dãy Mayer-Vietoris;
- tìm các nhóm de Rham của các mặt cầu, mặt xuyến, mặt, không gian xạ ảnh và các tập mở có lỗ thủng;
- xác định một dạng đóng có khớp hay không, qua các tích phân của nó trên các đường cong đóng và các mặt đóng;
- tính bậc của một ánh xạ bằng tích phân và bằng cách đếm các nghịch ảnh có tính dấu;
- chứng minh định lý quả cầu lông và định lý cơ bản của đại số bằng bậc;
- phát biểu định lý de Rham và đối ngẫu Poincaré, và dùng chúng để kiểm tra các số Betti;
- tính bằng máy tính các số Betti của các mặt được tam giác phân từ các ma trận biên, và bậc của các ánh xạ của $S^2$.

## Kiến thức cần có

Chương 8: dạng đóng và dạng khớp, phép kéo lùi, và công thức Cartan. Chương 9: định hướng, tích phân và định lý Stokes. Chương 4: phân hoạch đơn vị, đồng luân trơn, định lý Sard và bậc modulo $2$. Từ A2, không gian thương và dãy khớp. Từ N2, bổ đề Poincaré và tích phân trên các xích lập phương. Từ G3, đặc trưng Euler và định lý Gauss-Bonnet, cho @sec:drc-link-g3.
