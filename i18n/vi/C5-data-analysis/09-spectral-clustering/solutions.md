---
title: "Lời giải"
source: content/C5-data-analysis/09-spectral-clustering/solutions.md
source_hash: "0a2549a0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spc-opening
1. Tổng các bậc bằng hai lần số cạnh, $2 \cdot 78 = 156$. Đường chéo của $L = D - A$ là các bậc, nên vết của $L$ cũng là 156.
2. Vectơ Fiedler $f$ trực giao với vectơ riêng $\mathbf{1}$ của $\lambda_1 = 0$, nên $\sum_i f_i = 0$. Vì $f \ne 0$, nó có các thành phần mang cả hai dấu.
3. Nếu giữ quy ước rằng thành phần âm nghĩa là câu lạc bộ của huấn luyện viên, thì cách chia theo dấu đặt sai mọi thành viên trừ 3 và 9. Nhưng cách chia thành hai tập vẫn như cũ. Khi ghép mỗi phía với câu lạc bộ của phần lớn thành viên trong phía đó, cách chia theo dấu lại chỉ đặt sai các thành viên 3 và 9.
:::

::: answer chk:spc-graphs
1. $\sum_i d_i = \sum_i \sum_j w_{ij}$. Các số hạng trên đường chéo bằng 0, và mỗi cặp $i < j$ xuất hiện hai lần, dưới dạng $w_{ij}$ và $w_{ji} = w_{ij}$.
2. Trong đồ thị $k$ láng giềng gần nhất, mỗi điểm được nối với $k$ điểm gần nó nhất. Trong đồ thị láng giềng tương hỗ, một điểm chỉ được nối với $j$ nếu nó cũng nằm trong $k$ điểm gần $j$ nhất. Một điểm ở xa mọi điểm khác không nằm trong nhóm gần nhất của điểm nào, nên nó có bậc 0.
3. Khi $\sigma \to 0$, mọi trọng số tiến về 0, và trọng số của các cặp gần nhất ngày càng lấn át các cặp khác. Khi $\sigma \to \infty$, mọi trọng số tiến về 1, và $W$ tiến về đồ thị đầy đủ, vốn không chứa thông tin gì về dữ liệu.
:::

::: answer chk:spc-laplacians
1. $D^{-1/2} L_{\mathrm{sym}} D^{1/2} = D^{-1/2} D^{-1/2} L D^{-1/2} D^{1/2} = D^{-1} L = L_{\mathrm{rw}}$.
2. Số chiều là 3. Một cơ sở là $D^{1/2} \mathbf{1}_{A_1}$, $D^{1/2} \mathbf{1}_{A_2}$, $D^{1/2} \mathbf{1}_{A_3}$ cho ba thành phần liên thông $A_j$.
3. Một đồ thị liên thông có một thành phần liên thông, nên theo phần 4 của @thm:spc-laplacians, trị riêng 0 có bội 1, và $\lambda_2 > \lambda_1 = 0$.
:::

::: answer chk:spc-cuts
1. Hai nửa $\{1, 2\}$ và $\{3, 4\}$ có lát cắt trọng số 1, kích thước 2 và 2, thể tích 3 và 3. Vậy lát cắt tỉ lệ là $\frac12 + \frac12 = 1$ và lát cắt chuẩn hóa là $\frac13 + \frac13 = \frac23$.
2. Lát cắt của một đỉnh đơn lẻ là bậc của nó, vốn nhỏ với một đỉnh có ít cạnh. Một cách chia thành hai tập lớn của một đồ thị có các nhóm dày đặc phải cắt nhiều cạnh, trừ khi nó đi theo các nhóm.
3. Một vectơ riêng $g$ của $L_{\mathrm{rw}}$ ứng với $\lambda_2$, tức là $g = D^{-1/2} u$ với $u$ là một vectơ riêng của $L_{\mathrm{sym}}$. Nó thỏa mãn $L g = \lambda_2 D g$.
:::

