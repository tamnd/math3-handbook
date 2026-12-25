---
title: "Bài tập"
source: content/C5-data-analysis/09-spectral-clustering/exercises.md
source_hash: "741d4f32"
translator: agent
reviewed_by: ""
---

::: exercise exr:spc-path-laplacian {level=1}
Cho $P_4$ là đường đi với các đỉnh 1, 2, 3, 4 và các cạnh $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, tất cả có trọng số 1. Hãy viết ra $D$, $L$ và $L_{\mathrm{sym}}$. Chứng minh rằng các trị riêng của $L_{\mathrm{sym}}$ là $0$, $\frac12$, $\frac32$ và $2$, và với mỗi trị riêng hãy cho một vectơ riêng của $L_{\mathrm{rw}}$.
:::

::: exercise exr:spc-conductance-hand {level=1}
Với đồ thị của @fig:spc-cuts, các đỉnh 0 đến 4 tạo thành $K_5$ bên trái, các đỉnh 5 đến 9 tạo thành bản sao bên phải, và đỉnh 10 là lá. Hãy tìm độ dẫn của lá $\{10\}$, của nhóm bên phải $\{5, \dots, 9\}$ và của tập $\{0, 1, 2, 3, 4\}$. Biết $\lambda_2(L_{\mathrm{sym}}) = 0.1390$, hãy kiểm tra rằng mỗi giá trị đều nằm trên $\lambda_2 / 2$.
:::

::: exercise exr:spc-star {level=1}
Cho $K_{1, m}$ là đồ thị sao với một tâm nối với $m \ge 2$ lá. Chứng minh rằng $L_{\mathrm{sym}}$ có các trị riêng $0$, $1$ với bội $m - 1$, và $2$. Hãy tìm độ dẫn của đồ thị sao.
:::

::: exercise exr:spc-incidence {level=2}
Hãy cho một chứng minh thứ hai của @prop:spc-quadratic-forms. Định hướng mỗi cạnh $e = \{i, j\}$ và cho $B$ là ma trận liên thuộc của @def:lap-incidence, với các hàng đánh chỉ số theo các cạnh. Cho $\Omega$ là ma trận đường chéo của các trọng số cạnh. Chứng minh rằng $L = B^{\mathsf T} \Omega B$, như trong @prop:lap-incidence, và từ đó đọc ra dạng toàn phương.
:::

::: exercise exr:spc-gershgorin {level=2}
Hãy cho một chứng minh thứ hai của @prop:spc-spectrum-range. Chứng minh rằng các đĩa Gershgorin của $L_{\mathrm{rw}}$ (@thm:man-gershgorin) đều có tâm 1 và bán kính 1, và kết luận rằng các trị riêng thực của $L_{\mathrm{rw}}$ nằm trong $[0, 2]$. $L$ có những đĩa nào, và chúng cho cận nào?
:::

::: exercise exr:spc-d-inner {level=2}
Cho $\langle x, y \rangle_D = x^{\mathsf T} D y$. Chứng minh rằng $\langle L_{\mathrm{rw}} x, y \rangle_D = \langle x, L_{\mathrm{rw}} y \rangle_D$. Hãy suy ra phần 2 của @thm:spc-laplacians theo một cách khác: $L_{\mathrm{rw}}$ có các trị riêng thực và một cơ sở gồm các vectơ riêng trực chuẩn đối với $\langle \cdot, \cdot \rangle_D$.
:::

::: exercise exr:spc-bipartite {level=2}
Chứng minh rằng 2 là một trị riêng của $L_{\mathrm{sym}}$ khi và chỉ khi có một thành phần liên thông nào đó của đồ thị là đồ thị hai phía. Với chiều ngược lại, hãy dùng trường hợp đẳng thức trong $(a - b)^2 \le 2 a^2 + 2 b^2$ ở chứng minh của @prop:spc-spectrum-range.
:::

::: exercise exr:spc-kway-ratio {level=3}
Với một phân hoạch $A_1, \dots, A_k$, cho $H$ là ma trận của @sec:spc-cuts với $h_{ij} = 1 / \sqrt{\lvert A_j \rvert}$ khi $i \in A_j$.

