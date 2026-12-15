---
title: Tóm tắt
source: content/A1-linear-algebra/09-markov-graphs-odes/summary.md
source_hash: "95d35226"
translator: agent
reviewed_by: ""
---

- Một ma trận ngẫu nhiên có các phần tử không âm và các cột có tổng bằng 1. Nó biến vectơ xác suất thành vectơ xác suất, và xích Markov $\mathbf{x}_{k+1} = P\mathbf{x}_k$ theo dõi các xác suất của một quá trình ngẫu nhiên từ bước này sang bước khác.
- Mọi ma trận ngẫu nhiên đều có trị riêng 1, và mọi trị riêng của nó đều có $|\lambda| \le 1$. Một trạng thái dừng là một vectơ xác suất với $P\mathbf{q} = \mathbf{q}$.
- Nếu một lũy thừa nào đó của $P$ có các phần tử dương thì xích là chính quy. Khi đó trạng thái dừng là duy nhất và xích hội tụ về nó từ mọi điểm xuất phát, với sai số giảm như $|\lambda_2|^k$.
- PageRank là trạng thái dừng của ma trận $G = \alpha M + \frac{1 - \alpha}{n}J$ của một người lướt web ngẫu nhiên, người đi theo các liên kết với xác suất $\alpha$ và nhảy ngẫu nhiên trong trường hợp còn lại. Các trị riêng khác của nó có độ lớn không quá $\alpha$, nên phương pháp lũy thừa hội tụ với tốc độ $\alpha^k$ trên mọi mạng web.
- Ma trận liên thuộc $B$ của một đồ thị lấy hiệu dọc theo các cạnh. Ma trận Laplace $L = D - A = B^{\mathsf T}B$ đối xứng và nửa xác định dương, với dạng $\mathbf{x}^{\mathsf T}L\mathbf{x} = \sum (x_i - x_j)^2$ lấy trên các cạnh.
- Số khuyết của $L$ bằng số thành phần liên thông của đồ thị. Trị riêng nhỏ thứ hai đo mức độ gắn kết của một đồ thị liên thông, và dấu của vectơ riêng ứng với nó gợi ý một nhát cắt.
- Hệ $\mathbf{x}' = A\mathbf{x}$ có các nghiệm $e^{\lambda t}\mathbf{v}$ với mỗi cặp riêng. Với $A$ chéo hóa được, mỗi nghiệm có dạng $\sum c_ie^{\lambda_it}\mathbf{v}_i$, và các trị riêng quyết định chân dung pha: điểm yên ngựa, nút, tiêu điểm hoặc tâm.
- Hàm mũ ma trận $e^{tA} = I + tA + t^2A^2/2! + \dots$ hội tụ với mọi ma trận, và $\mathbf{x}(t) = e^{tA}\mathbf{x}_0$ là nghiệm duy nhất với $\mathbf{x}(0) = \mathbf{x}_0$. Với $A = SDS^{-1}$, $e^{tA} = Se^{tD}S^{-1}$. Nói chung $e^{A+B} \ne e^Ae^B$.
- Hệ $\mathbf{x}' = A\mathbf{x}$ ổn định khi mọi trị riêng đều có phần thực âm, và phép lặp $\mathbf{u}_{k+1} = A\mathbf{u}_k$ ổn định khi mọi trị riêng đều có $|\lambda| < 1$. Một hệ thực $2 \times 2$ ổn định khi và chỉ khi $\operatorname{tr} A < 0$ và $\det A > 0$.
- Phương pháp Euler thay $e^{hA}$ bằng $I + hA$. Phương pháp này chỉ ổn định khi mọi $|1 + h\lambda_i| < 1$, nên một hệ cứng buộc phải dùng bước nhỏ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{1}$ | vectơ có mọi thành phần bằng 1 | @sec:markov-chains |
| $L$ | ma trận Laplace của một đồ thị | @sec:laplacian |
| $e^{tA}$ | hàm mũ của một ma trận vuông, tổng của chuỗi $I + A + A^2/2! + \dots$ | @sec:matrix-exponential |