::: answer chk:spc-algorithm
1. Một cơ sở khác là $U Q$ với $Q$ trực giao, và nó biến $t_i$ thành $Q^{\mathsf T} t_i$. Mọi khoảng cách giữa các điểm giữ nguyên, nên mỗi phân hoạch có cùng giá trị hàm mục tiêu và k-means++ chọn với cùng các xác suất.
2. Các hàng là $u_i = \sqrt{d_i / \operatorname{vol} A_j} \, q_j$ với $i \in A_j$. Độ dài $\sqrt{d_i / \operatorname{vol} A_j}$ của chúng nhỏ khi $d_i$ nhỏ.
3. Mỗi bước Lanczos cần một phép nhân với $L_{\mathrm{sym}}$, tốn $O(nk)$ phép tính, và vài trăm bước cho ra các vectơ riêng ta cần. Một bộ giải cho ma trận đầy tốn $O(n^3)$ phép tính và lưu $n^2$ số.
:::

::: answer chk:spc-perturbation
1. Ma trận bậc và $W$ đều tuyến tính theo các trọng số, nên ma trận Laplace của $W_0 + W_1$ là $(D_0 + D_1) - (W_0 + W_1) = L_0 + E$.
2. $\lambda_{k + 1}(L_0)$ là trị riêng khác không nhỏ nhất trong các nhóm, nên nó đo mức độ gắn kết của nhóm kém nhất. Khe thỏa mãn $\delta \ge \lambda_{k + 1}(L_0) - \lVert E \rVert$, nên $\lambda_{k + 1}(L_0)$ nhỏ cho khe nhỏ và cận lớn.
3. Không cho gì cả, vì sin của một góc dù sao cũng không vượt quá 1.
:::

::: answer chk:spc-cheeger
1. Với $a, b > 0$, $\frac{1}{\min(a, b)} \le \frac1a + \frac1b \le \frac{2}{\min(a, b)}$. Nhân với $w(S, \bar S)$, với $a = \operatorname{vol} S$ và $b = \operatorname{vol} \bar S$.
2. @prop:spc-sweep cần một giá có thể tích không vượt quá $\operatorname{vol} V / 2$. Phép dịch theo trung vị có trọng số làm cho giá của cả $z^+$ và $z^-$ đủ nhỏ, và nó không làm tăng thương Rayleigh.
3. $0.01 \le \varphi(G) \le \sqrt{0.04} = 0.2$.
:::

## Lời giải

::: solution exr:spc-path-laplacian
$D = \operatorname{diag}(1, 2, 2, 1)$. $L$ có các hàng $(1, -1, 0, 0)$, $(-1, 2, -1, 0)$, $(0, -1, 2, -1)$, $(0, 0, -1, 1)$. $L_{\mathrm{sym}}$ có đường chéo bằng 1, các phần tử $-1/\sqrt 2$ ứng với các cạnh $\{1, 2\}$ và $\{3, 4\}$, và $-\frac12$ ứng với $\{2, 3\}$. Với $L_{\mathrm{rw}} g = \lambda g$, hai hàng đầu cho $g_1 - g_2 = \lambda g_1$ và $g_2 - (g_1 + g_3)/2 = \lambda g_2$. Với $g = (a, b, b, a)$, chúng cho $b = (1 - \lambda) a$ và $\lambda = 0$ hoặc $\lambda = \frac32$. Với $g = (a, b, -b, -a)$, chúng cho $\lambda = \frac12$ hoặc $\lambda = 2$. Các vectơ riêng là $(1, 1, 1, 1)$, $(2, 1, -1, -2)$, $(2, -1, -1, 2)$ và $(1, -1, 1, -1)$ ứng với $0$, $\frac12$, $\frac32$, $2$. Theo @thm:spc-laplacians, $L_{\mathrm{sym}}$ có cùng các trị riêng với $L_{\mathrm{rw}}$.
:::

::: solution exr:spc-conductance-hand
Các bậc là 5 với các đỉnh 0, 2, 3, 7, 8, rồi 4 với 1, 4, 5, 6, 9, và 1 với lá, nên $\operatorname{vol} V = 46$. Lá có $\varphi = 1/1 = 1$. Nhóm bên phải có lát cắt 2 và thể tích 22, nên $\varphi = 2/22 = 1/11 = 0.0909$. Tập $\{0, \dots, 4\}$ có lát cắt 3, từ hai cầu nối và lá, và thể tích 23, nên $\varphi = 3/23 = 0.1304$. Cả ba đều lớn hơn $\lambda_2 / 2 = 0.0695$.
:::

