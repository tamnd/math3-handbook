---
title: Phân bố và định lý Frobenius
source: content/G4-manifolds/11-frobenius/index.md
source_hash: "8a0ab12f"
translator: agent
reviewed_by: ""
---

Một trường vectơ cho một đường thẳng tại mỗi điểm, và Chương 5 đã chỉ ra rằng các đường thẳng này luôn tiếp xúc với các đường cong. Một trường mặt phẳng thì đòi hỏi các mặt. Các mặt phẳng nằm ngang $dz = 0$ của $\mathbb{R}^3$ tiếp xúc với các mặt phẳng $z = c$. Các mặt phẳng $\ker(dz - y \, dx)$ nghiêng dần khi $y$ tăng, và không có mặt nào, dù nhỏ đến đâu, tiếp xúc với chúng. @fig:frb-opening vẽ hai trường mặt phẳng này. Định lý Frobenius nói rằng móc Lie quyết định giữa hai trường hợp đó.

::: figure fig:frb-opening {fig=g4-frb-opening width=1.0}
Hai trường mặt phẳng trong $\mathbb{R}^3$. (a) Các mặt phẳng nằm ngang $dz = 0$ tại một lưới điểm, xếp chồng thành các mặt $z = c$. (b) Các mặt phẳng $\ker(dz - y \, dx)$ tại cùng các điểm đó. Mỗi mặt phẳng chứa hướng của $\partial/\partial y$, và độ dốc của nó theo hướng của $x$ là $y$, nên các mặt phẳng xoay khi $y$ tăng. Không có mặt nào tiếp xúc với chúng.
:::

Mục 11.1 định nghĩa phân bố, tức là một trường trơn các $k$-phẳng, và đưa ra các ví dụ của chương. Mục 11.2 định nghĩa đa tạp tích phân và phân bố đối hợp, và chứng minh rằng một phân bố có các đa tạp tích phân thì đối hợp. Với hạt nhân của một $1$-dạng $\theta$, mục này biến tính đối hợp thành phương trình $\theta \wedge d\theta = 0$. Mục 11.3 chứng minh định lý Frobenius bằng quy nạp từ định lý hộp dòng của Chương 5, và chứng minh rằng các trường độc lập giao hoán với nhau là các trường tọa độ.

Mục 11.4 dán các đa tạp tích phân thành các lá của một phân lá. Các ví dụ của mục là các mặt cầu quanh gốc tọa độ, các đường Kronecker trên mặt xuyến và phân lá Reeb của xuyến đặc. Mục 11.5 áp dụng định lý cho các phương trình vi phân toàn phần $u_x = f$, $u_y = g$. Mục 11.6 chuyển sang trường hợp định lý không áp dụng được: các mặt phẳng của một chiếc xe vừa chạy vừa lái, và định lý Chow nói rằng các móc cho phép chiếc xe đạt tới mọi vị trí.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một trường mặt phẳng có đối hợp hay không, bằng các móc của một khung địa phương hoặc bằng $\theta \wedge d\theta = 0$;
- chứng minh định lý Frobenius từ định lý hộp dòng, và tìm các bản đồ phẳng trong các ví dụ;
- nắn thẳng một họ các trường độc lập giao hoán thành các trường tọa độ;
- mô tả các lá của phân lá bởi các mặt cầu, phân lá bởi các đường Kronecker và phân lá Reeb;
- giải một phương trình vi phân toàn phần tương thích $u_x = f$, $u_y = g$, và kiểm tra điều kiện tương thích;
- tính chuyển động sang ngang của một chiếc xe đang đỗ như một móc, và phát biểu định lý Chow;
- kiểm tra tính đối hợp và đi theo các trường mặt phẳng bằng máy tính.

## Kiến thức cần có

Chương 5: dòng, móc Lie, độ hở của bốn dòng, các dòng giao hoán và định lý hộp dòng. Chương 3: đa tạp con dìm, định lý hạng và đường thẳng trù mật trên mặt xuyến. Chương 6: phân thớ con. Chương 8: đạo hàm ngoài và công thức bất biến của nó. Chương 10: bổ đề Poincaré. Từ N2, các $1$-dạng đóng và tính bằng nhau của các đạo hàm riêng hỗn hợp.
