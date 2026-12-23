---
title: "Liên kết: Gauss-Bonnet và Poincaré-Hopf"
source: content/G5-algebraic-topology/08-cellular-homology/07-cell-link-g3.md
source_hash: "5e03dffb"
translator: agent
reviewed_by: ""
---

G3 gặp đặc trưng Euler qua độ cong và trường vectơ, trên các mặt trơn trong $\mathbb{R}^3$. Mục này đối chiếu ba cách dùng đó với bậc và với đặc trưng Euler tế bào của chương này. Phần còn lại của tập sách không phụ thuộc vào mục này.

## Độ cong và các ô {#sec:cell-link-gauss-bonnet link=G3}

G3 định nghĩa $\chi(\mathcal{T}) = V - E + F$ cho một phép tam giác phân trơn $\mathcal{T}$ của một mặt compact $S$ (@def:ggb-euler-characteristic). @thm:ggb-gauss-bonnet cho $\iint_S K \, dA = 2 \pi \chi(\mathcal{T})$, và @thm:ggb-chi-invariant kết luận rằng $\chi(\mathcal{T})$ không phụ thuộc vào phép tam giác phân. Các đỉnh, các cạnh mở và các tam giác mở của $\mathcal{T}$ là các ô của một cấu trúc CW trên $S$, như mục Liên kết của Chương 5 đã chỉ ra. Vậy $\chi(\mathcal{T})$ chính là $\chi(S)$ theo nghĩa của @def:cell-euler.

Giờ đây @thm:cell-euler-invariance cho điều mà G3 còn để ngỏ. Số $\chi(S)$ là tổng đan dấu các số Betti của $S$, nên nó như nhau với các mặt đồng phôi, và thậm chí với các mặt có cùng kiểu đồng luân. Một mặt với $\chi(S) = 2 - 2 g$ có $\iint_S K \, dA = 2 \pi (2 - 2 g)$, bất kể hình dạng trơn của nó ra sao. Chương 5 đã đi tới cùng kết luận qua nhóm cơ bản được abel hóa. Lập luận ở đây đúng trong mọi số chiều, nơi không có tích phân độ cong nào có dạng đơn giản như thế.

## Tổng chỉ số và quả cầu lông {#sec:cell-link-poincare-hopf link=G3}

G3 định nghĩa chỉ số của một không điểm cô lập $\mathbf{p}$ của một trường vectơ $\mathbf{w}$ là một số vòng quấn (@def:ggb-index). Trong một bản đồ dương, trường này cho một ánh xạ $\mathbf{w}/|\mathbf{w}|$ từ một đường tròn nhỏ quanh $\mathbf{p}$ vào đường tròn đơn vị. Số vòng quấn của nó là bậc của ánh xạ này theo nghĩa của @def:cell-degree, theo nhận xét về $n = 1$ trong @sec:cell-degree. Định lý Poincaré-Hopf của G3 (@thm:ggb-poincare-hopf) nói rằng tổng các chỉ số bằng $\chi(S)$.

Trường của @fig:cell-hairy-ball có một không điểm, tại cực bắc, và hướng của nó quay hai vòng quanh điểm đó. Vậy chỉ số của nó là $2 = \chi(S^2)$, đúng như @thm:ggb-poincare-hopf đòi hỏi. G3 suy ra định lý quả cầu lông (@thm:ggb-hairy-ball) cho các trường trơn trên các mặt với $\chi(S) \neq 0$. @prop:cell-hairy-ball không cần tính trơn lẫn các không điểm cô lập, nhưng nó chỉ áp dụng cho các mặt cầu. Với $S^2$ hai kết quả gặp nhau: một trường có các không điểm cô lập trên $S^2$ có tổng chỉ số bằng $2$, nên nó có một không điểm.

Hopf đã chứng minh định lý trong mọi số chiều [@hopf1927]. Cho $M$ là một đa tạp trơn compact có số chiều $n$. Chỉ số của một không điểm là bậc của $\mathbf{w}/|\mathbf{w}|$ trên một mặt cầu nhỏ $S^{n-1}$ quanh nó, và tổng các chỉ số của một trường bằng $\chi(M)$. @exr:cell-hopf1927 kiểm tra trường hợp trường lưỡng cực trên $S^n$, với một không điểm có chỉ số $1 + (-1)^n = \chi(S^n)$.

## Chỉ số quay và ánh xạ Gauss {#sec:cell-link-rotation link=G3}

Chỉ số quay của một đường cong phẳng chính quy đóng $\boldsymbol{\gamma}$ trên $[a, b]$ (@def:gpc-rotation-index) là độ biến thiên của một hàm góc của $\boldsymbol{\gamma}'$, chia cho $2 \pi$. Theo @prop:gpc-winding-tangent, nó là số vòng quấn của $\boldsymbol{\gamma}'$ quanh $\mathbf{0}$. Đồng nhất $[a, b]$, với hai đầu được dán lại, với đường tròn. Khi đó chỉ số quay là bậc của ánh xạ $\boldsymbol{\gamma}' / |\boldsymbol{\gamma}'| \colon S^1 \to S^1$, theo @def:cell-degree và nhận xét về $n = 1$. Định lý quay tiếp tuyến (@thm:gpc-hopf) nói rằng bậc này bằng $\pm 1$ với một đường cong đơn. Một hình số tám có bậc $0$, và nó là một đường cong đóng có ánh xạ tiếp tuyến đồng luân với một ánh xạ hằng.

Lên một chiều, ánh xạ tiếp tuyến trở thành ánh xạ Gauss $\mathbf{N} \colon S \to S^2$ của một mặt định hướng compact $S$ trong $\mathbb{R}^3$. Hopf đã chứng tỏ rằng bậc của nó là $\chi(S)/2$ [@hopf1926]. Ở đây bậc được lấy với các phần tử sinh của $H_2$ cho bởi các hướng, như trong phần 2 của @def:cell-degree. Tại một điểm có $K \neq 0$, ánh xạ $\mathbf{N}$ là một vi phôi địa phương, và bậc địa phương của nó là dấu của $K$. Ngoài một tập có độ đo không, các điểm của $S^2$ có nghịch ảnh hữu hạn, và @lem:cell-local-sum đếm chúng với các dấu này. Lấy tích phân phép đếm trên $S^2$ ta được
$$ \iint_S K \, dA = 4 \pi \deg \mathbf{N} , $$
và @thm:ggb-gauss-bonnet biến đẳng thức này thành $\deg \mathbf{N} = \chi(S)/2 = 1 - g$. Mặt cầu tròn có $\deg \mathbf{N} = 1$, và một mặt xuyến tròn xoay có $\deg \mathbf{N} = 0$: nửa ngoài của nó phủ $S^2$ một lần với $K > 0$ và nửa trong phủ một lần với $K < 0$. Bước về độ đo không là định lý Sard, mà tập sách này không chứng minh [@milnor1965].