::: solution exr:spc-star
Tâm có bậc $m$ và mỗi lá có bậc 1, nên $M = D^{-1/2} W D^{-1/2}$ có các phần tử $1/\sqrt m$ giữa tâm và mỗi lá. Một vectơ bằng 0 tại tâm và có tổng bằng 0 trên các lá thỏa mãn $M x = 0$, điều này cho trị riêng 1 của $L_{\mathrm{sym}} = I - M$ với bội $m - 1$. Trên không gian sinh bởi vectơ tâm $e_c$ và vectơ chỉ thị $v$ của các lá, $M e_c = v / \sqrt m$ và $M v = \sqrt m \, e_c$. Vậy ở đó $M$ có các trị riêng $\pm 1$, và $L_{\mathrm{sym}}$ có 0 và 2. Một tập gồm $a$ lá có lát cắt $a$ và thể tích $a \le m$, nên $\varphi = 1$. Một tập chứa tâm có phần bù gồm các lá, với cùng độ dẫn. Vậy $\varphi(K_{1, m}) = 1$.
:::

::: solution exr:spc-incidence
Hàng $e$ của $B$ có $+1$ tại $i$ và $-1$ tại $j$, nên $(B f)_e = f_i - f_j$, và $f^{\mathsf T} B^{\mathsf T} \Omega B f = \sum_e w_e (f_i - f_j)^2$. Phần tử $(i, i)$ của $B^{\mathsf T} \Omega B$ là $\sum_{e \ni i} w_e = d_i$, và phần tử $(i, j)$ là $-w_{ij}$. Vậy $B^{\mathsf T} \Omega B = L$, và dạng toàn phương là tổng trên các cạnh.
:::

::: solution exr:spc-gershgorin
Hàng $i$ của $L_{\mathrm{rw}} = I - D^{-1} W$ có phần tử đường chéo 1 và các phần tử khác $-w_{ij} / d_i$, với tổng các giá trị tuyệt đối bằng 1. Vậy mỗi đĩa có tâm 1 và bán kính 1, và nó cắt đường thẳng thực theo $[0, 2]$. Các trị riêng là thực theo @thm:spc-laplacians, nên chúng nằm trong $[0, 2]$. Với $L$, đĩa của hàng $i$ có tâm $d_i$ và bán kính $d_i$, điều này cho $[0, 2 d_{\max}]$.
:::

::: solution exr:spc-d-inner
$\langle L_{\mathrm{rw}} x, y \rangle_D = (D^{-1} L x)^{\mathsf T} D y = x^{\mathsf T} L y$, biểu thức này đối xứng theo $x$ và $y$ vì $L$ đối xứng. Vậy $L_{\mathrm{rw}}$ tự liên hợp đối với tích vô hướng $\langle \cdot, \cdot \rangle_D$, và định lý phổ trong không gian tích vô hướng này cho các trị riêng thực và một cơ sở gồm các vectơ riêng trực chuẩn đối với tích vô hướng đó.
:::

::: solution exr:spc-bipartite
Cho một thành phần liên thông $C$ là hai phía với hai phần $X$ và $Y$, và cho $g = \mathbf{1}_X - \mathbf{1}_Y$. Mỗi cạnh của $C$ có $(g_i - g_j)^2 = 4 = 2 g_i^2 + 2 g_j^2$, và các cạnh khác cho 0 ở cả hai vế. Vậy $g^{\mathsf T} L g = 2 g^{\mathsf T} D g$, và $R(g) = 2$. Trị riêng lớn nhất của $L_{\mathrm{sym}}$ là giá trị lớn nhất của $R(D^{-1/2} v)$, giá trị này không vượt quá 2 và ở đây bằng 2, nên 2 là một trị riêng. Ngược lại, cho $R(g) = 2$. Đẳng thức trong $(g_i - g_j)^2 \le 2 g_i^2 + 2 g_j^2$ có nghĩa là $(g_i + g_j)^2 = 0$, nên $g_j = -g_i$ trên mỗi cạnh. Trên một thành phần liên thông mà $g$ không đồng nhất bằng 0, $\lvert g \rvert$ là hằng số dương, và các tập nơi $g > 0$ và $g < 0$ chia nó thành hai phần mà bên trong mỗi phần không có cạnh nào.
:::

