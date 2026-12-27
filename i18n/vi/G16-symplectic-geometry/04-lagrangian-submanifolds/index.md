---
title: "Đa tạp con Lagrange và định lý lân cận của Weinstein"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/index.md
source_hash: "71de3d0e"
translator: agent
reviewed_by: ""
---

Hai con lắc dao động cạnh nhau, và không gì nối chúng với nhau. Một trạng thái của cặp có hai góc và hai động lượng, nên không gian các trạng thái có số chiều $4$. Mỗi con lắc giữ nguyên năng lượng của nó. Vậy trạng thái ở lại trên một mặt, và với các dao động nhỏ mặt này là một mặt xuyến. Dạng symplectic bằng không trên mỗi mặt phẳng tiếp xúc của mặt xuyến này. Điều tương tự xảy ra với một đường cong trong mặt phẳng, với đồ thị của một gradient, và với đồ thị của một ánh xạ giữ nguyên diện tích. @fig:lagr-four cho thấy bốn đối tượng đó. Giả sử ta chỉ biết một mặt như vậy với tư cách một đa tạp, chẳng hạn "một mặt xuyến". Không gian symplectic ở gần nó trông như thế nào?

::: figure fig:lagr-four {fig=g16-lagr-four width=0.95}
Bốn đa tạp con Lagrange. (a) Một đường cong đóng trong mặt phẳng cùng với một tiếp tuyến. (b) Hai con lắc, vẽ thành hai mặt phẳng pha. Tích của hai đường cong đậm là một mặt xuyến. Một vectơ tiếp xúc của mặt xuyến là một cặp mũi tên, mỗi mũi tên tiếp xúc với đường cong của nó. (c) Đồ thị của $p = S'(q)$ với hàm $S(q) = \frac{q^3}{3} - q$. (d) Một ánh xạ $\varphi$ giữ nguyên diện tích. Nó đưa hình bình hành của $v$ và $w$ đến một hình bình hành có cùng diện tích.
:::

Câu trả lời là định lý Weinstein. Lân cận chỉ phụ thuộc vào chính mặt đó. Ở gần mỗi mặt xuyến loại này, trong mỗi đa tạp symplectic có số chiều $4$, dạng là như nhau. Chương này chứng minh định lý và dùng nó.

@sec:lagr-opening tính toán bốn trường hợp, và @sec:lagr-definition nêu định nghĩa cùng thêm các ví dụ. @sec:lagr-cotangent xét phân thớ đối tiếp xúc, vốn là mô hình. @sec:lagr-weinstein chứng minh định lý. Các mục còn lại là các ứng dụng. Trong @sec:lagr-near-identity, một ánh xạ ở gần ánh xạ đồng nhất trở thành một $1$-dạng đóng, và các điểm bất động của nó trở thành các không điểm của dạng này. @sec:lagr-self-intersection đếm xem một đa tạp con Lagrange gặp một bản sao của chính nó bao nhiêu lần, và điều này loại trừ mọi mặt đóng định hướng được trong $\mathbb{R}^4$ trừ mặt xuyến. @sec:lagr-exact và @sec:lagr-area-class đo kích thước của một đa tạp con Lagrange bằng diện tích của các đĩa. Ở đó ta cũng thấy rằng một ánh xạ giữ nguyên diện tích không thể dời một đường tròn lớn trên mặt cầu khỏi chính nó.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem một đa tạp con có là Lagrange hay không, bằng các vectơ tiếp xúc, bằng các hàm hoặc bằng một phép đối hợp;
- tìm các đa tạp con Lagrange của một phân thớ đối tiếp xúc từ các dạng đóng và từ các đa tạp con của đáy;
- phát biểu và chứng minh định lý Weinstein, và nói phần nào của chứng minh là phương pháp Moser;
- biến một vi phôi symplectic ở gần ánh xạ đồng nhất thành một $1$-dạng đóng, và tìm các điểm bất động của nó như các điểm tới hạn;
- tính số tự giao của một đa tạp con Lagrange từ đặc trưng Euler của nó;
- tính lớp diện tích và lớp Maslov của một mặt xuyến, và dùng chúng để phân biệt hai mặt xuyến.

## Kiến thức cần có

Từ @sec:slin-subspaces ta dùng [[symplectic-complement|phần bù symplectic]] và các [[lagrangian-subspace|không gian con Lagrange]], và từ @sec:slin-lagrangian-grassmannian ta dùng chỉ số Maslov của một vòng các không gian con như vậy (@thm:slin-maslov). Từ @sec:darb-tubular ta dùng các lân cận ống (@thm:darb-tubular) và định lý về hai dạng trùng nhau dọc theo một đa tạp con (@thm:darb-neighborhood). Từ Chương 3 ta dùng các dòng Hamilton và tích của chúng (@prop:hflw-group-rules). Từ G4 ta dùng [[tautological-one-form|1-dạng chính tắc]] của một phân thớ đối tiếp xúc (@def:dfm-tautological-form), công thức Cartan (@thm:dfm-cartan) và định lý Stokes (@thm:stk-stokes).

Các dấu không thay đổi. Ta viết $\lambda = \sum_i p_i\,dq_i$ và $\omega_0 = -d\lambda = \sum_i dq_i \wedge dp_i$ trên $\mathbb{R}^{2n}$. Trên một phân thớ đối tiếp xúc $T^*Q$, chữ $\lambda$ là 1-dạng chính tắc, và dạng symplectic luôn là $-d\lambda$. Ma trận $J_0$ là phép nhân với $i$ trên $z = q + ip$. Trường của $H$ được cho bởi $\omega(X_H, \cdot) = dH$. Các đa tạp con là đa tạp con nhúng và không có biên, nếu ta không nói gì thêm.
