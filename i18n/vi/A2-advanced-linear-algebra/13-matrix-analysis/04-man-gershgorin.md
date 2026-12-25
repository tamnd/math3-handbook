---
title: Các trị riêng nằm ở đâu
source: content/A2-advanced-linear-algebra/13-matrix-analysis/04-man-gershgorin.md
source_hash: "7b243e14"
translator: agent
reviewed_by: ""
---

Các trị riêng của một ma trận lớn tốn kém để tìm, nhưng một miền chứa chúng chỉ tốn một lượt duyệt qua các phần tử. A1 đã gặp miền này trong @exr:eig-gershgorin. Ở đây ta chứng minh nó cùng với nửa sau của nó, phần đếm số trị riêng trong mỗi phần của miền, rồi hỏi các trị riêng di chuyển bao xa khi ma trận di chuyển.

::: definition def:man-gershgorin-disc (Đĩa Gershgorin)
Cho $A$ là một ma trận phức $n \times n$ và $R_i = \sum_{j \ne i} |a_{ij}|$. **Đĩa Gershgorin** thứ $i$ của $A$ là đĩa đóng $D_i = \{ z \in \mathbb{C} : |z - a_{ii}| \le R_i \}$.
:::

::: lean def:man-gershgorin-disc
:::

::: theorem thm:man-gershgorin (Gershgorin)
Cho $A$ là một ma trận phức $n \times n$.

1. Mọi trị riêng của $A$ nằm trong hợp $D_1 \cup \dots \cup D_n$.
2. Nếu hợp của $k$ đĩa không gặp đĩa nào trong $n - k$ đĩa còn lại, thì nó chứa đúng $k$ trị riêng của $A$, tính cả bội đại số.
:::

::: proof
1. Cho $Ax = \lambda x$ với $x \ne 0$, và cho $|x_i|$ là số lớn nhất trong các $|x_j|$. Hàng $i$ cho $(\lambda - a_{ii}) x_i = \sum_{j \ne i} a_{ij} x_j$, nên $|\lambda - a_{ii}| \, |x_i| \le R_i |x_i|$ và $\lambda \in D_i$.
2. Cho $D$ là đường chéo của $A$ và $A(t) = D + t(A - D)$ với $0 \le t \le 1$. Các đĩa của $A(t)$ có tâm $a_{ii}$ và bán kính $t R_i$, nên chúng nằm trong các đĩa của $A$. Cho $G$ là hợp của $k$ đĩa và $H$ là hợp của các đĩa còn lại. Theo phần 1, các trị riêng của mọi $A(t)$ nằm trong $G \cup H$, và $G$ và $H$ đóng và rời nhau. Các nghiệm của một đa thức phụ thuộc liên tục vào các hệ số của nó [@hornjohnson2013, Appendix D], nên các trị riêng của $A(t)$ di chuyển theo các đường liên tục, và không đường nào có thể nhảy từ $G$ sang $H$. Tại $t = 0$, các trị riêng là các tâm, và $k$ trong số đó nằm trong $G$. Vậy $G$ chứa $k$ trị riêng với mọi $t$, kể cả với $t = 1$.
:::

::: lean thm:man-gershgorin
:::

@fig:man-eigenvalue-paths vẽ các đường của chứng minh cho một ma trận cấp 4. @fig:man-opening ở đầu chương cho thấy phép đếm cho một ma trận cấp 6. Một nhóm các đĩa chồng lên nhau có thể giữ các trị riêng của nó ở bất cứ đâu trong hợp của nó, thậm chí tất cả trong một đĩa, nhưng nó không thể nhường đi một trị riêng nào.

::: figure fig:man-eigenvalue-paths {fig=a2-man-eigenvalue-paths width=0.95}
Các trị riêng của $A(t) = D + t(A - D)$ với $0 \le t \le 1$, với $D = \operatorname{diag}(0, 1.8, 4.5 + 1.2i, 1.5 - 2.5i)$. Các đường bắt đầu tại các tâm (chấm rỗng) và kết thúc tại các trị riêng của $A$ (chấm đặc). Các đĩa 1 và 2 chồng lên nhau, và hai đường của chúng đến gần nhau ở gần $t = 0.95$, nhưng cả hai đều ở trong hợp của hai đĩa. Mỗi đĩa đơn lẻ giữ một trị riêng.
:::

Vì $A^{\mathsf T}$ có các trị riêng của $A$, định lý cũng đúng với các đĩa cột, với bán kính $\sum_{i \ne j} |a_{ij}|$. Một phép đồng dạng $S^{-1} A S$ với $S = \operatorname{diag}(s_1, \dots, s_n)$ và mọi $s_i > 0$ giữ nguyên các trị riêng và các tâm, và đổi các bán kính thành $\sum_{j \ne i} |a_{ij}| s_j / s_i$. Một cách chọn $S$ tốt có thể làm một đĩa nhỏ lại và nhờ đó tách riêng một trị riêng, như @exr:man-gershgorin-compute cho thấy.