::: solution exr:spc-kway-ratio
1. Các cột có giá rời nhau và độ dài 1. Với cột $j$, một cạnh cho $(h_{ij} - h_{lj})^2 = 1 / \lvert A_j \rvert$ khi nó nối $A_j$ với $\bar A_j$ và cho 0 trong trường hợp khác. Vậy $h_j^{\mathsf T} L h_j = w(A_j, \bar A_j) / \lvert A_j \rvert$, và vết là tổng của chúng.
2. Theo @eq:eym-trace-max, giá trị lớn nhất của $\operatorname{tr}(H^{\mathsf T} (-L) H)$ là tổng của $k$ trị riêng lớn nhất của $-L$, tức là $-(\lambda_1 + \dots + \lambda_k)$, đạt được tại các vectơ riêng.
3. $\lambda_1 = 0$, nên $\operatorname{RatioCut} = \operatorname{tr}(H^{\mathsf T} L H) \ge \lambda_2 + \dots + \lambda_k$.
:::

::: solution exr:spc-kway-ncut
Bây giờ $h_j^{\mathsf T} D h_j = \operatorname{vol} A_j / \operatorname{vol} A_j = 1$ và các phần tử khác của $H^{\mathsf T} D H$ bằng 0. Như trước, $h_j^{\mathsf T} L h_j = w(A_j, \bar A_j) / \operatorname{vol} A_j$. Với $T = D^{1/2} H$, $T^{\mathsf T} T = I_k$ và $\operatorname{tr}(H^{\mathsf T} L H) = \operatorname{tr}(T^{\mathsf T} L_{\mathrm{sym}} T)$. @eq:eym-trace-max áp dụng cho $-L_{\mathrm{sym}}$ cho cận $\lambda_1 + \dots + \lambda_k$ của $L_{\mathrm{sym}}$, với $\lambda_1 = 0$. Giá trị nhỏ nhất trên mọi $T$ có các cột trực chuẩn đạt được tại các vectơ riêng, tức là tại $U$.
:::

::: solution exr:spc-perturbation-rows
1. $\lVert \hat U - Z Q \rVert_F^2 = \operatorname{tr}(\hat U^{\mathsf T} \hat U) + \operatorname{tr}(Q^{\mathsf T} Z^{\mathsf T} Z Q) - 2 \operatorname{tr}(Q^{\mathsf T} Z^{\mathsf T} \hat U) = 2k - 2 \operatorname{tr}(R P^{\mathsf T} P \cos \Theta \, R^{\mathsf T}) = 2k - 2 \sum_i \cos \theta_i$. Với $c \in [0, 1]$, $1 - c \le 1 - c^2$.
2. Với $\theta_{\max}$ là góc lớn nhất, $\sum_i \sin^2 \theta_i \le k \sin^2 \theta_{\max} = k \lVert \sin \Theta \rVert^2 \le k \lVert E \rVert^2 / \delta^2$ theo @thm:spc-perturbation.
3. Nếu có $N$ hàng nằm cách một khoảng $r$ trở lên, thì $N r^2 \le \lVert \hat U - Z Q \rVert_F^2 \le 2k \lVert E \rVert^2 / \delta^2$.
:::

::: solution exr:spc-cheeger-tight
1. Các đỉnh của $Q_d$ là các vectơ $x \in \{0, 1\}^d$. Với $s \subseteq \{1, \dots, d\}$, đặt $\chi_s(x) = (-1)^{\sum_{b \in s} x_b}$. Đổi tọa độ $b$ làm đổi dấu của $\chi_s$ khi $b \in s$, nên $L \chi_s = 2 \lvert s \rvert \chi_s$. Đồ thị là $d$-chính quy, nên $L_{\mathrm{sym}} = L / d$ và $\lambda_2 = 2/d$. Tập $\{x_1 = 0\}$ có $2^{d - 1}$ đỉnh, thể tích $d \, 2^{d - 1}$ và lát cắt $2^{d - 1}$, nên độ dẫn của nó là $1/d = \lambda_2 / 2$. Vậy $\varphi(Q_d) \le 1/d$, và vế trái của @thm:spc-cheeger cho $\varphi(Q_d) \ge \lambda_2 / 2 = 1/d$.
2. Các vectơ $\cos(2 \pi j v / n)$ và $\sin(2 \pi j v / n)$ là các vectơ riêng của $L$ ứng với $2 - 2 \cos(2 \pi j / n)$, và $L_{\mathrm{sym}} = L / 2$, nên $\lambda_2 = 1 - \cos(2\pi/n)$. Một tập là hợp của $r \ge 1$ cung có lát cắt $2r \ge 2$, và phía nhỏ hơn có thể tích không vượt quá $n$, nên $\varphi \ge 2/n$, với đẳng thức cho một cung gồm $n/2$ đỉnh. Vì $\sqrt{2 \lambda_2} = 2 \sin(\pi/n)$, tỉ số là $(2/n) / (2 \sin(\pi / n)) \to 1/\pi$.
:::

