---
title: "Một nửa số điểm ảnh"
source: content/C5-data-analysis/12-matrix-completion/01-mcp-opening.md
source_hash: "e288a355"
translator: agent
reviewed_by: ""
---

Các chữ số tạo thành ma trận $X \in \mathbb{R}^{1797 \times 64}$, mỗi hàng là một ảnh 8 nhân 8 với các mức xám từ 0 đến 16. Ma trận này có 115008 phần tử. Ta ẩn các phần tử theo một quy tắc cố định. Cho $u_1, u_2, \dots$ là các số ngẫu nhiên đều của bộ sinh SplitMix64 với hạt giống 12, bộ sinh của các chương trước. Phần tử $(i, j)$, đếm từ 0, được quan sát khi $u_{64 i + j + 1} < f$, với một tỉ lệ $f$ được chọn. Với $f = \frac12$ quy tắc này giữ lại 57646 phần tử, tức 50.1 phần trăm. Các mặt nạ lồng nhau: một phần tử được quan sát ở $f = 0.3$ cũng được quan sát ở $f = 0.5$.

Quy tắc này không nhìn vào các giá trị, nên các phần tử bị thiếu hoàn toàn ngẫu nhiên theo nghĩa của @def:dmx-missing-mechanisms. Một phỏng đoán đầu tiên điền mỗi phần tử bị ẩn bằng trung bình của các phần tử quan sát được trong cột của nó, như trong @prop:dmx-mean-imputation. Ta đo một phỏng đoán $\hat X$ bằng sai số tương đối trên các phần tử bị ẩn,
$$ \frac{\lVert P_{\Omega^\perp}(\hat X - X) \rVert_F}{\lVert P_{\Omega^\perp}(X) \rVert_F} , $$ {#eq:mcp-test-error}
trong đó $P_{\Omega^\perp}$ giữ lại các phần tử bị ẩn và đặt các phần tử khác bằng không. Các trung bình cột cho 0.555 ở $f = \frac12$. Chúng bỏ qua các điểm ảnh khác của cùng một ảnh, vốn cho biết nhiều điều về các điểm ảnh bị ẩn.

## Hạng thấp

Các ảnh giống nhau. Các thành phần chính của Chương 3 đã cho thấy một vài hướng giữ phần lớn độ phân tán của chúng. Vì vậy ta kỳ vọng $X$ gần một ma trận hạng thấp. Một ma trận hạng $r$ và cỡ $n \times p$ có dạng $A B^{\mathsf T}$ với $A$ cỡ $n \times r$ và $B$ cỡ $p \times r$, và nó có $r(n + p - r)$ số tự do (@exr:mcp-degrees). Với các chữ số và $r = 20$ con số này là 36820, ít hơn 57646 con số mà ta quan sát được. Phép đếm không chứng minh rằng các phần tử bị ẩn được xác định, nhưng nó làm cho hy vọng đó trở nên hợp lý.

**Hoàn thiện ma trận** là bài toán tìm các phần tử bị ẩn của một ma trận từ các phần tử quan sát được, với giả thiết rằng ma trận có hạng thấp hoặc gần một ma trận hạng thấp. @fig:mcp-error so sánh các trung bình cột với soft-impute của @sec:mcp-soft-impute, chạy trên các cột đã quy tâm. Ở $f = 0.3, 0.5$ và $0.7$, soft-impute có các sai số 0.458, 0.406 và 0.366, còn các trung bình cột có 0.559, 0.555 và 0.554.

::: figure fig:mcp-error {fig=c5-mcp-error width=0.8}
Sai số tương đối @eq:mcp-test-error trên các phần tử bị ẩn của các chữ số theo tỉ lệ được quan sát, cho các trung bình cột (nét đứt) và cho soft-impute ở tham số phạt cuối cùng trên đường đi của nó.
:::

Các chữ số không có hạng thấp một cách chính xác. Ma trận đã quy tâm có hạng 61, và các giá trị kỳ dị của nó giảm chậm sau vài giá trị đầu tiên. Vì vậy phép hoàn thiện có ích, nhưng nó không tái tạo lại được các điểm ảnh bị ẩn. Trong @sec:mcp-soft-impute một ma trận mô phỏng có hạng đúng bằng 5 được hoàn thiện với sai số tương đối dưới $10^{-4}$.

Ứng dụng nổi tiếng nhất không có hình ảnh nào. Một dịch vụ phim có một ma trận với một hàng cho mỗi người dùng và một cột cho mỗi bộ phim. Một phần tử là điểm đánh giá mà một người dùng cho một bộ phim. Mỗi người dùng chỉ đánh giá ít phim, nên gần như mọi phần tử đều bị thiếu, và chúng không bị thiếu một cách ngẫu nhiên. Dịch vụ gợi ý những bộ phim có các phần tử được hoàn thiện cao nhất. Mô hình hạng thấp nói rằng một vài sở thích giải thích được các điểm đánh giá.

::: check chk:mcp-opening
1. Ở $f = \frac12$, có bao nhiêu phần tử của các chữ số bị ẩn? Ba điểm ảnh bằng 0 trong mọi ảnh. Trung bình cột đặt gì vào các phần tử bị ẩn của chúng?
2. Một ma trận $1797 \times 64$ hạng 5 có bao nhiêu số tự do?
3. Vì sao các điểm đánh giá của một dịch vụ phim không bị thiếu hoàn toàn ngẫu nhiên?
:::
