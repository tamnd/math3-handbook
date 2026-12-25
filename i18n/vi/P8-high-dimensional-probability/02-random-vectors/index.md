---
title: "Vectơ ngẫu nhiên trong số chiều cao"
source: content/P8-high-dimensional-probability/02-random-vectors/index.md
source_hash: "5a5c706b"
translator: agent
reviewed_by: ""
---

Lấy $1000$ số chuẩn tắc độc lập và viết chúng thành một vectơ $g$. Độ dài của vectơ này là căn của một tổng gồm $1000$ bình phương ngẫu nhiên, nhưng nó gần như hằng số. Độ dài nằm giữa $28$ và $36$ với xác suất lớn hơn $0.99999$, và độ lệch chuẩn của nó là $0.71$. Một vectơ thứ hai, lấy theo cùng cách, gần như trực giao với vectơ thứ nhất. @fig:rvd-opening so sánh các độ dài với ba giá trị của số chiều.

::: figure fig:rvd-opening {fig=p8-rvd-opening width=1.0 panels=2}
Độ dài $\lvert g \rvert$ của $150$ vectơ Gauss chuẩn tắc trong mỗi số chiều $n = 2$, $20$ và $1000$. (a) Các độ dài, với những đoạn ngắn tại các kỳ vọng $1.25$, $4.42$ và $31.6$. (b) Cũng các độ dài và kỳ vọng đó, chia cho $\sqrt n$. Với $n = 1000$, tất cả đều gần $1$.
:::

Trong mặt phẳng, phần lớn các điểm của một đám mây Gauss không ở xa gốc tọa độ. Trong số chiều $1000$, không có điểm nào của mẫu ở gần gốc tọa độ, và các điểm nằm trong một lớp vỏ mỏng. Chương này đo lớp vỏ đó cho nhiều phân phối, và tìm ra những phân phối nào giống phân phối Gauss theo mọi hướng.

## Mục tiêu

Sau chương này bạn có thể:

- chặn khoảng cách từ $\lvert X \rvert$ đến $\sqrt n$ khi các tọa độ độc lập, với một hằng số không phụ thuộc vào $n$;
- xác định một vectơ ngẫu nhiên có đẳng hướng hay không, và làm cho nó đẳng hướng bằng một ánh xạ tuyến tính;
- tính hoặc chặn chuẩn dưới Gauss của một vectơ ngẫu nhiên, với mặt cầu, hình lập phương, phân phối Gauss và một vectơ ngẫu nhiên của một cơ sở;
- tìm phân phối của một số tọa độ của một điểm ngẫu nhiên trên mặt cầu, và chứng minh phân phối này tiến tới một phân phối Gauss;
- chứng tỏ số hướng gần như trực giao trong $\mathbb{R}^n$ có thể tăng theo hàm mũ của $n$;
- chứng minh bất đẳng thức Grothendieck, và làm tròn các vectơ đơn vị thành các dấu.

## Kiến thức cần có

Từ Chương 1 bạn cần các chuẩn $\lVert \cdot \rVert_{\psi_2}$ và $\lVert \cdot \rVert_{\psi_1}$, chuẩn của một tổng (@prop:sgv-sum) và bất đẳng thức Bernstein (@thm:sgv-bernstein). Từ N6 bạn cần phép đổi biến (@thm:cvar-change-of-variables) với tọa độ cực (@thm:cvar-polar), bất đẳng thức Jensen (@prop:lsp-jensen), định lý Tonelli (@thm:fub-tonelli) và các định lý hội tụ đơn điệu và hội tụ bị trội (@thm:mct-monotone, @thm:mct-dominated). Từ P1 bạn cần bất đẳng thức Hoeffding (@thm:hoeffding) và cận hợp (@thm:union-bound). Từ P3 bạn cần các vectơ Gauss (@def:lind-gaussian-vector, @prop:lind-gaussian-linear). Một lời giải dùng hàm đặc trưng (@prop:chf-vector-uniqueness) và định lý Prokhorov (@thm:wconv-prokhorov). Từ A1 và A2 bạn cần các ma trận đối xứng (@thm:spectral-real, @thm:spec-square-root), và một chứng minh dùng tensor (@def:tp-tensor-product).

Trong chương này $\lvert x \rvert$ là độ dài Euclid, còn $g$ là một vectơ Gauss chuẩn tắc: $n$ tọa độ của nó độc lập và có phân phối $N(0, 1)$. Các chữ $C$ và $c$ chỉ những hằng số tuyệt đối dương. Chúng không phụ thuộc vào $n$ hay vào phân phối, và có thể thay đổi từ phát biểu này sang phát biểu khác.

Các chương trình nằm trong `examples/P8/vectors/`.