::: solution exr:spc-ncut-assoc
$\operatorname{vol} A = w(A, A) + w(A, B)$, nên $w(A, B) / \operatorname{vol} A = 1 - w(A, A) / \operatorname{vol} A$, và tương tự với $B$. Cộng lại ta được $\operatorname{Ncut} = 2 - \operatorname{Nassoc}$. Với lát cắt tỉ lệ thì không có đẳng thức như vậy: $\lvert A \rvert$ không phụ thuộc vào các cạnh, và hai cách chia có cùng kích thước và cùng lát cắt có thể khác nhau rất nhiều về trọng số bên trong.
:::

::: solution exr:spc-ncut-walk
$(\pi P)_j = \sum_i (d_i / \operatorname{vol} V) (w_{ij} / d_i) = d_j / \operatorname{vol} V$, nên $\pi$ là phân phối dừng. $\Pr(X_0 \in A, X_1 \in \bar A) = \sum_{i \in A} \sum_{j \in \bar A} (d_i / \operatorname{vol} V)(w_{ij} / d_i) = w(A, \bar A) / \operatorname{vol} V$, và $\Pr(X_0 \in A) = \operatorname{vol} A / \operatorname{vol} V$. Vậy xác suất có điều kiện thứ nhất là $w(A, \bar A) / \operatorname{vol} A$, xác suất thứ hai là $w(A, \bar A) / \operatorname{vol} \bar A$, và tổng của chúng là $\operatorname{Ncut}(A, \bar A)$. Độ dẫn $\varphi(A)$ là số lớn hơn trong hai xác suất đó.
:::

::: hint exr:spc-karate-lanczos
Với vectơ khởi đầu của @sec:spc-algorithm, 17 bước là đủ. Sai số của $\lambda_2$ là $5.3 \cdot 10^{-10}$ sau 16 bước và $3.0 \cdot 10^{-11}$ sau 17 bước. Vectơ hội tụ chậm hơn, đúng như @thm:arn-kaniel-paige khiến ta dự đoán: sau 16 bước, sai số lớn nhất trong các thành phần của nó là $1.0 \cdot 10^{-5}$. Tập quét tốt nhất là câu lạc bộ của người quản lý cùng với thành viên 9, có độ dẫn $10/76 = 0.1316$.
:::

::: hint exr:spc-moons-graph
Hãy đếm số thành phần liên thông trước. Một đồ thị có nhiều hơn hai thành phần liên thông sẽ chia cắt một hình trăng khuyết, và một đồ thị có các cạnh nối giữa hai hình trăng khuyết gần các đầu mút của chúng có thể nối chúng lại. Đồ thị Gauss luôn liên thông, nên chỉ có độ lớn của các trọng số giữa hai hình trăng khuyết là quan trọng.
:::

::: hint exr:spc-digits-variants
Dùng phương pháp Lanczos với trực giao hóa lại đầy đủ cho mỗi đồ thị, với 200 bước, và kiểm tra phần dư của các cặp Ritz. Tìm các cụm chứa các chữ số một từ bảng tương liên, như trong @fig:spc-digits.
:::

::: hint exr:spc-blobs-gap
Tính sáu trị riêng nhỏ nhất bằng một bộ giải cho ma trận đầy với mỗi $\sigma$. Với $\sigma$ nhỏ, đồ thị tách thành nhiều hơn ba mảnh, và với $\sigma$ lớn, ba nhóm nhập lại với nhau.
:::

::: solution exr:spc-lean-ones
Sau `ext i`, mục tiêu là hàng $i$ của $L \mathbf{1}$. Công thức theo hàng biến nó thành $\sum_{j \sim i} (1 - 1)$, và `simp` rút gọn biểu thức này về 0.

```lean
import Mathlib.Combinatorics.SimpleGraph.LapMatrix

open Matrix

theorem spc_lap_ones {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    G.lapMatrix ℝ *ᵥ (fun _ => (1 : ℝ)) = 0 := by
  ext i
  rw [SimpleGraph.lapMatrix_mulVec_apply']
  simp
```
:::
