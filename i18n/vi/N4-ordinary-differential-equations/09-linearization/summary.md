---
title: "Tóm tắt"
source: content/N4-ordinary-differential-equations/09-linearization/summary.md
source_hash: "5895109e"
translator: agent
reviewed_by: ""
---

- Một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ là một không điểm của $\mathbf{f}$ (@eq:lzn-system). Con lắc, hệ vật săn mồi và con mồi, hai loài cạnh tranh và mô hình SIR (@eq:lzn-sir) có các điểm cân bằng cô lập hoặc, với mô hình SIR, cả một đoạn thẳng các điểm cân bằng. Mô hình SIR có ngưỡng $\rho = \gamma/\beta$: số người đang nhiễm tăng đúng khi $S > \rho$ (@ex:lzn-sir).
- Tuyến tính hóa tại $\mathbf{p}$ là $\mathbf{y}' = A\mathbf{y}$ với ma trận Jacobi $A = D\mathbf{f}(\mathbf{p})$ (@def:lzn-linearization). Đạo hàm của ánh xạ thời gian $t$ tại $\mathbf{p}$ là $e^{tA}$ (@prop:lzn-flow-derivative), nhưng tự điều này không nói gì về $t \to \infty$.
- Với mỗi $\varepsilon > 0$ có một tích trong mà trong đó $(A\mathbf{y}, \mathbf{y})_* \le (\alpha + \varepsilon)|\mathbf{y}|_*^2$, trong đó $\alpha$ là phần thực lớn nhất của một trị riêng (@lem:lzn-adapted). Chuẩn Euclid có thể tăng dọc theo các nghiệm dần tới $\mathbf{0}$ (@fig:lzn-adapted-norm).
- Nếu mọi trị riêng của $A$ có phần thực âm, thì $\mathbf{p}$ hút các nghiệm ở gần với mọi tốc độ $\mu < -\alpha$ (@thm:lzn-attracting). Nếu mọi trị riêng có phần thực dương, các nghiệm ở gần rời đi (@prop:lzn-repelling).
- Một điểm cân bằng là hyperbolic nếu không có trị riêng nào có phần thực $0$ (@def:lzn-hyperbolic), và khi đó $\mathbb{R}^n = E^s \oplus E^u$. Gần một điểm cân bằng hyperbolic, dòng liên hợp tô pô (@def:lzn-conjugate) với tuyến tính hóa của nó (@thm:lzn-hartman-grobman). Trong một chiều, phép liên hợp được dựng từ thời gian để đi tới một điểm (@prop:lzn-one-dimension). Một phép liên hợp giữ nguyên các quỹ đạo và chiều của thời gian, nhưng không giữ sự khác biệt giữa một điểm nút và một điểm tiêu, cũng không giữ các tốc độ.
- Tập ổn định của một điểm cân bằng hyperbolic là một đa tạp trơn, gần $\mathbf{p}$ là đồ thị của một ánh xạ từ $E^s$ vào $E^u$ tiếp xúc với $E^s$ (@def:lzn-stable-set, @thm:lzn-stable-manifold). Với một điểm yên ngựa phẳng có phần phi tuyến Lipschitz nhỏ, một ánh xạ co trên các hàm bị chặn cho đồ thị đó (@prop:lzn-planar-saddle). Các ảnh ngược thời gian của $E^s$ hội tụ về nó (@fig:lzn-graph-transform).
- Các nhánh của các đa tạp của một điểm yên ngựa phẳng được tính bằng cách tích phân từ một điểm rất gần điểm yên ngựa dọc theo một vectơ riêng, xuôi thời gian với nhánh không ổn định và ngược thời gian với nhánh ổn định (@alg:lzn-unstable-manifold). Trong phương trình Duffing tắt dần, đa tạp ổn định phân tách miền hút của hai điểm hút (@fig:lzn-stable-manifold).
- Tại một tâm, các số hạng bậc cao quyết định: $x' = -y + \varepsilon x r^2$, $y' = x + \varepsilon y r^2$ hút, đẩy hoặc có các quỹ đạo đóng tùy theo dấu của $\varepsilon$ (@prop:lzn-center-fails).
- Các điểm cân bằng hyperbolic vẫn tồn tại dưới những thay đổi nhỏ của một tham số. Trong rẽ nhánh yên-nút, một điểm nút và một điểm yên ngựa gặp nhau rồi biến mất (@eq:lzn-saddle-node). Trong rẽ nhánh Hopf, một cặp trị riêng phức đi qua trục ảo, và một quỹ đạo tuần hoàn bán kính khoảng $\sqrt\mu$ ra đời (@thm:lzn-hopf, @fig:lzn-hopf).