1. Chứng minh rằng $H^{\mathsf T} H = I_k$ và $\operatorname{RatioCut}(A_1, \dots, A_k) = \operatorname{tr}(H^{\mathsf T} L H)$.
2. Dùng @eq:eym-trace-max cho $-L$ để chứng minh rằng $\operatorname{tr}(H^{\mathsf T} L H) \ge \lambda_1 + \dots + \lambda_k$ của $L$ với mọi $H$ có các cột trực chuẩn, với đẳng thức khi lấy các vectơ riêng.
3. Kết luận rằng mọi phân hoạch thành $k$ tập đều có $\operatorname{RatioCut} \ge \lambda_2 + \dots + \lambda_k$ của $L$.
:::

::: exercise exr:spc-kway-ncut {level=3}
Lặp lại @exr:spc-kway-ratio cho lát cắt chuẩn hóa, với $h_{ij} = 1 / \sqrt{\operatorname{vol} A_j}$ và $T = D^{1/2} H$. Chứng minh rằng $\operatorname{Ncut}(A_1, \dots, A_k) \ge \lambda_2 + \dots + \lambda_k$ của $L_{\mathrm{sym}}$, và rằng nghiệm tối ưu của bài toán nới lỏng là ma trận $U$ của @alg:spc-njw.
:::

::: exercise exr:spc-perturbation-rows {level=3}
Cho $Z$ và $\hat U$ là các ma trận $n \times k$ có các cột trực chuẩn, và cho $Z^{\mathsf T} \hat U = P \cos \Theta \, R^{\mathsf T}$ là một phân tích SVD, như trong @def:ept-canonical-angles.

1. Với $Q = P R^{\mathsf T}$, chứng minh rằng $\lVert \hat U - Z Q \rVert_F^2 = 2 \sum_i (1 - \cos \theta_i) \le 2 \sum_i \sin^2 \theta_i$.
2. Hãy suy ra, trong bối cảnh của @thm:spc-perturbation, rằng $\lVert \hat U - Z Q \rVert_F \le \sqrt{2k} \, \lVert E \rVert / \delta$.
3. Chứng minh rằng có nhiều nhất $2 k \lVert E \rVert^2 / (\delta^2 r^2)$ hàng của $\hat U$ nằm cách các hàng tương ứng của $Z Q$ một khoảng $r$ trở lên.
:::

::: exercise exr:spc-cheeger-tight {level=3}
1. Chứng minh rằng đồ thị siêu lập phương $Q_d$ có $\lambda_2(L_{\mathrm{sym}}) = 2/d$, và rằng một tập gồm một nửa số đỉnh với tọa độ đầu tiên cố định có độ dẫn $1/d$. Hãy suy ra từ @thm:spc-cheeger rằng $\varphi(Q_d) = 1/d$, nên vế trái của định lý đạt được.
2. Chứng minh rằng chu trình $C_n$ với $n$ chẵn có $\lambda_2(L_{\mathrm{sym}}) = 1 - \cos(2 \pi / n)$ và $\varphi(C_n) = 2 / n$. Chứng minh rằng $\varphi(C_n) / \sqrt{2 \lambda_2} \to 1 / \pi$ khi $n \to \infty$.
:::

::: exercise exr:spc-ncut-assoc {level=4 source=shimalik2000}
Shi và Malik định nghĩa độ liên kết chuẩn hóa $\operatorname{Nassoc}(A, B) = w(A, A) / \operatorname{vol} A + w(B, B) / \operatorname{vol} B$ cho một cách chia $V = A \cup B$. Chứng minh rằng $\operatorname{Ncut}(A, B) = 2 - \operatorname{Nassoc}(A, B)$. Vậy lát cắt chuẩn hóa đồng thời làm cho các nhóm cách xa nhau và chặt chẽ bên trong. Điều đó có đúng với lát cắt tỉ lệ không?
:::

::: exercise exr:spc-ncut-walk {level=4 source=vonluxburg2007}
Cho $X_0, X_1$ là hai bước của bước ngẫu nhiên với ma trận $P = D^{-1} W$, bắt đầu từ $\pi_i = d_i / \operatorname{vol} V$. Chứng minh rằng $\pi$ là phân phối dừng, và rằng
$$ \operatorname{Ncut}(A, \bar A) = \Pr(X_1 \in \bar A \mid X_0 \in A) + \Pr(X_1 \in A \mid X_0 \in \bar A) . $$
Vậy một cách chia có lát cắt chuẩn hóa nhỏ là một cặp tập mà bước ngẫu nhiên ít khi rời khỏi. Hãy biểu diễn $\varphi(A)$ theo cùng cách đó.
:::

