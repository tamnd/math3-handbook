---
title: "Đa tạp afin và Nullstellensatz trong hình học"
source: content/G7-algebraic-varieties/01-affine-varieties/index.md
source_hash: "c413a993"
translator: agent
reviewed_by: ""
---

Đường cong $y^2 = x^3 + x^2$ tự cắt nó tại gốc tọa độ (@fig:avar-opening). Hãy cất hình đi và chỉ giữ lại một thứ: các đa thức theo $x$ và $y$, xem như các hàm trên đường cong. Bạn không còn thấy điểm nào nữa. Bạn vẫn biết gì về đường cong? Bạn có thể tìm lại các điểm của nó, đếm số mảnh của nó và nói rằng nó tự cắt không?

::: figure fig:avar-opening {fig=g7-avar-opening width=0.8}
Các điểm thực của đường cong $y^2 = x^3 + x^2$, vẽ bởi ánh xạ $t \mapsto (t^2 - 1, \, t^3 - t)$. Số bên cạnh mỗi chấm là giá trị của $t$ tại đó. Hai giá trị $t = 1$ và $t = -1$ cho cùng một điểm, là gốc tọa độ.
:::

Trên một trường đóng đại số, câu trả lời là bạn biết tất cả. Các điểm của một đa tạp là các iđêan tối đại của vành các hàm đa thức của nó. Các tập con đóng của nó là các iđêan căn, và các tập con đóng bất khả quy của nó là các iđêan nguyên tố. Một ánh xạ giữa hai đa tạp được cho bởi các đa thức chính là một đồng cấu giữa hai vành của chúng, theo chiều ngược lại. Chỗ tự cắt cũng nhìn thấy được: vành của đường cong là một vành con của $k[t]$, và nó nhỏ hơn $k[t]$ vì các hàm của nó không phân biệt được $t = 1$ với $t = -1$. Định lý đứng sau cuốn từ điển này là Nullstellensatz của A7. Chương này đọc nó như hình học.

## Mục tiêu

Sau chương này, bạn có thể:

- đi lại giữa một đa tạp, iđêan của nó và vành tọa độ của nó;
- tìm bao đóng trong tôpô Zariski, và chứng minh các đồng nhất thức trên một tập mở trù mật;
- tách một đa tạp thành các thành phần bất khả quy, và tách một siêu mặt bằng cách phân tích phương trình của nó thành nhân tử;
- tính kéo lùi của một ánh xạ đa thức, và đọc từ đó xem ánh xạ có trội không, có là một đẳng cấu lên một đa tạp con đóng không;
- làm việc với các tích và với các tập mở chính, và thấy $\mathrm{GL}_n$ và $\mathrm{SL}_n$ là các đa tạp afin;
- tìm phương trình của một đường cong được cho bởi các đa thức theo $t$, và đếm số điểm của một đa tạp trên $\mathbb{F}_p$ bằng một chương trình.

## Kiến thức cần có

Từ A7 bạn cần [[prime-spectrum|phổ nguyên tố]], [[zariski-topology|tôpô Zariski]], [[irreducible-space|không gian bất khả quy]] và [[irreducible-component|thành phần bất khả quy]] (Chương 1), và vành $A_f$ trong đó một phần tử $f$ được nghịch đảo (Chương 2). Một ví dụ dùng [[integral-extension|mở rộng nguyên]] (Chương 5). Từ A7, Chương 6, bạn cần [[hilbert-nullstellensatz|định lý không điểm]] (Nullstellensatz) và [[coordinate-ring|vành tọa độ]]; cả hai được phát biểu lại trong @sec:avar-dictionary. Từ A4 bạn cần [[affine-variety|đa tạp afin]] và [[noetherian-ring|vành Noether]] (Chương 11), và tính chất [[unique-factorization-domain|miền phân tích duy nhất]] của [[multivariate-polynomial-ring|vành đa thức nhiều biến]] cùng bổ đề Gauss (Chương 5). Từ A5 bạn cần [[resultant|kết thức]] (Chương 2). Từ A6 bạn cần [[tensor-product-algebras|tích tensor của các đại số]] (Chương 5). Từ G1 bạn cần [[topological-space|không gian tôpô]], cơ sở, bao đóng, ánh xạ liên tục, không gian con, tích và không gian liên thông (các Chương 1 đến 4), và không gian Hausdorff (Mục 5.2).
