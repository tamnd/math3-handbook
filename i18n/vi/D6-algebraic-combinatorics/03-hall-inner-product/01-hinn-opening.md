---
title: "Các bảng có tổng cho trước"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/01-hinn-opening.md
source_hash: "40728677"
translator: agent
reviewed_by: ""
---

Hai em bé chia nhau bốn quả: hai quả táo, một quả lê và một quả mận. Mỗi em được hai quả. Có bao nhiêu cách chia? Ta viết mỗi cách chia thành một bảng, với một hàng cho mỗi em và một cột cho mỗi loại quả. Phần tử ở hàng $i$ và cột $j$ là số quả loại $j$ mà em thứ $i$ nhận được. Các hàng phải có tổng $(2, 2)$, và các cột phải có tổng $(2, 1, 1)$.

Hàng thứ nhất là $(a, b, c)$ với $a + b + c = 2$. Khi đó hàng thứ hai là $(2 - a, 1 - b, 1 - c)$, và các phần tử của nó không được âm. Vậy $b$ và $c$ bằng $0$ hoặc $1$, và $a = 2 - b - c$. Mỗi cách chọn trong bốn cách chọn $b$ và $c$ cho một bảng, và hàng thứ hai của bảng đó tự động có tổng $4 - 2 = 2$. Vậy có bốn bảng:

$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & 1 \end{pmatrix} , \quad \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix} , \quad \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix} , \quad \begin{pmatrix} 0 & 1 & 1 \\ 2 & 0 & 0 \end{pmatrix} . $$

Hàng trên của @fig:hinn-tables cho thấy các bảng này. Bây giờ ta đổi vai trò. Ba em bé nhận các phần $2$, $1$ và $1$ từ hai loại quả, mỗi loại hai quả. Lúc này các bảng có tổng theo hàng $(2, 1, 1)$ và tổng theo cột $(2, 2)$. Lại có bốn bảng như vậy, và hàng dưới của hình cho thấy chúng.

Lý do là phép chuyển vị. Lấy bảng thứ hai ở trên. Ma trận chuyển vị của nó có các hàng $(1, 1)$, $(1, 0)$ và $(0, 1)$, với các tổng $2$, $1$ và $1$. Các cột của nó có tổng $2$ và $2$. Tổng quát, ma trận chuyển vị của một bảng có tổng theo hàng $r$ và tổng theo cột $c$ thì có tổng theo hàng $c$ và tổng theo cột $r$. Chuyển vị hai lần cho lại bảng ban đầu, nên phép chuyển vị là một song ánh giữa hai tập bảng.

Một bảng các số nguyên $\ge 0$ có tổng theo hàng và tổng theo cột cho trước là một **bảng có tổng biên cho trước**. Trong tiếng Anh, tên gọi này (contingency table) đến từ thống kê, ở đó một bảng như vậy đếm các đối tượng theo hai tính chất. Với các phân hoạch $\lambda$ và $\mu$, ta viết $N_{\lambda\mu}$ cho số bảng có tổng biên cho trước với tổng theo hàng $\lambda_1, \lambda_2, \dots$ và tổng theo cột $\mu_1, \mu_2, \dots$. Một bảng có $\ell(\lambda)$ hàng và $\ell(\mu)$ cột có tổng của mọi phần tử bằng $\lvert \lambda \rvert$ và cũng bằng $\lvert \mu \rvert$. Vậy $N_{\lambda\mu} = 0$ nếu $\lvert \lambda \rvert \neq \lvert \mu \rvert$. Phép chuyển vị cho

$$ N_{\lambda\mu} = N_{\mu\lambda} . $$ {#eq:hinn-n-symmetric}

Bài toán chia quả nói rằng $N_{(2,2),(2,1,1)} = N_{(2,1,1),(2,2)} = 4$.

Chương 2 đã đếm các bảng có phần tử $0$ và $1$. Số $M_{\lambda\mu}$ của chúng là hệ số của $m_\mu$ trong $e_\lambda$, theo @prop:symf-zero-one. @sec:hinn-transition chỉ ra theo cùng cách rằng $N_{\lambda\mu}$ là hệ số của $m_\mu$ trong $h_\lambda$. Vậy ma trận viết các $h_\lambda$ theo cơ sở $m_\mu$ là một ma trận đối xứng. Một ma trận đổi cơ sở không có lý do gì để đối xứng. Nhưng ma trận Gram của một dạng song tuyến tính đối xứng thì luôn đối xứng. Điều này gợi ý một dạng trên $\Lambda$ với $\langle h_\lambda, h_\mu \rangle = N_{\lambda\mu}$. Với một dạng như vậy, hệ số của $m_\mu$ trong $h_\lambda$ là $\langle h_\lambda, h_\mu \rangle$. Đó chính là điều ta chờ đợi nếu hai cơ sở $h_\lambda$ và $m_\mu$ đối ngẫu với nhau.

Chương này xây dựng dạng đó. Công cụ chính của nó là một chuỗi theo hai bộ biến, nhân Cauchy của @sec:hinn-kernel. Với dạng này, ta có thể đọc ra các hệ số, tìm toán tử liên hợp của một phép nhân, và đếm đồ thị.

::: check chk:hinn-opening
1. Tìm mọi bảng có tổng biên cho trước với tổng theo hàng $(3, 1)$ và tổng theo cột $(2, 2)$. Sau đó tìm các ma trận chuyển vị của chúng.
2. Chỉ ra rằng $N_{(1,1,1),(1,1,1)} = 6$. Đó là những bảng nào?
3. Vì sao $N_{\lambda\mu} \ge 1$ mỗi khi $\lvert \lambda \rvert = \lvert \mu \rvert$? Gợi ý: điền từng phần tử một, bắt đầu từ góc trên bên trái, và đặt vào mỗi ô số lớn nhất mà các tổng cho phép.
:::
