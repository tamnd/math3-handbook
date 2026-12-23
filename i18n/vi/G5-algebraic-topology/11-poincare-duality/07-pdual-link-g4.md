---
title: "Liên kết: định hướng trơn và de Rham"
source: content/G5-algebraic-topology/11-poincare-duality/07-pdual-link-g4.md
source_hash: "79a9ea46"
translator: agent
reviewed_by: ""
---

G4 định hướng các đa tạp trơn bằng các bản đồ và lấy tích phân các dạng vi phân. Mục này so sánh lý thuyết đó với lý thuyết đồng điều của chương này. Các chương sau không phụ thuộc vào nó.

## Hai loại định hướng {#sec:pdual-link-orientation link=G4}

Cho $M$ là một đa tạp trơn $n$ chiều với một định hướng theo nghĩa của @def:stk-orientation. Cố định phần tử sinh $g$ của $H_n(\mathbb{R}^n \mid 0)$ do đơn hình chuẩn cho. Với một bản đồ dương $(U, x)$ và $p \in U$, phép cắt bỏ và phép tịnh tiến bởi $x(p)$ mang $g$ tới một phần tử sinh $\mu_p$ của $H_n(M \mid p)$. Một ánh xạ tuyến tính $A$ tác động lên $H_n(\mathbb{R}^n \mid 0)$ bằng dấu của $\det A$, vì $GL_n(\mathbb{R})$ có hai thành phần liên thông đường và một phép phản xạ có bậc $-1$. Một vi phôi giữ cố định $0$ tác động như đạo hàm của nó tại $0$. Hai bản đồ dương sai khác nhau một ánh xạ có định thức Jacobi dương, nên chúng cho cùng một $\mu_p$. Các lớp $\mu_p$ nhất quán địa phương, vì một bản đồ phục vụ cho cả một hình cầu. Vậy một định hướng trơn cho một định hướng đồng điều.

Ngược lại, một định hướng đồng điều làm cho một bản đồ có miền liên thông là dương hoặc âm, tùy theo nó ánh xạ mỗi $\mu_p$ tới $g$ hay tới $- g$. Vậy trên một đa tạp trơn, hai khái niệm định hướng được trùng nhau. Phủ kép định hướng của @def:stk-orientation-cover là phủ $\hat{M}$ của @prop:pdual-orientation-cover, với cùng hai điểm nằm trên mỗi $p$. @prop:stk-double-cover chỉ ra rằng nó đã được định hướng.

## Tích phân và lớp cơ bản {#sec:pdual-link-integration link=G4}

Cho $M$ là một đa tạp trơn $n$ chiều compact, liên thông, đã định hướng, không có biên. Theo @thm:drc-de-rham, đối đồng điều de Rham của $M$ đẳng cấu với $H^\bullet(M; \mathbb{R})$, và tích ngoài trở thành tích cup. Qua đẳng cấu này
$$ \int_M \omega = \langle [\omega], [M] \rangle , $$ {#eq:pdual-integral}
trong đó $[M] \in H_n(M; \mathbb{R})$ là lớp cơ bản của định hướng. Cả hai vế là các ánh xạ tuyến tính trên một không gian có số chiều $1$, theo @thm:drc-top-cohomology và @thm:pdual-top-homology. Một dạng có giá nằm trong một hình cầu nhỏ của một bản đồ dương và có tích phân $1$ cho giá trị $1$ ở cả hai vế.

Khi đó @eq:drc-poincare-pairing trở thành
$$ \int_M \omega \wedge \eta = \langle [\omega] \smile [\eta], [M] \rangle . $$
Vậy @prop:drc-poincare-duality, mà G4 phát biểu không chứng minh, là phần 1 của @thm:pdual-pairing với $R = \mathbb{R}$. Chứng minh mà G4 trích dẫn dùng các dạng có giá compact và dãy Mayer-Vietoris trên một phủ tốt, cùng phép quy nạp như @lem:pdual-mv. Phần 2 của @thm:drc-top-cohomology, rằng $H^n = 0$ với một $M$ không định hướng được, suy ra từ phần 2 của @thm:pdual-top-homology. Thật vậy, @thm:coh-uct trên $\mathbb{R}$ cho $H^n(M; \mathbb{R}) \cong \operatorname{Hom}(H_n(M), \mathbb{R}) \oplus \operatorname{Ext}(H_{n-1}(M), \mathbb{R})$. Hạng tử thứ nhất bằng $0$, và hạng tử thứ hai bằng $0$ vì $H_{n-1}(M)$ hữu hạn sinh và $\mathbb{R}$ chia được.

## Bậc theo môđun 2 {#sec:pdual-link-degree link=G4}

Cho $F \colon M \to N$ là một ánh xạ trơn giữa các đa tạp đóng $n$ chiều, với $N$ liên thông. Khi đó $F_* [M] = d \, [N]$ trong $H_n(N; \mathbb{Z}/2) \cong \mathbb{Z}/2$, với các lớp cơ bản của @thm:pdual-fundamental-class. Đây là bậc của @def:cell-degree với $\mathbb{Z}/2$ thay cho $\mathbb{Z}$. Ta khẳng định rằng $d$ là bậc theo môđun 2 của @def:pou-mod2-degree.

Lấy một giá trị chính quy $y$ với các nghịch ảnh $x_1, \ldots, x_r$. Chọn các hình cầu rời nhau $B_i$ quanh các $x_i$ mà $F$ ánh xạ vi phôi lên một hình cầu quanh $y$. Theo @thm:pdual-top-homology, $[N]$ được ánh xạ tới phần tử sinh của $H_n(N \mid y; \mathbb{Z}/2)$. Ảnh của $[M]$ trong $H_n(M \mid \{ x_1, \ldots, x_r \}; \mathbb{Z}/2)$ là tổng các phần tử sinh địa phương, mỗi phần tử cho một $B_i$, theo phép cắt bỏ. Mỗi phần tử đi tới phần tử sinh tại $y$. Vậy $d \equiv r$ theo môđun $2$. Vì $F_*$ chỉ phụ thuộc vào lớp đồng luân của $F$, điều này chứng minh lại @thm:pou-mod2-degree khi $N$ đóng. Với các định hướng và $\mathbb{Z}$, cùng lập luận đó đếm các $x_i$ với các dấu của các định thức Jacobi.
