---
title: "Liên kết: các đa tạp đại số trơn trên ℂ"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/08-tspc-link-g4.md
source_hash: "ec327765"
translator: agent
reviewed_by: ""
---


Mục này dành cho những bạn đọc đã biết các đa tạp của G4. Không chương nào về sau phụ thuộc vào nó.

## Các điểm trơn và các bản đồ {#sec:tspc-link-g4-charts link=G4}

Cho $k = \mathbb{C}$, và cho $X \subseteq \mathbb{A}^N = \mathbb{C}^N$ là một đa tạp afin với một điểm trơn $p$ và $n = \dim_p X < N$. Ngoài tôpô Zariski, $\mathbb{C}^N = \mathbb{R}^{2N}$ còn có tôpô thông thường. Các tập mở Zariski là mở trong tôpô thông thường, vì các đa thức liên tục. Ta muốn có các bản đồ của $X$ gần $p$ theo nghĩa của G4.

*Đủ phương trình.* Theo @eq:tspc-smooth-rank có $f_1, \dots, f_{N - n} \in I(X)$ với các phần tuyến tính tại $p$ độc lập. Đặt $Y = V(f_1, \dots, f_{N - n})$. Khi đó $X \subseteq Y$, vậy $\dim_p Y \ge n$. Các phần tuyến tính cho $\dim T_pY \le n$. Theo @eq:tspc-dim-bound, $Y$ trơn tại $p$ với số chiều $n$. Vậy chỉ một thành phần của $Y$ chứa $p$, và nó chứa thành phần của $X$ đi qua $p$. Cả hai đều bất khả quy có số chiều $n$, vậy chúng bằng nhau. Do đó $X$ và $Y$ trùng nhau trong một lân cận của $p$.

*Định lý hàm ẩn.* Sắp thứ tự các tọa độ sao cho ma trận $B$ gồm các đạo hàm của $f_1, \dots, f_{N - n}$ theo $N - n$ tọa độ cuối là khả nghịch tại $p$. Xem như một ma trận thực cỡ $2(N - n)$ nó cũng khả nghịch. Theo N2, @thm:implicit-function, tập $Y$ ở gần $p$ là đồ thị của một ánh xạ $g$ từ một tập mở của $\mathbb{C}^n$ đến $\mathbb{C}^{N - n}$. Đạo hàm của $g$ là $-B^{-1}A$, trong đó $A$ và $B$ là các ma trận phức. Vậy nó tuyến tính trên $\mathbb{C}$, và $g$ chỉnh hình theo mỗi biến.

Vậy gần $p$ thì $n$ tọa độ đầu là một bản đồ của $X$. Các phép chuyển giữa hai bản đồ như thế là chỉnh hình, vì chúng được tạo từ các hàm tọa độ và các ánh xạ $g$. Theo cách này một đa tạp đại số trơn có số chiều thuần $n$ trên $\mathbb{C}$ là một *đa tạp phức* $n$ chiều, và là một đa tạp trơn $2n$ chiều theo nghĩa của G4. Với các đa tạp tựa xạ ảnh ta dùng các tập mở afin.

*Không gian tiếp xúc.* Gần $p$ đa tạp $X$ là một tập mức chính quy của $F = (f_1, \dots, f_{N - n})$. Theo G4, @thm:sie-regular-level-set, không gian tiếp xúc của nó là $\ker dF_p$. Đó là không gian $T_pX$ của @def:tspc-tangent, xem như một không gian vectơ thực $2n$ chiều. Trong G4 một vectơ tiếp xúc là một phép đạo hàm của các mầm hàm trơn, và @thm:tspc-cotangent có cùng mô tả đó với các hàm chính quy.

Tại một điểm kỳ dị $X$ vẫn có thể là một đa tạp tôpô. Đường cong có điểm lùi $y^2 = x^3$ trên $\mathbb{C}$ là ảnh của $\mathbb{C}$ qua $t \mapsto (t^2, t^3)$, và đây là một phép đồng phôi lên ảnh của nó.

::: check chk:tspc-link-g4
1. Những tham số địa phương nào ứng với bản đồ của mục này?
2. Cho $X \subseteq \mathbb{C}^N$ là trơn có số chiều thuần $n$, và cho $I(X)$ được sinh bởi các đa thức có hệ số thực. Lập luận này nói gì về tập các điểm thực của $X$? Hãy xem cả $x^2 + y^2 + 1 = 0$.
:::
