---
title: "Vượt ra ngoài hoàn thiện ma trận"
source: content/C5-data-analysis/12-matrix-completion/07-mcp-beyond.md
source_hash: "59745296"
translator: agent
reviewed_by: ""
---

Chuẩn hạt nhân cũng tách một ma trận hạng thấp khỏi các sai số thô. Mục này phát biểu kết quả đó và nêu tên các phương pháp và các tập sách đi xa hơn.

## Hạng thấp cộng thưa

Một cảm biến bị hỏng hay một điểm ảnh bị bão hòa cho một phần tử sai một lượng lớn. Chỉ một phần tử như vậy có thể xoay các thành phần chính đi rất xa, như @sec:eym-beyond đã cho thấy. Giả sử $M = L_0 + S_0$, với $L_0$ hạng thấp và $S_0$ thưa, và ta không biết cả vị trí lẫn giá trị của các sai số. **Phân tích thành phần chính bền vững**, hay **PCA bền vững**, khôi phục $L_0$ và $S_0$ từ $M$. Truy đuổi thành phần chính giải
$$ \text{minimize } \lVert L \rVert_* + \lambda \lVert S \rVert_1 \quad \text{subject to} \quad L + S = M , $$ {#eq:mcp-pcp}
trong đó $\lVert S \rVert_1 = \sum_{ij} |S_{ij}|$. Hai chuẩn này là các thay thế lồi cho hạng và cho số phần tử khác không.

Bài toán này đòi hỏi nhiều hơn hoàn thiện ma trận: khi hoàn thiện ta biết phần tử nào bị thiếu, còn ở đây các phần tử sai là chưa biết. Một ma trận vừa hạng thấp vừa thưa, như $e_1 e_1^{\mathsf T}$, có thể được tách theo hai cách, nên lại cần đến tính phi kết hợp. Kết quả sau đây là của Candès, Li, Ma và Wright. Ta phát biểu nó mà không chứng minh.

::: proposition prop:mcp-rpca (Khôi phục chính xác bằng truy đuổi thành phần chính) {lean="none: chứng minh của Candes, Li, Ma và Wright dựng một chứng nhận đối ngẫu bằng golfing với các bất đẳng thức tập trung cho ma trận ngẫu nhiên, mà Mathlib không có"}
Cho $L_0 \in \mathbb{R}^{n \times n}$ có hạng $r$ và SVD rút gọn $U \Sigma V^{\mathsf T}$, với không gian cột và không gian hàng có độ kết hợp không quá $\mu$ và $\lVert U V^{\mathsf T} \rVert_\infty \le \sqrt{\mu r} / n$. Cho giá của $S_0$ được chọn đều trong các tập gồm $s$ vị trí, với các dấu cố định từ trước hoặc ngẫu nhiên. Có các hằng số $c, \rho_r, \rho_s > 0$ sao cho, nếu $r \le \rho_r n \mu^{-1} (\log n)^{-2}$ và $s \le \rho_s n^2$, thì với xác suất ít nhất $1 - c n^{-10}$ nghiệm duy nhất của @eq:mcp-pcp với $\lambda = 1 / \sqrt n$ là $(L_0, S_0)$ [@candes2011].
:::

Giá trị của $\lambda$ không cần tinh chỉnh, và một tỉ lệ hằng số của các phần tử có thể bị sai. Bài toán được giải bằng phương pháp nhân tử hướng luân phiên của @def:prox-admm. Với nhân tử $W$ và một bước $\rho > 0$, một vòng là
$$ L \leftarrow \mathcal{D}_{1/\rho}(M - S + W / \rho) , \qquad S \leftarrow S_{\lambda / \rho}(M - L + W / \rho) , \qquad W \leftarrow W + \rho (M - L - S) , $$
trong đó các giá trị kỳ dị được ngưỡng hóa cho $L$ và các phần tử được ngưỡng hóa cho $S$. Hàm `RPCA` của gói `complete` dùng $\rho = n^2 / (4 \lVert M \rVert_1)$ và dừng khi $\lVert M - L - S \rVert_F \le 10^{-7} \lVert M \rVert_F$.

@fig:mcp-rpca cho một ví dụ mô phỏng. $L_0 = A B^{\mathsf T}$ có cỡ $30 \times 30$ và hạng 2, với $A$ và $B$ có các phần tử theo phân phối chuẩn tắc của hạt giống 21. Mỗi phần tử của $S_0$ bằng $\pm 10$ với xác suất $0.1$, theo các số ngẫu nhiên đều của hạt giống 22, và 86 phần tử bị sai. Sau 41 vòng cả hai phần đều có sai số tương đối dưới $10^{-6}$, $L$ có hạng 2, và $S$ có cùng giá với $S_0$. Với xác suất $0.15$, 143 phần tử bị sai. Phương pháp vẫn tìm được cả hai phần với sai số tương đối dưới $10^{-5}$, nhưng nó cần 629 vòng.

::: figure fig:mcp-rpca {fig=c5-mcp-rpca width=0.95}
PCA bền vững mô phỏng: $M = L_0 + S_0$ với $L_0$ hạng 2 và 86 phần tử của $S_0$ bằng $\pm 10$, cùng các phần $L$ và $S$ của truy đuổi thành phần chính. Màu xanh là dương và màu cam là âm.
:::

## Các hướng khác

Các mặt nạ của chương này che các phần tử hoàn toàn ngẫu nhiên. Các điểm đánh giá của một dịch vụ phim thì không như vậy, vì người dùng đánh giá những bộ phim mà họ đoán là sẽ thích. Khi đó các điểm đánh giá bị thiếu không ngẫu nhiên theo nghĩa của @def:dmx-missing-mechanisms, và mô hình đều của @thm:mcp-recovery không còn đúng. Một mô hình cho khả năng một phần tử được quan sát có thể đánh trọng số cho các mẫu và sửa một phần độ chệch.

Phân tích nhân tử ma trận không âm viết một ma trận có các phần tử không âm thành $W H$ với $W \ge 0$ và $H \ge 0$ theo từng phần tử. Trên ảnh, các cột của $W$ là các bộ phận, như các nét chữ, chứ không phải các hình mẫu mang dấu như trong các thành phần chính. Ràng buộc làm bài toán khó hơn, và không có nới lỏng lồi nào của chương này áp dụng được.

Tập Toán học của học máy xem các phân tích nhân tử như các mô hình học, và hỏi khi nào hạ gradient trên $U V^{\mathsf T}$ ưu tiên các nghiệm có chuẩn hạt nhân nhỏ mà không cần số hạng phạt. Tập Đại số tuyến tính số ngẫu nhiên thay SVD đầy đủ trong mỗi bước của soft-impute bằng SVD ngẫu nhiên của @prop:svdc-randomized [@halko2011]. Phương pháp đó chỉ cần các tích với $P_\Omega(Y) + P_{\Omega^\perp}(Z) = P_\Omega(Y - Z) + Z$, một ma trận thưa cộng với các nhân tử của $Z$.

::: check chk:mcp-beyond
1. Vì sao truy đuổi thành phần chính không thể phân biệt $L_0 = e_1 e_1^{\mathsf T}$, $S_0 = 0$ với $L_0 = 0$, $S_0 = e_1 e_1^{\mathsf T}$?
2. Bước cho $S$ làm gì với một phần tử của $M - L + W / \rho$ có giá trị tuyệt đối nhỏ hơn $\lambda / \rho$?
3. Mỗi phần tử của $S_0$ trong @fig:mcp-rpca bị sai với xác suất $0.1$. Bạn kỳ vọng bao nhiêu phần tử sai, và thực tế có bao nhiêu?
:::
