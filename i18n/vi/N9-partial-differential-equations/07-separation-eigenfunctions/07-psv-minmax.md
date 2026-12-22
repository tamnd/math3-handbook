---
title: "Min-max và so sánh"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/07-psv-minmax.md
source_hash: "ecc4a69f"
translator: agent
reviewed_by: ""
---

## Công thức của Courant

Số $\frac{D(u, u)}{\lVert u \rVert^2}$ là [[rayleigh-quotient|thương Rayleigh]] của $u \in V(U)$, $u \ne 0$. Giá trị nhỏ nhất của nó là $\lambda_1$ (@sec:psv-general). Các trị riêng khác có một công thức tương tự, không nhắc đến hàm riêng nào. Cho $U$ bị chặn, mở và khác rỗng.

::: theorem thm:psv-minmax (Công thức min-max của Courant) {lean="none: needs the Dirichlet eigenfunctions of a bounded open set, which Mathlib does not have"}
Với mỗi $k \ge 1$
$$ \lambda_k = \min_{\dim E = k} \ \max_{u \in E, \, u \ne 0} \frac{D(u, u)}{\lVert u \rVert^2} , $$ {#eq:psv-minmax}
trong đó $E$ chạy trên các không gian con có số chiều $k$ của $V(U)$. Giá trị nhỏ nhất đạt được tại không gian sinh bởi $\varphi_1, \dots, \varphi_k$.
:::

::: proof
Cho $T$ là thu hẹp lên không gian Hilbert $V(U)$ của toán tử $G$ trong @eq:psv-green-operator, nên $D(Tu, v) = \langle u, v \rangle$. Toán tử này tự liên hợp đối với $D$. Nó compact: theo Bước 2 của chứng minh @thm:psv-eigenfunctions, một dãy bị chặn trong $V(U)$ có một dãy con hội tụ trong $L^2(U)$, và $G$ bị chặn từ $L^2(U)$ vào $V(U)$. Các vectơ riêng của nó là các hàm $\lambda_k^{-1/2} \varphi_k$ với các trị riêng $\frac{1}{\lambda_k}$, và theo Bước 4 ở đó, chúng đầy đủ trong $V(U)$. Vậy trị riêng dương thứ $k$ của $T$, kể cả bội, là $\frac{1}{\lambda_k}$. Thương Rayleigh của $T$ trên $V(U)$ là
$$ R_T(u) = \frac{D(Tu, u)}{D(u, u)} = \frac{\lVert u \rVert^2}{D(u, u)} . $$
Theo @thm:cst-min-max, $\frac{1}{\lambda_k}$ là giá trị lớn nhất của $\min_E R_T$ trên mọi $E$ có số chiều $k$, và giá trị này đạt được tại không gian sinh bởi $k$ vectơ riêng đầu tiên. Lấy nghịch đảo của các số dương này. Khi đó giá trị lớn nhất và giá trị nhỏ nhất đổi chỗ cho nhau.
:::

Cho $N(\lambda)$, hay $N_U(\lambda)$, là số các $\lambda_k$ không vượt quá $\lambda$, kể cả bội. Định lý nói rằng $N(\lambda)$ là số chiều lớn nhất của một không gian con của $V(U)$ trên đó $D(u, u) \le \lambda \lVert u \rVert^2$.

## Tập lớn hơn có âm trầm hơn

::: corollary cor:psv-monotone (Tính đơn điệu theo miền) {lean="none: needs the min-max formula for the Dirichlet eigenvalues, which Mathlib does not have"}
Cho $U$ và $U'$ bị chặn, mở và khác rỗng.

1. Nếu $U \subseteq U'$ thì $\lambda_k(U') \le \lambda_k(U)$ với mọi $k$.
2. Nếu $U_1, \dots, U_p$ là các tập con mở rời nhau của $U$ thì $N_U(\lambda) \ge N_{U_1}(\lambda) + \dots + N_{U_p}(\lambda)$ với mọi $\lambda$.
:::

Đây là **tính đơn điệu theo miền**. Lý do là một hàm trong $V(U)$, khi được thác triển bằng $0$, là một hàm trong $V(U')$ với cùng các tích phân. Vậy một tập lớn hơn có nhiều không gian thử nghiệm hơn. @exr:psv-monotone yêu cầu trình bày chi tiết. Bài tập đó cũng cho thấy phát biểu này sai khi biên cách nhiệt.

@fig:psv-monotone cho thấy thứ tự này với một hình vuông nằm giữa hai hình tròn. Các trị riêng thứ nhất là $4 j_{0,1}^2 = 23.13$ với hình tròn nhỏ, $2\pi^2 = 19.74$ với hình vuông, và $2 j_{0,1}^2 = 11.57$ với hình tròn lớn.

::: figure fig:psv-monotone {fig=n9-psv-monotone width=0.9}
(a) Hình vuông đơn vị nằm giữa hình tròn nội tiếp bán kính $\frac12$ và hình tròn ngoại tiếp bán kính $\frac{1}{\sqrt2}$ của nó. (b) Bốn trị riêng đầu tiên của ba tập, từ trên xuống dưới là của hình tròn nội tiếp, hình vuông và hình tròn ngoại tiếp. Ở mỗi vị trí $k$, tập lớn nhất có giá trị thấp nhất.
:::

## Chặn trên từ các hàm thử nghiệm

Mỗi $u \in V(U)$ cho $\lambda_1 \le \frac{D(u, u)}{\lVert u \rVert^2}$. Một phỏng đoán tốt cho một chặn tốt.

::: example ex:psv-trial (Cái trống không cần hàm Bessel)
Trên hình tròn đơn vị, đặt $u = 1 - r^2$. Hàm này thuộc $V(B)$ theo @prop:psv-classical. Khi đó $|\nabla u|^2 = 4r^2$, nên
$$ D(u, u) = 2\pi \int_0^1 4 r^3 \, dr = 2\pi , \qquad \lVert u \rVert^2 = 2\pi \int_0^1 (1 - r^2)^2 \, r \, dr = \frac\pi3 . $$
Vậy $\lambda_1 \le 6$. Giá trị đúng là $j_{0,1}^2 = 5.7832$, thấp hơn chưa đến $4$ phần trăm. Sai số của hàm lớn hơn sai số của trị riêng. Với $u = \varphi_1 + \delta \varphi_k$ và $\delta$ nhỏ, thương bằng $\lambda_1 + \frac{\delta^2}{1 + \delta^2} (\lambda_k - \lambda_1)$, nên sai số có cấp $\delta^2$.
:::

::: check chk:psv-minmax
1. Miền hình chữ L của @fig:psv-general nằm giữa một hình vuông cạnh $2$ và một hình chữ nhật $(0, 2) \times (0, 1)$. Từ đó suy ra những chặn nào cho $\lambda_1$?
2. Vì sao @eq:psv-minmax sai nếu “min” và “max” đổi chỗ cho nhau?
3. Một hàm thử nghiệm có thể cho một chặn dưới của $\lambda_1$ không?
:::
