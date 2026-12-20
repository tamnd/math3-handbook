---
title: Tiền điều kiện đi tiếp về đâu
source: content/C3-numerical-linear-algebra/13-preconditioning/07-pcd-next.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mọi bộ tiền điều kiện của chương này đều có $\kappa(M^{-1} A)$ tăng khi lưới được làm mịn. IC(0) giữ nguyên bậc $h^{-2}$, còn MIC và SSOR đạt $h^{-1}$. Ba ý tưởng đi xa hơn.

**Phân rã miền.** Cắt miền thành các miền con chồng lên nhau, và cho $R_i$ chọn ra các ẩn của miền con $i$. Bộ tiền điều kiện Schwarz cộng tính là
$$ M^{-1} = \sum_{i} R_i^{\mathsf T} A_i^{-1} R_i , \qquad A_i = R_i A R_i^{\mathsf T} . $$ {#eq:pcd-schwarz}
Các lần giải cục bộ độc lập với nhau, nên chúng chạy song song. Thông tin chỉ di chuyển qua một miền con ở mỗi bước, nên phương pháp cần thêm một bài toán thô vào tổng. Với bài toán thô đó, $\kappa(M^{-1} A)$ có thể được chặn độc lập với $h$ và với số miền con. C10 Phương trình đạo hàm riêng số phát triển lý thuyết này.

**Đa lưới.** Một chu trình V của phương pháp đa lưới là một ánh xạ tuyến tính $r \mapsto z$, và nó đối xứng xác định dương khi các bước làm trơn của nó đối xứng và hội tụ. Làm bộ tiền điều kiện cho CG, nó cho một $\kappa$ không phụ thuộc vào $h$ với bài toán mẫu, nên số bước không tăng theo $n$. Đa lưới đại số xây dựng các mức thô từ chính ma trận. C10 Phương trình đạo hàm riêng số xét cả hai.

**Khử bớt và tái sử dụng.** Nếu vài trị riêng gần không kìm hãm CG, như trong @prop:cgm-cluster, ta có thể loại bỏ chúng. Phép khử bớt (deflation) chiếu phép lặp lên phần bù của một không gian $W$ chứa các vectơ riêng xấp xỉ ứng với các trị riêng đó. Khi nhiều hệ với các ma trận gần nhau được giải lần lượt, phép tái sử dụng (recycling) giữ lại một không gian như vậy từ lần giải này sang lần giải sau.

## Chọn như thế nào

Không có bộ tiền điều kiện tốt nhất, chỉ có bộ tốt nhất cho một lớp ma trận trên một máy cho trước. Tổng thời gian là thời gian khởi tạo cộng với số bước nhân với chi phí của một bước. Từ chương này ta rút ra vài quy tắc.

- Chia tỉ lệ trước. Phép chia tỉ lệ Jacobi không tốn gì và, theo @thm:pcd-van-der-sluis, gần với phép chia tỉ lệ đường chéo tốt nhất.
- Với một ma trận M đối xứng từ một bài toán eliptic cỡ vừa phải, hãy thử IC(0), MIC hoặc SSOR với CG. Tất cả đều tồn tại và tốn hai lần giải tam giác mỗi bước.
- Với một ma trận không đối xứng, hãy dùng ILU(0) hoặc ILUT với GMRES có tiền điều kiện phải, để phép thử dừng nhìn thấy phần dư thật. Tăng phần lấp đầy cho đến khi số bước không còn giảm nhanh hơn chi phí tăng.
- Trên một máy song song, hãy ưu tiên các bộ tiền điều kiện không có phép giải tam giác: Jacobi, đa thức, nghịch đảo xấp xỉ thưa và Schwarz cộng tính.
- Với một hệ điểm yên ngựa, hãy dùng một bộ tiền điều kiện khối với các xấp xỉ rẻ của $A$ và của phần bù Schur.
- Với các bài toán lớn từ phương trình đạo hàm riêng, hãy dùng đa lưới hoặc phân rã miền, có chi phí trên mỗi ẩn không tăng theo $n$.

::: check chk:pcd-next
1. Bài toán thô thêm gì vào bộ tiền điều kiện Schwarz cộng tính?
2. Vì sao một chu trình V có thể làm bộ tiền điều kiện cho CG?
3. Những bộ tiền điều kiện nào của chương này không cần phép giải tam giác?
:::
