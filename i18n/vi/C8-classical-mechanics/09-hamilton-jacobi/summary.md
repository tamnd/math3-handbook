---
title: "Tóm tắt"
source: content/C8-classical-mechanics/09-hamilton-jacobi/summary.md
source_hash: "58347b13"
translator: agent
reviewed_by: ""
---

- Một hàm $S(q, P)$ có đạo hàm hỗn hợp khả nghịch sinh ra một ánh xạ chính tắc gần mỗi điểm bằng $p = \partial S/\partial q$, $Q = \partial S/\partial P$ (@prop:hjac-generating). Các ánh xạ gần ánh xạ đồng nhất có loại này. Ánh xạ đồng nhất không có hàm $S(q, Q)$ nào (@prop:hjac-types).
- Nếu $S$ phụ thuộc $t$, hàm Hamilton mới là $H + \partial S/\partial t$ (@prop:hjac-time).
- Một tích phân đầy đủ của phương trình Hamilton-Jacobi có $n$ tham số. Nó cho mọi chuyển động gần một điểm mà không cần phương trình vi phân nào (@thm:hjac-jacobi).
- Tác dụng dọc theo các chuyển động từ một điểm xuất phát cố định thỏa mãn $d\mathcal{S} = p\,dq - H\,dt$ (@thm:hjac-principal-function), trong đó động lượng đầu là một hàm trơn của điểm cuối $(q, t)$. Hàm đặc trưng thỏa mãn $dW = p\,dq + t\,dE$.
- Với một chuỗi lồng nhau và với một số thương, ta tách biến được (@prop:hjac-separation). Khi đó chuyển động suy ra bằng các tích phân (@alg:hjac-quadrature).
- Trong các biến Delaunay $H = -mk^2/(2\Lambda^2)$, và chỉ $\ell$ thay đổi (@prop:hjac-delaunay). Chúng không dùng được cho các quỹ đạo tròn và cho các quỹ đạo trong mặt phẳng $x_3 = 0$.
- Bài toán hai tâm cố định tách biến được trong tọa độ eliptic, và các elip và hypebol cùng tiêu điểm giới hạn các quỹ đạo (@prop:hjac-two-centers).
- Các chuyển động có động lượng $dS$ là các tia vuông góc với các mặt sóng $S = \text{const}$ trong mêtric của động năng. Ở nơi $S$ trơn, chúng là các đường cong ngắn nhất đối với mêtric Jacobi (@prop:hjac-fronts).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | một hàm sinh, hoặc một tích phân đầy đủ | @sec:hjac-opening |
| $K$ | hàm Hamilton trong các tọa độ mới | @sec:hjac-equation |
| $\mathcal{S}$ | hàm chính Hamilton | @sec:hjac-principal-function |
| $W$ | hàm đặc trưng Hamilton | @sec:hjac-principal-function |
| $w_j$ | một động lượng đã tách | @sec:hjac-separation |
| $\Lambda$, $\ell$ | động lượng Delaunay thứ nhất $\sqrt{mka}$, và dị thường trung bình | @sec:hjac-kepler |
| $g$ | góc từ điểm nút lên đến điểm gần nhất | @sec:hjac-kepler |
| $h$ | kinh độ của điểm nút lên | @sec:hjac-kepler |
| $\xi$ | tọa độ eliptic $\xi > 0$ | @sec:hjac-two-centers |
| $\eta$ | góc của tọa độ eliptic | @sec:hjac-two-centers |