::: exercise exr:spc-karate-lanczos {level=2 compute=true}
Với câu lạc bộ karate, hãy tính vectơ Fiedler của $L_{\mathrm{sym}}$ bằng phương pháp Lanczos với trực giao hóa lại đầy đủ và bằng một bộ giải trị riêng cho ma trận đầy, rồi so sánh chúng sau khi chọn dấu. Hãy liệt kê các thành viên ở mỗi phía của cách chia theo dấu và của tập quét tốt nhất, và tìm độ dẫn của tập quét đó. Cần bao nhiêu bước Lanczos để có $\lambda_2$ chính xác tới $10^{-10}$?
:::

::: exercise exr:spc-moons-graph {level=2 compute=true}
Lấy 200 điểm hình trăng khuyết mô phỏng của @sec:spc-algorithm (hạt giống 20261901). Hãy chạy @alg:spc-njw trên đồ thị $k$ láng giềng gần nhất với $k = 3, \dots, 15$, trên đồ thị láng giềng tương hỗ với cùng các $k$ đó, và trên đồ thị Gauss với $\sigma = 0.05, 0.1, \dots, 0.4$. Vẽ chỉ số Rand hiệu chỉnh theo tham số, và giải thích hình dạng của đường biểu diễn bằng số thành phần liên thông của mỗi đồ thị.
:::

::: exercise exr:spc-digits-variants {level=2 compute=true}
Trên đồ thị chữ số viết tay của @sec:spc-graphs, hãy so sánh @alg:spc-njw với hai biến thể: các hàng của $D^{-1/2} U$ không chuẩn hóa độ dài (Shi và Malik), và các vectơ riêng của $L$. Sau đó thay đổi số láng giềng từ 5 đến 20. Hãy báo cáo chỉ số Rand hiệu chỉnh của mỗi cách, và các cụm chứa các chữ số một.
:::

::: exercise exr:spc-blobs-gap {level=2 compute=true}
Với ba nhóm mô phỏng của @fig:spc-spectrum, hãy vẽ $\lambda_4 - \lambda_3$ của $L_{\mathrm{sym}}$ theo $\sigma$ từ 0.1 đến 4. Với $\sigma$ nào thì quy tắc khe trị riêng chọn $k = 3$? Lặp lại với độ lệch chuẩn của các nhóm tăng từ 0.7 lên 1.2.
:::

::: exercise exr:spc-lean-ones {level=2 lean=true}
Trong Lean với Mathlib, ma trận Laplace của một đồ thị đơn là `SimpleGraph.lapMatrix`, và `SimpleGraph.lapMatrix_mulVec_apply'` nói rằng hàng $i$ của $L f$ là $\sum_{j \sim i} (f_i - f_j)$. Hãy chứng minh phần 3 của @thm:spc-laplacians cho các đồ thị này: $L \mathbf{1} = 0$. Mathlib có kết quả này dưới tên `SimpleGraph.lapMatrix_mulVec_one_eq_zero`; hãy chứng minh nó từ công thức theo hàng.

```lean
import Mathlib.Combinatorics.SimpleGraph.LapMatrix

open Matrix

theorem spc_lap_ones {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    G.lapMatrix ℝ *ᵥ (fun _ => (1 : ℝ)) = 0 := by
  sorry
```
:::

::: lean exr:spc-lean-ones
:::

## Cùng trao đổi

- Các thành viên của câu lạc bộ karate đã cắt 11 mối quan hệ, trong khi các cách chia phổ chỉ cắt 10. Các thành viên đã chọn tồi, hay đồ thị các mối quan hệ bỏ sót điều mà họ quan tâm?
- Phân cụm phổ tìm ra các vành vì đồ thị chỉ nối các điểm gần nhau. Ai chọn thế nào là "gần", và lựa chọn đó quyết định bao nhiêu phần của câu trả lời?
- Quy tắc khe trị riêng thất bại trên dữ liệu chữ số viết tay. Bạn có tin một phương pháp cần biết trước số nhóm không, và bạn sẽ chọn số đó thế nào cho dữ liệu không có nhãn?