::: corollary cor:man-diagonally-dominant (Ma trận trội đường chéo)
Nếu $|a_{ii}| > R_i$ với mọi $i$, thì $A$ khả nghịch.
:::

::: proof
Không đĩa nào chứa $0$, nên $0$ không phải là một trị riêng.
:::

::: lean cor:man-diagonally-dominant
:::

Một ma trận với $|a_{ii}| > R_i$ với mọi $i$ được gọi là trội đường chéo ngặt. Các ma trận như vậy xuất hiện từ nhiều mô hình rời rạc, và phép lặp Jacobi của @exr:man-iteration hội tụ với chúng. Các đĩa của `examples/A2/gershgorin` đến từ một lượt duyệt qua các hàng:

```go file=examples/A2/gershgorin/gershgorin.go region=discs
discs := make([]Disc, n)
for i := 0; i < n; i++ {
    r := 0.0
    for j := 0; j < n; j++ {
        if j != i {
            r += cmplx.Abs(a[i][j])
        }
    }
    discs[i] = Disc{Center: a[i][i], Radius: r}
}
```

Sau đó hàm `Groups` gộp các đĩa chồng lên nhau, trực tiếp hoặc qua các đĩa khác, và cho số trị riêng của mỗi nhóm.

## Định lý Bauer và Fike

Các đĩa cho biết các trị riêng của $A$ ở đâu. Câu hỏi thứ hai là chúng di chuyển bao xa khi $A$ trở thành $A + E$. Nếu $A$ là ma trận chéo, các đĩa của $A + E$ cho câu trả lời ngay. Với một $A$ chéo hóa được, ta đổi cơ sở trước.

::: proposition prop:man-bauer-fike (Bauer và Fike) {lean="none: phát biểu dùng số điều kiện trong các chuẩn p với p bằng 1, 2 và vô cùng, mà thư viện này không có"}
Cho $A = V \Lambda V^{-1}$ với $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, và cho $p$ là $1$, $2$ hoặc $\infty$. Mọi trị riêng $\mu$ của $A + E$ thỏa
$$ \min_i |\mu - \lambda_i| \le \kappa_p(V) \, \lVert E \rVert_p . $$
:::

::: proof
Nếu $\mu$ là một trị riêng của $A$ thì không có gì phải chứng minh. Nếu không, $\Lambda - \mu I$ khả nghịch, và
$$ A + E - \mu I = V (\Lambda - \mu I) \left( I + K \right) V^{-1}, \qquad K = (\Lambda - \mu I)^{-1} V^{-1} E V . $$
Ma trận này suy biến, nên $I + K$ suy biến và $-1$ là một trị riêng của $K$. Theo @prop:man-rho-norm, $1 \le \rho(K) \le \lVert K \rVert_p$. Một ma trận chéo có chuẩn $p$ là $\max_i |d_i|$ theo @eq:man-norm-formulas, nên $\lVert (\Lambda - \mu I)^{-1} \rVert_p = 1 / \min_i |\mu - \lambda_i|$. Khi đó $1 \le \kappa_p(V) \, \lVert E \rVert_p / \min_i |\mu - \lambda_i|$.
:::

Với một ma trận chuẩn tắc, $V$ có thể là unita, nên $\kappa_2(V) = 1$: mỗi trị riêng di chuyển không quá $\lVert E \rVert_2$. Với một ma trận xa chuẩn tắc, $\kappa(V)$ lớn, và một ma trận không chéo hóa được thì hoàn toàn không có $V$. Khối Jordan của @prop:jor-perturbation di chuyển trị riêng $0$ của nó một lượng $|\varepsilon|^{1/n}$ với một thay đổi có cỡ $|\varepsilon|$. @fig:man-bauer-fike so sánh hai trường hợp.

::: figure fig:man-bauer-fike {fig=a2-man-bauer-fike width=0.95}
Các trị riêng của $A + E$ với 60 ma trận phức ngẫu nhiên $E$ có $\lVert E \rVert_2 = 10^{-4}$, cho hai ma trận cấp 8. (a) $A = 0.3 C$, với $C$ là phép dịch vòng, là chuẩn tắc, và các trị riêng của $A + E$ nằm ngay trên tám trị riêng của $A$. (b) $A = J_8(0)$: trị riêng $0$ tách thành tám giá trị gần đường tròn bán kính $(10^{-4})^{1/8} \approx 0.32$ (nét đứt).
:::

::: check chk:man-gershgorin
1. Vẽ các đĩa Gershgorin của $\begin{bmatrix} 4 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & -4 \end{bmatrix}$. Mỗi đĩa chứa bao nhiêu trị riêng?
2. Ma trận $\begin{bmatrix} 3 & 1 & 1 \\ 1 & -4 & 2 \\ 0 & 1 & 2 \end{bmatrix}$ có khả nghịch không?
3. Một ma trận chuẩn tắc có các trị riêng 1, 2 và 3, và $\lVert E \rVert_2 = 0.1$. Các trị riêng của $A + E$ nằm ở đâu?
:::
